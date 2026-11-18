# ECOS-E:8E Commission

> Recorded verbatim from the Authority (figurativelycthulhu), 2026-11-06.
> Recorded by programme execution on commission receipt; no edits.

---

DIRECTIVE ID:
ECOS-E:8E

Title:
Memory Boundary Realisation
and Lifecycle Implementation

Status:
COMMISSIONED

Classification:
Implementation Tranche
Architecture Realisation
Boundary Repair
Protocol Alignment

Authority:
figurativelycthulhu

Consumers:
ECOS-E:9
ECOS-E:10
Post-E:8E Implementation Programme

Origin:
APS-MEM-001
PF-MEM-001
PF-MEM-002
PF-MEM-003
PF-MEM-004

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113

ECOS-E:8A
ECOS-E:8B
ECOS-E-FC-005
ECOS-E-FC-006
ECOS-E:8C
ECOS-E:8D

Context

The memory programme has now completed:

Architecture
✓

Topology
✓

Lifecycle
✓


The following concerns are no longer under investigation:

Memory Layer Separation

Execution Memory Contract

Provider Memory Contract

Memory Boundary

Identity Carriage

Memory Topology

Memory Lifecycle


and are governed by:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113


E:8E is therefore the first tranche authorised to perform implementation assessment and repair planning against a fully-ratified memory model.

Authority Basis

ECOS-E:8E SHALL treat the following as normative authority:

APS-MEM-001

PF-MEM-001
PF-MEM-002
PF-MEM-003
PF-MEM-004

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113


These decisions SHALL NOT be reopened.

Primary Question
How should the
ratified memory model
be realised in code
while repairing the
known boundary defects?

Commission Purpose

Implementationally assess and plan the realisation of:

Memory Boundary

Identity Carriage

Execution Persistence

Replay Enablement

Deletion Semantics

Lifecycle Enforcement

Namespace Resolution


while resolving known defects and architectural debt.

Architectural Constraints

The following are closed decisions.

C-1
Execution Memory
is private.

C-2
Provider Memory
is shareable.

C-3
The Memory Boundary
is a first-class
architectural surface.

C-4
Provider protocols
remain context-free.

C-5
Lifecycle semantics
remain Boundary-owned.

C-6
Lifecycle mechanics
remain Provider-owned.

C-7
Execution Memory
persists through
Provider Memory.

C-8
Providers shall not
become execution-aware.

Implementation Area E8E-1
Memory Boundary Realisation

Determine the implementation architecture required to realise:

ADR-0110

Memory Boundary Layer


Required responsibilities:

Promotion

Persistence

Restoration

Translation

Replay Support

Identity Carriage

Attribution


Questions:

Where does the boundary live?

How is it invoked?

What interfaces are required?

What migration path exists?

Implementation Area E8E-2
F-8A-1 Repair

Repair strategy assessment for:

F-8A-1


Questions:

How should the
persistent_queue path
interact with the
Memory Boundary?

How should execution
identity enter persisted
records?

How is promotion performed?


Constraint:

Repair must occur through
the boundary.

Providers remain
context-free.

Implementation Area E8E-3
Payload Shape Repair

Assessment of:

Payload Shape Divergence


Questions:

What canonical record
shape exists?

Where should translation
occur?

How are legacy payloads
handled?


Constraint:

Translation belongs
to the Boundary.

Implementation Area E8E-4
Identity Carriage Population

Origin:

ADR-0111

ADR-0113

Replay-Survivable
implementation gap


Determine implementation changes required so that:

Execution-Unique Identity

Replay-Deterministic Identity


are carried into persisted records.

Questions:

Where is carriage added?

Who validates it?

How is backward
compatibility handled?


Success criterion:

Replay-Survivable
becomes possible.

Implementation Area E8E-5
Execution Persistence Facility

Realisation assessment for:

PersistentExecutionMemory

Execution Snapshots

Execution Recovery

Execution Hibernation

Execution Restoration


Questions:

What is persisted?

Where is it persisted?

How is it restored?

How are namespaces derived?

How is governance re-applied?


Constraint:

Execution Persistence
remains an Execution
Memory facility.

Implementation Area E8E-6
Deletion Capability Strategy

Origin:

PF-MEM-004


Determine how deletion becomes a coherent platform capability.

Questions:

Should delete become
a first-class provider
capability?

Is protocol evolution
required?

How are Redis and
Qdrant aligned?

How is SQLite divergence
resolved?

How is deletion-fact
provenance recorded?


Constraint:

Deletion semantics
remain Boundary-owned.

Implementation Area E8E-7
Retention Enforcement

Determine realisation of:

Retention Hint

Retention Evaluation

Expiry Policy

Archive Routing


Questions:

How are owner policies
evaluated?

How are lifecycle
transitions triggered?

How is retention_hint
realised?

Implementation Area E8E-8
Namespace & Composition Enforcement

Determine implementation strategy for:

L-1

L-2

L-3

Space Composition

Grant Resolution


Questions:

How are spaces resolved?

How are grants evaluated?

How are composed views
materialised?

How are namespace-scoped
entry identifiers enforced?

Required Repair Findings

E:8E SHALL produce formal implementation dispositions for:

F-8A-1

Payload Shape Divergence

Deletion Capability Gap

Replay-Survivable Gap

Persistent Queue Stub

ADR Impact Assessment

E:8E SHALL assess whether implementation realities require:

No ADR Action

ADR Clarification

ADR Extension

ADR Supersession


for:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113


Implementation convenience alone is not sufficient justification for ADR modification.

Explicit Non-Scope

Not authorised:

Reopen Architecture

Reopen Topology

Reopen Lifecycle


Not authorised:

Change APS-MEM-001

Reverse FC-006 findings

Invalidate PF-MEM findings


Not authorised:

Provider execution-awareness


under any form.

Required Deliverables
Memory Boundary
Implementation Report

F-8A-1 Repair Report

Payload Shape
Alignment Report

Identity Carriage
Implementation Report

Execution Persistence
Implementation Report

Deletion Capability
Strategy Report

Retention Enforcement
Report

Namespace Enforcement
Report

ADR Impact Assessment

ECOS-E:8E Findings Report

Memory Implementation
Roadmap

Acceptance Matrix
Boundary
ID	RequirementBND-1	Boundary implementation assessed
BND-2	Boundary responsibilities mapped
BND-3	Translation ownership defined
BND-4	Restoration ownership defined
BND-5	Promotion ownership defined
Repair
ID	RequirementREP-1	F-8A-1 repair determined
REP-2	Payload divergence repair determined
REP-3	Replay-survivable gap assessed
REP-4	Persistent queue disposition determined
REP-5	Repair strategy produced
Persistence
ID	RequirementPER-1	Execution persistence assessed
PER-2	Snapshot model assessed
PER-3	Recovery path assessed
PER-4	Identity carriage path assessed
PER-5	Persistence strategy produced
Lifecycle
ID	RequirementLIF-1	Deletion strategy assessed
LIF-2	Retention enforcement assessed
LIF-3	Expiry mechanics assessed
LIF-4	Provenance strategy assessed
LIF-5	Lifecycle implementation strategy produced
Roadmap
ID	RequirementRMP-1	Implementation phases defined
RMP-2	Dependency graph defined
RMP-3	ADR alignment verified
RMP-4	Migration plan produced
RMP-5	Executable implementation roadmap delivered
Success Criteria

ECOS-E:8E is successful when the programme can answer:

How the Memory Boundary
will be implemented.

How F-8A-1 will be repaired.

How identity carriage
will be populated.

How replay becomes
Replay-Survivable.

How execution persistence
is realised.

How deletion becomes
a coherent capability.

How lifecycle semantics
become operational.


and:

The programme possesses
a phased implementation
roadmap aligned to the
ratified ADR set.

Closure Question
How should the
ratified memory
architecture,
topology and lifecycle
model be realised in code?

Authority Intent
FC-006 established
architecture.

E:8C established
topology.

E:8D established
lifecycle.

E:8E shall establish
implementation.


This tranche is not a design concern.

It is a boundary realisation, repair planning and implementation architecture concern whose outputs shall directly inform implementation planning and execution.
