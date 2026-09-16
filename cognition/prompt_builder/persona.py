"""
Persona Prompt Builder Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaModel,
)
from cognition.engine.exceptions import PromptBuildError


class PersonaPromptBuilder:
    """
    PersonaPromptBuilder constructs the structured prompt object for a persona.

    This builder does NOT integrate with any LLM provider.
    It returns a pure structured prompt dictionary as defined in the design docs.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def build(
        self,
        model: PersonaModel,
        context: ExecutionContext,
        effective_weights: Mapping[str, float],
        behaviour_state: Mapping[str, Any],
        memory_snapshot: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Build a structured prompt for a persona.

        Args:
            model: Loaded PersonaModel.
            context: ExecutionContext for this run.
            effective_weights: WeightCompositionEngine output.
            behaviour_state: BehaviourModeTriggerEngine output.
            memory_snapshot: EphemeralMemoryManager snapshot.

        Returns:
            A structured prompt dictionary.

        Raises:
            PromptBuildError: If prompt construction fails.
        """
        try:
            if not model.persona_id:
                raise PromptBuildError("persona_id is required")

            prompt = {
                "prompt_type": "persona",
                "system": {
                    "persona_id": model.persona_id,
                    "version": model.version,
                    "governance_profile": context.governance.profile_id,
                },
                "instructions": {
                    "user_intent": context.user_intent,
                    "risk_level": context.risk_level,
                    "cluster_type": context.cluster_type,
                },
                "input_payload": dict(context.input_payload),
                "weights": {str(k): float(v) for k, v in sorted(effective_weights.items(), key=lambda x: x[0])},
                "behaviour_state": self._canonicalize(behaviour_state),
                "memory_snapshot": self._canonicalize(memory_snapshot),
                "persona": {
                    "persona_id": model.persona_id,
                    "version": model.version,
                    "cognition": dict(model.cognition),
                    "config": dict(model.config),
                },
                "context": {
                    "execution_id": context.execution_id,
                    "request_id": context.request_id,
                    "input_payload": dict(context.input_payload),
                    "user_intent": context.user_intent,
                    "risk_level": context.risk_level,
                    "cluster_type": context.cluster_type,
                    "routing_metadata": dict(context.routing_metadata),
                },
                "cognition": {
                    "effective_weights": {str(k): float(v) for k, v in sorted(effective_weights.items(), key=lambda x: x[0])},
                    "behaviour_state": self._canonicalize(behaviour_state),
                    "memory_snapshot": self._canonicalize(memory_snapshot),
                    "governance": {
                        "profile_id": context.governance.profile_id,
                        "policy_version": context.governance.policy_version,
                    },
                },
            }
            return prompt
        except PromptBuildError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise PromptBuildError("Failed to build persona prompt") from exc

    def _canonicalize(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            return {str(k): self._canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
        if isinstance(value, list):
            return [self._canonicalize(v) for v in value]
        if isinstance(value, tuple):
            return [self._canonicalize(v) for v in value]
        return value
