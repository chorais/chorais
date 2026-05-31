# Canonical Governance Metadata Interfaces (X.6.5)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.5
Date: 2026-04-13
Status: Contract

---

## Purpose

Define interface contracts for governance metadata validation, merge, override, and awareness checks.

---

## Interface Set

GovernanceMetadataValidator
- validate_metadata(metadata) -> (valid, violations)

GovernanceMetadataMerger
- merge_metadata(base, overlay) -> (accepted, reason, merged)

GovernanceMetadataOverrideValidator
- validate_override(base, override) -> (accepted, reason)

GovernanceMetadataProvenanceValidator
- validate_provenance_awareness(metadata) -> (accepted, reason)

GovernanceMetadataVersionCompatibilityValidator
- validate_version_awareness(metadata) -> (accepted, reason)

GovernanceMetadataSecurityValidator
- validate_security_awareness(metadata) -> (accepted, reason)

GovernanceMetadataPrecedenceValidator
- validate_precedence_awareness(metadata) -> (accepted, reason)

---

## Contract Notes

- X.6.5 defines interface contracts only.
- Enforcement implementations are deferred to X.6.6-X.6.9.
- Interface outcomes must be deterministic and replay-compatible.

---

## Error Vocabulary

- metadata_schema_violation
- metadata_merge_conflict
- metadata_override_violation
- metadata_provenance_violation
- metadata_version_compatibility_violation
- metadata_security_violation
- metadata_precedence_violation
