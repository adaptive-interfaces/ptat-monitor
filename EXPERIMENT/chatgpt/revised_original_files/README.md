# ptat-monitor

[![Adaptive Interfaces](https://img.shields.io/badge/org-adaptive--interfaces-blue)](https://github.com/adaptive-interfaces)
[![Docs Site](https://img.shields.io/badge/docs-GitHub%20Pages-blue)](https://adaptive-interfaces.github.io/ptat-monitor/)
[![Repo](https://img.shields.io/badge/repo-ptat--monitor-blue)](https://github.com/adaptive-interfaces/ptat-monitor)
[![Python 3.15+](https://img.shields.io/badge/python-3.15%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Configurable PTAT monitoring service and downstream consumer of deterministic
`ptat-sim` datasets.

Part of the [Adaptive Interfaces](https://github.com/adaptive-interfaces)
ecosystem.

## Introduction

This repository is the downstream monitoring boundary for PTAT reference data.
It consumes synced `ptat-sim` datasets and reports monitor-owned findings without
rewriting, regenerating, or modifying the upstream reference data.

## Scope: Included

- Configurable monitoring checks over deterministic `ptat-sim` datasets.
- Stable monitor result objects and CLI behavior.
- Clear separation between upstream simulation outputs and monitor-owned outputs.
- Agent operating guidance for monitoring behavior.

## Scope: Excluded

- Live sensor integration.
- Hardware interfaces.
- Authoritative generation of `ptat-sim` datasets.
- Visualization or dashboard tooling.

## Quickstart

```shell
uv self update
uv python pin 3.15
uv sync --extra dev --extra docs --upgrade
uvx pre-commit install

uv run ptat-monitor --help
uv run python -m pyright
uv run python -m pytest
uv run python -m zensical build
```

## Agent usage

Read [SKILL.md](SKILL.md), [DECISIONS.md](DECISIONS.md), and [AGENTS.md](AGENTS.md)
before generating monitor logic or consuming synced upstream reference data.

## License

MIT (c) 2026 [Adaptive Interfaces](https://github.com/adaptive-interfaces)
