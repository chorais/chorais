from __future__ import annotations

import json
from pathlib import Path

import pytest

from cognition.debugger.bridge import load_trace_for_debugging
from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.engine.runtime import CognitionEngineRuntime


pytestmark = pytest.mark.integration


ROOT = Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _adapt_persona(raw: dict) -> dict:
    persona_id = str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-")
    return {
        "persona_id": persona_id,
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"capabilities": raw.get("capabilities", {})},
        "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "metadata": raw.get("metadata", {}),
    }


def _adapt_cluster(raw: dict, persona_ids: list[str]) -> dict:
    return {
        "cluster_id": str(raw.get("cluster_id") or raw.get("name", "default_cognition_cluster")).lower(),
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"mode": "integration"},
        "config": {"output_type": "cluster_result"},
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
    }


def _context() -> ExecutionContext:
    return ExecutionContext(
        execution_id="integration-execution-001",
        request_id="integration-request-001",
        input_payload={"query": "Validate observability bridge"},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="integration-seed-001",
        routing_metadata={"route": "integration"},
    )


def test_cognition_trace_roundtrip_debugger_bridge(tmp_path: Path) -> None:
    runtime = CognitionEngineRuntime()

    persona_paths = [
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]
    personas = [runtime.load_persona(_adapt_persona(_load_json(path))) for path in persona_paths]

    cluster_raw = _load_json(ROOT / "tests" / "fixtures" / "execution" / "minimal_cluster.json")
    cluster = runtime.load_cluster(_adapt_cluster(cluster_raw, [persona.persona_id for persona in personas]))

    result = runtime.execute(cluster, personas, _context())

    trace_file = tmp_path / "trace.json"
    trace_payload = {
        "execution_id": result.trace.execution_id,
        "canonical_hash": result.trace.canonical_hash,
        "events": [
            {
                "event_index": event.event_index,
                "stage": event.stage,
                "subsystem": event.subsystem,
                "event_type": event.event_type,
                "payload": dict(event.payload),
            }
            for event in result.trace.events
        ],
    }
    trace_file.write_text(json.dumps(trace_payload, sort_keys=True, indent=2), encoding="utf-8")

    session = load_trace_for_debugging(str(trace_file))
    start_cursor = session.dispatch("debug.start")
    next_cursor = session.dispatch("debug.stepOver")

    assert start_cursor == 0
    assert isinstance(next_cursor, int)
    assert session.timeline
    assert session.evaluator_runtime_envelope["execution_id"] == result.trace.execution_id
