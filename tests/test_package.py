from __future__ import annotations

import ptat_monitor


def test_package_exports_monitor_batch() -> None:
    assert "monitor_batch" in ptat_monitor.__all__
