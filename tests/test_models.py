from __future__ import annotations

from ptat_monitor.models import AnomalyFinding, MonitorConfig, MonitoringResult


def test_monitoring_result_ok_when_no_error_findings() -> None:
    result = MonitoringResult(config=MonitorConfig())

    assert result.ok is True


def test_monitoring_result_not_ok_for_error_finding() -> None:
    result = MonitoringResult(
        config=MonitorConfig(),
        findings=(AnomalyFinding(code="E001", message="example", severity="error"),),
    )

    assert result.ok is False
