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
