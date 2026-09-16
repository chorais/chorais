from __future__ import annotations

from typing import Any, Sequence

from cognition.engine.contracts import ClusterModel, ExecutionContext
from cognition.simulation.metrics import distribution, mean, variance


def simulate_cluster_decision(
    cluster_model: ClusterModel,
    persona_scores: Sequence[dict[str, Any]],
    context: ExecutionContext,
) -> dict[str, Any]:
    ranked = sorted(
        persona_scores,
        key=lambda item: (
            -float(item.get("score", 0.0)),
            len(item.get("flags", [])),
            str(item.get("persona_id", "")),
        ),
    )

    winner = ranked[0]["persona_id"] if ranked else ""
    score_values = [float(item.get("score", 0.0)) for item in ranked]
    dissent_count = sum(1 for item in ranked if item.get("score", 0.0) < 0.5 or item.get("flags"))
    total = len(ranked)
    dissent_ratio = (dissent_count / total) if total else 0.0

    rationale = {
        "cluster_id": cluster_model.cluster_id,
        "risk_level": context.risk_level,
        "selection_policy": "highest_score_lowest_flag_count",
        "dissent_threshold": 0.5,
    }

    report = {
        "cluster_id": cluster_model.cluster_id,
        "ranked_personas": [
            {
                "persona_id": item.get("persona_id", ""),
                "score": float(item.get("score", 0.0)),
                "flags": list(item.get("flags", [])),
            }
            for item in ranked
        ],
        "evaluation_scores": {str(item.get("persona_id", "")): float(item.get("score", 0.0)) for item in ranked},
        "consensus_winner": winner,
        "selected_persona": winner,
        "dissent_ratio": dissent_ratio,
        "decision_rationale": rationale,
        "metrics": {
            "mean_score": mean(score_values),
            "score_variance": variance(score_values),
            "score_distribution": distribution(score_values),
        },
    }
    return report
