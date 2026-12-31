# ptat-monitor

Archived December 2026. No longer maintained.

[![Adaptive Interfaces](https://img.shields.io/badge/adaptive--interfaces-schema-blue?logo=github)](https://github.com/adaptive-interfaces)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://adaptive-interfaces.github.io/ptat-monitor/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/adaptive-interfaces/ptat-monitor)
[![Python 3.15+](https://img.shields.io/badge/python-3.15%2B-blue?logo=python)](https://github.com/adaptive-interfaces/ptat-monitor/blob/main/pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[![CI](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/ci-python-zensical.yml)
[![Docs](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/deploy-zensical.yml)
[![Links](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/adaptive-interfaces/ptat-monitor/actions/workflows/links.yml)

Configurable PTAT monitoring service and downstream consumer
of deterministic `ptat-sim` reference datasets.

Part of the [Adaptive Interfaces](https://github.com/adaptive-interfaces) ecosystem.

## Experiment results

The current scaffolding process correctly generated a working scaffold with 52 files changed
and roughly 2,279 additions, including CI workflows, docs, package config, tests, src/ptat_monitor,
reports, SKILL.md, and the scaffold validation/report artifacts.
The file generated a working Python package with cli.py, models.py, monitor.py, tests,
docs, workflows, and pyproject.toml.

We still need better discipline around founding/rationale-bearing artifacts,
because the failures are removing decision rationale that has value.
Work continues.

## Introduction

Proportional To Absolute Temperature (PTAT) circuits
produce an output signal that scales linearly
with absolute temperature in Kelvin.
PTAT circuits are used in thermal monitoring systems inside
CPUs, power electronics, battery management systems, and
industrial thermal monitoring equipment.

In production systems, engineers watch streams of PTAT readings over time.
A single reading is rarely meaningful.
The shape of the stream is what matters:
slow drift, sudden spikes, sensor dropout, or divergence between sensors
are the signals that indicate problems before they become failures.

This project, `ptat-monitor`, consumes deterministic PTAT datasets produced by
`ptat-sim` and runs configurable monitoring checks over those readings.
It exists so downstream agent-assigned tasks can be evaluated against a stable
monitoring boundary rather than a live sensor system.

## PTAT for Agent Evaluation

PTAT was chosen as the reference domain for agent task assignment because:

- Deterministic physics (linear relationship, closed-form formula)
- Five well-defined anomaly types that are realistic and distinct
- Dual output (temperature AND frequency) requires the agent to understand the domain, not just pattern-match
- None as a valid signal value (dropout) is a common source of consumer bugs
- Multi-sensor scenarios require reasoning about relationships between streams

This PTAT profile makes it hard to fake understanding.
An agent that doesn't read SKILL.md will get it wrong in detectable ways.

## Upstream Inputs

`ptat-monitor` consumes reference datasets synced from `ptat-sim`.
The synced files are treated as upstream inputs, not monitor-owned data.

```text
ptat-sim/
  data/*.csv
  data/data_sets.toml
  data/ptat-sim-output.lock

ptat-monitor/
  reference/upstream/ptat-sim/data/
  reference/upstream/ptat-sim/ptat-sim-output.lock
  reference/upstream.lock
```

Implemented via a GH Sync action like
[sync-upstream.yml](https://github.com/structural-explainability/se-formal-contract/blob/main/.github/workflows/sync-upstream.yml) using:

- [sync_upstream.sh](https://github.com/structural-explainability/se-formal-contract/blob/main/.github/scripts/sync_upstream.sh)
- [update_lockfile](https://github.com/structural-explainability/se-formal-contract/blob/main/.github/scripts/update_lockfile.py)

## Scope: Included

A configurable monitoring service for
PTAT (Proportional To Absolute Temperature) reading datasets.

`ptat-monitor` consumes synced `ptat-sim` reference datasets from:

````text
reference/upstream/ptat-sim/data/

## Scope: Excluded

This repository does not generate PTAT simulation datasets.
Those are produced by `ptat-sim`.

This repository does not include live sensor integration,
hardware interfaces, dashboards, or MCP server behavior
unless added by a later design decision

## Quickstart

```shell
# reset uv cache only after suspected cache corruption or strange dependency errors
# uv cache clean

uv self update
uv python pin 3.15
uv sync --upgrade

uvx pre-commit install

git add -A
uvx pre-commit run --all-files
# repeat if changes were made
git add -A
uvx pre-commit run --all-files

# validate MANIFEST.toml
uv run adaptive-manifest validate --strict

# run cli
uv run ptat-monitor --help

# do chores
uv run python -m pyright
uv run python -m pytest
uv run python -m zensical build

# save progress
git add -A
git commit -m "update"
git push -u origin main
````

## Agent usage

Read [`SKILL.md`](SKILL.md) before generating any artifact that consumes this API.
Read [`DECISIONS.md`](DECISIONS.md) for design rationale.
Read [`AGENTS.md`](AGENTS.md) for workflow requirements.

## License

MIT 2026 [Adaptive Interfaces](https://github.com/adaptive-interfaces)
