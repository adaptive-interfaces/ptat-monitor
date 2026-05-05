# SCAFFOLD_REPORT.md (ptat-monitor)

## Source interpretation

Target identity is `ptat-monitor`.
Package module is `ptat_monitor`.
CLI command is `ptat-monitor`.
CLI entry point is `ptat_monitor.cli:main`.

The conventions source is `https://github.com/adaptive-interfaces/ptat-sim`.
That repository was used as a worked example for structure and style only.
Its repository identity was not copied into this scaffold.

## Discovered scaffold categories

### Repo-independent convention files copied or closely conformed

- `.editorconfig`
- `.gitattributes`
- `.gitignore`
- `.markdownlint-cli2.yaml`
- `.pre-commit-config.yaml`
- `.github/dependabot.yml`
- `.github/lychee.toml`
- `.github/yamllint.yml`
- `.vscode/extensions.json`
- `.vscode/settings.json`

### Identity-bearing files adapted to target manifest

- `MANIFEST.toml`
- `pyproject.toml`
- `zensical.toml`
- `README.md`
- `AGENTS.md`
- `DECISIONS.md`
- `SKILL.md`
- `CHANGELOG.md`
- `CITATION.cff`
- `.github/workflows/ci-python-zensical.yml`
- `.github/workflows/deploy-zensical.yml`
- `.github/workflows/links.yml`
- `docs/index.md`
- `docs/en/index.md`
- `docs/en/usage.md`
- `docs/en/api.md`

### Project-specific files created as fresh target stubs

- `src/ptat_monitor/__init__.py`
- `src/ptat_monitor/__main__.py`
- `src/ptat_monitor/_version.py`
- `src/ptat_monitor/cli.py`
- `src/ptat_monitor/models.py`
- `src/ptat_monitor/monitor.py`
- `src/ptat_monitor/py.typed`
- `tests/test_cli.py`
- `tests/test_models.py`
- `tests/test_monitor.py`
- `tests/test_package.py`

## Commit 3 boundary

This scaffold intentionally does not implement project-specific monitoring
semantics.
It establishes repo shape, package layout, CLI entry point, docs, CI, and smoke
tests so the user can review and manually decide what to copy.

## Leakage check

The package path is `src/ptat_monitor`.
The CLI is `ptat-monitor`.
References to `ptat-sim` are present only where they identify the upstream data
source or conventions source.
