from __future__ import annotations

import unittest

from chorais.runtime.trace_governance import (
    DefaultTraceGovernanceValidator,
    TraceGovernanceReport,
    TraceGovernanceValidatorProtocol,
    TraceGovernanceViolation,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _event(
    event_id: str,
    event_kind: str,
    source: str,
    logical_time: int,
    metadata: dict | None = None,
) -> dict:
    return {
        "event_id": event_id,
        "event_kind": event_kind,
        "source": source,
        "logical_time": logical_time,
        "metadata": metadata or {},
    }


def _minimal_valid_trace() -> list[dict]:
    """Smallest well-formed trace that satisfies all governance rules."""
    return [
        _event("e1", "runtime_loop_start", "runtime_loop", 1,
               {"entry_stage_id": "s1"}),
        _event("e2", "stage_execution_start", "runtime_loop", 2,
               {"stage_id": "s1"}),
     _event("e3", "routing_start", "router", 3,
         {"stage_id": "s1", "outgoing_transition_count": 0}),
     _event("e4", "routing_terminated", "router", 4,
         {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
     _event("e5", "stage_execution_end", "runtime_loop", 5,
         {"stage_id": "s1", "status": "success"}),
     _event("e6", "runtime_loop_terminated", "runtime_loop", 6,
               {"termination_reason": "no_outgoing_transitions", "status": "terminated"}),
    ]


def _violation_codes(report: TraceGovernanceReport) -> list[str]:
    return [v.code for v in report.violations]


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestTraceGovernanceX547B(unittest.TestCase):

    def setUp(self) -> None:
        self.validator = DefaultTraceGovernanceValidator()

    # ------------------------------------------------------------------
    # AC1 — protocol compliance
    # ------------------------------------------------------------------

    def test_implements_protocol(self) -> None:
        self.assertTrue(callable(getattr(self.validator, "validate", None)))
        self.assertTrue(hasattr(TraceGovernanceValidatorProtocol, "validate"))
        report = self.validator.validate([])
        self.assertIsInstance(report, TraceGovernanceReport)
        self.assertIsInstance(report.violations, list)

    # ------------------------------------------------------------------
    # AC2 / AC6 — valid trace produces no violations
    # ------------------------------------------------------------------

    def test_valid_trace_is_clean(self) -> None:
        report = self.validator.validate(_minimal_valid_trace())
        self.assertTrue(report.valid)
        self.assertEqual(report.violations, [])

    def test_empty_trace_is_clean(self) -> None:
        report = self.validator.validate([])
        self.assertTrue(report.valid)
        self.assertEqual(report.violations, [])

    # ------------------------------------------------------------------
    # Missing required events
    # ------------------------------------------------------------------

    def test_loop_start_without_terminated_is_violation(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
            _event("e3", "stage_execution_end", "runtime_loop", 3,
                   {"stage_id": "s1", "status": "success"}),
            # runtime_loop_terminated intentionally omitted
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        self.assertIn("trace.governance.missing_required_event", codes)
        v = next(v for v in report.violations if v.code == "trace.governance.missing_required_event")
        self.assertEqual(v.event_kind, "runtime_loop_terminated")

    def test_unbalanced_stage_events_is_violation(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
             _event("e3", "routing_start", "router", 3,
                 {"stage_id": "s1", "outgoing_transition_count": 0}),
             _event("e4", "routing_terminated", "router", 4,
                 {"stage_id": "s1", "termination_reason": "unhandled_error"}),
            # stage_execution_end missing
             _event("e5", "runtime_loop_terminated", "runtime_loop", 5,
                   {"termination_reason": "max_stage_limit_exceeded"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.missing_required_event", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.missing_required_event"
            and v.event_kind == "stage_execution_end"
        )
        self.assertEqual(v.metadata["start_count"], 1)
        self.assertEqual(v.metadata["end_count"], 0)

    def test_unbalanced_tool_events_is_violation(self) -> None:
        trace = _minimal_valid_trace() + [
            _event("e5", "tool_invocation_start", "tool_invoker", 5,
                   {"stage_id": "s1", "tool_id": "web_search", "invocation_index": 0}),
            # tool_invocation_end missing
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.missing_required_event", _violation_codes(report))

    def test_unbalanced_memory_events_is_violation(self) -> None:
        trace = _minimal_valid_trace() + [
            _event("e5", "memory_operation_start", "stage_executor", 5,
                   {"stage_id": "s1", "operation": "read", "scope": "user_context"}),
            # memory_operation_end missing
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.missing_required_event", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.missing_required_event"
        )
        self.assertEqual(v.event_kind, "memory_operation_end")

    # ------------------------------------------------------------------
    # Forbidden events
    # ------------------------------------------------------------------

    def test_forbidden_wall_clock_timestamp_in_metadata(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1", "timestamp": "2026-04-07T00:00:00Z"}),
             _event("e2", "stage_execution_start", "runtime_loop", 2,
                 {"stage_id": "s1"}),
             _event("e3", "routing_start", "router", 3,
                 {"stage_id": "s1", "outgoing_transition_count": 0}),
             _event("e4", "routing_terminated", "router", 4,
                 {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
             _event("e5", "stage_execution_end", "runtime_loop", 5,
                 {"stage_id": "s1", "status": "success"}),
             _event("e6", "runtime_loop_terminated", "runtime_loop", 6,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.forbidden_timestamp", _violation_codes(report))
        v = next(v for v in report.violations if v.code == "trace.governance.forbidden_timestamp")
        self.assertEqual(v.event_index, 0)
        self.assertEqual(v.metadata["field"], "timestamp")

    def test_forbidden_sensitive_payload_in_metadata(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1", "api_key": "sk-abc123"}),
             _event("e2", "stage_execution_start", "runtime_loop", 2,
                 {"stage_id": "s1"}),
             _event("e3", "routing_start", "router", 3,
                 {"stage_id": "s1", "outgoing_transition_count": 0}),
             _event("e4", "routing_terminated", "router", 4,
                 {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
             _event("e5", "stage_execution_end", "runtime_loop", 5,
                 {"stage_id": "s1", "status": "success"}),
             _event("e6", "runtime_loop_terminated", "runtime_loop", 6,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.forbidden_sensitive_payload", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.forbidden_sensitive_payload"
        )
        self.assertEqual(v.metadata["field"], "api_key")

    def test_multiple_forbidden_patterns_all_reported(self) -> None:
        trace = [
            _event("e1", "error_raised", "stage_executor", 1,
                   {"stage_id": "s1", "wall_clock": "2026-04-07", "password": "hunter2"}),
        ]
        report = self.validator.validate(trace)
        codes = _violation_codes(report)
        self.assertIn("trace.governance.forbidden_timestamp", codes)
        self.assertIn("trace.governance.forbidden_sensitive_payload", codes)

    # ------------------------------------------------------------------
    # Logical clock regressions
    # ------------------------------------------------------------------

    def test_logical_time_regression_detected(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 5,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 3,  # REGRESSES
                   {"stage_id": "s1"}),
             _event("e3", "routing_start", "router", 6,
                 {"stage_id": "s1", "outgoing_transition_count": 0}),
             _event("e4", "routing_terminated", "router", 7,
                 {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
             _event("e5", "stage_execution_end", "runtime_loop", 8,
                   {"stage_id": "s1", "status": "success"}),
             _event("e6", "runtime_loop_terminated", "runtime_loop", 9,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.logical_time_regression", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.logical_time_regression"
        )
        self.assertEqual(v.event_index, 1)
        self.assertEqual(v.metadata["logical_time"], 3)
        self.assertEqual(v.metadata["prev_logical_time"], 5)

    # ------------------------------------------------------------------
    # Misordered start/end events
    # ------------------------------------------------------------------

    def test_stage_end_without_start_is_ordering_violation(self) -> None:
        # Provide an end for a stage_id that has no matching start.
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
             _event("e2", "routing_start", "router", 2,
                 {"stage_id": "s1", "outgoing_transition_count": 0}),
             _event("e3", "routing_terminated", "router", 3,
                 {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
             _event("e4", "stage_execution_end", "runtime_loop", 4,
                   {"stage_id": "s1", "status": "success"}),
            # No stage_execution_start for s1
             _event("e5", "runtime_loop_terminated", "runtime_loop", 5,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        # Both missing_required_event (unbalanced) and invalid ordering are expected
        self.assertIn("trace.governance.invalid_stage_event_order", codes)

    def test_tool_end_without_start_is_ordering_violation(self) -> None:
        # tool_invocation_end present with no tool_invocation_start.
        trace = _minimal_valid_trace() + [
            _event("e5", "tool_invocation_end", "tool_invoker", 5,
                   {"stage_id": "s1", "success": True, "error_count": 0}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        # missing_required_event from imbalance AND invalid ordering from end-without-start
        self.assertTrue(
            "trace.governance.invalid_operation_event_order" in codes
            or "trace.governance.missing_required_event" in codes
        )

    def test_memory_end_without_start_is_ordering_violation(self) -> None:
        trace = _minimal_valid_trace() + [
            _event("e5", "memory_operation_end", "stage_executor", 5,
                   {"stage_id": "s1", "operation": "read", "scope": "user",
                    "status": "success"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        self.assertIn("trace.governance.invalid_operation_event_order", codes)

    # ------------------------------------------------------------------
    # Unknown event kinds / unexpected fields (schema drift)
    # ------------------------------------------------------------------

    def test_unknown_event_kind_detected(self) -> None:
        trace = [
            _event("e1", "non_existent_event_kind", "runtime_loop", 1, {}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.unknown_event_kind", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.unknown_event_kind"
        )
        self.assertEqual(v.event_index, 0)
        self.assertEqual(v.metadata["event_kind"], "non_existent_event_kind")

    def test_unexpected_top_level_field_detected(self) -> None:
        event = _event("e1", "runtime_loop_start", "runtime_loop", 1,
                       {"entry_stage_id": "s1"})
        event["extra_drift_field"] = "unexpected"
        trace = [
            event,
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
            _event("e3", "routing_start", "router", 3,
                   {"stage_id": "s1", "outgoing_transition_count": 0}),
            _event("e4", "routing_terminated", "router", 4,
                   {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
            _event("e5", "stage_execution_end", "runtime_loop", 5,
                   {"stage_id": "s1", "status": "success"}),
            _event("e6", "runtime_loop_terminated", "runtime_loop", 6,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.unexpected_field", _violation_codes(report))
        v = next(v for v in report.violations if v.code == "trace.governance.unexpected_field")
        self.assertIn("extra_drift_field", v.metadata["unexpected_fields"])

    def test_missing_required_field_detected(self) -> None:
        # Build an event missing 'source'
        event = {
            "event_id": "e1",
            "event_kind": "runtime_loop_start",
            # source intentionally omitted
            "logical_time": 1,
            "metadata": {"entry_stage_id": "s1"},
        }
        report = self.validator.validate([event])
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.missing_required_field", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.missing_required_field"
        )
        self.assertEqual(v.metadata["field"], "source")

    def test_invalid_source_for_constrained_event_detected(self) -> None:
        # tool_invocation_start must have source in {tool_invoker, stage_executor},
        # not memory_adapter.
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
            _event("e3", "tool_invocation_start", "memory_adapter", 3,
                   {"stage_id": "s1", "tool_id": "calc", "invocation_index": 0}),
            _event("e4", "tool_invocation_end", "memory_adapter", 4,
                   {"stage_id": "s1", "success": True, "error_count": 0}),
            _event("e5", "routing_start", "router", 5,
                   {"stage_id": "s1", "outgoing_transition_count": 0}),
            _event("e6", "routing_terminated", "router", 6,
                   {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
            _event("e7", "stage_execution_end", "runtime_loop", 7,
                   {"stage_id": "s1", "status": "success"}),
            _event("e8", "runtime_loop_terminated", "runtime_loop", 8,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.invalid_source_for_event", _violation_codes(report))
        v = next(
            v for v in report.violations
            if v.code == "trace.governance.invalid_source_for_event"
        )
        self.assertEqual(v.event_kind, "tool_invocation_start")
        self.assertIn("tool_invoker", v.metadata["allowed_sources"])
        self.assertEqual(v.metadata["source"], "memory_adapter")

    # ------------------------------------------------------------------
    # AC6 — determinism
    # ------------------------------------------------------------------

    def test_deterministic_across_runs(self) -> None:
        # Use a trace that triggers several violation kinds.
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 10,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 8,  # regression
                   {"stage_id": "s1"}),
        ]
        report_a = self.validator.validate(trace)
        report_b = self.validator.validate(trace)

        self.assertEqual(report_a.valid, report_b.valid)
        self.assertEqual(len(report_a.violations), len(report_b.violations))
        for va, vb in zip(report_a.violations, report_b.violations):
            self.assertEqual(va.code, vb.code)
            self.assertEqual(va.event_kind, vb.event_kind)
            self.assertEqual(va.event_index, vb.event_index)
            self.assertEqual(va.metadata, vb.metadata)

    def test_stage_error_status_requires_error_raised(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
            _event("e3", "routing_start", "router", 3,
                   {"stage_id": "s1", "outgoing_transition_count": 0}),
            _event("e4", "routing_terminated", "router", 4,
                   {"stage_id": "s1", "termination_reason": "unhandled_error"}),
            _event("e5", "stage_execution_end", "runtime_loop", 5,
                   {"stage_id": "s1", "status": "error"}),
            _event("e6", "runtime_loop_terminated", "runtime_loop", 6,
                   {"termination_reason": "unhandled_error", "status": "error"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        self.assertIn("trace.governance.missing_required_event", _violation_codes(report))
        violation = next(
            v for v in report.violations
            if v.code == "trace.governance.missing_required_event" and v.event_kind == "error_raised"
        )
        self.assertEqual(violation.metadata["stage_id"], "s1")

    def test_policy_error_requires_policy_violation(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            _event("e2", "stage_execution_start", "runtime_loop", 2,
                   {"stage_id": "s1"}),
            _event("e3", "error_raised", "stage_executor", 3,
                   {"stage_id": "s1", "code": "runtime.policy.tool_not_allowed", "origin": "stage_executor"}),
            _event("e4", "routing_start", "router", 4,
                   {"stage_id": "s1", "outgoing_transition_count": 0}),
            _event("e5", "routing_terminated", "router", 5,
                   {"stage_id": "s1", "termination_reason": "policy_violation"}),
            _event("e6", "stage_execution_end", "runtime_loop", 6,
                   {"stage_id": "s1", "status": "error"}),
            _event("e7", "runtime_loop_terminated", "runtime_loop", 7,
                   {"termination_reason": "policy_violation", "status": "error"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        self.assertIn("trace.governance.missing_required_event", codes)
        violation = next(
            v for v in report.violations
            if v.code == "trace.governance.missing_required_event" and v.event_kind == "policy_violation"
        )
        self.assertEqual(violation.metadata["code"], "runtime.policy.tool_not_allowed")

    def test_stage_boundaries_enforced_for_tool_and_memory_events(self) -> None:
        trace = [
            _event("e1", "runtime_loop_start", "runtime_loop", 1,
                   {"entry_stage_id": "s1"}),
            # tool event occurs before stage_execution_start for s1
            _event("e2", "tool_invocation_start", "tool_invoker", 2,
                   {"stage_id": "s1", "tool_id": "search", "invocation_index": 0}),
            _event("e3", "tool_invocation_end", "tool_invoker", 3,
                   {"stage_id": "s1", "success": True, "error_count": 0}),
            _event("e4", "stage_execution_start", "runtime_loop", 4,
                   {"stage_id": "s1"}),
            _event("e5", "routing_start", "router", 5,
                   {"stage_id": "s1", "outgoing_transition_count": 0}),
            _event("e6", "routing_terminated", "router", 6,
                   {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"}),
            _event("e7", "stage_execution_end", "runtime_loop", 7,
                   {"stage_id": "s1", "status": "success"}),
            # memory event occurs after stage_execution_end for s1
            _event("e8", "memory_operation_start", "stage_executor", 8,
                   {"stage_id": "s1", "operation": "read", "scope": "user_context"}),
            _event("e9", "memory_operation_end", "stage_executor", 9,
                   {"stage_id": "s1", "operation": "read", "scope": "user_context", "status": "success"}),
            _event("e10", "runtime_loop_terminated", "runtime_loop", 10,
                   {"termination_reason": "no_outgoing_transitions"}),
        ]
        report = self.validator.validate(trace)
        self.assertFalse(report.valid)
        codes = _violation_codes(report)
        self.assertIn("trace.governance.invalid_stage_event_order", codes)


if __name__ == "__main__":
    unittest.main()
