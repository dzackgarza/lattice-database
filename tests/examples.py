"""Make small database fixtures from the published snapshot and explicit test inputs."""

import os
from pathlib import Path

import frontmatter
import psycopg

from latticedb import corpus
from latticedb.store import documents, records

ROOT = Path(__file__).resolve().parent.parent
SERVER = {key: os.environ.get("PG" + key.upper(), "") for key in ("host", "port", "user", "password")}
SERVER["dbname"] = os.environ.get("PGDATABASE", "")


def source(tag):
    with psycopg.connect(**SERVER) as connection:
        connection.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        fields, prose = records.read(connection, ROOT, tag)
        return frontmatter.Post(prose, **fields)


def evidence(*tags):
    with psycopg.connect(**SERVER) as connection:
        connection.execute("SET TRANSACTION READ ONLY")
        return documents.ledger(connection, tags)


def insert(fields, prose=""):
    tag = fields["tag"]
    with psycopg.connect() as connection:
        if connection.info.dbname == SERVER["dbname"]:
            raise ValueError("Use the empty_database fixture")
        before = documents.cards(connection, [tag]).get(tag)
        if before is None:
            documents.add(connection, fields, prose)
        else:
            documents.change(connection, before, fields)
            connection.execute("UPDATE lattice SET origin = %s WHERE tag = %s", [prose, tag])
        connection.execute("DELETE FROM result WHERE tag = %s AND content IS NULL", [tag])
        connection.execute("UPDATE result SET digest = NULL, provenance = NULL WHERE tag = %s", [tag])
        if fields.get("certifications"):
            documents.change(connection, fields, fields, fields["certifications"], "fixture")


def copy_tag(tag):
    document = source(tag)
    insert(corpus.front_matter(document), document.content)


def put(text):
    document = frontmatter.loads(text, handler=corpus._CARD_YAML)
    insert(corpus.front_matter(document), document.content)


def paths(root):
    with psycopg.connect() as connection:
        return [corpus.card_path(root, tag) for tag, in connection.execute("SELECT tag FROM lattice ORDER BY tag")]


def retire(entries):
    with psycopg.connect() as connection:
        connection.cursor().executemany("INSERT INTO retired(tag, reason) VALUES (%s, %s) ON CONFLICT DO NOTHING", entries.items())


def failures():
    with psycopg.connect() as connection:
        return documents.triage(connection, [tag for tag, in connection.execute("SELECT DISTINCT tag FROM computation")])


def closure(root, tags):
    from latticedb.store.snapshot import Snapshot

    with psycopg.connect() as connection:
        return Snapshot(connection, root).closure(tags)


def certify(root, loaded, held, tags, deadline, **options):
    from latticedb.store.certify import certify as compute

    compute("", root, tags, deadline, **options)
    held.update(corpus_certificates(root, tags))


def corpus_certificates(root, tags):
    from latticedb import certificates

    return certificates.load(root, tags)


def record_failure(name, lattice, reason, stderr, seconds):
    from latticedb.failures import attempt
    from latticedb.store.certify import _record_failure

    with psycopg.connect() as connection:
        _record_failure(connection, name, attempt(name, lattice, reason, stderr, seconds))


def retry(name, note):
    with psycopg.connect() as connection:
        records.retry(connection, *name.split(" ", 1), note)


def resolve(name, lattice):
    from latticedb.store.certify import _resolve

    with psycopg.connect() as connection:
        _resolve(connection, [name], lattice)


def interrupt(log):
    with psycopg.connect() as connection:
        for name, value in log.items():
            tag, field = name.split(" ", 1)
            connection.execute(
                "INSERT INTO attempt(tag,field,input,seconds,lost) VALUES (%s,%s,%s,%s,%s)",
                [tag, documents.field_id(connection, field), bytes.fromhex(value.hash), value.seconds, value.lost],
            )


def interruptions():
    with psycopg.connect() as connection:
        return documents.interruptions(connection, [tag for tag, in connection.execute("SELECT DISTINCT tag FROM attempt")])


def withhold(names):
    with psycopg.connect() as connection:
        for name in names:
            key = name.split(" ", 1)
            connection.execute("DELETE FROM result USING field WHERE field.id=result.field AND tag=%s AND name=%s AND content IS NULL", key)
            connection.execute("UPDATE result SET digest=NULL, provenance=NULL FROM field WHERE field.id=result.field AND tag=%s AND name=%s", key)


def copy_failures(tags):
    from latticedb.store.certify import _record_failure

    with psycopg.connect(**SERVER) as source_db, psycopg.connect() as connection:
        source_db.execute("SET TRANSACTION READ ONLY")
        entries = documents.triage(source_db, tags)
        for name, failure in entries.items():
            if failure.disposition == "open":
                _record_failure(connection, name, failure.attempts[-1])
    return failures()


def group(root, slug):
    return next(entry.value for entry in corpus.load(root, ()).arithmetic_groups if entry.value.slug == slug)


def group_values(root, tag, slug, values):
    from latticedb import genus
    from latticedb.store.certify import Sources

    with psycopg.connect() as connection:
        before = records.locked(connection, root, tag)
        group = Sources.read(connection, root).groups_of(connection, tag)[slug]
        after, updated, stored = genus.with_group_values(tag, before, group, values)
        changes = {f"arithmetic-group.{slug}.{key}": updated["data"][key] for key, value in stored}
        documents.change(connection, before, after, groups=changes)
        return stored


def group_data(tag):
    with psycopg.connect(**SERVER) as connection:
        connection.execute("SET TRANSACTION READ ONLY")
        return documents.group_values(connection, [tag])
