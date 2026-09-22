"""VCE-11: Override contract surfaced in shadow-mode compatibility gate.

Verifies that ``compatibility_gate.evaluate_compatibility_shadow_contract``
implements the X.6.2 override contract: when an override permits a mismatch
that would otherwise reject, ``override_applied`` is set True in the output.
"""

from __future__ import annotations

import unittest

from chorais.compatibility_gate import (
    CompatibilityOverride,
    evaluate_compatibility_shadow,
    evaluate_compatibility_shadow_contract,
)


class TestShadowOverrideContract(unittest.TestCase):
    def test_major_mismatch_rejected_without_override(self) -> None:
        result = evaluate_compatibility_shadow_contract(
            required_version="1.0.0",
            candidate_version="2.0.0",
        )
        self.assertFalse(result.compatible)
        self.assertFalse(result.override_applied)
        self.assertTrue(any(d["code"] == "X7301" for d in result.diagnostics))

    def test_major_mismatch_allowed_with_override(self) -> None:
        override = CompatibilityOverride(
            override_id="ovr-1",
            approver="governance-committee",
            reason="controlled migration",
            allow_major_mismatch=True,
        )
        result = evaluate_compatibility_shadow_contract(
            required_version="1.0.0",
            candidate_version="2.0.0",
            override=override,
        )
        self.assertTrue(result.compatible)
        self.assertTrue(result.override_applied)

    def test_minor_mismatch_strict_allowed_with_override(self) -> None:
        override = CompatibilityOverride(
            override_id="ovr-2",
            approver="governance-committee",
            reason="minor drift accepted",
            allow_minor_mismatch=True,
        )
        result = evaluate_compatibility_shadow_contract(
            required_version="1.2.0",
            candidate_version="1.3.0",
            compatibility_level="strict",
            override=override,
        )
        self.assertTrue(result.compatible)
        self.assertTrue(result.override_applied)

    def test_patch_mismatch_strict_allowed_with_override(self) -> None:
        override = CompatibilityOverride(
            override_id="ovr-3",
            approver="governance-committee",
            reason="patch drift accepted",
            allow_patch_mismatch=True,
        )
        result = evaluate_compatibility_shadow_contract(
            required_version="1.2.3",
            candidate_version="1.2.5",
            compatibility_level="strict",
            override=override,
        )
        self.assertTrue(result.compatible)
        self.assertTrue(result.override_applied)

    def test_hard_deprecation_rejected_without_override(self) -> None:
        result = evaluate_compatibility_shadow_contract(
            required_version="1.0.0",
            candidate_version="1.0.0",
            deprecation_stage="hard_deprecation",
        )
        self.assertFalse(result.compatible)
        self.assertFalse(result.override_applied)

    def test_hard_deprecation_allowed_with_override(self) -> None:
        override = CompatibilityOverride(
            override_id="ovr-4",
            approver="governance-committee",
            reason="deprecation grace period",
        )
        result = evaluate_compatibility_shadow_contract(
            required_version="1.0.0",
            candidate_version="1.0.0",
            deprecation_stage="hard_deprecation",
            override=override,
        )
        self.assertTrue(result.compatible)
        self.assertTrue(result.override_applied)

    def test_removed_stage_always_rejects(self) -> None:
        override = CompatibilityOverride(
            override_id="ovr-5",
            approver="governance-committee",
            reason="cannot override removal",
        )
        result = evaluate_compatibility_shadow_contract(
            required_version="1.0.0",
            candidate_version="1.0.0",
            deprecation_stage="removed",
            override=override,
        )
        self.assertFalse(result.compatible)
        self.assertFalse(result.override_applied)

    def test_no_override_no_attribution(self) -> None:
        result = evaluate_compatibility_shadow_contract(
            required_version="1.2.3",
            candidate_version="1.2.3",
            compatibility_level="strict",
        )
        self.assertTrue(result.compatible)
        self.assertFalse(result.override_applied)

    def test_backward_compat_wrapper_unchanged(self) -> None:
        compatible, diagnostics = evaluate_compatibility_shadow(
            required_version="1.2.0",
            candidate_version="1.2.3",
            compatibility_level="patch_flexible",
        )
        self.assertTrue(compatible)
        self.assertIsInstance(diagnostics, list)


if __name__ == "__main__":
    unittest.main()
