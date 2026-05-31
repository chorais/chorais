# Pipe Governance Contract - Design Contract (X.13.3)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define governance, security, federation, precedence, and compatibility rules for canonical pipe entries.

## 2. Governance Metadata
Required governance metadata fields:
- governance_schema_version
- allowed_operations
- allowed_registry_categories
- allowed_assets
- trust_boundary
- retention_policy

Governance requirements:
- Governance metadata is deterministic and JSON-serializable.
- Governance decisions are fail-closed when required fields are missing or malformed.

## 3. Security Metadata
Required security metadata fields:
- trust_level
- posture
- policy_version

Security requirements:
- trust_level and posture must be explicit for governed admission.
- security metadata must remain stable across identity-relevant boundaries.

## 4. Federation Metadata
Required federation metadata fields:
- source_type
- source_id
- source_uri
- trust_level
- federation_boundary
- conflict_policy

Federation requirements:
- Federation provenance must be explicit.
- Untrusted federation state is not admissible for protected identity replacement.

## 5. Protected-Core Rules for Pipes
Canonical protected_core pipes in v1:
- sanitize@1.0
- extract@1.0

Rules:
- No protected_core overwrite.
- No protected_core version gazumping.
- No namespace impersonation for protected_core lineages.
- Protected identity mismatch is a hard block condition.

## 6. Precedence Rules
- Static precedence does not permit protected_core replacement.
- Dynamic/workspace/plugin overlays may be admitted for diagnostics but cannot override protected_core entries.
- Precedence metadata must declare authoritative versus non-authoritative policy state.

## 7. Versioning Rules
- Canonical pack version for listed pipes is 1.0.
- Version evolution is additive-only post-Beta freeze.
- Breaking field removals or renames in identity/governance surfaces are disallowed.

## 8. Compatibility Rules
- compatibility_contract governs admissibility across versions.
- Compatibility override cannot bypass protected_core prohibitions.
- Compatibility signals must be deterministic and traceable in metadata.

## 9. Alignment With Identity and Replay
- Governance contract fields that affect behavior, trust, or admissibility are identity-relevant.
- Replay sealing equivalence must include governance-relevant pipe identity surfaces.
- Governance/security/federation divergence between sealed and replay-time states is a replay block condition.

## 10. Non-Implementation Clause
This document is a design contract only and does not define runtime implementation changes.
