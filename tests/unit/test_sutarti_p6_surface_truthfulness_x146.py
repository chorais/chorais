"""P6 (DEMO-ALIGNMENT / DEMO-AL:1) — truthful surface completion suite.

CAND-0146 P6 (Burn-In Consolidation) under ``DEMO-AL:1-P6-OPEN-01``. The
acceptance criteria asserted here by name so the suite is directly citable
as Runtime Evidence:

  P6-AC-1  every mounted value resolves to Runtime / Governance / Evidence
           / Unknown — and nothing else
  P6-AC-2  every newly exposed route satisfies ROUTE_PERMISSIONS and the
           security-policy surface SIMULTANEOUSLY
  P6-AC-5  no truthfulness violation introduced

Governing decisions under test:

  D-2   Plugin catalogue: Registry State ONLY — no synthetic health,
        enabled/disabled status, UI capability, or hot-reload state.
  D-1   Background jobs: no runtime surface on the operator origin.
  D-4   Mesh / chaos / telemetry / stability / certification: Truthful
        Unknown only — zero wiring, zero façade.
  Truthful 404 Principle: a missing capability is preferable to a
        fabricated capability; 404 returns an honest error detail, never
        a payload.

Hermetic: credential file, policy file and roles file all live under
``tmp_path``; the real ``~/.chorais`` estate is never read or written.
Registry provenance is stubbed at ``chorais.cli.registry_loader`` (the
module ``plugin_catalogue`` imports from at call time) so the suite is
deterministic and independent of the host workspace registry.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-EVIDENCE.md
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient

import chorais.cli.registry_loader as registry_loader_module
from chorais.cli.registry_loader import RegistryEntryInfo
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS

PASSWORD = "p6-operator-pass-123"

# The exact RegistryEntryInfo.to_dict() projection — the ONLY payload shape
# the catalogue is permitted to emit (D-2: Registry State, P6-AC-1).
REGISTRY_ENTRY_KEYS = {
    "category",
    "governance_posture",
    "key",
    "metadata",
    "namespace",
    "provenance_hash",
    "type_name",
    "version",
}

# Fields the origin has NO truthful state for. Presence of any of these in
# a catalogue entry would be a truthfulness violation (D-2, P6-AC-5).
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


# ---------------------------------------------------------------------------
# Harness (mirrors the WS-3 estate pattern — see
# tests/unit/test_sutarti_operator_authorisation_x146.py)
# ---------------------------------------------------------------------------


@pytest.fixture()
def p6_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    return tmp_path


def _app(env: Path, node_id: str = "sutarti-p6-test") -> TestClient:
    runtime = SutartiRuntime(node_id=node_id)
    app = create_sutarti_api(runtime, artifacts_dir=env)
    return TestClient(app)


@pytest.fixture()
def client(p6_env: Path) -> TestClient:
    """Default posture: no roles.yaml -> built-in default (admin -> admin)."""
    return _app(p6_env)


def _viewer_client(p6_env: Path) -> TestClient:
    """Test Role Configuration: the SAME admin credential path, assigned the
    viewer role through the role store. No second production operator."""
    (p6_env / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [viewer]\n", encoding="utf-8"
    )
    return _app(p6_env, node_id="sutarti-p6-viewer")


def _login(client: TestClient) -> str:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text
    return response.json()["csrf_token"]


class _StubRegistryLoader:
    """Deterministic stand-in for the merged registry loader. Records the
    namespaces it is queried for so the derivation claim (D-2: the catalogue
    comes EXCLUSIVELY from the registry's plugins namespace) is testable."""

    def __init__(self, entries: list[RegistryEntryInfo]) -> None:
        self.entries = entries
        self.namespaces_queried: list[str] = []

    def get_entries_by_namespace(self, namespace: str) -> list[RegistryEntryInfo]:
        self.namespaces_queried.append(namespace)
        return [e for e in self.entries if e.namespace == namespace]


@pytest.fixture()
def stub_registry(monkeypatch: pytest.MonkeyPatch) -> _StubRegistryLoader:
    entries = [
        RegistryEntryInfo(
            key="chorus_dash@1.2.0",
            category="plugin",
            namespace="plugins",
            type_name="plugin",
            version="1.2.0",
            metadata={"description": "Chorus dashboard plugin"},
            governance_posture="reviewed",
            provenance_hash="deadbeef01",
        ),
        RegistryEntryInfo(
            key="trace_viewer@0.4.1",
            category="plugin",
            namespace="plugins",
            type_name="plugin",
            version="0.4.1",
            metadata={},
            governance_posture="default",
            provenance_hash="deadbeef02",
        ),
        # A non-plugin entry: must NOT leak into the catalogue.
        RegistryEntryInfo(
            key="researcher@2.0.0",
            category="persona",
            namespace="stdlib",
            type_name="persona",
            version="2.0.0",
        ),
    ]
    stub = _StubRegistryLoader(entries)
    monkeypatch.setattr(
        registry_loader_module, "load_registry", lambda workspace_roots=None: stub
    )
    return stub


# ---------------------------------------------------------------------------
# P6-AC-2: route gating and policy-surface publication, simultaneously
# ---------------------------------------------------------------------------


class TestPluginCatalogueAuthorisation:
    ROUTE = ("GET", "/api/runtime/plugins")

    def test_route_is_classified_in_the_canonical_map(self) -> None:
        from chorais.web.rbac import Permission

        assert ROUTE_PERMISSIONS[self.ROUTE] == Permission.READ

    def test_route_is_published_by_the_policy_surface(
        self, client: TestClient
    ) -> None:
        _login(client)
        response = client.get("/api/security/policy")
        assert response.status_code == 200, response.text
        published = response.json()["route_permissions"]
        assert published["GET /api/runtime/plugins"] == "read"

    def test_unauthenticated_catalogue_access_is_401(
        self, client: TestClient
    ) -> None:
        response = client.get("/api/runtime/plugins")
        assert response.status_code == 401

    def test_viewer_read_access_is_200(self, p6_env: Path) -> None:
        viewer = _viewer_client(p6_env)
        _login(viewer)
        response = viewer.get("/api/runtime/plugins")
        assert response.status_code == 200, response.text


# ---------------------------------------------------------------------------
# P6-AC-1 / D-2: the catalogue is Registry State ONLY
# ---------------------------------------------------------------------------


class TestPluginCatalogueTruthfulness:
    def test_catalogue_is_derived_exclusively_from_the_plugins_namespace(
        self, client: TestClient, stub_registry: _StubRegistryLoader
    ) -> None:
        _login(client)
        response = client.get("/api/runtime/plugins")
        assert response.status_code == 200, response.text
        assert stub_registry.namespaces_queried == ["plugins"]

    def test_catalogue_carries_the_registry_source_marker(
        self, client: TestClient, stub_registry: _StubRegistryLoader
    ) -> None:
        _login(client)
        body: dict[str, Any] = client.get("/api/runtime/plugins").json()
        assert body["source"] == "registry"
        assert body["count"] == 2
        assert {p["key"] for p in body["plugins"]} == {
            "chorus_dash@1.2.0",
            "trace_viewer@0.4.1",
        }

    def test_catalogue_emits_registry_projection_only(
        self, client: TestClient, stub_registry: _StubRegistryLoader
    ) -> None:
        """P6-AC-1/D-2: each entry is exactly RegistryEntryInfo.to_dict() —
        no health, enabled/disabled, UI capability or hot-reload state is
        synthesised for any plugin (absent truth is omitted, never invented)."""
        _login(client)
        body = client.get("/api/runtime/plugins").json()
        for plugin in body["plugins"]:
            assert set(plugin.keys()) == REGISTRY_ENTRY_KEYS
            assert not FORBIDDEN_SYNTHETIC_KEYS & set(plugin.keys())

    def test_catalogue_entries_match_registry_provenance_fields(
        self, client: TestClient, stub_registry: _StubRegistryLoader
    ) -> None:
        _login(client)
        plugins = {p["key"]: p for p in client.get("/api/runtime/plugins").json()["plugins"]}
        entry = plugins["chorus_dash@1.2.0"]
        assert entry["version"] == "1.2.0"
        assert entry["governance_posture"] == "reviewed"
        assert entry["provenance_hash"] == "deadbeef01"
        assert entry["namespace"] == "plugins"

    def test_per_plugin_detail_capability_is_not_served(
        self, client: TestClient, stub_registry: _StubRegistryLoader
    ) -> None:
        """The origin has NO plugin-detail runtime surface. Presence renders
        Unknown for it (loader registers catalogue-only metadata); the origin
        must not pretend otherwise."""
        _login(client)
        response = client.get("/api/runtime/plugins/chorus_dash@1.2.0")
        assert response.status_code == 404


# ---------------------------------------------------------------------------
# D-1 / D-4 / Truthful 404 Principle: absent capabilities stay absent
# ---------------------------------------------------------------------------


class TestTruthfulUnknownPaths:
    @pytest.mark.parametrize(
        "path",
        [
            "/api/runtime/background",  # D-1: no background-job runtime surface
            # D-4 mesh/topology superseded by AL4-WP-4 (DEMO-AL:4): the
            # runtime-derived fabric surface now serves this path truthfully
            # (READ-governed, SutartiRuntime authority — see
            # tests/unit/test_sutarti_fabric_surface_al4wp4.py). Chaos
            # remains a deferred DEMO-AL:4 surface.
            "/api/mesh/chaos/stats",
        ],
    )
    def test_absent_capabilities_are_not_served(
        self, client: TestClient, path: str
    ) -> None:
        _login(client)
        response = client.get(path)
        assert response.status_code == 404

    def test_absent_capabilities_return_error_detail_not_payload(
        self, client: TestClient
    ) -> None:
        """A truthful 404 carries an honest error detail — never a synthetic
        payload shaped like data."""
        _login(client)
        body = client.get("/api/runtime/background").json()
        assert body == {"detail": "Not Found"}
