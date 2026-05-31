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
            "errors": list(error_chain),
            "distributed_events": list(distributed_events),
        }

        return SealedRuntimeArtifactsV2(
            result_envelope=_canonical(result_envelope),
            replay_envelope=_canonical(replay_envelope),
            debug_envelope=_canonical(debug_envelope),
            final_state_hash=final_state_hash,
        )
