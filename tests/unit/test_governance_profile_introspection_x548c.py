from __future__ import annotations

import copy
import unittest

from chorais.runtime.governance_profile_introspector import (
    DefaultGovernanceProfileIntrospector,
    GovernanceIntrospectionReport,
    GovernanceProfileIntrospectorProtocol,
)
from chorais.runtime.governance_profile_resolver import DefaultGovernanceProfileResolver
from chorais.runtime.runtime_classes import to_canonical_json
from tests.runtime_validation.fixtures import (
    fixture_branching_predicates,
    fixture_linear_happy_path,
    fixture_memory_restricted_scope,
    fixture_policy_violation_fatal,
    fixture_policy_violation_warn,
    fixture_tool_disallowed,
    fixture_trace_violation,
)
from tests.runtime_validation.harness import _DEFAULT_GLOBAL_GOVERNANCE, _governance_registry_from_context


class TestGovernanceProfileIntrospectionX548C(unittest.TestCase):
    def _context(self):
        return fixture_linear_happy_path().context

    def _profile(self) -> dict:
        return {
            "version": "2.0.0",
            "tool_policies": {"version": "2.2.0", "max_calls": 10},
            "memory_policies": {"max_ops": 15},
            "trace_policies": {"redaction": ["email"]},
            "routing_policies": {"deterministic": True},
            "termination_policies": {"default_reason": "profile_reason"},
            "sensitive_data_rules": ["secret_a"],
            "max_stages_executed": 30,
            "max_tool_calls": 6,
            "memory_scope_permissions": ["session", "repo"],
            "stage_overrides": {"max_tool_calls": 4},
            "tool_overrides": {"max_tool_calls": 2},
            "memory_overrides": {"max_tool_calls": 1},
        }

    def _defaults(self) -> dict:
        return {
            "tool_policies": {"max_calls": 100},
            "memory_policies": {"max_ops": 99},
            "trace_policies": {"redaction": ["ip"]},
            "routing_policies": {"deterministic": True},
            "termination_policies": {"default_reason": "global_reason"},
            "sensitive_data_rules": ["secret_global"],
            "max_stages_executed": 50,
            "max_tool_calls": 8,
            "memory_scope_permissions": ["session", "repo", "private"],
        }

    def _environment(self) -> dict:
        return {
            "max_tool_calls": 7,
            "termination_policies": {"default_reason": "environment_reason"},
            "trace_policies": {"redaction": ["phone"]},
        }

    def _persona(self, persona_id: str) -> dict:
        self.assertTrue(persona_id)
        return {
            "max_tool_calls": 5,
            "termination_policies": {"default_reason": "persona_reason"},
            "sensitive_data_rules": ["secret_persona"],
        }

    def _resolver(self, profile: dict) -> DefaultGovernanceProfileResolver:
        return DefaultGovernanceProfileResolver(
            registry_loader=lambda _: profile,
            runtime_version="1.0.0",
            global_defaults=self._defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

    def _introspector(self, profile: dict) -> DefaultGovernanceProfileIntrospector:
        return DefaultGovernanceProfileIntrospector(
            registry_loader=lambda _: profile,
            global_defaults=self._defaults(),
            environment_policies=self._environment(),
            persona_policy_loader=self._persona,
        )

    def test_protocol_surface(self) -> None:
        introspector = self._introspector(self._profile())
        self.assertTrue(callable(getattr(introspector, "introspect", None)))
        self.assertTrue(hasattr(GovernanceProfileIntrospectorProtocol, "introspect"))

    def test_precedence_chain_reconstruction(self) -> None:
        profile = self._profile()
        context = self._context()
        resolver = self._resolver(profile)
        resolved = resolver.resolve("gov-test", context=context)
        self.assertTrue(resolved.success)

        report = self._introspector(profile).introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )

        self.assertIsInstance(report, GovernanceIntrospectionReport)
        chain = report.precedence_chains["max_tool_calls"]
        self.assertEqual([item.source for item in chain], ["global", "profile", "environment", "persona", "stage", "tool", "memory"])
        self.assertEqual(chain[-1].value, 1)

    def test_override_detection(self) -> None:
        profile = self._profile()
        context = self._context()
        resolved = self._resolver(profile).resolve("gov-test", context=context)
        report = self._introspector(profile).introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )

        max_call_overrides = [item for item in report.overrides if item.key == "max_tool_calls"]
        self.assertGreaterEqual(len(max_call_overrides), 1)
        self.assertEqual(max_call_overrides[-1].overriding_value, 1)

    def test_conflict_detection(self) -> None:
        profile = self._profile()
        context = self._context()
        resolved = self._resolver(profile).resolve("gov-test", context=context)
        report = self._introspector(profile).introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )

        conflict = next(item for item in report.conflicts if item.key == "max_tool_calls")
        self.assertIn("global", conflict.conflicting_values)
        self.assertIn("memory", conflict.conflicting_values)
        self.assertTrue(conflict.resolution.startswith("highest_precedence_wins:"))

    def test_effective_summary_matches_resolved_policies(self) -> None:
        profile = self._profile()
        context = self._context()
        resolved = self._resolver(profile).resolve("gov-test", context=context)
        report = self._introspector(profile).introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )

        self.assertEqual(report.effective_policies, dict(resolved.merged_policies or {}))

    def test_deterministic_and_no_mutation(self) -> None:
        profile = self._profile()
        context = self._context()
        resolved = self._resolver(profile).resolve("gov-test", context=context)

        profile_before = copy.deepcopy(profile)
        resolved_before = copy.deepcopy(dict(resolved.merged_policies or {}))
        context_before = context.to_canonical_json()

        introspector = self._introspector(profile)
        report_a = introspector.introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )
        report_b = introspector.introspect(
            governance_profile_id="gov-test",
            resolved_policies=dict(resolved.merged_policies or {}),
            context=context,
        )

        self.assertEqual(to_canonical_json(report_a), to_canonical_json(report_b))
        self.assertEqual(profile, profile_before)
        self.assertEqual(dict(resolved.merged_policies or {}), resolved_before)
        self.assertEqual(context.to_canonical_json(), context_before)

    def test_works_with_all_x549b_fixtures(self) -> None:
        fixtures = [
            fixture_linear_happy_path(),
            fixture_branching_predicates(),
            fixture_policy_violation_fatal(),
            fixture_policy_violation_warn(),
            fixture_memory_restricted_scope(),
            fixture_tool_disallowed(),
            fixture_trace_violation(),
        ]

        for fixture in fixtures:
            registry = _governance_registry_from_context(fixture.context)
            resolver = DefaultGovernanceProfileResolver(
                registry_loader=lambda profile_id, reg=registry: reg.get(profile_id),
                runtime_version="1.0.0",
                global_defaults=_DEFAULT_GLOBAL_GOVERNANCE,
            )
            result = resolver.resolve(fixture.governance_profile_id, context=fixture.context)
            self.assertTrue(result.success)

            introspector = DefaultGovernanceProfileIntrospector(
                registry_loader=lambda profile_id, reg=registry: reg.get(profile_id),
                global_defaults=_DEFAULT_GLOBAL_GOVERNANCE,
            )
            report = introspector.introspect(
                governance_profile_id=fixture.governance_profile_id,
                resolved_policies=dict(result.merged_policies or {}),
                context=fixture.context,
            )
            self.assertEqual(report.profile_id, fixture.governance_profile_id)
            self.assertEqual(report.effective_policies, dict(result.merged_policies or {}))


if __name__ == "__main__":
    unittest.main()
