from __future__ import annotations

from sutarti.ir import IRExecutionMapper, IRPersonaMapper, IRRegistry, IRScenaMapper


def _ir_definition() -> dict[str, object]:
    return {
        "ir_id": "sutarti.execution.ir.fastlane",
        "ir_version": "1.0.0",
        "ir_type": "mapping",
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "Fastlane IR.",
            "ir_tags": ["ir", "fastlane"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.fastlane", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.fastlane", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.fastlane", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.fastlane", "transition": "next", "target": "map.fastlane"},
            {"source": "map.fastlane", "transition": "next", "target": "end.fastlane"},
        ],
        "ir_payload": {"visibility": {"mode": "public", "exported": True}},
    }


def test_fastlane_minimal_ir_load_and_mappings() -> None:
    registry = IRRegistry()
    contract = registry.load_from_memory(_ir_definition())

    scena_projection = IRScenaMapper().map_contract(contract)
    persona_projection = IRPersonaMapper().map_request(contract)
    execution_projection = IRExecutionMapper().map_request(contract)

    assert contract.ir_hash
    assert scena_projection["scena_id"].startswith("sutarti.execution.ir.fastlane")
    assert persona_projection["persona_id"].startswith("sutarti.execution.ir.fastlane")
    assert execution_projection["ir_id"] == "sutarti.execution.ir.fastlane"
