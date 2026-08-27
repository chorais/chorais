from __future__ import annotations

from dataclasses import dataclass

from sutarti.engine.runtime.engine import SutartiEngine


@dataclass(slots=True)
class _FakePersonaResult:
    execution_id: str = "chorais-exec-1"


class _FakeChoraisExecutionEngine:
    def __init__(self) -> None:
        self.called = False

    def execute_persona(self, persona_ir, input_data):  # noqa: ANN001
        self.called = True
        return {"execution_id": "chorais-exec-1", "persona": getattr(persona_ir, "name", "")}


def test_engine_delegates_local_persona_execution_to_chorais() -> None:
    engine = SutartiEngine()
    engine.state.chorais_execution_engine = _FakeChoraisExecutionEngine()

    delegated = engine._delegate_local_execution_to_chorais(
        {"persona_id": "demo.persona", "steps": [{"step_id": "a"}]},
        logical_time=3,
        requester_instance="sut-local",
        cluster_context=None,
        ir_contract=None,
        ir_execution_request=None,
    )

    assert delegated is not None
    assert delegated["delegation"]["local_execution"] == "chorais"
    assert delegated["chorais_result"]["execution_id"] == "chorais-exec-1"
