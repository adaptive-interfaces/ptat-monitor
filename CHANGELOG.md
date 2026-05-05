# CHANGELOG.md (ptat-monitor)

## Unreleased

### Added

- Commit 3 scaffold for `ptat-monitor` review.
- Python package scaffold under `src/ptat_monitor`.
- CLI entry point `ptat-monitor`.
- Zensical documentation scaffold.
- GitHub Actions workflow scaffold.
- Basic tests for package identity, CLI help, and monitor stubs.

## Notes on versioning and releases

This repository uses git tags and `hatch-vcs` for package versioning.
Release tags should use `vX.Y.Z` or `X.Y.Z`.

## Release Procedure

Run the local validation sequence before creating a release tag:

```shell
uv sync --extra dev --extra docs --upgrade
uvx pre-commit run --all-files
uv run python -m pyright
uv run python -m pytest
uv run python -m zensical build
uv run ptat-monitor --help
```

## Links

- Repository: <https://github.com/adaptive-interfaces/ptat-monitor>
- Documentation: <https://adaptive-interfaces.github.io/ptat-monitor/>
- Conventions source: <https://github.com/adaptive-interfaces/ptat-sim>
