# X.5.6.6 Ethical and Organizational Governance Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Scope

X.5.6.6 introduces strongly typed ethical and organizational governance metadata.
This tranche is metadata-only and does not change runtime behavior.

## Ethical Metadata Schema

Ethical metadata is represented by EthicalProfile.

Fields:
- ethical_posture: minimal | standard | enhanced | critical
- bias_audit: BiasAuditProfile
- transparency: TransparencyProfile
- human_in_loop: HumanInLoopProfile
- governance_committee: GovernanceCommitteeProfile
- kpi: GovernanceKPIProfile

## Sub-Profiles

BiasAuditProfile:
- required
- frequency
- dimensions: demographic | semantic | behavioral | provider
- reviewer_role

TransparencyProfile:
- level: none | basic | enhanced | full
- required_disclosures
- conditions

HumanInLoopProfile:
- required
- conditions
- reviewer_role
- review_interval

GovernanceCommitteeProfile:
- committees
- escalation_path
- conditions

GovernanceKPIProfile:
- metrics
- targets
- conditions

Normalization helper:
- normalize_bias_audit_dimensions(...)

## Validation

Chord-load ethical validation:
- validate_chord_load_ethical_metadata(...)

Checks include:
- config-surface placement requirement
- posture compatibility declaration membership
- posture-specific ethical requirements

EffectiveIR ethical validation:
- validate_effective_ir_ethical_metadata(...)

Checks include:
- bias audit consistency
- transparency consistency
- human-in-loop consistency
- governance committee consistency
- KPI consistency

## EffectiveIR Ethical Resolution

Resolver:
- resolve_effective_ir_ethical_profile(...)

Merge order:
1. posture defaults
2. persona layer
3. cluster layer
4. workspace layer

Output:
- EffectiveIREthicalResolution
  - resolved_ethical_profile
  - ethical_governance_binding
  - merged_layers
  - validation

EthicalGovernanceBinding provides semantic (non-enforcing) surfaces for:
- ethical posture
- bias audit
- transparency
- human-in-loop
- governance committee
- governance KPI

All surfaces are declarative-only in this tranche.

## EffectiveIR Carriage

Effective IR now carries additive ethical metadata fields:
- PersonaEffectiveIR.ethical_metadata
- ClusterEffectiveIR.ethical_metadata
- ChorusEffectiveIR.ethical_metadata

Populated by EffectiveIRBuilder extraction of ethics map blocks.

## Registry Extensions

Registry extension dataclasses now support ethical metadata storage:
- PersonaMetadataExtension.ethics
- ClusterMetadataExtension.ethics
- ProviderMetadataExtension.ethics

Registry merge execution policy remains deferred to X.5.7.

## Posture Requirements

Default posture (chorais@1.0.0):
- ethical metadata remains optional

Raise-aligned posture (raise-aligned@1.0):
- ethical profile required
- required bias audit requires frequency, dimensions, and reviewer role
- enhanced/full transparency requires disclosures
- required human-in-loop requires reviewer role
- critical ethical posture requires governance committee metadata
