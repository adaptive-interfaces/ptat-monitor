# DECISIONS.md (ptat-monitor)

## D-001. Purpose of this repository

`ptat-monitor` is a configurable downstream monitoring service for deterministic
PTAT datasets produced by `ptat-sim`.

The repository owns monitor configuration, monitor result objects, CLI behavior,
and report artifacts.
It does not own the upstream reference data.

## D-002. Upstream data boundary

Synced `ptat-sim` datasets are input artifacts.
They must be kept separate from monitor-owned outputs.

The monitor may read upstream data and produce findings.
It must not rewrite or regenerate upstream data as part of normal monitoring.

## D-003. Commit 3 scaffold status

This scaffold establishes repository shape, packaging, documentation, CI, tests,
and monitor stubs only.
Project-specific monitoring semantics are intentionally deferred.
