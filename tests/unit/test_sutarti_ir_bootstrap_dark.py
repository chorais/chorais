from __future__ import annotations

import pytest

from sutarti.ir import IRContractError, IRRegistry, IRSafetyError, IRSafetyEnforcer
from sutarti.ir.mapping_execution import IRExecutionMapper
from sutarti.ir.schema import IRSchema


def _ir_definition() -> dict[str, object]:
    return {
        "ir_id": "sutarti.execution.ir.dark",
        "ir_version": "1.0.0",
        "ir_type": "mapping",
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "Dark IR bootstrap definition.",
            "ir_tags": ["ir", "dark"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.dark", "transition": "next", "target": "map.dark"},
            {"source": "map.dark", "transition": "next", "target": "end.dark"},
        ],
        "ir_payload": {"visibility": {"mode": "public", "exported": True}},
    }


def test_dark_invalid_ir_schema_rejected() -> None:
    with pytest.raises(IRContractError) as exc:
        IRSchema.from_definition(
            {
                "ir_id": "bad",
                "ir_version": "1.0.0",
                "ir_type": "mapping",
                "ir_visibility": "public",
                "ir_metadata": {
                    "ir_description": "bad",
                    "ir_tags": ["ir"],
                    "ir_capabilities": ["execute"],
                    "ir_constraints": ["deterministic_only"],
                    "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
                },
                "ir_nodes": [],
                "ir_edges": [],
                "ir_payload": {},
            }
        )

    assert exc.value.envelope.code == "E-SUT-IR-SCHEMA"


def test_dark_invalid_ir_transition_rejected() -> None:
    definition = _ir_definition()
    definition["ir_edges"] = [
        {"source": "start.dark", "transition": "next", "target": "map.dark"},
        {"source": "map.dark", "transition": "next", "target": "missing.dark"},
    ]

    with pytest.raises(IRContractError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-SCHEMA"


def test_dark_invalid_ir_node_rejected() -> None:
    definition = _ir_definition()
    definition["ir_nodes"] = [
        {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
        {"node_id": "uuid.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "bad"}}},
        {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
    ]

    with pytest.raises(IRContractError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-SCHEMA"


def test_dark_unsafe_ir_operation_rejected() -> None:
    definition = _ir_definition()
    definition["ir_visibility"] = "private"

    with pytest.raises(IRSafetyError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-SAFETY-VISIBILITY"


def test_dark_tampered_ir_hash_rejected() -> None:
    with pytest.raises(IRContractError) as exc:
        IRSchema.from_definition({**_ir_definition(), "ir_hash": "tampered"})

    assert exc.value.envelope.code == "E-SUT-IR-HASH"


def test_dark_invalid_ir_execution_request_rejected() -> None:
    definition = _ir_definition()
    definition["ir_type"] = "persona-call"
    definition["ir_payload"] = {"persona_id": "sutarti.bootstrap", "visibility": {"mode": "public", "exported": True}}
    contract = IRRegistry().load_from_memory(definition)

    with pytest.raises(IRSafetyError) as exc:
        IRSafetyEnforcer().enforce_execution_request(
            contract,
            {"ir_id": contract.ir_id, "ir_version": contract.ir_version, "metadata": {"visibility": {"mode": "public", "exported": True}}},
        )

    assert exc.value.envelope.code == "E-SUT-IR-SAFETY-PERSONA"
