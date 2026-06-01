from __future__ import annotations

import json
from pathlib import Path

from sutarti.engine.telemetry import DashboardGovernance


REPO_ROOT = Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_fastlane_minimal_grafana_dashboard_determinism_check() -> None:
    governance = DashboardGovernance()
    dashboard = _load_json(REPO_ROOT / "dashboards" / "grafana" / "sutarti_engine.json")

    left = governance.canonicalize_grafana_dashboard(dashboard)
    right = governance.canonicalize_grafana_dashboard(dashboard)

    assert left == right
    assert len(left["panels"]) >= 4


def test_fastlane_minimal_prometheus_template_determinism_check() -> None:
    governance = DashboardGovernance()
    template = _load_json(REPO_ROOT / "dashboards" / "prometheus" / "sutarti_engine.yaml")

    left = governance.canonicalize_prometheus_template(template)
    right = governance.canonicalize_prometheus_template(template)

    assert left == right
    assert len(left["panels"]) >= 3


def test_fastlane_minimal_correlation_template_check() -> None:
    governance = DashboardGovernance()
    template = _load_json(REPO_ROOT / "dashboards" / "correlation" / "sutarti_engine_correlation.json")

    canonical = governance.canonicalize_correlation_template(template)

    assert canonical["template_name"] == "sutarti_engine_correlation"
    assert len(canonical["nodes"]) >= 4