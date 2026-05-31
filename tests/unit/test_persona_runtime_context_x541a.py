from __future__ import annotations

import unittest

from chorais.runtime.context import (
    PersonaRuntimeContextBuilder,
    PersonaRuntimeContextGovernanceError,
    PersonaRuntimeContextMemoryError,
    PersonaRuntimeContextProviderError,
    PersonaRuntimeContextValidationError,
)


class TestPersonaRuntimeContextX541A(unittest.TestCase):
    def _governance_loader(self, profile_id: str):
        profiles = {
            "gov-default": {
                "tool_allowlist": ["web.search", "memory.read"],
                "tool_denylist": ["tool.blocked"],
                "provider_allowlist": ["openai"],
                "memory_scope_permissions": ["session", "repo"],
                "execution_limits": {
                    "timeout_ms": 5000,
                    "max_stages": 10,
                    "max_tool_calls": 20,
                },
                "max_composite_recursion_depth": 24,
                "provider_registry_ref": "provider-registry:v2",
            },
            "gov-no-recursion-limit": {
                "tool_allowlist": ["web.search", "memory.read"],
                "tool_denylist": ["tool.blocked"],
                "provider_allowlist": ["openai"],
                "memory_scope_permissions": ["session", "repo"],
                "execution_limits": {
                    "timeout_ms": 5000,
                    "max_stages": 10,
                    "max_tool_calls": 20,
                },
                "provider_registry_ref": "provider-registry:v2",
            }
        }
        return profiles.get(profile_id)

    def _provider_loader(self, provider_id: str, registry):
        return registry.get(provider_id)

    def _memory_loader(self, scope: str, registry):
        return registry.get(scope)

    def _builder(self, persona_caps=None) -> PersonaRuntimeContextBuilder:
        return PersonaRuntimeContextBuilder(
            registries={
                "provider_registry": {"openai": object(), "anthropic": object()},
                "memory_registry": {"session": object(), "repo": object()},
                "provider_registry_ref": "provider-registry:v2",
                "persona_capabilities": persona_caps
                or {
                    "Analyst@1.0": {
                        "tools": ["web.search", "tool.blocked"],
                        "providers": ["openai"],
                        "memory_scopes": ["session", "repo"],
                    }
                },
            },
            governance_loader=self._governance_loader,
            provider_loader=self._provider_loader,
            memory_loader=self._memory_loader,
        )

    def test_construction_with_explicit_ids_and_seed(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={"prompt": "hello"},
            initial_memory_handles=["session:item-1"],
            governance_profile_id="gov-default",
            correlation_id="corr-explicit",
            randomness_seed="seed-explicit",
        )

        self.assertEqual(context.persona_id, "Analyst@1.0")
        self.assertEqual(context.correlation_id, "corr-explicit")
        self.assertEqual(context.randomness_seed, "seed-explicit")
        self.assertEqual(context.runtime_clock.logical_time, 0)
        self.assertTrue(context.trace_id.startswith("trace-"))

    def test_construction_with_generated_ids_and_seed(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={"k": "v"},
            initial_memory_handles=["repo:key-1"],
            governance_profile_id="gov-default",
        )

        self.assertTrue(context.correlation_id.startswith("corr-"))
        self.assertTrue(context.trace_id.startswith("trace-"))
        self.assertTrue(context.randomness_seed.startswith("seed-"))

    def test_governance_provider_memory_and_capabilities_binding(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={"b": 2, "a": 1},
            initial_memory_handles=["session:item-2"],
            governance_profile_id="gov-default",
        )

        self.assertEqual(context.provider_registry_ref, "provider-registry:v2")
        self.assertEqual(tuple(context.capability_profile.providers), ("openai",))
        self.assertEqual(tuple(context.capability_profile.memory_scopes), ("session", "repo"))
        self.assertEqual(tuple(context.capability_profile.tools), ("web.search",))
        self.assertEqual(dict(context.execution_limits)["max_stages"], 10)
        self.assertEqual(dict(context.governance_metadata)["max_stages_executed"], 10)
        self.assertEqual(set(dict(context.provider_bindings).keys()), {"openai"})
        self.assertEqual(set(dict(context.memory_bindings).keys()), {"session", "repo"})

    def test_recursion_limit_is_propagated_from_governance_profile(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={},
            initial_memory_handles=[],
            governance_profile_id="gov-default",
        )

        self.assertEqual(
            dict(context.governance_metadata)["max_composite_recursion_depth"],
            24,
        )

    def test_recursion_limit_defaults_to_32_when_not_present(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={},
            initial_memory_handles=[],
            governance_profile_id="gov-no-recursion-limit",
        )

        self.assertEqual(
            dict(context.governance_metadata)["max_composite_recursion_depth"],
            32,
        )

    def test_deterministic_serialization(self):
        builder = self._builder()
        context = builder.build(
            persona_id="Analyst@1.0",
            initial_payload={"z": 1, "a": 2},
            initial_memory_handles=["session:item"],
            governance_profile_id="gov-default",
            correlation_id="corr-fixed",
            randomness_seed="seed-fixed",
        )

        first = context.to_canonical_json()
        second = context.to_canonical_json()

        self.assertEqual(first, second)
        self.assertEqual(builder.to_canonical_json(context), first)
        self.assertIn('\n  "capability_profile": {', first)

    def test_error_unknown_governance_profile(self):
        builder = self._builder()
        with self.assertRaises(PersonaRuntimeContextGovernanceError):
            builder.build(
                persona_id="Analyst@1.0",
                initial_payload={},
                initial_memory_handles=[],
                governance_profile_id="gov-unknown",
            )

    def test_error_unknown_provider(self):
        builder = self._builder(
            persona_caps={
                "Analyst@1.0": {
                    "tools": ["web.search"],
                    "providers": ["missing-provider"],
                    "memory_scopes": ["session"],
                }
            }
        )
        with self.assertRaises(PersonaRuntimeContextProviderError):
            builder.build(
                persona_id="Analyst@1.0",
                initial_payload={},
                initial_memory_handles=[],
                governance_profile_id="gov-default",
            )

    def test_error_disallowed_provider(self):
        builder = self._builder(
            persona_caps={
                "Analyst@1.0": {
                    "tools": ["web.search"],
                    "providers": ["anthropic"],
                    "memory_scopes": ["session"],
                }
            }
        )
        with self.assertRaises(PersonaRuntimeContextProviderError):
            builder.build(
                persona_id="Analyst@1.0",
                initial_payload={},
                initial_memory_handles=[],
                governance_profile_id="gov-default",
            )

    def test_error_disallowed_memory_scope(self):
        builder = self._builder(
            persona_caps={
                "Analyst@1.0": {
                    "tools": ["web.search"],
                    "providers": ["openai"],
                    "memory_scopes": ["private"],
                }
            }
        )
        with self.assertRaises(PersonaRuntimeContextMemoryError):
            builder.build(
                persona_id="Analyst@1.0",
                initial_payload={},
                initial_memory_handles=[],
                governance_profile_id="gov-default",
            )

    def test_error_missing_persona_id(self):
        builder = self._builder()
        with self.assertRaises(PersonaRuntimeContextValidationError):
            builder.build(
                persona_id="",
                initial_payload={},
                initial_memory_handles=[],
                governance_profile_id="gov-default",
            )


if __name__ == "__main__":
    unittest.main()
