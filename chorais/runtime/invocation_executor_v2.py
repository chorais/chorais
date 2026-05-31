from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Mapping

from .errors_v2 import build_error_envelope
from .invocation_planner_v2 import InvocationPlanEntryV2, InvocationPlanV2
from .recovery_v2 import RecoveryEngineV2


ProviderInvokerV2 = Callable[[Mapping[str, Any]], Mapping[str, Any]]


@dataclass(frozen=True, slots=True)
class InvocationExecutionErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass(frozen=True, slots=True)
class InvocationExecutionRecordV2:
    invocation_id: str
    sequence_index: int
    batch_id: int
    route_key: str
    output: Mapping[str, Any]
    attestation: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class InvocationExecutionReportV2:
    records: tuple[InvocationExecutionRecordV2, ...]
    merged_outputs: Mapping[str, Any]
    debug_events: tuple[Mapping[str, Any], ...]


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, list):
        return [_canonical(item) for item in value]
    return value


def _canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


class InvocationExecutorV2:
    """Deterministic micro-batch executor with stable merge ordering."""

    def __init__(self, *, recovery_engine: RecoveryEngineV2 | None = None) -> None:
        self._recovery_engine = recovery_engine or RecoveryEngineV2()

    def execute(self, *, plan: InvocationPlanV2, provider_invoker: ProviderInvokerV2) -> InvocationExecutionReportV2:
        entries_by_batch: dict[int, list[InvocationPlanEntryV2]] = {}
        for entry in plan.entries:
            entries_by_batch.setdefault(entry.batch_id, []).append(entry)

        records: list[InvocationExecutionRecordV2] = []
        debug_events: list[Mapping[str, Any]] = []

        for batch_id in sorted(entries_by_batch.keys()):
            batch_entries = sorted(
                entries_by_batch[batch_id],
                key=lambda entry: (entry.sequence_index, entry.invocation_id),
            )
            for entry in batch_entries:
                envelope = self._build_envelope(entry=entry, provider_id=entry.provider_id)
                try:
                    output = provider_invoker(envelope)
                except Exception as exc:  # pragma: no cover - covered by tests through behavior
                    recovered_output = self._try_recovery(entry=entry, provider_invoker=provider_invoker, reason=str(exc))
                    if recovered_output is None:
                        route_key = f"{entry.capability_id}:{entry.provider_id}"
                        envelope_v2 = build_error_envelope(
                            code="E-PROVIDER-INVOKE",
                            message="provider invocation failed",
                            origin_phase="EXECUTING",
                            transition_id=entry.invocation_id,
                            route_id=route_key,
                            determinism_profile_id=str(entry.attestation.get("determinism_profile_id") or ""),
                            recovery_action="FAIL_STOP",
                            metadata={
                                "invocation_id": entry.invocation_id,
                                "provider_id": entry.provider_id,
                                "reason": str(exc),
                            },
                        )
                        raise InvocationExecutionErrorV2(
                            code=envelope_v2.code,
                            message=envelope_v2.message,
                            metadata=envelope_v2.to_mapping(),
                        ) from exc
                    output, recovery_metadata = recovered_output
                    debug_events.append(
                        {
                            "kind": "recovery_applied",
                            "invocation_id": entry.invocation_id,
                            "batch_id": batch_id,
                            "sequence_index": entry.sequence_index,
                            **recovery_metadata,
                        }
                    )

                if not isinstance(output, Mapping):
                    route_key = f"{entry.capability_id}:{entry.provider_id}"
                    raise InvocationExecutionErrorV2(
                        code="E-PROVIDER-MALFORMED",
                        message="provider invocation must return a mapping",
                        metadata={
                            "invocation_id": entry.invocation_id,
                            "transition_id": entry.invocation_id,
                            "route_id": route_key,
                            "provider_id": entry.provider_id,
                        },
                    )

                canonical_output = _canonical(dict(output))
                route_key = f"{entry.capability_id}:{entry.provider_id}"
                records.append(
                    InvocationExecutionRecordV2(
                        invocation_id=entry.invocation_id,
                        sequence_index=entry.sequence_index,
                        batch_id=entry.batch_id,
                        route_key=route_key,
                        output=canonical_output,
                        attestation=entry.attestation,
                    )
                )
                debug_events.append(
                    {
                        "kind": "invocation_result",
                        "invocation_id": entry.invocation_id,
                        "batch_id": batch_id,
                        "sequence_index": entry.sequence_index,
                        "output_hash": _canonical_json(canonical_output),
                    }
                )

        ordered_records = sorted(records, key=lambda record: (record.route_key, record.sequence_index, record.invocation_id))
        merged_outputs: dict[str, Any] = {}
        for record in ordered_records:
            merged_outputs[record.invocation_id] = record.output

        return InvocationExecutionReportV2(
            records=tuple(ordered_records),
            merged_outputs=_canonical(merged_outputs),
            debug_events=tuple(debug_events),
        )

    def _build_envelope(self, *, entry: InvocationPlanEntryV2, provider_id: str) -> dict[str, Any]:
        return {
            "invocation_id": entry.invocation_id,
            "capability_id": entry.capability_id,
            "provider_id": provider_id,
            "input": dict(entry.input_payload),
            "attestation": dict(entry.attestation),
            "sequence_index": entry.sequence_index,
            "batch_id": entry.batch_id,
        }

    def _try_recovery(
        self,
        *,
        entry: InvocationPlanEntryV2,
        provider_invoker: ProviderInvokerV2,
        reason: str,
    ) -> tuple[Mapping[str, Any], Mapping[str, Any]] | None:
        persona_allows_recovery = bool(entry.input_payload.get("persona_allows_recovery", True))
        plan = self._recovery_engine.build_provider_recovery_plan(
            input_payload=entry.input_payload,
            persona_allows_recovery=persona_allows_recovery,
        )
        if plan.action == "DETERMINISTIC_FALLBACK_ROUTE" and plan.fallback_provider_id:
            fallback_envelope = self._build_envelope(entry=entry, provider_id=plan.fallback_provider_id)
            try:
                output = provider_invoker(fallback_envelope)
            except Exception:
                return None
            if isinstance(output, Mapping):
                return output, {
                    "recovery_action": plan.action,
                    "fallback_provider_id": plan.fallback_provider_id,
                    "compensating_actions": list(plan.compensating_actions),
                }

        if plan.action == "DETERMINISTIC_RETRY":
            for _attempt in plan.retry_attempt_ids:
                retry_envelope = self._build_envelope(entry=entry, provider_id=entry.provider_id)
                try:
                    output = provider_invoker(retry_envelope)
                except Exception:
                    continue
                if isinstance(output, Mapping):
                    return output, {
                        "recovery_action": plan.action,
                        "retry_attempt_ids": list(plan.retry_attempt_ids),
                        "compensating_actions": list(plan.compensating_actions),
                    }

        _ = reason
        return None
