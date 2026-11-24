"""WS-1 burn-in harness (DEMO-ALIGNMENT / DEMO-AL:1).

Authority: session-log §9 — "Execute burn-in validation. Capture operator
evidence. Evaluate WS1-AC-1 through WS1-AC-6 against live behaviour."

This harness drives a REAL uvicorn-served sutarti operator origin (real
HTTP requests, real WebSocket handshakes — not TestClient) and evaluates
every WS-1 acceptance criterion against observed live behaviour. Results go
to WS1-BURN-IN.log (human) and WS1-BURN-IN.json (machine evidence).

Hermetic: credential material is pre-seeded at a tmp policy path via the
SUTARTI_ADMIN_PASSWORD_FILE / SUTARTI_SECURITY_POLICY overrides; the real
~/.chorais estate is never read or written by the harness.

Run:  python tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-BURN-IN.py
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

HOST = "127.0.0.1"
PORT = 8792  # dedicated burn-in port; never the operator's :8377
BASE = f"http://{HOST}:{PORT}"
PASSWORD = "ws1-burnin-operator-pass"
RESULTS = Path(__file__).resolve().parent

# Hermetic governed estate BEFORE any app construction.
_TMP = tempfile.mkdtemp(prefix="ws1-burnin-")
os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = str(Path(_TMP) / "admin.pass")
os.environ["SUTARTI_SECURITY_POLICY"] = str(Path(_TMP) / "security.yaml")
(Path(_TMP) / "admin.pass").write_bytes(
    bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
)

from websockets.sync.client import connect as ws_connect  # noqa: E402

from sutarti.runtime.core import SutartiRuntime  # noqa: E402
from sutarti.web.api import create_sutarti_api  # noqa: E402

CHECKS: list[dict] = []
_log_lines: list[str] = []


def log(line: str = "") -> None:
    stamp = datetime.now(timezone.utc).strftime("%H:%M:%S")
    entry = f"[{stamp}] {line}"
    print(entry, flush=True)
    _log_lines.append(entry)


def record(check_id: str, criterion: str, expected: str, observed: str, passed: bool) -> None:
    CHECKS.append(
        {
            "check": check_id,
            "criterion": criterion,
            "expected": expected,
            "observed": observed,
            "passed": passed,
            "at": datetime.now(timezone.utc).isoformat(),
        }
    )
    log(f"{'PASS' if passed else 'FAIL'}  {check_id}: {observed}")


def http(method: str, path: str, *, body: dict | None = None, headers: dict | None = None):
    """Real HTTP request against the live origin. Returns (status, headers, text)."""
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(
        BASE + path, data=data, method=method, headers=headers or {}
    )
    if data is not None:
        request.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(request, timeout=10) as resp:
            return resp.status, resp.headers, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, err.headers, err.read().decode("utf-8", "replace")


def main() -> int:
    log("WS-1 BURN-IN — live operator origin validation")
    log(f"origin: {BASE}  (credential material: {_TMP})")

    # ---- Start the real operator origin --------------------------------
    runtime = SutartiRuntime(node_id="sutarti-ws1-burnin")
    app = create_sutarti_api(runtime, artifacts_dir=_TMP)
    import uvicorn

    config = uvicorn.Config(app, host=HOST, port=PORT, log_level="warning")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            status, _, _ = http("GET", "/api/health")
            if status == 200:
                break
        except Exception:
            pass
        time.sleep(0.2)
    else:
        log("FATAL: origin did not become healthy in time")
        return 2
    log("origin healthy")

    try:
        _run_checks()
    finally:
        server.should_exit = True
        thread.join(timeout=5)

    passed = sum(1 for c in CHECKS if c["passed"])
    log("")
    log(f"BURN-IN RESULT: {passed}/{len(CHECKS)} checks passed")
    return 0 if passed == len(CHECKS) else 1


def _run_checks() -> None:
    cookies: dict[str, str] = {}
    csrf = ""

    # ---- Probe reachability (exempt path) ------------------------------
    status, _, body = http("GET", "/api/health")
    record(
        "B-EXEMPT-HEALTH",
        "WS1-AC-1 (exempt probe paths stay reachable)",
        "200 unauthenticated on /api/health",
        f"GET /api/health -> {status}",
        status == 200,
    )

    # ---- AC-1: unauthenticated access is not authoritative -------------
    status, _, body = http("GET", "/api/runtime/summary")
    record(
        "AC1-API-401",
        "WS1-AC-1",
        "401 with governed detail on unauthenticated /api/*",
        f"GET /api/runtime/summary -> {status} {body.strip()[:80]}",
        status == 401 and "Authentication required" in body,
    )
    status, _, _ = http("GET", "/api/security/policy")
    record(
        "AC1-POLICY-401",
        "WS1-AC-1",
        "401 on unauthenticated /api/security/policy",
        f"GET /api/security/policy -> {status}",
        status == 401,
    )
    status, _, _ = http("GET", "/api/live/runtime_summary")
    record(
        "AC1-LIVE-401",
        "WS1-AC-1",
        "401 on unauthenticated polling fallback",
        f"GET /api/live/runtime_summary -> {status}",
        status == 401,
    )

    # ---- AC-2: destructive endpoints behind the governed path ----------
    status, _, _ = http("POST", "/api/shutdown")
    record(
        "AC2-SHUTDOWN-401",
        "WS1-AC-2",
        "401 unauthenticated POST /api/shutdown",
        f"POST /api/shutdown -> {status}",
        status == 401,
    )
    status, _, _ = http("POST", "/api/cluster/proxy", body={"peer_node_id": "x"})
    record(
        "AC2-PROXY-401",
        "WS1-AC-2",
        "401 unauthenticated POST /api/cluster/proxy",
        f"POST /api/cluster/proxy -> {status}",
        status == 401,
    )

    # ---- AC-5: one authentication authority ----------------------------
    status, _, _ = http(
        "POST", "/auth/login", body={"username": "admin", "password": "wrong"}
    )
    record(
        "AC5-BAD-CRED-401",
        "WS1-AC-5",
        "401 on invalid credentials",
        f"POST /auth/login (wrong password) -> {status}",
        status == 401,
    )

    status, headers, body = http(
        "POST", "/auth/login", body={"username": "admin", "password": PASSWORD}
    )
    set_cookies = headers.get_all("Set-Cookie") or []
    for raw in set_cookies:
        name, _, value = raw.partition("=")
        cookies[name.strip()] = value.split(";")[0]
    csrf = json.loads(body).get("csrf_token", "") if status == 200 else ""
    parity = status == 200 and json.loads(body).get("status") == "ok"
    session_flagged = any("session_id=" in c and "httponly" in c.lower() for c in set_cookies)
    csrf_readable = any(
        c.startswith("csrf_token=") and "httponly" not in c.lower() for c in set_cookies
    )
    record(
        "AC5-LOGIN-200",
        "WS1-AC-5 + Presence wire contract",
        "200 {status: ok, user(admin), csrf_token}; HttpOnly session_id cookie + JS-readable csrf_token cookie",
        f"POST /auth/login -> {status}; cookies={sorted(cookies)}; "
        f"session HttpOnly={session_flagged}; csrf readable={csrf_readable}",
        parity and session_flagged and csrf_readable,
    )

    cookie_header = "; ".join(f"{k}={v}" for k, v in cookies.items())

    # ---- AC-3: one session model ---------------------------------------
    status, _, body = http("GET", "/auth/me", headers={"Cookie": cookie_header})
    record(
        "AC3-ME-200",
        "WS1-AC-3",
        "200 /auth/me with admin identity from the session cookie",
        f"GET /auth/me -> {status} {body.strip()[:80]}",
        status == 200 and "admin" in body,
    )
    record(
        "AC3-COOKIE-MODEL",
        "WS1-AC-3 (ONE cookie model)",
        "exactly {session_id, csrf_token} cookies issued by the origin",
        f"cookies observed: {sorted(cookies)}",
        set(cookies) == {"session_id", "csrf_token"},
    )

    # ---- AC-4: one CSRF model ------------------------------------------
    status, _, body = http(
        "POST",
        "/api/cluster/join",
        body={"peer_node_id": "burnin-peer", "peer_endpoint": "http://127.0.0.1:1"},
        headers={"Cookie": cookie_header},
    )
    record(
        "AC4-CSRF-403",
        "WS1-AC-4",
        "403 'Missing CSRF token in header' for mutating call without header",
        f"POST /api/cluster/join (no CSRF) -> {status} {body.strip()[:60]}",
        status == 403 and "Missing CSRF token in header" in body,
    )
    status, _, body = http(
        "POST",
        "/api/cluster/join",
        body={"peer_node_id": "burnin-peer", "peer_endpoint": "http://127.0.0.1:1"},
        headers={"Cookie": cookie_header, "X-CSRF-Token": "forged"},
    )
    record(
        "AC4-CSRF-FORGED-403",
        "WS1-AC-4",
        "403 for forged CSRF header",
        f"POST /api/cluster/join (forged token) -> {status}",
        status == 403,
    )
    status, _, _ = http(
        "POST",
        "/api/cluster/join",
        body={"peer_node_id": "burnin-peer", "peer_endpoint": "http://127.0.0.1:1"},
        headers={"Cookie": cookie_header, "X-CSRF-Token": csrf},
    )
    record(
        "AC4-CSRF-VALID-PASSES",
        "WS1-AC-4",
        "valid CSRF passes the gate (outcome is runtime behaviour, not 401/403)",
        f"POST /api/cluster/join (valid CSRF) -> {status}",
        status not in (401, 403),
    )

    # ---- AC-2 with credentials: destructive endpoints reachable only
    #      through the governed path ---------------------------------------
    status, _, _ = http(
        "POST",
        "/api/shutdown",
        headers={"Cookie": cookie_header, "X-CSRF-Token": csrf},
    )
    record(
        "AC2-SHUTDOWN-GOVERNED",
        "WS1-AC-2",
        "authenticated + CSRF-validated POST /api/shutdown passes the gate",
        f"POST /api/shutdown (governed) -> {status}",
        status not in (401, 403),
    )
    status, _, _ = http(
        "POST",
        "/api/cluster/proxy",
        body={"peer_node_id": "unknown-peer", "path": "/"},
        headers={"Cookie": cookie_header, "X-CSRF-Token": csrf},
    )
    record(
        "AC2-PROXY-GOVERNED",
        "WS1-AC-2",
        "authenticated + CSRF-validated POST /api/cluster/proxy passes the gate",
        f"POST /api/cluster/proxy (governed, unknown peer) -> {status}",
        status not in (401, 403),
    )

    # ---- AC-6: traceability surface ------------------------------------
    status, _, body = http("GET", "/api/security/policy", headers={"Cookie": cookie_header})
    mechanisms: list[dict] = []
    if status == 200:
        payload = json.loads(body)
        mechanisms = payload.get("mechanisms", [])
    complete = all(
        m.get("mechanism") and m.get("runtime") and m.get("policy") and m.get("evidence")
        for m in mechanisms
    )
    record(
        "AC6-MECH-TRACE",
        "WS1-AC-6",
        "/api/security/policy serves every mechanism with runtime+policy+evidence trace",
        f"GET /api/security/policy -> {status}; mechanisms={len(mechanisms)}; "
        f"all traced={complete}",
        status == 200 and len(mechanisms) >= 8 and complete,
    )
    policy_ok = status == 200 and json.loads(body).get("policy", {}).get("session", {}).get(
        "cookie_name"
    ) == "session_id"
    record(
        "AC6-POLICY-DATA",
        "WS1-AC-6 (Configuration Evidence)",
        "effective policy served as data at runtime",
        f"policy.session.cookie_name={json.loads(body).get('policy', {}).get('session', {}).get('cookie_name') if status == 200 else 'n/a'}",
        policy_ok,
    )

    # ---- Security headers (live response) -------------------------------
    status, headers, _ = http("GET", "/api/runtime/summary", headers={"Cookie": cookie_header})
    record(
        "HDRS-LIVE",
        "HeadersPolicy",
        "X-Content-Type-Options / X-Frame-Options / Referrer-Policy on live response",
        f"GET /api/runtime/summary -> {status}; xcto={headers.get('X-Content-Type-Options')}; "
        f"xfo={headers.get('X-Frame-Options')}; rp={headers.get('Referrer-Policy')}",
        status == 200
        and headers.get("X-Content-Type-Options") == "nosniff"
        and headers.get("X-Frame-Options") == "SAMEORIGIN"
        and bool(headers.get("Referrer-Policy")),
    )

    # ---- CORS preflight (outermost middleware, answered pre-gate) ------
    status, headers, _ = http(
        "OPTIONS",
        "/api/execute",
        headers={
            "Origin": "http://127.0.0.1:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "X-CSRF-Token",
        },
    )
    record(
        "CORS-PREFLIGHT",
        "CorsPolicy (middleware ordering)",
        "200 preflight with allow-origin + allow-credentials, answered before the auth gate",
        f"OPTIONS /api/execute -> {status}; aco={headers.get('Access-Control-Allow-Origin')}; "
        f"acac={headers.get('Access-Control-Allow-Credentials')}",
        status == 200
        and headers.get("Access-Control-Allow-Origin") == "http://127.0.0.1:5173"
        and headers.get("Access-Control-Allow-Credentials") == "true",
    )

    # ---- WebSocket handshake (middleware cannot see WS scopes) ---------
    try:
        ws_connect(f"ws://{HOST}:{PORT}/ws/live", open_timeout=5)
        rejected = False
    except Exception as err:
        rejected = "403" in str(err) or getattr(getattr(err, "response", None), "status_code", None) == 403
    record(
        "WS-REJECT",
        "WS1-AC-1 (websocket scopes)",
        "unauthenticated /ws/live handshake rejected (403)",
        f"ws://.../ws/live (no cookie) -> {'rejected 403' if rejected else 'ACCEPTED (defect)'}",
        rejected,
    )
    ws_message = "connected"
    try:
        conn = ws_connect(
            f"ws://{HOST}:{PORT}/ws/live",
            open_timeout=5,
            additional_headers={"cookie": f"session_id={cookies.get('session_id', '')}"},
        )
        try:
            conn.send(json.dumps({"action": "subscribe", "channel": "runtime_summary"}))
            try:
                first = json.loads(conn.recv(timeout=8))
                ws_message = f"connected; first frame: {str(first)[:60]}"
            except Exception:
                ws_message = "connected; no frame within 8s window"
        finally:
            conn.close()
        accepted = True
    except Exception as err:
        accepted = False
        ws_message = f"handshake failed: {err}"
    record(
        "WS-ACCEPT",
        "WS1-AC-1/AC-3 (websocket scopes)",
        "authenticated /ws/live handshake accepted with the session cookie",
        f"ws://.../ws/live (cookie) -> {ws_message}",
        accepted,
    )

    # ---- Logout revocation (before the rate-limit hammer — the IP tier
    #      would otherwise 429 the logout itself, which is correct engine
    #      behaviour but unusable for this check) -------------------------
    status, _, _ = http(
        "POST", "/auth/logout", headers={"Cookie": cookie_header}
    )
    status_after, _, _ = http("GET", "/auth/me", headers={"Cookie": cookie_header})
    record(
        "AC3-LOGOUT-REVOKE",
        "WS1-AC-3/AC-5",
        "logout revokes the session; /auth/me then 401",
        f"POST /auth/logout -> {status}; GET /auth/me after -> {status_after}",
        status == 200 and status_after == 401,
    )

    # ---- Rate limiting (live 429; last — it exhausts the IP window).
    # Default tier: ip_requests_per_window=300 x burst_multiplier=1.5 -> the
    # cap is 450/window (the engine reports the EFFECTIVE limit), so the
    # probe must exceed 450 requests.
    limited = None
    for attempt in range(1, 520):
        status, headers, body = http("GET", "/api/runtime/summary")
        if status == 429:
            limited = (attempt, headers, body)
            break
    if limited:
        attempt, headers, body = limited
        record(
            "AC6-RL-429",
            "WS1-AC-6 (one rate-limit engine)",
            "429 with Retry-After + X-RateLimit-* once the IP window is exhausted "
            "(effective limit = 300 x burst 1.5 = 450)",
            f"429 after {attempt} unauthenticated requests; Retry-After={headers.get('Retry-After')}; "
            f"limit={headers.get('X-RateLimit-Limit')}; remaining={headers.get('X-RateLimit-Remaining')}",
            headers.get("Retry-After") is not None
            and headers.get("X-RateLimit-Limit") == "450",
        )
    else:
        record(
            "AC6-RL-429",
            "WS1-AC-6 (one rate-limit engine)",
            "429 within the IP window",
            "no 429 observed within 520 requests (defect)",
            False,
        )
    status, _, _ = http("GET", "/api/health")
    record(
        "AC6-RL-EXEMPT",
        "WS1-AC-6 (one rate-limit engine)",
        "exempt /api/health stays probeable while the IP tier is limited",
        f"GET /api/health (limited IP) -> {status}",
        status == 200,
    )


if __name__ == "__main__":
    code = main()
    (RESULTS / "WS1-BURN-IN.log").write_text("\n".join(_log_lines) + "\n", encoding="utf-8")
    (RESULTS / "WS1-BURN-IN.json").write_text(
        json.dumps(
            {
                "harness": str(Path(__file__).name),
                "run_at": datetime.now(timezone.utc).isoformat(),
                "origin": BASE,
                "checks": CHECKS,
                "passed": sum(1 for c in CHECKS if c["passed"]),
                "total": len(CHECKS),
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    sys.exit(code)
