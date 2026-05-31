from __future__ import annotations

import unittest

from chorais.runtime.policy_violation_handler import (
    DefaultPolicyViolationHandler,
    PolicyViolationHandlerProtocol,
)
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState


class TestPolicyViolationHandlerX548B(unittest.TestCase):
    def _context(self, policies: dict | None = None) -> PersonaRuntimeContext:
        metadata = {
            "policy_violation_policies": policies
            or {
                "per_code": {"runtime.policy.sensitive_data_blocked": "fatal"},
                "per_origin": {"trace_governance": "warn"},
                "default": "warn",
                "escalate_terminate": True,
                "escalation_code_map": {
                    "runtime.policy.repeated_minor_violation": "runtime.governance.escalated_violation"
                },
            }
        }
        return PersonaRuntimeContext(
            persona_id="Analyst@1.0",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            initial_payload={},
            initial_memory_handles=(),
            capability_profile=CapabilityProfile(),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=metadata,
        )

    def _state(self) -> RuntimeState:
        return RuntimeState(current_stage_id="stage-1", logical_time=7)

    def test_protocol_surface_exists(self) -> None:
        handler = DefaultPolicyViolationHandler()
        self.assertTrue(callable(getattr(handler, "handle", None)))
        self.assertTrue(hasattr(PolicyViolationHandlerProtocol, "handle"))

    def test_tool_governance_violation_maps_to_fatal_outcome(self) -> None:
        handler = DefaultPolicyViolationHandler()
        violation = {
            "severity": "error",
            "code": "runtime.policy.sensitive_data_blocked",
            "message": "Sensitive data detected",
            "origin": "tool_governance",
            "metadata": {"tool_id": "web.search"},
        }

        outcome = handler.handle(
            violation=violation,
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertEqual(outcome.canonical_error["code"], "runtime.policy.sensitive_data_blocked")
        self.assertTrue(outcome.terminate_run)
        self.assertEqual(outcome.termination_reason, "policy_violation_fatal")

    def test_memory_governance_violation_maps_to_warn_outcome(self) -> None:
        handler = DefaultPolicyViolationHandler()
        context = self._context(
            {
                "per_code": {},
                "per_origin": {"memory_governance": "warn"},
                "default": "fatal",
            }
        )
        violation = {
            "severity": "error",
            "code": "runtime.policy.memory_scope_forbidden",
            "message": "Scope forbidden",
            "origin": "memory_governance",
            "metadata": {"scope": "private"},
        }

        outcome = handler.handle(
            violation=violation,
            context=context,
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertFalse(outcome.terminate_run)
        self.assertIsNone(outcome.termination_reason)

    def test_trace_governance_violation_maps_to_warn_outcome(self) -> None:
        handler = DefaultPolicyViolationHandler()
        violation = {
            "severity": "error",
            "code": "trace.governance.invalid_source_for_event",
            "message": "Invalid source",
            "origin": "trace_governance",
            "metadata": {"event_kind": "tool_invocation_start"},
        }

        outcome = handler.handle(
            violation=violation,
            context=self._context(),
            state=self._state(),
            stage_id="stage-2",
        )

        self.assertFalse(outcome.terminate_run)
        self.assertEqual(outcome.diagnostics["action"], "warn")

    def test_escalation_behavior_maps_to_escalated_code(self) -> None:
        handler = DefaultPolicyViolationHandler()
        context = self._context(
            {
                "per_code": {"runtime.policy.repeated_minor_violation": "escalate"},
                "default": "warn",
                "escalate_terminate": True,
                "escalation_code_map": {
                    "runtime.policy.repeated_minor_violation": "runtime.governance.escalated_violation"
                },
            }
        )
        violation = {
            "severity": "warning",
            "code": "runtime.policy.repeated_minor_violation",
            "message": "Repeated minor violation",
            "origin": "tool_governance",
            "metadata": {},
        }

        outcome = handler.handle(
            violation=violation,
            context=context,
            state=self._state(),
            stage_id="stage-3",
        )

        self.assertEqual(outcome.canonical_error["code"], "runtime.governance.escalated_violation")
        self.assertEqual(outcome.canonical_error["origin"], "policy_violation_handler")
        self.assertTrue(outcome.terminate_run)
        self.assertEqual(outcome.termination_reason, "policy_violation_fatal")

    def test_policy_violation_trace_event_emitted_consistently(self) -> None:
        handler = DefaultPolicyViolationHandler()
        violation = {
            "severity": "error",
            "code": "runtime.policy.sensitive_data_blocked",
            "message": "Sensitive data detected",
            "origin": "tool_governance",
            "metadata": {},
        }

        outcome = handler.handle(
            violation=violation,
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        event = outcome.diagnostics["trace_event"]
        self.assertEqual(event["event_kind"], "policy_violation")
        self.assertEqual(event["source"], "policy_violation_handler")
        self.assertEqual(event["metadata"]["code"], "runtime.policy.sensitive_data_blocked")
        self.assertEqual(event["metadata"]["origin"], "tool_governance")
        self.assertEqual(event["metadata"]["stage_id"], "stage-1")
        self.assertEqual(event["metadata"]["severity"], "error")
        self.assertTrue(event["metadata"]["terminate_run"])
        self.assertEqual(event["metadata"]["termination_reason"], "policy_violation_fatal")

    def test_malformed_violation_payload_is_wrapped(self) -> None:
        handler = DefaultPolicyViolationHandler()
        malformed = {
            "code": "runtime.policy.partial_payload",
            "origin": "tool_governance",
            # missing severity/message/metadata
        }

        outcome = handler.handle(
            violation=malformed,
            context=self._context(),
            state=self._state(),
            stage_id=None,
        )

        self.assertEqual(
            outcome.canonical_error["code"],
            "runtime.governance.invalid_violation_payload",
        )
        self.assertEqual(outcome.canonical_error["origin"], "policy_violation_handler")
        self.assertIn("original_payload", outcome.canonical_error["metadata"])

    def test_deterministic_across_runs(self) -> None:
        handler = DefaultPolicyViolationHandler()
        violation = {
            "severity": "error",
            "code": "runtime.policy.sensitive_data_blocked",
            "message": "Sensitive data detected",
            "origin": "tool_governance",
            "metadata": {"tool_id": "web.search"},
        }
        context = self._context()
        state = self._state()

        outcome_a = handler.handle(
            violation=violation,
            context=context,
            state=state,
            stage_id="stage-1",
        )
        outcome_b = handler.handle(
            violation=violation,
            context=context,
            state=state,
            stage_id="stage-1",
        )

        self.assertEqual(outcome_a.canonical_error, outcome_b.canonical_error)
        self.assertEqual(outcome_a.terminate_run, outcome_b.terminate_run)
        self.assertEqual(outcome_a.termination_reason, outcome_b.termination_reason)
        self.assertEqual(outcome_a.diagnostics, outcome_b.diagnostics)


if __name__ == "__main__":
    unittest.main()
