"""AL4-WP-1 (DEMO-AL:4 Capability Alignment) — Telemetry surface suite.

AL4-WP-1, commissioned by AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §8 under the
FM-M7 model. Acceptance criteria AL4-T1..T6 are asserted here by name so
the suite is directly citable as Runtime Evidence for the completion
package.

Surface under test: the truthful telemetry aggregation view mounted on
the operator origin (sutarti/web/telemetry.py, GET /api/telemetry/summary).

Properties proven:

    AL4-T1  telemetry data originates from runtime state (aggregates
            recomputed independently and required to match exactly)
    AL4-T2  no fabricated telemetry exists (no inferred failure counts,
            no unobserved coverage claims, engine estate reported
            not-wired rather than substituted)
    AL4-T3  live observability signals are visible through governed
            pathways (authenticated GET reflects real seeded events;
            live-feed wiring is observable)
    AL4-T4  telemetry routes participate in established authorisation
            controls (401 unauthenticated; classified READ in the
            published ROUTE_PERMISSIONS / policy map)
    AL4-T5  Unknown remains the fallback state where evidence is absent
    AL4-T6  recovery improves operator visibility (type/level/component
            breakdowns and execution totals not available from the raw
            event tail)

Hermetic: credential/policy/roles files under tmp; the runtime is
seeded only through its real ``_log_event`` path. The repository estate
is never written.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-1/
"""

from __future__ import annotations

from pathlib import Path

import bcrypt
import pytest
from fastapi.testclient import TestClient

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS, Permission
from sutarti.web.telemetry import build_telemetry_summary

PASSWORD = "al4-operator-pass-123"

TELEMETRY_ROUTE = ("GET", "/api/telemetry/summary")


@pytest.fixture()
def al4_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Hermetic credential/policy/roles estate for the operator origin."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    (tmp_path / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
    )
    return tmp_path


def _client(env: Path, runtime: SutartiRuntime | None = None) -> TestClient:
    app = create_sutarti_api(
        runtime or SutartiRuntime(node_id="sutarti-al4-test"),
        artifacts_dir=env / "traces",
        governance_dir=env / "fugue",
    )
    return TestClient(app)


def _login(client: TestClient) -> None:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text


def _seed(runtime: SutartiRuntime) -> None:
    """Seed real observability events through the runtime's own path."""
    runtime._log_event("startup", "runtime", "info", "node started")
    runtime._log_event("execution", "runtime", "info", "exec-1 started")
    runtime._log_event("error", "runtime", "error", "exec-1 failed: boom")
    runtime._log_event("mesh", "presence", "warning", "peer flapped")


# ---------------------------------------------------------------------------
# AL4-T1: telemetry data originates from runtime state
# ---------------------------------------------------------------------------


class TestTelemetryOriginatesFromRuntimeState:
    def test_counts_match_direct_recomputation(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t1")
        _seed(runtime)
        summary = build_telemetry_summary(runtime)

        events = runtime.observability_log
        assert summary["observability"]["total_events"] == len(events) == 4
        assert summary["observability"]["by_event_type"] == {
            "error": 1,
            "execution": 1,
            "mesh": 1,
            "startup": 1,
        }
        assert summary["observability"]["by_level"] == {
            "error": 1,
            "info": 2,
            "warning": 1,
        }
        assert summary["observability"]["by_component"] == {
            "presence": 1,
            "runtime": 3,
        }
        assert summary["observability"]["last_event_at"] == events[-1].timestamp

    def test_node_and_health_from_runtime(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t1b")
        summary = build_telemetry_summary(runtime)
        assert summary["node_id"] == runtime.node_id
        assert summary["health_status"] == runtime.get_health()["health_status"]

    def test_execution_totals_from_direct_state(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t1c")
        summary = build_telemetry_summary(runtime)
        assert summary["executions"]["started_total"] == runtime.execution_counter == 0
        assert summary["executions"]["active"] == len(runtime.active_executions) == 0
        assert summary["executions"]["source"] == "runtime_state"


# ---------------------------------------------------------------------------
# AL4-T2: no fabricated telemetry exists
# ---------------------------------------------------------------------------


class TestNoFabricatedTelemetry:
    def test_engine_estate_reported_not_wired(self, al4_env: Path) -> None:
        """The engine telemetry subsystem exists as code but no engine is
        reachable from the origin: the surface must declare that absence
        rather than substitute metrics (DA-P1)."""
        summary = build_telemetry_summary(SutartiRuntime(node_id="sutarti-al4-t2a"))
        engine = summary["engine_telemetry"]
        assert engine["present_at_origin"] is False
        assert engine["state"] == "unknown"
        assert "not wired" in engine["reason"]
        assert engine["authority"]

    def test_no_inferred_failure_or_success_counts(self, al4_env: Path) -> None:
        """Failure/success totals derived by parsing event message text
        would be inference; the summary must carry none."""
        runtime = SutartiRuntime(node_id="sutarti-al4-t2b")
        _seed(runtime)
        summary = build_telemetry_summary(runtime)
        assert "failed_total" not in summary["executions"]
        assert "completed_total" not in summary["executions"]
        assert set(summary["executions"]) == {"source", "started_total", "active"}

    def test_every_aggregate_key_is_runtime_backed(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t2c")
        _seed(runtime)
        summary = build_telemetry_summary(runtime)
        assert summary["source"] == "runtime_state"
        assert summary["observability"]["source"] == "runtime_state"
        # Only observed event values may appear in breakdowns.
        observed_types = {e.event_type for e in runtime.observability_log}
        observed_levels = {e.level for e in runtime.observability_log}
        observed_components = {e.component for e in runtime.observability_log}
        assert set(summary["observability"]["by_event_type"]) == observed_types
        assert set(summary["observability"]["by_level"]) == observed_levels
        assert set(summary["observability"]["by_component"]) == observed_components

    def test_uptime_never_fabricated_without_startup(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t2d")
        assert runtime.startup_time is None
        summary = build_telemetry_summary(runtime)
        assert summary["uptime_seconds"] == "unknown"


# ---------------------------------------------------------------------------
# AL4-T3: live observability signals visible through governed pathways
# ---------------------------------------------------------------------------


class TestLiveSignalsThroughGovernedPathways:
    def test_summary_reflects_real_events_over_http(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t3a")
        runtime._log_event("startup", "runtime", "info", "node started")
        client = _client(al4_env, runtime)
        _login(client)
        before = client.get("/api/telemetry/summary").json()
        assert before["observability"]["total_events"] == 1
        runtime._log_event("execution", "runtime", "info", "exec-live started")
        after = client.get("/api/telemetry/summary").json()
        assert after["observability"]["total_events"] == (
            before["observability"]["total_events"] + 1
        )
        assert after["observability"]["by_event_type"]["execution"] == (
            before["observability"]["by_event_type"].get("execution", 0) + 1
        )

    def test_live_feed_wiring_is_observable(self, al4_env: Path) -> None:
        """The live bridge registers a real observability callback at
        construction; the summary exposes that wiring truthfully."""
        runtime = SutartiRuntime(node_id="sutarti-al4-t3b")
        client = _client(al4_env, runtime)
        _login(client)
        body = client.get("/api/telemetry/summary").json()
        assert body["observability"]["live_feed_subscribers"] == len(
            runtime.observability_callbacks
        )
        assert body["observability"]["live_feed_subscribers"] >= 1

    def test_raw_tail_route_remains_available(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-t3c")
        runtime._log_event("startup", "runtime", "info", "node started")
        client = _client(al4_env, runtime)
        _login(client)
        response = client.get("/api/observe", params={"tail": 10})
        assert response.status_code == 200
        assert response.json()["event_count"] == 1


# ---------------------------------------------------------------------------
# AL4-T4: telemetry routes participate in authorisation controls
# ---------------------------------------------------------------------------


class TestTelemetryAuthorisation:
    def test_unauthenticated_request_refused(self, al4_env: Path) -> None:
        client = _client(al4_env)
        response = client.get("/api/telemetry/summary")
        assert response.status_code == 401

    def test_route_classified_read_in_published_map(self, al4_env: Path) -> None:
        assert ROUTE_PERMISSIONS[TELEMETRY_ROUTE] is Permission.READ
        assert ROUTE_PERMISSIONS[TELEMETRY_ROUTE].value == "read"
        client = _client(al4_env)
        _login(client)
        published = client.get("/api/security/policy").json()["route_permissions"]
        assert published[f"{TELEMETRY_ROUTE[0]} {TELEMETRY_ROUTE[1]}"] == "read"

    def test_no_mutation_pathway_on_surface(self, al4_env: Path) -> None:
        """GET-only surface: no POST/PUT/DELETE route exists for the
        telemetry path (T-5 posture inherited from DPI-WP-1)."""
        client = _client(al4_env)
        _login(client)
        for method in ("post", "put", "delete", "patch"):
            # 403: the authorisation middleware refuses unclassified methods
            # outright — stronger than a bare 405 from routing.
            assert client.request(
                method, "/api/telemetry/summary"
            ).status_code in (403, 405)


# ---------------------------------------------------------------------------
# AL4-T5: Unknown is the fallback where evidence is absent
# ---------------------------------------------------------------------------


class TestUnknownFallback:
    def test_fresh_runtime_reports_unknown_not_zero_history(self, al4_env: Path) -> None:
        """A fresh runtime has no event history: last_event_at is Unknown;
        the engine estate is Unknown; uptime is Unknown."""
        client = _client(al4_env, SutartiRuntime(node_id="sutarti-al4-t5a"))
        _login(client)
        body = client.get("/api/telemetry/summary").json()
        assert body["uptime_seconds"] == "unknown"
        assert body["observability"]["last_event_at"] == "unknown"
        assert body["observability"]["total_events"] == 0
        assert body["observability"]["by_event_type"] == {}
        assert body["engine_telemetry"]["state"] == "unknown"


# ---------------------------------------------------------------------------
# AL4-T6: recovery demonstrably improves operator visibility
# ---------------------------------------------------------------------------


class TestOperatorVisibilityImproved:
    def test_breakdowns_absent_from_raw_tail_are_available(self, al4_env: Path) -> None:
        """The raw /api/observe tail cannot answer 'what has this node
        been doing'; the summary adds truthful type/level/component
        breakdowns, execution totals and uptime posture."""
        runtime = SutartiRuntime(node_id="sutarti-al4-t6a")
        _seed(runtime)
        client = _client(al4_env, runtime)
        _login(client)

        tail = client.get("/api/observe", params={"tail": 2}).json()
        assert tail["event_count"] == 2  # tail cannot see the whole history
        summary = client.get("/api/telemetry/summary").json()
        assert summary["observability"]["total_events"] == 4
        assert summary["observability"]["by_event_type"]["startup"] == 1
        assert summary["observability"]["by_level"]["error"] == 1
        assert summary["observability"]["by_component"]["presence"] == 1
        assert summary["executions"]["started_total"] == runtime.execution_counter
        assert summary["uptime_seconds"] == "unknown"  # truthful, not invented
