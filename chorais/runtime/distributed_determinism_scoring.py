"""CEIT-2.7.0 Distributed determinism scoring.

Computes determinism confidence scores across distributed partitions.

Part of the CEIT-2.7.0 Distributed Substrate implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

import hashlib
import json


def _digest(value: Any) -> str:
    """Compute canonical digest of value."""
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class DeterminismScore:
    """Score representing determinism confidence across partitions."""
    
    confidence: float
    """Confidence score: 0.0 (no determinism) to 1.0 (perfect determinism)."""
    
    partition_count: int
    """Number of partitions scored."""
    
    unique_traces: int
    """Number of unique trace hashes."""
    
    drift_detected: bool
    """True if drift from expected hash detected."""
    
    max_drift_distance: float
    """Maximum distance of any partition from canonical hash."""
    
    determinism_evidence: dict[str, Any]
    """Evidence supporting the score."""


def compute_determinism_score(
    partition_traces: dict[str, list[Any]],
    expected_hash: str | None = None,
) -> DeterminismScore:
    """
    Compute determinism score across partitions.
    
    Perfect determinism (confidence=1.0) when all partitions produce
    identical traces. Degraded determinism for divergent traces.
    
    Args:
        partition_traces: Dict mapping partition_id to trace events
        expected_hash: Expected trace hash (optional)
    
    Returns:
        DeterminismScore
    """
    if not partition_traces:
        return DeterminismScore(
            confidence=0.0,
            partition_count=0,
            unique_traces=0,
            drift_detected=False,
            max_drift_distance=0.0,
            determinism_evidence={},
        )
    
    # Compute hash for each partition trace
    partition_hashes = {}
    for partition_id, events in partition_traces.items():
        # Canonicalize trace
        canonical_trace = [
            {
                "event_type": str(e.get("type", e.__class__.__name__) if isinstance(e, dict) else type(e).__name__),
                "content_hash": _digest(e),
            }
            for e in events
        ]
        trace_hash = _digest(canonical_trace)
        partition_hashes[partition_id] = trace_hash
    
    # Compute statistics
    unique_hashes = len(set(partition_hashes.values()))
    total_partitions = len(partition_traces)
    
    # Compute determinism confidence
    if unique_hashes == 1:
        # All traces identical
        base_confidence = 1.0
    elif unique_hashes == total_partitions:
        # All traces different (complete divergence)
        base_confidence = 0.0
    else:
        # Partial agreement
        base_confidence = (total_partitions - unique_hashes) / total_partitions
    
    # Check for drift from expected hash
    drift_detected = False
    max_drift_distance = 0.0
    
    if expected_hash:
        divergent_count = sum(
            1 for h in partition_hashes.values()
            if h != expected_hash
        )
        drift_detected = divergent_count > 0
        max_drift_distance = divergent_count / total_partitions
    
    # Adjust confidence based on drift
    final_confidence = base_confidence
    if drift_detected:
        final_confidence *= (1.0 - max_drift_distance * 0.5)
    
    return DeterminismScore(
        confidence=max(0.0, min(1.0, final_confidence)),
        partition_count=total_partitions,
        unique_traces=unique_hashes,
        drift_detected=drift_detected,
        max_drift_distance=max_drift_distance,
        determinism_evidence={
            "unique_trace_hashes": unique_hashes,
            "hash_distribution": {
                partition_id: partition_hashes[partition_id][:8]
                for partition_id in sorted(partition_hashes.keys(), key=str)
            },
            "canonical_hash": partition_hashes[sorted(partition_hashes.keys())[0]][:8]
            if partition_hashes else None,
        },
    )


def aggregate_determinism_scores(
    scores: dict[str, DeterminismScore],
) -> dict[str, Any]:
    """
    Aggregate determinism scores from all partitions.
    
    Args:
        scores: Dict mapping partition_id to DeterminismScore
    
    Returns:
        Aggregated score with summary statistics
    """
    if not scores:
        return {
            "aggregated_confidence": 0.0,
            "partition_count": 0,
            "all_scores": [],
        }
    
    # Compute weighted average
    score_list = list(scores.values())
    avg_confidence = sum(s.confidence for s in score_list) / len(score_list)
    
    # Count drifts
    drift_count = sum(1 for s in score_list if s.drift_detected)
    
    return {
        "aggregated_confidence": max(0.0, min(1.0, avg_confidence)),
        "partition_count": len(scores),
        "min_confidence": min(s.confidence for s in score_list),
        "max_confidence": max(s.confidence for s in score_list),
        "drift_detected_count": drift_count,
        "all_perfect": all(s.confidence == 1.0 for s in score_list),
        "score_distribution": {
            partition_id: s.confidence
            for partition_id in sorted(scores.keys(), key=str)
        },
    }


def compute_determinism_delta(
    current_score: DeterminismScore,
    previous_score: DeterminismScore | None,
) -> dict[str, Any]:
    """
    Compute changes in determinism between two measurements.
    
    Args:
        current_score: Current determinism score
        previous_score: Previous determinism score (optional)
    
    Returns:
        Delta information
    """
    if previous_score is None:
        return {
            "delta_confidence": current_score.confidence,
            "delta_unique_traces": current_score.unique_traces,
            "is_improvement": None,
        }
    
    confidence_delta = current_score.confidence - previous_score.confidence
    traces_delta = current_score.unique_traces - previous_score.unique_traces
    
    is_improvement = (
        confidence_delta > 0 or
        (confidence_delta == 0 and traces_delta <= 0)
    )
    
    return {
        "delta_confidence": confidence_delta,
        "previous_confidence": previous_score.confidence,
        "current_confidence": current_score.confidence,
        "delta_unique_traces": traces_delta,
        "previous_unique_traces": previous_score.unique_traces,
        "current_unique_traces": current_score.unique_traces,
        "is_improvement": is_improvement,
        "drift_changed": current_score.drift_detected != previous_score.drift_detected,
    }


def classify_determinism_level(score: float) -> str:
    """
    Classify determinism level based on confidence score.
    
    Args:
        score: Confidence score (0.0-1.0)
    
    Returns:
        Determinism level classification
    """
    if score >= 0.95:
        return "perfect"
    elif score >= 0.85:
        return "high"
    elif score >= 0.70:
        return "moderate"
    elif score >= 0.50:
        return "low"
    elif score > 0.0:
        return "degraded"
    else:
        return "none"
