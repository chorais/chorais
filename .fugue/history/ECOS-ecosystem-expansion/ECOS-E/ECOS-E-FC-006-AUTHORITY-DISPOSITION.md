# FC-006 Authority Disposition

AUTHORITY DISPOSITION

Work Unit:
ECOS-E-FC-006

Title:
Execution Memory and
Persistence Boundary
Architecture

Authority:
figurativelycthulhu

Date:
2026-11-06

Disposition:
CLOSED — SUCCESSFUL

Determination

Authority determines that ECOS-E-FC-006 has satisfied its commissioned mandate.

FC-006 was commissioned to transform:

APS-MEM-001


from:

Authority Position


into:

Architectural Decisions.


Authority accepts the submitted findings and determines that FC-006 has successfully produced a ratification-ready architectural model.

The concern is therefore:

CLOSED — SUCCESSFUL

Acceptance Matrix Review

Authority accepts the completion of:

ARC-1
✓

ARC-2
✓

ARC-3
✓

ARC-4
✓

ARC-5
✓


and:

ADR-1
✓

ADR-2
✓

ADR-3
✓

ADR-4
✓

ADR-5
✓


and:

AUTH-1
✓

AUTH-2
✓

AUTH-3
✓

AUTH-4
✓

AUTH-5
✓


as evidenced by the FC-006 deliverable package.

Architectural Determination

Authority adopts the FC-006 architectural determination.

The programme shall henceforth recognise:

One Memory Concept

implemented as

Multiple Architectural
Layers.


Specifically:

Execution Memory

↓

Memory Boundary

↓

Provider Memory

Programme Finding
PF-MEM-001

Authority records:

The Memory Boundary
is a first-class
architectural surface.


The Memory Boundary is not merely implementation glue.

It is an architectural concern with its own responsibilities.

Those responsibilities include:

Promotion

Persistence

Restoration

Translation

Attribution

Identity Carriage


The Memory Boundary therefore joins:

Execution Memory

Provider Memory


as a recognised architectural surface within the memory model.

ADR Ratification Review

Authority has reviewed the ADR candidate package produced by FC-006.

Authority determines that the submitted candidates are evidence-backed, internally consistent, and aligned with:

APS-MEM-001


and therefore authorises ratification.

ADR-0107
Memory Layer Separation

Source:

CAND-0107


Disposition:

RATIFIED


Status becomes:

ADR-0107

ACTIVE


Authority adopts:

Execution Memory

Provider Memory

Memory Boundary


as distinct architectural concerns within a single memory concept.

ADR-0108
Execution Memory Contract

Source:

CAND-0108


Disposition:

RATIFIED


Status becomes:

ADR-0108

ACTIVE


Authority adopts:

ExecutionMemoryAdapter


as the canonical execution-memory contract.

Execution Memory remains:

Runtime-Owned

Governance-First

Execution-Bound

Private

ADR-0109
Provider Memory Contract

Source:

CAND-0109


Disposition:

RATIFIED


Status becomes:

ADR-0109

ACTIVE


Authority adopts:

ProviderMemoryAdapter


as the canonical provider-memory contract.

Provider Memory remains:

Context-Free

Registry-Managed

Persistence-Oriented

Shareable


Provider protocols shall not become execution-aware.

ADR-0110
Memory Boundary Layer

Source:

CAND-0110


Disposition:

RATIFIED


Status becomes:

ADR-0110

ACTIVE


Authority adopts:

Memory Boundary Layer


as a dedicated architectural concern.

The boundary owns:

Promotion

Persistence

Restoration

Translation

Replay Support

Attribution

Identity Carriage


Authority further determines:

Boundary concerns
shall not remain embedded
inside Provider Memory.


The ratified architectural target is:

Boundary-Owned

Execution-Aware In

Context-Free Out

ADR-0111
Identity Carriage Model

Source:

CAND-0111


Disposition:

RATIFIED


Status becomes:

ADR-0111

ACTIVE


Authority adopts:

Dual Identity Carriage


as the canonical identity model.

Specifically:

Execution-Unique Identity


and

Replay-Deterministic Identity


shall both be treated as first-class concepts.

Authority accepts:

MemoryEntry.metadata


as the sanctioned provider-side carriage surface.

Provider protocols remain unchanged.

Ratification Package Determination

Authority determines that:

ADR-0107

ADR-0108

ADR-0109

ADR-0110

ADR-0111


form a coherent architectural package and shall be treated as a single ratified memory-architecture set.

Authority further determines that:

ADR-0110

ADR-0111


are co-dependent architectural decisions and shall be inherited together by successor work.

Successor Routing
ECOS-E:8C

Inherits:

ADR-0107

ADR-0108

ADR-0109

ADR-0110

ADR-0111

PF-MEM-001


Sharing and composition work shall not reopen memory-layer separation.

ECOS-E:8D

Inherits:

Persistent Execution Memory

Identity Carriage

Boundary Persistence

Memory Boundary


as accepted architectural concepts.

ECOS-E:8E

Inherits:

F-8A-1

Payload Shape Divergence

Boundary-Owned Translation

Provider Context-Free Rule


The repair burden remains bounded.

Authority explicitly determines:

E:8E shall not repair
memory defects by making
providers execution-aware.

ADR Governance Determination

Authority determines:

The Memory Architecture
is now governed by:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111


Future concerns shall treat these ADRs as normative until superseded.

Closure Question
What architecture should
implement the adopted
Execution Memory /
Provider Memory
separation model?


Authority accepts the FC-006 answer:

Execution Memory

↓

Memory Boundary

↓

Provider Memory


with:

Execution Memory
(private)

Memory Boundary
(first-class)

Provider Memory
(shared)


as the ratified architectural model.

Final Disposition
ECOS-E-FC-006

Status:
CLOSED — SUCCESSFUL


and

ADR-0107
RATIFIED

ADR-0108
RATIFIED

ADR-0109
RATIFIED

ADR-0110
RATIFIED

ADR-0111
RATIFIED


and

PF-MEM-001

RECORDED


by authority determination.
