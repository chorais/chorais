"""
Epistemic Operations Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from dataclasses import replace
from typing import Mapping, Sequence

from cognition.engine.contracts import (
    ExecutionContext,
    PersonaExecutionResult,
)
from cognition.engine.exceptions import EpistemicOperationViolation


class EpistemicOpsEngine:
    """
    EpistemicOpsEngine applies epistemic scoring, truth maintenance,
    and uncertainty propagation to persona execution results.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def compute_epistemic_scores(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Mapping[str, float]:
        """
        Compute epistemic scores for each persona result.

        Args:
            results: Sequence of PersonaExecutionResult.
            context: ExecutionContext for this run.

        Returns:
            Mapping of persona_id -> epistemic score.

        Raises:
            EpistemicOperationViolation: If epistemic scoring fails.
        """
        try:
            scores: dict[str, float] = {}
            for result in sorted(results, key=lambda r: r.persona_id):
                confidence = result.confidence if result.confidence is not None else 0.5
                confidence = max(0.0, min(1.0, float(confidence)))
                meta = result.metadata if isinstance(result.metadata, Mapping) else {}
                epistemic_meta = meta.get("epistemic", {}) if isinstance(meta, Mapping) else {}
                uncertainty = 1.0 - confidence
                if isinstance(epistemic_meta, Mapping) and "uncertainty" in epistemic_meta:
                    try:
                        uncertainty = float(epistemic_meta["uncertainty"])
                    except (TypeError, ValueError):
                        pass
                uncertainty = max(0.0, min(1.0, uncertainty))

                truth_factor = 1.0
                if isinstance(epistemic_meta, Mapping) and epistemic_meta.get("contradiction") is True:
                    truth_factor = 0.5
                score = max(0.0, min(1.0, confidence * (1.0 - uncertainty) * truth_factor))
                scores[result.persona_id] = score
            return scores
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise EpistemicOperationViolation("Failed to compute epistemic scores") from exc

    def propagate_uncertainty(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        """
        Propagate uncertainty across persona results.

        Args:
            results: Sequence of PersonaExecutionResult.
            context: ExecutionContext for this run.

        Returns:
            Updated sequence of PersonaExecutionResult with uncertainty metadata.

        Raises:
            EpistemicOperationViolation: If uncertainty propagation fails.
        """
        try:
            if not results:
                return []

            confidences = [
                float(r.confidence if r.confidence is not None else 0.5)
                for r in results
            ]
            avg_conf = sum(confidences) / len(confidences)
            shared_uncertainty = max(0.0, min(1.0, 1.0 - avg_conf))

            updated = []
            for result in results:
                metadata = dict(result.metadata)
                epistemic = dict(metadata.get("epistemic", {}))
                epistemic["uncertainty"] = shared_uncertainty
                metadata["epistemic"] = epistemic
                updated.append(replace(result, metadata=metadata))
            return updated
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise EpistemicOperationViolation("Failed to propagate uncertainty") from exc

    def apply_truth_maintenance(
        self,
        results: Sequence[PersonaExecutionResult],
        context: ExecutionContext,
    ) -> Sequence[PersonaExecutionResult]:
        """
        Apply truth maintenance rules to persona results.

        Args:
            results: Sequence of PersonaExecutionResult.
            context: ExecutionContext for this run.

        Returns:
            Updated sequence of PersonaExecutionResult.

        Raises:
            EpistemicOperationViolation: If truth maintenance fails.
        """
        try:
            updated = []
            for result in results:
                metadata = dict(result.metadata)
                epistemic = dict(metadata.get("epistemic", {}))
                payload = result.output_payload if isinstance(result.output_payload, Mapping) else {}

                contradiction = bool(payload.get("contradiction", False))
                epistemic["truth_maintained"] = not contradiction
                epistemic["contradiction"] = contradiction
                metadata["epistemic"] = epistemic
                updated.append(replace(result, metadata=metadata))
            return updated
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise EpistemicOperationViolation("Failed truth maintenance") from exc
