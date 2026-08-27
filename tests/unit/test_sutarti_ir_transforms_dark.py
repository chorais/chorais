from __future__ import annotations

import pytest

from sutarti.ir import IRContractError, IRMappingError, IRRegistry


def _base_definition() -> dict[str, object]:
    return {
        "ir_id": "sutarti.ir.transforms.dark",
        "ir_version": "1.0.0",
        "ir_type": "mapping",
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "IR transforms dark contract.",
            "ir_tags": ["dark"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {}},
            {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.dark", "transition": "next", "target": "map.dark"},
            {"source": "map.dark", "transition": "next", "target": "end.dark"},
        ],
        "ir_payload": {"visibility": {"mode": "public", "exported": True}},
    }


def test_dark_semantic_transform_rejects_missing_persona_id() -> None:
    definition = _base_definition()
    definition["ir_type"] = "persona-call"

    with pytest.raises(IRMappingError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-TRANSFORM-SEMANTIC"


def test_dark_structural_transform_rejects_self_loop() -> None:
    definition = _base_definition()
    definition["ir_edges"] = [
        {"source": "start.dark", "transition": "next", "target": "start.dark"},
        {"source": "start.dark", "transition": "after", "target": "end.dark"},
    ]

    with pytest.raises(IRMappingError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-TRANSFORM-STRUCT"


def test_dark_normalization_rejects_malformed_nodes_shape() -> None:
    definition = _base_definition()
    definition["ir_nodes"] = {"node_id": "bad"}

    with pytest.raises(IRContractError) as exc:
        IRRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-IR-TRANSFORM"
