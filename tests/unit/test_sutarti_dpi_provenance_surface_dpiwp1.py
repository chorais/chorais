"""DPI-WP-1 (DEMO-ALIGNMENT) — Demonstration Provenance Integrity suite.

DPI-WP-1-COMMISSION-01, executed under the FM-M7 model. Acceptance
criteria DPI-AC-1..AC-9 are asserted here by name so the suite is
directly citable as Runtime Evidence for the completion package.

Surface under test: the read-only governance/provenance visibility
instrument mounted on the operator origin (sutarti/web/governance.py).

Properties proven:

    DPI-AC-1  governance surface locates and displays approved records
    DPI-AC-2  trace surface locates and displays recorded artefacts
    DPI-AC-3/9  evidence chains navigable, legs resolve against the
                live corpus (run against the repository .fugue estate)
    DPI-AC-4  Unknown/Unavailable are truthful, never implied success
    DPI-AC-5  no mutation pathway through any DPI route
    DPI-AC-6  historical integrity: corpus bytes unchanged by serving
    DPI-AC-8  visibility-only posture, empty authority actions

Authorisation inheritance (WS-1/WS-3): unauthenticated -> 401,
authenticated-without-permission -> 403 with named evidence; every DPI
route is classified in the published ROUTE_PERMISSIONS map.

Hermetic: governance corpus, trace corpus, credential/policy/roles files
all live under ``tmp_path``; the real estate is never written. One
repo-root client is used solely to verify evidence-map legs resolve
against the real recorded corpus (read-only).

Evidence: tests/results/DEMO-ALIGNMENT/DPI-WP-1/
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import bcrypt
import pytest
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

import sutarti.web.governance as governance_module
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS

PASSWORD = "dpi-operator-pass-123"

DPI_ROUTES = [
    ("GET", "/api/governance/index"),
    ("GET", "/api/governance/records"),
    ("GET", "/api/governance/records/{record_id:path}"),
    ("GET", "/api/governance/evidence-map"),
    ("GET", "/api/provenance/traces"),
    ("GET", "/api/provenance/traces/{trace_id}"),
]

AUTHORITY_CONTENT = (
    "# AUTHORITY DETERMINATION\n## DPI-TEST-01\n\n"
    "Determination body recorded verbatim for surface verification.\n"
)

TRACE_RECORD = {
    "actor_reference": "TestPersona@1.0.0",
    "actor_type": "persona",
    "artefact_kind": "cognition_run_trace",
    "artefact_version": 1,
    "chain": {
        "engine_chain": {"mechanism": "sha256(engine)", "present": False, "verified": None},
        "envelope_chain": {"mechanism": "sha256(envelope)", "present": True, "verified": True},
    },
    "created_at": "2026-11-24T00:00:00+00:00",
    "engine_trace": {"canonical_hash": "aa" * 32, "events": []},
    "execution_id": "exec-dpi-test-1",
    "response_envelope": {
        "envelope_kind": "delegation",
        "envelope_type": "delegation.response",
        "envelope_version": 1,
        "id": "delegation-response-dpi-test",
        "natos_version": "1.0.0",
        "trace_hash": "bb" * 32,
    },
    "trace_hashes": {"engine_trace_hash": "", "envelope_trace_hash": "bb" * 32},
}


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


@pytest.fixture()
def dpi_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Hermetic DPI estate: governance corpus, trace corpus, credential,
    policy and roles-store locations all under tmp."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )

    fugue = tmp_path / "fugue"
    (fugue / "history" / "DEMO-ALIGNMENT" / "DEMO-AL-1").mkdir(parents=True)
    (fugue / "programmes").mkdir()
    (fugue / "state" / "DEMO-ALIGNMENT").mkdir(parents=True)
    (fugue / "work").mkdir()
    (fugue / "history" / "DEMO-ALIGNMENT" / "AUTHORITY-DPI-TEST-01.md").write_text(
        AUTHORITY_CONTENT, encoding="utf-8"
    )
    (fugue / "history" / "DEMO-ALIGNMENT" / "DEMO-AL-1" / "closure-record.md").write_text(
        "# Closure record\n", encoding="utf-8"
    )
    (fugue / "programmes" / "INDEX.md").write_text("# Programmes\n", encoding="utf-8")
    (fugue / "state" / "DEMO-ALIGNMENT" / "active-tranche.md").write_text(
        "# Active tranche\n", encoding="utf-8"
    )
    (fugue / "fugue-config.yaml").write_text("version: 1\n", encoding="utf-8")
    (fugue / "work" / "working-note.md").write_text("# Working note\n", encoding="utf-8")

    traces = tmp_path / "traces"
    traces.mkdir()
    (traces / "exec-dpi-test-1.json").write_text(
        json.dumps(TRACE_RECORD), encoding="utf-8"
    )
    return tmp_path


def _client(env: Path, *, roles: str | None = None) -> TestClient:
    if roles is not None:
        (env / "roles.yaml").write_text(
            f"subjects:\n  admin:\n    roles: {roles}\n", encoding="utf-8"
        )
    else:
        (env / "roles.yaml").unlink(missing_ok=True)
    app = create_sutarti_api(
        SutartiRuntime(node_id="sutarti-dpi-test"),
        artifacts_dir=env / "traces",
        governance_dir=env / "fugue",
    )
    return TestClient(app)


def _login(client: TestClient) -> None:
    response = client.post(
        "/auth/login", json={"username": "admin", "password": PASSWORD}
    )
    assert response.status_code == 200, response.text


# ---------------------------------------------------------------------------
# DPI-AC-1: governance surface exists and displays records
# ---------------------------------------------------------------------------


class TestGovernanceSurface:
    def test_index_self_describes_the_corpus(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/index")
        assert response.status_code == 200
        body = response.json()
        assert body["surface_class"] == "visibility_only"
        assert body["authority_actions"] == []
        assert "history" in body["allow_listed_roots"]
        assert "work" in body["excluded_roots"]

    def test_records_listing_classes_and_counts(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/records", params={"record_class": "authority"})
        assert response.status_code == 200
        body = response.json()
        assert body["total"] == 1
        record = body["records"][0]
        assert record["record_id"] == "history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md"
        assert record["immutable"] is True
        assert record["record_nature"] == "immutable historical evidence"

    def test_state_records_labelled_current_state_not_history(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get(
            "/api/governance/records", params={"record_class": "state"}
        )
        assert response.status_code == 200
        record = response.json()["records"][0]
        assert record["immutable"] is False
        assert record["record_nature"] == "current governance state"

    def test_record_content_served_verbatim(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get(
            "/api/governance/records/history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md"
        )
        assert response.status_code == 200
        body = response.json()
        assert body["content"] == AUTHORITY_CONTENT
        assert body["record_class"] == "authority"

    def test_programme_filter(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get(
            "/api/governance/records", params={"programme": "DEMO-ALIGNMENT"}
        )
        assert response.status_code == 200
        body = response.json()
        assert body["total"] >= 2
        assert all(r["record_id"].startswith(("history/DEMO-ALIGNMENT", "state/DEMO-ALIGNMENT")) for r in body["records"])

    def test_unknown_class_is_truthfully_reported(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/records", params={"record_class": "nope"})
        assert response.status_code == 200
        assert response.json()["error"] == "unknown_record_class"
        assert response.json()["records"] == []


# ---------------------------------------------------------------------------
# DPI-AC-2: trace surface exists and displays recorded artefacts
# ---------------------------------------------------------------------------


class TestProvenanceSurface:
    def test_trace_index(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/provenance/traces")
        assert response.status_code == 200
        body = response.json()
        assert body["available"] is True
        assert body["total"] == 1
        entry = body["traces"][0]
        assert entry["trace_id"] == "exec-dpi-test-1"
        assert entry["artefact_kind"] == "cognition_run_trace"

    def test_trace_detail_is_verbatim(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/provenance/traces/exec-dpi-test-1")
        assert response.status_code == 200
        body = response.json()
        assert body["trace"] == TRACE_RECORD

    def test_missing_trace_corpus_reported_not_fabricated(self, dpi_env: Path) -> None:
        # Point the surface at a nonexistent traces dir via a fresh app.
        app = create_sutarti_api(
            SutartiRuntime(node_id="sutarti-dpi-test-2"),
            artifacts_dir=dpi_env / "does-not-exist",
            governance_dir=dpi_env / "fugue",
        )
        fresh = TestClient(app)
        _login(fresh)
        response = fresh.get("/api/provenance/traces")
        assert response.status_code == 200
        body = response.json()
        assert body["available"] is False
        assert body["total"] == 0


# ---------------------------------------------------------------------------
# DPI-AC-4: Unknown / Unavailable are truthful
# ---------------------------------------------------------------------------


class TestTruthfulAbsence:
    def test_missing_record_is_structured_not_found(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/records/history/NOPE.md")
        assert response.status_code == 404
        body = response.json()["detail"]
        assert body["error"] == "record_not_found"
        assert body["implemented"] is True

    def test_missing_trace_is_structured_not_found(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/provenance/traces/exec-not-real")
        assert response.status_code == 404
        assert response.json()["detail"]["error"] == "trace_not_found"

    def test_empty_engine_hash_rendered_unavailable(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        entry = client.get("/api/provenance/traces").json()["traces"][0]
        assert entry["engine_trace_hash"] == "Unavailable"
        assert entry["envelope_trace_hash"] == "bb" * 32

    def test_unverified_chain_rendered_verbatim(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        trace = client.get("/api/provenance/traces/exec-dpi-test-1").json()["trace"]
        assert trace["chain"]["engine_chain"]["verified"] is None
        assert trace["chain"]["engine_chain"]["present"] is False
        # No surface-side interpretation was added.
        assert "verified_interpretation" not in trace["chain"]["engine_chain"]


# ---------------------------------------------------------------------------
# DPI-AC-5 + traversal: no mutation pathway; allow-listed traversal only
# ---------------------------------------------------------------------------


class TestReadOnlyAndTraversal:
    def test_no_mutating_dpi_route_exists(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        mutating: list[tuple[str, str]] = []
        for route in client.app.router.routes:
            if isinstance(route, APIRoute) and route.path.startswith(
                ("/api/governance", "/api/provenance")
            ):
                extra = set(route.methods or ()) - {"GET", "OPTIONS", "HEAD"}
                if extra:
                    mutating.append((sorted(extra)[0], route.path))
        assert mutating == []

    def test_surface_module_declares_no_write_capability(self) -> None:
        source = Path(governance_module.__file__).read_text(encoding="utf-8")
        for forbidden in ("unlink", "rename(", "mkdir(", 'open(  # write', '"w"', "'w'"):
            assert forbidden not in source, forbidden

    def test_unauthenticated_dpi_access_is_401(self, dpi_env: Path) -> None:
        client = _client(dpi_env)  # never logged in
        response = client.get("/api/governance/index")
        assert response.status_code == 401

    def test_deny_by_default_extends_to_dpi_sessions(self, dpi_env: Path) -> None:
        """A subject with no assigned authority cannot obtain a session at all
        (deny-by-default at login), so a 403-on-DPI scenario is unreachable:
        every canonical role grants READ and role-less subjects are refused
        before a session exists. The least-privilege property is proven
        instead: a viewer (READ only) can read the DPI surface."""
        client = _client(dpi_env, roles="[]")
        response = client.post(
            "/auth/login", json={"username": "admin", "password": PASSWORD}
        )
        assert response.status_code == 403
        assert "no assigned authority" in response.json()["detail"]

        viewer = _client(dpi_env, roles="[viewer]")
        _login(viewer)
        assert viewer.get("/api/governance/index").status_code == 200
        assert viewer.get("/api/provenance/traces").status_code == 200

    def test_work_and_future_roots_unreachable(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/records/work/working-note.md")
        assert response.status_code == 404
        assert response.json()["detail"]["error"] == "record_not_found"

    def test_unknown_record_label_via_http_is_structured_404(
        self, dpi_env: Path
    ) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/governance/records/history/NOPE.md")
        assert response.status_code == 404
        assert response.json()["detail"]["error"] == "record_not_found"
        assert response.json()["detail"]["implemented"] is True

    def test_missing_trace_via_http_is_structured_404(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        response = client.get("/api/provenance/traces/exec-not-real")
        assert response.status_code == 404
        assert response.json()["detail"]["error"] == "trace_not_found"

    # -- traversal: asserted directly against the surface resolver --
    # (TestClient/httpx normalises '..' segments client-side, so HTTP-level
    # traversal requests never reach the handler; the resolver is the
    # security boundary and is exercised here without that masking.)

    def test_traversal_record_ids_rejected_at_the_boundary(
        self, dpi_env: Path
    ) -> None:
        surface = governance_module.GovernanceSurface.from_defaults(
            fugue_root=dpi_env / "fugue", traces_dir=dpi_env / "traces"
        )
        for bad in (
            "history/../../pyproject.toml",
            "/etc/passwd",
            "history/DEMO-ALIGNMENT/../../../../../etc/passwd",
            "history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md/../../work/working-note.md",
            "history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md~",
            "future/dx/note.md",
        ):
            assert surface.resolve_record(bad) is None, bad
        # Valid id still resolves.
        resolved = surface.resolve_record(
            "history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md"
        )
        assert resolved is not None

    def test_symlink_escape_rejected_at_the_boundary(self, dpi_env: Path) -> None:
        secret = dpi_env / "secret-outside-corpus.md"
        secret.write_text("SECRET", encoding="utf-8")
        link = dpi_env / "fugue" / "history" / "DEMO-ALIGNMENT" / "link.md"
        link.symlink_to(secret)
        surface = governance_module.GovernanceSurface.from_defaults(
            fugue_root=dpi_env / "fugue", traces_dir=dpi_env / "traces"
        )
        assert surface.resolve_record("history/DEMO-ALIGNMENT/link.md") is None

    def test_trace_id_traversal_rejected_at_the_boundary(self, dpi_env: Path) -> None:
        surface = governance_module.GovernanceSurface.from_defaults(
            fugue_root=dpi_env / "fugue", traces_dir=dpi_env / "traces"
        )
        for bad in ("../../pyproject", "exec-dpi-test-1/extra", ".hidden"):
            assert surface.read_trace(bad)["error"] == "trace_not_found", bad
        # A crafted absolute id must not escape either.
        outside = dpi_env / "outside.json"
        outside.write_text("{}", encoding="utf-8")
        assert surface.read_trace(str(outside))["error"] == "trace_not_found"


# ---------------------------------------------------------------------------
# DPI-AC-6: historical integrity — serving never mutates the corpus
# ---------------------------------------------------------------------------


class TestHistoricalIntegrity:
    def test_corpus_bytes_unchanged_by_serving(self, dpi_env: Path) -> None:
        corpus = dpi_env / "fugue"

        def digest() -> dict[str, str]:
            return {
                str(p.relative_to(corpus)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(corpus.rglob("*"))
                if p.is_file()
            }

        before = digest()
        client = _client(dpi_env)
        _login(client)
        assert client.get("/api/governance/index").status_code == 200
        assert client.get("/api/governance/records").status_code == 200
        assert client.get(
            "/api/governance/records/history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md"
        ).status_code == 200
        assert client.get("/api/governance/evidence-map").status_code == 200
        assert client.get("/api/provenance/traces").status_code == 200
        assert client.get("/api/provenance/traces/exec-dpi-test-1").status_code == 200
        assert digest() == before


# ---------------------------------------------------------------------------
# DPI-AC-8: authority boundaries — visibility only, never an authority engine
# ---------------------------------------------------------------------------


class TestAuthorityBoundary:
    def test_all_dpi_responses_declare_visibility_only(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        paths = [
            "/api/governance/index",
            "/api/governance/records",
            "/api/governance/records/history/DEMO-ALIGNMENT/AUTHORITY-DPI-TEST-01.md",
            "/api/governance/evidence-map",
            "/api/provenance/traces",
            "/api/provenance/traces/exec-dpi-test-1",
        ]
        for path in paths:
            body = client.get(path).json()
            assert body["surface_class"] == "visibility_only", path
            assert body["authority_actions"] == [], path

    def test_dpi_routes_classified_as_read_in_published_map(self, dpi_env: Path) -> None:
        client = _client(dpi_env)
        _login(client)
        for method, path in DPI_ROUTES:
            assert (method, path) in ROUTE_PERMISSIONS, path
            assert ROUTE_PERMISSIONS[(method, path)].value == "read"
        published = client.get("/api/security/policy").json()["route_permissions"]
        for method, path in DPI_ROUTES:
            assert published[f"{method} {path}"] == "read", path


# ---------------------------------------------------------------------------
# DPI-AC-3 + DPI-AC-9: evidence chains navigable against the real corpus
# (read-only client over the repository .fugue estate)
# ---------------------------------------------------------------------------


REPO_FUGUE = Path(__file__).resolve().parents[2] / ".fugue"


class TestEvidenceChains:
    @pytest.fixture()
    def repo_client(self, dpi_env: Path) -> TestClient:
        app = create_sutarti_api(
            SutartiRuntime(node_id="sutarti-dpi-repo"),
            artifacts_dir=dpi_env / "traces",
            governance_dir=REPO_FUGUE,
        )
        client = TestClient(app)
        _login(client)
        return client

    def test_at_least_five_chains(self, repo_client: TestClient) -> None:
        chains = repo_client.get("/api/governance/evidence-map").json()["chains"]
        assert len(chains) >= 5

    def test_every_authority_leg_resolves_against_live_corpus(
        self, repo_client: TestClient
    ) -> None:
        chains = repo_client.get("/api/governance/evidence-map").json()["chains"]
        for chain in chains:
            for leg in chain["authority"]:
                assert leg["link_status"] == "resolved", (
                    chain["chain_id"],
                    leg["record_id"],
                )

    def test_chain_is_navigable_end_to_end(self, repo_client: TestClient) -> None:
        chain = repo_client.get("/api/governance/evidence-map").json()["chains"][0]
        assert chain["claim"]
        assert chain["evidence"] and chain["artefact"] and chain["authority"]
        record_id = chain["authority"][0]["record_id"]
        detail = repo_client.get(f"/api/governance/records/{record_id}")
        assert detail.status_code == 200
        assert "Determination" in detail.json()["content"] or "AUTHORITY" in detail.json()["content"]

    def test_reviewer_path_end_to_end(self, repo_client: TestClient) -> None:
        """DPI-AC-9: a reviewer traces a demonstrated claim to evidence."""
        index = repo_client.get("/api/governance/index").json()
        assert index["total"] > 0
        record = repo_client.get(
            "/api/governance/records/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS3-CLOSURE-01.md"
        )
        assert record.status_code == 200
        assert record.json()["record_class"] == "authority"
        chains = repo_client.get("/api/governance/evidence-map").json()["chains"]
        ws3 = [c for c in chains if c["chain_id"] == "DPI-C-01"][0]
        assert ws3["evidence"][0]["path"].startswith("tests/results/DEMO-ALIGNMENT")
