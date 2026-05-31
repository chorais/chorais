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
    / "registry_governance_metadata_contract.py"
)
SPEC = spec_from_file_location("registry_governance_metadata_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_governance_metadata_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryBehavioralMetadata = MODULE.RegistryBehavioralMetadata
RegistryCapabilityMetadata = MODULE.RegistryCapabilityMetadata
RegistryCompatibilityMetadata = MODULE.RegistryCompatibilityMetadata
RegistryEthicsMetadata = MODULE.RegistryEthicsMetadata
RegistryForensicsMetadata = MODULE.RegistryForensicsMetadata
RegistryGovernanceEnvelopeMetadata = MODULE.RegistryGovernanceEnvelopeMetadata
RegistryGovernanceMetadata = MODULE.RegistryGovernanceMetadata
RegistryIdentityMetadata = MODULE.RegistryIdentityMetadata
RegistryLifecycleMetadata = MODULE.RegistryLifecycleMetadata

validate_registry_governance_metadata_contract = MODULE.validate_registry_governance_metadata_contract


def _build_metadata() -> RegistryGovernanceMetadata:
    now = datetime(2026, 4, 13, tzinfo=timezone.utc)
    return RegistryGovernanceMetadata(
        identity=RegistryIdentityMetadata(
            persona_identity="persona:analyst",
            provider_identity="provider:openai:gpt-4",
            memory_identity="memory:vector",
            capability_identity="capability:invoke_provider",
            governance_identity="governance:default",
        ),
        capability=RegistryCapabilityMetadata(
            capability_envelope=("invoke_provider",),
            capability_constraints=("no_external_write",),
            capability_ceilings=("cap.read",),
            capability_compatibility=("raise-aligned@1.0",),
        ),
        behavioral=RegistryBehavioralMetadata(
            behavioral_constraints=("deterministic",),
            behavioral_invariants=("idempotent_retries",),
            behavioral_override_semantics=("explicit_only",),
        ),
        lifecycle=RegistryLifecycleMetadata(
            creation_timestamp=now,
            update_timestamp=now + timedelta(minutes=1),
            deprecation_metadata={"stage": "none"},
            removal_metadata={"stage": "none"},
        ),
        ethics=RegistryEthicsMetadata(
            ethical_constraints=("bias_review_required",),
            ethical_override_semantics=("governance_approval",),
            ethical_provenance={"source": "internal"},
        ),
        compatibility=RegistryCompatibilityMetadata(
            compatibility_level="default",
            compatibility_override=None,
            compatibility_evaluator_inputs={"required_posture": "raise-aligned@1.0"},
        ),
        forensics=RegistryForensicsMetadata(
            audit_chain=("load", "validate", "admit"),
            forensic_markers=("marker:a",),
            forensic_provenance={"snapshot_id": "snap-1"},
        ),
        envelope=RegistryGovernanceEnvelopeMetadata(
            governance_ceilings=("risk<=high",),
            governance_constraints=("no_forbidden_provider",),
            governance_override_semantics=("explicit_only",),
        ),
    )


class TestRegistryGovernanceMetadataContract(unittest.TestCase):
    def test_contract_validation_passes_for_canonical_metadata(self) -> None:
        metadata = _build_metadata()
        valid, violations = validate_registry_governance_metadata_contract(metadata)
        self.assertTrue(valid)
        self.assertEqual(violations, [])

    def test_contract_validation_rejects_bad_lifecycle_ordering(self) -> None:
        metadata = _build_metadata()
        broken = RegistryGovernanceMetadata(
            **{
                **metadata.__dict__,
                "lifecycle": RegistryLifecycleMetadata(
                    creation_timestamp=metadata.lifecycle.update_timestamp,
                    update_timestamp=metadata.lifecycle.creation_timestamp,
                ),
            }
        )
        valid, violations = validate_registry_governance_metadata_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("creation_timestamp" in item for item in violations))

    def test_extensions_cannot_shadow_canonical_pillars(self) -> None:
        metadata = _build_metadata()
        broken = RegistryGovernanceMetadata(
            **{
                **metadata.__dict__,
                "extensions": {"identity": {"shadow": True}},
            }
        )
        valid, violations = validate_registry_governance_metadata_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("shadow canonical metadata pillars" in item for item in violations))

    def test_canonical_hash_is_deterministic(self) -> None:
        metadata_a = _build_metadata()
        metadata_b = _build_metadata()
        self.assertEqual(metadata_a.canonical_hash(), metadata_b.canonical_hash())

    def test_schema_version_must_be_semver(self) -> None:
        metadata = _build_metadata()
        broken = RegistryGovernanceMetadata(
            **{
                **metadata.__dict__,
                "schema_version": "v1",
            }
        )
        valid, violations = validate_registry_governance_metadata_contract(broken)
        self.assertFalse(valid)
        self.assertTrue(any("schema_version" in item for item in violations))


if __name__ == "__main__":
    unittest.main()
