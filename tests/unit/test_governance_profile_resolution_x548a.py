from __future__ import annotations

import unittest

from chorais.runtime.governance_profile_resolver import DefaultGovernanceProfileResolver
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    to_canonical_dict,
)


class TestGovernanceProfileResolutionX548A(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Analyst@1.0",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            initial_payload={},
            initial_memory_handles=(),
            capability_profile=CapabilityProfile(
                tools=("tool.a", "tool.b"),
                providers=("provider.main",),
                memory_scopes=("session", "repo"),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            execution_limits={},
            provider_bindings={"provider.main": "provider.main"},
            memory_bindings={"session": "session", "repo": "repo"},
            governance_metadata={"existing": True},
        )

    def _global_defaults(self) -> dict:
        return {
            "tool_policies": {"default_timeout_ms": 3000},
            "memory_policies": {"max_ops": 10},
            "trace_policies": {"redaction": ["email"]},
            "routing_policies": {"allow_terminal": True},
            "termination_policies": {"default_reason": "no_outgoing_transitions"},
            "sensitive_data_rules": ["ssn"],
            "max_stages_executed": 100,
            "max_tool_calls": 5,
            "memory_scope_permissions": ["session", "repo", "private"],
            "tool_allowlist": ["tool.a", "tool.b", "tool.c"],
            "tool_denylist": ["tool.z"],
            "policy_marker": "global",
        }

    def _profile(self) -> dict:
        return {
            "version": "1.2.0",
            "tool_policies": {
                "version": "2.0.0",
                "min_runtime_version": "1.0.0",
                "max_runtime_version": "2.0.0",
                "default_timeout_ms": 2800,
            },
            "memory_policies": {"max_ops": 9},
            "trace_policies": {"redaction": ["phone"]},
            "routing_policies": {"allow_terminal": True},
            "termination_policies": {"default_reason": "profile_reason"},
            "sensitive_data_rules": ["passport"],
            "max_stages_executed": 90,
            "max_tool_calls": 4,
            "memory_scope_permissions": ["session", "repo"],
            "tool_allowlist": ["tool.a", "tool.b"],
            "tool_denylist": ["tool.b"],
            "policy_marker": "profile",
            "stage_overrides": {"policy_marker": "stage", "max_tool_calls": 3},
            "tool_overrides": {"policy_marker": "tool", "max_tool_calls": 2},
            "memory_overrides": {"policy_marker": "memory", "max_tool_calls": 1},
        }

    def _environment(self) -> dict:
        return {
            "policy_marker": "environment",
            "max_stages_executed": 80,
            "trace_policies": {"redaction": ["address"]},
        }

    def _persona(self, persona_id: str) -> dict:
        self.assertEqual(persona_id, "Analyst@1.0")
        return {
            "policy_marker": "persona",
            "max_stages_executed": 70,
            "termination_policies": {"default_reason": "persona_reason"},
            "sensitive_data_rules": ["account_number"],
        }

    def test_unknown_profile_returns_canonical_error(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: None,
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
        )

        result = resolver.resolve("gov-missing", context=self._context())

        self.assertFalse(result.success)
        self.assertIsNone(result.merged_policies)
        self.assertEqual(result.canonical_errors[0]["code"], "runtime.governance.unknown_profile")
        self.assertEqual(result.canonical_errors[0]["origin"], "governance_resolver")

    def test_incompatible_policy_version_returns_canonical_error(self) -> None:
        profile = self._profile()
        profile["trace_policies"] = {
            "version": "9.0.0",
            "min_runtime_version": "2.5.0",
            "max_runtime_version": "3.0.0",
        }

        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: profile,
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
        )

        result = resolver.resolve("gov-default", context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(
            result.canonical_errors[0]["code"],
            "runtime.governance.incompatible_policy_version",
        )
        self.assertEqual(result.canonical_errors[0]["origin"], "governance_resolver")

    def test_precedence_rules_applied_correctly(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: self._profile(),
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

        result = resolver.resolve("gov-default", context=self._context())

        self.assertTrue(result.success)
        merged = dict(result.merged_policies or {})

        # Highest-precedence override should win.
        self.assertEqual(merged["policy_marker"], "memory")
        # Numeric limits are restrictive-by-default (minimum across layers).
        self.assertEqual(merged["max_stages_executed"], 70)
        self.assertEqual(merged["max_tool_calls"], 1)
        # Persona should override environment/profile/global for this field.
        self.assertEqual(merged["termination_policies"]["default_reason"], "persona_reason")

    def test_policy_conflict_is_detected(self) -> None:
        profile = self._profile()
        profile["routing_policies"] = ["invalid-type"]

        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: profile,
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
        )

        result = resolver.resolve("gov-default", context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(result.canonical_errors[0]["code"], "runtime.governance.policy_conflict")
        self.assertEqual(result.canonical_errors[0]["origin"], "governance_resolver")

    def test_required_policy_families_enforced(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: {"version": "1.0.0"},
            runtime_version="1.0.0",
            global_defaults={},
        )

        result = resolver.resolve("gov-default", context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(
            result.canonical_errors[0]["code"],
            "runtime.governance.missing_policy_family",
        )

    def test_deterministic_merging_across_repeated_runs(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: self._profile(),
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

        context = self._context()
        result_a = resolver.resolve("gov-default", context=context)
        result_b = resolver.resolve("gov-default", context=context)

        self.assertTrue(result_a.success)
        self.assertTrue(result_b.success)
        self.assertEqual(result_a.merged_policies, result_b.merged_policies)
        self.assertEqual(result_a.diagnostics, result_b.diagnostics)

    def test_allowlist_denylist_and_redaction_union_rules(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: self._profile(),
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

        result = resolver.resolve("gov-default", context=self._context())
        self.assertTrue(result.success)
        merged = dict(result.merged_policies or {})

        # denylist takes precedence over allowlist.
        self.assertIn("tool.b", merged["tool_denylist"])
        self.assertNotIn("tool.b", merged["tool_allowlist"])

        # redaction and sensitive lists are deterministic unions.
        redaction = merged["trace_policies"]["redaction"]
        self.assertEqual(redaction, sorted(set(redaction)))
        self.assertIn("email", redaction)
        self.assertIn("phone", redaction)
        self.assertIn("address", redaction)

        sensitive = merged["sensitive_data_rules"]
        self.assertEqual(sensitive, sorted(set(sensitive)))
        self.assertIn("ssn", sensitive)
        self.assertIn("passport", sensitive)
        self.assertIn("account_number", sensitive)

    def test_context_integration_creates_updated_context(self) -> None:
        resolver = DefaultGovernanceProfileResolver(
            registry_loader=lambda pid: self._profile(),
            runtime_version="1.0.0",
            global_defaults=self._global_defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

        context = self._context()
        result = resolver.resolve("gov-default", context=context)
        self.assertTrue(result.success)

        updated = resolver.apply_to_context(context, result)

        self.assertEqual(dict(context.governance_metadata), {"existing": True})
        updated_payload = to_canonical_dict({"value": dict(updated.governance_metadata)})["value"]
        self.assertEqual(updated_payload, dict(result.merged_policies or {}))
        self.assertEqual(updated.persona_id, context.persona_id)
        self.assertEqual(updated.governance_profile_id, context.governance_profile_id)


if __name__ == "__main__":
    unittest.main()
