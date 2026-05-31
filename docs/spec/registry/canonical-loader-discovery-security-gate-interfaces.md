# Canonical Loader/Discovery Security Gate Interfaces (X.6.3)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.3
Date: 2026-04-13
Status: Contract

---

## Purpose

Define stage interfaces for the canonical 8-stage security gate pipeline.

---

## Interface Set

SignatureVerifier
- verify_signature(gate_input) -> (accepted, reason, signature_status)

TamperDetector
- detect_tamper(gate_input) -> (accepted, reason, tamper_status, tamper_hash)

ProvenanceValidator
- validate_provenance(gate_input) -> (accepted, reason)

TrustEvaluator
- evaluate_trust(gate_input) -> (accepted, reason, trust_level, trust_reason)

VersionCompatibilityValidator
- validate_version_compatibility(gate_input) -> (accepted, reason)

GovernanceMetadataValidator
- validate_governance_metadata(gate_input) -> (accepted, reason)

PrecedenceOverrideValidator
- validate_precedence_override(gate_input) -> (accepted, reason)

ShimBoundaryValidator
- validate_shim_boundary(gate_input) -> (accepted, reason)

---

## Pipeline Contract

Entry point:
- run_loader_discovery_security_gate(...)

Output:
- RegistrySecurityGateResult
  - accepted
  - rejection_reason
  - security_metadata
  - warnings

---

## Error Semantics

Canonical rejection reasons:
- signature_failure
- tamper_detection_failure
- provenance_violation
- trust_violation
- version_compatibility_violation
- governance_metadata_violation
- precedence_override_violation
- shim_bypass_attempt

---

## Migration Contract

UnsignedEntryMigrationPolicy governs legacy unsigned acceptance path.

Rules:
- policy.allow_unsigned_legacy must be true
- provenance migration marker must be present
- warning must be emitted

---

## Determinism Contract

For equal inputs and stage adapter behavior:
- accepted output is deterministic
- rejection_reason is deterministic
- verification_chain stage ordering is deterministic
- metadata canonical hash is deterministic
