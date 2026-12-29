"""Certification of the records of the store by several processes at once.

A process holds an advisory lock on each computation that it runs. PostgreSQL gives the lock free when it ends
the session, so an open attempt whose lock is free belonged to a process that is gone, and the next run gives
it its reason. One transaction removes the open attempt, stores the value with its certificate and resolves the
failures of the computation. It fails when the attempt or the lock is no longer the one of this process, so a
process that lost its session cannot replace what another one stored in between.
"""

from __future__ import annotations

import time
from collections.abc import Callable, Iterable, Mapping, Sequence
from contextlib import closing
from dataclasses import dataclass
from itertools import batched
from math import inf
from pathlib import Path
from typing import Self, cast

from psycopg import Connection, OperationalError
from psycopg.errors import DeadlockDetected
from psycopg_pool import ConnectionPool

from latticedb import certificates, corpus, exceeded, failures, genus, records
from latticedb.catalogues import ArithmeticGroup
from latticedb.model import Lattice, Yaml
from latticedb.store import documents, values

from latticedb.sum_family import Member, Sums

type Card = dict[str, Yaml]


class Superseded(Exception):
    """The computation belongs to another process, because this one lost its session."""


def _take(connection: Connection, computations: Iterable[str]) -> set[str]:
    query = "SELECT name FROM unnest(%s::text[]) AS name WHERE pg_try_advisory_lock(hashtextextended(name, 0))"
    return {name for (name,) in connection.execute(query, [list(computations)])}


class Session:
    """One session on the store with the locks of its computations.

    When the server ends the session, the next one takes the locks again and drops each one that another
    process holds by then.
    """

    def __init__(self, conninfo: str, deadline: float) -> None:
        self._held: set[str] = set()
        self._deadline = deadline
        self._pool = ConnectionPool(
            conninfo,
            min_size=1,
            max_size=1,
            open=False,
            configure=self._configure,
            check=ConnectionPool.check_connection,
            max_lifetime=inf,
            reconnect_timeout=max(deadline - time.time(), 0),
        )

    def __enter__(self) -> Self:
        self._pool.open()
        return self

    def __exit__(self, *_: object) -> None:
        self._pool.close()

    def _configure(self, connection: Connection) -> None:
        self._held = _take(connection, self._held)
        connection.commit()

    def run[T](self, work: Callable[[Connection], T]) -> T:
        """The result of `work` in one transaction.

        The transaction runs again after the server ended it for a deadlock, and in a new session after the
        server ended this one.
        """
        while True:
            wait = max(self._deadline - time.time(), self._pool.timeout)
            with self._pool.connection(wait) as connection:
                try:
                    with connection.transaction():
                        return work(connection)
                except OperationalError as error:
                    if not (connection.closed or isinstance(error, DeadlockDetected)):
                        raise

    def lock(self, connection: Connection, computations: Iterable[str]) -> set[str]:
        """Take the free ones among `computations`, and return those that this session holds."""
        asked = set(computations)
        self._held |= _take(connection, asked - self._held)
        return asked & self._held

    def holds(self, computation: str) -> bool:
        return computation in self._held

    def release(self, computations: Iterable[str]) -> None:
        """Give locks free, after the transaction that made their computations complete."""
        done = self._held.intersection(computations)
        if done:
            self.run(
                lambda connection: connection.execute(
                    "SELECT pg_advisory_unlock(hashtextextended(name, 0)) FROM unnest(%s::text[]) AS name",
                    [list(done)],
                )
            )
            self._held -= done


@dataclass(frozen=True)
class State:
    """What certification reads of a selection of records."""

    loaded: corpus.Corpus
    cards: dict[str, Card]
    generated: dict[str, str]
    """The origin of each record that a family generates and the store does not hold yet."""
    held: certificates.Certificates
    failed: failures.Failures
    interrupted: exceeded.Interruptions

    @property
    def lattices(self) -> dict[str, Lattice]:
        return {entry.lattice.tag: entry.lattice for entry in self.loaded.entries}

    def stated(self, entry: corpus.Entry) -> Card:
        return self.cards[entry.lattice.tag]


@dataclass(frozen=True)
class Sources:
    """The authored files that certification reads beside the store."""

    root: Path
    families: tuple[Sums, ...]
    groups: dict[str, list[Card]]
    """The records of the arithmetic subgroups of each lattice."""

    @classmethod
    def read(cls, connection: Connection, root: Path) -> Self:
        groups: dict[str, list[Card]] = {}
        for path in sorted((root / "arithmetic-groups").glob("*.md")):
            record = corpus.front_matter(corpus.read_card(path))
            groups.setdefault(str(record["lattice"]), []).append(record)
        return cls(root, documents.sum_families(connection, root), groups)

    def member(self, tag: str) -> tuple[Sums, Member] | None:
        """The member of a family with this tag."""
        found = ((sums, sums.of_tag(tag)) for sums in self.families)
        return next(
            ((sums, member) for sums, member in found if member is not None), None
        )

    def selected(
        self, connection: Connection, tags: tuple[str, ...], shard: tuple[int, int]
    ) -> list[str]:
        """The tags of the records in `shard` among `tags`, or among all records with those that a family generates."""
        held = set(documents.selected_tags(connection, tags or None, shard))
        missing = [
            tag
            for tag in tags
            if genus.in_shard(tag, shard)
            and tag not in held
            and self.member(tag) is None
        ]
        if missing:
            raise KeyError(f"no record has the tag {', '.join(missing)}")
        generated = (tag for sums in self.families for tag in sums.tags)
        held.update(tag for tag in tags or generated if genus.in_shard(tag, shard))
        return sorted(held)

    def groups_of(self, connection: Connection, tag: str) -> dict[str, Card]:
        """The records of the arithmetic subgroups of `tag` with the values that the store holds."""
        computed = documents.group_values(connection, [tag])
        return {
            str(record["slug"]): {
                **record,
                "data": {
                    **cast("Card", record.get("data") or {}),
                    **computed.get(str(record["slug"]), {}),
                },
            }
            for record in self.groups.get(tag, [])
        }

    def state(self, connection: Connection, tags: Sequence[str]) -> State:
        cards = documents.cards(connection, tags)
        generated: dict[str, str] = {}
        for tag in tags:
            if tag not in cards:
                found = self.member(tag)
                assert found is not None, tag
                cards[tag], generated[tag] = found[0].document(tag, found[1])
        groups = [
            corpus.CatalogueEntry(
                ArithmeticGroup.model_validate(record),
                "",
                self.root / "arithmetic-groups" / f"{slug}.md",
            )
            for tag in tags
            if tag in self.groups
            for slug, record in self.groups_of(connection, tag).items()
        ]
        entries = tuple(
            corpus.Entry(
                Lattice.model_validate(cards[tag]), "", corpus.card_path(self.root, tag)
            )
            for tag in tags
        )
        return State(
            corpus.Corpus(entries, {}, {}, *(() for _ in range(13)), tuple(groups)),
            cards,
            generated,
            documents.ledger(connection, tags),
            documents.triage(connection, tags),
            documents.interruptions(connection, tags),
        )


def _resolve(
    connection: Connection, computations: Iterable[str], lattice: Lattice
) -> None:
    """Resolve each of `computations` whose last failure has the present input."""
    query = """UPDATE computation SET disposition = 'resolved' FROM field WHERE field.id = computation.field AND tag = %s AND name = %s
        AND %s = (SELECT input FROM attempt WHERE attempt.tag = computation.tag AND attempt.field = computation.field AND reason IS NOT NULL ORDER BY attempt.id DESC LIMIT 1)"""
    connection.cursor().executemany(
        query,
        [
            (
                *computation.split(" ", 1),
                bytes.fromhex(exceeded.input_hash(computation, lattice)),
            )
            for computation in computations
        ],
    )


def _record_failure(
    connection: Connection,
    computation: str,
    failure: failures.Attempt,
    kill: Mapping[str, Yaml] | None = None,
) -> None:
    """Give the open attempt of a computation its reason, or add an attempt where none is open, and put the computation in the triage."""
    tag, name = computation.split(" ", 1)
    field = documents.field_id(connection, name)
    ended = kill or {}
    row = [
        failure.seconds,
        ended.get("by"),
        ended.get("peak"),
        ended.get("limit"),
        values.matrix_bytes(cast("Yaml", failure.gram_tensor)),
        failure.reason,
        documents.trace_id(connection, failure.stderr),
        failure.recorded_at,
        failure.run_url,
        failure.database_revision,
        failure.research_revision,
    ]
    columns = "seconds, killed_by, peak_bytes, limit_bytes, gram, reason, trace, recorded_at, run_url, database_revision, research_revision"
    marks = ", ".join(["%s"] * len(row))
    changed = connection.execute(
        f"UPDATE attempt SET ({columns}) = ({marks}), lost = false WHERE tag = %s AND field = %s AND reason IS NULL",
        [*row, tag, field],
    )
    if not changed.rowcount:
        connection.execute(
            f"INSERT INTO attempt (tag, field, input, {columns}) VALUES (%s, %s, %s, {marks})",
            [tag, field, bytes.fromhex(failure.hash), *row],
        )
    connection.execute(
        "INSERT INTO computation (tag, field, disposition, notes) VALUES (%s, %s, 'open', '{}') ON CONFLICT (tag, field) DO UPDATE SET disposition = 'open'",
        [tag, field],
    )


def recover(session: Session, state: State) -> list[str]:
    """Put into the triage every open attempt that filled a job or whose process is gone, and return their computations.

    An attempt whose computation is locked belongs to a live process and stays open.
    """
    found: list[str] = []
    for computation, lattice, interruption in failures.unrecorded(
        state.failed, state.lattices, state.interrupted
    ):
        failure = failures.attempt(
            computation,
            lattice,
            f"{exceeded.reason(interruption)} (recovered from the last checkpoint)",
            "",
            interruption.seconds,
        )

        def triaged(
            connection: Connection,
            computation: str = computation,
            failure: failures.Attempt = failure,
        ) -> bool:
            if not session.lock(connection, [computation]):
                return False
            tag, name = computation.split(" ", 1)
            still = connection.execute(
                "SELECT FROM attempt JOIN field ON field.id = attempt.field WHERE tag = %s AND name = %s AND reason IS NULL",
                [tag, name],
            ).fetchone()
            if still is not None:
                _record_failure(connection, computation, failure)
            return still is not None

        if session.run(triaged):
            found.append(computation)
        session.release([computation])
    return found


class _Run:
    """The computations of one certification run."""

    def __init__(
        self,
        session: Session,
        sources: Sources,
        tags: tuple[str, ...],
        fields: tuple[str, ...],
    ) -> None:
        self.session, self.sources, self.tags, self.fields = (
            session,
            sources,
            tags,
            fields,
        )
        self.lattices: dict[str, Lattice] = {}
        self.definiteness: dict[str, str | None] = {}
        self.generated: dict[str, tuple[Card, str]] = {}
        self.records: dict[str, Card] = {}
        self.names: dict[str, dict[str, str]] = {}
        """The name of the computation of each field that this run took, by tag."""
        self.running: dict[str, tuple[int, float]] = {}
        """The open attempt and the start of each computation in progress."""
        self.failed: list[str] = []

    def requests(
        self, state: State, shard: tuple[int, int] = (0, 1)
    ) -> list[genus.Request]:
        return genus.narrowed(
            genus.requests(
                state.loaded,
                state.held,
                state.interrupted,
                self.tags,
                shard,
                failed=state.failed,
                wanted=self.fields,
                stated=state.stated,
            ),
            self.fields,
        )

    def claim(self, request: genus.Request) -> genus.Request | None:
        """The part of `request` that no other process holds or has finished, or None when nothing is left."""
        tag = request["tag"]

        def names(definiteness: str | None) -> dict[str, str]:
            return {
                field: genus.name(tag, field, definiteness)
                for field in request["fields"]
            }

        def taken(connection: Connection) -> tuple[State, set[str]]:
            locked = self.session.lock(connection, names(self.definiteness[tag]).values())
            return self.sources.state(connection, [tag]), locked

        state, locked = self.session.run(taken)
        asked = {field for other in self.requests(state) for field in other["fields"]}
        named = names(state.lattices[tag].definiteness)
        kept = [
            field
            for field in request["fields"]
            if field in asked and named[field] in locked
        ]
        self.session.release(locked - {named[field] for field in kept})
        if not kept:
            return None
        self.lattices[tag] = state.lattices[tag]
        self.names.setdefault(tag, {}).update({field: named[field] for field in kept})
        if tag in state.generated:
            self.generated[tag] = state.cards[tag], state.generated[tag]
        claimed: genus.Request = {**request, "fields": kept}
        claimed.pop("priority", None)
        if "record" in request:
            claimed["record"] = state.cards[tag]
        if "derive" in kept:
            self.records[tag] = state.cards[tag]
        return claimed

    def begin(self, tag: str, fields: Sequence[str]) -> None:
        """Open an attempt for each of `fields` in place of an earlier interrupted one."""

        def opened(connection: Connection) -> dict[str, int]:
            found: dict[str, int] = {}
            for field in fields:
                computation = self.names[tag][field]
                if not self.session.holds(computation):
                    continue
                key = [
                    tag,
                    documents.field_id(connection, computation.split(" ", 1)[1]),
                ]
                connection.execute(
                    "DELETE FROM attempt WHERE tag = %s AND field = %s AND reason IS NULL",
                    key,
                )
                digest = bytes.fromhex(
                    exceeded.input_hash(computation, self.lattices[tag])
                )
                row = connection.execute(
                    "INSERT INTO attempt (tag, field, input, seconds, lost) VALUES (%s, %s, %s, 0, true) RETURNING id",
                    [*key, digest],
                ).fetchone()
                assert row is not None
                found[computation] = row[0]
            return found

        started = time.monotonic()
        self.running.update(
            {
                computation: (attempt, started)
                for computation, attempt in self.session.run(opened).items()
            }
        )

    def checkpoint(self, final: bool = False) -> None:
        """Store the seconds that each computation in progress has run."""
        seconds = {
            computation: time.monotonic() - started
            for computation, (_, started) in self.running.items()
        }

        def stored(connection: Connection) -> None:
            connection.cursor().executemany(
                "UPDATE attempt SET seconds = %s, lost = %s WHERE id = %s AND reason IS NULL",
                [
                    (seconds[computation], not final, attempt)
                    for computation, (attempt, _) in self.running.items()
                ],
            )
            for computation in self.running if final else ():
                if seconds[
                    computation
                ] >= exceeded.WINDOW_SECONDS and self.session.holds(computation):
                    lattice = self.lattices[computation.split(" ", 1)[0]]
                    _record_failure(
                        connection,
                        computation,
                        failures.attempt(
                            computation,
                            lattice,
                            "certification budget exhausted",
                            "",
                            seconds[computation],
                        ),
                    )

        if self.running:
            self.session.run(stored)

    def _complete(
        self,
        tag: str,
        computations: Sequence[str],
        store: Callable[[Connection], Iterable[str]],
    ) -> bool:
        """Close the attempts of `computations` and store their values in one transaction, unless another process took one of them over.

        `store` returns the computations whose failures the values resolve.
        """
        attempts = [
            self.running[computation][0]
            for computation in computations
            if computation in self.running
        ]

        def completed(connection: Connection) -> None:
            closed = connection.execute(
                "DELETE FROM attempt WHERE id = ANY(%s) AND reason IS NULL", [attempts]
            )
            if closed.rowcount != len(attempts) or not all(
                map(self.session.holds, computations)
            ):
                raise Superseded
            if tag in self.generated:
                documents.add(connection, *self.generated[tag])
            connection.execute("SELECT FROM lattice WHERE tag = %s FOR UPDATE", [tag])
            _resolve(connection, store(connection), self.lattices[tag])
            connection.execute(
                "UPDATE computation SET disposition = 'resolved' FROM field WHERE field.id = computation.field AND tag = %s AND name = 'worker' AND disposition = 'retry'",
                [tag],
            )

        try:
            self.session.run(completed)
        except Superseded:
            print(
                f"{', '.join(computations)}: another process took this computation over, so its value is not stored here",
                flush=True,
            )
            return False
        finally:
            for computation in computations:
                self.running.pop(computation, None)
        self.generated.pop(tag, None)
        self.session.release(computations)
        return True

    def derived(self, tag: str, card: Card, by: str) -> None:
        computation = self.names[tag]["derive"]
        digest = certificates.certification_hash(
            computation, Lattice.model_validate(card), records.derived_projection(card)
        )
        record = self.records.pop(tag)
        after = genus.keep_other_computations(record, card)

        def store(connection: Connection) -> list[str]:
            documents.change(connection, record, after, {"derive": digest}, by)
            return [computation]

        if self._complete(tag, [computation], store):
            print(tag, "derive", flush=True)
        self._rename(tag, Lattice.model_validate(after))

    def _rename(self, tag: str, lattice: Lattice) -> None:
        """Take the computations of `tag` by the names that they have on the derived card, whose definiteness decides the block of some fields."""
        before = self.names[tag]
        self.names[tag] = {
            field: genus.name(tag, field, lattice.definiteness) for field in before
        }
        self.lattices[tag] = lattice
        self.session.run(
            lambda connection: self.session.lock(
                connection, set(self.names[tag].values()) - set(before.values())
            )
        )
        self.session.release(set(before.values()) - set(self.names[tag].values()))

    def values(self, tag: str, computed: Card, by: str) -> None:
        named = {field: self.names[tag][field] for field in computed}

        def store(connection: Connection) -> list[str]:
            before = documents.cards(connection, [tag])[tag]
            after = genus.with_values(tag, before, computed)
            contents: Card = {}
            committed: Card = {}
            groups = self.sources.groups_of(connection, tag)
            for slug, group_values in genus.by_group(computed).items():
                after, group, stored = genus.with_group_values(
                    tag, after, groups[slug], group_values
                )
                for short, value in stored:
                    name = f"{genus.ARITHMETIC_PREFIX}{slug}.{short}"
                    committed[name] = value
                    contents[name] = cast("Card", group["data"])[short]
            digests = genus.certified(after, computed, committed)
            documents.change(connection, before, after, digests, by, contents)
            rows = [
                computation
                for field, computation in named.items()
                if genus.orbit_row_of(field) is not None
            ]
            return [*(f"{tag} {name}" for name in digests), *rows]

        if self._complete(tag, list(named.values()), store):
            print(tag, computed, flush=True)

    def fail(
        self,
        tag: str,
        begun: Sequence[str],
        reason: str,
        stderr: str,
        kill: Mapping[str, Yaml] | None,
    ) -> None:
        """Put into the triage what a worker was running when it ended."""
        lattice = self.lattices[tag]
        active = [
            computation
            for field in begun
            if (computation := self.names[tag][field]) in self.running
        ]

        def recorded(connection: Connection) -> None:
            for computation in active or [f"{tag} worker"]:
                if active and not self.session.holds(computation):
                    continue
                seconds = (
                    time.monotonic() - self.running[computation][1] if active else 0.0
                )
                _record_failure(
                    connection,
                    computation,
                    failures.attempt(computation, lattice, reason, stderr, seconds),
                    kill,
                )

        self.session.run(recorded)
        for computation in active:
            del self.running[computation]
        self.session.release(active)
        if kill is None:
            self.failed.append(f"{tag} ({reason})")


def certify(
    conninfo: str,
    root: Path,
    tags: tuple[str, ...],
    deadline: float,
    workers: int = 1,
    shard: tuple[int, int] = (0, 1),
    searches: bool | None = None,
    fields: tuple[str, ...] = (),
) -> None:
    """Compute every uncertified value of the store on `workers` processes and store it with its certificate.

    The arguments select the computations as those of `genus.certify` do. `root` holds the authored files: the
    families and the records of arithmetic subgroups.
    """
    with Session(conninfo, deadline) as session:
        sources = session.run(lambda connection: Sources.read(connection, root))
        chosen = session.run(
            lambda connection: sources.selected(connection, tags, shard)
        )
        if not chosen:
            return
        run = _Run(session, sources, tags, fields)
        pending = []
        for batch in batched(chosen, 512):
            def read(connection: Connection, batch=batch) -> State:
                return sources.state(connection, batch)

            state = session.run(read)
            done = genus.completed(state.loaded.entries, state.held, state.failed, state.stated)
            lattices = state.lattices
            for computation in done:
                lattice = lattices[computation.split(" ", 1)[0]]
                session.run(
                    lambda connection, computation=computation, lattice=lattice: _resolve(
                        connection, [computation], lattice
                    )
                )
            if recover(session, state) or done:
                state = session.run(read)
            for request in genus.in_phase(run.requests(state, shard), searches):
                priority = request["priority"]
                lattice = lattices[request["tag"]]
                run.definiteness[lattice.tag] = lattice.definiteness
                size = () if priority in (0, 2) else (len(request["gram"]), abs(lattice.determinant or 0))
                if "record" in request:
                    request["record"] = {}
                pending.append(((priority, size), request))
            del state, lattices
        pending.sort(key=lambda pair: pair[0])
        queue = [request for _, request in pending]
        del pending
        try:
            with closing(genus.computed(queue, deadline, workers, run.claim)) as stream:
                for event in stream:
                    tag, by = str(event.get("tag")), str(event.get("by"))
                    match event:
                        case {"checkpoint": True}:
                            run.checkpoint()
                        case {"deadline": True}:
                            print("Certification time budget exhausted", flush=True)
                            break
                        case {"failed": reason, "begun": list() as begun}:
                            run.fail(
                                tag,
                                [str(field) for field in begun],
                                str(reason),
                                str(event.get("stderr", "")),
                                cast("Card | None", event.get("killed")),
                            )
                        case {"started": list() as started}:
                            run.begin(tag, [str(field) for field in started])
                        case {"derived": dict() as derived}:
                            run.derived(tag, derived, by)
                        case _:
                            asked = run.names[tag]
                            run.values(
                                tag,
                                {
                                    field: value
                                    for field, value in event.items()
                                    if field in asked
                                },
                                by,
                            )
        finally:
            run.checkpoint(final=True)
    if run.failed:
        raise ChildProcessError(
            f"{genus.SAGE_MODULE} failed on " + ", ".join(run.failed)
        )
