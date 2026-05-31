# X.5.6.4 Lifecycle Governance Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Scope

X.5.6.4 introduces lifecycle governance metadata as a strongly typed, posture-aware, declarative layer.
This tranche is metadata-only and does not change runtime behavior.

## Lifecycle Governance Schema

Lifecycle governance is represented by LifecycleGovernanceProfile.

Fields:
- provision: ProvisionProfile
- recertification: RecertificationProfile
- expiry: ExpiryProfile
- ownership: OwnershipProfile
- purpose_drift: PurposeDriftProfile

## Sub-Profiles

ProvisionProfile:
- activation_time
- conditions
- requires_approval

RecertificationProfile:
- interval
- required
- reviewer_role
- conditions

ExpiryProfile:
- expiry_time
- max_lifetime
- conditions

OwnershipProfile:
- owner
- attestation_required
- attestation_interval

PurposeDriftProfile:
- enabled
- sensitivity: low | medium | high
- dimensions: semantic | behavioral | goal | delegation
- review_interval

Normalization helper:
- normalize_purpose_drift_dimensions(...)

## Validation

Chord-load lifecycle validation:
- validate_chord_load_lifecycle_metadata(...)

Checks include:
- config-surface placement requirement
- posture compatibility declaration membership
- posture-specific lifecycle requirements

EffectiveIR lifecycle validation:
- validate_effective_ir_lifecycle_metadata(...)

Checks include:
- merged lifecycle profile validity
- recertification requirement consistency
- ownership attestation consistency
- purpose drift metadata consistency

## EffectiveIR Lifecycle Resolution

Resolver:
- resolve_effective_ir_lifecycle_profile(...)

Merge order:
1. posture defaults
2. persona layer
3. cluster layer
4. workspace layer

Output:
- EffectiveIRLifecycleResolution
  - resolved_lifecycle_profile
  - lifecycle_governance_binding
  - merged_layers
  - validation

LifecycleGovernanceBinding provides semantic (non-enforcing) surfaces for:
- provision
- recertification
- expiry
- ownership
- purpose drift

Purpose drift binding explicitly remains declarative-only.

## EffectiveIR Carriage

Effective IR now carries additive lifecycle metadata fields:
- PersonaEffectiveIR.lifecycle_metadata
- ClusterEffectiveIR.lifecycle_metadata
- ChorusEffectiveIR.lifecycle_metadata

Populated by EffectiveIRBuilder extraction of lifecycle map blocks.

## Registry Extensions

Registry extension dataclasses now support lifecycle governance metadata storage:
- PersonaMetadataExtension.lifecycle_governance
- ClusterMetadataExtension.lifecycle_governance
- ProviderMetadataExtension.lifecycle_governance

Registry merge execution policy remains deferred to X.5.7.

## Posture Requirements

Default posture (chorais@1.0.0):
- lifecycle governance metadata remains optional

Raise-aligned posture (raise-aligned@1.0):
- lifecycle governance profile required
- ownership.owner required
- recertification fields required when recertification.required is true
- ownership attestation interval required when attestation is required
