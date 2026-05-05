from __future__ import annotations

from ptat_monitor.monitor import monitor_batch


def test_monitor_batch_counts_records() -> None:
    result = monitor_batch(records=[{"sensor_id": "S01"}, {"sensor_id": "S02"}])

    assert result.ok is True
    assert result.metadata["records_seen"] == 2
    assert result.metadata["scaffold_phase"] == "commit-3"
