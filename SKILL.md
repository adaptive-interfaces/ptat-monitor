# SKILL.md (ptat-monitor)

## Purpose

Use this guide before generating monitor logic or consuming synced PTAT reference
artifacts.

## Operating rules

- Treat `ptat-sim` outputs as upstream copied input.
- Keep monitor-owned outputs separate from upstream reference data.
- Preserve deterministic behavior for identical input data and configuration.
- Do not add monitor semantics without tests and a DECISIONS.md entry.

## Commit 3 boundary

This scaffold provides the repository structure and executable stubs.
It does not implement project-specific anomaly logic yet.
