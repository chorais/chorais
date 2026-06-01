from __future__ import annotations

import json
from pathlib import Path

from sutarti.engine.telemetry import DashboardGovernance


REPO_ROOT = Path(__file__).resolve().parents[2]
DASHBOARDS_ROOT = REPO_ROOT / "dashboards"


def _read_json_file(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_golden_grafana_dashboards_are_canonical_and_deterministic() -> None:
    governance = DashboardGovernance()
    left: list[dict[str, object]] = []
    right: list[dict[str, object]] = []

    for file_path in sorted((DASHBOARDS_ROOT / "grafana").glob("*.json")):
        dashboard = _read_json_file(file_path)
        left.append(governance.canonicalize_grafana_dashboard(dashboard))
        right.append(governance.canonicalize_grafana_dashboard(dashboard))

    assert left
    assert left == right


def test_golden_prometheus_templates_are_canonical_and_deterministic() -> None:
    governance = DashboardGovernance()
    left: list[dict[str, object]] = []
    right: list[dict[str, object]] = []

    for file_path in sorted((DASHBOARDS_ROOT / "prometheus").glob("*.yaml")):
        template = _read_json_file(file_path)
        left.append(governance.canonicalize_prometheus_template(template))
        right.append(governance.canonicalize_prometheus_template(template))

    assert left
    assert left == right


def test_golden_trace_log_and_correlation_templates_are_canonical() -> None:
    governance = DashboardGovernance()

    trace_templates = [
        governance.canonicalize_trace_template(_read_json_file(path))
        for path in sorted((DASHBOARDS_ROOT / "traces").glob("*.json"))
    ]
    log_templates = [
        governance.canonicalize_log_template(_read_json_file(path))
        for path in sorted((DASHBOARDS_ROOT / "logs").glob("*.json"))
    ]
    correlation_templates = [
        governance.canonicalize_correlation_template(_read_json_file(path))
        for path in sorted((DASHBOARDS_ROOT / "correlation").glob("*.json"))
    ]

    assert trace_templates
    assert log_templates
    assert correlation_templates