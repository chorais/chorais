from __future__ import annotations

import sys
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_contract_test_matrix.py"
)
SPEC = spec_from_file_location("registry_contract_test_matrix", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_contract_test_matrix module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryTestCase = MODULE.RegistryTestCase
RegistryTestCategory = MODULE.RegistryTestCategory
RegistryTestMatrix = MODULE.RegistryTestMatrix
build_default_registry_test_matrix = MODULE.build_default_registry_test_matrix
validate_registry_test_matrix_contract = MODULE.validate_registry_test_matrix_contract


class TestRegistryContractTestMatrixX67(unittest.TestCase):
    def test_default_matrix_is_valid(self) -> None:
        matrix = build_default_registry_test_matrix()
        valid, violations = validate_registry_test_matrix_contract(matrix)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_canonical_hash_is_deterministic(self) -> None:
        matrix_a = build_default_registry_test_matrix()
        matrix_b = build_default_registry_test_matrix()
        self.assertEqual(matrix_a.canonical_hash(), matrix_b.canonical_hash())

    def test_invalid_coverage_threshold_is_rejected(self) -> None:
        matrix = build_default_registry_test_matrix()
        broken = RegistryTestMatrix(
            **{
                **matrix.__dict__,
                "minimum_coverage": {**matrix.minimum_coverage, "loader": 1.25},
            }
        )
        valid, violations = validate_registry_test_matrix_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("loader" in item for item in violations))

    def test_case_with_unknown_invariant_is_rejected(self) -> None:
        matrix = build_default_registry_test_matrix()
        x60_case = matrix.contract_to_cases["X.6.0"][0]
        broken_case = RegistryTestCase(
            **{
                **x60_case.__dict__,
                "required_invariants": x60_case.required_invariants + ("unknown_invariant",),
            }
        )
        broken = RegistryTestMatrix(
            **{
                **matrix.__dict__,
                "contract_to_cases": {
                    **matrix.contract_to_cases,
                    "X.6.0": (broken_case,),
                },
            }
        )
        valid, violations = validate_registry_test_matrix_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("unknown invariant" in item for item in violations))

    def test_case_with_no_categories_is_rejected(self) -> None:
        matrix = build_default_registry_test_matrix()
        x61_case = matrix.contract_to_cases["X.6.1"][0]
        broken_case = RegistryTestCase(
            **{
                **x61_case.__dict__,
                "categories": tuple(),
            }
        )
        broken = RegistryTestMatrix(
            **{
                **matrix.__dict__,
                "contract_to_cases": {
                    **matrix.contract_to_cases,
                    "X.6.1": (broken_case,),
                },
            }
        )
        valid, violations = validate_registry_test_matrix_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("at least one category" in item for item in violations))


if __name__ == "__main__":
    unittest.main()
