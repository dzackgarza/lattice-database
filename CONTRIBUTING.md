# Contribution lessons

Each policy records a class of mistake. An identifier does not change after it is
assigned. Add a policy when a defect shows a new class.

The other rules of this repository are in [AGENTS.md](AGENTS.md), [README.md](README.md), the [constitution](.specify/memory/constitution.md).

## DATA: certification and storage

### DATA001: compare consecutive snapshots from the same writer

- Bad: compare a runner's worktree with a merged commit. The next push can delete certificates that another runner added.
- Good: retain the runner's own tree after each successful push. Merge its next change against that tree and test a further push after two runners update the same bucket.

A policy has a category, a stable identifier, a bad contribution and its good replacement:

```text
## TEST: tests

### TEST001: assert the observable result of the user action

- Bad: set an internal completion flag and assert that it is set.
- Good: perform the user action and assert the resulting observable output.
```
