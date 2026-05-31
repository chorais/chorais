from __future__ import annotations

import unittest

from chorais.runtime.determinism_contract import DefaultDeterminismContractValidator
from chorais.runtime.policy_violation_handler import DefaultPolicyViolationHandler
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState
from chorais.runtime.trace_governance import DefaultTraceGovernanceValidator
from tests.runtime_validation.fixtures import (
    fixture_branching_predicates,
    fixture_linear_happy_path,
    fixture_memory_restricted_scope,
    fixture_policy_violation_fatal,
    fixture_policy_violation_warn,
    fixture_tool_disallowed,
    fixture_trace_violation,
)
from tests.runtime_validation.harness import ValidationRunResult, run_validated


class TestValidationHarnessX549B(unittest.TestCase):
    def _run(self, fixture) -> ValidationRunResult:
        return run_validated(
            context=fixture.context,
            plan=fixture.plan,
            initial_state=fixture.initial_state,
            governance_profile_id=fixture.governance_profile_id,
        )

    def _context_with_policy_metadata(self, fixture) -> PersonaRuntimeContext:
        registry = dict(fixture.context.initial_payload.get("validation_governance_profiles", {}))
        profile = dict(registry.get(fixture.governance_profile_id, {}))
        return PersonaRuntimeContext(
            persona_id=fixture.context.persona_id,
            correlation_id=fixture.context.correlation_id,
            governance_profile_id=fixture.context.governance_profile_id,
            initial_payload=dict(fixture.context.initial_payload),
            initial_memory_handles=tuple(fixture.context.initial_memory_handles),
            capability_profile=CapabilityProfile(
                tools=tuple(fixture.context.capability_profile.tools),
                providers=tuple(fixture.context.capability_profile.providers),
                memory_scopes=tuple(fixture.context.capability_profile.memory_scopes),
            ),
            provider_registry_ref=fixture.context.provider_registry_ref,
            randomness_seed=fixture.context.randomness_seed,
            runtime_clock=RuntimeClock(logical_time=fixture.context.runtime_clock.logical_time),
            trace_id=fixture.context.trace_id,
            governance_metadata=profile,
        )

    def test_harness_returns_expected_result_shape(self) -> None:
        run = self._run(fixture_linear_happy_path())
        self.assertIsInstance(run, ValidationRunResult)
        self.assertEqual(run.trace, run.result.trace)

    def test_replay_determinism_for_valid_fixtures(self) -> None:
        valid_fixtures = [
            fixture_linear_happy_path(),
            fixture_branching_predicates(),
        ]
        for fixture in valid_fixtures:
            first = self._run(fixture)
            second = self._run(fixture)

            self.assertEqual(first.result, second.result)
            self.assertEqual(first.trace, second.trace)
            self.assertEqual(first.observability, second.observability)
            self.assertEqual(first.audit, second.audit)
            self.assertTrue(first.determinism_report.valid)
            self.assertTrue(first.trace_governance_report.valid)

    def test_governance_invariants_tool_and_memory_enforced(self) -> None:
        disallowed_tool = self._run(fixture_tool_disallowed())
        restricted_memory = self._run(fixture_memory_restricted_scope())

        self.assertEqual(disallowed_tool.result.status, "error")
        self.assertEqual(restricted_memory.result.status, "error")

        disallowed_codes = [e.get("code") for e in disallowed_tool.result.canonical_errors]
        restricted_codes = [e.get("code") for e in restricted_memory.result.canonical_errors]

        self.assertIn("runtime.policy.tool_disallowed", disallowed_codes)
        self.assertIn("runtime.policy.memory_scope_disallowed", restricted_codes)

    def test_policy_violation_events_present_when_policy_errors_surface(self) -> None:
        run = self._run(fixture_policy_violation_fatal())
        policy_events = [event for event in run.trace if event.get("event_kind") == "policy_violation"]
        self.assertGreaterEqual(len(policy_events), 1)
        self.assertTrue(any(str(event.get("metadata", {}).get("code", "")).startswith("runtime.policy.") for event in policy_events))

    def test_fatal_vs_warn_violation_handling_policies(self) -> None:
        handler = DefaultPolicyViolationHandler()

        fatal_fixture = fixture_policy_violation_fatal()
        warn_fixture = fixture_policy_violation_warn()
        fatal_run = self._run(fatal_fixture)
        warn_run = self._run(warn_fixture)

        fatal_policy_error = next(err for err in fatal_run.result.canonical_errors if str(err.get("code", "")).startswith("runtime.policy."))
        warn_policy_error = next(err for err in warn_run.result.canonical_errors if str(err.get("code", "")).startswith("runtime.policy."))

        fatal_outcome = handler.handle(
            violation=fatal_policy_error,
            context=self._context_with_policy_metadata(fatal_fixture),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        warn_outcome = handler.handle(
            violation=warn_policy_error,
            context=self._context_with_policy_metadata(warn_fixture),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )

        self.assertTrue(fatal_outcome.terminate_run)
        self.assertFalse(warn_outcome.terminate_run)

    def test_termination_reasons_consistent_with_routing_and_policy(self) -> None:
        linear = self._run(fixture_linear_happy_path())
        fatal = self._run(fixture_policy_violation_fatal())

        self.assertEqual(linear.result.termination_reason, "no_outgoing_transitions")
        self.assertEqual(fatal.result.termination_reason, "policy_violation")

    def test_invalid_trace_fixture_trips_governance_and_determinism(self) -> None:
        fixture = fixture_trace_violation()
        run = self._run(fixture)

        mutated_trace = [dict(event) for event in run.trace]
        mutated_trace[0]["event_kind"] = "invalid_event_kind"

        trace_governance_report = DefaultTraceGovernanceValidator().validate(mutated_trace)
        determinism_report = DefaultDeterminismContractValidator().validate(
            trace=mutated_trace,
            result=run.result,
            context=fixture.context,
            plan=fixture.plan,
            initial_state=fixture.initial_state,
        )

        self.assertFalse(trace_governance_report.valid)
        self.assertFalse(determinism_report.valid)


if __name__ == "__main__":
    unittest.main()
