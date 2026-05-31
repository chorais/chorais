# Pipe Chain Metadata Schema - Design Contract (X.13.4)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define a deterministic, governance-grade metadata schema for pipe chains in Pipe Chains Pack v1.

## 2. Required Metadata Fields
Required top-level fields:
- chain_name: string
- chain_version: string
- chain_type: string
- ordered_pipe_list: list of strings
- chain_namespace: string
- compatibility_contract: mapping
- governance_contract: mapping
- security_contract: mapping
- federation_contract: mapping
- provenance_contract: mapping
- protection_contract: mapping

Required compatibility metadata fields:
- compatibility_contract.compatibility_level
- compatibility_contract.compatibility_override
- compatibility_contract.compatibility_evaluator_inputs

Required structure constraints:
- chain_type must be one of: linear_chain, conditional_chain, branching_chain.
- ordered_pipe_list must preserve declared deterministic hop order.

## 3. Optional Metadata Fields
Optional top-level fields:
- chain_description: string
- chain_tags: list of strings
- chain_parameters: mapping
- hop_predicates: list of mappings
- branching_map: mapping (design declaration only)
- replay_sealing_contract: mapping
- precedence_contract: mapping
- extensions: mapping

## 4. Deterministic Serialization Rules
- Metadata must be JSON-serializable.
- Canonical serialization uses deterministic key ordering.
- ordered_pipe_list order is semantically significant and must not be re-sorted.
- Lists representing sets must be stably ordered.
- Runtime-only objects are disallowed.

Ephemeral exclusions from identity-relevant snapshots include:
- runtime_context
- runtime_metadata
- created_at
- updated_at
- creation_timestamp
- update_timestamp
- sealing_timestamp

## 5. Identity-Relevant Fields
Identity-relevant fields:
- chain_name
- chain_version
- chain_type
- ordered_pipe_list
- chain_namespace
- protection_contract
- compatibility_contract
- governance_contract (identity-relevant subset)
- security_contract (identity-relevant subset)
- federation_contract (identity-relevant subset)
- provenance_contract (identity-relevant subset)

Identity subset policy:
- Include fields that alter semantic behavior, admissibility, trust, compatibility, or replay equivalence.
- Exclude operational-only timestamps and runtime-local mutable context.

## 6. Governance/Security/Federation Metadata Fields
Governance metadata minimum fields:
- governance_schema_version
- allowed_operations
- allowed_registry_categories
- allowed_assets
- trust_boundary

Security metadata minimum fields:
- trust_level
- posture
- policy_version

Federation metadata minimum fields:
- source_type
- source_id
- source_uri
- trust_level
- federation_boundary
- conflict_policy

## 7. Protected-Core and Precedence Alignment
- In v1, chain protection_contract.class must not be protected_core.
- Hop-level protected_core pipes remain protected by underlying pipe contracts.
- precedence_contract, when present, must remain authoritative and deterministic.

## 8. Validation Expectations (Design-Level)
- Missing required fields is a hard contract violation.
- Invalid chain_type is a contract violation.
- Non-deterministic metadata shape or hop order ambiguity is a contract violation.
