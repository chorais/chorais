"""WS-9 A-1 — allow-listed demonstration Chord fixture endpoint suite.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
IMPLEMENTATION-COMMISSION-01 (WS9-M1, Sutarti adaptation A-1).

Validates the additive read-only ``GET /api/demo/chord-fixtures`` surface:

1. Server-side allow-list only — identifiers come exclusively from
   ``DEMO_CHORD_FIXTURE_ALLOWLIST``; the client never supplies a filesystem
   path and nothing is uploaded (A-1 requirements, BT-02 backend analogue).
2. Non-existent allow-listed entries are omitted, never synthesised
   (AP-1: no fabricated fixtures).
3. The route is classified READ in the published authorisation map
   (ADD-AC-02-TEST) and is GET-only — no mutation pathway.
4. Execution admission (``POST /api/execute``) is untouched — the demo
   endpoint only enumerates; it grants no capability.

Evidence: tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS9-IMPL-D2.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import DEMO_CHORD_FIXTURE_ALLOWLIST, create_sutarti_api
from sutarti.web.authorisation import ROUTE_PERMISSIONS, Permission

OPERATOR_PASSWORD = "ws9-demo-operator-pass"
DEMO_ROUTE = ("GET", "/api/demo/chord-fixtures")

# The record identity IS the allow-listed relative path — the exact string
# ``/api/execute`` accepts — so the picker can submit it without a second
# translation surface.
EXPECTED_IDS = {entry[0] for entry in DEMO_CHORD_FIXTURE_ALLOWLIST}


class _OperatorClient(TestClient):
    """Operator-session TestClient (WS-1 alignment, DEMO-AL:1): the session
    is authenticated once and CSRF is carried on mutating requests."""

    def set_operator(self, csrf_token: str) -> None:
        self._operator_csrf = csrf_token

    def post(self, url: str, **kwargs: Any):  # type: ignore[override]
        headers = dict(kwargs.get("headers") or {})
        headers.setdefault("X-CSRF-Token", getattr(self, "_operator_csrf", ""))
        kwargs["headers"] = headers
        return super().post(url, **kwargs)


@pytest.fixture()
def demo_client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Hermetic governed operator estate over a real SutartiRuntime."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(OPERATOR_PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    (tmp_path / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
    )
    runtime = SutartiRuntime(node_id="sutarti-ws9-a1-test")
    client = _OperatorClient(create_sutarti_api(runtime))
    login = client.post(
        "/auth/login", json={"username": "admin", "password": OPERATOR_PASSWORD}
    )
    assert login.status_code == 200, login.text
    client.set_operator(login.json()["csrf_token"])
    return client


# ---------------------------------------------------------------------------
# ADD-AC-02-TEST: route classified in the published authorisation map
# ---------------------------------------------------------------------------


def test_route_classified_read_in_published_map() -> None:
    assert ROUTE_PERMISSIONS[DEMO_ROUTE] is Permission.READ


def test_route_is_registered_on_the_app() -> None:
    app = create_sutarti_api(SutartiRuntime(node_id="sutarti-ws9-a1-reg"))
    paths = {getattr(route, "path", None) for route in app.routes}
    assert "/api/demo/chord-fixtures" in paths


# ---------------------------------------------------------------------------
# Allow-list-only enumeration (BT-02 backend analogue)
# ---------------------------------------------------------------------------


def test_authenticated_enumeration_returns_exactly_the_allow_list(
    demo_client: TestClient,
) -> None:
    response = demo_client.get("/api/demo/chord-fixtures")
    assert response.status_code == 200, response.text
    body = response.json()
    assert set(body) == {"fixtures", "timestamp"}
    fixtures = body["fixtures"]
    assert {f["id"] for f in fixtures} == EXPECTED_IDS
    # Every served id and path IS an allow-listed relative path — never
    # resolved from, or influenced by, client input.
    allowlisted_paths = {entry[0] for entry in DEMO_CHORD_FIXTURE_ALLOWLIST}
    assert {f["path"] for f in fixtures} == allowlisted_paths
    assert all(f["id"] == f["path"] for f in fixtures)


def test_fixture_records_carry_category_and_description(
    demo_client: TestClient,
) -> None:
    fixtures = {
        f["id"]: f
        for f in demo_client.get("/api/demo/chord-fixtures").json()["fixtures"]
    }
    for rel_path, name, category, description in DEMO_CHORD_FIXTURE_ALLOWLIST:
        record = fixtures[rel_path]
        assert record["name"] == name
        assert record["category"] == category
        assert record["description"] == description


def test_unauthenticated_request_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(OPERATOR_PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    (tmp_path / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
    )
    client = TestClient(create_sutarti_api(SutartiRuntime(node_id="sutarti-ws9-a1-anon")))
    response = client.get("/api/demo/chord-fixtures")
    assert response.status_code in {401, 403}, response.text


# ---------------------------------------------------------------------------
# AP-1: missing fixtures are omitted, never synthesised
# ---------------------------------------------------------------------------


def test_missing_fixture_entries_are_omitted_not_fabricated(
    demo_client: TestClient, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Serve from an empty working directory: no allow-listed fixture file
    # resolves, so the endpoint must return an empty set — no synthesised
    # entries, no placeholder payloads.
    monkeypatch.chdir(tmp_path)
    response = demo_client.get("/api/demo/chord-fixtures")
    assert response.status_code == 200, response.text
    assert response.json()["fixtures"] == []


# ---------------------------------------------------------------------------
# No mutation pathway; execution admission untouched
# ---------------------------------------------------------------------------


def test_endpoint_is_get_only(demo_client: TestClient) -> None:
    post_response = demo_client.post("/api/demo/chord-fixtures")
    assert post_response.status_code == 405


def test_execute_admission_contract_unchanged(demo_client: TestClient) -> None:
    """The demo endpoint enumerates only; the chord execution request model
    and its permission mapping are byte-identical in posture to pre-WS-9."""
    from sutarti.web.api import ExecuteRequest

    # Execution admission still requires EXECUTE — the READ-classified demo
    # surface grants no execution capability.
    assert ROUTE_PERMISSIONS[("POST", "/api/execute")] is Permission.EXECUTE
    # The chord_file field remains the existing client-supplied contract of
    # /api/execute; A-1 adds discovery, it does not rewire admission.
    assert "chord_file" in ExecuteRequest.model_fields
