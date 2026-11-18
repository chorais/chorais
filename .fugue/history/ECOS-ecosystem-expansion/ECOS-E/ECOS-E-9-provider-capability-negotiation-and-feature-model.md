# ECOS-E:9 Commission

DIRECTIVE ID:
ECOS-E:9

Title:
Provider Capability
Negotiation & Feature Model

Status:
COMMISSIONED

Classification:
Capability Architecture
Provider Negotiation
Contract Evolution Assessment

Authority:
figurativelycthulhu

Consumers:
ECOS-E:10
Implementation Tranches
Provider Evolution Work

Origin:
APS-MEM-001

PF-MEM-001
PF-MEM-002
PF-MEM-003
PF-MEM-004
PF-MEM-005

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113

ECOS-E:8A
ECOS-E:8B
FC-005
FC-006
ECOS-E:8C
ECOS-E:8D
ECOS-E:8E
ECOS-E:8EA

## Context

The Memory Programme has completed:

Architecture
✓

Topology
✓

Lifecycle
✓

Boundary Ownership
✓

Implementation Planning
✓


The remaining questions are no longer memory-model questions.

They are provider capability questions.

Architecture, topology, lifecycle and boundary decisions are governed by:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113


and shall not be reopened.

## Primary Question
How should providers
advertise, negotiate,
and satisfy memory
capabilities while
remaining context-free?

## Commission Purpose

Determine:

Which capabilities exist.

Which capabilities
are mandatory.

Which capabilities
are optional.

How capabilities
are declared.

How capabilities
are negotiated.

How capability
requirements influence
provider selection.


without modifying memory semantics.

## Authority Basis

ECOS-E:9 shall treat the following as normative:

ADR-0109
Provider Memory Contract

ADR-0110
Memory Boundary Layer

ADR-0113
Lifecycle Model


In particular:

Providers remain
context-free.

Providers execute
mechanics.

The Boundary owns
semantics.

## Capability Model Constraints
C-1
Capabilities

≠

Semantics


Capability support shall not redefine lifecycle meaning.

C-2
Capability negotiation
shall not make providers
execution-aware.

C-3
Provider capability
growth shall remain
ADR-0109 compliant.

C-4
Capability absence
must be expressible.


Providers may legitimately not support some features.

## Assessment Area E9-1
Capability Taxonomy

Identify the complete provider capability set.

Candidate capabilities include:

supports_delete

supports_archive

supports_ttl

supports_namespace

supports_identity_carriage

supports_replay_survivable

supports_continuity_class

supports_retention_metadata

supports_provenance

supports_vector_search


Assessment shall determine:

Valid capabilities

Invalid capabilities

Aliased capabilities

Missing capabilities

## Assessment Area E9-2
Capability Declaration Model

Determine:

How providers
declare capabilities.


Questions:

Registry metadata?

Protocol method?

Capability object?

Provider declaration?

## Assessment Area E9-3
Negotiation Model

Determine:

How consumers
request capabilities.


Questions:

Required?

Preferred?

Optional?

Fallback?

## Assessment Area E9-4
Provider Selection

Determine how:

Capabilities


influence:

Admission

Selection

Resolution

Fallback

## Assessment Area E9-5
Delete Capability Assessment

Origin:

PF-MEM-004


Questions:

Should delete become
a provider capability?

Should delete become
a protocol operation?

Can delete be optional?

Is supports_delete
required?


The concern shall determine capability requirements but shall not implement protocol changes.

## Assessment Area E9-6
Continuity Capability Assessment

Origin:

ADR-0113

Continuity Classes


Questions:

How does a provider
declare continuity?

How are durability
conditions expressed?

How are deployment-
dependent capabilities
represented?

## Assessment Area E9-7
Capability Versioning

Determine:

Capability evolution

Backward compatibility

Negotiation stability

Migration behaviour

## Capability Negotiation Matrix

The tranche shall evaluate every recognised provider against every recognised capability and produce a definitive matrix.

Initial assessment matrix:

Capability	SQLite	Redis	Qdrant	InMemory	FaissPersistence	Assess	Assess	Assess	Assess	Assess
Restart Survivable	Assess	Assess	Assess	Assess	Assess
Replay Survivable	Assess	Assess	Assess	Assess	Assess
Vector Search	Assess	Assess	Assess	Assess	Assess
Provenance Storage	Assess	Assess	Assess	Assess	Assess
Namespace Isolation	Assess	Assess	Assess	Assess	Assess
Delete Capability	Assess	Assess	Assess	Assess	Assess
Archive Capability	Assess	Assess	Assess	Assess	Assess
TTL Capability	Assess	Assess	Assess	Assess	Assess
Retention Metadata	Assess	Assess	Assess	Assess	Assess

The final report shall replace every "Assess" entry with:

Supported

Partially Supported

Not Supported

Conditional

Unknown


with supporting evidence.

## Investigation
INV-9-1
Delete Capability

Determine whether:

supports_delete


is:

Mandatory

Optional

Conditional

Rejected

## INV-9-2
Capability Advertisement

Determine whether:

capabilities()


remains sufficient or requires evolution.

## INV-9-3
Capability Negotiation Lifecycle

Determine:

Discover

Match

Resolve

Fallback

Reject


behaviour.

## INV-9-4
Continuity Negotiation

Determine how:

Execution-Only

Restart-Survivable

Deployment-Survivable

Replay-Survivable

Permanent


become negotiable capability facts.

## ADR Impact Assessment

E:9 shall assess whether capability negotiation requires:

No ADR Action

ADR Clarification

ADR Extension

New ADR


for:

ADR-0109

ADR-0110

ADR-0113


Capability convenience alone is not sufficient justification for contract expansion.

## Explicit Non-Scope

Not authorised:

Memory architecture
changes


Not authorised:

Topology changes


Not authorised:

Lifecycle changes


Not authorised:

Boundary redesign


Not authorised:

Protocol implementation


This tranche determines capability architecture and negotiation, not implementation.

## Required Deliverables
Capability Taxonomy Report

Capability Declaration Report

Capability Negotiation Report

Provider Selection Report

Delete Capability Assessment

Continuity Capability Assessment

Capability Versioning Report

Capability Negotiation Matrix

ADR Impact Assessment

ECOS-E:9 Findings Report

## Acceptance Matrix
Capability Architecture
ID	RequirementCAP-1	Capability taxonomy determined
CAP-2	Capability classes determined
CAP-3	Declaration model determined
CAP-4	Negotiation model determined
CAP-5	Selection model determined
Provider Analysis
ID	RequirementPRV-1	SQLite assessed
PRV-2	Redis assessed
PRV-3	Qdrant assessed
PRV-4	InMemory assessed
PRV-5	Faiss assessed
Negotiation
ID	RequirementNEG-1	Capability discovery assessed
NEG-2	Capability matching assessed
NEG-3	Capability fallback assessed
NEG-4	Continuity negotiation assessed
NEG-5	Negotiation recommendations produced
Delete Capability
ID	RequirementDEL-1	Delete capability assessed
DEL-2	supports_delete assessed
DEL-3	Protocol impact assessed
DEL-4	Provider impact assessed
DEL-5	Recommendation produced
ADR Impact
ID	RequirementADR-1	Existing ADR impacts assessed
ADR-2	Amendment need assessed
ADR-3	New ADR need assessed
ADR-4	ADR recommendations produced
ADR-5	ADR guidance produced

## Exit Criteria

ECOS-E:9 is successful when the programme can answer:

What capabilities
providers possess.

How capabilities
are declared.

How capabilities
are negotiated.

How providers are
selected.

Whether delete is
a capability.

Whether delete belongs
in the provider contract.


and:

The programme possesses
a definitive capability
negotiation architecture.

## Closure Question
How should provider
capabilities be defined,
advertised, negotiated
and selected while
preserving provider
context-freedom?

## Authority Intent
8A established providers.

FC-006 established
architecture.

8C established topology.

8D established lifecycle.

8EA validated ownership.

E:9 shall establish
capability negotiation.


This concern begins the transition from memory architecture into provider capability governance and future provider evolution.
