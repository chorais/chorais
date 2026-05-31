from __future__ import annotations

import sys
import unittest
from datetime import timedelta
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_federation_readiness_contract.py"
)
SPEC = spec_from_file_location("registry_federation_readiness_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_federation_readiness_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryFederationMetadata = MODULE.RegistryFederationMetadata
build_default_registry_federation_metadata = MODULE.build_default_registry_federation_metadata
validate_registry_federation_contract = MODULE.validate_registry_federation_contract


class TestRegistryFederationReadinessContractX68(unittest.TestCase):
    def test_default_federation_metadata_is_valid(self) -> None:
        metadata = build_default_registry_federation_metadata()
        valid, violations = validate_registry_federation_contract(metadata)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_canonical_hash_is_deterministic(self) -> None:
        metadata_a = build_default_registry_federation_metadata()
        metadata_b = build_default_registry_federation_metadata()
        self.assertEqual(metadata_a.canonical_hash(), metadata_b.canonical_hash())

    def test_missing_required_extension_point_is_rejected(self) -> None:
        metadata = build_default_registry_federation_metadata()
        broken = RegistryFederationMetadata(
            **{
                **metadata.__dict__,
                "federation_extension_points": tuple(
                    item
                    for item in metadata.federation_extension_points
                    if item != "remote_trust_exchange"
                ),
            }
        )
        valid, violations = validate_registry_federation_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("federation_extension_points" in item for item in violations))

    def test_governance_non_bypass_markers_are_required(self) -> None:
        metadata = build_default_registry_federation_metadata()
        broken = RegistryFederationMetadata(
            **{
                **metadata.__dict__,
                "governance_semantics": ("admissibility_must_hold",),
            }
        )
        valid, violations = validate_registry_federation_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("governance_semantics" in item for item in violations))

    def test_timestamp_ordering_is_validated(self) -> None:
        metadata = build_default_registry_federation_metadata()
        broken = RegistryFederationMetadata(
            **{
                **metadata.__dict__,
                "created_at": metadata.updated_at + timedelta(minutes=1),
            }
        )
        valid, violations = validate_registry_federation_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("created_at" in item for item in violations))


if __name__ == "__main__":
    unittest.main()
