from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_shim_boundary_migration_contract.py"
)
SPEC = spec_from_file_location("registry_shim_boundary_migration_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_shim_boundary_migration_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryShimBoundaryRule = MODULE.RegistryShimBoundaryRule
RegistryShimLifecycleStage = MODULE.RegistryShimLifecycleStage
RegistryShimMetadata = MODULE.RegistryShimMetadata
RegistryShimMigrationPlan = MODULE.RegistryShimMigrationPlan
RegistryShimRemovalCriteria = MODULE.RegistryShimRemovalCriteria
RegistryShimRemovalPhase = MODULE.RegistryShimRemovalPhase
RegistryShimRemovalTimeline = MODULE.RegistryShimRemovalTimeline
build_default_shim_replacement_mappings = MODULE.build_default_shim_replacement_mappings
validate_registry_shim_contract = MODULE.validate_registry_shim_contract


def _build_shim(criteria: RegistryShimRemovalCriteria, stage: RegistryShimLifecycleStage) -> RegistryShimMetadata:
    now = datetime(2026, 4, 13, tzinfo=timezone.utc)
    return RegistryShimMetadata(
        shim_name="LegacyProviderRegistryShim",
        shim_module="chorais.execution.compat.provider_registry_shim",
        purpose="Legacy provider registry bridge",
        lifecycle_stage=stage,
        boundary_rule=RegistryShimBoundaryRule(
            rule_id="x66-boundary",
            allowed_behavior=("shape_adaptation",),
            prohibited_behavior=("bypass_security", "bypass_precedence"),
        ),
        migration_plan=RegistryShimMigrationPlan(
            plan_id="x66-plan",
            shim_inventory=("LegacyProviderRegistryShim",),
            replacement_mappings=build_default_shim_replacement_mappings(),
            removal_phases=(
                RegistryShimRemovalPhase(
                    phase_name="phase-1",
                    validation_steps=("run_golden",),
                    rollback_strategy=("rollback_to_shim",),
                    governance_checkpoints=("gov-review-1",),
                ),
            ),
            removal_criteria=criteria,
            removal_timeline=RegistryShimRemovalTimeline(
                x7_partial_removal=("remove_provider_shim_paths",),
                x8_full_removal=("remove_all_shims",),
                x9_governance_tooling_validation=("validate_post_removal_governance",),
            ),
            governance_requirements=("envelope_compatible",),
        ),
        created_at=now,
        updated_at=now,
    )


class TestRegistryShimBoundaryMigrationContract(unittest.TestCase):
    def test_contract_valid_for_active_stage_when_criteria_incomplete(self) -> None:
        criteria = RegistryShimRemovalCriteria()
        shim = _build_shim(criteria, RegistryShimLifecycleStage.ACTIVE_COMPATIBILITY)
        valid, violations = validate_registry_shim_contract(shim)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_removal_stage_requires_all_criteria(self) -> None:
        criteria = RegistryShimRemovalCriteria()
        shim = _build_shim(criteria, RegistryShimLifecycleStage.REMOVAL)
        valid, violations = validate_registry_shim_contract(shim)
        self.assertFalse(valid)
        self.assertTrue(any("removal stage requires all removal criteria" in item for item in violations))

    def test_replacement_mapping_contains_known_shims(self) -> None:
        mappings = build_default_shim_replacement_mappings()
        names = {item.shim_name for item in mappings}
        self.assertIn("LegacyProviderRegistryShim", names)
        self.assertIn("LegacyPersonaRegistryShim", names)
        self.assertIn("LegacyClusterRegistryShim", names)
        self.assertIn("coerce_runtime_registry_hub", names)

    def test_canonical_hash_is_deterministic(self) -> None:
        criteria = RegistryShimRemovalCriteria()
        shim_a = _build_shim(criteria, RegistryShimLifecycleStage.ACTIVE_COMPATIBILITY)
        shim_b = _build_shim(criteria, RegistryShimLifecycleStage.ACTIVE_COMPATIBILITY)
        self.assertEqual(shim_a.canonical_hash(), shim_b.canonical_hash())

    def test_all_met_criteria_allows_removal_stage(self) -> None:
        criteria = RegistryShimRemovalCriteria(
            all_registry_entries_migrated=True,
            governance_metadata_unified=True,
            precedence_rules_consolidated=True,
            provenance_metadata_attached=True,
            version_compatibility_metadata_present=True,
            security_metadata_present=True,
            golden_tests_updated=True,
            effective_ir_paths_updated=True,
            scena_paths_updated=True,
        )
        shim = _build_shim(criteria, RegistryShimLifecycleStage.REMOVAL)
        valid, violations = validate_registry_shim_contract(shim)
        self.assertTrue(valid)
        self.assertEqual(violations, [])


if __name__ == "__main__":
    unittest.main()
