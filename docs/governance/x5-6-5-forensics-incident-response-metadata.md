# X.5.6.5 Forensics and Incident Response Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Scope

X.5.6.5 introduces strongly typed forensics and incident-response governance metadata.
This tranche is metadata-only and does not change runtime behavior.

## Forensics Metadata Schema

Forensics metadata is represented by ForensicsProfile.

Fields:
- snapshot: SnapshotProfile
- chain_of_custody: ChainOfCustodyProfile
- trace_retention: TraceRetentionProfile
- audit_trail: AuditTrailProfile
- incident_response: IncidentResponseProfile

## Sub-Profiles

SnapshotProfile:
- required
- frequency
- conditions
- granularity: minimal | standard | full

ChainOfCustodyProfile:
- required
- integrity_level: none | basic | strict
- handoff_roles
- conditions

TraceRetentionProfile:
- duration
- minimum_level: none | partial | full
- conditions

AuditTrailProfile:
- completeness: none | partial | full
- required_events
- conditions

IncidentResponseProfile:
- severity: low | medium | high | critical
- response_time
- escalation_roles
- conditions

## Validation

Chord-load forensics validation:
- validate_chord_load_forensics_metadata(...)

Checks include:
- config-surface placement requirement
- posture compatibility declaration membership
- posture-specific forensics requirements

EffectiveIR forensics validation:
- validate_effective_ir_forensics_metadata(...)

Checks include:
- snapshot consistency
- chain-of-custody consistency
- trace retention consistency
- audit trail consistency
- incident response consistency

## EffectiveIR Forensics Resolution

Resolver:
- resolve_effective_ir_forensics_profile(...)

Merge order:
1. posture defaults
2. persona layer
3. cluster layer
4. workspace layer

Output:
- EffectiveIRForensicsResolution
  - resolved_forensics_profile
  - forensics_governance_binding
  - merged_layers
  - validation

ForensicsGovernanceBinding provides semantic (non-enforcing) surfaces for:
- snapshot
- chain-of-custody
- trace retention
- audit trail
- incident response

All surfaces are declarative-only in this tranche.

## EffectiveIR Carriage

Effective IR now carries additive forensics metadata fields:
- PersonaEffectiveIR.forensics_metadata
- ClusterEffectiveIR.forensics_metadata
- ChorusEffectiveIR.forensics_metadata

Populated by EffectiveIRBuilder extraction of forensics map blocks.

## Registry Extensions

Registry extension dataclasses now support forensics metadata storage:
- PersonaMetadataExtension.forensics
- ClusterMetadataExtension.forensics
- ProviderMetadataExtension.forensics

Registry merge execution policy remains deferred to X.5.7.

## Posture Requirements

Default posture (chorais@1.0.0):
- forensics metadata remains optional

Raise-aligned posture (raise-aligned@1.0):
- forensics profile required
- snapshot frequency required when snapshots are required
- handoff roles required when chain-of-custody is required
- retention duration required when minimum retention level is not none
- full audit completeness requires required events
- high/critical incident severity requires response_time and escalation_roles
