# X.5.6.2 Governance Surfaces Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Overview

X.5.6.2 introduces strongly typed governance metadata schemas and validation surfaces.
The implementation is metadata-only and does not alter runtime behavior.

Primary module:
- chorais/runtime/orchestration/identity_governance.py

## Governance Metadata Schema

Governance metadata is represented by GovernanceProfile.

Fields:
- risk_class: low | medium | high | critical
- impact_class: low | medium | high | critical
- explainability: none | basic | full
- auditability: none | partial | full
- provenance: ProvenanceProfile
- lineage: LineageProfile
- delegation: DelegationProfile
- trust_boundary: internal | external | cross-tenant
- compliance: tuple of ComplianceTag

## Compliance Tags

ComplianceTag enum values:
- gdpr
- eu-ai-act
- pipl
- hipaa
- soc2
- iso-42001
- internal-policy

Normalization helper:
- normalize_compliance_tags(...)

## Sub-Profiles

ProvenanceProfile:
- model_origin
- data_origin
- vendor
- certifications

LineageProfile:
- inputs
- transforms
- outputs

DelegationProfile:
- max_depth
- allowed_targets
- forbidden_targets
- require_explicit

## Validation

Chord-load governance validation:
- validate_chord_load_governance_metadata(...)

Checks include:
- config-surface placement
- posture compatibility declarations
- posture-required governance presence
- delegation target conflicts

EffectiveIR governance validation:
- validate_effective_ir_governance_metadata(...)

Checks include:
- merged governance profile validity
- floor/ceiling conflict detection
- posture compatibility
- risk/impact consistency warning surface

## EffectiveIR Governance Resolution

Resolver:
- resolve_effective_ir_governance_profile(...)

Output:
- EffectiveIRGovernanceResolution
  - resolved_governance_profile
  - governance_surface_binding
  - merged_layers
  - validation

GovernanceSurfaceBinding provides semantic (non-enforcing) mappings to existing surfaces:
- authority_surface
- provider_surface
- memory_trace_surface
- delegation_surface

## EffectiveIR Integration

Effective IR dataclasses now include governance metadata fields:
- PersonaEffectiveIR.governance_metadata
- ClusterEffectiveIR.governance_metadata
- ChorusEffectiveIR.governance_metadata

Populated by EffectiveIRBuilder extraction of governance map blocks.

## Registry Extensions

Registry extension dataclasses now support governance metadata storage:
- PersonaMetadataExtension.governance
- ClusterMetadataExtension.governance
- ProviderMetadataExtension.governance

Registry merge execution policy remains deferred to X.5.7.
