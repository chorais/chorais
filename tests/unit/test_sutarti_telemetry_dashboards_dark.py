from __future__ import annotations

import pytest

from sutarti.engine.telemetry import DashboardGovernance, DashboardGovernanceError


def test_dark_invalid_dashboard_name_rejected() -> None:
    governance = DashboardGovernance()

    with pytest.raises(DashboardGovernanceError) as exc:
        governance.canonicalize_grafana_dashboard(
            {
                "dashboard_name": "sutarti-engine",
                "panels": [
                    {
                        "panel_id": 1,
                        "title": "invalid name",
                        "query_templates": ["sum(sutarti_engine_events_total)"],
                        "layout": {"x": 0, "y": 0, "w": 12, "h": 8},
                    }
                ],
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-DB-GOV-NAMING"


def test_dark_nondeterministic_query_token_rejected() -> None:
    governance = DashboardGovernance()

    with pytest.raises(DashboardGovernanceError) as exc:
        governance.canonicalize_prometheus_template(
            {
                "panel_set": "engine",
                "privacy": {"mode": "public", "exported": True},
                "panels": [
                    {
                        "metric": "engine_events",
                        "query": "sum(sutarti_engine_events_total) + rand()",
                        "kind": "counter",
                        "labels": {"subsystem": "engine"},
                    }
                ],
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-DB-GOV-QUERY"


def test_dark_private_leakage_rejected() -> None:
    governance = DashboardGovernance()

    with pytest.raises(DashboardGovernanceError) as exc:
        governance.canonicalize_log_template(
            {
                "template_name": "sutarti_engine_logs",
                "privacy": {"mode": "public", "exported": True},
                "filters": {"subsystem": ["engine"]},
                "fields": ["event_id", "secret_token"],
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-DB-GOV-PRIVACY"


def test_dark_broken_correlation_edge_rejected() -> None:
    governance = DashboardGovernance()

    with pytest.raises(DashboardGovernanceError) as exc:
        governance.canonicalize_correlation_template(
            {
                "template_name": "sutarti_engine_correlation",
                "privacy": {"mode": "public", "exported": True},
                "nodes": [{"node_id": "execution", "kind": "execution", "key": "execution_id"}],
                "edges": [{"source": "execution", "target": "trace", "relation": "emits"}],
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-DB-GOV-CORRELATION"