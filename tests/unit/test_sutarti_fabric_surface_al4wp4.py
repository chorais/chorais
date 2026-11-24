"""AL4-WP-4 (DEMO-AL:4 Capability Alignment) — Runtime-derived fabric surface.

AL4-WP-4, commissioned by AL4-WP-4-COMMISSION-01 following
AD-AL4-WP2-REVIEW-01 under the FM-M7 model. Acceptance criteria
AL4-FABRIC-AC-1..10 are asserted here by name so the suite is directly
citable as Runtime Evidence for the completion package.

Surface under test: the first truthful fabric surface — runtime-derived
topology mounted on the operator origin (sutarti/web/topology.py,
GET /api/mesh/topology). The SutartiRuntime is the sole topology authority
(R-3).

Properties proven:

    AL4-FABRIC-AC-1   topology derives solely from authorised runtime
                      sources (local state, recorded peers, cluster
                      membership, declared manifests, registry convergence)
    AL4-FABRIC-AC-2   no simulator-derived data appears (source scan +
                      payload inspection)
    AL4-FABRIC-AC-3   no archived implementation is reinstated (source scan:
                      no archive/chorais.web.mesh/simulator imports, no
                      caller-posted topology, no enforce_permission dead
                      signature)
    AL4-FABRIC-AC-4   unknown state remains visible where evidence is absent
    AL4-FABRIC-AC-5   topology endpoint is READ-governed (published policy +
                      401 unauthenticated; no mutation pathway)
    AL4-FABRIC-AC-6   rendered values trace to runtime state (deterministic
                      hashes recomputed independently; peer fields verbatim)
    AL4-FABRIC-AC-7   visualisation functions without fabricating links
                      (edges never invented; edges_present declared false)
    AL4-FABRIC-AC-8   no competing topology authority is introduced (authority
                      declared as SutartiRuntime; no module-level store)
    AL4-FABRIC-AC-9   inherited invariants preserved (route classification,
                      WS-3 policy integrity; full inherited suites run
                      separately — see evidence bundle)
    AL4-FABRIC-AC-10  surface strengthens the demonstration truthfully
                      (runtime-derived data now served where the origin
                      previously rendered truthful-unknown)

Hermetic: credential/policy/roles files under tmp; peers recorded through
the runtime's real ``join_mesh`` path; manifests scanned from a tmp cwd.
The repository estate is never written.

Evidence: tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-4/
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import bcrypt
import pytest
from fastapi.testclient import TestClient

import sutarti.web.topology as topology_module
from sutarti.runtime.core import RuntimeMode, SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS, Permission
from sutarti.web.topology import build_topology

PASSWORD = "al4-operator-pass-123"

TOPOLOGY_ROUTE = ("GET", "/api/mesh/topology")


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


def _client(env: Path, runtime: SutartiRuntime | None = None) -> TestClient:
    app = create_sutarti_api(
        runtime or SutartiRuntime(node_id="sutarti-al4-test"),
        artifacts_dir=env / "traces",
        governance_dir=env / "fugue",
    )
    return TestClient(app)


def _login(client: TestClient) -> None:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text


def _mesh_runtime(node_id: str) -> SutartiRuntime:
    runtime = SutartiRuntime(
        node_id=node_id, runtime_mode=RuntimeMode.MESH, mesh_id="mesh-al4"
    )
    runtime.startup_time = "2026-01-01T00:00:00"
    runtime._log_event("startup", "runtime", "info", "node started")
    return runtime


def _recompute_hash(payload: dict) -> str:
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def _module_source() -> str:
    return Path(topology_module.__file__).read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-1: topology derives solely from authorised runtime sources
# ---------------------------------------------------------------------------


class TestTopologyFromAuthorisedSources:
    def test_nodes_recomputed_from_runtime_state(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac1")
        runtime.join_mesh("peer-alpha", "http://alpha:8000")
        runtime.join_mesh("peer-beta", "http://beta:8000")
        topology = build_topology(runtime)

        node_ids = {n["node_id"] for n in topology["nodes"]}
        expected = (
            {runtime.node_id}
            | set(runtime.mesh_peers.keys())
            | set(runtime.cluster_membership)
        )
        assert node_ids == expected

        by_id = {n["node_id"]: n for n in topology["nodes"]}
        local = by_id[runtime.node_id]
        assert local["node_host"] == (runtime.endpoint or "unknown")
        assert local["node_labels"]["runtime_mode"] == RuntimeMode.MESH.value
        assert local["created_at"] == runtime.startup_time

        alpha = by_id["peer-alpha"]
        assert alpha["node_host"] == "http://alpha:8000"
        # Peer health is stored verbatim at join time ("unknown": no
        # heartbeat protocol exists) and rendered verbatim, never upgraded.
        assert alpha["node_health"] == runtime.mesh_peers["peer-alpha"].health_status

    def test_membership_only_members_render_unknown(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac1b")
        runtime.cluster_membership.add("ghost-member")
        topology = build_topology(runtime)

        ghost = next(n for n in topology["nodes"] if n["node_id"] == "ghost-member")
        assert ghost["node_health"] == "unknown"
        assert ghost["node_host"] == "unknown"
        assert ghost["created_at"] == "unknown"

    def test_manifests_from_declared_configuration(self, al4_env: Path, monkeypatch) -> None:
        workspace = al4_env / "workspace"
        (workspace / "clusters").mkdir(parents=True)
        (workspace / "clusters" / "demo.json").write_text(
            json.dumps({"cluster_id": "demo", "name": "Demo", "persona_ids": ["sage"]})
        )
        (workspace / "clusters" / "empty.json").write_text(
            json.dumps({"cluster_id": "empty", "persona_ids": []})
        )
        monkeypatch.chdir(workspace)

        runtime = SutartiRuntime(node_id="sutarti-al4-ac1c")
        topology = build_topology(runtime)
        assert [m["cluster_id"] for m in topology["cluster_manifests"]] == ["demo"]
        assert topology["cluster_manifests"][0]["persona_ids"] == ["sage"]

    def test_convergence_from_distributed_registry(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-ac1d")
        topology = build_topology(runtime)
        # The registry snapshot carries a call-varying local_hash, so strict
        # equality cannot hold across calls; the surface must render the real
        # snapshot structurally — same fields, same convergence verdict.
        live = runtime.distributed_registry.get_convergence_status()
        rendered = topology["registry_convergence"]
        assert set(rendered) == set(live)
        assert rendered["converged"] == live["converged"]


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-2 / AC-3: no simulator data; no archived implementation
# ---------------------------------------------------------------------------


class TestNoSimulatorOrArchivedRevival:
    @pytest.mark.parametrize(
        "forbidden",
        [
            "from archive",
            "import archive",
            "chorais.web.mesh",
            "simulator",
            "enforce_permission",
        ],
    )
    def test_source_has_no_archived_or_simulator_references(
        self, forbidden: str
    ) -> None:
        assert forbidden not in _module_source()

    def test_no_post_mutation_surface(self) -> None:
        source = _module_source()
        assert "def post" not in source.lower()
        assert "app.post" not in source

    def test_payload_carries_no_simulated_markers(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac2")
        runtime.join_mesh("peer-gamma", "http://gamma:8000")
        payload = json.dumps(build_topology(runtime))
        for marker in ("simulated", "synthetic", "fabricated", "mock"):
            assert marker not in payload

    def test_no_caller_posted_topology_accepted(self, al4_env: Path) -> None:
        """The archived estate accepted caller-posted topology via POST; the
        recovered surface must not (MP-1..MP-3)."""
        client = _client(al4_env, _mesh_runtime("sutarti-al4-ac2b"))
        _login(client)
        response = client.post("/api/mesh/topology", json={"nodes": [{"node_id": "x"}]})
        assert response.status_code in (403, 405)


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-4: unknown state remains visible where evidence is absent
# ---------------------------------------------------------------------------


class TestUnknownStateRendering:
    def test_fresh_runtime_reports_unknown_not_healthy(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-ac4")
        topology = build_topology(runtime)
        local = topology["nodes"][0]
        # Pre-startup "initializing" is a lifecycle default, not a health
        # claim — rendered unknown, never healthy.
        assert local["node_health"] == "unknown"

    def test_unproducible_fields_render_unknown(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac4b")
        topology = build_topology(runtime)
        node = topology["nodes"][0]
        assert node["node_posture"] == "unknown"
        assert node["node_trust_rank"] == "unknown"
        assert node["node_port"] is None
        assert node["routing_edges_outbound"] == []

    def test_unavailable_register_declares_absence(self, al4_env: Path) -> None:
        topology = build_topology(SutartiRuntime(node_id="sutarti-al4-ac4c"))
        fields = {entry["field"] for entry in topology["unavailable"]}
        assert {"node_posture", "node_trust_rank", "routing_edges_outbound"} <= fields
        assert all(entry["reason"] for entry in topology["unavailable"])

    def test_edges_present_declared_false_with_reason(self, al4_env: Path) -> None:
        topology = build_topology(SutartiRuntime(node_id="sutarti-al4-ac4d"))
        assert topology["edges_present"] is False
        assert "never invented" in topology["edges_absent_reason"]


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-5: READ-governed; no mutation pathway
# ---------------------------------------------------------------------------


class TestReadGoverned:
    def test_route_classified_read(self) -> None:
        assert ROUTE_PERMISSIONS[TOPOLOGY_ROUTE] == Permission.READ

    def test_unauthenticated_request_rejected(self, al4_env: Path) -> None:
        client = _client(al4_env, _mesh_runtime("sutarti-al4-ac5"))
        response = client.get("/api/mesh/topology")
        assert response.status_code == 401

    def test_authenticated_read_succeeds(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac5b")
        runtime.join_mesh("peer-delta", "http://delta:8000")
        client = _client(al4_env, runtime)
        _login(client)
        response = client.get("/api/mesh/topology")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["source"] == "runtime_state"
        assert len(body["nodes"]) == 2

    def test_published_policy_declares_read(self, al4_env: Path) -> None:
        client = _client(al4_env, _mesh_runtime("sutarti-al4-ac5c"))
        _login(client)
        policy = client.get("/api/security/policy").json()
        route_permissions = policy.get("route_permissions", {})
        assert route_permissions.get("GET /api/mesh/topology") == Permission.READ.value


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-6: rendered values trace to runtime state
# ---------------------------------------------------------------------------


class TestValuesTraceToRuntimeState:
    def test_node_deterministic_hash_recomputes(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac6")
        runtime.join_mesh("peer-eps", "http://eps:8000")
        topology = build_topology(runtime)
        for node in topology["nodes"]:
            projection = {k: v for k, v in node.items() if k != "deterministic_hash"}
            assert node["deterministic_hash"] == _recompute_hash(projection)

    def test_topology_hash_recomputes(self, al4_env: Path) -> None:
        topology = build_topology(SutartiRuntime(node_id="sutarti-al4-ac6b"))
        payload = {k: v for k, v in topology.items() if k != "topology_hash"}
        assert topology["topology_hash"] == _recompute_hash(payload)

    def test_peer_fields_verbatim_from_runtime_presence(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac6c")
        runtime.join_mesh("peer-zeta", "http://zeta:9000")
        peer = runtime.mesh_peers["peer-zeta"]
        topology = build_topology(runtime)
        rendered = next(n for n in topology["nodes"] if n["node_id"] == "peer-zeta")
        assert rendered["last_heartbeat"] == peer.last_heartbeat
        assert rendered["node_host"] == peer.endpoint

    def test_authority_declared_not_inferred(self, al4_env: Path) -> None:
        topology = build_topology(SutartiRuntime(node_id="sutarti-al4-ac6d"))
        assert topology["topology_authority"] == "SutartiRuntime"
        assert topology["source"] == "runtime_state"


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-7: no fabricated links
# ---------------------------------------------------------------------------


class TestNoFabricatedLinks:
    def test_edges_empty_for_peered_mesh(self, al4_env: Path) -> None:
        runtime = _mesh_runtime("sutarti-al4-ac7")
        runtime.join_mesh("peer-eta", "http://eta:8000")
        runtime.join_mesh("peer-theta", "http://theta:8000")
        topology = build_topology(runtime)
        for node in topology["nodes"]:
            assert node["routing_edges_outbound"] == []
            assert node["routing_edges_inbound"] == []
        assert topology["edges_present"] is False


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-8: no competing topology authority
# ---------------------------------------------------------------------------


class TestSingleTopologyAuthority:
    def test_no_module_level_topology_store(self) -> None:
        """The archived estate held mutable module-level topology state; the
        recovered surface derives from the runtime and stores nothing."""
        source = _module_source()
        for pattern in ("_TOPOLOGY", "topology_store", "global ", "^[A-Z_]+: dict"):
            assert pattern not in source

    def test_authority_matches_ratified_r3(self, al4_env: Path) -> None:
        runtime = SutartiRuntime(node_id="sutarti-al4-ac8")
        topology = build_topology(runtime)
        assert topology["topology_authority"] == "SutartiRuntime"
        assert topology["topology_id"] == f"topology-{runtime.node_id}"


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-9: inherited invariants (route/policy integrity)
# ---------------------------------------------------------------------------


class TestInheritedInvariants:
    def test_mesh_page_fetches_new_surface(self, al4_env: Path) -> None:
        """The SPA mesh page already fetches /api/mesh/topology and renders
        truthful unknown on 404; serving the runtime-derived payload must
        keep that contract's field shape (topology_id/nodes/captured_at/
        topology_hash)."""
        runtime = _mesh_runtime("sutarti-al4-ac9")
        runtime.join_mesh("peer-iota", "http://iota:8000")
        client = _client(al4_env, runtime)
        _login(client)
        body = client.get("/api/mesh/topology").json()
        for field in ("topology_id", "nodes", "captured_at", "topology_hash"):
            assert field in body
        node_fields = {
            "node_id", "node_name", "node_health", "node_posture",
            "node_trust_rank", "node_capabilities", "routing_edges_outbound",
            "routing_edges_inbound", "node_host", "node_port", "node_labels",
            "last_heartbeat", "created_at", "updated_at", "deterministic_hash",
        }
        for node in body["nodes"]:
            assert node_fields <= set(node)

    def test_optional_contract_fields_omitted_not_fabricated(self, al4_env: Path) -> None:
        """node_certification / node_fastlane / node_provenance are optional
        in the SPA contract and have no producers — omitted entirely."""
        body = build_topology(SutartiRuntime(node_id="sutarti-al4-ac9b"))
        for node in body["nodes"]:
            for optional in ("node_certification", "node_fastlane", "node_provenance"):
                assert optional not in node


# ---------------------------------------------------------------------------
# AL4-FABRIC-AC-10: strengthens the demonstration truthfully
# ---------------------------------------------------------------------------


class TestDemonstrationValue:
    def test_surface_upgrades_truthful_unknown_to_truthful_data(
        self, al4_env: Path
    ) -> None:
        """Before AL4-WP-4 the mesh page rendered truthful-unknown (404).
        The recovered surface serves real runtime-derived data for the same
        path without weakening the unknown-state contract elsewhere."""
        runtime = _mesh_runtime("sutarti-al4-ac10")
        runtime.join_mesh("peer-kappa", "http://kappa:8000")
        client = _client(al4_env, runtime)
        _login(client)
        body = client.get("/api/mesh/topology").json()
        # Real capability, truthfully presented:
        assert body["runtime_mode"] == RuntimeMode.MESH.value
        assert body["mesh_id"] == "mesh-al4"
        assert {n["node_id"] for n in body["nodes"]} >= {
            runtime.node_id,
            "peer-kappa",
        }
        # ...and absence still declared, not hidden:
        assert body["edges_present"] is False
        assert body["unavailable"]
