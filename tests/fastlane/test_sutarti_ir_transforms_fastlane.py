from __future__ import annotations

from sutarti.ir import IRExecutionMapper, IRSchema, IRTransformRuntime


def _definition() -> dict[str, object]:
    return {
        "ir_id": "sutarti.ir.transforms.fastlane",
        "ir_version": "1.0.0",
        "ir_type": "mapping",
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "IR transforms fastlane.",
            "ir_tags": ["fastlane", "fastlane"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.fast", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.fast", "node_type": "mapping", "node_metadata": {}},
            {"node_id": "end.fast", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.fast", "transition": "next", "target": "map.fast"},
            {"source": "map.fast", "transition": "next", "target": "end.fast"},
        ],
        "ir_payload": {
            "constants": [{"key": "alpha", "value": 1}],
            "visibility": {"mode": "public", "exported": True},
        },
    }


def test_fastlane_transform_runtime_idempotent_and_mapper_ready() -> None:
    runtime = IRTransformRuntime()
    contract = IRSchema.from_definition(_definition())

    transformed_once, report_once = runtime.apply_to_contract(contract)
    transformed_twice, report_twice = runtime.apply_to_contract(transformed_once)

    mapped = IRExecutionMapper(transformer=runtime).map_request(transformed_twice)

    assert transformed_once.ir_hash == transformed_twice.ir_hash
    assert report_twice.before_hash == report_twice.after_hash
    assert report_once.after_hash == transformed_once.ir_hash
    assert mapped["ir_transform"]["after_hash"] == mapped["ir_hash"]
