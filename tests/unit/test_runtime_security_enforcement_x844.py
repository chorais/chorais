"""X.8.4.4 — Runtime security enforcement tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.runtime_security_enforcement import enforce_security_posture
from chorais.execution.runtime_evaluator_invocation import RuntimePostureConstructionError
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    ScenaExecutionEnvelopeError,
    build_scena_execution_envelope,
)
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig
from chorais.execution.admission import RuntimeRegistryHubBuilder


def _posture_payload(*, security_level: str = "trusted") -> dict[str, Any]:
    return {
        "security": {
            "security_level": security_level,
            "loader_trust": 2,
            "provider_trust": 2,
            "persona_trust": 2,
            "pipe_trust": 2,
            "federated_trust": 2,
            "allowed_providers": ["openai"],
            "allowed_personas": ["analyst@1.0"],
            "allowed_pipes": ["sanitize"],
            "allowed_federated_nodes": ["node-a"],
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
        "run_id": "run-x844",
        "required_providers": ["openai"],
        "required_personas": ["analyst@1.0"],
        "required_pipes": ["sanitize"],
        "remote_execution": False,
    }


def _metadata_payload() -> dict[str, Any]:
    return {
        "execution": {"runtime_trust_level": "trusted"},
        "bindings": {
            "provider_metadata": {"openai": {"bound": True}},
            "persona_metadata": {"analyst@1.0": {"bound": True}},
            "pipe_metadata": {"sanitize": {"bound": True}},
        },
        "federation": {"federated": False},
    }


def _context_payload() -> dict[str, Any]:
    return {"workspace_id": "ws-1", "federated_context": {"federated": False}}


def test_enforce_security_posture_accepts_trusted() -> None:
    result = enforce_security_posture(
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        _posture_payload(),
    )
    assert result.allowed is True
    assert result.blocked is False
    assert result.security_level == "trusted"
    assert any(diag.code == "X84414" for diag in result.diagnostics)


def test_enforce_security_posture_warns_guest() -> None:
    result = enforce_security_posture(
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        _posture_payload(security_level="guest"),
    )
    assert result.allowed is True
    assert result.blocked is False
    assert any(diag.code == "X8441" for diag in result.diagnostics)


def test_enforce_security_posture_blocks_untrusted() -> None:
    result = enforce_security_posture(
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        _posture_payload(security_level="untrusted"),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert any(diag.code == "X8440" for diag in result.diagnostics)


def test_enforce_security_posture_blocks_disallowed_provider() -> None:
    posture = _posture_payload()
    posture["security"]["allowed_providers"] = []
    result = enforce_security_posture(
        _subject_payload(),
        _metadata_payload(),
        _context_payload(),
        posture,
    )
    assert result.blocked is True
    assert any(diag.code == "X8443" for diag in result.diagnostics)


def test_enforce_security_posture_blocks_federated_node_violation() -> None:
    subject = _subject_payload()
    subject["remote_execution"] = True
    metadata = _metadata_payload()
    metadata["federation"] = {"federated": True, "federated_node": "node-b"}
    context = {"workspace_id": "ws-1", "federated_context": {"federated": True, "node_id": "node-b"}}

    result = enforce_security_posture(
        subject,
        metadata,
        context,
        _posture_payload(),
    )
    assert result.blocked is True
    assert any(diag.code == "X84411" for diag in result.diagnostics)


def test_enforce_security_posture_is_deterministic() -> None:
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


class _StubProvider:
    def invoke(self, request: Any, context: Any) -> dict[str, Any]:
        del request, context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input: Any, *, context: Any = None) -> Any:
        del context
        return input


def _build_hub() -> Any:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x844-env",
            ScenaConfig(
                run_id="run-x844-env",
                assembly_id="asm.x844",
                parameters_hash="sha256:x844",
                created_at=datetime(2026, 4, 16, 11, 0, tzinfo=timezone.utc),
                owner="tester",
                version="1.0.0",
                posture="production",
            ),
            capabilities=ScenaCapabilityContract(
                required_providers=frozenset({"openai"}),
                required_personas=frozenset({"analyst@1.0"}),
                required_pipes=frozenset({"sanitize"}),
                supports_streaming=True,
            ),
            metadata_extensions={
                "governance_contract": {"workspace_id": "ws-1", "execution_allowed": True},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-1"},
                "precedence_contract": {"layer": "runtime_hub"},
                "federation_contract": {"federation_boundary": "local"},
                "provenance_contract": {
                    "source_type": "workspace",
                    "source_id": "workspace:ws-1",
                    "workspace_id": "ws-1",
                },
                "scena_lifecycle_contract": {"state": "ACTIVE", "storage_tier": "HOT"},
            },
        )
        .build()
    )


def test_execution_envelope_blocks_when_runtime_security_override_denies_provider() -> None:
    hub = _build_hub()
    with pytest.raises((ScenaExecutionEnvelopeError, RuntimePostureConstructionError), match="X8440|allowed_providers"):
        build_scena_execution_envelope(
            "run-x844-env",
            binding_context=RuntimeBindingContext(
                hub=hub,
                workspace_id="ws-1",
                posture="production",
                security_level="trusted",
                environment={
                    "security_posture_overrides": {
                        "allowed_providers": [],
                    }
                },
            ),
        )
