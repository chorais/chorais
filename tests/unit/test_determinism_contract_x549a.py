from __future__ import annotations

import unittest

from chorais.runtime.determinism_contract import (
    DefaultDeterminismContractValidator,
    DeterminismContractReport,
    DeterminismContractValidatorProtocol,
)
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)
from chorais.runtime.runtime_loop import RuntimeResult
from chorais.runtime.runtime_loop_observability import RuntimeObservabilityReport


class TestDeterminismContractX549A(unittest.TestCase):
    def _context(self, metadata: dict | None = None) -> PersonaRuntimeContext:
        base = {
            "governance_schema_version": "chorais-governance:1.0.0",
            "tool_policies": {},
            "memory_policies": {},
            "trace_policies": {},
            "routing_policies": {},
            "termination_policies": {},
            "sensitive_data_rules": [],
            "max_stages_executed": 10,
            "max_tool_calls": 4,
            "memory_scope_permissions": ["session"],
        }
        if metadata:
            base.update(metadata)

        return PersonaRuntimeContext(
            persona_id="Analyst@1.0",
            correlation_id="corr-fixed",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fixed",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fixed",
            governance_metadata=base,
        )

    def _plan(self) -> ExecutablePlan:
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        return ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": s1},
            transition_graph={"s1": ()},
            stage_policies={},
            tool_policies={},
        )

    def _trace(self) -> list[dict]:
        return [
            {
                "event_id": "runtime_loop:00000001:runtime_loop_start",
                "event_kind": "runtime_loop_start",
                "source": "runtime_loop",
                "logical_time": 1,
                "metadata": {
                    "stage_id": "runtime_loop",
                    "entry_stage_id": "s1",
                    "canonical_runtime_step_ids": ["plan:s1"],
                },
            },
            {
                "event_id": "s1:00000002:stage_execution_start",
                "event_kind": "stage_execution_start",
                "source": "runtime_loop",
                "logical_time": 2,
                "metadata": {"stage_id": "s1"},
            },
            {
                "event_id": "s1:00000003:routing_start",
                "event_kind": "routing_start",
                "source": "router",
                "logical_time": 3,
                "metadata": {"stage_id": "s1", "outgoing_transition_count": 0},
            },
            {
                "event_id": "s1:00000004:routing_terminated",
                "event_kind": "routing_terminated",
                "source": "router",
                "logical_time": 4,
                "metadata": {"stage_id": "s1", "termination_reason": "no_outgoing_transitions"},
            },
            {
                "event_id": "s1:00000005:stage_execution_end",
                "event_kind": "stage_execution_end",
                "source": "runtime_loop",
                "logical_time": 5,
                "metadata": {"stage_id": "s1", "status": "terminated"},
            },
            {
                "event_id": "runtime_loop:00000006:runtime_loop_terminated",
                "event_kind": "runtime_loop_terminated",
                "source": "runtime_loop",
                "logical_time": 6,
                "metadata": {
                    "stage_id": "runtime_loop",
                    "termination_reason": "no_outgoing_transitions",
                    "status": "terminated",
                },
            },
        ]

    def _result(
        self,
        trace: list[dict],
        *,
        status: str = "terminated",
        termination_reason: str | None = "no_outgoing_transitions",
    ) -> RuntimeResult:
        return RuntimeResult(
            status=status,
            final_stage_id="s1",
            termination_reason=termination_reason,
            accumulated_outputs={},
            memory_deltas={},
            trace=list(trace),
            canonical_errors=[],
            observability_report=RuntimeObservabilityReport(
                total_stages_executed=1,
                total_tool_invocations=0,
                total_memory_operations=0,
                policy_violations=0,
                routing_decisions=1,
                termination_reason="no_outgoing_transitions",
                logical_time_end=6,
                diagnostics={},
            ),
        )

    def test_protocol_surface(self) -> None:
        validator = DefaultDeterminismContractValidator()
        self.assertTrue(callable(getattr(validator, "validate", None)))
        self.assertTrue(hasattr(DeterminismContractValidatorProtocol, "validate"))
        report = validator.validate(
            trace=self._trace(),
            result=self._result(self._trace()),
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        self.assertIsInstance(report, DeterminismContractReport)

    def test_valid_contract_passes(self) -> None:
        trace = self._trace()
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=self._result(trace),
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        self.assertTrue(report.valid)
        self.assertEqual(report.violations, [])

    def test_invalid_input_detected(self) -> None:
        trace = self._trace()
        bad_context = self._context({"timestamp": "2026-04-07T00:00:00Z"})
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=self._result(trace),
            context=bad_context,
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1", logical_time=3),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.invalid_input", codes)

    def test_execution_drift_detected(self) -> None:
        trace = self._trace()
        result = self._result([])
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=result,
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.execution_drift", codes)

    def test_trace_drift_detected(self) -> None:
        trace = self._trace()
        trace[2]["source"] = "memory_adapter"  # invalid source for routing_start
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=self._result(trace),
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.trace_drift", codes)

    def test_trace_drift_detected_when_runtime_steps_missing(self) -> None:
        trace = self._trace()
        trace[0]["metadata"].pop("canonical_runtime_step_ids", None)
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=self._result(trace),
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.trace_drift", codes)

    def test_termination_drift_detected(self) -> None:
        trace = self._trace()
        result = self._result(trace, termination_reason="other_reason")
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=result,
            context=self._context(),
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.termination_drift", codes)

    def test_schema_drift_detected_from_missing_governance_keys(self) -> None:
        trace = self._trace()
        context = PersonaRuntimeContext(
            persona_id="Analyst@1.0",
            correlation_id="corr-fixed",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fixed",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fixed",
            governance_metadata={
                "tool_policies": {},
                # memory_policies intentionally missing
                "trace_policies": {},
                "routing_policies": {},
                "termination_policies": {},
                "sensitive_data_rules": [],
                "max_stages_executed": 10,
                "max_tool_calls": 4,
                "memory_scope_permissions": ["session"],
            },
        )
        report = DefaultDeterminismContractValidator().validate(
            trace=trace,
            result=self._result(trace),
            context=context,
            plan=self._plan(),
            initial_state=RuntimeState(current_stage_id="s1"),
        )
        codes = [v.code for v in report.violations]
        self.assertIn("runtime.determinism.schema_drift", codes)

    def test_same_input_same_output_report(self) -> None:
        validator = DefaultDeterminismContractValidator()
        trace = self._trace()
        result = self._result(trace)
        context = self._context()
        plan = self._plan()
        initial = RuntimeState(current_stage_id="s1")

        report_a = validator.validate(
            trace=list(trace),
            result=result,
            context=context,
            plan=plan,
            initial_state=initial,
        )
        report_b = validator.validate(
            trace=list(trace),
            result=result,
            context=context,
            plan=plan,
            initial_state=initial,
        )

        self.assertEqual(report_a.valid, report_b.valid)
        self.assertEqual(report_a.violations, report_b.violations)


if __name__ == "__main__":
    unittest.main()
