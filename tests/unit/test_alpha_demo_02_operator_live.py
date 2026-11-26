"""ALPHA-DEMO:2 (AD2-WP3-OPS) — operator live surfaces suite.

Tranche: ALPHA-DEMO:2 — Implementation and Demonstration Integration.
Work packages: WP3.1 Presence Runtime Activation, WP3.2 Live Event
Production, WP3.4 Operator Execution Traceability.

Validated against the real sutarti process (the operator demonstration
backend): every observed value originates from real execution state or
real runtime state — never fixtures (AP-1).

Scope of validation:

1. WP3.1 / AC-P31: the live machinery is mounted on the sutarti API
   (WS ``/ws/live`` reachable, polling ``/api/live/{channel}`` serving);
   the Presence SPA static mount exists at ``/`` so the operator surface
   is reachable through the running platform; runtime state shown is
   derived from real execution/health state, not hardcoded fixtures.
2. WP3.2 / AC-P32: real execution events are produced by a real
   execution path — started events translated from real runtime
   observability events, completion/failure events published from the
   real result dict; failure events demonstrable (unknown provider
   loud-failure path).
3. WP3.4 / AC-P34: operator-visible events carry execution identity
   (exec_id), trace hash and governance outcomes when the real execution
   produced them — and never fabricate them when absent (plain provider
   path carries ``governance_outcomes == {}`` per ratified D-M5.3-4,
   surfaced as absent).

Throttle note: the shared feed manager coalesces bursts at 10 Hz, so for
instant mock executions the started event is delivered over WS while the
completed event is retained as the channel's last event (retrievable via
polling). Both behaviours are asserted through the deterministic path:
WS for started, polling for completed.

Harness: the ECOS-D:5 R5 / congregation-endpoint pattern — real
``build_runtime_hub()`` with one real provider registration (the
deterministic ``MockProviderAdapter``); trace persistence is real, only
redirected into tmp (the bridge's artifacts channel is pointed at the
same tmp directory so the artifacts listing reflects the real persisted
artefacts).

Evidence: tests/results/ALPHA-DEMO/ALPHA-02/
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient

from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_integration import build_runtime_hub
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.web.live.manager import reset_manager
from chorais.web.live.polling import reset_polling_handler
from chorais.web.live.websocket import reset_websocket_manager
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.live import SutartiLiveBridge

QUERY = "What is the governed congregation position on replay?"
PROVIDER = "ecosd5-mock"
MODEL = "mock-model"
MOCK_OUTPUT = "alpha-demo-02-operator-live-mock-output"
PERSONA = "Analyst@1.0"
OPERATOR_PASSWORD = "operator-pass-123"


class _OperatorClient(TestClient):
    """Operator-session TestClient (WS-1 alignment, DEMO-AL:1): the sutarti
    operator origin is governed, so the fixture authenticates once and this
    subclass carries the session — CSRF header on mutating requests, session
    cookie on WS handshakes (middleware cannot see websocket scopes)."""

    def set_operator(self, csrf_token: str) -> None:
        self._operator_csrf = csrf_token

    def post(self, url: str, **kwargs: Any):  # type: ignore[override]
        headers = dict(kwargs.get("headers") or {})
        headers.setdefault("X-CSRF-Token", getattr(self, "_operator_csrf", ""))
        kwargs["headers"] = headers
        return super().post(url, **kwargs)

    def websocket_connect(self, *args: Any, **kwargs: Any):  # type: ignore[override]
        headers = dict(kwargs.get("headers") or {})
        session_id = self.cookies.get("session_id")
        if session_id:
            headers.setdefault("cookie", f"session_id={session_id}")
        kwargs["headers"] = headers
        return super().websocket_connect(*args, **kwargs)


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


@pytest.fixture()
def operator_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Fresh live-feed state + TestClient over a real SutartiRuntime whose
    congregation delegation seam returns the REAL runtime hub with one real
    provider registration. Trace persistence real, redirected to tmp; the
    bridge artifacts channel watches the same tmp directory."""
    reset_manager()
    reset_websocket_manager()
    reset_polling_handler()

    hub = build_runtime_hub()
    hub.providers.register(PROVIDER, MockProviderAdapter(default_output=MOCK_OUTPUT), identity_version="1.0")
    monkeypatch.setattr(
        SutartiRuntime,
        "_build_chorais_delegation_hub",
        lambda self: hub,
    )

    real_persist = cognition_integration_module.persist_run_trace_artefact

    def _persist_to_tmp(envelope: Any, **kwargs: Any) -> Path:
        kwargs.pop("out_path", None)
        return real_persist(
            envelope,
            out_path=tmp_path / f"{kwargs['execution_id']}-trace.json",
            **kwargs,
        )

    monkeypatch.setattr(
        cognition_integration_module, "persist_run_trace_artefact", _persist_to_tmp
    )

    # Hermetic governed estate: credential material at tmp, never ~/.chorais.
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(OPERATOR_PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )

    runtime = SutartiRuntime(node_id="sutarti-alpha02-ops")
    app = create_sutarti_api(runtime, artifacts_dir=tmp_path)
    with _OperatorClient(app) as client:  # context manager -> startup publishes real initial state
        login = client.post(
            "/auth/login", json={"username": "admin", "password": OPERATOR_PASSWORD}
        )
        assert login.status_code == 200
        client.set_operator(login.json()["csrf_token"])
        yield client, runtime, tmp_path

    reset_manager()
    reset_websocket_manager()
    reset_polling_handler()


def _congregation_payload(**overrides: Any) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "query": QUERY,
        "actor_reference": PERSONA,
        "actor_type": "persona",
        "provider": PROVIDER,
        "model": MODEL,
    }
    payload.update(overrides)
    return payload


# ---------------------------------------------------------------------------
# 1. WP3.1 — live surfaces mounted and reachable (AC-P31-1).
# ---------------------------------------------------------------------------


def test_live_endpoints_mounted(operator_env) -> None:
    client, runtime, _ = operator_env
    # Polling endpoint reachable (real initial snapshot published at startup).
    response = client.get("/api/live/runtime_summary")
    assert response.status_code == 200
    event = response.json()
    assert event["type"] == "runtime_summary"
    assert event["data"]["status"] == runtime.get_health()["health_status"]
    assert event["data"]["mode"] == runtime.runtime_mode.value
    assert event["data"]["version"] == runtime.version


def test_operator_spa_reachable_through_platform(operator_env) -> None:
    """AC-P31-1: the Presence SPA static mount exists at ``/`` on the
    sutarti origin, so the operator surface is reachable through the
    running platform."""
    client, _, _ = operator_env
    static_index = Path(__file__).resolve().parents[2] / "chorais" / "web" / "static"
    if not (static_index / "index.html").exists():
        pytest.skip("Presence SPA not built (chorais/web/static absent)")
    response = client.get("/")
    assert response.status_code == 200


# ---------------------------------------------------------------------------
# 2. WP3.2 — real event production (AC-P32-1/2/3).
# ---------------------------------------------------------------------------


def test_started_event_from_real_observability(operator_env) -> None:
    """AC-P32-1: a real execution path produces a real started event —
    translated from the runtime's own observability log, with exec identity
    and actor/provider parameters from the real context."""
    client, runtime, _ = operator_env
    response = client.post("/api/execute", json=_congregation_payload())
    assert response.status_code == 200
    result = response.json()["result"]

    # Real observability log contains the execution-started event.
    started_events = [
        e
        for e in runtime.observability_log
        if e.event_type == "execution" and e.level == "info"
    ]
    assert started_events, "runtime must record execution-started observability"

    bridge = SutartiLiveBridge(runtime)  # throwaway: translation only
    translated = None
    for event in started_events:
        translated = bridge.execution_event_from_observability(event)
        if translated is not None and translated.phase == "started":
            break
    assert translated is not None
    assert translated.exec_id == result["exec_id"]
    assert translated.actor_reference == PERSONA
    assert translated.provider == PROVIDER
    # A started event carries no result claims (AP-1: nothing fabricated).
    assert translated.output is None
    assert translated.trace_hash is None


def test_completed_event_via_polling_carries_real_evidence(operator_env) -> None:
    """AC-P32-2 + AC-P34-1/2: the completion event is published from the real
    result dict and retrievable via polling; it carries execution identity,
    the real trace hash and the real output."""
    client, _, _ = operator_env
    response = client.post("/api/execute", json=_congregation_payload())
    assert response.status_code == 200
    result = response.json()["result"]

    poll = client.get("/api/live/executions")
    assert poll.status_code == 200
    event = poll.json()
    assert event["type"] == "executions"
    data = event["data"]
    assert data["phase"] == "completed"
    assert data["exec_id"] == result["exec_id"]
    assert data["status"] == "completed"
    assert data["trace_hash"] == result["trace_hash"]
    assert data["output"] == MOCK_OUTPUT
    # Governance outcomes: plain provider path carries {} (D-M5.3-4) —
    # surfaced as absent, never fabricated (AP-1).
    assert data["governance_outcomes"] is None


def test_failure_event_from_real_loud_failure(operator_env) -> None:
    """AC-P32-3: the failure path is demonstrable — an unknown provider fails
    loudly and the published event is a real failed execution with the real
    error and no output (AP-1: never error-as-answer)."""
    client, _, _ = operator_env
    response = client.post(
        "/api/execute", json=_congregation_payload(provider="no-such-provider")
    )
    assert response.status_code == 200
    result = response.json()["result"]
    assert result["status"] == "failed"

    poll = client.get("/api/live/executions")
    assert poll.status_code == 200
    data = poll.json()["data"]
    assert data["phase"] == "failed"
    assert data["exec_id"] == result["exec_id"]
    assert "no-such-provider" in data["error"]
    assert data["output"] is None
    assert data["trace_hash"] is None


# ---------------------------------------------------------------------------
# 3. WP3.4 — real runtime/artifact state on the operator surface.
# ---------------------------------------------------------------------------


def test_runtime_summary_is_real_state(operator_env) -> None:
    client, runtime, _ = operator_env
    response = client.get("/api/runtime/summary")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == runtime.get_health()["health_status"]
    assert body["node_id"] == runtime.node_id
    assert body["mode"] == runtime.runtime_mode.value
    assert body["version"] == runtime.version
    assert isinstance(body["uptime"], int)
    assert body["active_executions"] == len(runtime.active_executions)


def test_artifacts_channel_lists_real_persisted_traces(operator_env) -> None:
    """AC-P34-5: displayed evidence correlates with stored execution output —
    the artifacts channel lists the real trace artefact the execution
    persisted."""
    client, _, tmp_path = operator_env
    response = client.post("/api/execute", json=_congregation_payload())
    assert response.status_code == 200
    trace_path = Path(response.json()["result"]["trace_artefact"])
    assert trace_path.exists()

    listing = client.get("/api/runtime/artifacts")
    assert listing.status_code == 200
    artifacts = listing.json()["artifacts"]
    assert any(a["name"] == trace_path.name for a in artifacts)
    matched = next(a for a in artifacts if a["name"] == trace_path.name)
    assert matched["size"] == trace_path.stat().st_size

    # The live artifacts channel snapshot also reflects the real artefacts.
    poll = client.get("/api/live/artifacts")
    assert poll.status_code == 200
    event = poll.json()
    assert event["type"] == "artifacts"
    names = [a["name"] for a in event["data"]["artifacts"]]
    assert trace_path.name in names


def test_empty_channel_serves_no_fabricated_payload(operator_env) -> None:
    """AC-P31-3 (no fixture-derived activity) + AP-1: a channel with no real
    events serves 204 — never a fabricated payload."""
    client, _, _ = operator_env
    response = client.get("/api/live/executions")
    assert response.status_code == 204
    assert response.content == b""


# ---------------------------------------------------------------------------
# 4. WS subscription path (shared machinery, session=None posture).
# ---------------------------------------------------------------------------


def test_ws_subscription_delivers_real_started_event(operator_env) -> None:
    """AC-P31-2: an execution initiated through the ALPHA-DEMO pathway
    produces observable runtime state transitions over the mounted WS —
    the started event (delivered live; the instant-mock completion is
    coalesced by the 10 Hz throttle and asserted via polling in
    test_completed_event_via_polling_carries_real_evidence)."""
    client, _, _ = operator_env
    with client.websocket_connect("/ws/live") as ws:
        ws.send_json({"action": "subscribe", "channel": "executions"})
        response = client.post("/api/execute", json=_congregation_payload())
        assert response.status_code == 200
        result = response.json()["result"]

        event = ws.receive_json()
        # Heartbeat pings (30 s cadence) cannot precede the first event here.
        assert event["type"] == "executions"
        data = event["data"]
        assert data["exec_id"] == result["exec_id"]
        assert data["phase"] in ("started", "completed")
        if data["phase"] == "started":
            assert data["actor_reference"] == PERSONA
            assert data["output"] is None  # nothing fabricated (AP-1)
        else:
            assert data["trace_hash"] == result["trace_hash"]


# ---------------------------------------------------------------------------
# 5. Web-app live router (W6 closure) — RETIRED under AD-P7-PHASE4-COMPOSITE-01
# Stage 4B: web.live.routes archived to archive/DEMO-ALIGNMENT (demo-al:1
# surface retirement). Live-channel paths are exercised against the sutarti
# origin by tests 1–4 above, which supersede the router-introspection check.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 6. Truthful presence health/observability endpoints (WP3.3 fix).
# ---------------------------------------------------------------------------


def test_presence_health_derived_from_real_state(operator_env) -> None:
    """WP3.3: node health counts derive from actual health status; the
    fabricated avg_response_time_ms constant is gone.

    AL3-WP-2 (B-1/R-12): health values without a HEALTHY/DEGRADED/
    UNHEALTHY producer (e.g. a fresh runtime still INITIALIZING) are
    bucketed as unknown_nodes — never folded into unhealthy."""
    client, runtime, _ = operator_env
    response = client.get("/api/presence/health")
    assert response.status_code == 200
    body = response.json()
    assert "avg_response_time_ms" not in body
    assert body["total_nodes"] == len(runtime.cluster_membership)
    # Single-node standalone runtime: exactly one bucket is occupied by the
    # real local health value; the rest are zero. Unknown stays unknown.
    health = runtime.health_status.value
    expected = {
        "healthy_nodes": 1 if health == "healthy" else 0,
        "degraded_nodes": 1 if health == "degraded" else 0,
        "unhealthy_nodes": 1 if health == "unhealthy" else 0,
    }
    for key, value in expected.items():
        assert body[key] == value
    assert body["unknown_nodes"] == 1 - sum(expected.values())
    assert sum(expected.values()) + body["unknown_nodes"] == body["total_nodes"]


def test_presence_observability_drops_fabricated_metrics(operator_env) -> None:
    """WP3.3: total_events is real (observability log); the fabricated
    events_per_second / error_rate / average_latency_ms constants are
    removed rather than reported."""
    client, runtime, _ = operator_env
    response = client.get("/api/presence/observability")
    assert response.status_code == 200
    body = response.json()
    assert body["total_events"] == len(runtime.observability_log)
    assert "events_per_second" not in body
    assert "error_rate" not in body
    assert "average_latency_ms" not in body
