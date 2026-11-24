"""AL3-WP-3 Stream A (DEMO-ALIGNMENT / DEMO-AL:3) — governed CLI API-token mechanism.

Commission: AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01), Stream A "Governed
Token Mechanism". Origin: AD-AL3-WP1-REVIEW-01 Q3 (Sutarti CLI
authentication) and AD-AL3-WP2-REVIEW-01 CC-5.

The mechanism under test:

    POST /auth/token            credential exchange (same OperatorAuthService
                                authenticate path as /auth/login; roles
                                snapshot at issuance — Session Authority
                                Principle)
    Authorization: Bearer       presented per request; middleware resolves
                                the token to a session-shaped authority
                                object; require_permission and
                                ROUTE_PERMISSIONS enforce RBAC UNCHANGED
    POST /auth/token/revoke     teardown by presented credential

Constraints proven here (commission §6 Stream A): no credential bypasses,
no WS-3 exceptions, no RBAC weakening, no anonymous authority escalation.
CSRF is skipped ONLY for header-borne credentials (not ambient) — RBAC is
still enforced on every mutating bearer request.

Hermetic: credential file, policy file, roles file AND token-store file all
live under ``tmp_path``; the real ``~/.chorais`` / ``~/.sutarti`` estate is
never read or written.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-3/AL3-WP3-TOKEN-MECHANISM.md
"""

from __future__ import annotations

import json
import os
import stat
from pathlib import Path

import bcrypt
import httpx
import pytest
from fastapi.testclient import TestClient

from sutarti.cli.client import SutartiClient
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

PASSWORD = "al3wp3-operator-pass-123"
BEARER = {"Authorization": "Bearer {token}"}


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


@pytest.fixture()
def token_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Hermetic token-mechanism estate. SUTARTI_API_TOKENS_FILE points the
    hash-only token store at tmp so no real credential material is touched."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    monkeypatch.setenv("SUTARTI_API_TOKENS_FILE", str(tmp_path / "api_tokens.json"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    return tmp_path


def _app(env: Path, node_id: str = "sutarti-al3wp3-token") -> TestClient:
    runtime = SutartiRuntime(node_id=node_id)
    app = create_sutarti_api(runtime, artifacts_dir=env)
    return TestClient(app)


@pytest.fixture()
def client(token_env: Path) -> TestClient:
    """Default posture: no roles.yaml -> built-in default (admin -> admin)."""
    return _app(token_env)


@pytest.fixture()
def viewer_env(token_env: Path) -> Path:
    """Subject admin assigned ONLY the viewer role: RBAC denials are
    exercised against a genuinely unauthorised authority object."""
    (token_env / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
    )
    return token_env


def _issue(client: TestClient, expect_roles: list[str] | None = None) -> str:
    response = client.post(
        "/auth/token", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "ok"
    assert body["token"]
    if expect_roles is not None:
        assert body["user"]["roles"] == expect_roles
    # No ambient credential may be minted for a header-borne exchange.
    assert "session_id" not in response.cookies
    return body["token"]


# ---------------------------------------------------------------------------
# Token exchange (POST /auth/token)
# ---------------------------------------------------------------------------


def test_token_exchange_valid_credentials(token_env: Path, client: TestClient):
    token = _issue(client, expect_roles=["admin"])
    assert len(token) >= 32


def test_token_exchange_invalid_credentials_401(client: TestClient):
    response = client.post(
        "/auth/token", json={"username": "admin", "password": "wrong-password"}
    )
    assert response.status_code == 401
    assert "Invalid credentials" in response.json()["detail"]


def test_token_exchange_no_role_assignment_403(token_env: Path):
    """Deny-by-default (WS-3 Ruling 1): credential verified but the subject
    has no assigned authority — the exchange is refused, no token is minted."""
    (token_env / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: []\n", encoding="utf-8"
    )
    client = _app(token_env, node_id="sutarti-al3wp3-norole")
    response = client.post(
        "/auth/token", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 403
    assert "no assigned authority" in response.json()["detail"]


# ---------------------------------------------------------------------------
# Bearer resolution through the ONE authorisation model
# ---------------------------------------------------------------------------


def test_bearer_get_classified_route_cookieless_200(client: TestClient):
    token = _issue(client)
    response = client.get(
        "/api/security/policy", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    # The published mechanism catalog now describes the token mechanism —
    # the surface is truthful about its own credential paths.
    mechanisms = {entry["mechanism"] for entry in body["mechanisms"]}
    assert "api_token" in mechanisms


def test_bearer_rbac_enforced_on_mutating_route(viewer_env: Path):
    """The core Stream-A authority property: a bearer credential skips CSRF
    (header-borne, not ambient) but RBAC remains fully enforced — a viewer
    token cannot execute an ADMIN_ACTION capability. The 403 body must name
    the required permission (RBAC denial), proving it is NOT a CSRF failure."""
    client = _app(viewer_env, node_id="sutarti-al3wp3-viewer")
    token = _issue(client, expect_roles=["viewer"])
    response = client.post(
        "/api/shutdown", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 403, response.text
    body = response.json()
    assert body["detail"]["required_permission"] == "admin_action"


def test_bearer_unknown_token_401(client: TestClient):
    """Unknown tokens are absent authority, not hidden authority."""
    response = client.get(
        "/api/security/policy",
        headers={"Authorization": "Bearer not-a-real-token-value"},
    )
    assert response.status_code == 401


def test_bearer_roles_frozen_at_issuance(token_env: Path):
    """Session Authority Principle for tokens: roles resolve exactly once at
    issuance; later role-store edits do not retroactively change the token's
    authority object (and never widen it)."""
    client = _app(token_env, node_id="sutarti-al3wp3-freeze")
    token = _issue(client, expect_roles=["admin"])
    # Re-assign the subject to a lesser role AFTER issuance.
    (token_env / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
    )
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200, response.text
    assert response.json()["user"]["roles"] == ["admin"]


def test_bearer_request_never_receives_session_cookie(client: TestClient):
    """No cookie is minted for a header-borne credential: the synthetic
    session is not a store member and cookie fabrication would be false."""
    token = _issue(client)
    response = client.get(
        "/api/security/policy", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert "session_id" not in response.cookies


# ---------------------------------------------------------------------------
# Token revocation (POST /auth/token/revoke)
# ---------------------------------------------------------------------------


def test_revoke_flow_use_revoke_reuse(token_env: Path):
    client = _app(token_env, node_id="sutarti-al3wp3-revoke")
    token = _issue(client)

    ok = client.get(
        "/api/security/policy", headers={"Authorization": f"Bearer {token}"}
    )
    assert ok.status_code == 200

    revoked = client.post(
        "/auth/token/revoke", headers={"Authorization": f"Bearer {token}"}
    )
    assert revoked.status_code == 200
    assert revoked.json() == {"status": "ok", "revoked": True}

    reuse = client.get(
        "/api/security/policy", headers={"Authorization": f"Bearer {token}"}
    )
    assert reuse.status_code == 401


def test_revoke_without_bearer_401(client: TestClient):
    """The presented credential is the credential revoked: a cookie session
    (or an anonymous caller) cannot revoke a bearer token it does not hold."""
    response = client.post("/auth/token/revoke")
    assert response.status_code == 401
    assert "Bearer token required" in response.json()["detail"]


def test_revoke_invalid_token_401(client: TestClient):
    response = client.post(
        "/auth/token/revoke", headers={"Authorization": "Bearer stale-token"}
    )
    assert response.status_code == 401
    assert "Invalid or already-revoked token" in response.json()["detail"]


# ---------------------------------------------------------------------------
# Hash-only storage invariants (no credential material leakage)
# ---------------------------------------------------------------------------


def test_token_store_file_hash_only_and_0600(token_env: Path, client: TestClient):
    token = _issue(client)
    store_path = Path(os.environ["SUTARTI_API_TOKENS_FILE"])
    assert store_path.exists()
    mode = stat.S_IMODE(store_path.stat().st_mode)
    assert mode == 0o600, f"token store must be owner-only, got {oct(mode)}"
    content = store_path.read_text(encoding="utf-8")
    assert token not in content, "plaintext token must never be persisted"
    data = json.loads(content)
    assert isinstance(data, list) and len(data) == 1
    assert data[0]["token_hash"]
    assert "token" not in {key for key in data[0] if key != "token_hash"}


def test_app_construction_creates_no_token_file(token_env: Path):
    _app(token_env, node_id="sutarti-al3wp3-lazy")
    assert not Path(os.environ["SUTARTI_API_TOKENS_FILE"]).exists()


# ---------------------------------------------------------------------------
# CLI client transport behaviour (SutartiClient)
# ---------------------------------------------------------------------------


def test_cli_client_sends_bearer_header_when_token_configured():
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["authorization"] = request.headers.get("authorization", "")
        return httpx.Response(200, json={"status": "ok"})

    client = SutartiClient(
        transport=httpx.MockTransport(handler), token="tok-value-123"
    )
    result = client.get_health()
    assert result == {"status": "ok"}
    assert seen["authorization"] == "Bearer tok-value-123"
    client.close()


def test_cli_client_omits_header_without_token():
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["authorization"] = request.headers.get("authorization", "")
        return httpx.Response(200, json={"status": "ok"})

    client = SutartiClient(transport=httpx.MockTransport(handler))
    client.get_health()
    assert seen["authorization"] == ""
    client.close()


def test_cli_client_401_renders_structured_error():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, json={"detail": "Invalid credentials"})

    client = SutartiClient(transport=httpx.MockTransport(handler), token="stale")
    result = client.get_status()
    assert result["status_code"] == 401
    assert "HTTP 401" in result["error"]
    assert result["detail"] == "Invalid credentials"
    client.close()


def test_cli_client_issue_and_revoke_roundtrip():
    """Mirrors the CLI flow: login issues with a credential-free client;
    logout constructs the client WITH the stored token, so the presented
    credential is the credential revoked."""
    calls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append((request.method, request.url.path))
        if request.url.path == "/auth/token":
            return httpx.Response(
                200,
                json={"status": "ok", "token": "issued-plain", "user": {}},
            )
        if request.url.path == "/auth/token/revoke":
            assert request.headers["authorization"] == "Bearer issued-plain"
            return httpx.Response(200, json={"status": "ok", "revoked": True})
        return httpx.Response(404)

    login_client = SutartiClient(transport=httpx.MockTransport(handler))
    issued = login_client.issue_token("admin", "secret")
    assert issued["token"] == "issued-plain"
    login_client.close()

    logout_client = SutartiClient(
        transport=httpx.MockTransport(handler), token=issued["token"]
    )
    revoked = logout_client.revoke_token()
    assert revoked["revoked"] is True
    logout_client.close()
    assert calls == [("POST", "/auth/token"), ("POST", "/auth/token/revoke")]
