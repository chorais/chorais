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
    / "registry_security_gate_contract.py"
)
SPEC = spec_from_file_location("registry_security_gate_contract", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Failed to load registry_security_gate_contract module spec")
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

RegistrySecurityGateInput = MODULE.RegistrySecurityGateInput
RegistrySecurityMetadata = MODULE.RegistrySecurityMetadata
RegistrySignatureStatus = MODULE.RegistrySignatureStatus
RegistryTamperStatus = MODULE.RegistryTamperStatus
RegistryTrustLevel = MODULE.RegistryTrustLevel
UnsignedEntryMigrationPolicy = MODULE.UnsignedEntryMigrationPolicy

run_loader_discovery_security_gate = MODULE.run_loader_discovery_security_gate
validate_registry_security_metadata = MODULE.validate_registry_security_metadata


class _SignatureVerifier:
    def __init__(self, accepted: bool, status: RegistrySignatureStatus, reason: str | None = None):
        self.accepted = accepted
        self.status = status
        self.reason = reason

    def verify_signature(self, gate_input):
        return (self.accepted, self.reason, self.status)


class _TamperDetector:
    def __init__(self, accepted: bool = True, status: RegistryTamperStatus = RegistryTamperStatus.CLEAR, reason: str | None = None):
        self.accepted = accepted
        self.status = status
        self.reason = reason

    def detect_tamper(self, gate_input):
        return (self.accepted, self.reason, self.status, "abc123")


class _ProvenanceValidator:
    def __init__(self, accepted: bool = True, reason: str | None = None):
        self.accepted = accepted
        self.reason = reason

    def validate_provenance(self, gate_input):
        return (self.accepted, self.reason)


class _TrustEvaluator:
    def __init__(self, accepted: bool = True, level: RegistryTrustLevel = RegistryTrustLevel.AUTHORIZED, reason: str | None = None):
        self.accepted = accepted
        self.level = level
        self.reason = reason

    def evaluate_trust(self, gate_input):
        return (self.accepted, self.reason, self.level, self.reason)


class _VersionValidator:
    def __init__(self, accepted: bool = True, reason: str | None = None):
        self.accepted = accepted
        self.reason = reason

    def validate_version_compatibility(self, gate_input):
        return (self.accepted, self.reason)


class _GovernanceValidator:
    def __init__(self, accepted: bool = True, reason: str | None = None):
        self.accepted = accepted
        self.reason = reason

    def validate_governance_metadata(self, gate_input):
        return (self.accepted, self.reason)


class _PrecedenceValidator:
    def __init__(self, accepted: bool = True, reason: str | None = None):
        self.accepted = accepted
        self.reason = reason

    def validate_precedence_override(self, gate_input):
        return (self.accepted, self.reason)


class _ShimValidator:
    def __init__(self, accepted: bool = True, reason: str | None = None):
        self.accepted = accepted
        self.reason = reason

    def validate_shim_boundary(self, gate_input):
        return (self.accepted, self.reason)


class TestSecurityGateContract(unittest.TestCase):
    def _default_input(self) -> RegistrySecurityGateInput:
        return RegistrySecurityGateInput(
            entry_id="provider:openai:gpt-4",
            manifest_hash="abc123",
            payload={"id": "provider:openai:gpt-4"},
            provenance={"source": "workspace"},
            version_metadata={"major": 1, "minor": 0, "patch": 0},
            governance_metadata={"identity": {"principal_id": "loader"}},
            precedence_metadata={"layer": "workspace"},
            shim_metadata={"shim_used": False},
            security_metadata=RegistrySecurityMetadata(),
        )

    def _run(self, gate_input: RegistrySecurityGateInput, signature_status: RegistrySignatureStatus = RegistrySignatureStatus.VERIFIED):
        return run_loader_discovery_security_gate(
            gate_input=gate_input,
            signature_verifier=_SignatureVerifier(True, signature_status),
            tamper_detector=_TamperDetector(),
            provenance_validator=_ProvenanceValidator(),
            trust_evaluator=_TrustEvaluator(),
            version_validator=_VersionValidator(),
            governance_validator=_GovernanceValidator(),
            precedence_validator=_PrecedenceValidator(),
            shim_validator=_ShimValidator(),
        )

    def test_accepts_when_all_stages_pass(self) -> None:
        result = self._run(self._default_input())
        self.assertTrue(result.accepted)
        self.assertIsNone(result.rejection_reason)
        self.assertEqual(len(result.security_metadata.verification_chain), 8)

    def test_rejects_on_tamper_detected(self) -> None:
        result = run_loader_discovery_security_gate(
            gate_input=self._default_input(),
            signature_verifier=_SignatureVerifier(True, RegistrySignatureStatus.VERIFIED),
            tamper_detector=_TamperDetector(True, RegistryTamperStatus.DETECTED, "tamper_detection_failure"),
            provenance_validator=_ProvenanceValidator(),
            trust_evaluator=_TrustEvaluator(),
            version_validator=_VersionValidator(),
            governance_validator=_GovernanceValidator(),
            precedence_validator=_PrecedenceValidator(),
            shim_validator=_ShimValidator(),
        )
        self.assertFalse(result.accepted)
        self.assertEqual(result.rejection_reason, "tamper_detection_failure")

    def test_unsigned_legacy_requires_migration_marker(self) -> None:
        gate_input = self._default_input()
        gate_input = RegistrySecurityGateInput(
            **{**gate_input.__dict__, "provenance": {"migration_marker": "x6.3_unsigned_legacy_migration"}}
        )
        result = run_loader_discovery_security_gate(
            gate_input=gate_input,
            signature_verifier=_SignatureVerifier(False, RegistrySignatureStatus.MISSING, "signature_failure"),
            tamper_detector=_TamperDetector(),
            provenance_validator=_ProvenanceValidator(),
            trust_evaluator=_TrustEvaluator(),
            version_validator=_VersionValidator(),
            governance_validator=_GovernanceValidator(),
            precedence_validator=_PrecedenceValidator(),
            shim_validator=_ShimValidator(),
            unsigned_migration_policy=UnsignedEntryMigrationPolicy(
                allow_unsigned_legacy=True,
                required_marker="x6.3_unsigned_legacy_migration",
            ),
        )
        self.assertTrue(result.accepted)
        self.assertIn("unsigned_legacy_entry_accepted_via_migration_boundary", result.warnings)

    def test_security_metadata_hash_is_deterministic(self) -> None:
        result1 = self._run(self._default_input())
        result2 = self._run(self._default_input())
        self.assertEqual(result1.security_metadata.canonical_hash(), result2.security_metadata.canonical_hash())

    def test_validate_metadata_rejects_detected_tamper(self) -> None:
        metadata = RegistrySecurityMetadata(
            signature_status=RegistrySignatureStatus.VERIFIED,
            tamper_status=RegistryTamperStatus.DETECTED,
            verification_timestamp=datetime.now(timezone.utc),
        )
        valid, violations = validate_registry_security_metadata(metadata)
        self.assertFalse(valid)
        self.assertTrue(any("tamper_status" in item for item in violations))


if __name__ == "__main__":
    unittest.main()
