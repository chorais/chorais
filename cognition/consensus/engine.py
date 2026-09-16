"""
Consensus Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

from typing import Mapping, Sequence

from cognition.engine.contracts import (
    ConsensusResult,
    ExecutionContext,
    PersonaExecutionResult,
    PersonaModel,
)
from cognition.engine.exceptions import ConsensusComputationError


class ConsensusEngine:
    """
    ConsensusEngine aggregates persona execution results into a ranked consensus.

    MVP rules:
        - Only persona-level consensus is implemented.
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def aggregate(
        self,
        results: Sequence[PersonaExecutionResult],
        models: Mapping[str, PersonaModel],
        context: ExecutionContext,
    ) -> ConsensusResult:
        """
        Aggregate persona execution results into a consensus ranking.

        Args:
            results: PersonaExecutionResult list.
            models: Mapping of persona_id -> PersonaModel.
            context: ExecutionContext for this run.

        Returns:
            ConsensusResult: Ranked consensus output.

        Raises:
            ConsensusComputationError: If consensus computation fails.
        """
        try:
            if not results:
                raise ConsensusComputationError("No persona results to aggregate")

            scores: dict[str, float] = {}
            ranked_candidates = []
            dissent_count = 0

            for result in results:
                if result.persona_id not in models:
                    raise ConsensusComputationError(f"Unknown persona_id in results: {result.persona_id}")
                score = result.score
                if score is None:
                    score = float(result.confidence if result.confidence is not None else 0.0)
                scores[result.persona_id] = float(score)
                if bool(result.dissent):
                    dissent_count += 1

                ranked_candidates.append(
                    {
                        "persona_id": result.persona_id,
                        "score": float(score),
                        "confidence": result.confidence,
                        "dissent": bool(result.dissent),
                    }
                )

            ranked_candidates.sort(
                key=lambda c: (
                    -float(c["score"]),
                    bool(c["dissent"]),
                    str(c["persona_id"]),
                )
            )

            ranked_persona_ids = [str(candidate["persona_id"]) for candidate in ranked_candidates]
            total = len(results)
            dissent_ratio = (dissent_count / total) if total else 0.0

            veto_triggered = dissent_ratio > 0.66
            selected_persona_id = None if veto_triggered or not ranked_persona_ids else ranked_persona_ids[0]

            return ConsensusResult(
                ranked_persona_ids=ranked_persona_ids,
                ranked_candidates=ranked_candidates,
                veto_triggered=veto_triggered,
                dissent_ratio=dissent_ratio,
                aggregation_mode="weighted_persona",
                rationale={
                    "risk_level": context.risk_level,
                    "total_candidates": total,
                    "dissent_count": dissent_count,
                },
                scores=scores,
                selected_persona_id=selected_persona_id,
                metadata={"request_id": context.request_id},
            )
        except ConsensusComputationError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise ConsensusComputationError("Failed to compute consensus") from exc
