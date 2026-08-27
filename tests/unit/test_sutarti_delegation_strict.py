from __future__ import annotations

import pytest

from sutarti.engine.communication.signer import CanonicalSigner
from sutarti.engine.execution import ExecutionContractError, ExecutionEnvelopeBuilder
from sutarti.engine.registry.errors import RegistryVerificationError
from sutarti.engine.registry.hub import RegistryHubRuntime
from sutarti.engine.runtime import DelegationError, EngineConfig, SutartiEngine


def test_strict_mode_fails_closed_when_chorais_engine_missing() -> None:
    engine = SutartiEngine(config=EngineConfig(delegation_mode="strict"))

    with pytest.raises(DelegationError) as exc:
        engine._delegate_local_execution_to_chorais(
            {"persona_id": "demo.persona", "steps": [{"step_id": "a"}]},
            logical_time=7,
            requester_instance="sut-local",
            cluster_context=None,
            ir_contract=None,
            ir_execution_request=None,
        )

    assert exc.value.envelope.code == "E-SUT-DELEGATION-EXECUTION"


def test_permissive_mode_warns_and_allows_fallback_when_chorais_engine_missing() -> None:
    engine = SutartiEngine(config=EngineConfig(delegation_mode="permissive"))

    with pytest.warns(RuntimeWarning):
        delegated = engine._delegate_local_execution_to_chorais(
            {"persona_id": "demo.persona", "steps": [{"step_id": "a"}]},
            logical_time=7,
            requester_instance="sut-local",
            cluster_context=None,
            ir_contract=None,
            ir_execution_request=None,
        )

    assert delegated is None


def test_governance_delegation_strict_fails_closed() -> None:
    runtime = RegistryHubRuntime(delegation_mode="strict")

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.lookup("personas", "persona.alpha")

    assert exc.value.envelope.code == "E-SUT-REG-GOVERNANCE-DELEGATION"


def test_governance_delegation_permissive_warns_and_uses_projection() -> None:
    signer = CanonicalSigner()
    claim = {
        "version": "1.0.0",
        "instance_id": "remote-a",
        "authoritative_rank": 1,
        "capabilities": ["execute"],
        "metadata": {"distributed": {}, "integrity": {}},
        "privacy": {"mode": "public", "exported": True},
    }
    signed_claim = signer.sign_claim(claim, signer_id="sutarti.remote.delegation")
    runtime = RegistryHubRuntime(
        delegation_mode="permissive",
        remote_projection={
            "personas": {
                "persona.alpha": [
                    signed_claim
                ]
            }
        },
    )

    with pytest.warns(RuntimeWarning):
        resolved = runtime.lookup("personas", "persona.alpha", capability="execute")

    assert resolved["resolved"]["instance_id"] == "remote-a"


def test_execution_envelope_strict_requires_identity_and_replay_metadata() -> None:
    builder = ExecutionEnvelopeBuilder(delegation_mode="strict")

    with pytest.raises(ExecutionContractError) as exc:
        builder.build(
            payload={"steps": [{"step_id": "a"}]},
            execution_id="exec-1",
            step_id="execution.plan",
            step_version="1.0.0",
            lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
            input_metadata={},
            timing_metadata={"logical_time": 1},
            instance_id="remote-a",
        )

    assert exc.value.envelope.code == "E-SUT-DELEGATION-IDENTITY"
