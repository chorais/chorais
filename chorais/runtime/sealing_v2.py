from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Mapping

from .invocation_executor_v2 import InvocationExecutionReportV2
from .routing_v2 import RoutePlanV2
from .state_transition_v2 import StateTransitionSnapshotV2


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, list):
        return [_canonical(item) for item in value]
    return value


def _canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class SealedRuntimeArtifactsV2:
    result_envelope: Mapping[str, Any]
    replay_envelope: Mapping[str, Any]
    debug_envelope: Mapping[str, Any]
    final_state_hash: str


class SealingEngineV2:
    """Canonical result, replay, and debug envelope sealing for Runtime Loop v2."""

    def seal(
        self,
        *,
        run_id: str,
        normalized_input: Mapping[str, Any],
        phase_timeline: tuple[str, ...],
        route_plan: RoutePlanV2,
        execution_report: InvocationExecutionReportV2,
        transition_snapshot: StateTransitionSnapshotV2,
        distributed_events: tuple[Mapping[str, Any], ...],
    ) -> SealedRuntimeArtifactsV2:
        final_state_hash = _digest(transition_snapshot.state)
        input_hash = _digest(normalized_input)
        output_digest = _digest(execution_report.merged_outputs)
        route_plan_digest = _digest(
            [
                {
                    "invocation_id": entry.invocation_id,
                    "capability_id": entry.capability_id,
                    "provider_id": entry.provider_id,
                }
                for entry in route_plan.entries
            ]
        )

        result_envelope = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": run_id,
            "status": "SEALED",
            "outputs": execution_report.merged_outputs,
            "final_state_hash": final_state_hash,
            "determinism_evidence": {
                "execution_order_vector": [record.invocation_id for record in execution_report.records],
                "transition_digests": list(transition_snapshot.transition_digests),
                "route_plan_digest": route_plan_digest,
            },
        }
        replay_envelope = {
            "schema_version": "runtime-loop-v2-replay:1.0.0",
            "run_id": run_id,
            "input_hash": input_hash,
            "route_plan_digest": route_plan_digest,
            "transition_digest_chain": list(transition_snapshot.transition_digests),
            "final_state_hash": final_state_hash,
            "output_digest": output_digest,
        }
        debug_envelope = {
            "schema_version": "runtime-loop-v2-debug:1.0.0",
            "run_id": run_id,
            "phase_timeline": list(phase_timeline),
            "route_decisions": [
                {
                    "invocation_id": entry.invocation_id,
                    "route_key": entry.route_key,
                }
                for entry in route_plan.entries
            ],
            "invocation_events": list(execution_report.debug_events),
            "distributed_events": list(distributed_events),
        }

        return SealedRuntimeArtifactsV2(
            result_envelope=_canonical(result_envelope),
            replay_envelope=_canonical(replay_envelope),
            debug_envelope=_canonical(debug_envelope),
            final_state_hash=final_state_hash,
        )

    def seal_failure(
        self,
        *,
        run_id: str,
        normalized_input: Mapping[str, Any],
        phase_timeline: tuple[str, ...],
        error_chain: tuple[Mapping[str, Any], ...],
        distributed_events: tuple[Mapping[str, Any], ...],
    ) -> SealedRuntimeArtifactsV2:
        input_hash = _digest(normalized_input)
        error_chain_digest = _digest(error_chain)
        final_state_hash = _digest({"status": "FAILED", "error_chain_digest": error_chain_digest})

        result_envelope = {
            "schema_version": "runtime-loop-v2:1.0.0",
            "run_id": run_id,
            "status": "FAILED",
            "errors": list(error_chain),
            "final_state_hash": final_state_hash,
            "determinism_evidence": {
                "error_chain_digest": error_chain_digest,
            },
        }
        replay_envelope = {
            "schema_version": "runtime-loop-v2-replay:1.0.0",
            "run_id": run_id,
            "input_hash": input_hash,
            "error_chain": list(error_chain),
            "error_chain_digest": error_chain_digest,
            "final_state_hash": final_state_hash,
        }
        debug_envelope = {
            "schema_version": "runtime-loop-v2-debug:1.0.0",
            "run_id": run_id,
            "phase_timeline": list(phase_timeline),
            "error_chain": list(error_chain),
            "distributed_events": list(distributed_events),
        }
        return SealedRuntimeArtifactsV2(
            result_envelope=_canonical(result_envelope),
            replay_envelope=_canonical(replay_envelope),
            debug_envelope=_canonical(debug_envelope),
            final_state_hash=final_state_hash,
        )

    def create_distributed_envelope(
        self,
        *,
        run_id: str,
        node_id: str,
        partition_id: int,
        parent_envelope_id: str | None,
        local_envelope: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Create distributed envelope with chain metadata.

        Extends local envelope with distributed context while maintaining
        deterministic hashing and canonical form. Used for multi-node execution.

        Args:
            run_id: Unique run identifier
            node_id: ID of the node originating this envelope
            partition_id: Partition number within the node
            parent_envelope_id: ID of parent envelope (None for root)
            local_envelope: Source envelope to extend

        Returns:
            Extended envelope with distributed metadata
        """
        distributed = dict(local_envelope)
        distributed["distributed_context"] = {
            "node_id": node_id,
            "partition_id": partition_id,
            "parent_envelope_id": parent_envelope_id or "root",
            "run_id": run_id,
        }
        return _canonical(distributed)

    def merge_distributed_envelopes(
        self,
        *,
        envelopes: tuple[Mapping[str, Any], ...],
        merge_strategy: str = "canonical",
        reconciled_state_hash: str | None = None,
    ) -> Mapping[str, Any]:
        """
        Merge envelopes from multiple partitions deterministically.

        Strategies:
        - canonical: Use deterministic ordering (highest partition_id + newest timestamp)
        - union: Merge all outputs (for debugging)
        - intersection: Common outputs only

        Args:
            envelopes: Sequence of envelopes from different partitions
            merge_strategy: Strategy for merging ("canonical", "union", "intersection")
            reconciled_state_hash: Hash of reconciled state (optional)

        Returns:
            Merged envelope with merge evidence
        """
        if not envelopes:
            return {}

        if merge_strategy == "canonical":
            # Sort by partition_id (desc), then by deterministic ordering
            sorted_envelopes = sorted(
                envelopes,
                key=lambda e: (
                    -(int(e.get("distributed_context", {}).get("partition_id", 0))),
                    str(e.get("distributed_context", {}).get("node_id", "")),
                ),
            )
            merged = dict(sorted_envelopes[0])
            merged["merge_evidence"] = {
                "source_count": len(envelopes),
                "merge_strategy": "canonical",
                "selected_partition_id": sorted_envelopes[0]
                .get("distributed_context", {})
                .get("partition_id"),
                "all_partition_ids": sorted([
                    e.get("distributed_context", {}).get("partition_id")
                    for e in envelopes
                ]),
            }
            if reconciled_state_hash:
                merged["reconciled_state_hash"] = reconciled_state_hash
            return _canonical(merged)

        elif merge_strategy == "union":
            # Collect all outputs
            merged_outputs = {}
            for env in envelopes:
                merged_outputs.update(env.get("outputs", {}))
            merged = dict(envelopes[0]) if envelopes else {}
            merged = dict(merged)
            merged["outputs"] = merged_outputs
            merged["merge_evidence"] = {
                "source_count": len(envelopes),
                "merge_strategy": "union",
            }
            return _canonical(merged)

        elif merge_strategy == "intersection":
            # Find common outputs
            if not envelopes:
                return {}
            first_outputs = set(envelopes[0].get("outputs", {}).keys())
            common_keys = first_outputs
            for env in envelopes[1:]:
                common_keys &= set(env.get("outputs", {}).keys())
            merged_outputs = {
                key: envelopes[0].get("outputs", {})[key]
                for key in common_keys
            }
            merged = dict(envelopes[0])
            merged["outputs"] = merged_outputs
            merged["merge_evidence"] = {
                "source_count": len(envelopes),
                "merge_strategy": "intersection",
                "common_output_keys": len(common_keys),
            }
            return _canonical(merged)

        return _canonical(dict(envelopes[0])) if envelopes else {}

    def distributed_envelope_hash(
        self,
        *,
        envelopes: tuple[Mapping[str, Any], ...],
    ) -> str:
        """
        Compute deterministic hash across distributed envelopes.

        Uses canonical ordering to ensure same hash regardless of arrival order.
        Critical for determinism validation across partitions.

        Args:
            envelopes: Sequence of envelopes from different partitions

        Returns:
            Canonical digest string
        """
        if not envelopes:
            return _digest({})

        # Sort envelopes canonically
        canonical_envelopes = sorted(
            envelopes,
            key=lambda e: (
                str(e.get("distributed_context", {}).get("node_id", "")),
                int(e.get("distributed_context", {}).get("partition_id", 0)),
            ),
        )

        # Create canonical representation
        combined = {
            "envelope_count": len(canonical_envelopes),
            "envelopes": [
                {
                    "node_id": e.get("distributed_context", {}).get("node_id"),
                    "partition_id": e.get("distributed_context", {}).get("partition_id"),
                    "envelope_hash": _digest(e),
                }
                for e in canonical_envelopes
            ],
        }

        return _digest(combined)

    # Phase 6: Governance & Provenance Extensions

    def embed_governance_metadata_into_envelope(
        self,
        *,
        envelope: Mapping[str, Any],
        governance_decisions: tuple[Mapping[str, Any], ...],
        governance_chain_hash: str,
    ) -> Mapping[str, Any]:
        """
        Embed governance metadata into distributed envelope.

        Includes governance decisions, ordering hash, and tamper-proofing.

        Args:
            envelope: Source envelope to augment
            governance_decisions: Tuple of governance decision records
            governance_chain_hash: Canonical governance chain hash

        Returns:
            Envelope with embedded governance metadata
        """
        augmented = dict(envelope)
        augmented["governance_metadata"] = {
            "decision_count": len(governance_decisions),
            "governance_chain_hash": governance_chain_hash,
            "decisions": [
                {
                    "stage": str(d.get("stage", "")),
                    "decision": str(d.get("decision", "")),
                    "timestamp": str(d.get("timestamp", "")),
                }
                for d in governance_decisions
            ],
            "governance_hash": _digest({
                "count": len(governance_decisions),
                "chain_hash": governance_chain_hash,
            }),
        }
        return _canonical(augmented)

    def embed_provenance_lineage_into_envelope(
        self,
        *,
        envelope: Mapping[str, Any],
        provenance_lineage: Mapping[str, Any],
        lineage_hash: str,
        partition_id: int,
    ) -> Mapping[str, Any]:
        """
        Embed provenance lineage into distributed envelope.

        Includes provenance chains, lineage tracking, and consistency metadata.

        Args:
            envelope: Source envelope to augment
            provenance_lineage: Provenance lineage metadata
            lineage_hash: Canonical lineage hash
            partition_id: Partition ID for lineage tracking

        Returns:
            Envelope with embedded provenance lineage
        """
        augmented = dict(envelope)
        augmented["provenance_metadata"] = {
            "partition_id": partition_id,
            "lineage_hash": lineage_hash,
            "lineage_metadata": provenance_lineage,
            "provenance_hash": _digest({
                "partition_id": partition_id,
                "lineage": lineage_hash,
            }),
        }
        return _canonical(augmented)

    def seal_governance_provenance_envelope(
        self,
        *,
        run_id: str,
        partition_id: int,
        node_id: str,
        governance_decisions: tuple[Mapping[str, Any], ...],
        governance_chain_hash: str,
        provenance_lineage: Mapping[str, Any],
        lineage_hash: str,
        execution_state: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        """
        Create sealed envelope with full governance and provenance metadata.

        Combines all governance and provenance tamper-proofing into single envelope.

        Args:
            run_id: Unique run identifier
            partition_id: Partition number
            node_id: Node identifier
            governance_decisions: Governance decision chain
            governance_chain_hash: Canonical governance chain hash
            provenance_lineage: Provenance lineage metadata
            lineage_hash: Canonical lineage hash
            execution_state: Current execution state

        Returns:
            Sealed envelope with governance and provenance metadata
        """
        sealed = {
            "schema_version": "runtime-loop-v2-governance-provenance:1.0.0",
            "run_id": run_id,
            "distributed_context": {
                "node_id": node_id,
                "partition_id": partition_id,
                "partition_key": f"{node_id}:{partition_id}",
            },
            "governance_metadata": {
                "decision_count": len(governance_decisions),
                "governance_chain_hash": governance_chain_hash,
                "decisions": [
                    {
                        "stage": str(d.get("stage", "")),
                        "decision": str(d.get("decision", "")),
                        "timestamp": str(d.get("timestamp", "")),
                    }
                    for d in governance_decisions
                ],
            },
            "provenance_metadata": {
                "partition_id": partition_id,
                "lineage_hash": lineage_hash,
                "lineage_metadata": provenance_lineage,
            },
            "execution_state": execution_state,
            "tamper_proofing": {
                "governance_signature": _digest({
                    "governance_chain_hash": governance_chain_hash,
                    "partition_id": partition_id,
                }),
                "provenance_signature": _digest({
                    "lineage_hash": lineage_hash,
                    "partition_id": partition_id,
                }),
                "combined_signature": _digest({
                    "governance_chain_hash": governance_chain_hash,
                    "lineage_hash": lineage_hash,
                    "partition_id": partition_id,
                    "node_id": node_id,
                }),
            },
        }
        return _canonical(sealed)
