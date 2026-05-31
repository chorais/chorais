from __future__ import annotations

import sys
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_precedence_overlay_contract.py"
)
SPEC = spec_from_file_location("registry_precedence_overlay_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_precedence_overlay_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryOverlay = MODULE.RegistryOverlay
RegistryOverlayKind = MODULE.RegistryOverlayKind
RegistryOverride = MODULE.RegistryOverride
RegistryOverrideKind = MODULE.RegistryOverrideKind
RegistryPrecedenceLayer = MODULE.RegistryPrecedenceLayer
RegistryPrecedenceRule = MODULE.RegistryPrecedenceRule

validate_precedence_contract = MODULE.validate_precedence_contract


class TestPrecedenceOverlayContract(unittest.TestCase):
    def test_default_rule_matches_canonical_hierarchy(self) -> None:
        rule = RegistryPrecedenceRule(rule_id="x64-default")
        valid, violations = validate_precedence_contract(rule=rule, overlays=tuple(), overrides=tuple())
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_overlay_conflict_detected_for_duplicate_target(self) -> None:
        rule = RegistryPrecedenceRule(rule_id="x64-overlay-conflict")
        overlays = (
            RegistryOverlay(
                overlay_id="ov-1",
                overlay_kind=RegistryOverlayKind.WORKSPACE,
                target_entry_id="provider:openai:gpt-4",
                source_layer=RegistryPrecedenceLayer.WORKSPACE_OVERLAY,
            ),
            RegistryOverlay(
                overlay_id="ov-2",
                overlay_kind=RegistryOverlayKind.SCENA,
                target_entry_id="provider:openai:gpt-4",
                source_layer=RegistryPrecedenceLayer.SCENA_OVERLAY,
            ),
        )
        valid, violations = validate_precedence_contract(rule=rule, overlays=overlays, overrides=tuple())
        self.assertFalse(valid)
        self.assertTrue(any("overlay conflicts detected" in item for item in violations))

    def test_explicit_override_requires_approver(self) -> None:
        rule = RegistryPrecedenceRule(rule_id="x64-override-approver")
        override = RegistryOverride(
            override_id="or-1",
            override_kind=RegistryOverrideKind.EXPLICIT,
            target_entry_id="provider:openai:gpt-4",
            source_layer=RegistryPrecedenceLayer.RUNTIME_HUB,
            reason="manual governance override",
            approver=None,
            security_validated=True,
            compatibility_validated=True,
            provenance_attributed=True,
            governance_validated=True,
        )
        valid, violations = validate_precedence_contract(
            rule=rule,
            overlays=tuple(),
            overrides=(override,),
        )
        self.assertFalse(valid)
        self.assertTrue(any("explicit overrides require approver" in item for item in violations))

    def test_override_requires_all_validation_flags(self) -> None:
        rule = RegistryPrecedenceRule(rule_id="x64-override-flags")
        override = RegistryOverride(
            override_id="or-2",
            override_kind=RegistryOverrideKind.IMPLICIT,
            target_entry_id="provider:openai:gpt-4",
            source_layer=RegistryPrecedenceLayer.PLUGIN_OVERRIDE,
            reason="implicit layer override",
            security_validated=False,
            compatibility_validated=False,
            provenance_attributed=False,
            governance_validated=False,
        )
        valid, violations = validate_precedence_contract(
            rule=rule,
            overlays=tuple(),
            overrides=(override,),
        )
        self.assertFalse(valid)
        self.assertGreaterEqual(len(violations), 4)

    def test_hashes_are_deterministic(self) -> None:
        rule_a = RegistryPrecedenceRule(rule_id="x64-hash")
        rule_b = RegistryPrecedenceRule(rule_id="x64-hash")
        self.assertEqual(rule_a.canonical_hash(), rule_b.canonical_hash())


if __name__ == "__main__":
    unittest.main()
