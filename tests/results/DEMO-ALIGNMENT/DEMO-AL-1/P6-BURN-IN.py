"""P6 burn-in harness (DEMO-ALIGNMENT / DEMO-AL:1).

Authority: DEMO-AL:1-P6-OPEN-01 — Burn-In Consolidation and Truthful Surface
Completion. P6 objective (per the determination): an observer can no longer
distinguish between "what exists" and "what is displayed", because the two
have become the same thing.

This harness drives REAL uvicorn-served sutarti operator origins (real HTTP
requests, real WebSocket handshakes, real runtime execution — not
TestClient) and validates:

  BI6-1  Governed pathway intact post-P6 (login -> role resolution ->
         session -> authorised runtime READ). Regression guard over WS-1.
  BI6-2  Plugin catalogue served truthfully (D-2): Registry State only,
         zero synthetic fields, published in the policy route map (P6-AC-2).
  BI6-3  Truthful Unknown paths (D-1 / D-4 / Truthful 404 Principle):
         absent capabilities return honest 404 error detail — never a
         payload (P6-AC-1, P6-AC-5).
  BI6-4  Live execution path still real end-to-end (auth -> EXECUTE ->
         `executions` channel event -> trace hash). Regression guard.
  BI6-5  Security-policy observability still complete and traced.
  BI6-6  Viewer negative path (Test Role Configuration per the §12 Test
         Subject Guidance): catalogue READ permitted, EXECUTE still denied
         (WS3-AC-7 regression), 401 vs 403 property distinction intact.

Two origins, sequentially:
  - PRIMARY (:8795)  — built-in default posture (admin -> ["admin"]).
    Real runtime hub with one deterministic provider registration so BI6-4
    observes a REAL execution event on the `executions` channel.
  - NEGATIVE (:8796) — Test Role Configuration: the same admin credential
    path assigned `roles: [viewer]` through the roles file. No second
    production operator is created.

Hermetic: credential material, policy and roles files are pre-seeded at tmp
paths via SUTARTI_ADMIN_PASSWORD_FILE / SUTARTI_SECURITY_POLICY /
SUTARTI_ROLES_FILE; the real ~/.chorais estate is never read or written.
Trace persistence is real (AP-1) but redirected into tmp. The plugin
catalogue is NOT stubbed — BI6-2 observes the real registry load.

Run:  python tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.py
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
PASSWORD = "p6-burnin-operator-pass"
QUERY = "P6 burn-in: truthful surface completion validation execution."
PROVIDER = "ecosd5-mock"
MODEL = "mock-model"
MOCK_OUTPUT = "p6-burnin-mock-output"
PERSONA = "analyst@1.0.0"

PRIMARY_PORT = 8795  # dedicated burn-in ports; never the operator's :8377
NEGATIVE_PORT = 8796

# Hermetic governed estate BEFORE any app construction (primary posture:
# no roles file -> built-in default; the negative origin is configured in
# main() before its own construction).
_TMP = tempfile.mkdtemp(prefix="p6-burnin-")
os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = str(Path(_TMP) / "admin.pass")
os.environ["SUTARTI_SECURITY_POLICY"] = str(Path(_TMP) / "security.yaml")
os.environ["SUTARTI_ROLES_FILE"] = str(Path(_TMP) / "roles.yaml")  # absent -> default
(Path(_TMP) / "admin.pass").write_bytes(
    bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
)

from websockets.sync.client import connect as ws_connect  # noqa: E402

CHECKS: list[dict] = []
_log_lines: list[str] = []

# Fields the origin has NO truthful state for (D-2). Their presence in any
# catalogue entry would be a truthfulness violation (P6-AC-5).
FORBIDDEN_SYNTHETIC_KEYS = {
    "ui",
    "pages",
    "panels",
    "widgets",
    "channels",
    "enabled",
    "disabled",
    "health",
    "status",
    "state",
    "hot_reload",
    "components",
    "capabilities",
}

# Honest error detail — a truthful 404 must never carry a payload (P6-AC-1).
TRUTHFUL_404_BODY = {"detail": "Not Found"}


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
# BI6-1 .. BI6-5 — primary origin (admin posture)
# ---------------------------------------------------------------------------


def run_primary(base: str, artifacts_dir: Path) -> None:
    cookies, csrf = login(base)
    gh = governed_headers(cookies, csrf)
    ch = {"Cookie": cookie_header(cookies)}

    # ---- BI6-1: governed pathway intact post-P6 -------------------------
    login_body = json.loads(
        http("POST", base, "/auth/login",
             body={"username": "admin", "password": PASSWORD})[2]
    )
    user = login_body.get("user", {})
    record(
        "BI6-1-LOGIN-200",
        "BI6-1 (governed pathway intact)",
        "POST /auth/login -> 200 {status: ok}",
        f"POST /auth/login -> 200; status={login_body.get('status')}",
        login_body.get("status") == "ok",
    )
    record(
        "BI6-1-ROLE-RESOLUTION",
        "BI6-1 (role resolution — session is the authority object)",
        "roles resolved from the RoleManager (default store: admin -> [admin])",
        f"login user.user_id={user.get('user_id')}; roles={user.get('roles')}",
        user.get("user_id") == "admin" and user.get("roles") == ["admin"],
    )
    status, _, _ = http("GET", base, "/auth/me", headers=ch)
    record(
        "BI6-1-SESSION",
        "BI6-1 (session evidence; ONE cookie model)",
        "session cookie authenticates /auth/me -> 200",
        f"GET /auth/me -> {status}; cookies={sorted(cookies)}",
        status == 200 and set(cookies) == {"session_id", "csrf_token"},
    )
    status, _, _ = http("GET", base, "/api/runtime/summary", headers=ch)
    record(
        "BI6-1-RUNTIME-200",
        "BI6-1 (authorised runtime READ)",
        "authenticated session reaches governed READ -> 200",
        f"GET /api/runtime/summary -> {status}",
        status == 200,
    )

    # ---- BI6-2: plugin catalogue — Registry State only (D-2) ------------
    status, _, body = http("GET", base, "/api/runtime/plugins", headers=ch)
    catalogue = json.loads(body) if status == 200 else {}
    record(
        "BI6-2-CATALOGUE-200",
        "BI6-2 (catalogue served, READ-gated)",
        "GET /api/runtime/plugins -> 200 (READ) for the authenticated operator",
        f"GET /api/runtime/plugins -> {status}; source={catalogue.get('source')}; count={catalogue.get('count')}",
        status == 200 and catalogue.get("source") == "registry",
    )
    plugins = catalogue.get("plugins", []) if isinstance(catalogue.get("plugins"), list) else []
    clean = all(
        set(p.keys()) <= {"category", "governance_posture", "key", "metadata",
                          "namespace", "provenance_hash", "type_name", "version"}
        and not FORBIDDEN_SYNTHETIC_KEYS & set(p.keys())
        for p in plugins
    )
    record(
        "BI6-2-REGISTRY-STATE-ONLY",
        "BI6-2 (P6-AC-1/D-2: Registry State projection only)",
        "every entry is the registry projection; no health/enabled/UI/hot-reload "
        "state synthesised for any plugin",
        (
            f"count={len(plugins)}; "
            + (
                f"keys={sorted(plugins[0].keys())}"
                if plugins
                else "registry exposes no plugin entries (truthful empty catalogue)"
            )
        ),
        clean,
    )
    status, _, body = http("GET", base, "/api/security/policy", headers=ch)
    policy = json.loads(body) if status == 200 else {}
    published = policy.get("route_permissions", {})
    record(
        "BI6-2-POLICY-PUBLISHED",
        "BI6-2 (P6-AC-2: route + policy surface simultaneously)",
        "GET /api/runtime/plugins classified READ in ROUTE_PERMISSIONS AND "
        "published at /api/security/policy",
        f"published['GET /api/runtime/plugins']={published.get('GET /api/runtime/plugins')}",
        published.get("GET /api/runtime/plugins") == "read",
    )

    # ---- BI6-3: truthful Unknown paths (D-1 / D-4 / Truthful 404) -------
    for path, tag in (
        ("/api/runtime/background", "BI6-3-BACKGROUND-404"),
        ("/api/mesh/topology", "BI6-3-MESH-404"),
        ("/api/mesh/chaos/stats", "BI6-3-CHAOS-404"),
    ):
        status, _, body = http("GET", base, path, headers=ch)
        payload: dict = {}
        try:
            payload = json.loads(body)
        except Exception:
            pass
        record(
            tag,
            "BI6-3 (Truthful 404 Principle: absent capability stays absent)",
            f"GET {path} -> 404 with honest error detail; never a payload",
            f"GET {path} -> {status}; body={body[:80]}",
            status == 404 and payload == TRUTHFUL_404_BODY,
        )

    # ---- BI6-4: live execution path still real end-to-end ---------------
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
            # (10 Hz throttle may coalesce started+completed — either phase
            # carries the real identity).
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
        "BI6-4-WS-UPGRADE",
        "BI6-4 (authenticated live channel upgrade intact)",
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
        "BI6-4-EXEC-EVENT",
        "BI6-4 (real execution event on the `executions` channel)",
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
        "BI6-4-POLL-TRACE",
        "BI6-4 (real trace evidence; AP-1 provenance)",
        "GET /api/live/executions -> 200 with the real completed event (trace hash present)",
        (
            f"GET /api/live/executions -> {status}; phase={poll_data.get('phase')}; "
            f"exec_id={poll_data.get('exec_id')}; trace_hash={'present' if poll_data.get('trace_hash') else 'ABSENT'}"
        ),
        status == 200
        and poll_data.get("phase") in ("completed", "failed")
        and bool(poll_data.get("trace_hash")),
    )

    # ---- BI6-5: security-policy observability ---------------------------
    status, _, body = http("GET", base, "/api/security/policy", headers=ch)
    mechanisms = policy.get("mechanisms", [])
    mech_names = {m.get("mechanism") for m in mechanisms}
    all_traced = all(
        m.get("runtime") and m.get("policy") and m.get("evidence") for m in mechanisms
    )
    record(
        "BI6-5-POLICY-200",
        "BI6-5 (policy surface reachable through the governed path)",
        "GET /api/security/policy -> 200 for the authenticated operator",
        f"GET /api/security/policy -> {status}",
        status == 200,
    )
    record(
        "BI6-5-MECH-TRACED",
        "BI6-5 (mechanisms: authentication + authorisation, all traced)",
        "mechanisms include authentication AND authorisation; every mechanism "
        "carries runtime/policy/evidence traceability",
        f"mechanisms={sorted(x for x in mech_names if x)}; all_traced={all_traced}",
        {"authentication", "authorisation"} <= mech_names and all_traced,
    )
    role_store = policy.get("role_store", {})
    record(
        "BI6-5-ROLE-STORE",
        "BI6-5 (role posture as data — deny-by-default)",
        "role_store published with deny_by_default and resolved assignments",
        f"role_store.deny_by_default={role_store.get('deny_by_default')}; "
        f"assignments={role_store.get('assignments')}",
        role_store.get("deny_by_default") is True
        and role_store.get("assignments") == {"admin": ["admin"]},
    )


# ---------------------------------------------------------------------------
# BI6-6 — negative origin (viewer Test Role Configuration)
# ---------------------------------------------------------------------------


def run_negative(base: str, tmp_dir: Path) -> None:
    cookies, csrf = login(base)
    gh = governed_headers(cookies, csrf)
    ch = {"Cookie": cookie_header(cookies)}

    # Catalogue READ is permitted for the viewer (READ class).
    status, _, body = http("GET", base, "/api/runtime/plugins", headers=ch)
    catalogue = json.loads(body) if status == 200 else {}
    record(
        "BI6-6-VIEWER-CATALOGUE-200",
        "BI6-6 (permitted READ for the test subject)",
        "viewer session reaches the READ-classified catalogue -> 200",
        f"GET /api/runtime/plugins (viewer) -> {status}; source={catalogue.get('source')}",
        status == 200 and catalogue.get("source") == "registry",
    )

    # Authenticated but NOT authorised: EXECUTE still denied post-P6.
    status, _, body = http("POST", base, "/api/execute", body={"query": "x"}, headers=gh)
    detail: dict = {}
    try:
        detail = json.loads(body).get("detail", {})
    except Exception:
        pass
    if not isinstance(detail, dict):
        detail = {}
    record(
        "BI6-6-EXECUTE-403",
        "BI6-6 (WS3-AC-7 regression: Authenticated != Authorised)",
        "403 with named required permission and effective roles",
        (
            f"POST /api/execute (viewer, governed CSRF) -> {status}; "
            f"required={detail.get('required_permission')}; roles={detail.get('effective_roles')}"
        ),
        status == 403
        and detail.get("required_permission") == "execute"
        and detail.get("effective_roles") == ["viewer"],
    )

    # 401 vs 403 remain distinct properties (WS-1 vs WS-3).
    status_no_auth, _, _ = http("GET", base, "/api/runtime/summary")
    status_viewer, _, _ = http("GET", base, "/api/runtime/summary", headers=ch)
    record(
        "BI6-6-401-VS-403",
        "BI6-6 (property distinction intact post-P6)",
        "unauthenticated -> 401 (WS-1); authenticated viewer on permitted "
        "READ -> 200 (WS-3)",
        (
            f"GET /api/runtime/summary unauthenticated -> {status_no_auth}; "
            f"viewer -> {status_viewer}"
        ),
        status_no_auth == 401 and status_viewer == 200,
    )


# ---------------------------------------------------------------------------


def main() -> int:
    log("P6 BURN-IN — truthful surface completion validation (DEMO-AL:1-P6-OPEN-01)")
    log(f"primary estate: {_TMP}")

    import chorais.cli.cognition_integration as cognition_integration_module
    from chorais.cli.cognition_integration import build_runtime_hub
    from chorais.providers.mock_provider import MockProviderAdapter
    from chorais.web.live.manager import reset_manager
    from chorais.web.live.polling import reset_polling_handler
    from chorais.web.live.websocket import reset_websocket_manager
    from sutarti.runtime.core import SutartiRuntime

    # Real hub, one real deterministic provider registration — BI6-4 observes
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
            PRIMARY_PORT, "sutarti-p6-burnin-primary", Path(_TMP)
        )
        log(f"primary origin healthy at {base}")
        try:
            run_primary(base, Path(_TMP))
        finally:
            server.should_exit = True
            thread.join(timeout=5)

        # ---- negative origin: Test Role Configuration (viewer) ----------
        neg_tmp = Path(tempfile.mkdtemp(prefix="p6-burnin-neg-"))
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
            NEGATIVE_PORT, "sutarti-p6-burnin-negative", neg_tmp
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
        (RESULTS / "P6-BURN-IN.log").write_text("\n".join(_log_lines) + "\n")
        (RESULTS / "P6-BURN-IN.json").write_text(
            json.dumps(
                {
                    "authority": "DEMO-AL:1-P6-OPEN-01",
                    "work_package": "P6",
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
