from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol

from .runtime_classes import RuntimeTraceEvent
from .runtime_loop_observability import RuntimeObservabilityReport


@dataclass
class PolicyViolationSummary:
    code: str
    origin: str
    stage_id: str | None
    tool_id: str | None
    provider_id: str | None
    scope: str | None
    severity: str


@dataclass
class ToolUsageSummary:
    tool_id: str
    provider_id: str | None
    invocations: int
    stages: list[str]


@dataclass
class MemoryUsageSummary:
    scope: str
    reads: int
    writes: int
    searches: int
    deletes: int
    stages: list[str]


@dataclass
class AuditAnomaly:
    code: str
    message: str
    metadata: dict[str, Any]


@dataclass
class AuditReport:
    policy_violations: list[PolicyViolationSummary]
    tool_usage: list[ToolUsageSummary]
    memory_usage: list[MemoryUsageSummary]
    routing_path: list[str]
    termination_reason: str | None
    anomalies: list[AuditAnomaly]
    diagnostics: dict[str, Any]


class TraceAuditorProtocol(Protocol):
    def audit(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        observability: RuntimeObservabilityReport,
    ) -> AuditReport:
        ...


class DefaultTraceAuditor:
    def audit(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        observability: RuntimeObservabilityReport,
    ) -> AuditReport:
        sorted_trace = sorted(trace, key=lambda e: int(e.get("logical_time", 0)))

        routing_path = self._extract_routing_path(sorted_trace)
        policy_violations = self._extract_policy_violations(sorted_trace)
        tool_usage = self._extract_tool_usage(sorted_trace)
        memory_usage = self._extract_memory_usage(sorted_trace)
        termination_reason = self._extract_termination_reason(sorted_trace, observability)
        anomalies = self._detect_anomalies(sorted_trace, observability)

        return AuditReport(
            policy_violations=policy_violations,
            tool_usage=tool_usage,
            memory_usage=memory_usage,
            routing_path=routing_path,
            termination_reason=termination_reason,
            anomalies=anomalies,
            diagnostics={
                "total_events_scanned": len(trace),
                "stages_in_path": len(routing_path),
                "tool_kinds": len(tool_usage),
                "memory_scopes": len(memory_usage),
            },
        )

    def _extract_routing_path(self, trace: list[RuntimeTraceEvent]) -> list[str]:
        path: list[str] = []
        for event in trace:
            if event.get("event_kind") == "stage_execution_start":
                stage_id = str(event.get("metadata", {}).get("stage_id", ""))
                if stage_id:
                    path.append(stage_id)
        return path

    def _extract_policy_violations(self, trace: list[RuntimeTraceEvent]) -> list[PolicyViolationSummary]:
        violations: list[PolicyViolationSummary] = []
        for event in trace:
            if event.get("event_kind") == "policy_violation":
                meta = event.get("metadata", {})
                raw_stage_id = meta.get("stage_id")
                raw_tool_id = meta.get("tool_id")
                raw_provider_id = meta.get("provider_id")
                raw_scope = meta.get("scope")
                violations.append(PolicyViolationSummary(
                    code=str(meta.get("code", "")),
                    origin=str(event.get("source", "")),
                    stage_id=str(raw_stage_id) if raw_stage_id is not None else None,
                    tool_id=str(raw_tool_id) if raw_tool_id is not None else None,
                    provider_id=str(raw_provider_id) if raw_provider_id is not None else None,
                    scope=str(raw_scope) if raw_scope is not None else None,
                    severity=str(meta.get("severity", "error")),
                ))
        return violations

    def _extract_tool_usage(self, trace: list[RuntimeTraceEvent]) -> list[ToolUsageSummary]:
        by_tool: dict[str, dict[str, Any]] = {}
        for event in trace:
            if event.get("event_kind") == "tool_invocation_start":
                meta = event.get("metadata", {})
                tool_id = str(meta.get("tool_id", ""))
                if not tool_id:
                    continue
                provider_id = meta.get("provider_id")
                stage_id = str(meta.get("stage_id", ""))
                if tool_id not in by_tool:
                    by_tool[tool_id] = {
                        "tool_id": tool_id,
                        "provider_id": provider_id,
                        "invocations": 0,
                        "stages": [],
                    }
                by_tool[tool_id]["invocations"] += 1
                if stage_id and stage_id not in by_tool[tool_id]["stages"]:
                    by_tool[tool_id]["stages"].append(stage_id)
        return [
            ToolUsageSummary(
                tool_id=entry["tool_id"],
                provider_id=entry["provider_id"],
                invocations=entry["invocations"],
                stages=list(entry["stages"]),
            )
            for entry in by_tool.values()
        ]

    def _extract_memory_usage(self, trace: list[RuntimeTraceEvent]) -> list[MemoryUsageSummary]:
        by_scope: dict[str, dict[str, Any]] = {}
        for event in trace:
            if event.get("event_kind") == "memory_operation_start":
                meta = event.get("metadata", {})
                scope = str(meta.get("scope", ""))
                operation = str(meta.get("operation", ""))
                stage_id = str(meta.get("stage_id", ""))
                if not scope:
                    continue
                if scope not in by_scope:
                    by_scope[scope] = {
                        "scope": scope,
                        "reads": 0,
                        "writes": 0,
                        "searches": 0,
                        "deletes": 0,
                        "stages": [],
                    }
                op_key = {
                    "read": "reads",
                    "write": "writes",
                    "search": "searches",
                    "delete": "deletes",
                }.get(operation)
                if op_key is not None:
                    by_scope[scope][op_key] += 1
                if stage_id and stage_id not in by_scope[scope]["stages"]:
                    by_scope[scope]["stages"].append(stage_id)
        return [
            MemoryUsageSummary(
                scope=entry["scope"],
                reads=entry["reads"],
                writes=entry["writes"],
                searches=entry["searches"],
                deletes=entry["deletes"],
                stages=list(entry["stages"]),
            )
            for entry in by_scope.values()
        ]

    def _extract_termination_reason(
        self,
        trace: list[RuntimeTraceEvent],
        observability: RuntimeObservabilityReport,
    ) -> str | None:
        for event in reversed(trace):
            if event.get("event_kind") == "runtime_loop_terminated":
                reason = event.get("metadata", {}).get("termination_reason")
                if reason is not None:
                    return str(reason)
        return observability.termination_reason

    def _detect_anomalies(
        self,
        trace: list[RuntimeTraceEvent],
        observability: RuntimeObservabilityReport,
    ) -> list[AuditAnomaly]:
        anomalies: list[AuditAnomaly] = []

        stage_end_count = sum(1 for e in trace if e.get("event_kind") == "stage_execution_end")
        if stage_end_count != observability.total_stages_executed:
            anomalies.append(AuditAnomaly(
                code="runtime.audit.observability_mismatch",
                message=(
                    f"Stage execution count mismatch: trace has {stage_end_count}, "
                    f"observability reports {observability.total_stages_executed}"
                ),
                metadata={
                    "field": "total_stages_executed",
                    "trace_count": stage_end_count,
                    "observability_count": observability.total_stages_executed,
                },
            ))

        tool_count = sum(1 for e in trace if e.get("event_kind") == "tool_invocation_start")
        if tool_count != observability.total_tool_invocations:
            anomalies.append(AuditAnomaly(
                code="runtime.audit.observability_mismatch",
                message=(
                    f"Tool invocation count mismatch: trace has {tool_count}, "
                    f"observability reports {observability.total_tool_invocations}"
                ),
                metadata={
                    "field": "total_tool_invocations",
                    "trace_count": tool_count,
                    "observability_count": observability.total_tool_invocations,
                },
            ))

        mem_op_count = sum(1 for e in trace if e.get("event_kind") == "memory_operation_end")
        if mem_op_count == 0:
            legacy_kinds = {"memory_read", "memory_write", "memory_search", "memory_delete"}
            mem_op_count = sum(1 for e in trace if e.get("event_kind") in legacy_kinds)
        if mem_op_count != observability.total_memory_operations:
            anomalies.append(AuditAnomaly(
                code="runtime.audit.observability_mismatch",
                message=(
                    f"Memory operation count mismatch: trace has {mem_op_count}, "
                    f"observability reports {observability.total_memory_operations}"
                ),
                metadata={
                    "field": "total_memory_operations",
                    "trace_count": mem_op_count,
                    "observability_count": observability.total_memory_operations,
                },
            ))

        policy_count = sum(1 for e in trace if e.get("event_kind") == "policy_violation")
        if policy_count != observability.policy_violations:
            anomalies.append(AuditAnomaly(
                code="runtime.audit.observability_mismatch",
                message=(
                    f"Policy violation count mismatch: trace has {policy_count}, "
                    f"observability reports {observability.policy_violations}"
                ),
                metadata={
                    "field": "policy_violations",
                    "trace_count": policy_count,
                    "observability_count": observability.policy_violations,
                },
            ))

        return anomalies


__all__ = [
    "AuditAnomaly",
    "AuditReport",
    "DefaultTraceAuditor",
    "MemoryUsageSummary",
    "PolicyViolationSummary",
    "ToolUsageSummary",
    "TraceAuditorProtocol",
]
