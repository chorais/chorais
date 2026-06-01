from __future__ import annotations

from sutarti.engine.runtime import SutartiEngine
from sutarti.persona import PersonaMemoryAdapter
from sutarti.persona.memory_errors import PersonaMemoryOperationError


def _memory_entry(*, topic: str, logical_time: int, memory_hash: str | None = None) -> dict[str, object]:
    definition: dict[str, object] = {
        "memory_id": "mem.bootstrap.alpha",
        "persona_id": "sutarti.bootstrap",
        "memory_type": "short_term",
        "memory_visibility": "shared",
        "memory_payload": {"topic": topic},
        "logical_time": logical_time,
    }
    if memory_hash is not None:
        definition["memory_hash"] = memory_hash
    return definition


def _steps() -> list[dict[str, object]]:
    return [{"step_id": "step.persona.memory", "step_version": "1.0.0", "depends_on": []}]


def test_golden_deterministic_persona_memory_engine_execution() -> None:
    left_engine = SutartiEngine()
    right_engine = SutartiEngine()
    left_engine.bootstrap()
    right_engine.bootstrap()

    payload = {
        "steps": _steps(),
        "persona_id": "sutarti.bootstrap",
        "persona_metadata": {"visibility": {"mode": "public", "exported": True}},
        "persona_memory_operations": [
            {"operation": "write", "phase": "before", "entry": _memory_entry(topic="alpha", logical_time=2)},
            {"operation": "update", "phase": "after", "entry": _memory_entry(topic="beta", logical_time=3)},
        ],
    }

    left = left_engine.route("execution_to_substrate", payload, logical_time=5, source_instance="instance-a")
    right = right_engine.route("execution_to_substrate", payload, logical_time=5, source_instance="instance-a")

    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert left["persona_memory_state"] == right["persona_memory_state"]
    assert left["persona_memory_state"][0]["memory_payload"]["topic"] == "beta"
    assert left["envelope"]["input_metadata"]["persona_memory_state"] == left["persona_memory_state"]
    assert any(event["message"] == "persona_memory_write executed" for event in left_engine.telemetry.logger.events)
    assert any(event["message"] == "persona_memory_update executed" for event in left_engine.telemetry.logger.events)


def test_golden_deterministic_persona_memory_adapter_state() -> None:
    left = PersonaMemoryAdapter()
    right = PersonaMemoryAdapter()

    left.write(_memory_entry(topic="alpha", logical_time=1))
    right.write(_memory_entry(topic="alpha", logical_time=1))

    assert left.memory_state("sutarti.bootstrap") == right.memory_state("sutarti.bootstrap")
    assert left.read("mem.bootstrap.alpha").memory_hash == right.read("mem.bootstrap.alpha").memory_hash


def test_golden_deterministic_persona_memory_failure_envelopes() -> None:
    adapter = PersonaMemoryAdapter()

    try:
        adapter.delete("missing.memory")
    except PersonaMemoryOperationError as first:
        left = first.envelope.to_dict()
    try:
        adapter.delete("missing.memory")
    except PersonaMemoryOperationError as second:
        right = second.envelope.to_dict()

    assert left == right
