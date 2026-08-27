from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.execution.envelope_builder import ExecutionEnvelopeBuilder


def test_communication_envelope_uses_chorais_identity_hash() -> None:
    envelope = CommunicationEnvelope.build(
        payload={"ok": True},
        metadata={"chorais_identity": {"hash": "deadbeefcafebabe"}},
        provenance={"source_instance": "sutarti"},
        timing_metadata={"logical_time": 1},
        safety_metadata={"privacy_mode": "public"},
    )

    assert envelope.envelope_id == "env-deadbeefcafebabe"


def test_execution_envelope_prefers_chorais_identity_hash() -> None:
    builder = ExecutionEnvelopeBuilder()
    envelope = builder.build(
        payload={"steps": [{"step_id": "alpha"}]},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        input_metadata={"chorais_identity": {"hash": "facefeed"}},
        timing_metadata={"logical_time": 1},
        instance_id="remote-a",
    )

    assert envelope["claim_hash"] == "facefeed"
    assert envelope["signature"] == "facefeed"
    builder.verify(envelope, local_instance_id="local-a")
