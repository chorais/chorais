# ECOS-E-FC-006 Commission — Execution Memory and Persistence Boundary Architecture

DIRECTIVE ID:
ECOS-E-FC-006

Title:
Execution Memory and
Persistence Boundary
Architecture

Status:
COMMISSIONED

Classification:
Architecture Assessment
ADR Assessment
Architecture Rationalisation

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8C
ECOS-E:8D
ECOS-E:8E
ECOS-E:9
ECOS-E:10

Origin:
ECOS-E:8A
ECOS-E:8B
ECOS-E-FC-005
APS-MEM-001

Context

APS-MEM-001 established the authoritative programme position that:

Execution Memory

and

Provider Memory

are separate
architectural concerns
within a single
memory concept.


APS-MEM-001 further established:

Execution Memory
is private.

Provider Memory
is shareable.

Provider Memory
remains context-free.

The boundary between
the layers is a
first-class concern.


ECOS-E:8B and FC-005 are therefore considered resolved.

The remaining concern is no longer:

What memory is?


The remaining concern is:

What architecture
implements the adopted
memory model?

Primary Question
Given APS-MEM-001,
what architecture should
exist between:

Execution Memory

and

Provider Memory?

Commission Purpose

FC-006 shall convert:

Authority Positions


into:

Architectural Decisions.


The concern is authorised to:

Create ADRs

Revise ADRs

Supersede ADRs

Recommend ADR retirement


where supported by evidence.

Mandatory Inputs
Authority Position
APS-MEM-001


shall be treated as normative authority.

FC-006 shall not reopen:

AP-1
through
AP-10

Tranche Inputs
ECOS-E:8A

ECOS-E:8B

ECOS-E-FC-005


including:

Bridge Assessment

Boundary Assessment

Ownership Assessment

Duplication Assessment

Identity Assessment

Findings Inputs
F-8A-1

Payload Shape Divergence

Bridge Inventory

Namespace Findings

Execution Isolation Principle

Architectural Constraints

The following are authority-constrained and shall not be reconsidered.

C-1
Execution Memory
is private.

C-2
Provider Memory
is shareable.

C-3
Cross-execution
memory exchange

must occur through
provider-backed
surfaces.

C-4
Provider protocols
remain context-free.


ExecutionContext is not a Provider Memory concern.

C-5
Execution Memory
shall not become
a Memory Provider.

C-6
Execution Memory
may persist through
Provider Memory.

Assessment Area F6-1
Execution Memory Architecture

Determine whether the current runtime model should formally become:

ExecutionMemoryAdapter


Questions:

What is the canonical
Execution Memory contract?

What belongs inside it?

What must remain
outside it?


Assessment targets:

DefaultMemoryAdapter

InMemoryBackend

Stage Executor

ExecutionContext

PersonaRuntimeContext

Assessment Area F6-2
Provider Memory Architecture

Determine whether Provider Memory should formally become:

ProviderMemoryAdapter


Questions:

What is the canonical
Provider contract?

What is the provider
surface boundary?

What provider concerns
are valid?

What concerns are invalid?


Assessment targets:

MemoryBackend

SQLite

Redis

Qdrant

Registry

Assessment Area F6-3
Boundary Architecture

Determine the correct architecture for:

Promotion

Persistence

Restoration

Replay

Attribution

Identity Carriage


Questions:

Does a boundary layer
exist?

Should it exist?

Who owns it?

Where should it live?

Assessment Area F6-4
Execution Persistence

Determine whether:

PersistentExecutionMemory

Execution Snapshots

Execution Recovery

Execution Hibernation


should become first-class concepts.

Questions:

What survives restart?

What survives replay?

What survives hibernation?

How are identities carried?

Assessment Area F6-5
Registry Boundary

Determine the relationship between:

Execution Memory


and:

Provider Registry


Questions:

Which concerns participate
in registry negotiation?

Which concerns are
runtime-owned?

Should execution persistence
use registry selection?

ADR Deliverable

FC-006 shall produce:

ADR Candidate Package


containing:

ADR-006A
Memory Layer Separation

Purpose:

Formalise the separation
between Execution Memory
and Provider Memory.


Decision required:

Create

Reject

Revise

ADR-006B
Execution Memory Contract

Purpose:

Determine the canonical
ExecutionMemoryAdapter
architecture.


Decision required:

Create

Reject

Revise

ADR-006C
Provider Memory Contract

Purpose:

Determine the canonical
ProviderMemoryAdapter
architecture.


Decision required:

Create

Reject

Revise

ADR-006D
Memory Boundary Layer

Purpose:

Determine whether a
dedicated persistence/
promotion layer exists
between the families.


Decision required:

Create

Reject

Revise

ADR-006E
Identity Carriage Model

Purpose:

Determine how execution
identity enters persisted
memory records.


Decision required:

Create

Reject

Revise

Explicit Non-Scope

FC-006 shall not:

Repair F-8A-1

Repair payload divergence

Implement boundary changes

Modify protocols

Modify runtime wiring


Consumers:

ECOS-E:8E


FC-006 shall not:

Define sharing policy

Define namespace policy


Consumer:

ECOS-E:8C


FC-006 shall not:

Define retention

Define lifecycle

Define hibernation policy


Consumer:

ECOS-E:8D

Required Deliverables
Execution Memory
Architecture Report

Provider Memory
Architecture Report

Boundary Architecture
Report

Registry Boundary Report

Execution Persistence
Report

ADR Candidate Package

FC-006 Findings Report

Acceptance Matrix
Architecture
ID	RequirementARC-1	Execution architecture assessed
ARC-2	Provider architecture assessed
ARC-3	Boundary architecture assessed
ARC-4	Registry relationship assessed
ARC-5	Persistence architecture assessed
ADR
ID	RequirementADR-1	ADR-006A produced
ADR-2	ADR-006B produced
ADR-3	ADR-006C produced
ADR-4	ADR-006D produced
ADR-5	ADR-006E produced
Authority
ID	RequirementAUTH-1	APS-MEM-001 consumed
AUTH-2	Authority constraints honoured
AUTH-3	No authority position reopened
AUTH-4	ADR recommendations produced
AUTH-5	ADR disposition guidance produced
Success Criteria

FC-006 is successful when:

The architecture implied
by APS-MEM-001
is fully understood.


and:

The future relationship
between:

Execution Memory

Provider Memory

and

Boundary Persistence

is documented.


and:

ADR decisions are
ready for authority
ratification.

Closure Question
What architecture should
implement the adopted
Execution Memory /
Provider Memory
separation model?

Authority Intent
APS-MEM-001
established principles.

FC-006 shall establish
architecture.


The objective of FC-006 is not to repair the memory system.

The objective is to determine:

What architectural
contracts should exist,

what ownership
boundaries should exist,

what ADRs should exist,

and how future memory
work shall proceed.


The successful outcome of FC-006 shall be a ratification-ready ADR package and a complete architectural model for the Memory Boundary that will govern ECOS-E:8C, ECOS-E:8D, ECOS-E:8E and successor ecosystem work.
