"""Typed monitor result objects for ptat-monitor."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class MonitorConfig:
    """Configuration for a PTAT monitoring run."""

    input_dir: Path = Path("reference/upstream/ptat-sim/data")
    output_dir: Path = Path("reports")
    strict: bool = False


@dataclass(frozen=True)
class AnomalyFinding:
    """One downstream monitor finding."""

    code: str
    message: str
    source: str | None = None
    severity: str = "info"


@dataclass(frozen=True)
class MonitoringResult:
    """Result returned by the monitor boundary."""

    config: MonitorConfig
    findings: tuple[AnomalyFinding, ...] = field(default_factory=tuple)
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        """Return true when no error-severity findings were reported."""
        return all(finding.severity != "error" for finding in self.findings)
