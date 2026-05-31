# Governance & Metadata Contract (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Scope
Defines governance/profile/posture resolution and metadata propagation across effective IR and lowering.

## Governance Envelope Resolution
Authoritative implementation:
- EffectiveIRBuilder._resolve_governance_envelope
- EffectiveIRBuilder._resolve_profiles
- EffectiveIRBuilder._resolve_posture_definition
- EffectiveIRBuilder._explicit_profile_refs

### Merge Order
1. explicit profile refs (or default chorais@1.0)
2. profile governance block merge (left to right)
3. inline governance overrides
4. posture resolution from profile chain
5. posture defaults application
6. posture requires validation
7. posture forbids validation
8. posture compatibility validation

### Supported Governance Blocks
- identity
- governance
- behavioral
- lifecycle
- forensics
- ethics
- compatibility
- metadata

### Failure Semantics
- unknown profile/posture: blocking GovernanceValidationError
- invalid block names/shapes: blocking GovernanceValidationError
- requires/forbids/compatibility violations: blocking GovernanceValidationError

## Profile/Posture Rules
- explicit profile_refs preserved in declared order
- singular profile field merged into profile_refs if present
- default profile injection applies when no explicit refs
- conflicting posture declarations across profiles are blocking

## Metadata Propagation Rules
Path:
- AST metadata block -> MetadataIR.values
- MetadataIR.values -> inline governance extraction (behavioral/lifecycle/forensics/ethics/metadata)
- GovernanceEnvelopeIR -> effective governance metadata surfaces
- effective scena metadata -> ScenaAST metadata values
- canonical scena metadata -> runtime context scena_metadata/governance extraction

Runtime context behavior:
- governance extracted from metadata.values.governance
- deprecated governance_metadata field is rejected

## Determinism Rules
- metadata key projection uses sorted keys where canonicalized
- governance diagnostics are structured and deterministic
- no random/time-based governance metadata generation

## Freeze Constraints
- No governance merge-order changes in X.M.3.
- No profile default fallback changes in X.M.3.
- No metadata propagation path changes in X.M.3.
