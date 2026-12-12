# Feature Specification: Development feedback loop

**Feature Branch**: `000-feedback-loop`
**Created**: 2026-12-12
**Status**: Draft (records the measured current state; unmet requirements are marked)
**Input**: Global Spec Kit constitution defaults (feedback-loop spec, test tiers,
feedback cadence, timing history) applied to this repository's `justfile`.

This is the one specification of how a change to lattice-database is
exercised while it is being made, and the only one that states timing.

## Current state (measured from `justfile` and `pyproject.toml` at 8f7d926)

| Recipe | Visibility | What it runs |
| --- | --- | --- |
| `test-file file case=""` | public | central `sage.just test-file`: one Sage test file or case under a 60 s bound, through `_sage-pytest-run` |
| `test` | private | "focused local model/schema gate": `tests/test_model.py` and `tests/test_card_merge.py` |
| `test-certification` | private | `tests/test_genus.py`, `tests/test_failures.py`, `tests/test_persist.py`: scheduling, triage and persistence on small specimens |
| `test-validation` | private | CI-only constructor, serialization and publication integration (`test_catalogue_schemas`, `test_corpus`, `test_genus`, `test_ge_generators`, `test_geometric`, `test_hashimoto`, `test_records`, `tests/validation`) |
| `test-source-intake` | private | archived-source importers and source-to-card collation (`test_bulk_sources`, `tests/source_intake`): provenance only |
| `tensor-boundary` | private | ast-grep scan of `src/` for coordinate operations that belong to the preamble |
| `test-commit` | private | central `sage.just test-commit`: syntax checks of staged files |
| `test-push` | private | central `sage.just test-push`: syntax checks of outgoing files; the suite does not gate publishing |
| `test-ci` | private | central `ci-triage.py sage`: the complete shared gate, every source and corpus test |
| `ambient` | private | central scheduled whole-tree audit |
| workflows (`new`, `seed`, `enrich`, `certify`, `verify`, `build`, …) | private | the database workflows themselves |

The private test recipes run pytest in the Sage interpreter with
`PYTHONPATH="$HOME/research/src:src:/repos/sage-extensions/src"`.
`pyproject.toml` bounds every test at 1800 s (`timeout_method = "thread"`),
above the slowest legitimate test measured on this tree (1343 s,
`tests/test_verify_recovery.py`). The certification computation itself runs
only in the scheduled CI job (about six hours); a test computes on one small
specimen such as A_2 (record `0012`).

## User Scenarios & Testing

### User Story 1 - Exercise one behavior while editing (Priority: P1)

A contributor changing one module runs the test that covers it against the
working checkout and the preamble, and gets a pass/fail answer with a log.

**Independent Test**: `just test-file tests/test_model.py` runs the model
suite alone and reports its result.

**Acceptance Scenarios**:

1. **Given** a checkout, **When** the contributor runs `just test-file` on one
   file or case, **Then** only it runs, against this checkout's `src/` and the
   research preamble, and the result and log location are reported.
2. **Given** a focused run, **When** it exceeds the focused bound, **Then** it
   is stopped and reported as a timeout.

### User Story 2 - Hooks gate only what is leaving (Priority: P1)

Commit and push hooks check staged and outgoing files without running a suite,
a certification or an install.

**Independent Test**: stage one Python file with a syntax error and run
`just test-commit`; the commit tier rejects it naming the file.

### User Story 3 - Certification runs in CI only (Priority: P1)

No local recipe, hook or test runs the full certification computation.

**Independent Test**: `just test-certification` exercises scheduling, triage
and persistence on small specimens and computes no full-corpus certificate.

## Requirements

- **FR-001**: A public focused recipe MUST run one test file or case through
  the shared focused runner. *Current state: met (`test-file`).*
- **FR-002**: A focused run MUST import this checkout's `src/` and the research
  preamble, as the private test recipes do. *Current state: not established;
  the central `_sage-pytest-run` adds only its own plugin directory to
  `PYTHONPATH`, and `pyproject.toml` sets no `pythonpath`, so which
  `latticedb` and `dzack_research` a focused run imports depends on the
  interpreter's installed packages. Not measured here.*
- **FR-003**: Focused runs MUST stay within the shared focused bound (60 s);
  the 1800 s per-test ceiling of `pyproject.toml` is the CI bound. *Current
  state: met by the central recipe.*
- **FR-004**: `test-commit` and `test-push` MUST check only staged and
  outgoing files and MUST NOT run a suite, certification or install.
  *Current state: met.*
- **FR-005**: The full certification computation MUST run only in CI.
  *Current state: met (`.github/workflows/certify.yml`, daily
  at 03:17 UTC, 350-minute timeout).*
- **FR-006**: Timing history of focused runs and hooks MUST be kept where the
  global default says it ships with the repository. *Current state: not met;
  the central runner writes pytest history under `.ai-review-ci/` (ignored)
  and logs under the Git common directory. The conflict between the global
  default and the central implementation is
  [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84).*

## Success Criteria

- **SC-001**: Any one test file runs with a single public command against the
  working checkout.
- **SC-002**: No hook runs a suite, a certification or an install.

## Assumptions

- `~/ai-review-ci` and the Sage interpreter it resolves (`_sage-python`) are
  available; the research checkout is at `~/research` or `/repos/research`.
