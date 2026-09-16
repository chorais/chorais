from __future__ import annotations

from typing import Any, Mapping, Sequence

from cognition.engine.contracts import ExecutionContext, PersonaModel
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.provider.base import LLMClient
from cognition.simulation.evaluator import evaluate_output


def _build_prompt(
    persona_model: PersonaModel,
    context: ExecutionContext,
    behaviour_engine: Any,
    weight_engine: Any,
    memory_manager: Any,
) -> Mapping[str, Any]:
    behaviour_state = behaviour_engine.evaluate_pre_execution_behaviour(persona_model, context)
    effective_weights = weight_engine.compose_persona_weights(persona_model, context)
    memory_snapshot = memory_manager.allocate_persona_scope(
        context.execution_id,
        persona_model.persona_id,
        persona_model.memory_spec or {},
    )
    return PersonaPromptBuilder().build(
        model=persona_model,
        context=context,
        effective_weights=effective_weights,
        behaviour_state=behaviour_state,
        memory_snapshot=memory_snapshot,
    )


def score_persona(
    persona_model: PersonaModel,
    context: ExecutionContext,
    provider: LLMClient,
    behaviour_engine: Any,
    weight_engine: Any,
    memory_manager: Any,
) -> dict[str, Any]:
    prompt = _build_prompt(persona_model, context, behaviour_engine, weight_engine, memory_manager)
    raw_output = provider.generate(prompt)
    output_payload = {
        "persona_id": persona_model.persona_id,
        "output": raw_output,
        "prompt_type": prompt.get("prompt_type", "persona"),
    }
    evaluation = evaluate_output(persona_model, output_payload, context)
    return {
        "persona_id": persona_model.persona_id,
        "score": evaluation["score"],
        "flags": list(evaluation["flags"]),
        "evaluation_metadata": dict(evaluation["metadata"]),
        "raw_output": raw_output,
        "output_payload": output_payload,
    }


def score_personas_batch(
    persona_models: Sequence[PersonaModel],
    context: ExecutionContext,
    provider: LLMClient,
    behaviour_engine: Any,
    weight_engine: Any,
    memory_manager: Any,
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for model in sorted(persona_models, key=lambda item: item.persona_id):
        results.append(
            score_persona(
                persona_model=model,
                context=context,
                provider=provider,
                behaviour_engine=behaviour_engine,
                weight_engine=weight_engine,
                memory_manager=memory_manager,
            )
        )
    return results
