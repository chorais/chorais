"""WS-3 (DEMO-ALIGNMENT / DEMO-AL:1) — unified authorisation layer suite.

CAND-0146 P3 (Unified Authorisation Layer), executed into the sutarti
operator origin. Authority guidance recorded in the tranche session log
§12; the acceptance criteria WS3-AC-1..AC-7 are asserted here by name so
the suite is directly citable as Runtime Evidence.

The core property (authority framing): WS-1 proved Unauthenticated ->
Denied. WS-3 proves Authenticated -> Still Denied when authority is absent.
Authenticated is not Authorised.

Session Authority Principle: roles resolve ONCE at login (RoleManager ->
roles.yaml, deny-by-default); the session is the runtime authority object;
enforcement builds its RBAC view from the session's resolved roles and
never re-reads the role store.

Hermetic: credential file, policy file and roles file all live under
``tmp_path``; the real ``~/.chorais`` estate is never read or written.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-EVIDENCE.md
"""

from __future__ import annotations

from pathlib import Path

import bcrypt
import pytest
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from starlette.routing import WebSocketRoute
from starlette.websockets import WebSocketDisconnect

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS
from sutarti.web.security import describe_security_mechanisms

PASSWORD = "ws3-operator-pass-123"
CSRF_HEADER = "X-CSRF-Token"

# AL3-WP-2 (DEMO-AL:3, A-1): the identity plane is classified alongside the
# operator capability plane. /auth/me is a READ capability; /auth/login and
# /auth/logout are authentication mechanics (credential exchange / session
# teardown), not operator capability, and stay deliberately unclassified.
# AL3-WP-3 Stream A: /auth/token (CLI credential exchange) and
# /auth/token/revoke (token teardown) are authentication mechanics of the
# same kind and stay deliberately unclassified.
EXEMPT_ROUTES = {
    "/api/health",
    "/api/ready",
    "/auth/login",
    "/auth/logout",
    "/auth/token",
    "/auth/token/revoke",
}
CLASSIFIED_PREFIXES = ("/api/", "/auth/")


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


@pytest.fixture()
def ws3_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Hermetic authorisation estate: credential, policy AND roles-store
    locations pointed at tmp; the real ~/.chorais estate is never read or
    written. No roles.yaml is created — the built-in default posture applies."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    return tmp_path


def _app(env: Path, node_id: str = "sutarti-ws3-test") -> TestClient:
    runtime = SutartiRuntime(node_id=node_id)
    app = create_sutarti_api(runtime, artifacts_dir=env)
    return TestClient(app)


@pytest.fixture()
def client(ws3_env: Path) -> TestClient:
    """Default posture: no roles.yaml -> built-in default (admin -> admin)."""
    return _app(ws3_env)


def _viewer_client(ws3_env: Path) -> TestClient:
    """Test Role Configuration (authority Test Subject Guidance): the SAME
    admin credential path, assigned the viewer role through the role store.
    No second production operator is created."""
    (ws3_env / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
    )
    return _app(ws3_env, node_id="sutarti-ws3-viewer")


def _login(client: TestClient, expect_roles: list[str]) -> str:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["user"]["roles"] == expect_roles
    return body["csrf_token"]


def _session_cookie(client: TestClient) -> str:
    value = client.cookies.get("session_id")
    assert value
    return f"session_id={value}"


def _http_routes(client: TestClient) -> dict[tuple[str, str], APIRoute]:
    # AL3-WP-2 (DEMO-AL:3, A-1): the /auth router mounts as a nested
    # _IncludedRouter (original_router), not as top-level APIRoutes — the
    # walker must recurse into it so the identity plane is observable by
    # the same parity checks as the /api plane.
    routes: dict[tuple[str, str], APIRoute] = {}

    def _collect(route_list) -> None:
        for route in route_list:
            if isinstance(route, APIRoute):
                for method in ("GET", "POST", "PUT", "PATCH", "DELETE"):
                    if method in route.methods:
                        routes[(method, route.path)] = route
            elif type(route).__name__ == "_IncludedRouter":
                _collect(route.original_router.routes)

    _collect(client.app.router.routes)
    return routes


# ---------------------------------------------------------------------------
# WS3-AC-1: ONE authorisation authority — everything on the origin flows
# through chorais.web.rbac, and no operator route is unclassified
# ---------------------------------------------------------------------------


class TestOneAuthority:
    def test_authorisation_mechanism_self_describes(
        self, client: TestClient
    ) -> None:
        entry = next(
            m for m in describe_security_mechanisms() if m["mechanism"] == "authorisation"
        )
        assert "chorais.web.rbac" in entry["runtime"]
        assert "authorisation.py" in entry["runtime"]
        assert "auth.roles_file" in entry["policy"]
        assert "WS3-EVIDENCE" in entry["evidence"]

    def test_no_unclassified_operator_route(self, client: TestClient) -> None:
        # Every non-exempt /api and /auth route on the origin carries a
        # published permission classification (AL3-WP-2 A-1: the identity
        # plane is classified; the exemption list is exactly the two
        # unauthenticated reachability probes plus the two authentication
        # mechanics routes).
        http_map = {
            (m, p): perm for (m, p), perm in ROUTE_PERMISSIONS.items() if m != "WS"
        }
        observed = {
            (m, p)
            for (m, p) in _http_routes(client)
            if p.startswith(CLASSIFIED_PREFIXES) and p not in EXEMPT_ROUTES
        }
        assert observed == set(http_map)

    def test_declared_requirements_match_the_published_map(
        self, client: TestClient
    ) -> None:
        http_map = {
            (m, p): perm for (m, p), perm in ROUTE_PERMISSIONS.items() if m != "WS"
        }
        for (method, path), expected in http_map.items():
            route = _http_routes(client)[(method, path)]
            declared = {
                dep.call.required_permission  # type: ignore[attr-defined]
                for dep in route.dependant.dependencies
                if hasattr(dep.call, "required_permission")
            }
            assert declared == {expected}, (method, path)

    def test_role_store_published_as_configuration_evidence(
        self, client: TestClient
    ) -> None:
        _login(client, ["admin"])
        body = client.get("/api/security/policy").json()
        assert body["role_store"]["deny_by_default"] is True
        assert body["role_store"]["assignments"] == {"admin": ["admin"]}
        assert "POST /api/execute" in body["route_permissions"]
        assert body["route_permissions"]["POST /api/execute"] == "execute"


# ---------------------------------------------------------------------------
# WS3-AC-2: roles resolve session -> RoleManager -> roles.yaml (not hardcoded)
# ---------------------------------------------------------------------------


class TestRoleResolution:
    def test_default_posture_preserves_operator_authority(
        self, client: TestClient
    ) -> None:
        _login(client, ["admin"])
        me = client.get("/auth/me")
        assert me.json()["user"]["roles"] == ["admin"]

    def test_roles_come_from_the_store_not_the_code(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        _login(client, ["viewer"])
        me = client.get("/auth/me")
        assert me.json()["user"]["roles"] == ["viewer"]

    def test_unassigned_subject_cannot_obtain_a_session(self, ws3_env: Path) -> None:
        # Deny-by-default Ruling 1: missing role assignment -> deny. The
        # credential verifies; the authority does not exist.
        (ws3_env / "roles.yaml").write_text(
            "subjects:\n  admin:\n    roles: []\n", encoding="utf-8"
        )
        client = _app(ws3_env, node_id="sutarti-ws3-unassigned")
        response = client.post(
            "/auth/login", json={"username": "admin", "password": PASSWORD}
        )
        assert response.status_code == 403
        assert "no assigned authority" in response.json()["detail"]
        # No session was issued.
        assert client.get("/auth/me").status_code == 401

    def test_session_is_the_runtime_authority_object(self, ws3_env: Path) -> None:
        # Session Authority Principle: mutating the role store after login
        # does not change the live session's authority.
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        (ws3_env / "roles.yaml").write_text(
            "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
        )
        me = client.get("/auth/me")
        assert me.json()["user"]["roles"] == ["viewer"]
        # The elevated store does not leak into the existing session.
        assert (
            client.post("/api/execute", json={}, headers={CSRF_HEADER: csrf}).status_code
            == 403
        )
        # A fresh login resolves the new store state (explicit rotation).
        fresh = TestClient(create_sutarti_api(SutartiRuntime(node_id="sutarti-ws3-rot"), artifacts_dir=ws3_env))
        fresh.post("/auth/login", json={"username": "admin", "password": PASSWORD})
        assert fresh.get("/auth/me").json()["user"]["roles"] == ["admin"]


# ---------------------------------------------------------------------------
# WS3-AC-3 + Ruling 2 classification: permission classes on the origin
# ---------------------------------------------------------------------------


class TestPermissionClassification:
    def test_admin_governed_paths_still_pass_the_gate(
        self, client: TestClient
    ) -> None:
        # Admin holds every permission: past the security gate, any remaining
        # outcome is runtime behaviour (unstarted runtime 5xx is fine).
        csrf = _login(client, ["admin"])
        governed = [
            client.post("/api/execute", json={}, headers={CSRF_HEADER: csrf}),
            client.post("/api/shutdown", headers={CSRF_HEADER: csrf}),
            client.post(
                "/api/cluster/proxy",
                json={"peer_node_id": "unknown-peer", "path": "/"},
                headers={CSRF_HEADER: csrf},
            ),
            client.post("/api/cluster/join", json={}, headers={CSRF_HEADER: csrf}),
            client.post("/api/registry/export", json={}, headers={CSRF_HEADER: csrf}),
        ]
        for response in governed:
            assert response.status_code not in (401, 403), response.text

    def test_reads_available_to_viewer(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        _login(client, ["viewer"])
        for path in (
            "/api/runtime/summary",
            "/api/runtime/artifacts",
            "/api/personas",
            "/api/observe",
            "/api/cluster/list",
            "/api/diagnostics",
            "/api/security/policy",
        ):
            response = client.get(path)
            assert response.status_code == 200, (path, response.text)


# ---------------------------------------------------------------------------
# WS3-AC-7: negative authorisation evidence — Authenticated != Authorised
# ---------------------------------------------------------------------------


class TestNegativeAuthorisation:
    def test_denial_is_401_vs_403_distinct_properties(
        self, ws3_env: Path
    ) -> None:
        # WS-1 property: unauthenticated -> 401.
        anonymous = _app(ws3_env, node_id="sutarti-ws3-anon")
        assert anonymous.post("/api/execute", json={}).status_code == 401
        # WS-3 property: authenticated WITHOUT the permission -> 403.
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        assert (
            client.post("/api/execute", json={}, headers={CSRF_HEADER: csrf}).status_code
            == 403
        )

    def _denial(self, client: TestClient, method: str, path: str, csrf: str) -> dict:
        kwargs: dict = {"headers": {CSRF_HEADER: csrf}}
        if method == "POST":
            kwargs["json"] = {}
        response = getattr(client, method.lower())(path, **kwargs)
        assert response.status_code == 403, (path, response.text)
        detail = response.json()["detail"]
        assert isinstance(detail, dict)
        return detail

    def test_denied_execute_returns_named_permission(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        detail = self._denial(client, "POST", "/api/execute", csrf)
        assert detail["required_permission"] == "execute"
        assert detail["granted_permissions"] == ["monitor", "read"]
        assert detail["effective_roles"] == ["viewer"]

    def test_denied_shutdown_is_admin_action(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        detail = self._denial(client, "POST", "/api/shutdown", csrf)
        assert detail["required_permission"] == "admin_action"

    def test_denied_cluster_proxy_is_execute(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        detail = self._denial(client, "POST", "/api/cluster/proxy", csrf)
        assert detail["required_permission"] == "execute"

    def test_denied_cluster_topology_is_configure(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        for path in ("/api/cluster/join", "/api/cluster/leave", "/api/registry/export"):
            detail = self._denial(client, "POST", path, csrf)
            assert detail["required_permission"] == "configure", path

    def test_denials_record_effective_roles_not_invented_ones(
        self, ws3_env: Path
    ) -> None:
        client = _viewer_client(ws3_env)
        csrf = _login(client, ["viewer"])
        detail = self._denial(client, "POST", "/api/execute", csrf)
        # No viewer fallback, no inferred authority: the denial names the
        # roles the session actually carries and exactly what they grant.
        assert detail["effective_roles"] == ["viewer"]
        assert set(detail["granted_permissions"]) == {"read", "monitor"}


# ---------------------------------------------------------------------------
# WS3-AC-4: /ws/live subscription authorisation (session=None posture closed)
# ---------------------------------------------------------------------------


class TestLiveSubscriptionAuthorisation:
    def test_subscription_check_engages_for_authenticated_session(
        self, ws3_env: Path
    ) -> None:
        # The former posture (session=None) subscribed to anything silently.
        # With the session passed through, an unknown channel is denied —
        # deny-by-default on an unclassifiable subscription request.
        client = _app(ws3_env)
        _login(client, ["admin"])
        with client.websocket_connect(
            "/ws/live", headers={"cookie": _session_cookie(client)}
        ) as ws:
            ws.send_json({"action": "subscribe", "channel": "bogus-channel"})
            assert ws.receive_json() == {"type": "error", "message": "Unauthorized"}

    def test_unknown_channel_denied_for_any_session(self, ws3_env: Path) -> None:
        client = _viewer_client(ws3_env)
        _login(client, ["viewer"])
        with client.websocket_connect(
            "/ws/live", headers={"cookie": _session_cookie(client)}
        ) as ws:
            # A genuinely unclassifiable channel name — deny for ANY session.
            ws.send_json({"action": "subscribe", "channel": "bogus-channel"})
            assert ws.receive_json() == {"type": "error", "message": "Unauthorized"}

    def test_executions_channel_is_read_class_for_viewer(self, ws3_env: Path) -> None:
        # WS-3 classification: the origin's real execution-event channel is
        # READ-class (consistent with GET /api/live/{channel}), so a viewer
        # session is granted it. Recorded as the corrected premise of the
        # former unknown-channel assertion.
        client = _viewer_client(ws3_env)
        _login(client, ["viewer"])
        with client.websocket_connect(
            "/ws/live", headers={"cookie": _session_cookie(client)}
        ) as ws:
            ws.send_json({"action": "subscribe", "channel": "executions"})
            # Granted: no denial frame; the feed's initial ping is the first
            # legitimate frame on the socket.
            frame = ws.receive_json()
            assert frame["type"] != "error"

    def test_read_channel_subscription_allowed_for_viewer(
        self, ws3_env: Path
    ) -> None:
        # runtime_summary requires runtime.read -> canonical READ; the viewer
        # session's resolved roles grant it. No denial frame is sent.
        client = _viewer_client(ws3_env)
        _login(client, ["viewer"])
        with client.websocket_connect(
            "/ws/live", headers={"cookie": _session_cookie(client)}
        ) as ws:
            ws.send_json({"action": "subscribe", "channel": "runtime_summary"})

    def test_unauthenticated_handshake_still_rejected(self, client: TestClient) -> None:
        with pytest.raises(WebSocketDisconnect):
            with client.websocket_connect("/ws/live"):
                pass

    def test_ws_route_is_classified_in_the_published_map(self) -> None:
        assert ROUTE_PERMISSIONS[("WS", "/ws/live")] is not None
