"""AL4-WP-5 (DEMO-AL:4 Capability Alignment) — Performance evidence surface.

AL4-WP-5, commissioned by AL4-WP-5-COMMISSION-01 under the FM-M7 model.
Acceptance criteria AL4-PERF-AC-1..8 are asserted here by name so the suite
is directly citable as Runtime Evidence for the completion package.

Surface under test: the evidence-based performance surface mounted on the
operator origin (sutarti/web/performance.py, GET /api/performance/summary).

Properties proven:

    AL4-PERF-AC-1  all displayed metrics derive from runtime evidence
                   (durations recomputed independently from recorded
                   started_at/completed_at; counts recomputed from state)
    AL4-PERF-AC-2  no simulator metrics are present (source scan + payload
                   inspection)
    AL4-PERF-AC-3  no mocked data is presented (source scan; unobserved
                   metrics render unknown, never zero-that-lies)
    AL4-PERF-AC-4  unknown remains available (fresh runtime, absent corpus,
                   unparsable timestamps all degrade to unknown)
    AL4-PERF-AC-5  every metric is traceable (derivation statements present;
                   trace corpus figures recomputed from real files)
    AL4-PERF-AC-6  route is READ-governed (published policy + 401
                   unauthenticated; no mutation pathway)
    AL4-PERF-AC-7  inherited invariants continue to pass (full inherited
                   suites run separately — see evidence bundle)
    AL4-PERF-AC-8  performance claims do not exceed evidence (unavailable
                   register declares latency/throughput/utilisation/
                   benchmark absence; no such figures appear elsewhere)

Hermetic: credential/policy/roles files under tmp; execution contexts
seeded through the runtime's real ``execute`` path plus deterministic
recorded-timestamp fixtures; trace corpus under tmp. The repository estate
is never written.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-5/
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

import bcrypt
import pytest
from fastapi.testclient import TestClient

import sutarti.web.performance as performance_module
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS, Permission
from sutarti.web.performance import build_performance_evidence

PASSWORD = "al4-operator-pass-123"

PERFORMANCE_ROUTE = ("GET", "/api/performance/summary")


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


def _client(env: Path, runtime: SutartiRuntime | None = None,
            traces_dir: Path | None = None) -> TestClient:
    app = create_sutarti_api(
        runtime or SutartiRuntime(node_id="sutarti-al5-test"),
        artifacts_dir=traces_dir if traces_dir else env / "traces",
        governance_dir=env / "fugue",
    )
    return TestClient(app)


def _login(client: TestClient) -> None:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text


def _seed_events(runtime: SutartiRuntime) -> None:
    """Seed real observability events through the runtime's own path."""
    runtime._log_event("startup", "runtime", "info", "node started")
    runtime._log_event("execution", "runtime", "info", "exec-0 started")
    runtime._log_event("execution", "runtime", "error", "exec-0 failed: boom")
    runtime._log_event("mesh", "presence", "warning", "peer flapped")


def _seed_completed_execution(
    runtime: SutartiRuntime,
    exec_id: str,
    started_at: str,
    completed_at: str,
) -> None:
    """Record an execution context with the exact shape the runtime writes.

    Mirrors SutartiRuntime.execute()'s completed-context shape so the
    surface is exercised against the real record structure.
    """
    runtime.active_executions[exec_id] = {
        "exec_id": exec_id,
        "node_id": runtime.node_id,
        "started_at": started_at,
        "chord_file": None,
        "parameters": {},
        "status": "completed",
        "result": {},
        "completed_at": completed_at,
    }


def _module_source() -> str:
    return Path(performance_module.__file__).read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# AL4-PERF-AC-1: all displayed metrics derive from runtime evidence
# ---------------------------------------------------------------------------


class TestMetricsDeriveFromEvidence:
    def test_durations_recomputed_from_recorded_timestamps(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac1")
        _seed_completed_execution(
            runtime, "exec-0", "2026-01-01T00:00:00", "2026-01-01T00:00:02"
        )
        _seed_completed_execution(
            runtime, "exec-1", "2026-01-01T00:10:00", "2026-01-01T00:10:06"
        )
        summary = build_performance_evidence(runtime)

        durations = summary["executions"]["durations"]
        # 2s and 6s observed — recomputed independently here.
        assert durations["observed_count"] == 2
        assert durations["min_seconds"] == 2.0
        assert durations["max_seconds"] == 6.0
        assert durations["mean_seconds"] == 4.0
        assert durations["last_seconds"] == 6.0

    def test_execution_counts_recomputed_from_state(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac1b")
        _seed_completed_execution(
            runtime, "exec-0", "2026-01-01T00:00:00", "2026-01-01T00:00:01"
        )
        runtime.active_executions["exec-running"] = {
            "exec_id": "exec-running",
            "started_at": datetime.utcnow().isoformat(),
            "status": "running",
        }
        summary = build_performance_evidence(runtime)

        assert summary["executions"]["started_total"] == runtime.execution_counter
        assert summary["executions"]["active"] == 1
        assert summary["executions"]["by_status"] == {"completed": 1, "running": 1}

    def test_real_execute_path_records_evidence(self, al4_env: Path) -> None:
        """A real (no-chord) execution records a completed context with
        timestamps; the surface must reflect it."""
        runtime = SutartiRuntime(node_id="sutarti-al5-ac1c")
        runtime.execute()  # real path: records started_at/completed_at
        summary = build_performance_evidence(runtime)
        assert summary["executions"]["started_total"] == 1
        assert summary["executions"]["durations"]["observed_count"] == 1

    def test_event_figures_recomputed_from_log(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac1d")
        _seed_events(runtime)
        summary = build_performance_evidence(runtime)
        timing = summary["observability_timing"]
        assert timing["events_total"] == len(runtime.observability_log) == 4
        assert timing["first_event_at"] == runtime.observability_log[0].timestamp
        assert timing["last_event_at"] == runtime.observability_log[-1].timestamp
        assert timing["events_last_hour"] == 4  # all just seeded


# ---------------------------------------------------------------------------
# AL4-PERF-AC-2 / AC-3: no simulator metrics; no mocked data
# ---------------------------------------------------------------------------


class TestNoSimulatorOrMockedData:
    @pytest.mark.parametrize(
        "forbidden_import",
        ["import simulator", "from simulator", "import mock", "from mock",
         "unittest.mock", "faker"],
    )
    def test_source_has_no_simulator_or_mock_imports(self, forbidden_import: str) -> None:
        assert forbidden_import not in _module_source()

    def test_payload_keys_never_declare_synthetic_values(self, al4_env: Path) -> None:
        """No payload key may present itself as a synthetic/simulated value —
        keys are checked structurally (declaration text about absence is
        expected and truthful)."""
        runtime = SutartiRuntime(node_id="sutarti-al5-ac2")
        _seed_completed_execution(
            runtime, "exec-0", "2026-01-01T00:00:00", "2026-01-01T00:00:02"
        )
        payload = build_performance_evidence(runtime)

        def walk(node: object) -> None:
            if isinstance(node, dict):
                for key, value in node.items():
                    lowered = key.lower()
                    for marker in ("simulated", "synthetic", "mock", "fabricated"):
                        assert marker not in lowered, key
                    walk(value)
            elif isinstance(node, list):
                for item in node:
                    walk(item)

        walk(payload)

    def test_no_caller_submitted_metrics_accepted(self, al4_env: Path) -> None:
        """Caller-submitted metrics are explicitly unauthorised; no POST
        surface may exist."""
        client = _client(al4_env, SutartiRuntime(node_id="sutarti-al5-ac2b"))
        _login(client)
        response = client.post(
            "/api/performance/summary",
            json={"metric_type": "latency", "value": 1.23},
        )
        assert response.status_code in (403, 405)


# ---------------------------------------------------------------------------
# AL4-PERF-AC-4: unknown remains available
# ---------------------------------------------------------------------------


class TestUnknownFallbacks:
    def test_fresh_runtime_reports_unknown_not_zero(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac4")
        summary = build_performance_evidence(runtime)

        assert summary["uptime_seconds"] == "unknown"  # never started
        durations = summary["executions"]["durations"]
        assert durations["observed_count"] == 0
        for stat in ("min_seconds", "max_seconds", "mean_seconds", "last_seconds"):
            assert durations[stat] == "unknown"
        assert summary["observability_timing"]["event_rate_per_minute_over_uptime"] == "unknown"
        assert summary["trace_corpus"]["available"] is False
        assert summary["trace_corpus"]["total_traces"] == "unknown"

    def test_running_executions_contribute_no_durations(self, al4_env: Path) -> None:
        """Running/failed contexts lack completed_at; no duration may be
        inferred for them."""
        runtime = SutartiRuntime(node_id="sutarti-al5-ac4b")
        runtime.active_executions["exec-r"] = {
            "exec_id": "exec-r",
            "started_at": datetime.utcnow().isoformat(),
            "status": "running",
        }
        summary = build_performance_evidence(runtime)
        assert summary["executions"]["durations"]["observed_count"] == 0
        assert summary["executions"]["durations"]["mean_seconds"] == "unknown"

    def test_unparsable_timestamps_degrade_to_unknown(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac4c")
        runtime.startup_time = "not-a-timestamp"
        runtime.active_executions["exec-bad"] = {
            "exec_id": "exec-bad",
            "started_at": "garbage",
            "completed_at": "also-garbage",
            "status": "completed",
        }
        summary = build_performance_evidence(runtime)
        assert summary["uptime_seconds"] == "unknown"
        assert summary["executions"]["durations"]["observed_count"] == 0


# ---------------------------------------------------------------------------
# AL4-PERF-AC-5: every metric is traceable
# ---------------------------------------------------------------------------


class TestTraceability:
    def test_derived_figures_carry_derivation_statements(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac5")
        _seed_events(runtime)
        summary = build_performance_evidence(runtime)
        timing = summary["observability_timing"]
        assert timing["events_last_hour_derivation"]
        assert timing["event_rate_derivation"]
        assert summary["executions"]["durations"]["derivation"]
        assert summary["source"] == "runtime_evidence"

    def test_trace_corpus_figures_recomputed_from_real_files(
        self, al4_env: Path, tmp_path: Path
    ) -> None:
        traces = tmp_path / "traces"
        traces.mkdir()
        (traces / "trace-a.json").write_text(
            json.dumps({"created_at": "2026-01-01T00:00:00Z", "artefact_kind": "test"})
        )
        (traces / "trace-b.json").write_text(
            json.dumps({"created_at": "2026-01-02T00:00:00Z", "artefact_kind": "test"})
        )
        summary = build_performance_evidence(
            SutartiRuntime(node_id="sutarti-al5-ac5b"), traces_dir=traces
        )
        corpus = summary["trace_corpus"]
        assert corpus["available"] is True
        assert corpus["total_traces"] == 2
        assert corpus["newest_created_at"] == "2026-01-02T00:00:00Z"

    def test_unparsable_trace_surfaced_not_masked(self, al4_env: Path, tmp_path: Path) -> None:
        traces = tmp_path / "traces"
        traces.mkdir()
        (traces / "good.json").write_text(json.dumps({"created_at": "2026-01-01T00:00:00Z"}))
        (traces / "corrupt.json").write_text("{not json")
        summary = build_performance_evidence(
            SutartiRuntime(node_id="sutarti-al5-ac5c"), traces_dir=traces
        )
        # Both real files counted; the corrupt one contributes no timestamp.
        assert summary["trace_corpus"]["total_traces"] == 2
        assert summary["trace_corpus"]["newest_created_at"] == "2026-01-01T00:00:00Z"

    def test_convergence_freshness_from_registry(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac5d")
        summary = build_performance_evidence(runtime)
        live = runtime.distributed_registry.get_convergence_status()
        expected = live.get("last_sync") or "unknown"
        assert summary["registry_convergence_freshness"] == expected


# ---------------------------------------------------------------------------
# AL4-PERF-AC-6: route is READ-governed
# ---------------------------------------------------------------------------


class TestReadGoverned:
    def test_route_classified_read(self) -> None:
        assert ROUTE_PERMISSIONS[PERFORMANCE_ROUTE] == Permission.READ

    def test_unauthenticated_request_rejected(self, al4_env: Path) -> None:
        client = _client(al4_env, SutartiRuntime(node_id="sutarti-al5-ac6"))
        response = client.get("/api/performance/summary")
        assert response.status_code == 401

    def test_authenticated_read_succeeds(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac6b")
        _seed_events(runtime)
        client = _client(al4_env, runtime)
        _login(client)
        response = client.get("/api/performance/summary")
        assert response.status_code == 200, response.text
        assert response.json()["source"] == "runtime_evidence"

    def test_published_policy_declares_read(self, al4_env: Path) -> None:
        client = _client(al4_env, SutartiRuntime(node_id="sutarti-al5-ac6c"))
        _login(client)
        policy = client.get("/api/security/policy").json()
        route_permissions = policy.get("route_permissions", {})
        assert route_permissions.get("GET /api/performance/summary") == Permission.READ.value

    def test_no_mutation_surface_in_module(self) -> None:
        source = _module_source()
        assert "app.post" not in source
        assert ".delete(" not in source


# ---------------------------------------------------------------------------
# AL4-PERF-AC-8: performance claims do not exceed evidence
# ---------------------------------------------------------------------------


class TestClaimsDoNotExceedEvidence:
    def test_unavailable_register_declares_producer_less_metrics(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al5-ac8")
        summary = build_performance_evidence(runtime)
        declared = {entry["metric"] for entry in summary["unavailable"]}
        assert {
            "latency_percentiles",
            "per_route_throughput",
            "resource_utilisation",
            "benchmark_results",
        } <= declared
        assert all(entry["reason"] for entry in summary["unavailable"])

    def test_rejected_metrics_appear_nowhere_in_payload(self, al4_env: Path) -> None:
        """Rejected rich-fabric metrics (R-5) must not appear as figures
        anywhere in the payload — not as zeros, not as summaries."""
        runtime = SutartiRuntime(node_id="sutarti-al5-ac8b")
        _seed_events(runtime)
        payload = build_performance_evidence(runtime)

        def keys_of(node: object) -> set[str]:
            found: set[str] = set()
            if isinstance(node, dict):
                for key, value in node.items():
                    found.add(key.lower())
                    found |= keys_of(value)
            elif isinstance(node, list):
                for item in node:
                    found |= keys_of(item)
            return found

        all_keys = keys_of(payload)
        for rejected in (
            "routing_latency", "schema_validation_time",
            "certification_validation_time", "fastlane_hit_rate",
            "error_rate", "cpu", "memory",
        ):
            assert rejected not in all_keys

    def test_no_derived_rate_without_uptime_evidence(self, al4_env: Path) -> None:
        """An event rate cannot be claimed without uptime evidence."""
        runtime = SutartiRuntime(node_id="sutarti-al5-ac8c")
        _seed_events(runtime)  # events exist, but runtime never started
        summary = build_performance_evidence(runtime)
        assert summary["uptime_seconds"] == "unknown"
        assert summary["observability_timing"]["event_rate_per_minute_over_uptime"] == "unknown"
