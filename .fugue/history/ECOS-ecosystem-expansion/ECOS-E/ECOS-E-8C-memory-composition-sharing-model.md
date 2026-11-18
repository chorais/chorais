# ECOS-E:8C Commission

DIRECTIVE ID:
ECOS-E:8C

Title:
Memory Composition &
Sharing Model

Status:
COMMISSIONED

Classification:
Design Assessment
Topology Design
Memory Governance Design

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8D
ECOS-E:8E
ECOS-E:9
ECOS-E:10

Origin:
ECOS-E:8B
ECOS-E-FC-005
APS-MEM-001
ECOS-E-FC-006
ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
PF-MEM-001

---

## Context

The Memory Architecture is now ratified.

The following are no longer under investigation:

Execution Memory

Memory Boundary

Provider Memory

Identity Carriage

Layer Separation

Execution Isolation


These concerns are governed through:

ADR-0107
Memory Layer Separation

ADR-0108
Execution Memory Contract

ADR-0109
Provider Memory Contract

ADR-0110
Memory Boundary Layer

ADR-0111
Identity Carriage Model


and shall not be reopened by this concern.

## Authority Basis

ECOS-E:8C is governed by:

APS-MEM-001

and

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111


as normative authority.

## Primary Question

How shall memory
composition, ownership,
visibility and sharing
operate within the
ratified memory
architecture?

## Commission Purpose

Determine:

What memory spaces exist.

Who owns them.

Who may read them.

Who may write them.

How sharing is declared.

How composition occurs.

How memory visibility
is governed.


within the architectural framework already ratified.

## Architectural Constraints

The following are closed decisions and shall not be reconsidered.

C-1
Execution Memory
is private.


Cross-execution access remains prohibited.

C-2
Provider Memory
is the authorised
sharing surface.

C-3
Provider protocols
remain context-free.

C-4
The Memory Boundary
is a first-class
architectural surface.

C-5
Execution Memory
must not become
Provider Memory.

C-6
Identity carriage
is governed by
ADR-0111.

## Assessment Area C-1
Memory Space Taxonomy

Determine the valid memory-space types within the platform.

Candidate spaces include:

Execution Memory

Persona Memory

Scena Memory

Assembly Memory

Project Memory

Shared Memory

Global Memory


Assessment shall determine:

Which spaces exist.

Which do not.

Which are aliases.

Which are distinct.

## Assessment Area C-2
Ownership Model

Determine ownership rules for every memory-space type.

Questions:

Who owns a memory space?

Can ownership be shared?

Can ownership change?

Can ownership be delegated?

Can ownership be inherited?

## Assessment Area C-3
Visibility Model

Determine visibility rules.

Questions:

Who can see a memory space?

What is discoverable?

What is invisible?

Can a space be referenced
without being visible?

## Assessment Area C-4
Sharing Model

Determine the sharing model.

Questions:

How is sharing declared?

How is sharing granted?

How is sharing revoked?

Can sharing be implicit?

Must sharing be explicit?


Hypothesis under review:

Sharing should be explicit.


No authority position currently exists.

## Assessment Area C-5
Composition Model

Determine how memory spaces compose.

Questions:

Can memory spaces
contain other spaces?

Can a memory request
span multiple spaces?

Can composition be dynamic?

Can composition be hierarchical?

## Assessment Area C-6
Namespace Model

Determine the namespace model required to support sharing and composition.

Questions:

How are spaces named?

How are collisions avoided?

How are composed spaces
represented?

How is attribution preserved?

## Assessment Area C-7
Governance Surface Model

Determine governance surfaces for:

Read

Write

Share

Compose

Delegate

Observe


Questions:

Which actions require
explicit governance?

Which are implicit?

Which require declaration?

## Investigation
INV-8C-1
Explicit vs Implicit Sharing

Origin:

E:8B

P-B5


Observation:

Sharing currently occurs
implicitly through provider
surfaces.


Determine whether:

Implicit sharing

or

Explicit sharing


is the correct model.

Provide evidence.

INV-8C-2
Global Memory Viability

Determine whether:

Global Memory


is:

Valid

Useful

Governable


or whether it should be rejected.

INV-8C-3
Memory Space Hierarchy

Determine whether the platform should adopt a hierarchy such as:

Global

↓

Shared

↓

Assembly

↓

Scena

↓

Execution


or another structure.

Provide evidence and rationale.

## ADR Impact Assessment

ECOS-E:8C shall assess whether memory composition and sharing require:

No ADR change

ADR clarification

ADR extension

Additional ADR creation


with respect to:

ADR-0107

ADR-0108

ADR-0109

ADR-0110

ADR-0111


The concern shall not modify ADRs.

The concern may recommend:

New ADRs

ADR Amendments

ADR Successors


for authority review.

## Explicit Non-Scope

Not authorised:

Boundary implementation

Protocol repair

Bridge repair

Payload conversion

Provider changes


Consumer:

ECOS-E:8E


Not authorised:

Lifecycle policy

Retention policy

Hibernate policy

Recovery policy

Replay policy


Consumer:

ECOS-E:8D


Not authorised:

Memory architecture
reopening


Governed by:

ADR-0107..0111

## Required Deliverables
Memory Space Taxonomy Report

Ownership Model Report

Visibility Model Report

Sharing Model Assessment

Composition Model Assessment

Namespace Model Report

Governance Surface Report

ADR Impact Assessment

ECOS-E:8C Findings Report

## Acceptance Matrix
Spaces
ID	RequirementSPC-1	Memory spaces identified
SPC-2	Space taxonomy documented
SPC-3	Space hierarchy assessed
SPC-4	Space ownership assessed
SPC-5	Space visibility assessed
Sharing
ID	RequirementSHR-1	Sharing model assessed
SHR-2	Explicit sharing evaluated
SHR-3	Implicit sharing evaluated
SHR-4	Sharing governance assessed
SHR-5	Sharing recommendation produced
Composition
ID	RequirementCMP-1	Composition model assessed
CMP-2	Hierarchical composition assessed
CMP-3	Dynamic composition assessed
CMP-4	Namespace impact assessed
CMP-5	Composition recommendation produced
Governance
ID	RequirementGOV-1	Read governance assessed
GOV-2	Write governance assessed
GOV-3	Share governance assessed
GOV-4	Compose governance assessed
GOV-5	Ownership governance assessed
ADR Impact
ID	RequirementADR-1	Existing ADR impacts assessed
ADR-2	ADR amendment need assessed
ADR-3	New ADR need assessed
ADR-4	ADR recommendations produced
ADR-5	ADR guidance produced

## Exit Criteria

ECOS-E:8C is successful when:

The platform can explain:

What memory spaces exist.

Who owns them.

Who can see them.

Who can share them.

How they compose.

How they are governed.


and:

The sharing model
is understood.


and:

The composition model
is understood.


and:

Successor concerns
inherit a stable memory
topology model.


and:

Any required ADR impacts
have been identified and
formally recommended.

## Closure Question

Within the ratified
memory architecture,

how should memory
ownership, visibility,
sharing and composition
operate?

## Authority Intent

E:8B established
memory scope questions.

FC-005 established
memory boundaries.

FC-006 ratified
memory architecture.

E:8C shall establish
memory topology,
ownership, visibility,
sharing and composition.


The concern is a design tranche.

It shall consume the ratified architecture and determine the operating model that future lifecycle, persistence and implementation work will inherit.
