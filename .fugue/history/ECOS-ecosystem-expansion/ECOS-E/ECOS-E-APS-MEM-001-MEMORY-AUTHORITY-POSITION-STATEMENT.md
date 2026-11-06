# ECOS-E Memory Authority Position Statement

AUTHORITY POSITION STATEMENT

ID:
APS-MEM-001

Title:
Execution Memory and
Provider Memory Separation

Authority:
figurativelycthulhu

Status:
ADOPTED

Origin:
ECOS-E:8B
ECOS-E-FC-005

Disposition:
Authoritative Programme Position

Successor:
ECOS-E-FC-006

Context

ECOS-E:8B established:

Execution isolation
does not currently exist
within provider-backed memory.

Memory sharing is
implicit rather than explicit.

Provider memory
and execution memory
exhibit different behaviours,
ownership models,
and segmentation concerns.


FC-005 subsequently determined:

Execution Memory

and

Provider Memory

are not independent systems.


Instead:

They are two cooperating
layers of a single memory
concept.


However:

The bridge between them
is incomplete.

Ownership is discontinuous.

Identity carriage is absent.

Execution concerns have
crossed the persistence
boundary.


This position statement records the authority's adopted interpretation of those findings.

AP-1
Memory Layer Determination

Authority determines:

Chorais possesses:

One Memory Concept

implemented as

Two Architectural Layers.


Those layers are:

Execution Memory

and

Provider Memory.


FC-005 therefore answers:

One memory system?


with:

YES


and answers:

One implementation?


with:

NO

AP-2
Execution Memory Determination

Authority determines that:

Execution Memory
is a runtime concern.


Execution Memory includes:

ExecutionContext

PersonaRuntimeContext

DefaultMemoryAdapter

DefaultStageExecutor

InMemoryBackend

Memory Scopes


Execution Memory exists to provide:

Determinism

Isolation

Execution State

Governance

Runtime Working Memory


Execution Memory remains owned by the runtime subsystem.

AP-3
Provider Memory Determination

Authority determines that:

Provider Memory
is a persistence concern.


Provider Memory includes:

SQLite

Redis

Qdrant

MemoryBackend

Memory Registry


Provider Memory exists to provide:

Persistence

Retrieval

Namespaces

Sharing

Durability

Storage


Provider Memory remains owned by the memory-provider subsystem.

AP-4
Execution Isolation Principle

Authority adopts:

CM-1

Execution Isolation Principle

Rule
An execution shall not
directly access, attach to,
mount, consume, or mutate
the execution memory
of another execution.

Specifically Prohibited
Execution A
directly reading
Execution B memory.

Execution A
directly mutating
Execution B memory.

Execution A
mounting another
execution's runtime
memory surface.

Specifically Permitted
Execution A

↓

Persist

↓

Provider Memory

↓

Retrieve

↓

Execution B

Execution A

↓

Export

↓

Snapshot / File

↓

Import

↓

Execution B

Execution A

↓

Log

↓

Observation Surface

↓

Execution B


Execution Memory is therefore:

Private

Execution-Bound

Non-Shareable


by authority determination.

AP-5
Cross-Execution Exchange Principle

Authority determines:

Provider Memory

is the authorised
cross-execution
sharing surface.


Cross-execution exchange shall occur through:

Provider Memory

Namespaces

Persistence Surfaces

Declared Sharing Surfaces


and not through runtime memory structures.

AP-6
Execution Context Boundary

Authority determines:

ExecutionContext

is an Execution
Memory concern.


Provider Memory shall remain:

Context-Free.


The following are not Provider Memory concerns:

ExecutionContext

PersonaRuntimeContext

Execution Lifecycle

Runtime Handles


Provider Memory consumes:

MemoryEntry

Provider Configuration

Provider Namespaces


and no authority finding supports execution-aware providers.

AP-7
Boundary Layer Determination

Authority determines that FC-005 has identified a distinct boundary concern.

The following responsibilities belong to the boundary:

Promotion

Persistence

Restoration

Identity Carriage

Attribution

Execution ↔ Provider Translation


These concerns belong to neither:

Execution Memory


nor:

Provider Memory


directly.

The boundary is therefore recognised as an architectural surface in its own right.

AP-8
Controlled Duplication Determination

Authority modifies the historical anti-duplication posture.

The previous position:

Duplicate representations
are undesirable.


is not adopted unchanged for memory.

Authority instead adopts:

Controlled Duplication


for memory-layer interactions.

Controlled duplication is permitted when it preserves:

Determinism

Isolation

Replay

Recovery

Runtime Safety


Authority explicitly rejects:

Accidental Duplication

Shape Divergence

Unattributed Duplication


as desirable outcomes.

AP-9
Registry Boundary Determination

Authority determines:

Execution Memory

shall not be treated
as a normal Memory
Provider.


Execution Memory may:

Persist through
Provider Memory.


Execution Memory shall not:

Become a Memory Provider.

Participate in Provider
Negotiation.

Depend on Registry
Selection.


The runtime's ability to recover, hibernate, restore, or replay execution state is a governance and runtime concern.

It is not an interchangeable provider concern.

AP-10
Future Persistent Execution Memory

Authority recognises the possibility of:

PersistentExecutionMemory

Execution Snapshot Stores

Execution Recovery Stores

Execution Hibernation Stores


Such facilities, if adopted, remain:

Execution Memory


facilities.

They do not become Provider Memory merely because persistent storage is utilised.

FC-006 Determination

Authority determines that the outcome of ECOS-E:8B and FC-005 has revealed a new architectural concern.

Accordingly:

FC-006

Execution Memory and
Persistence Boundary
Architecture


is hereby reserved.

Purpose:

Formalise the
Execution Memory /
Provider Memory
separation model.

Determine the future
boundary architecture.

Determine whether a
Persistence Layer /
Promotion Layer
shall be introduced.

Determine ADR impacts.

Determine ownership,
identity carriage,
restoration, and
attribution responsibilities.

ADR Disposition Guidance

Authority determines:

No ADR changes are
authorised at this time.


Reason:

The architectural
principles are now
understood.

The implementation
architecture remains
under investigation.


FC-006 shall be permitted to:

Recommend ADR creation.

Recommend ADR revision.

Recommend ADR retirement.

Recommend ADR supersession.


following completion of its architectural assessment.

Successor Inheritance

ECOS-E:8C inherits:

Execution Memory
is private.

Provider Memory
is shareable.

Cross-execution exchange
must traverse a Provider
Memory surface.


ECOS-E:8D inherits:

Persistent Execution
Memory is a valid
architectural direction.

Execution persistence
remains distinct from
provider ownership.


ECOS-E:8E inherits:

Provider Memory
must remain
context-free.

Boundary responsibilities
belong at the boundary.

Repairs shall not make
providers execution-aware.

Authority Determination

Authority adopts the following programme position:

Execution Memory
and
Provider Memory

are separate
architectural concerns
within a single
memory concept.

Execution Memory
is private.

Provider Memory
is shareable.

The boundary between
them is architectural,
intentional,
and now first-class.

APS-MEM-001

ADOPTED


and

FC-006

RESERVED
FOR COMMISSIONING


as the successor architectural concern.

ECOS-E:8B and ECOS-E-FC-005 are considered and authorised to be updated to as follows

ECOS-E:8B
CLOSED — SUCCESSFUL

ECOS-E-FC-005
CLOSED — SUCCESSFUL
