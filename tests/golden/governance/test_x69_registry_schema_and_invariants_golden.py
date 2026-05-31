from __future__ import annotations

import sys
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]


def _load_module(module_name: str, relative_path: str):
    module_path = REPO_ROOT / relative_path
    spec = spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Failed to load module spec for {relative_path}")
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class TestX69RegistrySchemaAndInvariantsGolden(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.provenance = _load_module(
            "registry_provenance_contract",
            "chorais/execution/registry_provenance_contract.py",
        )
        cls.compatibility = _load_module(
            "registry_version_compatibility_contract",
            "chorais/execution/registry_version_compatibility_contract.py",
        )
        cls.security = _load_module(
            "registry_security_gate_contract",
            "chorais/execution/registry_security_gate_contract.py",
        )
        cls.precedence = _load_module(
            "registry_precedence_overlay_contract",
            "chorais/execution/registry_precedence_overlay_contract.py",
        )
        cls.governance = _load_module(
            "registry_governance_metadata_contract",
            "chorais/execution/registry_governance_metadata_contract.py",
        )
        cls.shim = _load_module(
            "registry_shim_boundary_migration_contract",
            "chorais/execution/registry_shim_boundary_migration_contract.py",
        )
        cls.federation = _load_module(
            "registry_federation_readiness_contract",
            "chorais/execution/registry_federation_readiness_contract.py",
        )

    def test_metadata_schema_defaults_are_valid(self) -> None:
        federation_meta = self.federation.build_default_registry_federation_metadata()
        valid, violations = self.federation.validate_registry_federation_contract(federation_meta)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

        shim_criteria = self.shim.RegistryShimRemovalCriteria()
        shim_meta = self.shim.RegistryShimMetadata(
            shim_name="golden-shim",
            shim_module="chorais.execution.compat.provider_registry_shim",
            purpose="Golden schema validation shim",
            lifecycle_stage=self.shim.RegistryShimLifecycleStage.ACTIVE_COMPATIBILITY,
            boundary_rule=self.shim.RegistryShimBoundaryRule(
                rule_id="x69-shim-boundary",
                allowed_behavior=("shape_adaptation",),
                prohibited_behavior=("bypass_security",),
            ),
            migration_plan=self.shim.RegistryShimMigrationPlan(
                plan_id="x69-shim-plan",
                shim_inventory=("golden-shim",),
                replacement_mappings=self.shim.build_default_shim_replacement_mappings(),
                removal_phases=(
                    self.shim.RegistryShimRemovalPhase(
                        phase_name="phase-1",
                        validation_steps=("run-golden",),
                    ),
                ),
                removal_criteria=shim_criteria,
            ),
        )
        valid, violations = self.shim.validate_registry_shim_contract(shim_meta)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_canonical_hash_determinism_across_x6_contracts(self) -> None:
        fed_a = self.federation.build_default_registry_federation_metadata()
        fed_b = self.federation.build_default_registry_federation_metadata()
        self.assertEqual(fed_a.canonical_hash(), fed_b.canonical_hash())

        matrix = _load_module(
            "registry_contract_test_matrix",
            "chorais/execution/registry_contract_test_matrix.py",
        )
        m_a = matrix.build_default_registry_test_matrix()
        m_b = matrix.build_default_registry_test_matrix()
        self.assertEqual(m_a.canonical_hash(), m_b.canonical_hash())

    def test_validator_entry_points_return_contract_shapes(self) -> None:
        fed_meta = self.federation.build_default_registry_federation_metadata()
        fed_result = self.federation.validate_registry_federation_contract(fed_meta)
        self.assertIsInstance(fed_result, tuple)
        self.assertEqual(len(fed_result), 2)
        self.assertIsInstance(fed_result[0], bool)
        self.assertIsInstance(fed_result[1], list)

        matrix = _load_module(
            "registry_contract_test_matrix_2",
            "chorais/execution/registry_contract_test_matrix.py",
        )
        matrix_result = matrix.validate_registry_test_matrix_contract(
            matrix.build_default_registry_test_matrix()
        )
        self.assertIsInstance(matrix_result, tuple)
        self.assertEqual(len(matrix_result), 2)
        self.assertIsInstance(matrix_result[0], bool)
        self.assertIsInstance(matrix_result[1], list)


if __name__ == "__main__":
    unittest.main()
