"""WS-9 cross-boundary dark tests — Presence-facing execution boundary.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
IMPLEMENTATION-COMMISSION-01 (WS9-M1 backend evidence for the mandatory
24-case matrix and the integration-boundary addendum).

Exercises the real Sutarti HTTP execution boundary the Presence /demo route
will consume — ``POST /api/execute`` over real chord fixtures through the
real production bootstrap (``run_chord_file``). No fake execution engine,
no substituted results (I01/I02 backend level; the full browser path is
evidenced by the Playwright suite under WS9-M3).

Matrix coverage (backend level):
- D01  invalid chord -> canonical failure, never success.
- D02  missing persona/cluster prerequisite surface: a nonexistent file
  fails explicitly with the existing string contract.
- D05  unsupported capability is not silently simulated: the governance
  fail-closed refusal propagates as ``status: failed`` with its canonical
  identity.
- I03/I04 backend: execution identity, provenance artefact carriage and
  the existing ``ExecuteResponse`` contract survive unchanged.
- BT-07 backend: the refusal is distinguishable from success.

``CHORAIS_OLLAMA_ENDPOINT`` is deliberately unset for deterministic
fail-closed behaviour (see WS9-IMPL-D2 evidence note).

Evidence: tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS9-IMPL-D2.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

OPERATOR_PASSWORD = "ws9-cross-operator-pass"

D01_FIXTURE = "tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord"
SKY_BLUE_FIXTURE = "tests/fixtures/breakthrough/sky_blue.chord"
MINIMAL_FIXTURE = "tests/fixtures/chorus/minimal.chord"


class _OperatorClient(TestClient):
    def set_operator(self, csrf_token: str) -> None:
        self._operator_csrf = csrf_token

    def post(self, url: str, **kwargs: Any):  # type: ignore[override]
        headers = dict(kwargs.get("headers") or {})
        headers.setdefault("X-CSRF-Token", getattr(self, "_operator_csrf", ""))
        kwargs["headers"] = headers
        return super().post(url, **kwargs)


@pytest.fixture(autouse=True)
def _no_ollama(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT", raising=False)


@pytest.fixture()
def ws9_client(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[TestClient, Path]:
    """Hermetic governed operator estate; evidence corpus redirected to tmp."""
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    monkeypatch.setenv("SUTARTI_ROLES_FILE", str(tmp_path / "roles.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(OPERATOR_PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )
    (tmp_path / "roles.yaml").write_text(
        "subjects:\n  admin:\n    roles: [admin]\n", encoding="utf-8"
    )
    monkeypatch.setattr(
        "chord.test_runner.evidence.DEFAULT_EVIDENCE_DIR", tmp_path / "traces"
    )
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-cross", chorais_runtime_hub=object()
    )
    client = _OperatorClient(create_sutarti_api(runtime))
    login = client.post(
        "/auth/login", json={"username": "admin", "password": OPERATOR_PASSWORD}
    )
    assert login.status_code == 200, login.text
    client.set_operator(login.json()["csrf_token"])
    return client, tmp_path


def _execute(client: TestClient, chord_file: str) -> dict[str, Any]:
    response = client.post(
        "/api/execute", json={"chord_file": chord_file, "query": "ws9 cross-boundary"}
    )
    assert response.status_code == 200, response.text
    return response.json()


# ---------------------------------------------------------------------------
# Golden backend path (full browser path evidenced in WS9-M3)
# ---------------------------------------------------------------------------


def test_golden_chord_executes_through_http_boundary(ws9_client) -> None:
    client, _ = ws9_client
    body = _execute(client, MINIMAL_FIXTURE)

    # Existing ExecuteResponse contract unchanged: exec_id + status + result.
    assert body["exec_id"]
    assert body["status"] == "completed"
    result = body["result"]
    assert result["status"] == "completed"
    assert result["output"] is not None


# ---------------------------------------------------------------------------
# D01: invalid chord -> canonical failure, never disguised as success
# ---------------------------------------------------------------------------


def test_invalid_chord_fails_with_canonical_error_over_http(ws9_client) -> None:
    client, _ = ws9_client
    body = _execute(client, D01_FIXTURE)

    # The route's hard-coded transport status stays "completed" for a
    # finished run — the EXECUTION outcome is what must not be disguised.
    result = body["result"]
    assert result["status"] == "failed"
    assert result["error"]
    assert result["canonical_error"]["error_code"] == "chord.ir_error"
    assert result["canonical_error"]["error_type"] == "ChordIRError"


# ---------------------------------------------------------------------------
# D02: missing prerequisite fails explicitly with the existing contract
# ---------------------------------------------------------------------------


def test_nonexistent_chord_file_fails_explicitly(ws9_client) -> None:
    client, tmp_path = ws9_client
    body = _execute(client, str(tmp_path / "absent.chord"))

    result = body["result"]
    assert result["status"] == "failed"
    assert "Chord file not found" in result["error"]
    # The string-only failure path is intentionally preserved (A-2 scope).
    assert "canonical_error" not in result


# ---------------------------------------------------------------------------
# D05 / BT-07 backend: governance refusal is not silently simulated
# ---------------------------------------------------------------------------


def test_governance_fail_closed_refusal_propagates(ws9_client) -> None:
    client, _ = ws9_client
    body = _execute(client, SKY_BLUE_FIXTURE)

    result = body["result"]
    assert result["status"] == "failed"
    canonical = result["canonical_error"]
    assert canonical is not None
    assert canonical["error_code"] == "chord.runtime_error"
    assert "CHORAIS_OLLAMA_ENDPOINT" in canonical["message"]
    # A refusal must never carry fabricated successful output.
    assert "output" not in result or result["output"] is None


# ---------------------------------------------------------------------------
# I03/I04 backend: identity, provenance carriage and contract shape
# ---------------------------------------------------------------------------


def test_execution_identity_and_provenance_carriage(ws9_client) -> None:
    client, _ = ws9_client
    body = _execute(client, MINIMAL_FIXTURE)

    result = body["result"]
    # Execution identity survives the boundary and matches the result.
    assert body["exec_id"] == result["exec_id"]
    # Real run-evidence artefact persisted for the accepted execution.
    assert result["trace_artefact"] is not None
    artefact = Path(result["trace_artefact"])
    assert artefact.is_file()


def test_failed_execution_identity_is_stable(ws9_client) -> None:
    client, _ = ws9_client
    body = _execute(client, D01_FIXTURE)

    result = body["result"]
    assert body["exec_id"] == result["exec_id"]
    assert result["node_id"] == "sutarti-ws9-cross"
