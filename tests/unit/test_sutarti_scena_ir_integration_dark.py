from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.ir import IRMappingError, IRRegistry, IRSafetyError, IRScenaMapper
from sutarti.scena import ScenaExecutionError, ScenaExecutionAdapter, ScenaRegistry, ScenaVerificationError


def _scena_definition(scena_id: str, *, transition_key: str = "next") -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Dark scena-ir scena.",
            "scena_tags": ["dark"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.dark": {transition_key: "map.dark"},
            "map.dark": {"next": "end.dark"},
        },
    }


def _ir_definition(ir_id: str, *, ir_type: str = "mapping", transition: str = "next", payload: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "ir_id": ir_id,
        "ir_version": "1.0.0",
        "ir_type": ir_type,
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "Dark scena-ir ir.",
            "ir_tags": ["dark"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.ir", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.ir", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.ir", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.ir", "transition": transition, "target": "map.ir"},
            {"source": "map.ir", "transition": "next", "target": "end.ir"},
        ],
        "ir_payload": payload or {"visibility": {"mode": "public", "exported": True}},
    }


def test_dark_invalid_scena_to_ir_invocation_rejected() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.scena"))
    ir_registry.load_from_memory(_ir_definition("sutarti.dark.ir"))

    adapter = ScenaExecutionAdapter(
        registry=scena_registry,
        ir_registry=ir_registry,
        ir_execution_mapper=None,
    )

    with pytest.raises(ScenaExecutionError) as exc:
        adapter.execute(
            executor=ExecutorRuntime(),
            scena_id="sutarti.dark.scena",
            ir_request={"metadata": {"visibility": {"mode": "public", "exported": True}}},
        )

    assert exc.value.envelope.code == "E-SUT-SCENA-EXEC-IR"


def test_dark_invalid_ir_to_scena_invocation_rejected() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.target"))
    contract = ir_registry.load_from_memory(
        _ir_definition(
            "sutarti.dark.ir.scena",
            ir_type="scena-call",
            payload={"scena_id": "sutarti.dark.missing", "visibility": {"mode": "public", "exported": True}},
        )
    )

    mapper = IRScenaMapper(scena_registry=scena_registry)
    with pytest.raises(IRMappingError) as exc:
        mapper.map_contract(contract)

    assert exc.value.envelope.code == "E-SUT-IR-SCENA-RETURN"


def test_dark_unsafe_scena_ir_operation_rejected() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.unsafe.scena"))
    ir_registry.load_from_memory(_ir_definition("sutarti.dark.unsafe.ir", payload={"secret": "bad", "visibility": {"mode": "public", "exported": True}}))

    mapper = IRScenaMapper(scena_registry=scena_registry)
    contract = ir_registry.lookup("sutarti.dark.unsafe.ir")
    with pytest.raises(IRSafetyError) as exc:
        mapper.scena_ir_runtime.safety.enforce_ir_to_scena(
            ir_payload=dict(contract.ir_payload),
            scena_request={"scena_id": "sutarti.dark.unsafe.scena", "metadata": {"visibility": {"mode": "public", "exported": True}}},
        )

    assert exc.value.envelope.code == "E-SUT-IR-SCENA-SAFETY"


def test_dark_nondeterministic_scena_ir_transition_rejected() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.nondet.scena"))
    contract = ir_registry.load_from_memory(_ir_definition("sutarti.dark.nondet.ir", transition="default"))

    runtime = ScenaExecutionAdapter(registry=scena_registry).scena_ir_runtime
    with pytest.raises(ScenaExecutionError) as exc:
        runtime.validate_scena_to_ir(
            scena_contract=scena_registry.lookup("sutarti.dark.nondet.scena"),
            ir_contract=contract,
            ir_request={"ir_id": "sutarti.dark.nondet.ir", "metadata": {"visibility": {"mode": "public", "exported": True}}},
            scena_metadata={"visibility": {"mode": "public", "exported": True}},
            transition_metadata={"direction": "scena_to_ir"},
        )

    assert exc.value.envelope.code == "E-SUT-SCENA-IR-INVOKE"


def test_dark_tampered_scena_ir_envelope_rejected() -> None:
    runtime = ScenaExecutionAdapter(registry=ScenaRegistry()).scena_ir_runtime
    envelope = runtime.build_envelope(
        scena_id="sutarti.bootstrap.scena",
        ir_id="sutarti.bootstrap.ir",
        scena_metadata={"visibility": {"mode": "public", "exported": True}},
        ir_metadata={"visibility": {"mode": "public", "exported": True}},
        scena_transition_metadata={"direction": "scena_to_ir"},
        ir_transform_metadata={},
    )
    envelope["ir_id"] = "tampered"

    with pytest.raises(ScenaVerificationError) as exc:
        runtime.verification.verify_envelope(envelope)

    assert exc.value.envelope.code == "E-SUT-SCENA-IR-VERIFY"
