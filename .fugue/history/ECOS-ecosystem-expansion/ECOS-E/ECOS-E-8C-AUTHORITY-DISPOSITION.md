# ECOS-E:8C Authority Disposition

AUTHORITY DISPOSITION

Work Unit:
ECOS-E:8C

Title:
Memory Composition &
Sharing Model

Authority:
figurativelycthulhu

Date:
2026-11-06

Disposition:
CLOSED — SUCCESSFUL

---

## Determination

Authority determines that ECOS-E:8C has satisfied its commissioned mandate.

ECOS-E:8C was commissioned to determine:

Memory Ownership

Visibility

Sharing

Composition

Namespaces

Governance


within the ratified architecture established by:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111


Authority accepts the submitted findings and determines that the memory topology model is now sufficiently defined for successor lifecycle and implementation concerns.

Accordingly:

ECOS-E:8C

CLOSED — SUCCESSFUL

## Acceptance Matrix Review

Authority accepts completion of:

SPC-1
✓

SPC-2
✓

SPC-3
✓

SPC-4
✓

SPC-5
✓

SHR-1
✓

SHR-2
✓

SHR-3
✓

SHR-4
✓

SHR-5
✓

CMP-1
✓

CMP-2
✓

CMP-3
✓

CMP-4
✓

CMP-5
✓

GOV-1
✓

GOV-2
✓

GOV-3
✓

GOV-4
✓

GOV-5
✓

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

INV-8C-1
✓

INV-8C-2
✓

INV-8C-3
✓


as evidenced by the submitted deliverable package.

## Topology Determination

Authority adopts the E:8C topology determination.

Memory spaces are recognised as Provider Memory constructs.

Execution Memory remains outside the space hierarchy.

Authority therefore adopts:

Global Space (S-5)

↓

Shared Lane (S-4)

↓

Assembly Space (S-3)

↓

Scena Space (S-2)

↓

Persona Space (S-1)


with:

Execution Memory


remaining:

Private

Execution-Bound

Non-Hierarchical


and positioned outside the Provider Memory topology.

Authority explicitly accepts the hierarchy amendment and rejects restoration of Execution Memory as a hierarchy level.

## PF-MEM-002

Authority records:

Memory Spaces exist only
within Provider Memory.

Execution Memory
contains scopes,
not spaces.


This finding becomes a normative interpretation of:

ADR-0107

ADR-0108

ADR-0109


and shall be treated as programme guidance until superseded.

## Ownership Determination

Authority adopts:

Singular Ownership


as the ownership model.

Each memory space shall possess:

Exactly One Owner.


Authority further adopts:

Ownership
cannot be shared.

Ownership
cannot be transferred
at runtime.

Ownership
cannot be inherited.


while:

Access

Read

Write

Observe


may be granted by the owner.

Authority accepts the distinction:

Ownership

≠

Access


as an important governance boundary.

## Visibility Determination

Authority adopts:

Declared Visibility

Default Deny


as the visibility model.

Authority accepts the four visibility levels:

owner-private

granted

member-scoped

global-read


and further determines:

Reference

≠

Visibility


A memory space may be referenced without conferring access.

Ungoverned access remains prohibited.

## Sharing Determination

Authority adopts:

Explicit Sharing


as the platform target model.

Authority rejects:

Implicit Sharing


as a ratified platform model.

Implicit sharing is reclassified as:

Disclosed Co-tenancy


representing documented current behaviour rather than intended topology.

Authority further determines:

All sharing
shall be owner-declared.

All sharing
shall be grant-based.

All sharing
shall be governable.

## Composition Determination

Authority adopts:

Declared Composition


as the memory composition model.

Authority accepts:

One-Level Composition


and rejects:

Composition-of-Composition


pending future evidence.

Authority further determines:

Spaces contain records.

Spaces do not
contain spaces.


Composition therefore represents:

A declared view

over spaces

rather than

nested storage.

## Namespace Determination

Authority adopts the three-layer namespace model:

L-1
Substrate Partition

↓

L-2
Memory Space

↓

L-3
Execution Scope


with the governing principle:

Compose

Never Conflate.


Authority further adopts:

Namespace-Scoped Entry IDs


as the intended resolution direction for the P-B2 overwrite surface.

## Global Memory Determination

Authority adopts:

Global Memory

VALID


and:

Global Space (S-5)


as a recognised memory-space kind.

Authority rejects:

Ambient Globality


and determines that global memory exists only through explicit declaration and governance.

Authority accepts:

Declared

Attributed

Governed

Write-Restricted


as mandatory constraints upon S-5.

## Governance Determination

Authority adopts the governance model established by E:8C.

Specifically:

Read
Write
Share
Compose
Delegate
Observe


are recognised governance surfaces.

Authority further adopts:

Share

Compose

Delegate


as declaration-time actions.

Read

Write


remain operation-time actions.

Providers remain governance-neutral.

Governance remains a platform concern.

## ADR Impact Review

Authority accepts the E:8C ADR assessment.

Authority agrees:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111


require:

No Amendment


and are fully compatible with the E:8C topology model.

Authority further accepts E:8C's determination that the deferred ADR-0108 question regarding scope-store evolution has been discharged rather than reopened.

## ADR-0112 Determination

Authority accepts the recommendation for:

ADR-0112

Memory Space Topology


Authority determines:

ADR-0112


shall be created through the established candidate process.

Purpose:

Ratify

Ownership

Visibility

Sharing

Composition

Namespaces

Governance

Memory Space Taxonomy


as a single topology model.

The topology model shall remain a unified ADR and shall not be fragmented into multiple partial ADRs.

## Honest Findings Accepted

Authority accepts the reported observations that:

The topology model
is design,

not implementation.


and that:

L-2 Spaces

Grants

Composition Resolution

Space Observation


do not yet exist in code.

These are implementation concerns.

They do not block closure.

Authority further accepts that:

write_visibility

local|global


remains declared but storage-inert and shall be routed to implementation work for disposition.

## Successor Routing

ADR-0112

Receives:

Entire E:8C topology model.

ECOS-E:8D

Receives:

Space Taxonomy

Ownership Model

Visibility Model

Namespace Model

Global Space Model

Revocation Boundaries

Execution-Persistence
Constraints


as normative design inputs.

ECOS-E:8E

Receives:

Namespace Resolution

Grant Enforcement

Composition Resolution

Space Governance

write_visibility
Disposition

Boundary Translation
Constraints


as implementation inputs.

## Implementation Planning Determination

Authority determines:

Implementation planning
shall occur

after

ECOS-E:8D


Rationale:

Lifecycle

Retention

Recovery

Replay

Persistence Behaviour


remain unresolved.

Implementation planning conducted before E:8D would necessarily rely on assumptions.

Authority therefore directs that any implementation roadmap be produced only after:

E:8D
closure

and

ADR-0112 ratification.

## Final Disposition

ECOS-E:8C

Status:
CLOSED — SUCCESSFUL


and

PF-MEM-002

RECORDED


and

ADR-0112

AUTHORISED
FOR CANDIDATE
GENERATION


by authority determination.
