from __future__ import annotations

import unittest

from chorais.runtime.determinism_contract import DefaultDeterminismContractValidator
from chorais.runtime.governance_profile_resolver import DefaultGovernanceProfileResolver
from chorais.runtime.runtime_loop import RuntimeResult
from chorais.runtime.trace_compactor import DefaultTraceCompactor, TraceCompactorProtocol
from chorais.runtime.trace_governance import DefaultTraceGovernanceValidator
from tests.runtime_validation.fixtures import (
    fixture_linear_happy_path,
    fixture_policy_violation_fatal,
)
from tests.runtime_validation.harness import (
    _DEFAULT_GLOBAL_GOVERNANCE,
    _governance_registry_from_context,
    run_validated,
)


class TestTraceCompactorX547C(unittest.TestCase):
    def setUp(self) -> None:
        self.compactor = DefaultTraceCompactor()

    def _run(self, fixture):
        return run_validated(
            context=fixture.context,
            plan=fixture.plan,
            initial_state=fixture.initial_state,
            governance_profile_id=fixture.governance_profile_id,
        )

    def _resolved_context(self, fixture):
        registry = _governance_registry_from_context(fixture.context)
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda profile_id: registry.get(profile_id),
            runtime_version="1.0.0",
            global_defaults=_DEFAULT_GLOBAL_GOVERNANCE,
        )
        resolution = resolver.resolve(fixture.governance_profile_id, context=fixture.context)
        if resolution.success and resolution.merged_policies is not None:
            return resolver.apply_to_context(fixture.context, resolution)
        return fixture.context

    def _result_with_trace(self, result: RuntimeResult, trace: list[dict]) -> RuntimeResult:
        logical_end = max((int(event.get("logical_time", 0)) for event in trace), default=0)
        report = result.observability_report
        updated_report = type(report)(
            total_stages_executed=int(report.total_stages_executed),
            total_tool_invocations=int(report.total_tool_invocations),
            total_memory_operations=int(report.total_memory_operations),
            policy_violations=int(report.policy_violations),
            routing_decisions=int(report.routing_decisions),
            termination_reason=report.termination_reason,
            logical_time_end=logical_end,
            diagnostics=dict(report.diagnostics),
        )
        return RuntimeResult(
            status=result.status,
            final_stage_id=result.final_stage_id,
            termination_reason=result.termination_reason,
            accumulated_outputs=dict(result.accumulated_outputs),
            memory_deltas={k: [dict(item) for item in v] for k, v in result.memory_deltas.items()},
            trace=[dict(event) for event in trace],
            canonical_errors=[dict(item) for item in result.canonical_errors],
            observability_report=updated_report,
            debug_snapshots=list(result.debug_snapshots),
        )

    def test_protocol_and_compactor_surface(self) -> None:
        self.assertTrue(callable(getattr(self.compactor, "compact", None)))
        self.assertTrue(hasattr(TraceCompactorProtocol, "compact"))

    def test_collapses_redundant_tool_wrappers_on_typical_trace(self) -> None:
        fixture = fixture_linear_happy_path()
        run = self._run(fixture)

        compacted = self.compactor.compact(run.trace)

        original_kinds = [event.get("event_kind") for event in run.trace]
        compacted_kinds = [event.get("event_kind") for event in compacted]

        self.assertLess(len(compacted), len(run.trace))
        self.assertGreater(original_kinds.count("tool_invocation"), compacted_kinds.count("tool_invocation"))
        self.assertEqual(original_kinds.count("tool_result"), compacted_kinds.count("tool_result"))
        span_meta = [
            event.get("metadata", {}).get("span_compaction")
            for event in compacted
            if event.get("event_kind") == "tool_result"
        ]
        self.assertTrue(any(isinstance(item, dict) for item in span_meta))

    def test_policy_violation_span_not_compacted(self) -> None:
        fixture = fixture_policy_violation_fatal()
        run = self._run(fixture)

        compacted = self.compactor.compact(run.trace)

        self.assertEqual(
            [event.get("event_kind") for event in compacted].count("policy_violation"),
            [event.get("event_kind") for event in run.trace].count("policy_violation"),
        )
        self.assertEqual(
            [event.get("event_kind") for event in compacted].count("error_raised"),
            [event.get("event_kind") for event in run.trace].count("error_raised"),
        )

    def test_required_events_logical_time_and_ordering_preserved(self) -> None:
        fixture = fixture_linear_happy_path()
        run = self._run(fixture)
        compacted = self.compactor.compact(run.trace)

        def count(events: list[dict], kind: str) -> int:
            return sum(1 for event in events if str(event.get("event_kind", "")) == kind)

        self.assertEqual(count(compacted, "runtime_loop_start"), count(run.trace, "runtime_loop_start"))
        self.assertEqual(count(compacted, "runtime_loop_terminated"), count(run.trace, "runtime_loop_terminated"))
        self.assertEqual(count(compacted, "stage_execution_start"), count(run.trace, "stage_execution_start"))
        self.assertEqual(count(compacted, "stage_execution_end"), count(run.trace, "stage_execution_end"))
        self.assertEqual(count(compacted, "tool_invocation_start"), count(run.trace, "tool_invocation_start"))
        self.assertEqual(count(compacted, "tool_invocation_end"), count(run.trace, "tool_invocation_end"))

        original_order = [event.get("event_kind") for event in run.trace if event.get("event_kind") in {"runtime_loop_start", "runtime_loop_terminated", "stage_execution_start", "stage_execution_end"}]
        compacted_order = [event.get("event_kind") for event in compacted if event.get("event_kind") in {"runtime_loop_start", "runtime_loop_terminated", "stage_execution_start", "stage_execution_end"}]
        self.assertEqual(compacted_order, original_order)

        compacted_times = [int(event.get("logical_time", 0)) for event in compacted]
        self.assertEqual(compacted_times, sorted(compacted_times))

    def test_adds_stage_group_metadata(self) -> None:
        fixture = fixture_linear_happy_path()
        run = self._run(fixture)
        compacted = self.compactor.compact(run.trace)

        group_ids = {
            str((event.get("metadata") or {}).get("group_id", ""))
            for event in compacted
            if isinstance(event.get("metadata"), dict)
            and str((event.get("metadata") or {}).get("stage_id", ""))
        }
        self.assertTrue(any(group_id for group_id in group_ids))

    def test_deterministic_output(self) -> None:
        fixture = fixture_linear_happy_path()
        run = self._run(fixture)

        a = self.compactor.compact(run.trace)
        b = self.compactor.compact(run.trace)

        self.assertEqual(a, b)

    def test_compacted_trace_passes_governance_and_determinism(self) -> None:
        fixture = fixture_linear_happy_path()
        run = self._run(fixture)
        compacted = self.compactor.compact(run.trace)

        governance_report = DefaultTraceGovernanceValidator().validate(compacted)
        self.assertTrue(governance_report.valid)

        adjusted_result = self._result_with_trace(run.result, compacted)
        context = self._resolved_context(fixture)
        determinism_report = DefaultDeterminismContractValidator().validate(
            trace=compacted,
            result=adjusted_result,
            context=context,
            plan=fixture.plan,
            initial_state=fixture.initial_state,
        )
        self.assertTrue(determinism_report.valid)


if __name__ == "__main__":
    unittest.main()
