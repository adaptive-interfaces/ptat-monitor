"""Command-line interface for ptat-monitor."""

from __future__ import annotations

import argparse
from pathlib import Path

from ptat_monitor.models import MonitorConfig
from ptat_monitor.monitor import monitor_batch


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        prog="ptat-monitor",
        description="Run PTAT monitoring checks against synced ptat-sim datasets",
    )
    parser.add_argument(
        "--input-dir",
        default="reference/upstream/ptat-sim/data",
        help="Directory containing synced ptat-sim reference datasets.",
    )
    parser.add_argument(
        "--output-dir",
        default="reports",
        help="Directory for monitor-owned report artifacts.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat monitor errors as a non-zero process exit.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the ptat-monitor CLI."""
    args = build_parser().parse_args(argv)
    config = MonitorConfig(
        input_dir=Path(args.input_dir),
        output_dir=Path(args.output_dir),
        strict=args.strict,
    )
    result = monitor_batch(config=config)
    print(f"ptat-monitor scaffold run: records_seen={result.metadata['records_seen']}")
    return 0 if result.ok or not config.strict else 1
