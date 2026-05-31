"""X.8.4.5 — Federated security enforcement tests."""

from __future__ import annotations

from typing import Any

from chorais.execution.runtime_security_enforcement import enforce_security_posture


def _posture_payload() -> dict[str, Any]:
    return {
        "security": {
            "security_level": "trusted",
            "loader_trust": 2,
            "provider_trust": 2,
            "persona_trust": 2,
            "pipe_trust": 2,
            "federated_trust": 2,
            "allowed_providers": ["openai"],
            "allowed_personas": ["analyst@1.0"],
            "allowed_pipes": ["sanitize"],
            "allowed_federated_nodes": ["node-a"],
            "known_federated_authorities": ["ca-known", "ca-trusted"],
            "trusted_federated_authorities": ["ca-trusted"],
            "provenance": ["security:root"],
            "security_provenance": ["security:root"],
        },
        "trust": {
            "scena_trust": "trusted",
            "binding_trust": "trusted",
            "registry_trust": "trusted",
            "federated_trust": "trusted",
            "trust_provenance": ["security:root"],
        },
    }


def _subject_payload() -> dict[str, Any]:
    return {
        "run_id": "run-x845",
        "required_providers": ["openai"],
        "required_personas": ["analyst@1.0"],
        "required_pipes": ["sanitize"],
        "remote_execution": True,
    }


def _metadata_payload() -> dict[str, Any]:
    return {
        "execution": {"runtime_trust_level": "trusted"},
        "bindings": {
            "provider_metadata": {"openai": {"bound": True}},
            "persona_metadata": {"analyst@1.0": {"bound": True}},
            "pipe_metadata": {"sanitize": {"bound": True}},
        },
        "federation": {
            "federated": True,
            "federated_node": "node-a",
            "federated_trust": "trusted",
            "routing_policy": "remote",
            "signature_valid": True,
            "trust_authority": "ca-trusted",
            "federated_provenance": ["fed:root", "fed:node-a"],
        },
    }


def _context_payload() -> dict[str, Any]:
    return {
        "workspace_id": "ws-1",
        "federated_context": {
            "federated": True,
            "node_id": "node-a",
            "routing_policy": "remote",
            "provenance": ["fed:root", "fed:node-a"],
        },
    }


def test_federated_trusted_node_is_accepted() -> None:
    result = enforce_security_posture(
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        _posture_payload(),
    )
    assert result.allowed is True
    assert result.blocked is False
    assert any(diag.code == "X8451" for diag in result.diagnostics)


def test_federated_guest_node_warns_but_allows() -> None:
    metadata = _metadata_payload()
    metadata["federation"]["trust_authority"] = "ca-known"

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        _context_payload(),
        _posture_payload(),
    )
    assert result.allowed is True
    assert result.blocked is False
    assert any(diag.code == "X8452" for diag in result.diagnostics)


def test_federated_untrusted_signature_blocks() -> None:
    metadata = _metadata_payload()
    metadata["federation"]["signature_valid"] = False

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        _context_payload(),
        _posture_payload(),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8453" for diag in result.diagnostics)


def test_federated_unknown_missing_signature_blocks_fail_closed() -> None:
    metadata = _metadata_payload()
    metadata["federation"].pop("signature_valid")

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        _context_payload(),
        _posture_payload(),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8454" for diag in result.diagnostics)


def test_remote_routing_without_federation_blocks() -> None:
    metadata = _metadata_payload()
    metadata["federation"] = {
        "federated": False,
        "routing_policy": "remote",
    }
    context = {"workspace_id": "ws-1", "federated_context": {"federated": False}}

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        context,
        _posture_payload(),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8456" for diag in result.diagnostics)


def test_federated_routing_policy_mismatch_blocks() -> None:
    metadata = _metadata_payload()
    context = _context_payload()
    context["federated_context"]["routing_policy"] = "hybrid"

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        context,
        _posture_payload(),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8458" for diag in result.diagnostics)


def test_federated_provenance_missing_blocks() -> None:
    metadata = _metadata_payload()
    metadata["federation"]["federated_provenance"] = []
    context = _context_payload()
    context["federated_context"]["provenance"] = []

    result = enforce_security_posture(
        _subject_payload(),
        metadata,
        context,
        _posture_payload(),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8459" for diag in result.diagnostics)


def test_federated_enforcement_is_deterministic() -> None:
    args = (
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        _posture_payload(),
    )
    first = enforce_security_posture(*args)
    second = enforce_security_posture(*args)
    assert first.allowed == second.allowed
    assert [d.canonical_payload() for d in first.diagnostics] == [d.canonical_payload() for d in second.diagnostics]
