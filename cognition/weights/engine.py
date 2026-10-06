"""
Weight Composition Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Any, Mapping, Sequence

from cognition.engine.contracts import (
    ClusterModel,
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import WeightCompositionError
from cognition.weights.dynamic_rules import (
    apply_rule_modifications,
    evaluate_dynamic_rules,
)


class WeightCompositionEngine:
    """
    WeightCompositionEngine merges persona and cluster weights,
    resolves effective weights, and normalises final weight maps.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def compose_persona_weights(
        self,
        model: PersonaModel,
        context: ExecutionContext,
    ) -> Mapping[str, float]:
        """
        Compute effective persona weights.

        M.5.4.D-2 (DP-C5-P1, G-1 Option A Engine-Composed): declared
        ``cognition.weights.dynamic_rules`` are evaluated by the engine and
        contribute additively to the effective-weight composition. Rule
        evaluation is fail-closed and deterministic; failures are absorbed
        into the evaluation trace and never alter base composition.

        Args:
            model: PersonaModel being executed.
            context: ExecutionContext for this run.

        Returns:
            Mapping of weight_key -> effective weight.

        Raises:
            WeightCompositionError: If weight composition fails.
        """
        try:
            effective, _ = self._compose_weights(
                model.weights, context, self._extract_dynamic_rules(model)
            )
            return effective
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise WeightCompositionError("Failed composing persona weights") from exc

    def compose_persona_weights_with_trace(
        self,
        model: PersonaModel,
        context: ExecutionContext,
    ) -> tuple[Mapping[str, float], Mapping[str, Any]]:
        """
        Compute effective persona weights together with the dynamic-rule
        evaluation trace (M.5.4.D-2, RG-4 explainability).

        One evaluation, two products: the effective weights and the
        JSON-able rule trace ({"declared", "executed", "skipped"}) consumed
        by the orchestrator prompt path for materialisation of realised
        rule state.

        Raises:
            WeightCompositionError: If weight composition fails.
        """
        try:
            return self._compose_weights(
                model.weights, context, self._extract_dynamic_rules(model)
            )
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise WeightCompositionError("Failed composing persona weights") from exc

    def compose_cluster_weights(
        self,
        model: ClusterModel,
        context: ExecutionContext,
    ) -> Mapping[str, float]:
        """
        Compute effective cluster weights.

        Args:
            model: ClusterModel being executed.
            context: ExecutionContext for this run.

        Returns:
            Mapping of weight_key -> effective weight.

        Raises:
            WeightCompositionError: If weight composition fails.
        """
        try:
            effective, _ = self._compose_weights(model.weights, context)
            return effective
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise WeightCompositionError("Failed composing cluster weights") from exc

    def apply_effective_weights_to_results(
        self,
        results: Sequence[PersonaExecutionResult],
        cluster_weights: Mapping[str, float],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        """
        Apply effective weights to persona execution results.

        Args:
            results: Sequence of PersonaExecutionResult.
            cluster_weights: Mapping of cluster-level weights.
            context: ExecutionContext for this run.

        Returns:
            Updated sequence of PersonaExecutionResult with effective weights applied.

        Raises:
            WeightCompositionError: If weight application fails.
        """
        try:
            cluster_scale = self._average_weight(cluster_weights)
            updated = []
            for result in results:
                persona_scale = self._average_weight(result.effective_weights or {})
                base_score = result.score
                if base_score is None:
                    base_score = float(result.confidence if result.confidence is not None else 0.5)
                weighted_score = float(base_score) * cluster_scale * persona_scale
                metadata = dict(result.metadata)
                cognition_meta = dict(metadata.get("cognition", {}))
                cognition_meta["weights"] = {
                    "cluster_scale": cluster_scale,
                    "persona_scale": persona_scale,
                    "applied_score": weighted_score,
                }
                metadata["cognition"] = cognition_meta
                updated.append(replace(result, score=weighted_score, metadata=metadata))
            return updated
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise WeightCompositionError("Failed applying effective weights") from exc

    def _compose_weights(
        self,
        raw_weights: Mapping[str, float] | None,
        context: ExecutionContext,
        dynamic_rules: Mapping[str, Any] | None = None,
    ) -> tuple[dict[str, float], dict[str, Any]]:
        """Compose weights and (optionally) evaluate declared dynamic rules.

        Returns ``(effective_weights, dynamic_rule_trace)``. Composition
        order is fixed: base weights, existing deterministic context biases,
        then declared dynamic rules (M.5.4.D-2). Clusters pass no rules
        (cluster surfaces are out of D-2 scope).
        """
        if raw_weights is None:
            composed: dict[str, float] = {}
        else:
            if not isinstance(raw_weights, Mapping):
                raise WeightCompositionError("weights must be a mapping")

            composed = {}
            for key, value in sorted(raw_weights.items(), key=lambda item: str(item[0])):
                try:
                    composed[str(key)] = float(value)
                except (TypeError, ValueError) as exc:
                    raise WeightCompositionError(f"Invalid numeric weight for key '{key}'") from exc

        # Deterministic dynamic adjustments ordered as: user_intent, cluster_type, risk_level.
        if context.user_intent:
            composed.setdefault("intent_bias", 0.0)
            composed["intent_bias"] += 0.1
        if context.cluster_type:
            composed.setdefault("cluster_bias", 0.0)
            composed["cluster_bias"] += 0.1
        if context.risk_level:
            composed.setdefault("risk_bias", 0.0)
            composed["risk_bias"] += 0.1

        # M.5.4.D-2: declared dynamic rules are engine-evaluated (G-1 Option
        # A). Fail-closed evaluation never raises; application preserves the
        # pre-rule composed weights on unexpected failure.
        modifications, rule_trace = evaluate_dynamic_rules(dynamic_rules, context)
        composed = apply_rule_modifications(composed, modifications, rule_trace)
        return composed, rule_trace

    @staticmethod
    def _extract_dynamic_rules(model: PersonaModel) -> Mapping[str, Any] | None:
        """Extract the declared dynamic rules from the persona cognition.

        The declared rules are carried verbatim in
        ``model.cognition["weights"]["dynamic_rules"]``; ``model.weights``
        remains the flat base-weight map. A present-but-malformed value is
        returned as-is — the evaluator records it as a fail-closed skip.
        """
        cognition = getattr(model, "cognition", None)
        if not isinstance(cognition, Mapping):
            return None
        weights = cognition.get("weights")
        if not isinstance(weights, Mapping):
            return None
        rules = weights.get("dynamic_rules")
        if rules is None:
            return None
        return rules

    def _average_weight(self, weights: Mapping[str, float]) -> float:
        if not weights:
            return 1.0
        values = [float(v) for _, v in sorted(weights.items(), key=lambda item: item[0])]
        return sum(values) / len(values)
