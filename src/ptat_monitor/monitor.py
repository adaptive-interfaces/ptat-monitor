"""Monitoring boundary stubs for ptat-monitor."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from ptat_monitor.models import MonitorConfig, MonitoringResult


def monitor_batch(
    records: Iterable[dict[str, Any]] | None = None,
    config: MonitorConfig | None = None,
) -> MonitoringResult:
    """Run the scaffold monitor boundary over an iterable of reading records.

    This Commit 3 scaffold intentionally returns an empty finding set.
    Project-specific monitoring logic is deferred to a later commit.
    """
    active_config = config or MonitorConfig()
    count = 0 if records is None else sum(1 for _ in records)
    return MonitoringResult(
        config=active_config,
        findings=(),
        metadata={"records_seen": count, "scaffold_phase": "commit-3"},
    )
