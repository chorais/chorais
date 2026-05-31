# Pipe Chain Governance Contract - Design Contract (X.13.4)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define governance, security, federation, precedence, versioning, compatibility, and identity-stability rules for pipe chains.

## 2. Governance Metadata
Required governance metadata fields:
- governance_schema_version
- allowed_operations
- allowed_registry_categories
- allowed_assets
- allowed_chain_types
- trust_boundary
- retention_policy

Governance requirements:
- Governance metadata must be deterministic and JSON-serializable.
- Evaluation is fail-closed when required governance fields are missing or malformed.

## 3. Security Metadata
Required security metadata fields:
- trust_level
- posture
- policy_version
- allow_cross_workspace

Security requirements:
- Chain execution posture and trust level must be explicit.
- Security metadata must remain stable across identity-relevant boundaries.
- Security policy cannot authorize bypass of hop-level protected-core rules.

## 4. Federation Metadata
Required federation metadata fields:
- source_type
- source_id
- source_uri
- trust_level
- federation_boundary
- conflict_policy

Federation requirements:
- Federated chain provenance must be explicit.
- Untrusted federation state is not admissible for authoritative chain execution.

## 5. Precedence Rules for Chains
- Chain precedence must be deterministic and metadata-declared.
- Authoritative precedence is required for admitted runtime chains.
- Chain precedence does not allow override of hop-level protected-core pipe constraints.

## 6. Versioning Rules
- v1 chain contracts use explicit chain_version.
- Version evolution is additive-only after Beta freeze.
- Breaking removals or renames in identity/governance/compatibility fields are disallowed.

## 7. Compatibility Rules
- compatibility_contract governs chain admissibility across chain versions.
- Chain compatibility must compose with hop-level compatibility contracts.
- Compatibility override cannot bypass protected-core hop restrictions.

## 8. Protected-Core Rules (v1)
- Chain definitions are NOT protected_core in v1.
- protection_contract.class for chain entities must be overrideable or equivalent non-core class.
- Hop-level protected_core pipes remain fully enforced under existing protected-core rules.

## 9. Identity Stability Requirements
- Chain identity must be stable across discovery, admission, execution, and replay boundaries.
- Identity-relevant governance/security/federation fields must be deterministic.
- Runtime-context and ephemeral fields are excluded from identity-relevant snapshots.

## 10. Alignment With Existing Models
- Aligns with protected-core identity model invariants.
- Aligns with Pipes Pack v1 hop-level governance, compatibility, and replay constraints.
- Uses existing replay sealing mismatch families without defining new governance code families.

## 11. Non-Implementation Clause
This document is design-only and does not introduce runtime implementation changes.
