"""AL5-WP-2 (DEMO-ALIGNMENT / DEMO-AL:5) — Demonstration Readiness Corrections.

Commission: AL5-WP2-COMMISSION-01. Proving tests for the corrective scope:

    Group A (Shutdown Journey)
        R-01  ``sutarti stop`` targets /api/shutdown directly
        R-02  /api/shutdown terminates the uvicorn server process
        R-08/R-10  documentation alignment (verified in evidence captures)
    Group B (Runtime Evidence Parity)
        R-03  runtime-mediated chord execution persists chord_run_trace
              evidence equivalent to the CLI ``chord run`` path
    Group C (State Truthfulness)
        R-04  "active_executions" counts genuinely running executions only
        R-05  registry CLI reports truthful exit codes on error payloads
        R-06  ``cognition inspect personas`` reflects the executing stdlib
              actor source
        R-07  /api/presence renders live health, not a stale snapshot

Every correction is proven against the real runtime surfaces; no fabricated
evidence, no capability reduction (AL3-P12).

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP2/AL5-WP2-EVIDENCE.md
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import bcrypt
import httpx
import pytest
from fastapi.testclient import TestClient

from sutarti.cli.client import SutartiClient
from sutarti.runtime.core import HealthStatus, SutartiRuntime
from sutarti.web.api import create_sutarti_api

PASSWORD = "al5wp2-proving-pass-123"


# ---------------------------------------------------------------------------
# Harness (hermetic — mirrors AL3-WP-3 token-mechanism suite)
# ---------------------------------------------------------------------------


@pytest.fixture()
def token_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    monkeypatch.setenv("SUTARTI_API_TOKENS_FILE", str(tmp_path / "api_tokens.json"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    return tmp_path


def _client(env: Path, runtime: SutartiRuntime | None = None) -> TestClient:
    runtime = runtime or SutartiRuntime(node_id="sutarti-al5wp2-proving")
    app = create_sutarti_api(runtime, artifacts_dir=env)
    return TestClient(app)


def _issue(client: TestClient) -> str:
    response = client.post(
        "/auth/token", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text
    return response.json()["token"]


# ---------------------------------------------------------------------------
# R-01 — sutarti stop targets the authoritative /api/shutdown surface
# ---------------------------------------------------------------------------


def test_r01_client_shutdown_posts_directly():
    """The stop journey calls /api/shutdown directly — not through the
    cluster proxy (which 404s for peer 'local' in standalone mode)."""
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        seen["method"] = request.method
        return httpx.Response(200, json={"status": "shutting_down"})

    client = SutartiClient(
        "http://testserver", transport=httpx.MockTransport(handler)
    )
    result = client.shutdown()
    client.close()

    assert seen["path"] == "/api/shutdown"
    assert seen["method"] == "POST"
    assert result == {"status": "shutting_down"}


def test_r01_client_shutdown_reports_http_errors_truthfully():
    """HTTP authority denials surface as structured error payloads (the CLI
    maps them to exit 1) — no fabricated success."""

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            403, json={"detail": {"required_permission": "admin_action"}}
        )

    client = SutartiClient(
        "http://testserver", transport=httpx.MockTransport(handler)
    )
    result = client.shutdown()
    client.close()

    assert result["error"] == "HTTP 403"
    assert result["status_code"] == 403


def test_r01_client_shutdown_reports_connect_errors_truthfully():
    def handler(request: httpx.Request) -> httpx.Response:  # pragma: no cover
        raise AssertionError("no request expected")

    client = SutartiClient(
        "http://127.0.0.1:1", transport=httpx.MockTransport(handler)
    )
    result = client.shutdown()
    client.close()
    assert "error" in result


# ---------------------------------------------------------------------------
# R-02 — /api/shutdown terminates the server process
# ---------------------------------------------------------------------------


def test_r02_shutdown_signals_uvicorn_server(token_env: Path):
    """After runtime teardown, the governed shutdown surface sets
    should_exit on the uvicorn server handle installed by ``sutarti start``.
    Without a handle (TestClient apps) the signal is a truthful no-op."""

    class _FakeServer:
        def __init__(self) -> None:
            self.should_exit = False

    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r02")
    app = create_sutarti_api(runtime, artifacts_dir=token_env)
    fake_server = _FakeServer()
    app.state.uvicorn_server = fake_server
    client = TestClient(app)

    token = _issue(client)
    response = client.post("/api/shutdown", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200, response.text
    assert response.json()["status"] == "shutting_down"
    assert fake_server.should_exit is True
    # Real runtime teardown happened too — not a signal-only fake.
    assert runtime.health_status == HealthStatus.SHUTTING_DOWN


def test_r02_shutdown_without_server_handle_is_noop(token_env: Path):
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r02b")
    client = _client(token_env, runtime)
    token = _issue(client)
    response = client.post("/api/shutdown", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200, response.text
    assert runtime.health_status == HealthStatus.SHUTTING_DOWN


# ---------------------------------------------------------------------------
# R-03 — runtime-mediated execution persists CLI-equivalent run evidence
# ---------------------------------------------------------------------------

_CHORD_SOURCE = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > OneStage@1.0.0 {
  stage Start {
    tool bootstrap(mode: "safe")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


def test_r03_runtime_execute_persists_chord_run_evidence(
    token_env: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """/api/execute over a chord file persists the same chord_run_trace
    artefact kind the CLI ``chord run`` path persists (AL3-WP-3 Stream B
    evidence writer), into the shared trace corpus."""
    from chord.bootstrap import run_chord as run_chord_module

    chord_path = tmp_path / "al5wp2-evidence.chord"
    chord_path.write_text(_CHORD_SOURCE, encoding="utf-8")
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(
        "chord.test_runner.evidence.DEFAULT_EVIDENCE_DIR", evidence_dir
    )

    runtime = SutartiRuntime(
        node_id="sutarti-al5wp2-r03", chorais_runtime_hub=object()
    )
    result = runtime.execute(chord_file=str(chord_path), query="evidence parity")

    assert result["status"] == "completed"
    artefact_path = result.get("trace_artefact")
    assert artefact_path is not None, "runtime-mediated execution must persist evidence"
    artefact = json.loads(Path(artefact_path).read_text(encoding="utf-8"))
    assert artefact["artefact_kind"] == "chord_run_trace"
    assert artefact["actor_reference"] == str(chord_path)
    assert artefact["runtime_result"]["status"] in {"terminated", "success"}
    # CLI-path parity: the digest key the replay stage computes is present.
    assert "runtime_canonical_digest" in artefact["trace_hashes"]


def test_r03_evidence_persistence_failure_is_truthful(
    token_env: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """If evidence persistence fails, the execution still completes and the
    result reports trace_artefact: None — no fabricated artefact path."""
    from chord.bootstrap import run_chord as run_chord_module

    chord_path = tmp_path / "al5wp2-evidence-fail.chord"
    chord_path.write_text(_CHORD_SOURCE, encoding="utf-8")

    def _broken_persist(*args, **kwargs):
        raise OSError("disk unavailable")

    monkeypatch.setattr(
        "chord.test_runner.evidence.persist_run_evidence", _broken_persist
    )

    runtime = SutartiRuntime(
        node_id="sutarti-al5wp2-r03b", chorais_runtime_hub=object()
    )
    result = runtime.execute(chord_file=str(chord_path), query="truthful absence")
    assert result["status"] == "completed"
    assert result["trace_artefact"] is None


# ---------------------------------------------------------------------------
# R-04 — "active_executions" counts genuinely running executions
# ---------------------------------------------------------------------------


def _seed_execution_states(runtime: SutartiRuntime) -> None:
    runtime.active_executions["exec-running"] = {
        "exec_id": "exec-running",
        "status": "running",
        "started_at": "2026-11-24T00:00:00",
    }
    runtime.active_executions["exec-done"] = {
        "exec_id": "exec-done",
        "status": "completed",
        "started_at": "2026-11-24T00:00:00",
    }
    runtime.active_executions["exec-failed"] = {
        "exec_id": "exec-failed",
        "status": "failed",
        "started_at": "2026-11-24T00:00:00",
    }


def test_r04_runtime_active_execution_count_excludes_terminal_records():
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r04")
    _seed_execution_states(runtime)
    # Completed/failed records are retained as performance evidence
    # (sutarti/web/performance.py derives metrics from them) — the ACTIVE
    # count must reflect only genuinely running executions.
    assert len(runtime.active_executions) == 3
    assert runtime.active_execution_count() == 1


def test_r04_health_reports_running_count():
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r04b")
    runtime.health_status = HealthStatus.HEALTHY
    _seed_execution_states(runtime)
    health = runtime.get_health()
    assert health["active_executions"] == 1


def test_r04_diagnostics_and_telemetry_report_running_count(token_env: Path):
    from sutarti.web import telemetry as telemetry_module

    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r04c")
    runtime.health_status = HealthStatus.HEALTHY
    _seed_execution_states(runtime)

    state = telemetry_module._execution_state(runtime)
    assert state["active"] == 1
    assert state["started_total"] == runtime.execution_counter

    client = _client(token_env, runtime)
    token = _issue(client)
    response = client.get(
        "/api/diagnostics", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200, response.text
    assert response.json()["active_executions"] == 1


def test_r04_presence_node_reports_running_count(token_env: Path):
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r04d")
    runtime.health_status = HealthStatus.HEALTHY
    _seed_execution_states(runtime)
    client = _client(token_env, runtime)
    token = _issue(client)
    response = client.get(
        f"/api/presence/nodes/{runtime.node_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200, response.text
    assert response.json()["node_runtime_state"]["active_executions"] == 1


# ---------------------------------------------------------------------------
# R-05 — registry CLI exit codes are truthful
# ---------------------------------------------------------------------------


class _StubClient:
    """Stub standing in for SutartiClient inside CLI-command tests."""

    def __init__(self, results: dict[str, dict]) -> None:
        self._results = results

    def is_server_running(self) -> bool:
        return True

    def registry_snapshot(self, output_file=None):
        return self._results["snapshot"]

    def registry_merge(self, snapshot_file):
        return self._results["merge"]

    def registry_export(self, object_type=None):
        return self._results["export"]

    def shutdown(self):
        return self._results["shutdown"]

    def close(self):
        pass


def _registry_args(command: str) -> argparse.Namespace:
    return argparse.Namespace(registry_command=command, output="text")


def _patch_authed_client(monkeypatch: pytest.MonkeyPatch, stub: _StubClient) -> None:
    import sutarti.cli.main as cli_main

    monkeypatch.setattr(cli_main, "_authed_client", lambda args: stub)


def test_r05_registry_export_501_fails_command(monkeypatch: pytest.MonkeyPatch):
    """The truthful 501 signal (AD-DEMO-AL2-COMPOSITE-01 Q4) must exit 1 —
    printing the error and exiting 0 claimed success without work performed."""
    stub = _StubClient(
        {
            "snapshot": {"status": "ok"},
            "merge": {"error": "HTTP 501", "detail": "not_implemented"},
            "export": {"error": "HTTP 501", "detail": "not_implemented"},
            "shutdown": {},
        }
    )
    _patch_authed_client(monkeypatch, stub)
    from sutarti.cli.main import _cmd_registry

    assert _cmd_registry(_registry_args("export")) == 1
    assert _cmd_registry(_registry_args("merge")) == 1


def test_r05_registry_snapshot_success_exits_zero(monkeypatch: pytest.MonkeyPatch):
    stub = _StubClient(
        {
            "snapshot": {"snapshot": {}, "converged": True},
            "merge": {},
            "export": {},
            "shutdown": {},
        }
    )
    _patch_authed_client(monkeypatch, stub)
    from sutarti.cli.main import _cmd_registry

    assert _cmd_registry(_registry_args("snapshot")) == 0


def test_r05_stop_error_payload_fails_command(monkeypatch: pytest.MonkeyPatch):
    stub = _StubClient({"shutdown": {"error": "HTTP 503", "detail": "busy"}})
    _patch_authed_client(monkeypatch, stub)
    from sutarti.cli.main import _cmd_stop

    assert _cmd_stop(argparse.Namespace(output="text")) == 1


def test_r05_stop_success_exits_zero(monkeypatch: pytest.MonkeyPatch):
    stub = _StubClient(
        {"shutdown": {"status": "shutting_down", "node_id": "n1"}}
    )
    _patch_authed_client(monkeypatch, stub)
    from sutarti.cli.main import _cmd_stop

    assert _cmd_stop(argparse.Namespace(output="text")) == 0


# ---------------------------------------------------------------------------
# R-06 — cognition inspect personas reflects the executing actor source
# ---------------------------------------------------------------------------


def test_r06_inspect_augmentation_reports_stdlib_scope():
    from chorais.cli.cognition_integration import _augment_snapshot_with_stdlib_scope

    snapshot = {
        "snapshot_kind": "persona",
        "payload": {"category": "personas", "entry_count": 0, "entries": []},
    }
    augmented = _augment_snapshot_with_stdlib_scope(snapshot, kind="persona")
    scope = augmented["payload"]["stdlib_scope"]
    assert scope["entry_count"] > 0
    ids = {entry["id"] for entry in scope["entries"]}
    # The default persona reference (analyst@1.0.0) resolves to the stdlib
    # core.Analyst — the actor source cognition run actually executes.
    assert "core.Analyst@1.0" in ids
    assert all(entry["source"] == "stdlib" for entry in scope["entries"])
    # The hub snapshot itself is not mutated (deep copy).
    assert "stdlib_scope" not in snapshot["payload"]


def test_r06_inspect_personas_end_to_end(capsys: pytest.CaptureFixture):
    from chorais.cli.cognition_integration import handle_cognition_inspect

    args = argparse.Namespace(artifact="personas")
    exit_code = handle_cognition_inspect(args)
    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["payload"]["entry_count"] == 0  # hub-registered: truthfully 0
    scope = payload["payload"]["stdlib_scope"]
    assert scope["entry_count"] > 0
    assert "core.Analyst@1.0" in {entry["id"] for entry in scope["entries"]}
    assert "resolution_note" in payload["payload"]


def test_r06_inspect_missing_stdlib_dir_is_truthful(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
):
    from chorais.cli import cognition_integration as ci

    monkeypatch.setenv("CHORAIS_STD_DIR", str(tmp_path / "missing"))
    snapshot = {
        "snapshot_kind": "persona",
        "payload": {"category": "personas", "entry_count": 0, "entries": []},
    }
    augmented = ci._augment_snapshot_with_stdlib_scope(snapshot, kind="persona")
    scope = augmented["payload"]["stdlib_scope"]
    assert scope["entry_count"] == 0
    assert scope["entries"] == []
    assert "error" in scope


# ---------------------------------------------------------------------------
# R-07 — /api/presence renders live health, not the stale snapshot
# ---------------------------------------------------------------------------


def test_r07_presence_reports_live_health(token_env: Path):
    """RuntimePresence is captured before health_status reaches HEALTHY, so
    the stored snapshot says "initializing" forever. The presence surface
    must present the live runtime value while /api/health reports healthy."""
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r07")
    # Presence snapshot captured at construction: health "initializing".
    assert runtime.presence.health_status == "initializing"
    runtime.health_status = HealthStatus.HEALTHY

    client = _client(token_env, runtime)
    token = _issue(client)
    response = client.get(
        "/api/presence", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["health_status"] == "healthy"
    # The stored snapshot is untouched (no mutation-on-read regression).
    assert runtime.presence.health_status == "initializing"

    # Agreement with the health surface (the R-07 mismatch is closed).
    health = client.get("/api/health").json()
    assert health["health_status"] == body["health_status"]


def test_r07_presence_shutting_down_is_live(token_env: Path):
    runtime = SutartiRuntime(node_id="sutarti-al5wp2-r07b")
    client = _client(token_env, runtime)
    token = _issue(client)
    runtime.health_status = HealthStatus.SHUTTING_DOWN
    response = client.get(
        "/api/presence", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200, response.text
    assert response.json()["health_status"] == "shutting_down"
