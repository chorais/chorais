import json
from pathlib import Path

from cognition.behaviour.engine import BehaviourEngine
from cognition.cluster.model import ClusterDefinition
from cognition.consensus.engine import ConsensusEngine
from cognition.engine.contracts import (
    ExecutionContext,
    GovernanceContext,
    PersonaExecutionResult,
)
from cognition.memory.manager import MemoryManager
from cognition.metadata.engine import MetadataPropagationEngine
from cognition.persona.model import PersonaDefinition
from cognition.prompt_builder.cluster import ClusterPromptBuilder
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.weights.engine import WeightCompositionEngine


ROOT = Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_personas() -> list:
    sources = [
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]
    personas = []
    for source in sources:
        raw = _load_json(source)
        personas.append(
            PersonaDefinition.load_from_dict(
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
                    "memory_spec": {"scope": "node", "retention": "ephemeral", "fields": ["session"]},
                }
            )
        )
    return personas


def _load_cluster(persona_ids: list[str]):
    raw = _load_json(ROOT / "tests" / "fixtures" / "execution" / "minimal_cluster.json")
    return ClusterDefinition.load_from_dict(
        {
            "cluster_id": str(raw.get("name", "default_cognition_cluster")).lower(),
            "version": str(raw.get("version", "1.0.0")),
            "cognition": {"mode": "integration"},
            "config": {"output_type": "cluster_result"},
            "persona_ids": persona_ids,
            "weights": {"base": 1.0},
        }
    )


def test_persona_and_cluster_prompt_integration() -> None:
    personas = _load_personas()
    cluster = _load_cluster([persona.persona_id for persona in personas])

    context = ExecutionContext(
        execution_id="integration-exec-001",
        request_id="integration-request-001",
        input_payload={"query": "Assess tradeoffs"},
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

    behaviour_engine = BehaviourEngine()
    weight_engine = WeightCompositionEngine()
    memory_manager = MemoryManager()
    persona_builder = PersonaPromptBuilder()

    prompts = []
    persona_results = []
    for persona in personas:
        behaviour_state = behaviour_engine.evaluate_pre_execution_behaviour(persona, context)
        effective_weights = weight_engine.compose_persona_weights(persona, context)
        memory_snapshot = memory_manager.allocate_persona_scope(
            context.execution_id,
            persona.persona_id,
            persona.memory_spec or {},
        )
        prompt = persona_builder.build(
            model=persona,
            context=context,
            effective_weights=effective_weights,
            behaviour_state=behaviour_state,
            memory_snapshot=memory_snapshot,
        )
        prompts.append(prompt)
        persona_results.append(
            PersonaExecutionResult(
                persona_id=persona.persona_id,
                output_payload={"answer": f"response-{persona.persona_id}"},
                metadata={"prompt": prompt},
                confidence=0.7,
                dissent=False,
                trace_event_ids=[f"evt-{persona.persona_id}"],
                behaviour_state=behaviour_state,
                effective_weights=effective_weights,
                score=0.7,
            )
        )

    for prompt in prompts:
        assert "persona" in prompt
        assert "context" in prompt
        assert "cognition" in prompt
        assert "memory_snapshot" in prompt
        assert "behaviour_state" in prompt
        assert "weights" in prompt

    metadata_engine = MetadataPropagationEngine()
    consensus_engine = ConsensusEngine()
    propagated = metadata_engine.aggregate_cluster_metadata(persona_results, context)
    consensus = consensus_engine.aggregate(
        persona_results,
        {persona.persona_id: persona for persona in personas},
        context,
    )
    propagated["consensus"] = {
        "ranked_persona_ids": list(consensus.ranked_persona_ids),
        "selected_persona_id": consensus.selected_persona_id,
    }

    cluster_prompt = ClusterPromptBuilder().build(
        model=cluster,
        context=context,
        candidates=persona_results,
        propagated_metadata=propagated,
    )

    assert "candidates" in cluster_prompt
    assert "propagated_metadata" in cluster_prompt
    assert "consensus" in cluster_prompt["propagated_metadata"]
    assert "persona_metadata" in cluster_prompt["propagated_metadata"]
