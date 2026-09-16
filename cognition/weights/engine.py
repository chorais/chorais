"""
Weight Composition Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Mapping, Sequence

from cognition.engine.contracts import (
    ClusterModel,
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import WeightCompositionError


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

        Args:
            model: PersonaModel being executed.
            context: ExecutionContext for this run.

        Returns:
            Mapping of weight_key -> effective weight.

        Raises:
            WeightCompositionError: If weight composition fails.
        """
        try:
            return self._compose_weights(model.weights, context)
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
            return self._compose_weights(model.weights, context)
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
    ) -> Mapping[str, float]:
        if raw_weights is None:
            return {}
        if not isinstance(raw_weights, Mapping):
            raise WeightCompositionError("weights must be a mapping")

        composed: dict[str, float] = {}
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
        return composed

    def _average_weight(self, weights: Mapping[str, float]) -> float:
        if not weights:
            return 1.0
        values = [float(v) for _, v in sorted(weights.items(), key=lambda item: item[0])]
        return sum(values) / len(values)
