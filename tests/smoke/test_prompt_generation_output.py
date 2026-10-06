import json
from pathlib import Path

from cognition.behaviour.engine import BehaviourEngine
from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.memory.manager import MemoryManager
from cognition.persona.model import PersonaDefinition
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.weights.engine import WeightCompositionEngine


ROOT = Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_persona_model():
    raw = _load_json(ROOT / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json")
    return PersonaDefinition.load_from_dict(
        {
            "persona_id": raw["persona_id"],
            "version": raw["version"],
            "cognition": {"capabilities": raw.get("capabilities", {})},
            "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
            "weights": {"base": 1.0},
            "behaviour_config": {
                "active_modes": ["default"],
                "triggers": {"default": {"user_intent": "analysis"}},
            },
            "memory_spec": {"scope": "node", "retention": "ephemeral", "fields": ["working_set"]},
        }
    )


def test_persona_prompt_generation_output(capsys) -> None:
    persona = _load_persona_model()
    context = ExecutionContext(
        execution_id="prompt-exec-001",
        request_id="prompt-req-001",
        input_payload={"query": "Produce an evidence-based recommendation"},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="prompt-seed-001",
        routing_metadata={"route": "prompt"},
    )

    behaviour_state = BehaviourEngine().evaluate_pre_execution_behaviour(persona, context)
    effective_weights = WeightCompositionEngine().compose_persona_weights(persona, context)
    memory_snapshot = MemoryManager().allocate_persona_scope(
        context.execution_id,
        persona.persona_id,
        persona.memory_spec or {},
    )

    prompt = PersonaPromptBuilder().build(
        model=persona,
        context=context,
        effective_weights=effective_weights,
        behaviour_state=behaviour_state,
        memory_snapshot=memory_snapshot,
    )

    print(json.dumps(prompt, indent=2, sort_keys=True))
    captured = capsys.readouterr()
    assert captured.out

    assert isinstance(prompt, dict)
    assert "system" in prompt
    assert "instructions" in prompt
    assert "input_payload" in prompt
    assert "weights" in prompt
    assert "behaviour_state" in prompt
    assert "memory_snapshot" in prompt

    allowed_keys = {
        "prompt_type",
        # Canonical task-input key (S6 query-lineage repair, DR-S6-1/2:
        # producer emits context.user_intent as the renderer's query source).
        "query",
        "system",
        "instructions",
        "input_payload",
        "weights",
        "behaviour_state",
        "memory_snapshot",
        "persona",
        "context",
        "cognition",
        # M.5.4.A-2 (authorised): builder-derived expression contract from
        # the persona's declared io_schema surfaces; advisory conformance
        # framing only (ruling C-2). Value is None when no io surfaces
        # are declared.
        "io_contract",
    }
    assert set(prompt.keys()).issubset(allowed_keys)
