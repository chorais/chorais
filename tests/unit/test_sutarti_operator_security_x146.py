"""WS-1 (DEMO-ALIGNMENT / DEMO-AL:1) — governed security estate suite.

CAND-0146 P1 (Authentication Plane) + P2 (Unified Security Policy Module),
executed as a single evidence-producing stream into the sutarti operator
origin. Authority guidance recorded in the tranche session log §6; the
acceptance criteria WS1-AC-1..AC-6 are asserted here by name so the suite is
directly citable as Runtime Evidence.

Validated posture: ONE session model, ONE CSRF model, ONE authentication
authority, ONE rate-limit engine (algorithm = policy choice), ONE middleware.
Unauthenticated operator access is not authoritative (WS1-AC-1);
/api/shutdown and /api/cluster/proxy are reachable only through the governed
path (WS1-AC-2). Credentials are pre-seeded at a tmp policy path — the suite
never touches the real ``~/.chorais`` estate (hermetic, no credential
generation as a side effect).

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-EVIDENCE.md
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.security import (
    OperatorAuthService,
    OperatorSessionStore,
    describe_security_mechanisms,
    load_security_policy,
)

PASSWORD = "ws1-operator-pass-123"
CSRF_HEADER = "X-CSRF-Token"


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


@pytest.fixture()
def ws1_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Hermetic security estate: credential file and policy location pointed
    at tmp; the real ~/.chorais estate is never read or written."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    # WS-3: the role store is part of the security estate — keep it hermetic
    # so the real ~/.chorais/roles.yaml can never leak into the run.
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    return tmp_path


@pytest.fixture()
def client(ws1_env: Path) -> TestClient:
    runtime = SutartiRuntime(node_id="sutarti-ws1-test")
    app = create_sutarti_api(runtime, artifacts_dir=ws1_env)
    with TestClient(app) as test_client:
        yield test_client


def _login(client: TestClient) -> str:
    """Authenticate as the operator; returns the CSRF token (cookies are
    retained by the TestClient's cookie jar)."""
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "ok"
    assert body["user"] == {
        "user_id": "admin",
        "email": "admin@localhost",
        "roles": ["admin"],
    }
    return body["csrf_token"]


def _policy_app(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    policy_yaml: str,
) -> TestClient:
    """App built under a specific written security policy (Configuration
    Evidence: behaviour is policy-driven, not code-literal)."""
    policy_path = tmp_path / "security.yaml"
    policy_path.write_text(policy_yaml, encoding="utf-8")
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(policy_path))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    runtime = SutartiRuntime(node_id="sutarti-ws1-policy-test")
    app = create_sutarti_api(runtime, artifacts_dir=tmp_path)
    return TestClient(app)


# ---------------------------------------------------------------------------
# WS1-AC-1 / AC-5: unauthenticated access is not authoritative; one
# authentication authority
# ---------------------------------------------------------------------------


class TestAuthenticationPlane:
    def test_login_and_authenticated_access(self, client: TestClient) -> None:
        csrf = _login(client)
        me = client.get("/auth/me")
        assert me.status_code == 200
        assert me.json()["user"]["user_id"] == "admin"
        # Session + CSRF cookies carry the ONE policy flag set (no drift).
        set_cookie = me.headers["set-cookie"].lower()
        assert "httponly" in set_cookie  # session cookie policy applied
        assert csrf  # response parity with the Presence login contract

    def test_unauthenticated_api_rejected(self, client: TestClient) -> None:
        assert client.get("/api/runtime/summary").status_code == 401
        assert client.post("/api/execute", json={"query": "x"}).status_code == 401
        assert client.get("/api/security/policy").status_code == 401

    def test_invalid_credentials_rejected(self, client: TestClient) -> None:
        for username, password in (("admin", "wrong-password"), ("root", PASSWORD)):
            response = client.post(
                "/auth/login", json={"username": username, "password": password}
            )
            assert response.status_code == 401

    def test_exempt_paths_reachable_unauthenticated(self, client: TestClient) -> None:
        # /api/health and /api/ready are policy-declared exempt: probes stay
        # probeable while every other /api/ surface is governed. Readiness
        # may truthfully report 503 (runtime not started) — the security
        # property under test is reachability, i.e. never 401/403.
        assert client.get("/api/health").status_code == 200
        assert client.get("/api/ready").status_code not in (401, 403)

    def test_shutdown_and_proxy_require_auth(self, client: TestClient) -> None:
        # WS1-AC-2: destructive endpoints are reachable only through the
        # governed path — never exempt, never anonymous.
        assert client.post("/api/shutdown").status_code == 401
        assert client.post(
            "/api/cluster/proxy", json={"peer_node_id": "x", "path": "/"}
        ).status_code == 401

        csrf = _login(client)
        gated = client.post("/api/shutdown", headers={CSRF_HEADER: csrf})
        # Past the security gate (any non-auth outcome is runtime behaviour).
        assert gated.status_code not in (401, 403)
        proxy = client.post(
            "/api/cluster/proxy",
            json={"peer_node_id": "unknown-peer", "path": "/"},
            headers={CSRF_HEADER: csrf},
        )
        assert proxy.status_code not in (401, 403)

    def test_logout_revokes_session(self, client: TestClient) -> None:
        _login(client)
        assert client.get("/auth/me").status_code == 200
        client.post("/auth/logout")
        assert client.get("/auth/me").status_code == 401

    def test_security_policy_view_is_auth_gated(self, client: TestClient) -> None:
        _login(client)
        body = client.get("/api/security/policy").json()
        assert body["policy"]["session"]["cookie_name"] == "session_id"
        mechanisms = {m["mechanism"] for m in body["mechanisms"]}
        # WS1-AC-6: every protection mechanism self-describes its
        # runtime/policy/evidence trace at runtime.
        assert mechanisms == {
            "authentication",
            "session",
            "csrf",
            "rate_limiting",
            "cors",
            "security_headers",
            "destructive_endpoint_protection",
            "websocket_handshake_auth",
            "authorisation",  # WS-3: unified authorisation layer (P3)
            "api_token",  # AL3-WP-3 Stream A: governed CLI token exchange
        }
        for mechanism in body["mechanisms"]:
            assert mechanism["runtime"] and mechanism["policy"] and mechanism["evidence"]


# ---------------------------------------------------------------------------
# WS1-AC-3: ONE session model
# ---------------------------------------------------------------------------


class TestSessionModel:
    def test_session_sliding_expiry(self, ws1_env: Path) -> None:
        policy = load_security_policy()
        store = OperatorSessionStore(policy)
        session = store.create("admin", "admin@localhost", ["admin"])
        assert store.get(session.session_id) is not None
        # Expired sessions are revoked, not hidden.
        session.last_seen = time.time() - policy.session.expiry_seconds - 1
        assert store.get(session.session_id) is None
        assert store.get(session.session_id) is None  # stays revoked

    def test_fingerprint_binding(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        client = _policy_app(
            tmp_path,
            monkeypatch,
            policy_yaml="session:\n  fingerprint_binding: ip_ua\n",
        )
        with client:
            csrf = _login(client)
            # Same client (TestClient keeps a stable UA) still authorised.
            assert client.get("/auth/me").status_code == 200
            # A different client fingerprint revokes the bound session.
            assert (
                client.get("/auth/me", headers={"User-Agent": "ws1-attacker/1.0"}).status_code
                == 401
            )
            # Even a valid CSRF replay cannot resurrect a revoked session.
            assert (
                client.post("/api/cluster/join", json={}, headers={CSRF_HEADER: csrf}).status_code
                == 401
            )

    def test_single_session_model_on_the_origin(self, client: TestClient) -> None:
        # The only cookies the origin ever sets are the ONE session model's.
        _login(client)
        names = {c.name for c in client.cookies.jar}
        assert names == {"session_id", "csrf_token"}


# ---------------------------------------------------------------------------
# WS1-AC-4: ONE CSRF model
# ---------------------------------------------------------------------------


class TestCsrfModel:
    def test_mutating_requires_csrf(self, client: TestClient) -> None:
        _login(client)
        missing = client.post(
            "/api/cluster/join", json={"peer_node_id": "x", "peer_endpoint": "y"}
        )
        assert missing.status_code == 403
        assert missing.json()["detail"] == "Missing CSRF token in header"

        wrong = client.post(
            "/api/cluster/join",
            json={"peer_node_id": "x", "peer_endpoint": "y"},
            headers={CSRF_HEADER: "forged-token"},
        )
        assert wrong.status_code == 403

    def test_mutating_with_valid_csrf_passes_gate(self, client: TestClient) -> None:
        csrf = _login(client)
        response = client.post(
            "/api/cluster/join",
            json={"peer_node_id": "x", "peer_endpoint": "y"},
            headers={CSRF_HEADER: csrf},
        )
        assert response.status_code not in (401, 403)

    def test_csrf_lockout(self, client: TestClient) -> None:
        _login(client)
        for _ in range(4):
            response = client.post("/api/cluster/join", json={})
            assert response.json()["detail"] == "Missing CSRF token in header"
        # Fifth failure locks the session out (policy: max_validation_failures).
        locked = client.post("/api/cluster/join", json={})
        assert locked.json()["detail"] == "Session locked after repeated CSRF validation failures"
        assert client.get("/auth/me").status_code == 401  # session revoked


# ---------------------------------------------------------------------------
# WS1-AC-6: ONE rate-limit engine; the algorithm is a policy choice
# ---------------------------------------------------------------------------


class TestRateLimiting:
    def test_rate_limit_429(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        client = _policy_app(
            tmp_path,
            monkeypatch,
            policy_yaml=(
                "rate_limit:\n"
                "  enabled: true\n"
                "  algorithm: sliding_window\n"
                "  window_seconds: 60\n"
                "  ip_requests_per_window: 2\n"
                "  burst_multiplier: 1.0\n"
            ),
        )
        with client:
            first = client.get("/api/runtime/summary")
            second = client.get("/api/runtime/summary")
            assert first.status_code == second.status_code == 401  # gate, not limit
            third = client.get("/api/runtime/summary")
            assert third.status_code == 429
            assert third.json()["detail"] == "Rate limit exceeded"
            assert "Retry-After" in third.headers
            assert third.headers["X-RateLimit-Limit"] == "2"
            assert third.headers["X-RateLimit-Remaining"] == "0"
            # Exempt paths stay probeable under the same policy.
            assert client.get("/api/health").status_code == 200

    def test_rate_limit_policy_algorithms(self) -> None:
        for algorithm in ("sliding_window", "token_bucket"):
            policy = load_security_policy(
                environ={},
            )
            from dataclasses import replace as dc_replace

            policy = dc_replace(
                policy,
                rate_limit=dc_replace(policy.rate_limit, algorithm=algorithm),
            )
            from sutarti.web.security import RateLimitEngine

            engine = RateLimitEngine(policy.rate_limit)
            allowed, _ = engine.check_ip("203.0.113.9")
            assert allowed, f"{algorithm} should admit the first request"

    def test_unknown_algorithm_fails_loudly(self) -> None:
        from dataclasses import replace as dc_replace

        from sutarti.web.security import RateLimitEngine

        policy = load_security_policy(environ={})
        policy = dc_replace(
            policy, rate_limit=dc_replace(policy.rate_limit, algorithm="nope")
        )
        with pytest.raises(ValueError, match="Unknown rate-limit algorithm"):
            RateLimitEngine(policy.rate_limit)


# ---------------------------------------------------------------------------
# CORS policy (credentials forced off under wildcard — no fabricated claims)
# ---------------------------------------------------------------------------


class TestCorsPolicy:
    def test_cors_policy_wildcard_disables_credentials(self) -> None:
        wildcard = load_security_policy(environ={"SUTARTI_CORS_ORIGINS": "*"})
        assert wildcard.cors.allow_origins == ("*",)
        assert wildcard.cors.allow_credentials is False

        explicit = load_security_policy(
            environ={"SUTARTI_CORS_ORIGINS": "http://127.0.0.1:5173"}
        )
        assert explicit.cors.allow_origins == ("http://127.0.0.1:5173",)
        assert explicit.cors.allow_credentials is True

    def test_strict_policy_schema_fails_loudly(self, tmp_path: Path) -> None:
        policy_path = tmp_path / "bad.yaml"
        policy_path.write_text("session:\n  cookie_name: session_id\n  bogus: 1\n")
        with pytest.raises(ValueError, match="unknown 'session' keys"):
            load_security_policy(path=policy_path)

    def test_preflight_answered_before_auth_gate(self, client: TestClient) -> None:
        # CORS is the outermost middleware: the browser's OPTIONS preflight is
        # answered without an operator session.
        preflight = client.options(
            "/api/execute",
            headers={
                "Origin": "http://127.0.0.1:5173",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "X-CSRF-Token",
            },
        )
        assert preflight.status_code == 200
        assert preflight.headers["access-control-allow-origin"] == "http://127.0.0.1:5173"
        assert preflight.headers["access-control-allow-credentials"] == "true"


# ---------------------------------------------------------------------------
# Security headers
# ---------------------------------------------------------------------------


def test_security_headers_applied(client: TestClient) -> None:
    _login(client)
    response = client.get("/api/runtime/summary")
    assert response.status_code == 200
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "SAMEORIGIN"
    assert "Referrer-Policy" in response.headers


# ---------------------------------------------------------------------------
# WebSocket handshake authentication (middleware cannot see WS scopes)
# ---------------------------------------------------------------------------


def _session_cookie(client: TestClient) -> str:
    value = client.cookies.get("session_id")
    assert value
    return f"session_id={value}"


# AL3-WP-2 (DEMO-AL:3, A-2): the HITL-2 channels (/ws/presence, /ws/cluster,
# /ws/observability, /ws/registry) were archived under Q1 — /ws/live is the
# retained governed live channel and carries the WS-1 handshake invariant.
@pytest.mark.parametrize("path", ["/ws/live"])
def test_websocket_requires_session(client: TestClient, path: str) -> None:
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect(path):
            pass


def test_websocket_accepts_authenticated_session(client: TestClient) -> None:
    _login(client)
    with client.websocket_connect(
        "/ws/live", headers={"cookie": _session_cookie(client)}
    ):
        pass  # handshake accepted; context exit closes the session cleanly


def test_websocket_live_accepts_authenticated_session(client: TestClient) -> None:
    _login(client)
    with client.websocket_connect(
        "/ws/live", headers={"cookie": _session_cookie(client)}
    ) as ws:
        ws.send_json({"action": "subscribe", "channel": "runtime_summary"})


# ---------------------------------------------------------------------------
# Lazy credential materialisation (no side effects at app construction)
# ---------------------------------------------------------------------------


def test_app_construction_does_not_generate_credentials(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv(
        "SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "never-created.pass")
    )
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    runtime = SutartiRuntime(node_id="sutarti-ws1-lazy")
    app = create_sutarti_api(runtime, artifacts_dir=tmp_path)
    assert app is not None
    assert not (tmp_path / "never-created.pass").exists()

    service = OperatorAuthService(load_security_policy())
    service.authenticate("admin", "whatever")
    assert (tmp_path / "never-created.pass").exists()  # first login materialises it


def test_mechanism_catalog_is_nonempty() -> None:
    mechanisms = describe_security_mechanisms()
    assert len(mechanisms) >= 8
    for entry in mechanisms:
        assert set(entry) == {"mechanism", "runtime", "policy", "evidence"}
