import json
from pathlib import Path

from cognition.behaviour.engine import BehaviourEngine
from cognition.cluster.model import ClusterDefinition
from cognition.consensus.engine import ConsensusEngine
from cognition.engine.contracts import ClusterModel, ExecutionContext, GovernanceContext, PersonaModel
from cognition.engine.orchestrator import CognitionOrchestrator
from cognition.epistemic_ops.engine import EpistemicOpsEngine
from cognition.hooks.runtime import HookRuntime
from cognition.io.validator import IOValidator
from cognition.memory.manager import MemoryManager
from cognition.metadata.engine import MetadataPropagationEngine
from cognition.persona.model import PersonaDefinition
from cognition.trace.engine import TraceEngine
from cognition.weights.engine import WeightCompositionEngine


ROOT = Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _to_persona_model(raw: dict) -> PersonaModel:
    if "persona_id" in raw and "cognition" in raw and "config" in raw:
        return PersonaDefinition.load_from_dict(raw)

    persona_id = str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-")
    version = str(raw.get("version", "1.0.0"))
    cognition = {
        "capabilities": raw.get("capabilities", {}),
        "provider_compatibility": raw.get("provider_compatibility", {}),
    }
    config = {
        "required_output_fields": ["persona_id", "prompt", "input_payload"],
    }
    adapted = {
        "persona_id": persona_id,
        "version": version,
        "cognition": cognition,
        "config": config,
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {
                "default": {
                    "user_intent": "analysis",
                }
            },
        },
        "hooks_config": {
            "before_reasoning": ["pre_persona"],
            "after_reasoning": ["post_persona"],
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "metadata": raw.get("metadata", {}),
    }
    return PersonaDefinition.load_from_dict(adapted)


def _to_cluster_model(raw: dict, persona_ids: list[str]) -> ClusterModel:
    if "cluster_id" in raw and "cognition" in raw and "config" in raw:
        return ClusterDefinition.load_from_dict(raw)

    cluster_id = str(raw.get("cluster_id") or raw.get("name", "default_cognition_cluster")).lower()
    adapted = {
        "cluster_id": cluster_id,
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {
            "mode": "smoke",
            "source": "fixture",
        },
        "config": {
            "output_type": "cluster_result",
        },
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "hooks_config": {
            "before_cluster": ["pre_cluster"],
            "after_cluster": ["post_cluster"],
        },
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
    }
    return ClusterDefinition.load_from_dict(adapted)


def test_cognition_engine_orchestrator_smoke() -> None:
    persona_paths = [
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
        ROOT / "tests" / "fixtures" / "execution" / "minimal_persona.json",
    ]
    persona_models = [_to_persona_model(_load_json(path)) for path in persona_paths]

    cluster_raw = _load_json(ROOT / "tests" / "fixtures" / "execution" / "minimal_cluster.json")
    cluster_model = _to_cluster_model(cluster_raw, [model.persona_id for model in persona_models])

    context = ExecutionContext(
        execution_id="smoke-execution-001",
        request_id="smoke-request-001",
        input_payload={"query": "Summarize operational risk posture"},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="smoke-seed-001",
        routing_metadata={"route": "smoke"},
    )

    hooks = HookRuntime()
    memory = MemoryManager()
    behaviour = BehaviourEngine()
    epistemic_ops = EpistemicOpsEngine()
    weights = WeightCompositionEngine()
    consensus = ConsensusEngine()
    metadata = MetadataPropagationEngine()
    validator = IOValidator()
    trace = TraceEngine()

    orchestrator = CognitionOrchestrator(
        hooks=hooks,
        memory=memory,
        behaviour=behaviour,
        epistemic_ops=epistemic_ops,
        weights=weights,
        consensus=consensus,
        metadata=metadata,
        validator=validator,
        trace=trace,
    )

    result = orchestrator.execute(cluster_model, persona_models, context)

    assert result.output_payload
    assert isinstance(result.output_type, str)
    assert result.trace_hash
    assert result.trace is not None
    assert result.trace.events
