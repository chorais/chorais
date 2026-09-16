"""
Metadata Propagation Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Sequence

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaExecutionResult,
)
from cognition.engine.exceptions import MetadataPropagationError


class MetadataPropagationEngine:
    """
    MetadataPropagationEngine merges and propagates metadata across
    persona results and into the cluster-level execution.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def propagate_persona_metadata(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        """
        Propagate metadata across persona execution results.

        Args:
            results: Sequence of PersonaExecutionResult.
            context: ExecutionContext for this run.

        Returns:
            Updated sequence of PersonaExecutionResult.

        Raises:
            MetadataPropagationError: If metadata propagation fails.
        """
        try:
            persona_ids = sorted(result.persona_id for result in results)
            updated = []
            for result in results:
                metadata = dict(result.metadata)
                propagated = {
                    "execution_id": context.execution_id,
                    "request_id": context.request_id,
                    "persona_count": len(results),
                    "peer_persona_ids": persona_ids,
                }
                metadata["propagated"] = propagated
                updated.append(replace(result, metadata=metadata, propagated_metadata=propagated))
            return updated
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise MetadataPropagationError("Failed to propagate persona metadata") from exc

    def aggregate_cluster_metadata(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> dict:
        """
        Aggregate metadata for cluster-level execution.

        Args:
            results: Sequence of PersonaExecutionResult.
            context: ExecutionContext for this run.

        Returns:
            Aggregated metadata dictionary.

        Raises:
            MetadataPropagationError: If metadata aggregation fails.
        """
        try:
            scores = [
                (result.persona_id, float(result.score if result.score is not None else 0.0))
                for result in results
            ]
            scores.sort(key=lambda item: (-item[1], item[0]))

            dissent_count = sum(1 for result in results if bool(result.dissent))
            return {
                "execution_id": context.execution_id,
                "request_id": context.request_id,
                "persona_count": len(results),
                "scores": {persona_id: score for persona_id, score in scores},
                "dissent_ratio": (dissent_count / len(results)) if results else 0.0,
                "persona_metadata": {
                    result.persona_id: dict(result.metadata)
                    for result in sorted(results, key=lambda item: item.persona_id)
                },
            }
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise MetadataPropagationError("Failed to aggregate cluster metadata") from exc
