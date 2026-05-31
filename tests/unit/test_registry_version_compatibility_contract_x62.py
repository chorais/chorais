from __future__ import annotations

import sys
import unittest
from datetime import datetime, timedelta, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_version_compatibility_contract.py"
)
SPEC = spec_from_file_location("registry_version_compatibility_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_version_compatibility_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

CompatibilityEvaluationResult = MODULE.CompatibilityEvaluationResult
RegistryCompatibilityLevel = MODULE.RegistryCompatibilityLevel
RegistryCompatibilityOverride = MODULE.RegistryCompatibilityOverride
RegistryDeprecationMetadata = MODULE.RegistryDeprecationMetadata
RegistryDeprecationStage = MODULE.RegistryDeprecationStage
RegistryVersion = MODULE.RegistryVersion

evaluate_deprecation_lifecycle = MODULE.evaluate_deprecation_lifecycle
evaluate_version_compatibility_contract = MODULE.evaluate_version_compatibility_contract
validate_registry_version_contract = MODULE.validate_registry_version_contract


class TestVersionCompatibilityContract(unittest.TestCase):
    def test_major_mismatch_rejected_without_override(self) -> None:
        required = RegistryVersion(major=1, minor=0, patch=0)
        candidate = RegistryVersion(major=2, minor=0, patch=0)

        result = evaluate_version_compatibility_contract(
            required=required,
            candidate=candidate,
        )

        self.assertFalse(result.compatible)
        self.assertEqual(result.rejection_reason, "incompatible_major_version")

    def test_major_mismatch_allowed_with_override(self) -> None:
        required = RegistryVersion(major=1, minor=0, patch=0)
        candidate = RegistryVersion(major=2, minor=0, patch=0)
        override = RegistryCompatibilityOverride(
            override_id="ovr-1",
            approver="governance-committee",
            reason="controlled migration",
            allow_major_mismatch=True,
        )

        result = evaluate_version_compatibility_contract(
            required=required,
            candidate=candidate,
            override=override,
        )

        self.assertTrue(result.compatible)
        self.assertTrue(result.override_applied)

    def test_soft_deprecation_warns(self) -> None:
        required = RegistryVersion(major=1, minor=0, patch=0)
        candidate = RegistryVersion(major=1, minor=0, patch=1)
        metadata = RegistryDeprecationMetadata(stage=RegistryDeprecationStage.SOFT_DEPRECATION)

        result = evaluate_version_compatibility_contract(
            required=required,
            candidate=candidate,
            deprecation=metadata,
        )

        self.assertTrue(result.compatible)
        self.assertIn("soft_deprecation", result.warnings)

    def test_removed_stage_rejects(self) -> None:
        required = RegistryVersion(major=1, minor=0, patch=0)
        candidate = RegistryVersion(major=1, minor=0, patch=0)
        metadata = RegistryDeprecationMetadata(stage=RegistryDeprecationStage.REMOVED)

        result = evaluate_version_compatibility_contract(
            required=required,
            candidate=candidate,
            deprecation=metadata,
        )

        self.assertFalse(result.compatible)
        self.assertEqual(result.rejection_reason, "removal_violation")


class TestVersionContractValidation(unittest.TestCase):
    def test_removed_stage_requires_removed_in(self) -> None:
        version = RegistryVersion(
            major=1,
            minor=0,
            patch=0,
            deprecation_stage=RegistryDeprecationStage.REMOVED,
            removed_in=None,
        )

        valid, violations = validate_registry_version_contract(version)
        self.assertFalse(valid)
        self.assertTrue(any("removed_in" in message for message in violations))


class TestDeprecationLifecycle(unittest.TestCase):
    def test_stage_progression_by_time(self) -> None:
        now = datetime(2026, 4, 13, tzinfo=timezone.utc)
        metadata = RegistryDeprecationMetadata(
            stage=RegistryDeprecationStage.ACTIVE,
            deprecated_at=now - timedelta(days=2),
            hard_deprecation_at=now - timedelta(days=1),
            removed_at=now + timedelta(days=1),
        )

        stage = evaluate_deprecation_lifecycle(metadata=metadata, now=now)
        self.assertEqual(stage, RegistryDeprecationStage.HARD_DEPRECATION)


if __name__ == "__main__":
    unittest.main()
