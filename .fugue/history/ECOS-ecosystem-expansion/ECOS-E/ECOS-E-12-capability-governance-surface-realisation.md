# ECOS-E:12 — Capability & Governance Surface Realisation (Commission)

Recorded verbatim from authority (figurativelycthulhu), 2026-11-06.

---

ECOS-E:12 Commission
DIRECTIVE ID:
ECOS-E:12

Title:
Capability & Governance Surface Realisation

Status:
COMMISSIONED

Classification:
Implementation

Authority:
figurativelycthulhu

Consumers:
Future GOV Programme
Future Provider Governance
Future Capability Governance

Predecessors:
ECOS-E:9
ECOS-E:10
ECOS-E:11

Origin:
ADR-0093
ADR-0114
ECOS-E:10
ECOS-E:11

Context

The Memory Programme has completed:

Architecture
✓

Topology
✓

Lifecycle
✓

Boundary Ownership
✓

Capability Governance
✓

Operational Evidence
✓

Evolution Governance
✓

Memory Core Realisation
✓


The platform now possesses implemented:

Boundary

Identity Carriage

Persistence

Recovery

Replay


and replay survivability is now demonstrable and testable through persisted state recovery.

However:

Capability Metadata

Capability Conditions

Continuity Metadata

Durability Metadata

Provider Metadata

Governance-Facing Metadata


remain only partially realised.

The Memory subsystem is now operable.

It is not yet fully governable.

Executive Intent

ECOS-E:12 SHALL NOT implement GOV.

ECOS-E:12 SHALL implement the surfaces required for future GOV ownership.

The tranche exists to ensure that:

Memory Providers

AI Providers

Future Engine Families

Future Plugin Engines


can expose sufficient structured information for:

Trust Evaluation

Admissibility Evaluation

Compliance Evaluation

Certification

Audit

Risk Assessment


without implementing those concerns.

Primary Question
What information must
provider families expose
to allow future Host-owned
governance systems to
evaluate them?

Authority Basis

Normative:

ADR-0093
Host owns authority

ADR-0110
Boundary

ADR-0111
Identity

ADR-0113
Lifecycle

ADR-0114
Capability Model

ECOS-E:10
Trust / Evidence / Evolution

ECOS-E:11
Memory Core


No ADR reopening authorised.

Strategic Objective

Transition Memory from:

Memory System


to:

Governable Memory System


and establish patterns that can later be applied to:

AI Providers

Execution Providers

Plugin Engines

Future ECOS Families

Scope
E12-1 Capability Projection Realisation

Implement runtime projection of:

Capability Declarations

Capability Classes

Capability Conditions

Capability Versions

Provider Capabilities


as structured machine-readable metadata.

E12-2 Capability Condition Realisation

Implement support for:

Configuration Conditions

Deployment Conditions

Reachability Conditions

Durability Conditions

Continuity Conditions


where applicable.

The implementation shall realise condition expression.

It shall not implement condition adjudication.

E12-3 Continuity Descriptor Realisation

Implement structured support for:

continuity_class

durability_conditions


and associated Memory records.

Realisation shall remain aligned with:

ADR-0114
Determination 6

E12-4 Provider Metadata Model

Implement machine-readable metadata describing:

Provider Identity

Provider Kind

Provider Version

Provider Capabilities

Provider Conditions

Provider Configuration Requirements

Provider Provenance


where applicable.

E12-5 Governance Surface Realisation

Implement governance-facing metadata surfaces for:

Memory Providers

Capability Projections

Boundary Records

Replay Records

Persistence Records


The output shall be consumable by future governance systems.

E12-6 Registry Projection Realisation

Implement projection surfaces supporting:

Capability Discovery

Capability Inspection

Capability Catalogue Views

Provider Inspection


without creating a second registry authority.

Must remain compliant with:

ADR-0093
Registry Ownership

E12-7 Future GOV Handoff Package

Create the first formal governance integration package.

Identify:

Required Metadata

Required Schemas

Required Evidence Inputs

Required Audit Inputs

Required Trust Inputs

Required Admissibility Inputs


for future GOV ownership.

Explicit Non-Scope

Not authorised:

Governance Engine

Trust Assignment

Verification Assignment

Maturity Assignment

Compliance Decisions

Certification Decisions

Admission Decisions

Provider Approval Logic


Not authorised:

New Authorities

New Layers

Registry Ownership Changes


Not authorised:

ADR Changes

ADR Extensions

ADR Supersessions


without separate authority direction.

Required Deliverables
Capability Projection Report

Capability Conditions Report

Continuity Descriptor Report

Provider Metadata Report

Governance Surface Report

Registry Projection Report

Future GOV Integration Report

ADR Impact Assessment

E:12 Findings Report

Required Implementation Outputs
Machine-readable Schemas

Expected outputs include:

CapabilityDescriptor

CapabilityCondition

ContinuityDescriptor

DurabilityDescriptor

ProviderDescriptor

ProviderCapabilities

ProviderConditions

GovernanceMetadata


or equivalent implementation forms.

Runtime Surfaces

Expected outputs include:

Inspection APIs

Projection APIs

Discovery APIs

Metadata APIs


where appropriate.

Acceptance Matrix
Capability Projection
CP-1
Capability projection implemented

CP-2
Capability metadata structured

CP-3
Capability version metadata exposed

CP-4
Projection tests pass

CP-5
Projection documented

Capability Conditions
CC-1
Condition model implemented

CC-2
Condition metadata exposed

CC-3
Durability conditions supported

CC-4
Condition tests pass

CC-5
Condition documentation produced

Continuity
CT-1
Continuity descriptors implemented

CT-2
Durability descriptors implemented

CT-3
Replay-related continuity represented

CT-4
Continuity tests pass

CT-5
Continuity documentation produced

Provider Metadata
PM-1
Provider descriptors implemented

PM-2
Provider metadata surfaced

PM-3
Provider provenance supported

PM-4
Metadata tests pass

PM-5
Provider report produced

Governance Surfaces
GS-1
Governance metadata implemented

GS-2
Governance metadata exposed

GS-3
Inspection surfaces implemented

GS-4
Inspection tests pass

GS-5
Governance surface report produced

GOV Integration
GI-1
Future GOV inputs identified

GI-2
Schema requirements identified

GI-3
Evidence requirements identified

GI-4
Audit requirements identified

GI-5
Formal GOV handoff package produced

Testing Requirements

All implemented metadata must be:

Structured

Testable

Inspectable

Serializable

Recoverable


through automated tests.

Tests must demonstrate:

Capability Projection

Condition Projection

Metadata Persistence

Metadata Recovery

Metadata Inspection

Expected Outcome Matrix
Before E:12
Capabilities
Declared

Conditions
Partial

Continuity Metadata
Minimal

Provider Metadata
Minimal

Governance Metadata
Minimal

After E:12
Capabilities
Inspectable

Conditions
Inspectable

Continuity Metadata
Structured

Provider Metadata
Structured

Governance Metadata
Structured

Future GOV Inputs
Defined

Future GOV Inputs

The tranche shall provide recommendations concerning:

Capability Trust

Capability Verification

Capability Maturity

Capability Compliance

Capability Admissibility

Provider Certification

Provider Governance


as future programme concerns.

The tranche shall not implement any of them.

Exit Criteria

ECOS-E:12 is successful when:

Memory Providers
can expose sufficient
structured metadata
for future governance
systems to evaluate them.


and:

Capability metadata

Condition metadata

Continuity metadata

Provider metadata

Governance metadata


are:

Implemented

Tested

Inspectable

Recoverable


and when a future GOV programme can identify the required governance inputs without requiring further Memory-architecture discovery.

Closure Question
What information must
provider families expose
to allow future Host-owned
governance systems to
evaluate them without
embedding governance
logic into provider
implementations?

Authority Intent
E:9 defined
capabilities.

E:10 defined
trust concepts.

E:11 realised
the memory core.

E:12 shall make
memory providers
governable.


The output of ECOS-E:12 is not governance.

It is the governance-facing surface upon which future governance programmes may operate.
