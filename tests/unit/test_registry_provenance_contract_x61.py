from __future__ import annotations

import unittest
from datetime import datetime, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


MODULE_PATH = (
    Path(__file__).resolve().parents[2]
    / "chorais"
    / "execution"
    / "registry_provenance_contract.py"
)
SPEC = spec_from_file_location("registry_provenance_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_provenance_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistryProvenance = MODULE.RegistryProvenance
RegistryProvenanceSignatureStatus = MODULE.RegistryProvenanceSignatureStatus
RegistryProvenanceTamperStatus = MODULE.RegistryProvenanceTamperStatus
RegistryProvenanceTrustLevel = MODULE.RegistryProvenanceTrustLevel
merge_registry_provenance = MODULE.merge_registry_provenance
validate_registry_provenance = MODULE.validate_registry_provenance


class TestRegistryProvenanceDeterminism(unittest.TestCase):
    def test_canonical_hash_is_deterministic(self) -> None:
        now = datetime(2026, 4, 13, 8, 0, 0, tzinfo=timezone.utc)
        a = RegistryProvenance(
            source="workspace",
            source_type="local",
            source_uri="file:///workspace/registry.yaml",
            import_chain=("stdlib", "workspace"),
            transformation_chain=("normalize",),
            trust_level=RegistryProvenanceTrustLevel.AUTHORIZED,
            signature_status=RegistryProvenanceSignatureStatus.UNSIGNED,
            tamper_status=RegistryProvenanceTamperStatus.CLEAR,
            timestamp=now,
            loader_context={"loader": "stdlib"},
            discovery_context={"plugin_count": 0},
        )
        b = RegistryProvenance(
            source="workspace",
            source_type="local",
            source_uri="file:///workspace/registry.yaml",
            import_chain=("stdlib", "workspace"),
            transformation_chain=("normalize",),
            trust_level=RegistryProvenanceTrustLevel.AUTHORIZED,
            signature_status=RegistryProvenanceSignatureStatus.UNSIGNED,
            tamper_status=RegistryProvenanceTamperStatus.CLEAR,
            timestamp=now,
            loader_context={"loader": "stdlib"},
            discovery_context={"plugin_count": 0},
        )

        self.assertEqual(a.canonical_hash(), b.canonical_hash())
        self.assertTrue(a.is_replay_equivalent(b))

    def test_with_computed_hash_sets_hash(self) -> None:
        provenance = RegistryProvenance(
            source="stdlib",
            source_type="local",
        )

        with_hash = provenance.with_computed_hash()
        self.assertIsNotNone(with_hash.provenance_hash)
        self.assertEqual(with_hash.provenance_hash, with_hash.canonical_hash())


class TestRegistryProvenanceValidation(unittest.TestCase):
    def test_detected_tamper_fails_validation(self) -> None:
        provenance = RegistryProvenance(
            source="plugins",
            source_type="plugin",
            tamper_status=RegistryProvenanceTamperStatus.DETECTED,
        )

        valid, violations = validate_registry_provenance(provenance)
        self.assertFalse(valid)
        self.assertTrue(any("tamper_status" in message for message in violations))

    def test_invalid_signature_status_fails_validation(self) -> None:
        provenance = RegistryProvenance(
            source="plugins",
            source_type="plugin",
            signature_status=RegistryProvenanceSignatureStatus.INVALID,
        )

        valid, violations = validate_registry_provenance(provenance)
        self.assertFalse(valid)
        self.assertTrue(any("signature_status" in message for message in violations))


class TestRegistryProvenanceMerge(unittest.TestCase):
    def test_merge_appends_chains_deterministically(self) -> None:
        base = RegistryProvenance(
            source="workspace",
            source_type="local",
            import_chain=("stdlib", "workspace"),
            transformation_chain=("normalize",),
        )
        overlay = RegistryProvenance(
            source="workspace",
            source_type="local",
            import_chain=("workspace", "scena"),
            transformation_chain=("overlay", "normalize"),
            trust_level=RegistryProvenanceTrustLevel.TRUSTED,
            signature_status=RegistryProvenanceSignatureStatus.VERIFIED,
        )

        merged = merge_registry_provenance(base, overlay)

        self.assertEqual(merged.import_chain, ("stdlib", "workspace", "scena"))
        self.assertEqual(merged.transformation_chain, ("normalize", "overlay"))
        self.assertEqual(merged.trust_level, RegistryProvenanceTrustLevel.TRUSTED)


if __name__ == "__main__":
    unittest.main()
