from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from .runtime_classes import (
    GOVERNANCE_ENFORCEMENT_POINTS,
    RUNTIME_TRACE_EVENT_KINDS,
    RuntimeTraceEvent,
)


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass
class TraceGovernanceViolation:
    code: str
    message: str
    event_index: int | None
    event_kind: str | None
    metadata: dict[str, Any]


@dataclass
class TraceGovernanceReport:
    valid: bool
    violations: list[TraceGovernanceViolation]


class TraceGovernanceValidatorProtocol(Protocol):
    def validate(self, events: list[RuntimeTraceEvent]) -> TraceGovernanceReport:
        ...


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_KNOWN_EVENT_KINDS: frozenset[str] = frozenset(RUNTIME_TRACE_EVENT_KINDS)

_REQUIRED_EVENT_FIELDS: frozenset[str] = frozenset({
    "event_id", "event_kind", "source", "logical_time", "metadata",
})

# Allowed source values per event kind.  Event kinds absent from this dict
# carry no source constraint and are accepted from any valid source.
_SOURCE_CONSTRAINTS: dict[str, frozenset[str]] = {
    # Runtime loop
    "runtime_loop_start":               frozenset({"runtime_loop"}),
    "runtime_loop_terminated":          frozenset({"runtime_loop"}),
    "runtime_loop_observability_start": frozenset({"runtime_loop"}),
    "runtime_loop_observability_end":   frozenset({"runtime_loop"}),
    "stage_execution_start":            frozenset({"runtime_loop"}),
    "stage_execution_end":              frozenset({"runtime_loop"}),
    "stage_observability_start":        frozenset({"runtime_loop"}),
    "stage_observability_end":          frozenset({"runtime_loop"}),
    "routing_observability":            frozenset({"runtime_loop"}),
    # Transition router
    "routing_start":                    frozenset({"router"}),
    "routing_selected":                 frozenset({"router"}),
    "routing_terminated":               frozenset({"router"}),
    # Predicate / decision (router-owned sub-events)
    "predicate_evaluated":              frozenset({"router", "stage_executor"}),
    "decision_evaluated":               frozenset({"router", "stage_executor"}),
    "transition_decision":              frozenset({"router", "stage_executor"}),
    # Tool invoker
    "tool_invocation_start":                    frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_governance_preflight":     frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_provider_binding":         frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_provider_call":            frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_governance_postflight":    frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_end":                      frozenset({"tool_invoker", "stage_executor"}),
    "tool_invocation_error":                    frozenset({"tool_invoker", "stage_executor"}),
    # Memory adapter (executed via stage_executor or memory_adapter directly)
    "memory_operation_start":       frozenset({"stage_executor", "memory_adapter"}),
    "memory_governance_preflight":  frozenset({"stage_executor", "memory_adapter"}),
    "memory_adapter_call":          frozenset({"stage_executor", "memory_adapter"}),
    "memory_governance_postflight": frozenset({"stage_executor", "memory_adapter"}),
    "memory_operation_end":         frozenset({"stage_executor", "memory_adapter"}),
    "memory_read":                  frozenset({"stage_executor", "memory_adapter"}),
    "memory_write":                 frozenset({"stage_executor", "memory_adapter"}),
    "memory_search":                frozenset({"stage_executor", "memory_adapter"}),
    "memory_delete":                frozenset({"stage_executor", "memory_adapter"}),
    # policy_violation, error_raised, error_handled, runtime_start, runtime_end,
    # stage_start, stage_end, tool_invocation, tool_result: no source constraint
}

# Metadata keys whose presence indicates a forbidden wall-clock timestamp.
# Keys are matched case-insensitively against the top-level metadata dict.
_FORBIDDEN_TIMESTAMP_KEYS: frozenset[str] = frozenset({
    "wall_clock",
    "wall_time",
    "timestamp",
    "created_at",
    "updated_at",
    "datetime",
    "date_time",
    "system_time",
    "real_time",
    "epoch_time",
    "utc",
    "iso_time",
    "clock_time",
})

# Metadata keys whose presence indicates a forbidden sensitive payload.
_SENSITIVE_METADATA_KEYS: frozenset[str] = frozenset({
    "password",
    "passwd",
    "secret",
    "api_key",
    "apikey",
    "token",
    "credential",
    "credentials",
    "private_key",
    "privatekey",
    "auth",
    "authorization",
    "bearer",
    "api_secret",
    "access_token",
    "refresh_token",
    "client_secret",
    "client_id",
})


# ---------------------------------------------------------------------------
# Validator
# ---------------------------------------------------------------------------


class DefaultTraceGovernanceValidator:
    """
    Post-hoc, read-only governance validator for a runtime trace.

    Checks:
    - Structural validity (required/unexpected fields, known event kinds)
    - Source assignment correctness
    - Forbidden payload patterns (wall-clock timestamps, sensitive fields)
    - Logical time monotonicity
    - Required event pairing (loop start/end, stage start/end, tool/memory pairs)
    - Operation event ordering (start before end by logical time)

    No events are emitted.  No mutation of the input list.  Deterministic.
    """

    def validate(self, events: list[RuntimeTraceEvent]) -> TraceGovernanceReport:
        violations: list[TraceGovernanceViolation] = []

        # ---- 1. Per-event structural and content checks ----
        for i, event in enumerate(events):
            self._check_structural(i, event, violations)

        # ---- 2. Global sequence checks ----
        self._check_logical_time_monotonicity(events, violations)
        self._check_required_event_pairs(events, violations)
        self._check_event_ordering(events, violations)

        return TraceGovernanceReport(
            valid=len(violations) == 0,
            violations=violations,
        )

    # ------------------------------------------------------------------
    # Per-event checks
    # ------------------------------------------------------------------

    def _check_structural(
        self,
        index: int,
        event: Any,
        violations: list[TraceGovernanceViolation],
    ) -> None:
        event_dict: dict[str, Any] = dict(event) if isinstance(event, dict) else {}

        # Required fields
        for fname in _REQUIRED_EVENT_FIELDS:
            if fname not in event_dict:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_required_field",
                    message=f"Event at index {index} is missing required field {fname!r}",
                    event_index=index,
                    event_kind=str(event_dict.get("event_kind", "")),
                    metadata={"field": fname},
                ))

        event_kind = str(event_dict.get("event_kind", ""))

        # Unknown event kind
        if event_kind and event_kind not in _KNOWN_EVENT_KINDS:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.unknown_event_kind",
                message=f"Event at index {index} has unknown event_kind {event_kind!r}",
                event_index=index,
                event_kind=event_kind,
                metadata={"event_kind": event_kind},
            ))

        # Unexpected top-level fields (schema drift detection)
        unexpected = sorted(set(event_dict.keys()) - _REQUIRED_EVENT_FIELDS)
        if unexpected:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.unexpected_field",
                message=f"Event at index {index} has unexpected top-level fields: {unexpected}",
                event_index=index,
                event_kind=event_kind,
                metadata={"unexpected_fields": unexpected},
            ))

        # Invalid source for event kind
        source = str(event_dict.get("source", ""))
        if event_kind in _SOURCE_CONSTRAINTS:
            allowed = _SOURCE_CONSTRAINTS[event_kind]
            if source not in allowed:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.invalid_source_for_event",
                    message=(
                        f"Event {event_kind!r} at index {index} has source {source!r}; "
                        f"expected one of {sorted(allowed)}"
                    ),
                    event_index=index,
                    event_kind=event_kind,
                    metadata={"source": source, "allowed_sources": sorted(allowed)},
                ))

        # Forbidden metadata patterns
        meta = event_dict.get("metadata")
        if isinstance(meta, dict):
            for key in meta:
                low = key.lower()
                if low in _FORBIDDEN_TIMESTAMP_KEYS:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.forbidden_timestamp",
                        message=(
                            f"Event {event_kind!r} at index {index} contains "
                            f"forbidden wall-clock field {key!r} in metadata"
                        ),
                        event_index=index,
                        event_kind=event_kind,
                        metadata={"field": key},
                    ))
                if low in _SENSITIVE_METADATA_KEYS:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.forbidden_sensitive_payload",
                        message=(
                            f"Event {event_kind!r} at index {index} contains "
                            f"sensitive field {key!r} in metadata"
                        ),
                        event_index=index,
                        event_kind=event_kind,
                        metadata={"field": key},
                    ))

    # ------------------------------------------------------------------
    # Sequence checks
    # ------------------------------------------------------------------

    def _check_logical_time_monotonicity(
        self,
        events: list[RuntimeTraceEvent],
        violations: list[TraceGovernanceViolation],
    ) -> None:
        prev_lt: int | None = None
        for i, event in enumerate(events):
            lt = event.get("logical_time")
            if not isinstance(lt, (int, float)):
                continue
            lt_int = int(lt)
            if prev_lt is not None and lt_int < prev_lt:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.logical_time_regression",
                    message=(
                        f"Logical time regression at event index {i}: "
                        f"got {lt_int}, previous was {prev_lt}"
                    ),
                    event_index=i,
                    event_kind=str(event.get("event_kind", "")),
                    metadata={"logical_time": lt_int, "prev_logical_time": prev_lt},
                ))
            prev_lt = lt_int

    def _check_required_event_pairs(
        self,
        events: list[RuntimeTraceEvent],
        violations: list[TraceGovernanceViolation],
    ) -> None:
        kinds = [str(e.get("event_kind", "")) for e in events]
        kind_set = set(kinds)

        # Runtime loop: start must be paired with terminated
        if "runtime_loop_start" in kind_set and "runtime_loop_terminated" not in kind_set:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message="runtime_loop_start present but runtime_loop_terminated is absent",
                event_index=None,
                event_kind="runtime_loop_terminated",
                metadata={"required_for": "runtime_loop_start"},
            ))

        # Stage execution: balanced start/end
        stage_starts = kinds.count("stage_execution_start")
        stage_ends = kinds.count("stage_execution_end")
        if stage_starts > 0 and stage_ends == 0:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"{stage_starts} stage_execution_start event(s) present "
                    f"but no stage_execution_end found"
                ),
                event_index=None,
                event_kind="stage_execution_end",
                metadata={"start_count": stage_starts, "end_count": stage_ends},
            ))
        elif stage_starts != stage_ends:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"Unbalanced stage execution events: "
                    f"{stage_starts} start(s) vs {stage_ends} end(s)"
                ),
                event_index=None,
                event_kind=None,
                metadata={"start_count": stage_starts, "end_count": stage_ends},
            ))

        # Tool invocation: each start requires a matching end
        # (tool_invocation_error is an intermediate event; tool_invocation_end
        # is always emitted on both success and error paths)
        tool_starts = kinds.count("tool_invocation_start")
        tool_ends = kinds.count("tool_invocation_end")
        if tool_starts > 0 and tool_ends == 0:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"{tool_starts} tool_invocation_start event(s) present "
                    f"but no tool_invocation_end found"
                ),
                event_index=None,
                event_kind="tool_invocation_end",
                metadata={"start_count": tool_starts, "end_count": tool_ends},
            ))
        elif tool_starts != tool_ends:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"Unbalanced tool invocation events: "
                    f"{tool_starts} start(s) vs {tool_ends} end(s)"
                ),
                event_index=None,
                event_kind=None,
                metadata={"start_count": tool_starts, "end_count": tool_ends},
            ))

        # Memory operation: balanced start/end
        mem_starts = kinds.count("memory_operation_start")
        mem_ends = kinds.count("memory_operation_end")
        if mem_starts > 0 and mem_ends == 0:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"{mem_starts} memory_operation_start event(s) present "
                    f"but no memory_operation_end found"
                ),
                event_index=None,
                event_kind="memory_operation_end",
                metadata={"start_count": mem_starts, "end_count": mem_ends},
            ))
        elif mem_starts != mem_ends:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.missing_required_event",
                message=(
                    f"Unbalanced memory operation events: "
                    f"{mem_starts} start(s) vs {mem_ends} end(s)"
                ),
                event_index=None,
                event_kind=None,
                metadata={"start_count": mem_starts, "end_count": mem_ends},
            ))

        # Transition router: each routing_start requires either selected or terminated
        by_stage_routing_start: dict[str, int] = {}
        by_stage_routing_terminal: dict[str, int] = {}
        for event in events:
            kind = str(event.get("event_kind", ""))
            metadata = event.get("metadata") or {}
            stage_id = str(metadata.get("stage_id", ""))
            if not stage_id:
                continue
            if kind == "routing_start":
                by_stage_routing_start[stage_id] = by_stage_routing_start.get(stage_id, 0) + 1
            elif kind in {"routing_selected", "routing_terminated"}:
                by_stage_routing_terminal[stage_id] = by_stage_routing_terminal.get(stage_id, 0) + 1

        for stage_id, start_count in by_stage_routing_start.items():
            terminal_count = by_stage_routing_terminal.get(stage_id, 0)
            if terminal_count < start_count:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_required_event",
                    message=(
                        f"Stage {stage_id!r} has {start_count} routing_start event(s) "
                        f"but only {terminal_count} routing_selected/routing_terminated event(s)"
                    ),
                    event_index=None,
                    event_kind=None,
                    metadata={
                        "stage_id": stage_id,
                        "routing_start_count": start_count,
                        "routing_terminal_count": terminal_count,
                    },
                ))

        # Stage executor: error stage status should surface an error_raised event
        error_raised_by_stage: dict[str, int] = {}
        for event in events:
            if str(event.get("event_kind", "")) == "error_raised":
                metadata = event.get("metadata") or {}
                stage_id = str(metadata.get("stage_id", ""))
                if stage_id:
                    error_raised_by_stage[stage_id] = error_raised_by_stage.get(stage_id, 0) + 1

        for event in events:
            if str(event.get("event_kind", "")) != "stage_execution_end":
                continue
            metadata = event.get("metadata") or {}
            status = str(metadata.get("status", ""))
            stage_id = str(metadata.get("stage_id", ""))
            if status == "error" and stage_id and error_raised_by_stage.get(stage_id, 0) == 0:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_required_event",
                    message=(
                        f"Stage {stage_id!r} ended with status='error' but no error_raised event was found"
                    ),
                    event_index=None,
                    event_kind="error_raised",
                    metadata={"stage_id": stage_id, "status": status},
                ))

        # Policy violations: each runtime.policy.* canonical error should have policy_violation
        policy_violation_by_stage_code: dict[tuple[str, str], int] = {}
        for event in events:
            if str(event.get("event_kind", "")) != "policy_violation":
                continue
            metadata = event.get("metadata") or {}
            stage_id = str(metadata.get("stage_id", ""))
            code = str(metadata.get("code", ""))
            if stage_id and code:
                key = (stage_id, code)
                policy_violation_by_stage_code[key] = policy_violation_by_stage_code.get(key, 0) + 1

        for event in events:
            if str(event.get("event_kind", "")) != "error_raised":
                continue
            metadata = event.get("metadata") or {}
            stage_id = str(metadata.get("stage_id", ""))
            code = str(metadata.get("code", ""))
            if not (stage_id and code.startswith("runtime.policy.")):
                continue
            if policy_violation_by_stage_code.get((stage_id, code), 0) == 0:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_required_event",
                    message=(
                        f"Policy error {code!r} at stage {stage_id!r} was raised "
                        f"but no policy_violation event was found"
                    ),
                    event_index=None,
                    event_kind="policy_violation",
                    metadata={"stage_id": stage_id, "code": code},
                ))

    def _check_event_ordering(
        self,
        events: list[RuntimeTraceEvent],
        violations: list[TraceGovernanceViolation],
    ) -> None:
        sortable = [e for e in events if isinstance(e.get("logical_time"), (int, float))]
        sorted_events = sorted(sortable, key=lambda e: int(e["logical_time"]))

        # -- Stage execution ordering --
        # Track the logical_time of each stage's most recent start.
        # If we encounter an end for a stage that has no recorded start (in
        # sorted order), or whose recorded start has a later logical_time,
        # that is an ordering violation.
        stage_start_lt: dict[str, int] = {}

        for event in sorted_events:
            kind = str(event.get("event_kind", ""))
            meta = event.get("metadata") or {}
            lt = int(event.get("logical_time", 0))
            stage_id = str(meta.get("stage_id", ""))

            if kind == "stage_execution_start" and stage_id:
                stage_start_lt[stage_id] = lt

            elif kind == "stage_execution_end" and stage_id:
                start_lt = stage_start_lt.get(stage_id)
                if start_lt is None:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.invalid_stage_event_order",
                        message=(
                            f"stage_execution_end for stage {stage_id!r} "
                            f"has no preceding stage_execution_start"
                        ),
                        event_index=None,
                        event_kind="stage_execution_end",
                        metadata={"stage_id": stage_id, "end_logical_time": lt},
                    ))
                elif lt < start_lt:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.invalid_stage_event_order",
                        message=(
                            f"stage_execution_end for stage {stage_id!r} "
                            f"has logical_time {lt} which precedes "
                            f"stage_execution_start at {start_lt}"
                        ),
                        event_index=None,
                        event_kind="stage_execution_end",
                        metadata={
                            "stage_id": stage_id,
                            "start_logical_time": start_lt,
                            "end_logical_time": lt,
                        },
                    ))
                # Reset so a second execution of the same stage is tracked fresh.
                stage_start_lt.pop(stage_id, None)

        # -- Tool invocation ordering --
        # Pair by stage_id (FIFO queue per stage).  tool_invocation_end is
        # always emitted on both success and error paths; tool_invocation_error
        # is an intermediate annotation event and is not used for pairing.
        tool_start_queues: dict[str, list[int]] = {}

        for event in sorted_events:
            kind = str(event.get("event_kind", ""))
            meta = event.get("metadata") or {}
            lt = int(event.get("logical_time", 0))
            stage_id = str(meta.get("stage_id", ""))

            if kind == "tool_invocation_start":
                tool_start_queues.setdefault(stage_id, []).append(lt)

            elif kind == "tool_invocation_end":
                queue = tool_start_queues.get(stage_id, [])
                if not queue:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.invalid_operation_event_order",
                        message=(
                            f"tool_invocation_end for stage {stage_id!r} "
                            f"has no preceding tool_invocation_start"
                        ),
                        event_index=None,
                        event_kind="tool_invocation_end",
                        metadata={"stage_id": stage_id, "end_logical_time": lt},
                    ))
                else:
                    start_lt = queue.pop(0)
                    if lt < start_lt:
                        violations.append(TraceGovernanceViolation(
                            code="trace.governance.invalid_operation_event_order",
                            message=(
                                f"tool_invocation_end for stage {stage_id!r} "
                                f"has logical_time {lt} which precedes "
                                f"tool_invocation_start at {start_lt}"
                            ),
                            event_index=None,
                            event_kind="tool_invocation_end",
                            metadata={
                                "stage_id": stage_id,
                                "start_logical_time": start_lt,
                                "end_logical_time": lt,
                            },
                        ))

        # -- Memory operation ordering --
        # Pair by (stage_id, scope, operation) FIFO queue.
        mem_start_queues: dict[tuple[str, str, str], list[int]] = {}

        for event in sorted_events:
            kind = str(event.get("event_kind", ""))
            meta = event.get("metadata") or {}
            lt = int(event.get("logical_time", 0))
            stage_id = str(meta.get("stage_id", ""))
            scope = str(meta.get("scope", ""))
            operation = str(meta.get("operation", ""))
            key = (stage_id, scope, operation)

            if kind == "memory_operation_start":
                mem_start_queues.setdefault(key, []).append(lt)

            elif kind == "memory_operation_end":
                queue = mem_start_queues.get(key, [])
                if not queue:
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.invalid_operation_event_order",
                        message=(
                            f"memory_operation_end for scope={scope!r} "
                            f"operation={operation!r} at stage {stage_id!r} "
                            f"has no preceding memory_operation_start"
                        ),
                        event_index=None,
                        event_kind="memory_operation_end",
                        metadata={"stage_id": stage_id, "scope": scope, "operation": operation},
                    ))
                else:
                    start_lt = queue.pop(0)
                    if lt < start_lt:
                        violations.append(TraceGovernanceViolation(
                            code="trace.governance.invalid_operation_event_order",
                            message=(
                                f"memory_operation_end for scope={scope!r} "
                                f"operation={operation!r} at stage {stage_id!r} "
                                f"has logical_time {lt} which precedes "
                                f"memory_operation_start at {start_lt}"
                            ),
                            event_index=None,
                            event_kind="memory_operation_end",
                            metadata={
                                "stage_id": stage_id,
                                "scope": scope,
                                "operation": operation,
                                "start_logical_time": start_lt,
                                "end_logical_time": lt,
                            },
                        ))

        # -- Stage boundary ordering --
        # Within a stage, tool/memory events must happen after stage_execution_start
        # and before stage_execution_end for the same stage_id.
        open_stages: set[str] = set()
        stage_operation_kinds = {
            "tool_invocation_start",
            "tool_invocation_governance_preflight",
            "tool_invocation_provider_binding",
            "tool_invocation_provider_call",
            "tool_invocation_governance_postflight",
            "tool_invocation_end",
            "tool_invocation_error",
            "memory_operation_start",
            "memory_governance_preflight",
            "memory_adapter_call",
            "memory_governance_postflight",
            "memory_operation_end",
            "memory_read",
            "memory_write",
            "memory_search",
            "memory_delete",
        }

        for event in sorted_events:
            kind = str(event.get("event_kind", ""))
            metadata = event.get("metadata") or {}
            stage_id = str(metadata.get("stage_id", ""))

            if kind == "stage_execution_start" and stage_id:
                open_stages.add(stage_id)
                continue

            if kind == "stage_execution_end" and stage_id:
                open_stages.discard(stage_id)
                continue

            if kind in stage_operation_kinds and stage_id and stage_id not in open_stages:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.invalid_stage_event_order",
                    message=(
                        f"Event {kind!r} for stage {stage_id!r} occurred outside "
                        f"the stage_execution_start/stage_execution_end boundary"
                    ),
                    event_index=None,
                    event_kind=kind,
                    metadata={"stage_id": stage_id},
                ))


__all__ = [
    "DefaultTraceGovernanceValidator",
    "TraceGovernanceReport",
    "TraceGovernanceValidatorProtocol",
    "TraceGovernanceViolation",
    "check_governance_evidence_trace_consistency",
]


# ---------------------------------------------------------------------------
# WS-7 M1: governance-evidence trace consistency (report-only)
# ---------------------------------------------------------------------------


def check_governance_evidence_trace_consistency(
    events: list[RuntimeTraceEvent],
) -> TraceGovernanceReport:
    """Report-only consistency check for WS-7 governance-evidence metadata.

    Commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-...-01 §8/D10: verifies
    that trace events carrying the additive WS-7 governance-evidence
    metadata markers are internally consistent — enforcement-point
    vocabulary, policy identity/version presence classification and
    absence reasons. Pure: no events are mutated, no new events are
    required and no new event kinds are introduced.

    Legacy tolerance: events without any WS-7 governance-evidence markers
    (the entire WS-1..WS-6 corpus) produce no violations, so historical
    traces remain valid under this check.
    """
    violations: list[TraceGovernanceViolation] = []
    for index, event in enumerate(events):
        metadata = event.get("metadata")
        if not isinstance(metadata, dict):
            continue
        if "enforcement_point" not in metadata:
            # No WS-7 governance-evidence markers on this event: legacy
            # tolerance, nothing to check.
            continue
        enforcement_point = str(metadata.get("enforcement_point") or "")
        if enforcement_point not in GOVERNANCE_ENFORCEMENT_POINTS:
            violations.append(TraceGovernanceViolation(
                code="trace.governance.invalid_enforcement_point",
                message=(
                    f"Event {index} carries an unknown governance "
                    f"enforcement point {enforcement_point!r}"
                ),
                event_index=index,
                event_kind=str(event.get("event_kind") or ""),
                metadata={"enforcement_point": enforcement_point},
            ))
        for presence_key, value_key, absence_key in (
            ("policy_identity_present", "policy_identity", "policy_identity_absence_reason"),
        ):
            present = metadata.get(presence_key)
            if present is None:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_policy_presence_classification",
                    message=(
                        f"Event {index} carries governance-evidence metadata "
                        f"without a {presence_key!r} classification"
                    ),
                    event_index=index,
                    event_kind=str(event.get("event_kind") or ""),
                    metadata={"enforcement_point": enforcement_point},
                ))
            elif present is True:
                if not str(metadata.get(value_key) or ""):
                    violations.append(TraceGovernanceViolation(
                        code="trace.governance.empty_policy_value",
                        message=(
                            f"Event {index} declares {presence_key!r}=true "
                            f"without a non-empty {value_key!r}"
                        ),
                        event_index=index,
                        event_kind=str(event.get("event_kind") or ""),
                        metadata={"enforcement_point": enforcement_point},
                    ))
            elif not str(metadata.get(absence_key) or ""):
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.missing_policy_absence_reason",
                    message=(
                        f"Event {index} declares {presence_key!r}=false "
                        f"without a non-empty {absence_key!r}"
                    ),
                    event_index=index,
                    event_kind=str(event.get("event_kind") or ""),
                    metadata={"enforcement_point": enforcement_point},
                ))
        version_present = metadata.get("policy_version_present")
        if version_present is True and not str(metadata.get("policy_version") or ""):
            violations.append(TraceGovernanceViolation(
                code="trace.governance.empty_policy_value",
                message=(
                    f"Event {index} declares 'policy_version_present'=true "
                    f"without a non-empty 'policy_version'"
                ),
                event_index=index,
                event_kind=str(event.get("event_kind") or ""),
                metadata={"enforcement_point": enforcement_point},
            ))
        # WS-7 governance-evidence metadata must stay inside the trace-
        # governance forbidden-key families already enforced for all
        # metadata; re-checked here so evidence-bearing events fail loudly
        # under this report alone.
        for key in metadata:
            lowered = str(key).lower()
            if lowered in _FORBIDDEN_TIMESTAMP_KEYS or lowered in _SENSITIVE_METADATA_KEYS:
                violations.append(TraceGovernanceViolation(
                    code="trace.governance.forbidden_evidence_metadata_key",
                    message=(
                        f"Event {index} carries governance-evidence metadata "
                        f"under forbidden key {key!r}"
                    ),
                    event_index=index,
                    event_kind=str(event.get("event_kind") or ""),
                    metadata={"key": str(key)},
                ))
    return TraceGovernanceReport(valid=not violations, violations=violations)
