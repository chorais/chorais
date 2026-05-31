from __future__ import annotations

import unittest

from ensemble.personas import PersonaBundleLoader, PersonaInvocationContext


class TestPersonaGoldenX102(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = PersonaBundleLoader()
        self.registry.load()

    def test_persona_bundles_load_deterministically(self) -> None:
        first = self.registry.list_persona_ids()
        second = self.registry.list_persona_ids()
        self.assertEqual(first, ("analyst-core", "operator-guard"))
        self.assertEqual(first, second)

    def test_persona_capabilities_resolve_deterministically(self) -> None:
        first = self.registry.resolve_capabilities("analyst-core")
        second = self.registry.resolve_capabilities("analyst-core")
        self.assertEqual(first, second)
        self.assertEqual(first["decision_styles"], ["comparative", "deliberative"])

    def test_persona_governance_compatibility(self) -> None:
        self.assertTrue(self.registry.validate_governance_compatibility("analyst-core", "baseline"))
        self.assertFalse(self.registry.validate_governance_compatibility("operator-guard", "baseline"))

    def test_persona_provider_compatibility(self) -> None:
        self.assertTrue(self.registry.validate_provider_compatibility("analyst-core", "echo-basic"))
        self.assertFalse(self.registry.validate_provider_compatibility("operator-guard", "echo-basic"))

    def test_persona_selection_is_deterministic(self) -> None:
        selected = self.registry.select_persona(
            required_decision_style="risk-aware",
            governance_envelope="strict",
            provider_id="upper-ops",
        )
        self.assertEqual(selected, "operator-guard")

        tied = self.registry.select_persona(provider_id="upper-ops")
        self.assertEqual(tied, "analyst-core")

    def test_persona_adapter_invocation(self) -> None:
        response = self.registry.invoke(
            "analyst-core",
            "inspect registry drift",
            context=PersonaInvocationContext(request_id="x102-req-1"),
        )
        self.assertEqual(response["persona_id"], "analyst-core")
        self.assertEqual(response["response"], "ANALYZE::inspect registry drift")
        self.assertEqual(response["request_id"], "x102-req-1")


if __name__ == "__main__":
    unittest.main()
