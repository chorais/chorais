"""
Behaviour Mode Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Mapping

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import BehaviourTriggerError


class BehaviourEngine:
    """
    BehaviourEngine evaluates persona behaviour modes, triggers, and
    state transitions before and after persona execution.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def evaluate_pre_execution_behaviour(
        self,
        model: PersonaModel,
        context: ExecutionContext,
    ) -> Mapping[str, any]:
        """
        Evaluate behaviour mode before persona execution.

        Args:
            model: PersonaModel being executed.
            context: ExecutionContext for this run.

        Returns:
            Behaviour state mapping.

        Raises:
            BehaviourTriggerError: If behaviour evaluation fails.
        """
        try:
            config = model.behaviour_config or {}
            if not isinstance(config, Mapping):
                raise BehaviourTriggerError("behaviour_config must be a mapping")

            active_modes = config.get("active_modes", [])
            if active_modes is None:
                active_modes = []
            if not isinstance(active_modes, list):
                raise BehaviourTriggerError("behaviour_config.active_modes must be a list")

            trigger_rules = config.get("triggers", {})
            if trigger_rules is None:
                trigger_rules = {}
            if not isinstance(trigger_rules, Mapping):
                raise BehaviourTriggerError("behaviour_config.triggers must be a mapping")

            state: dict[str, any] = {
                "active_modes": sorted(str(mode) for mode in active_modes),
                "triggered_modes": [],
                "intent": context.user_intent,
                "risk_level": context.risk_level,
            }

            for mode in state["active_modes"]:
                rule = trigger_rules.get(mode)
                if not isinstance(rule, Mapping):
                    continue
                expected_intent = rule.get("user_intent")
                expected_risk = rule.get("risk_level")
                matches_intent = expected_intent is None or expected_intent == context.user_intent
                matches_risk = expected_risk is None or expected_risk == context.risk_level
                if matches_intent and matches_risk:
                    state["triggered_modes"].append(mode)

            return state
        except BehaviourTriggerError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise BehaviourTriggerError("Failed pre-execution behaviour evaluation") from exc

    def evaluate_post_execution_behaviour(
        self,
        model: PersonaModel,
        result: PersonaExecutionResult,
        context: ExecutionContext,
    ) -> Mapping[str, any]:
        """
        Evaluate behaviour mode after persona execution.

        Args:
            model: PersonaModel being executed.
            result: PersonaExecutionResult from execution.
            context: ExecutionContext for this run.

        Returns:
            Updated behaviour state mapping.

        Raises:
            BehaviourTriggerError: If behaviour evaluation fails.
        """
        try:
            pre_state = self.evaluate_pre_execution_behaviour(model, context)
            output = result.output_payload
            if not isinstance(output, Mapping):
                raise BehaviourTriggerError("persona output_payload must be a mapping")

            post_state = dict(pre_state)
            post_state["confidence"] = result.confidence
            post_state["dissent"] = result.dissent
            post_state["output_keys"] = sorted(str(k) for k in output.keys())
            post_state["completed"] = True
            return post_state
        except BehaviourTriggerError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise BehaviourTriggerError("Failed post-execution behaviour evaluation") from exc
