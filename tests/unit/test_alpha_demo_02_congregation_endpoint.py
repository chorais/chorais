"""ALPHA-DEMO:2 (AD2-WP3) — governed congregation execution endpoint suite.

Tranche: ALPHA-DEMO:2 — Implementation and Demonstration Integration.
Work package: AD2-WP3 (End User Demonstration Surface) — the Sutarti HTTP
execution endpoint as the minimal end-user substrate:

    prompt -> governed congregation -> consensus -> governance evidence -> trace hash

Scope of validation:

1. The additive ``/api/execute`` congregation path (``actor_reference`` +
   ``provider`` without ``chord_file``) executes the REAL certified delegated-
   cognition pipeline (``run_cognition_delegation``) through the real handler
   seam used by the CLI — the same real-wired mandate as the ECOS-D:5 suite
   (tests/unit/test_ecosd5_provider_transport_real_wired.py), whose harness
   pattern (R5 runtime-hub injection, ``MockProviderAdapter`` as the
   deterministic no-network vehicle) is reused here.
2. Existing chord-file/legacy behaviour is preserved: the pre-existing
   "No chord file specified" failure contract is unchanged when the new
   fields are absent (AP-6 — additive only).
3. Loud pre-checks: missing model, unsupported actor_type, unknown provider
   all fail loudly with status "failed" — never error-as-output (AP-1).

The trace persistence call is real; only its output location is redirected
into the test tmp dir so repo ``outputs/traces/`` is not polluted.

Evidence: tests/results/ALPHA-DEMO/ALPHA-02/
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import bcrypt
import pytest
from fastapi.testclient import TestClient

from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_integration import build_runtime_hub
from chorais.providers.mock_provider import MockProviderAdapter
from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

QUERY = "What is the governed congregation position on replay?"
PROVIDER = "ecosd5-mock"
MODEL = "mock-model"
MOCK_OUTPUT = "alpha-demo-02-congregation-mock-output"
PERSONA = "Analyst@1.0"  # DEFAULT_PERSONA_REFERENCE
OPERATOR_PASSWORD = "operator-pass-123"


class _OperatorClient(TestClient):
    """Operator-session TestClient (WS-1 alignment, DEMO-AL:1): the sutarti
    operator origin is governed, so the fixture authenticates once and this
    subclass carries the session — CSRF header on mutating requests."""

    def set_operator(self, csrf_token: str) -> None:
        self._operator_csrf = csrf_token

    def post(self, url: str, **kwargs: Any):  # type: ignore[override]
        headers = dict(kwargs.get("headers") or {})
        headers.setdefault("X-CSRF-Token", getattr(self, "_operator_csrf", ""))
        kwargs["headers"] = headers
        return super().post(url, **kwargs)


# ---------------------------------------------------------------------------
# Harness — ECOS-D:5 R5 pattern applied to the Sutarti delegation seam.
# ---------------------------------------------------------------------------


@pytest.fixture()
def congregation_client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """TestClient over a real SutartiRuntime whose congregation delegation
    seam returns the REAL ``build_runtime_hub()`` with one real provider
    registration (the deterministic mock adapter). Trace artefact
    persistence is real; only its destination is redirected to tmp."""

    hub = build_runtime_hub()
    hub.providers.register(PROVIDER, MockProviderAdapter(default_output=MOCK_OUTPUT), identity_version="1.0")
    monkeypatch.setattr(
        SutartiRuntime,
        "_build_chorais_delegation_hub",
        lambda self: hub,
    )

    real_persist = cognition_integration_module.persist_run_trace_artefact

    def _persist_to_tmp(envelope: Any, **kwargs: Any) -> Path:
        kwargs.pop("out_path", None)
        return real_persist(
            envelope,
            out_path=tmp_path / f"{kwargs['execution_id']}-trace.json",
            **kwargs,
        )

    monkeypatch.setattr(
        cognition_integration_module, "persist_run_trace_artefact", _persist_to_tmp
    )

    # Hermetic governed estate: credential material at tmp, never ~/.chorais.
    monkeypatch.setenv("SUTARTI_ADMIN_PASSWORD_FILE", str(tmp_path / "admin.pass"))
    monkeypatch.setenv("SUTARTI_SECURITY_POLICY", str(tmp_path / "security.yaml"))
    (tmp_path / "admin.pass").write_bytes(
        bcrypt.hashpw(OPERATOR_PASSWORD.encode("utf-8"), bcrypt.gensalt())
    )

    runtime = SutartiRuntime(node_id="sutarti-alpha02-test")
    client = _OperatorClient(create_sutarti_api(runtime))
    login = client.post(
        "/auth/login", json={"username": "admin", "password": OPERATOR_PASSWORD}
    )
    assert login.status_code == 200
    client.set_operator(login.json()["csrf_token"])
    return client, tmp_path


def _congregation_payload(**overrides: Any) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "query": QUERY,
        "actor_reference": PERSONA,
        "actor_type": "persona",
        "provider": PROVIDER,
        "model": MODEL,
    }
    payload.update(overrides)
    return payload


# ---------------------------------------------------------------------------
# 1. Full congregation path through the HTTP surface (real pipeline).
# ---------------------------------------------------------------------------


def test_congregation_endpoint_full_path(congregation_client) -> None:
    client, tmp_path = congregation_client
    response = client.post("/api/execute", json=_congregation_payload())
    assert response.status_code == 200
    body = response.json()
    result = body["result"]

    assert body["exec_id"] == result["exec_id"]
    assert result["status"] == "completed"
    assert result["query"] == QUERY
    assert result["actor_reference"] == PERSONA
    assert result["actor_type"] == "persona"
    assert result["provider"] == {"provider": PROVIDER, "model": MODEL}

    # Model output must be the deterministic mock output — never an error
    # string presented as an answer (AP-1).
    assert result["output"] == MOCK_OUTPUT
    assert result["selected_persona_id"] == PERSONA

    # Trace hash must be present and non-trivial — the determinism/
    # addressability evidence carried into the explanation surface (D4).
    assert result["trace_hash"]

    # Governance evidence is a mapping per the D-5 delegation contract. The
    # plain provider path carries {} (ratified D-M5.3-4: governance_outcomes
    # is empty unless governance evaluation stamps metadata); the D4
    # explanation surface renders outcomes when present and never fabricates
    # them when absent (AP-1).
    governance = result["governance_outcomes"]
    assert isinstance(governance, dict)

    # Real trace persistence happened, redirected into tmp.
    artefact = Path(result["trace_artefact"])
    assert artefact.exists()
    assert artefact.parent == tmp_path


# ---------------------------------------------------------------------------
# 2. Legacy contract preserved: no chord_file, no actor -> original failure.
# ---------------------------------------------------------------------------


def test_legacy_no_chord_file_contract_preserved(congregation_client) -> None:
    client, _ = congregation_client
    response = client.post("/api/execute", json={"query": QUERY})
    assert response.status_code == 200
    result = response.json()["result"]
    # Pre-existing legacy contract (AP-6, unchanged): the generic failure
    # carries error + exec_id with no status key.
    assert result["error"] == "No chord file specified"
    assert "status" not in result


# ---------------------------------------------------------------------------
# 3. Loud pre-checks (AP-1): missing model / bad actor_type / unknown provider.
# ---------------------------------------------------------------------------


def test_missing_model_fails_loudly(congregation_client) -> None:
    client, _ = congregation_client
    response = client.post(
        "/api/execute", json=_congregation_payload(model="")
    )
    result = response.json()["result"]
    assert result["status"] == "failed"
    assert result["error"] == "No model specified"
    assert "output" not in result


def test_unsupported_actor_type_fails_loudly(congregation_client) -> None:
    client, _ = congregation_client
    response = client.post(
        "/api/execute", json=_congregation_payload(actor_type="chorus")
    )
    result = response.json()["result"]
    assert result["status"] == "failed"
    assert "Unsupported actor_type" in result["error"]


def test_missing_actor_reference_fails_loudly(congregation_client) -> None:
    """Provider specified without an actor routes into the congregation path
    (gate: actor_reference OR provider) and fails on the loud precheck —
    never on the misleading legacy chord-file message (AP-1)."""
    client, _ = congregation_client
    response = client.post(
        "/api/execute",
        json=_congregation_payload(actor_reference=""),
    )
    result = response.json()["result"]
    assert result["status"] == "failed"
    assert result["error"] == "No actor reference specified"
    assert "output" not in result


def test_actor_without_provider_fails_loudly(congregation_client) -> None:
    client, _ = congregation_client
    response = client.post(
        "/api/execute",
        json=_congregation_payload(provider=""),
    )
    result = response.json()["result"]
    assert result["status"] == "failed"
    assert result["error"] == "No provider specified"
    assert "output" not in result


def test_unknown_provider_fails_loudly(congregation_client) -> None:
    client, _ = congregation_client
    response = client.post(
        "/api/execute",
        json=_congregation_payload(provider="no-such-provider"),
    )
    result = response.json()["result"]
    assert result["status"] == "failed"
    assert "no-such-provider" in result["error"]
    assert "output" not in result
