from __future__ import annotations

import unittest

from chorais.runtime.memory_governance import DefaultMemoryGovernanceEnforcer
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState


class TestMemoryGovernanceX545B(unittest.TestCase):
    def _context(self, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(memory_scopes=("short_term", "session")),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def test_scope_allowlist_and_denylist(self) -> None:
        enforcer = DefaultMemoryGovernanceEnforcer()
        blocked = enforcer.validate_request(
            "read",
            "persona",
            {"key": "x"},
            context=self._context({"memory_scope_permissions": ["short_term"]}),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        denied = enforcer.validate_request(
            "read",
            "short_term",
            {"key": "x"},
            context=self._context({"memory_scope_denylist": ["short_term"]}),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )

        self.assertFalse(blocked.allowed)
        self.assertEqual(blocked.canonical_errors[0]["code"], "runtime.policy.memory_scope_disallowed")
        self.assertFalse(denied.allowed)
        self.assertEqual(denied.canonical_errors[0]["code"], "runtime.policy.memory_scope_disallowed")

    def test_operation_permissions(self) -> None:
        enforcer = DefaultMemoryGovernanceEnforcer()
        decision = enforcer.validate_request(
            "delete",
            "short_term",
            {"key": "x"},
            context=self._context({"memory_operation_permissions": {"short_term": ["read", "write"]}}),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )

        self.assertFalse(decision.allowed)
        self.assertEqual(decision.canonical_errors[0]["code"], "runtime.policy.memory_operation_disallowed")

    def test_payload_validation_and_sensitive_detection(self) -> None:
        enforcer = DefaultMemoryGovernanceEnforcer()
        invalid = enforcer.validate_request(
            "delete",
            "short_term",
            {},
            context=self._context(),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        sensitive = enforcer.validate_request(
            "write",
            "short_term",
            {"key": "k1", "value": "contains password"},
            context=self._context({"memory_sensitive_patterns": ["password"]}),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )

        self.assertFalse(invalid.allowed)
        self.assertEqual(invalid.canonical_errors[0]["code"], "runtime.memory.invalid_arguments")
        self.assertFalse(sensitive.allowed)
        self.assertEqual(sensitive.canonical_errors[0]["code"], "runtime.policy.sensitive_data_blocked")

    def test_retention_and_rate_rules(self) -> None:
        enforcer = DefaultMemoryGovernanceEnforcer()
        state = RuntimeState(current_stage_id="s1", stage_locals={"__memory_ops__": {"short_term": 2}})
        retention = enforcer.validate_request(
            "write",
            "short_term",
            {"key": "k1", "value": {"x": 1}},
            context=self._context({"memory_retention_requires_flag": ["short_term"]}),
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        rate = enforcer.validate_request(
            "read",
            "short_term",
            {"key": "k1"},
            context=self._context({"memory_max_ops_per_stage": 2}),
            state=state,
            stage_id="s1",
        )

        self.assertFalse(retention.allowed)
        self.assertEqual(retention.canonical_errors[0]["code"], "runtime.policy.memory_retention_violation")
        self.assertFalse(rate.allowed)
        self.assertEqual(rate.canonical_errors[0]["code"], "runtime.policy.memory_rate_limit_exceeded")

    def test_redaction_and_determinism(self) -> None:
        enforcer = DefaultMemoryGovernanceEnforcer()
        context = self._context({"memory_redaction_fields": ["secret"]})
        decision_a = enforcer.validate_request(
            "write",
            "short_term",
            {"key": "k1", "secret": "abc", "retention": "keep"},
            context=context,
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        decision_b = enforcer.validate_request(
            "write",
            "short_term",
            {"key": "k1", "secret": "abc", "retention": "keep"},
            context=context,
            state=RuntimeState(current_stage_id="s1"),
            stage_id="s1",
        )
        sanitized = enforcer.sanitize_response(
            "read",
            "short_term",
            {"secret": "abc", "v": 1},
            context=context,
            stage_id="s1",
        )

        self.assertEqual(decision_a, decision_b)
        self.assertEqual(decision_a.normalized_payload["secret"], "***")
        self.assertEqual(sanitized.output["secret"], "***")


if __name__ == "__main__":
    unittest.main()
