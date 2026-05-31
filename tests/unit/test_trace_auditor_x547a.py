from __future__ import annotations

import unittest

from chorais.runtime.runtime_loop_observability import RuntimeObservabilityReport
from chorais.runtime.trace_auditor import (
    AuditAnomaly,
    AuditReport,
    DefaultTraceAuditor,
    MemoryUsageSummary,
    PolicyViolationSummary,
    ToolUsageSummary,
    TraceAuditorProtocol,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _event(
    event_id: str,
    event_kind: str,
    source: str = "stage_executor",
    logical_time: int = 1,
    metadata: dict | None = None,
) -> dict:
    return {
        "event_id": event_id,
        "event_kind": event_kind,
        "source": source,
        "logical_time": logical_time,
        "metadata": metadata or {},
    }


def _observability(
    stages: int = 0,
    tools: int = 0,
    memory: int = 0,
    policy_violations: int = 0,
    routing_decisions: int = 0,
    termination_reason: str | None = None,
) -> RuntimeObservabilityReport:
    return RuntimeObservabilityReport(
        total_stages_executed=stages,
        total_tool_invocations=tools,
        total_memory_operations=memory,
        policy_violations=policy_violations,
        routing_decisions=routing_decisions,
        termination_reason=termination_reason,
        logical_time_end=100,
        diagnostics={},
    )


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestTraceAuditorX547A(unittest.TestCase):

    def setUp(self) -> None:
        self.auditor = DefaultTraceAuditor()

    # ------------------------------------------------------------------
    # AC1 — protocol compliance
    # ------------------------------------------------------------------

    def test_implements_trace_auditor_protocol(self) -> None:
        # Structural check: audit method exists and is callable
        self.assertTrue(callable(getattr(self.auditor, "audit", None)))
        # Verify the protocol method itself is accessible and that DefaultTraceAuditor
        # satisfies the structural contract by calling it with keyword-only args.
        obs = _observability()
        result = self.auditor.audit(trace=[], observability=obs)
        self.assertIsInstance(result, AuditReport)
        # Verify TraceAuditorProtocol is defined and has the expected method
        self.assertTrue(hasattr(TraceAuditorProtocol, "audit"))

    # ------------------------------------------------------------------
    # Linear run — routing path and counts
    # ------------------------------------------------------------------

    def test_linear_run_routing_path_and_counts(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", source="runtime_loop", logical_time=1,
                   metadata={"entry_stage_id": "s1"}),
            _event("e2", "runtime_loop_observability_start", source="runtime_loop", logical_time=2, metadata={}),
            _event("e3", "stage_execution_start", source="runtime_loop", logical_time=3,
                   metadata={"stage_id": "s1"}),
            _event("e4", "stage_execution_end", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s1", "status": "success"}),
            _event("e5", "stage_execution_start", source="runtime_loop", logical_time=5,
                   metadata={"stage_id": "s2"}),
            _event("e6", "stage_execution_end", source="runtime_loop", logical_time=6,
                   metadata={"stage_id": "s2", "status": "success"}),
            _event("e7", "stage_execution_start", source="runtime_loop", logical_time=7,
                   metadata={"stage_id": "s3"}),
            _event("e8", "stage_execution_end", source="runtime_loop", logical_time=8,
                   metadata={"stage_id": "s3", "status": "success"}),
            _event("e9", "runtime_loop_terminated", source="runtime_loop", logical_time=9,
                   metadata={"termination_reason": "no_outgoing_transitions", "status": "terminated"}),
        ]
        obs = _observability(stages=3, termination_reason="no_outgoing_transitions")
        report = self.auditor.audit(trace=trace, observability=obs)

        self.assertEqual(report.routing_path, ["s1", "s2", "s3"])
        self.assertEqual(report.termination_reason, "no_outgoing_transitions")
        self.assertEqual(report.policy_violations, [])
        self.assertEqual(report.tool_usage, [])
        self.assertEqual(report.memory_usage, [])
        self.assertEqual(report.anomalies, [])
        self.assertIsInstance(report, AuditReport)
        self.assertEqual(report.diagnostics["stages_in_path"], 3)

    # ------------------------------------------------------------------
    # Branching run — correct stage order
    # ------------------------------------------------------------------

    def test_branching_run_stage_order(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "routing_selected", source="router", logical_time=2,
                   metadata={"stage_id": "s1", "next_stage_id": "s3", "route_kind": "conditional"}),
            _event("e3", "stage_execution_end", source="runtime_loop", logical_time=3,
                   metadata={"stage_id": "s1", "status": "success"}),
            _event("e4", "stage_execution_start", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s3"}),
            _event("e5", "routing_selected", source="router", logical_time=5,
                   metadata={"stage_id": "s3", "next_stage_id": "s5", "route_kind": "conditional"}),
            _event("e6", "stage_execution_end", source="runtime_loop", logical_time=6,
                   metadata={"stage_id": "s3", "status": "success"}),
            _event("e7", "stage_execution_start", source="runtime_loop", logical_time=7,
                   metadata={"stage_id": "s5"}),
            _event("e8", "stage_execution_end", source="runtime_loop", logical_time=8,
                   metadata={"stage_id": "s5", "status": "success"}),
            _event("e9", "runtime_loop_terminated", source="runtime_loop", logical_time=9,
                   metadata={"termination_reason": "no_outgoing_transitions", "status": "terminated"}),
        ]
        obs = _observability(stages=3, routing_decisions=2,
                             termination_reason="no_outgoing_transitions")
        report = self.auditor.audit(trace=trace, observability=obs)

        self.assertEqual(report.routing_path, ["s1", "s3", "s5"])
        self.assertEqual(report.anomalies, [])

    # ------------------------------------------------------------------
    # Policy violations surfaced correctly
    # ------------------------------------------------------------------

    def test_policy_violations_surfaced(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "policy_violation", source="stage_executor", logical_time=2,
                   metadata={
                       "stage_id": "s1",
                       "code": "runtime.policy.tool_not_allowed",
                       "severity": "error",
                   }),
            _event("e3", "policy_violation", source="memory_adapter", logical_time=3,
                   metadata={
                       "stage_id": "s1",
                       "code": "runtime.policy.memory_operation_disallowed",
                       "severity": "warning",
                   }),
            _event("e4", "stage_execution_end", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s1", "status": "error"}),
            _event("e5", "runtime_loop_terminated", source="runtime_loop", logical_time=5,
                   metadata={"termination_reason": "policy_violation", "status": "error"}),
        ]
        obs = _observability(stages=1, policy_violations=2, termination_reason="policy_violation")
        report = self.auditor.audit(trace=trace, observability=obs)

        self.assertEqual(len(report.policy_violations), 2)

        pv0 = report.policy_violations[0]
        self.assertEqual(pv0.code, "runtime.policy.tool_not_allowed")
        self.assertEqual(pv0.origin, "stage_executor")
        self.assertEqual(pv0.stage_id, "s1")
        self.assertEqual(pv0.severity, "error")
        self.assertIsNone(pv0.tool_id)
        self.assertIsNone(pv0.provider_id)
        self.assertIsNone(pv0.scope)

        pv1 = report.policy_violations[1]
        self.assertEqual(pv1.code, "runtime.policy.memory_operation_disallowed")
        self.assertEqual(pv1.origin, "memory_adapter")
        self.assertEqual(pv1.stage_id, "s1")
        self.assertEqual(pv1.severity, "warning")

        self.assertEqual(report.termination_reason, "policy_violation")
        self.assertEqual(report.anomalies, [])

    # ------------------------------------------------------------------
    # Tool usage aggregated correctly
    # ------------------------------------------------------------------

    def test_tool_usage_aggregated(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "tool_invocation_start", source="tool_invoker", logical_time=2,
                   metadata={"stage_id": "s1", "tool_id": "web_search", "provider_id": "provider:openai"}),
            _event("e3", "tool_invocation_start", source="tool_invoker", logical_time=3,
                   metadata={"stage_id": "s1", "tool_id": "web_search", "provider_id": "provider:openai"}),
            _event("e4", "stage_execution_end", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s1", "status": "success"}),
            _event("e5", "stage_execution_start", source="runtime_loop", logical_time=5,
                   metadata={"stage_id": "s2"}),
            _event("e6", "tool_invocation_start", source="tool_invoker", logical_time=6,
                   metadata={"stage_id": "s2", "tool_id": "web_search", "provider_id": "provider:openai"}),
            _event("e7", "tool_invocation_start", source="tool_invoker", logical_time=7,
                   metadata={"stage_id": "s2", "tool_id": "calculator", "provider_id": None}),
            _event("e8", "stage_execution_end", source="runtime_loop", logical_time=8,
                   metadata={"stage_id": "s2", "status": "success"}),
        ]
        obs = _observability(stages=2, tools=4)
        report = self.auditor.audit(trace=trace, observability=obs)

        tool_by_id = {t.tool_id: t for t in report.tool_usage}
        self.assertIn("web_search", tool_by_id)
        self.assertIn("calculator", tool_by_id)

        ws = tool_by_id["web_search"]
        self.assertEqual(ws.invocations, 3)
        self.assertIn("s1", ws.stages)
        self.assertIn("s2", ws.stages)
        self.assertEqual(ws.provider_id, "provider:openai")

        calc = tool_by_id["calculator"]
        self.assertEqual(calc.invocations, 1)
        self.assertEqual(calc.stages, ["s2"])
        self.assertIsNone(calc.provider_id)

        self.assertEqual(report.anomalies, [])

    # ------------------------------------------------------------------
    # Memory usage aggregated correctly
    # ------------------------------------------------------------------

    def test_memory_usage_aggregated(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "memory_operation_start", source="stage_executor", logical_time=2,
                   metadata={"stage_id": "s1", "operation": "read", "scope": "user_context"}),
            _event("e3", "memory_operation_end", source="stage_executor", logical_time=3,
                   metadata={"stage_id": "s1", "operation": "read", "scope": "user_context", "status": "success"}),
            _event("e4", "memory_operation_start", source="stage_executor", logical_time=4,
                   metadata={"stage_id": "s1", "operation": "write", "scope": "user_context"}),
            _event("e5", "memory_operation_end", source="stage_executor", logical_time=5,
                   metadata={"stage_id": "s1", "operation": "write", "scope": "user_context", "status": "success"}),
            _event("e6", "memory_operation_start", source="stage_executor", logical_time=6,
                   metadata={"stage_id": "s1", "operation": "search", "scope": "global_index"}),
            _event("e7", "memory_operation_end", source="stage_executor", logical_time=7,
                   metadata={"stage_id": "s1", "operation": "search", "scope": "global_index", "status": "success"}),
            _event("e8", "stage_execution_end", source="runtime_loop", logical_time=8,
                   metadata={"stage_id": "s1", "status": "success"}),
        ]
        obs = _observability(stages=1, memory=3)
        report = self.auditor.audit(trace=trace, observability=obs)

        mem_by_scope = {m.scope: m for m in report.memory_usage}
        self.assertIn("user_context", mem_by_scope)
        self.assertIn("global_index", mem_by_scope)

        uc = mem_by_scope["user_context"]
        self.assertEqual(uc.reads, 1)
        self.assertEqual(uc.writes, 1)
        self.assertEqual(uc.searches, 0)
        self.assertEqual(uc.deletes, 0)
        self.assertEqual(uc.stages, ["s1"])

        gi = mem_by_scope["global_index"]
        self.assertEqual(gi.searches, 1)
        self.assertEqual(gi.reads, 0)

        self.assertEqual(report.anomalies, [])

    # ------------------------------------------------------------------
    # Observability mismatch → anomaly emitted
    # ------------------------------------------------------------------

    def test_observability_mismatch_emits_anomaly(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "stage_execution_end", source="runtime_loop", logical_time=2,
                   metadata={"stage_id": "s1", "status": "success"}),
            _event("e3", "stage_execution_start", source="runtime_loop", logical_time=3,
                   metadata={"stage_id": "s2"}),
            _event("e4", "stage_execution_end", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s2", "status": "success"}),
        ]
        # Observability claims 3 stages executed but trace only has 2 stage_execution_end events
        obs = _observability(stages=3)
        report = self.auditor.audit(trace=trace, observability=obs)

        anomaly_codes = [a.code for a in report.anomalies]
        self.assertIn("runtime.audit.observability_mismatch", anomaly_codes)

        stage_anomaly = next(
            a for a in report.anomalies if a.metadata.get("field") == "total_stages_executed"
        )
        self.assertEqual(stage_anomaly.metadata["trace_count"], 2)
        self.assertEqual(stage_anomaly.metadata["observability_count"], 3)

    # ------------------------------------------------------------------
    # Determinism — same inputs → same report
    # ------------------------------------------------------------------

    def test_deterministic_across_runs(self) -> None:
        trace = [
            _event("e1", "stage_execution_start", source="runtime_loop", logical_time=1,
                   metadata={"stage_id": "s1"}),
            _event("e2", "policy_violation", source="stage_executor", logical_time=2,
                   metadata={
                       "stage_id": "s1",
                       "code": "runtime.policy.tool_not_allowed",
                       "severity": "error",
                   }),
            _event("e3", "tool_invocation_start", source="tool_invoker", logical_time=3,
                   metadata={"stage_id": "s1", "tool_id": "tool_a", "provider_id": "provider:v1"}),
            _event("e4", "stage_execution_end", source="runtime_loop", logical_time=4,
                   metadata={"stage_id": "s1", "status": "error"}),
            _event("e5", "runtime_loop_terminated", source="runtime_loop", logical_time=5,
                   metadata={"termination_reason": "policy_violation", "status": "error"}),
        ]
        obs = _observability(stages=1, tools=1, policy_violations=1,
                             termination_reason="policy_violation")

        report_a = self.auditor.audit(trace=trace, observability=obs)
        report_b = self.auditor.audit(trace=trace, observability=obs)

        self.assertEqual(report_a.routing_path, report_b.routing_path)
        self.assertEqual(len(report_a.policy_violations), len(report_b.policy_violations))
        self.assertEqual(report_a.policy_violations[0].code, report_b.policy_violations[0].code)
        self.assertEqual(report_a.policy_violations[0].origin, report_b.policy_violations[0].origin)
        self.assertEqual(len(report_a.tool_usage), len(report_b.tool_usage))
        self.assertEqual(report_a.tool_usage[0].invocations, report_b.tool_usage[0].invocations)
        self.assertEqual(report_a.termination_reason, report_b.termination_reason)
        self.assertEqual(len(report_a.anomalies), len(report_b.anomalies))
        self.assertEqual(report_a.diagnostics, report_b.diagnostics)


if __name__ == "__main__":
    unittest.main()
