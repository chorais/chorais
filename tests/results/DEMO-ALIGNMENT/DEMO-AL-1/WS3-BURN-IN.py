"""WS-3 burn-in harness (DEMO-ALIGNMENT / DEMO-AL:1).

Authority: DEMO-AL:1-WS3-BURN-IN-01 (session-log §15) — "Burn-in period
shall validate Authentication -> Authorisation -> Observation -> Evidence
through actual operator workflows"; objectives BI3-1..BI3-6.

This harness drives REAL uvicorn-served sutarti operator origins (real HTTP
requests, real WebSocket handshakes, real runtime execution — not
TestClient) and evaluates every burn-in objective against observed live
behaviour. Results go to WS3-BURN-IN.log (human) and WS3-BURN-IN.json
(machine evidence), alongside WS3-EVIDENCE.md.

Two origins, sequentially:
  - PRIMARY (:8793)  — built-in default posture (admin -> ["admin"]).
    Real runtime hub with one deterministic provider registration so BI3-3
    observes a REAL execution event on the `executions` channel (the
    channel given particular attention by the directive).
  - NEGATIVE (:8794) — Test Role Configuration per the §12 Test Subject
    Guidance: the same admin credential path assigned `roles: [viewer]`
    through the roles file. BI3-5 (WS3-AC-7) proves Authenticated is not
    Authorised. No second production operator is created.

Hermetic: credential material, policy and roles files are pre-seeded at tmp
paths via SUTARTI_ADMIN_PASSWORD_FILE / SUTARTI_SECURITY_POLICY /
SUTARTI_ROLES_FILE; the real ~/.chorais estate is never read or written.
Trace persistence is real (AP-1) but redirected into tmp.

Run:  python tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-BURN-IN.py
"""

from __future__ import annotations

import bcrypt
import json
import os
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RESULTS = Path(__file__).resolve().parent
PASSWORD = "ws3-burnin-operator-pass"
QUERY = "WS-3 burn-in: governed authorisation validation execution."
PROVIDER = "ecosd5-mock"
MODEL = "mock-model"
MOCK_OUTPUT = "ws3-burnin-mock-output"
PERSONA = "analyst@1.0.0"

PRIMARY_PORT = 8793  # dedicated burn-in ports; never the operator's :8377
NEGATIVE_PORT = 8794

# Hermetic governed estate BEFORE any app construction (primary posture:
# no roles file -> built-in default; the negative origin is configured in
# main() before its own construction).
_TMP = tempfile.mkdtemp(prefix="ws3-burnin-")
os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = str(Path(_TMP) / "admin.pass")
os.environ["SUTARTI_SECURITY_POLICY"] = str(Path(_TMP) / "security.yaml")
os.environ["SUTARTI_ROLES_FILE"] = str(Path(_TMP) / "roles.yaml")  # absent -> default
(Path(_TMP) / "admin.pass").write_bytes(
    bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
)

# Real trace persistence, redirected location (hermetic) — same alignment
# as the ALPHA-DEMO operator-live harness. Patched after imports below.

from websockets.sync.client import connect as ws_connect  # noqa: E402

CHECKS: list[dict] = []
_log_lines: list[str] = []


def log(line: str = "") -> None:
    stamp = datetime.now(timezone.utc).strftime("%H:%M:%S")
    entry = f"[{stamp}] {line}"
    print(entry, flush=True)
    _log_lines.append(entry)


def record(check_id: str, objective: str, expected: str, observed: str, passed: bool) -> None:
    CHECKS.append(
        {
            "check": check_id,
            "objective": objective,
            "expected": expected,
            "observed": observed,
            "passed": passed,
            "at": datetime.now(timezone.utc).isoformat(),
        }
    )
    log(f"{'PASS' if passed else 'FAIL'}  {check_id}: {observed}")


def http(method: str, base: str, path: str, *, body: dict | None = None, headers: dict | None = None):
    """Real HTTP request against a live origin. Returns (status, headers, text)."""
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(
        base + path, data=data, method=method, headers=headers or {}
    )
    if data is not None:
        request.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(request, timeout=15) as resp:
            return resp.status, resp.headers, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, err.headers, err.read().decode("utf-8", "replace")


def login(base: str) -> tuple[dict[str, str], str]:
    """Authenticate; returns (cookies, csrf)."""
    status, headers, body = http(
        "POST", base, "/auth/login",
        body={"username": "admin", "password": PASSWORD},
    )
    if status != 200:
        raise RuntimeError(f"login failed: {status} {body[:120]}")
    cookies: dict[str, str] = {}
    for raw in headers.get_all("Set-Cookie") or []:
        name, _, value = raw.partition("=")
        cookies[name.strip()] = value.split(";")[0]
    return cookies, json.loads(body).get("csrf_token", "")


def cookie_header(cookies: dict[str, str]) -> str:
    return "; ".join(f"{k}={v}" for k, v in cookies.items())


def governed_headers(cookies: dict[str, str], csrf: str) -> dict[str, str]:
    return {"Cookie": cookie_header(cookies), "X-CSRF-Token": csrf}


def start_origin(port: int, node_id: str, artifacts_dir: Path):
    """Start a real uvicorn-served sutarti origin; waits for health."""
    from sutarti.runtime.core import SutartiRuntime
    from sutarti.web.api import create_sutarti_api

    runtime = SutartiRuntime(node_id=node_id)
    app = create_sutarti_api(runtime, artifacts_dir=artifacts_dir)
    import uvicorn

    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}"
    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            status, _, _ = http("GET", base, "/api/health")
            if status == 200:
                return server, thread, base
        except Exception:
            pass
        time.sleep(0.2)
    server.should_exit = True
    raise RuntimeError(f"origin on :{port} did not become healthy in time")


# ---------------------------------------------------------------------------
# BI3-1 .. BI3-4 + BI3-6 — primary origin (admin posture)
# ---------------------------------------------------------------------------


def run_primary(base: str, artifacts_dir: Path) -> None:
    cookies, csrf = login(base)
    gh = governed_headers(cookies, csrf)
    ch = {"Cookie": cookie_header(cookies)}

    # ---- BI3-1: positive authorisation path ----------------------------
    login_body = json.loads(
        http("POST", base, "/auth/login",
             body={"username": "admin", "password": PASSWORD})[2]
    )
    user = login_body.get("user", {})
    record(
        "BI3-1-LOGIN-200",
        "BI3-1 (positive authorisation path)",
        "POST /auth/login -> 200 {status: ok}",
        f"POST /auth/login -> 200; status={login_body.get('status')}",
        login_body.get("status") == "ok",
    )
    record(
        "BI3-1-ROLE-RESOLUTION",
        "BI3-1 (role resolution)",
        "roles resolved from the RoleManager (default store: admin -> [admin])",
        f"login user.user_id={user.get('user_id')}; roles={user.get('roles')}",
        user.get("user_id") == "admin" and user.get("roles") == ["admin"],
    )
    status, _, me_body = http("GET", base, "/auth/me", headers=ch)
    record(
        "BI3-1-SESSION",
        "BI3-1 (session creation evidence)",
        "session cookie authenticates /auth/me -> 200; ONE cookie model",
        f"GET /auth/me -> {status}; cookies={sorted(cookies)}",
        status == 200 and set(cookies) == {"session_id", "csrf_token"},
    )
    status, _, _ = http("GET", base, "/api/runtime/summary", headers=ch)
    record(
        "BI3-1-RUNTIME-ACCESS",
        "BI3-1 (authorised runtime access)",
        "authenticated session reaches governed READ -> 200",
        f"GET /api/runtime/summary -> {status}",
        status == 200,
    )

    # ---- BI3-2: runtime visibility through the governed pathway --------
    status, _, body = http("GET", base, "/api/runtime/summary", headers=ch)
    summary = json.loads(body) if status == 200 else {}
    record(
        "BI3-2-SUMMARY",
        "BI3-2 (runtime summary)",
        "GET /api/runtime/summary -> 200 (READ)",
        f"GET /api/runtime/summary -> {status}; node_id={summary.get('node_id')}",
        status == 200,
    )
    status, _, _ = http("GET", base, "/api/presence", headers=ch)
    record(
        "BI3-2-PRESENCE",
        "BI3-2 (presence status)",
        "GET /api/presence -> 200 (READ)",
        f"GET /api/presence -> {status}",
        status == 200,
    )
    status, _, _ = http("GET", base, "/api/presence/observability", headers=ch)
    record(
        "BI3-2-OBSERVABILITY",
        "BI3-2 (observability endpoints)",
        "GET /api/presence/observability -> 200 (READ)",
        f"GET /api/presence/observability -> {status}",
        status == 200,
    )

    # ---- BI3-3: live channel authorisation (executions in focus) -------
    ws_started = False
    exec_event = None
    exec_id_from_result = None
    try:
        conn = ws_connect(
            f"ws://127.0.0.1:{PRIMARY_PORT}/ws/live",
            open_timeout=5,
            additional_headers={"cookie": f"session_id={cookies.get('session_id', '')}"},
        )
        ws_started = True  # upgrade completed (101) — connect() returned
        try:
            conn.send(json.dumps({"action": "subscribe", "channel": "executions"}))
            status, _, body = http(
                "POST", base, "/api/execute",
                body={
                    "query": QUERY,
                    "actor_reference": PERSONA,
                    "actor_type": "persona",
                    "provider": PROVIDER,
                    "model": MODEL,
                },
                headers=gh,
            )
            if status == 200:
                exec_id_from_result = json.loads(body).get("exec_id")
            # Real execution event published by the live bridge; read frames
            # until the executions event with the matching identity arrives
            # (heartbeat pings ignored; 10 Hz throttle may coalesce
            # started+completed — either phase carries the real identity).
            deadline = time.time() + 12
            while time.time() < deadline:
                try:
                    frame = json.loads(conn.recv(timeout=3))
                except Exception:
                    continue
                if frame.get("type") == "executions":
                    exec_event = frame
                    break
        finally:
            conn.close()
    except Exception as err:
        log(f"WS exception: {err}")
    record(
        "BI3-3-WS-UPGRADE",
        "BI3-3 (authenticated connection + successful upgrade)",
        "authenticated /ws/live handshake upgraded (101)",
        f"/ws/live with session cookie -> {'upgraded' if ws_started else 'REJECTED'}",
        ws_started,
    )
    matched = bool(
        exec_event
        and exec_id_from_result
        and str(exec_event.get("data", {}).get("exec_id")) == str(exec_id_from_result)
    )
    record(
        "BI3-3-EXEC-EVENT",
        "BI3-3 (execution event visibility — `executions` channel)",
        "live frame type=executions with the real execution identity",
        (
            f"POST /api/execute -> exec_id={exec_id_from_result}; "
            f"frame={str(exec_event)[:110]}"
            if exec_event
            else f"no executions frame observed (execute -> {exec_id_from_result})"
        ),
        matched,
    )
    status, _, body = http("GET", base, "/api/live/executions", headers=ch)
    poll = json.loads(body) if status == 200 else {}
    poll_data = poll.get("data", {}) if isinstance(poll, dict) else {}
    record(
        "BI3-3-POLL",
        "BI3-3 (execution event visibility — polling fallback)",
        "GET /api/live/executions -> 200 with the real completed event (trace hash present)",
        (
            f"GET /api/live/executions -> {status}; phase={poll_data.get('phase')}; "
            f"exec_id={poll_data.get('exec_id')}; trace_hash={'present' if poll_data.get('trace_hash') else 'ABSENT'}"
        ),
        status == 200
        and poll_data.get("phase") in ("completed", "failed")
        and bool(poll_data.get("trace_hash")),
    )

    # ---- BI3-4: security policy observability ---------------------------
    status, _, body = http("GET", base, "/api/security/policy", headers=ch)
    policy = json.loads(body) if status == 200 else {}
    mechanisms = policy.get("mechanisms", [])
    mech_names = {m.get("mechanism") for m in mechanisms}
    all_traced = all(
        m.get("runtime") and m.get("policy") and m.get("evidence") for m in mechanisms
    )
    record(
        "BI3-4-POLICY-200",
        "BI3-4 (security policy observability)",
        "GET /api/security/policy -> 200 for the authenticated operator",
        f"GET /api/security/policy -> {status}",
        status == 200,
    )
    record(
        "BI3-4-MECH",
        "BI3-4 (authentication + authorisation + active mechanisms)",
        "mechanisms include authentication AND authorisation; every mechanism traced",
        f"mechanisms={sorted(x for x in mech_names if x)}; all_traced={all_traced}",
        {"authentication", "authorisation"} <= mech_names and all_traced,
    )
    route_permissions = policy.get("route_permissions", {})
    record(
        "BI3-4-ROUTE-MAP",
        "BI3-4 (permission mapping)",
        "published route_permissions classify EXECUTE/CONFIGURE/ADMIN_ACTION per authority Ruling 2",
        (
            f"POST /api/execute={route_permissions.get('POST /api/execute')}; "
            f"POST /api/cluster/proxy={route_permissions.get('POST /api/cluster/proxy')}; "
            f"POST /api/cluster/join={route_permissions.get('POST /api/cluster/join')}; "
            f"POST /api/shutdown={route_permissions.get('POST /api/shutdown')}"
        ),
        route_permissions.get("POST /api/execute") == "execute"
        and route_permissions.get("POST /api/cluster/proxy") == "execute"
        and route_permissions.get("POST /api/cluster/join") == "configure"
        and route_permissions.get("POST /api/shutdown") == "admin_action",
    )
    role_store = policy.get("role_store", {})
    record(
        "BI3-4-ROLE-STORE",
        "BI3-4 (role posture as data)",
        "role_store published with deny_by_default and resolved assignments",
        f"role_store.deny_by_default={role_store.get('deny_by_default')}; "
        f"assignments={role_store.get('assignments')}",
        role_store.get("deny_by_default") is True
        and role_store.get("assignments") == {"admin": ["admin"]},
    )

    # ---- BI3-6: WS-1 operational confidence (cross-reference §14) -------
    status, _, _ = http("GET", base, "/api/runtime/artifacts", headers=ch)
    record(
        "BI3-6-RUNTIME-200",
        "BI3-6 (WS-1 operational confidence; §14 walkthrough)",
        "GET /api/runtime/* -> 200 under the session",
        f"GET /api/runtime/artifacts -> {status}",
        status == 200,
    )


# ---------------------------------------------------------------------------
# BI3-5 — negative origin (viewer Test Role Configuration)
# ---------------------------------------------------------------------------


def run_negative(base: str, tmp_dir: Path) -> None:
    cookies, csrf = login(base)
    gh = governed_headers(cookies, csrf)
    ch = {"Cookie": cookie_header(cookies)}

    # The subject IS authenticated on this origin (that is the point).
    status, _, _ = http("GET", base, "/auth/me", headers=ch)
    record(
        "BI3-5-AUTHENTICATED",
        "BI3-5 (authenticated subject exists)",
        "test subject authenticates: GET /auth/me -> 200",
        f"GET /auth/me -> {status}",
        status == 200,
    )

    # Authenticated but NOT authorised: EXECUTE class.
    status, _, body = http("POST", base, "/api/execute", body={"query": "x"}, headers=gh)
    detail = {}
    try:
        detail = json.loads(body).get("detail", {})
    except Exception:
        pass
    if not isinstance(detail, dict):
        detail = {}
    record(
        "BI3-5-EXECUTE-403",
        "BI3-5 + WS3-AC-7 (negative authorisation, EXECUTE)",
        "403 with named required permission, granted set and effective roles",
        (
            f"POST /api/execute (viewer, governed CSRF) -> {status}; "
            f"required={detail.get('required_permission')}; "
            f"granted={detail.get('granted_permissions')}; roles={detail.get('effective_roles')}"
        ),
        status == 403
        and detail.get("required_permission") == "execute"
        and detail.get("effective_roles") == ["viewer"]
        and "execute" not in (detail.get("granted_permissions") or []),
    )

    # Authenticated but NOT authorised: CONFIGURE class (topology mutation).
    status, _, body = http(
        "POST", base, "/api/cluster/join",
        body={"peer_node_id": "x", "peer_endpoint": "http://127.0.0.1:1"},
        headers=gh,
    )
    detail2 = {}
    try:
        detail2 = json.loads(body).get("detail", {})
    except Exception:
        pass
    if not isinstance(detail2, dict):
        detail2 = {}
    record(
        "BI3-5-CONFIGURE-403",
        "BI3-5 + WS3-AC-7 (negative authorisation, CONFIGURE)",
        "403 naming the `configure` permission for topology mutation",
        f"POST /api/cluster/join (viewer, governed CSRF) -> {status}; "
        f"required={detail2.get('required_permission')}",
        status == 403 and detail2.get("required_permission") == "configure",
    )

    # Authenticated but NOT authorised: ADMIN_ACTION class.
    status, _, body = http("POST", base, "/api/shutdown", headers=gh)
    detail3 = {}
    try:
        detail3 = json.loads(body).get("detail", {})
    except Exception:
        pass
    if not isinstance(detail3, dict):
        detail3 = {}
    record(
        "BI3-5-ADMIN-403",
        "BI3-5 + WS3-AC-7 (negative authorisation, ADMIN_ACTION)",
        "403 naming the `admin_action` permission for shutdown",
        f"POST /api/shutdown (viewer, governed CSRF) -> {status}; "
        f"required={detail3.get('required_permission')}",
        status == 403 and detail3.get("required_permission") == "admin_action",
    )

    # 401 vs 403 are different properties (WS-1 vs WS-3).
    status_no_auth, _, _ = http("GET", base, "/api/runtime/summary")
    status_viewer, _, _ = http("GET", base, "/api/runtime/summary", headers=ch)
    record(
        "BI3-5-401-VS-403",
        "BI3-5 (property distinction)",
        "unauthenticated -> 401 (WS-1); authenticated without authority on an "
        "unpermitted class -> 403 (WS-3); permitted READ stays 200",
        (
            f"GET /api/runtime/summary unauthenticated -> {status_no_auth}; "
            f"viewer -> {status_viewer}"
        ),
        status_no_auth == 401 and status_viewer == 200,
    )


# ---------------------------------------------------------------------------


def main() -> int:
    log("WS-3 BURN-IN — live operator origin validation (DEMO-AL:1-WS3-BURN-IN-01)")
    log(f"primary estate: {_TMP}")

    import chorais.cli.cognition_integration as cognition_integration_module
    from chorais.cli.cognition_integration import build_runtime_hub
    from chorais.providers.mock_provider import MockProviderAdapter
    from chorais.web.live.manager import reset_manager
    from chorais.web.live.polling import reset_polling_handler
    from chorais.web.live.websocket import reset_websocket_manager
    from sutarti.runtime.core import SutartiRuntime

    # Real hub, one real deterministic provider registration — BI3-3 observes
    # a REAL execution event (no fabricated payloads).
    hub = build_runtime_hub()
    hub.providers.register(PROVIDER, MockProviderAdapter(default_output=MOCK_OUTPUT))
    original_build = SutartiRuntime._build_chorais_delegation_hub
    SutartiRuntime._build_chorais_delegation_hub = lambda self: hub

    real_persist = cognition_integration_module.persist_run_trace_artefact

    def _persist_to_tmp(envelope, **kwargs):
        kwargs.pop("out_path", None)
        return real_persist(
            envelope, out_path=Path(_TMP) / f"{kwargs['execution_id']}-trace.json", **kwargs
        )

    cognition_integration_module.persist_run_trace_artefact = _persist_to_tmp

    try:
        reset_manager(); reset_websocket_manager(); reset_polling_handler()
        server, thread, base = start_origin(
            PRIMARY_PORT, "sutarti-ws3-burnin-primary", Path(_TMP)
        )
        log(f"primary origin healthy at {base}")
        try:
            run_primary(base, Path(_TMP))
        finally:
            server.should_exit = True
            thread.join(timeout=5)

        # ---- negative origin: Test Role Configuration (viewer) ----------
        neg_tmp = Path(tempfile.mkdtemp(prefix="ws3-burnin-neg-"))
        os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = str(neg_tmp / "admin.pass")
        os.environ["SUTARTI_SECURITY_POLICY"] = str(neg_tmp / "security.yaml")
        roles_path = neg_tmp / "roles.yaml"
        roles_path.write_text(
            "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
        )
        # The role-store override MUST be re-pointed before this origin's app
        # construction — the policy (and its FileRoleManager) is built from
        # the environment at create_sutarti_api time.
        os.environ["SUTARTI_ROLES_FILE"] = str(roles_path)
        (neg_tmp / "admin.pass").write_bytes(
            bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
        )
        reset_manager(); reset_websocket_manager(); reset_polling_handler()
        server_n, thread_n, base_n = start_origin(
            NEGATIVE_PORT, "sutarti-ws3-burnin-negative", neg_tmp
        )
        log(f"negative origin healthy at {base_n} (Test Role Configuration: viewer)")
        try:
            run_negative(base_n, neg_tmp)
        finally:
            server_n.should_exit = True
            thread_n.join(timeout=5)
    finally:
        cognition_integration_module.persist_run_trace_artefact = real_persist
        SutartiRuntime._build_chorais_delegation_hub = original_build

    passed = sum(1 for c in CHECKS if c["passed"])
    log("")
    log(f"BURN-IN RESULT: {passed}/{len(CHECKS)} checks passed")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    exit_code = 1
    try:
        exit_code = main()
    finally:
        (RESULTS / "WS3-BURN-IN.log").write_text("\n".join(_log_lines) + "\n")
        (RESULTS / "WS3-BURN-IN.json").write_text(
            json.dumps(
                {
                    "directive": "DEMO-AL:1-WS3-BURN-IN-01",
                    "work_stream": "WS-3",
                    "tranche": "DEMO-AL:1",
                    "generated_at": datetime.now(timezone.utc).isoformat(),
                    "result": f"{sum(1 for c in CHECKS if c['passed'])}/{len(CHECKS)}",
                    "checks": CHECKS,
                },
                indent=2,
            )
            + "\n"
        )
    sys.exit(exit_code)
