from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Any, Mapping


def _digest(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class DistributedHooksResultV2:
    partition: Mapping[str, Any]
    lease: Mapping[str, Any]
    commit: Mapping[str, Any]
    reconcile: Mapping[str, Any]
    replay_collector: Mapping[str, Any]


class DistributedRuntimeHooksV2:
    """Initial distributed runtime hooks with deterministic metadata semantics."""

    def partition_hook(self, *, run_id: str, persona_id: str, route_signature: str, partitions: int = 16) -> Mapping[str, Any]:
        raw = _digest(run_id, persona_id, route_signature)
        partition_id = int(raw[:8], 16) % max(partitions, 1)
        return {
            "partition_id": partition_id,
            "partition_key": f"{persona_id}:{partition_id}",
            "route_signature": route_signature,
        }

    def lease_hook(self, *, partition: Mapping[str, Any], run_id: str) -> Mapping[str, Any]:
        lease_id = _digest(str(partition.get("partition_key") or ""), run_id)[:16]
        return {
            "lease_id": lease_id,
            "partition_id": int(partition.get("partition_id") or 0),
            "lease_mode": "deterministic",
            "renewal_policy": "explicit",
        }

    def commit_hook(self, *, partition: Mapping[str, Any], sequence_watermark: int, state_hash: str) -> Mapping[str, Any]:
        commit_id = _digest(str(partition.get("partition_key") or ""), str(sequence_watermark), state_hash)[:16]
        return {
            "commit_id": commit_id,
            "partition_id": int(partition.get("partition_id") or 0),
            "sequence_watermark": int(sequence_watermark),
            "state_hash": state_hash,
        }

    def reconcile_hook(self, *, commits: tuple[Mapping[str, Any], ...]) -> Mapping[str, Any]:
        ordered = sorted(
            commits,
            key=lambda commit: (
                int(commit.get("sequence_watermark") or 0),
                str(commit.get("state_hash") or ""),
                str(commit.get("commit_id") or ""),
            ),
        )
        canonical = ordered[-1] if ordered else {}
        return {
            "reconciled": bool(ordered),
            "selected_commit_id": str(canonical.get("commit_id") or ""),
            "selected_state_hash": str(canonical.get("state_hash") or ""),
        }

    def distributed_replay_collector(
        self,
        *,
        invocation_events: tuple[Mapping[str, Any], ...],
        error_chain: tuple[Mapping[str, Any], ...] = (),
    ) -> Mapping[str, Any]:
        ordered = sorted(
            invocation_events,
            key=lambda event: (
                int(event.get("batch_id") or 0),
                int(event.get("sequence_index") or 0),
                str(event.get("invocation_id") or ""),
            ),
        )
        return {
            "event_count": len(ordered),
            "invocation_order": [str(event.get("invocation_id") or "") for event in ordered],
            "error_count": len(error_chain),
            "error_codes": [str(item.get("code") or "") for item in error_chain],
        }

    def distributed_failure_envelope(
        self,
        *,
        partition: Mapping[str, Any],
        lease: Mapping[str, Any],
        commit: Mapping[str, Any],
        canonical_error_envelope: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        reconcile_priority = f"{int(commit.get('sequence_watermark') or 0):08d}:{str(commit.get('commit_id') or '')}"
        reconcile_digest = _digest(
            str(partition.get("partition_id") or ""),
            str(lease.get("lease_id") or ""),
            str(commit.get("commit_id") or ""),
            str(canonical_error_envelope.get("code") or ""),
        )
        return {
            "partition_id": int(partition.get("partition_id") or 0),
            "lease_id": str(lease.get("lease_id") or ""),
            "commit_id": str(commit.get("commit_id") or ""),
            "distributed_error_code": str(canonical_error_envelope.get("code") or "E-DIST-UNKNOWN"),
            "canonical_error_envelope": dict(canonical_error_envelope),
            "reconcile_priority": reconcile_priority,
            "reconcile_digest": reconcile_digest,
        }

    def reconcile_distributed_errors(
        self,
        *,
        failure_envelopes: tuple[Mapping[str, Any], ...],
    ) -> Mapping[str, Any]:
        ordered = sorted(
            failure_envelopes,
            key=lambda item: (
                str(item.get("reconcile_priority") or ""),
                str(item.get("reconcile_digest") or ""),
                str(item.get("commit_id") or ""),
            ),
        )
        return {
            "count": len(ordered),
            "ordered_error_codes": [str(item.get("distributed_error_code") or "") for item in ordered],
            "final_error": dict(ordered[-1]) if ordered else {},
        }

    def distributed_replay_error_equivalence(
        self,
        *,
        expected_error_codes: tuple[str, ...],
        actual_error_codes: tuple[str, ...],
    ) -> Mapping[str, Any]:
        equivalent = tuple(expected_error_codes) == tuple(actual_error_codes)
        return {
            "equivalent": equivalent,
            "expected_error_codes": list(expected_error_codes),
            "actual_error_codes": list(actual_error_codes),
        }

    def determinism_scoring(
        self,
        *,
        partition_traces: dict[str, list[Mapping[str, Any]]],
        expected_trace_hash: str | None = None,
    ) -> Mapping[str, Any]:
        """
        Compute determinism confidence score across partitions.

        Perfect determinism (score=1.0) when all partitions produce
        identical traces. Degraded for divergent traces.

        Args:
            partition_traces: Dict mapping partition_id to trace events
            expected_trace_hash: Expected canonical trace hash (optional)

        Returns:
            Determinism scoring result
        """
        if not partition_traces:
            return {
                "confidence": 0.0,
                "partition_count": 0,
                "unique_traces": 0,
                "drift_detected": False,
                "max_drift_distance": 0.0,
            }

        # Compute canonical trace hash for each partition
        partition_hashes: dict[str, str] = {}
        for partition_id, events in partition_traces.items():
            canonical_events = [
                {
                    "kind": str(e.get("event_kind", "unknown")),
                    "digest": _digest(str(e)),
                }
                for e in events
            ]
            trace_hash = _digest("|".join(canonical_events[i]["digest"] for i in range(len(canonical_events))))
            partition_hashes[partition_id] = trace_hash

        # Compute statistics
        unique_hashes = len(set(partition_hashes.values()))
        total_partitions = len(partition_traces)

        # Compute confidence score
        if unique_hashes == 1:
            base_confidence = 1.0
        elif unique_hashes == total_partitions:
            base_confidence = 0.0
        else:
            base_confidence = (total_partitions - unique_hashes) / total_partitions

        # Check for drift
        drift_detected = False
        max_drift_distance = 0.0
        if expected_trace_hash:
            divergent_count = sum(
                1 for h in partition_hashes.values()
                if h != expected_trace_hash
            )
            drift_detected = divergent_count > 0
            max_drift_distance = divergent_count / total_partitions
            base_confidence *= (1.0 - max_drift_distance * 0.25)

        final_confidence = max(0.0, min(1.0, base_confidence))

        return {
            "confidence": final_confidence,
            "partition_count": total_partitions,
            "unique_traces": unique_hashes,
            "drift_detected": drift_detected,
            "max_drift_distance": max_drift_distance,
            "canonical_hash": partition_hashes[sorted(partition_hashes.keys())[0]][:16]
            if partition_hashes else "unknown",
        }

    def determinism_drift_detector(
        self,
        *,
        current_score: Mapping[str, Any],
        previous_score: Mapping[str, Any] | None = None,
        drift_threshold: float = 0.1,
    ) -> Mapping[str, Any]:
        """
        Detect determinism drift between measurements.

        Triggers when confidence drops below threshold or unique traces increase.

        Args:
            current_score: Current determinism score
            previous_score: Previous determinism score (optional)
            drift_threshold: Confidence delta threshold for drift (default 0.1)

        Returns:
            Drift detection result
        """
        if previous_score is None:
            return {
                "drift_detected": False,
                "drift_reason": "no_baseline",
                "confidence_delta": 0.0,
                "trace_divergence_delta": 0,
                "severity": "none",
            }

        current_confidence = float(current_score.get("confidence", 0.0))
        previous_confidence = float(previous_score.get("confidence", 0.0))
        confidence_delta = current_confidence - previous_confidence

        current_traces = int(current_score.get("unique_traces", 0))
        previous_traces = int(previous_score.get("unique_traces", 0))
        traces_delta = current_traces - previous_traces

        drift_detected = False
        drift_reason = "none"
        severity = "none"

        # Detect confidence drop
        if confidence_delta < -drift_threshold:
            drift_detected = True
            drift_reason = "confidence_drop"
            if confidence_delta < -0.2:
                severity = "critical"
            elif confidence_delta < -0.1:
                severity = "error"
            else:
                severity = "warning"

        # Detect trace divergence increase
        elif traces_delta > 0:
            drift_detected = True
            drift_reason = "trace_divergence"
            if traces_delta > int(current_score.get("partition_count", 1)) * 0.5:
                severity = "critical"
            elif traces_delta > 1:
                severity = "error"
            else:
                severity = "warning"

        # Detect new drift flag
        elif current_score.get("drift_detected") and not previous_score.get("drift_detected"):
            drift_detected = True
            drift_reason = "new_drift"
            severity = "error"

        return {
            "drift_detected": drift_detected,
            "drift_reason": drift_reason,
            "severity": severity,
            "confidence_delta": confidence_delta,
            "trace_divergence_delta": traces_delta,
            "current_confidence": current_confidence,
            "previous_confidence": previous_confidence,
        }

    def determinism_gate(
        self,
        *,
        score: Mapping[str, Any],
        min_confidence: float = 0.95,
        allow_drift: bool = False,
    ) -> Mapping[str, Any]:
        """
        Gate that enforces determinism requirements (fail-closed).

        Blocks execution if determinism confidence falls below threshold
        or unexpected drift is detected.

        Args:
            score: Determinism score from determinism_scoring()
            min_confidence: Minimum required confidence (default 0.95)
            allow_drift: Whether to allow drift (default False)

        Returns:
            Gate decision result
        """
        confidence = float(score.get("confidence", 0.0))
        drift_detected = bool(score.get("drift_detected", False))

        gate_passes = True
        gate_reason = "ok"
        violations: list[str] = []

        # Check confidence threshold
        if confidence < min_confidence:
            gate_passes = False
            gate_reason = "insufficient_confidence"
            violations.append(
                f"determinism confidence {confidence:.2f} below threshold {min_confidence:.2f}"
            )

        # Check drift
        if drift_detected and not allow_drift:
            gate_passes = False
            gate_reason = "drift_detected" if gate_reason == "ok" else "multiple_violations"
            violations.append(
                f"determinism drift detected (max_distance: {score.get('max_drift_distance', 0.0):.2f})"
            )

        # Check trace divergence
        unique_traces = int(score.get("unique_traces", 1))
        partition_count = int(score.get("partition_count", 1))
        if partition_count > 1 and unique_traces == partition_count:
            gate_passes = False
            gate_reason = "complete_divergence"
            violations.append(
                f"complete trace divergence: {unique_traces} unique traces across {partition_count} partitions"
            )

        return {
            "gate_passes": gate_passes,
            "gate_reason": gate_reason,
            "violations": violations,
            "determinism_confidence": confidence,
            "min_required_confidence": min_confidence,
            "drift_detected": drift_detected,
            "allow_drift": allow_drift,
        }

    def governance_drift_detection(
        self,
        *,
        governance_decisions: tuple[Mapping[str, Any], ...],
        expected_ordering_hash: str | None = None,
    ) -> Mapping[str, Any]:
        """
        Detect governance decision ordering drift across partitions.

        Args:
            governance_decisions: Tuple of governance decision events
            expected_ordering_hash: Expected canonical ordering hash (optional)

        Returns:
            Governance drift detection result
        """
        if not governance_decisions:
            return {
                "drift_detected": False,
                "reason": "no_decisions",
                "decision_count": 0,
            }

        # Sort decisions deterministically
        sorted_decisions = sorted(
            governance_decisions,
            key=lambda d: (
                str(d.get("stage", "unknown")),
                str(d.get("decision", "unknown")),
                str(d.get("timestamp", "")),
            ),
        )

        # Compute canonical ordering hash
        canonical_hashes = [
            _digest(str(d.get("stage", "")), str(d.get("decision", "")), str(d.get("timestamp", "")))
            for d in sorted_decisions
        ]
        ordering_hash = _digest(*canonical_hashes) if canonical_hashes else "empty"

        drift_detected = False
        if expected_ordering_hash and ordering_hash != expected_ordering_hash:
            drift_detected = True

        return {
            "drift_detected": drift_detected,
            "decision_count": len(sorted_decisions),
            "computed_ordering_hash": ordering_hash,
            "expected_ordering_hash": expected_ordering_hash,
            "canonical_decision_order": [
                {
                    "stage": str(d.get("stage", "")),
                    "decision": str(d.get("decision", "")),
                    "timestamp": str(d.get("timestamp", "")),
                }
                for d in sorted_decisions
            ],
        }

    def governance_determinism_gates(
        self,
        *,
        governance_drift_result: Mapping[str, Any],
        confidence_score: Mapping[str, Any] | None = None,
    ) -> Mapping[str, Any]:
        """
        Apply determinism gates to governance decisions.

        Args:
            governance_drift_result: Result from governance_drift_detection()
            confidence_score: Optional confidence score

        Returns:
            Governance gate decision
        """
        gate_passes = True
        violations: list[str] = []

        # Check for governance drift
        if governance_drift_result.get("drift_detected"):
            gate_passes = False
            violations.append("governance ordering drift detected")

        # Check confidence if provided
        if confidence_score:
            conf = float(confidence_score.get("confidence", 0.0))
            if conf < 0.95:
                gate_passes = False
                violations.append(f"governance confidence {conf:.2f} below threshold")

        return {
            "gate_passes": gate_passes,
            "violations": violations,
            "governance_drift_detected": governance_drift_result.get("drift_detected", False),
            "decision_count": governance_drift_result.get("decision_count", 0),
        }

    def governance_confidence_scoring(
        self,
        *,
        governance_chains: dict[str, tuple[Mapping[str, Any], ...]],
    ) -> Mapping[str, Any]:
        """
        Compute governance decision consistency confidence across partitions.

        Args:
            governance_chains: Dict mapping partition_id -> tuple of governance decisions

        Returns:
            Governance confidence scoring result
        """
        if not governance_chains:
            return {
                "confidence": 0.0,
                "partition_count": 0,
                "consistent_partitions": 0,
                "is_consensus": False,
            }

        # Compute canonical hash for each partition's governance chain
        partition_hashes: dict[str, str] = {}
        for partition_id, decisions in governance_chains.items():
            canonical_decisions = [
                _digest(
                    str(d.get("stage", "")),
                    str(d.get("decision", "")),
                    str(d.get("timestamp", "")),
                )
                for d in decisions
            ]
            chain_hash = _digest(*canonical_decisions) if canonical_decisions else "empty"
            partition_hashes[partition_id] = chain_hash

        # Compute statistics
        unique_hashes = len(set(partition_hashes.values()))
        total_partitions = len(governance_chains)
        consistent_partitions = total_partitions - unique_hashes + 1

        # Confidence: 1.0 if all consistent, degrades with divergence
        if unique_hashes == 1:
            confidence = 1.0
        elif unique_hashes == total_partitions:
            confidence = 0.0
        else:
            confidence = consistent_partitions / total_partitions

        return {
            "confidence": confidence,
            "partition_count": total_partitions,
            "unique_governance_chains": unique_hashes,
            "consistent_partitions": consistent_partitions,
            "is_consensus": unique_hashes == 1,
            "canonical_hash": partition_hashes[sorted(partition_hashes.keys())[0]][:16]
            if partition_hashes else "unknown",
        }

    # Phase 7: Hardening & Failure Mode Simulation
    def simulate_node_dropout(
        self,
        *,
        partition: Mapping[str, Any],
        dropout_probability: float = 0.1,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate node dropout for chaos testing.

        Args:
            partition: Partition metadata
            dropout_probability: Probability (0.0-1.0) of dropout
            seed: Deterministic seed for reproducibility

        Returns:
            Dropout simulation result
        """
        if dropout_probability < 0.0 or dropout_probability > 1.0:
            return {
                "simulated": False,
                "dropout_applied": False,
                "reason": "invalid_probability",
            }

        # Deterministic dropout decision using seed
        dropout_hash = _digest(str(partition.get("partition_id", "")), str(seed))
        dropout_value = int(dropout_hash[:8], 16) % 100 / 100.0
        dropout_applied = dropout_value < dropout_probability

        return {
            "simulated": True,
            "dropout_applied": dropout_applied,
            "partition_id": partition.get("partition_id"),
            "dropout_probability": dropout_probability,
            "deterministic_dropout_value": dropout_value,
        }

    def simulate_registry_divergence(
        self,
        *,
        partition_count: int,
        divergence_probability: float = 0.2,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate registry state divergence for chaos testing.

        Args:
            partition_count: Number of partitions
            divergence_probability: Probability (0.0-1.0) of divergence
            seed: Deterministic seed for reproducibility

        Returns:
            Registry divergence simulation result
        """
        if partition_count < 1:
            return {
                "simulated": False,
                "divergence_detected": False,
                "reason": "invalid_partition_count",
            }

        divergent_partitions: list[int] = []
        for i in range(partition_count):
            divergence_hash = _digest(str(i), str(seed))
            divergence_value = int(divergence_hash[:8], 16) % 100 / 100.0
            if divergence_value < divergence_probability:
                divergent_partitions.append(i)

        divergence_detected = len(divergent_partitions) > 0

        return {
            "simulated": True,
            "divergence_detected": divergence_detected,
            "partition_count": partition_count,
            "divergent_partition_count": len(divergent_partitions),
            "divergent_partitions": divergent_partitions,
            "divergence_probability": divergence_probability,
        }

    def simulate_determinism_drift(
        self,
        *,
        score: Mapping[str, Any],
        drift_probability: float = 0.15,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate determinism drift for chaos testing.

        Args:
            score: Determinism score
            drift_probability: Probability (0.0-1.0) of drift injection
            seed: Deterministic seed for reproducibility

        Returns:
            Determinism drift simulation result
        """
        current_confidence = float(score.get("confidence", 1.0))
        drift_hash = _digest(str(current_confidence), str(seed))
        drift_value = int(drift_hash[:8], 16) % 100 / 100.0
        drift_applied = drift_value < drift_probability

        if drift_applied:
            # Inject drift: reduce confidence by 10-30%
            drift_delta = (int(drift_hash[8:16], 16) % 21 + 10) / 100.0
            degraded_confidence = max(0.0, current_confidence - drift_delta)
        else:
            degraded_confidence = current_confidence

        return {
            "simulated": True,
            "drift_applied": drift_applied,
            "original_confidence": current_confidence,
            "degraded_confidence": degraded_confidence,
            "drift_delta": current_confidence - degraded_confidence,
            "drift_probability": drift_probability,
        }

    def simulate_governance_drift(
        self,
        *,
        governance_chains: dict[str, tuple[Mapping[str, Any], ...]],
        drift_probability: float = 0.1,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate governance chain drift for chaos testing.

        Args:
            governance_chains: Dict of partition_id -> governance decisions
            drift_probability: Probability (0.0-1.0) of drift injection
            seed: Deterministic seed for reproducibility

        Returns:
            Governance drift simulation result
        """
        if not governance_chains:
            return {
                "simulated": False,
                "governance_drift_applied": False,
                "reason": "no_chains",
            }

        affected_partitions: list[str] = []
        for partition_id in governance_chains.keys():
            drift_hash = _digest(str(partition_id), str(seed))
            drift_value = int(drift_hash[:8], 16) % 100 / 100.0
            if drift_value < drift_probability:
                affected_partitions.append(partition_id)

        governance_drift_applied = len(affected_partitions) > 0

        return {
            "simulated": True,
            "governance_drift_applied": governance_drift_applied,
            "partition_count": len(governance_chains),
            "affected_partitions": affected_partitions,
            "affected_partition_count": len(affected_partitions),
            "drift_probability": drift_probability,
        }

    def simulate_provenance_corruption(
        self,
        *,
        lineage_hash: str,
        corruption_probability: float = 0.1,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate provenance lineage corruption for chaos testing.

        Args:
            lineage_hash: Provenance lineage hash
            corruption_probability: Probability (0.0-1.0) of corruption
            seed: Deterministic seed for reproducibility

        Returns:
            Provenance corruption simulation result
        """
        corruption_hash = _digest(lineage_hash, str(seed))
        corruption_value = int(corruption_hash[:8], 16) % 100 / 100.0
        corruption_applied = corruption_value < corruption_probability

        if corruption_applied:
            # Corrupt: flip bits in hash
            corrupted_hash = _digest(lineage_hash, "corrupted", str(seed))
        else:
            corrupted_hash = lineage_hash

        return {
            "simulated": True,
            "corruption_applied": corruption_applied,
            "original_hash": lineage_hash,
            "corrupted_hash": corrupted_hash,
            "corruption_probability": corruption_probability,
        }

    def simulate_envelope_corruption(
        self,
        *,
        envelope: Mapping[str, Any],
        corruption_probability: float = 0.08,
        seed: str = "",
    ) -> Mapping[str, Any]:
        """
        Simulate envelope corruption for chaos testing.

        Args:
            envelope: Sealed envelope
            corruption_probability: Probability (0.0-1.0) of corruption
            seed: Deterministic seed for reproducibility

        Returns:
            Envelope corruption simulation result
        """
        envelope_id = str(envelope.get("envelope_id", "unknown"))
        corruption_hash = _digest(envelope_id, str(seed))
        corruption_value = int(corruption_hash[:8], 16) % 100 / 100.0
        corruption_applied = corruption_value < corruption_probability

        corruption_type = "none"
        if corruption_applied:
            # Determine corruption type
            corruption_type_value = int(corruption_hash[8:16], 16) % 3
            if corruption_type_value == 0:
                corruption_type = "signature_mismatch"
            elif corruption_type_value == 1:
                corruption_type = "metadata_corruption"
            else:
                corruption_type = "payload_corruption"

        return {
            "simulated": True,
            "corruption_applied": corruption_applied,
            "envelope_id": envelope_id,
            "corruption_type": corruption_type,
            "corruption_probability": corruption_probability,
        }

    def run(
        self,
        *,
        run_id: str,
        persona_id: str,
        route_signature: str,
        sequence_watermark: int,
        state_hash: str,
        invocation_events: tuple[Mapping[str, Any], ...],
        error_chain: tuple[Mapping[str, Any], ...] = (),
    ) -> DistributedHooksResultV2:
        partition = self.partition_hook(run_id=run_id, persona_id=persona_id, route_signature=route_signature)
        lease = self.lease_hook(partition=partition, run_id=run_id)
        commit = self.commit_hook(partition=partition, sequence_watermark=sequence_watermark, state_hash=state_hash)
        reconcile = self.reconcile_hook(commits=(commit,))
        replay_collector = self.distributed_replay_collector(invocation_events=invocation_events, error_chain=error_chain)
        return DistributedHooksResultV2(
            partition=partition,
            lease=lease,
            commit=commit,
            reconcile=reconcile,
            replay_collector=replay_collector,
        )
