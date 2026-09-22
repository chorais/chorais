from __future__ import annotations

from dataclasses import replace

from chord.ir.types import ConcurrencyDeterminismIR
from chorais.runtime.replay_contract import (
    CONFIDENCE_MODEL_VERSION,
    CanonConfidenceDegradation,
    CanonConfidenceFactor,
    CanonConfidenceScore,
    IdentityChain,
    ProvenanceBundle,
    ReplayEquivalenceReport,
    ReplayMismatchDomain,
    ReplayResult,
)


CONFIDENCE_DELTA_REVIEW_THRESHOLD = 0.05
CONFIDENCE_DELTA_REJECT_THRESHOLD = 0.10

# Canon confidence factor weights (must sum to 1.0)
FACTOR_WEIGHTS: dict[str, float] = {
    "provenance_completeness": 0.25,
    "replay_equivalence": 0.25,
    "determinism_guarantees": 0.20,
    "identity_continuity": 0.15,
    "governance_adherence": 0.15,
}

# Domain mismatch severity used for equivalence degradation.
MISMATCH_SEVERITY: dict[ReplayMismatchDomain, float] = {
    ReplayMismatchDomain.GOVERNANCE_DECISION: 1.0,
    ReplayMismatchDomain.IDENTITY_CHAIN: 0.9,
    ReplayMismatchDomain.OPERATIONAL_SEQUENCE: 0.7,
    ReplayMismatchDomain.PROVIDER_SELECTION: 0.8,
    ReplayMismatchDomain.CONCURRENCY_DRIFT: 1.0,
    ReplayMismatchDomain.AUDIT: 0.9,
    ReplayMismatchDomain.TRACE: 0.8,
    ReplayMismatchDomain.OUTCOME: 1.0,
}


def compute_concurrency_determinism_score(
    *,
    unique_hashes: int,
    total_runs: int,
    expected_unique_hashes: int = 1,
    violations: list[str] | None = None,
) -> ConcurrencyDeterminismIR:
    """Compute a deterministic concurrency determinism score (SC-1…SC-3, SC-6, SC-7).

    Pure function of the concurrency run results; performs no wall-clock, network,
    or random access (SC-7).

    - SC-1: score is a pure function of ``unique_hashes`` and ``total_runs``.
    - SC-2: if all concurrent runs produce identical hashes, score is 1.0.
    - SC-3: if hashes diverge, score degrades proportionally to the number of
      distinct hashes.
    - SC-5: divergence beyond ``expected_unique_hashes`` records a
      ``concurrency_determinism_violation`` (no boost, per CC-12/CC-13).
    """

    violations = list(violations or [])
    if total_runs <= 0:
        # No evidence to compare: nothing diverged, so score is 1.0.
        score = 1.0
    elif unique_hashes <= 1:
        # SC-2: all concurrent runs produced identical hashes.
        score = 1.0
    else:
        # SC-3: degrade proportionally to the number of distinct hashes.
        # More distinct hashes => lower score, clamped to [0, 1].
        score = max(0.0, 1.0 - (unique_hashes - 1) / max(1, total_runs))

    if unique_hashes > expected_unique_hashes:
        violations.append("concurrency_determinism_violation")

    return ConcurrencyDeterminismIR(
        expected_runs=total_runs,
        expected_unique_hashes=expected_unique_hashes,
        determinism_score=score,
        violations=violations,
    )


def compute_canon_confidence(
    replay_result: ReplayResult,
    provenance: ProvenanceBundle,
    equivalence: ReplayEquivalenceReport,
    *,
    concurrency_determinism: ConcurrencyDeterminismIR | None = None,
    confidence_model_version: str = CONFIDENCE_MODEL_VERSION,
) -> CanonConfidenceScore:
    """Compute deterministic canon confidence score from replay evidence.

    This function is pure and deterministic: it relies exclusively on its
    three input objects and performs no I/O or time access.
    """

    degradations: list[CanonConfidenceDegradation] = []
    factors: list[CanonConfidenceFactor] = []

    prov_contribution = _evaluate_provenance_completeness(
        replay_result=replay_result,
        provenance=provenance,
        degradations=degradations,
    )
    factors.append(
        CanonConfidenceFactor(
            key="provenance_completeness",
            weight=FACTOR_WEIGHTS["provenance_completeness"],
            contribution=prov_contribution,
        )
    )

    equiv_contribution = _evaluate_replay_equivalence(
        equivalence=equivalence,
        degradations=degradations,
    )
    factors.append(
        CanonConfidenceFactor(
            key="replay_equivalence",
            weight=FACTOR_WEIGHTS["replay_equivalence"],
            contribution=equiv_contribution,
        )
    )

    determinism_contribution = _evaluate_determinism_guarantees(
        replay_result=replay_result,
        equivalence=equivalence,
        concurrency_determinism=concurrency_determinism,
        degradations=degradations,
    )
    factors.append(
        CanonConfidenceFactor(
            key="determinism_guarantees",
            weight=FACTOR_WEIGHTS["determinism_guarantees"],
            contribution=determinism_contribution,
        )
    )

    identity_contribution = _evaluate_identity_continuity(
        replay_result=replay_result,
        identity_chain=provenance.identity_chain,
        degradations=degradations,
    )
    factors.append(
        CanonConfidenceFactor(
            key="identity_continuity",
            weight=FACTOR_WEIGHTS["identity_continuity"],
            contribution=identity_contribution,
        )
    )

    governance_contribution = _evaluate_governance_adherence(
        replay_result=replay_result,
        degradations=degradations,
    )
    factors.append(
        CanonConfidenceFactor(
            key="governance_adherence",
            weight=FACTOR_WEIGHTS["governance_adherence"],
            contribution=governance_contribution,
        )
    )

    raw_score = sum(factor.contribution for factor in factors) + sum(
        row.impact for row in degradations
    )
    clamped_score = max(0.0, min(1.0, raw_score))
    return CanonConfidenceScore(
        score=clamped_score,
        factors=factors,
        degradation_reasons=degradations,
        confidence_model_version=confidence_model_version,
    )


def confidence_delta(
    previous: CanonConfidenceScore,
    current: CanonConfidenceScore,
) -> float:
    return abs(current.score - previous.score)


def confidence_delta_policy_outcome(
    previous: CanonConfidenceScore,
    current: CanonConfidenceScore,
) -> str:
    """Evaluate confidence-score delta governance policy.

    Returns one of:
    - "allow"
    - "review_required"
    - "reject"
    """

    delta = confidence_delta(previous, current)
    if delta > CONFIDENCE_DELTA_REJECT_THRESHOLD:
        return "reject"
    if delta > CONFIDENCE_DELTA_REVIEW_THRESHOLD:
        return "review_required"
    return "allow"


def attach_canon_confidence(
    *,
    replay_result: ReplayResult,
    provenance: ProvenanceBundle,
    equivalence: ReplayEquivalenceReport,
) -> tuple[ReplayEquivalenceReport, ProvenanceBundle]:
    """Wire computed confidence into replay equivalence report and provenance bundle."""

    score = compute_canon_confidence(replay_result, provenance, equivalence)
    return replace(equivalence, confidence=score), replace(provenance, canon_confidence=score)


def _evaluate_provenance_completeness(
    *,
    replay_result: ReplayResult,
    provenance: ProvenanceBundle,
    degradations: list[CanonConfidenceDegradation],
) -> float:
    weight = FACTOR_WEIGHTS["provenance_completeness"]
    required_segments: list[tuple[str, bool]] = [
        ("identity_chain", _identity_chain_complete(provenance.identity_chain)),
        ("identity_ownership_events", len(provenance.identity_chain.ownership_events) > 0),
        ("identity_execution_events", len(provenance.identity_chain.execution_identity_events) > 0),
        ("governance_chain", len(provenance.governance_chain.decisions) > 0),
        ("operational_chain", len(provenance.operational_chain.events) > 0),
        ("provider_chain", len(provenance.provider_chain.events) > 0),
    ]

    event_types = {event.event_type for event in replay_result.audit_record.events}
    if "restart_triggered" in event_types:
        required_segments.append(("restart_chain", len(provenance.restart_chain.events) > 0))
    if "scena_lowering_detected" in event_types:
        required_segments.append(("lowering_chain", len(provenance.lowering_chain.events) > 0))

    satisfied = 0
    for segment, present in required_segments:
        if present:
            satisfied += 1
        else:
            degradations.append(
                CanonConfidenceDegradation(
                    reason=f"missing_provenance_segment:{segment}",
                    impact=-0.10,
                )
            )

    if not required_segments:
        return weight
    ratio = satisfied / float(len(required_segments))
    return weight * ratio


def _evaluate_replay_equivalence(
    *,
    equivalence: ReplayEquivalenceReport,
    degradations: list[CanonConfidenceDegradation],
) -> float:
    weight = FACTOR_WEIGHTS["replay_equivalence"]
    if equivalence.equivalent and not equivalence.mismatches:
        return weight

    penalty = 0.0
    for mismatch in equivalence.mismatches:
        severity = MISMATCH_SEVERITY.get(mismatch.domain, 0.5)
        domain_penalty = min(0.35, 0.10 * severity)
        penalty += domain_penalty
        degradations.append(
            CanonConfidenceDegradation(
                reason=f"replay_mismatch_{mismatch.domain.value}",
                impact=-domain_penalty,
            )
        )

    normalized = max(0.0, 1.0 - penalty)
    return weight * normalized


def _evaluate_determinism_guarantees(
    *,
    replay_result: ReplayResult,
    equivalence: ReplayEquivalenceReport,
    concurrency_determinism: ConcurrencyDeterminismIR | None,
    degradations: list[CanonConfidenceDegradation],
) -> float:
    weight = FACTOR_WEIGHTS["determinism_guarantees"]

    diagnostic_codes = {diag.code for diag in replay_result.diagnostics}
    has_determinism_violation = any("determinism" in code for code in diagnostic_codes)
    has_simulation_fallback = any("simulation.fallback" in code for code in diagnostic_codes)
    has_operational_mismatch = any(
        mismatch.domain
        in {
            ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
            ReplayMismatchDomain.PROVIDER_SELECTION,
            ReplayMismatchDomain.CONCURRENCY_DRIFT,
        }
        for mismatch in equivalence.mismatches
    )

    score = weight
    if has_determinism_violation:
        score = 0.0
        degradations.append(
            CanonConfidenceDegradation(reason="determinism_violation", impact=-0.35)
        )
    if has_operational_mismatch:
        score -= 0.04
        degradations.append(
            CanonConfidenceDegradation(reason="operational_sequence_mismatch", impact=-0.04)
        )
    if any(mismatch.domain == ReplayMismatchDomain.CONCURRENCY_DRIFT for mismatch in equivalence.mismatches):
        score -= 0.12
        degradations.append(
            CanonConfidenceDegradation(reason="concurrency_drift_detected", impact=-0.12)
        )
    if has_simulation_fallback:
        score -= 0.05
        degradations.append(
            CanonConfidenceDegradation(reason="simulation_fallback_used", impact=-0.05)
        )

    # SC-4/SC-5: feed the concurrency determinism score into the determinism
    # factor. A violation degrades (no boost, per CC-12/CC-13).
    if concurrency_determinism is not None:
        if "concurrency_determinism_violation" in concurrency_determinism.violations:
            score -= 0.12
            degradations.append(
                CanonConfidenceDegradation(
                    reason="concurrency_determinism_violation", impact=-0.12
                )
            )
        elif concurrency_determinism.determinism_score < 1.0:
            # Proportional degradation for partial divergence (SC-3).
            penalty = 0.12 * (1.0 - concurrency_determinism.determinism_score)
            score -= penalty
            degradations.append(
                CanonConfidenceDegradation(
                    reason="concurrency_determinism_divergence", impact=-penalty
                )
            )
    return max(0.0, score)


def _evaluate_identity_continuity(
    *,
    replay_result: ReplayResult,
    identity_chain: IdentityChain,
    degradations: list[CanonConfidenceDegradation],
) -> float:
    weight = FACTOR_WEIGHTS["identity_continuity"]
    score = weight

    runtime_identity = replay_result.audit_record.identity
    if identity_chain.initiator_identity.id != runtime_identity.initiator_identity:
        score -= 0.08
        degradations.append(
            CanonConfidenceDegradation(reason="replay_mismatch_identity_chain:initiator", impact=-0.08)
        )

    if identity_chain.ownership_events:
        last_owner = identity_chain.ownership_events[-1].to_identity.id
        if last_owner != runtime_identity.owner_identity:
            score -= 0.04
            degradations.append(
                CanonConfidenceDegradation(reason="replay_mismatch_identity_chain:owner", impact=-0.04)
            )

    if identity_chain.execution_identity_events:
        last_exec = identity_chain.execution_identity_events[-1].identity.id
        if last_exec != runtime_identity.effective_execution_identity:
            score -= 0.03
            degradations.append(
                CanonConfidenceDegradation(reason="replay_mismatch_identity_chain:execution", impact=-0.03)
            )

    if not identity_chain.ownership_events:
        score -= 0.02
        degradations.append(
            CanonConfidenceDegradation(reason="missing_identity_ownership_events", impact=-0.02)
        )

    if not identity_chain.execution_identity_events:
        score -= 0.03
        degradations.append(
            CanonConfidenceDegradation(reason="missing_identity_execution_events", impact=-0.03)
        )

    return max(0.0, score)


def _evaluate_governance_adherence(
    *,
    replay_result: ReplayResult,
    degradations: list[CanonConfidenceDegradation],
) -> float:
    weight = FACTOR_WEIGHTS["governance_adherence"]

    governance_failure = False
    for diag in replay_result.diagnostics:
        if (
            diag.code.startswith("runtime_admissibility.")
            or diag.code.startswith("replay.admissibility.")
            or diag.code.startswith("runtime_ceilings.")
            or diag.code.startswith("runtime_provider_capabilities.")
            or diag.code in {
                "RESTART_AUTHORIZATION_LEVEL_CHANGED",
                "runtime_failure.identity_propagation_failed",
                "replay.provenance_mismatch.initiator_identity",
            }
        ):
            governance_failure = True
            break

    if replay_result.final_outcome.value in {"failed", "aborted"}:
        governance_failure = governance_failure or any(
            diag.code.startswith("runtime_") for diag in replay_result.diagnostics
        )

    if governance_failure:
        degradations.append(
            CanonConfidenceDegradation(reason="replay_admissibility_failure", impact=-0.15)
        )
        return 0.0
    return weight


def _identity_chain_complete(chain: IdentityChain) -> bool:
    if not chain.initiator_identity.id:
        return False
    if not chain.initiator_identity.type:
        return False
    if not chain.execution_identity_events:
        return False
    return True
