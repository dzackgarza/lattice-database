# Contribution lessons

Each policy records a class of mistake. An identifier does not change after it is
assigned. Add a policy when a defect shows a new class.

The other rules of this repository are in [AGENTS.md](AGENTS.md), [README.md](README.md), the [constitution](.specify/memory/constitution.md).

## DATA: certification and storage

### DATA001: preserve concurrent results

A stale copy of a whole presentation can overwrite another worker's completed fields. Lock the record, apply only the changed fields, and commit the value, digest, provenance and attempt resolution together. Test two sessions writing different fields and a stale completion after the original session dies.

A policy has a category, a stable identifier, a bad contribution and its good replacement:

```text
## TEST: tests

### TEST001: assert the observable result of the user action

- Bad: set an internal completion flag and assert that it is set.
- Good: perform the user action and assert the resulting observable output.
```
