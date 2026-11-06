# ECOS-E-FC-005 Authority Closure Statement

AUTHORITY CLOSURE STATEMENT

Concern:
ECOS-E-FC-005

Title:
Execution Memory Boundary Assessment

Authority:
figurativelycthulhu

Date:
2026-11-05

Disposition:
CLOSED — SUCCESSFUL

Authority Basis

This closure is effected by the authority position statement:

APS-MEM-001
Execution Memory and
Provider Memory Separation
ADOPTED


which records the authority determination, verbatim:

"ECOS-E:8B and ECOS-E-FC-005 are considered and authorised to be updated to as follows

ECOS-E-FC-005
CLOSED — SUCCESSFUL"


No determination within this statement originates outside APS-MEM-001.

Determination

Authority determines, per APS-MEM-001, that FC-005 has satisfied its commissioned mandate.

The assessment's central determination is adopted as authoritative programme position:

AP-1 (verbatim adoption):

"Chorais possesses:

One Memory Concept

implemented as

Two Architectural Layers.

Those layers are:

Execution Memory

and

Provider Memory."


FC-005 therefore answers the closure question:

One memory system? — YES

One implementation? — NO

Recorded Deliverables (accepted as closure evidence)

Commission record:
ECOS-E-FC-005-execution-memory-boundary-assessment.md

Execution Memory Report:
ECOS-E-FC-005-EXECUTION-MEMORY-REPORT.md

Provider Memory Report:
ECOS-E-FC-005-PROVIDER-MEMORY-REPORT.md

Memory Boundary Report (+ Addendum A1
location disposition and import-topology
verification):
ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT.md
ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT-ADDENDUM-A1-LOCATION-DISPOSITION.md

Memory Ownership Report:
ECOS-E-FC-005-MEMORY-OWNERSHIP-REPORT.md

Bridge Assessment Report:
ECOS-E-FC-005-BRIDGE-ASSESSMENT-REPORT.md

Duplication Assessment Report:
ECOS-E-FC-005-DUPLICATION-ASSESSMENT-REPORT.md

Findings Report:
ECOS-E-FC-005-FINDINGS-REPORT.md


The acceptance matrix (MEM/BR/SEP/DEL) is satisfied in the recorded reports; no re-work is required for closure.

Key recorded findings adopted by the authority position

The bridge between the two layers is incomplete:
the writeback→provider hop is blocked by two
defects — the F-8A-1 positional-context TypeError
plus payload-shape divergence
(`dict` ≠ `MemoryEntry`, verified by direct
execution against SQLiteMemoryBackend).

No execution identity reaches provider memory
(INV-005-1); `MemoryEntry.metadata` is the
ready carrier.

Duplication between the layers is justified as
controlled for determinism/isolation, conditional
for replay.

The two families are import-isolated at package
level (runtime/ = execution memory; memory/ =
providers + protocol); the bridge should live on
the boundary, not inside either package (A1).

These findings were adopted and elevated by the authority within APS-MEM-001 (AP-2…AP-10). The elevation, not this statement, is the authority act.

Authority Adoptions Recorded (per APS-MEM-001)

AP-2/AP-3 — Execution Memory is a runtime
concern owned by the runtime subsystem;
Provider Memory is a persistence concern owned
by the memory-provider subsystem.

AP-4 — CM-1 Execution Isolation Principle
adopted: an execution shall not directly
access, attach to, mount, consume, or mutate
another execution's memory; exchange is
permitted only via Persist→Provider
Memory→Retrieve, Export→Snapshot→Import, and
Log→Observation.

AP-5 — Provider Memory is the authorised
cross-execution sharing surface.

AP-6 — Provider Memory shall remain
context-free; ExecutionContext and
PersonaRuntimeContext are not Provider Memory
concerns; no authority finding supports
execution-aware providers.

AP-7 — The boundary layer is recognised as an
architectural surface in its own right
(promotion, persistence, restoration, identity
carriage, attribution, translation).

AP-8 — Controlled duplication is adopted for
memory-layer interactions; accidental
duplication, shape divergence, and unattributed
duplication are rejected.

AP-9 — Execution Memory shall not become a
Memory Provider, participate in Provider
Negotiation, or depend on Registry Selection.

AP-10 — Future PersistentExecutionMemory
facilities remain Execution Memory facilities.

Successor

Per APS-MEM-001, the successor architectural concern is:

FC-006
Execution Memory and
Persistence Boundary Architecture

Status:
RESERVED FOR COMMISSIONING


FC-006 is permitted to recommend ADR creation, revision, retirement, or supersession following its architectural assessment. No ADR changes are authorised at this time.

Explicit Non-Determinations Carried Forward

Per APS-MEM-001 and the FC-005 commission's non-scope:

Memory Composition Models — ECOS-E:8C

Retention / Hibernate / Reclamation /
Lifecycle Policy — ECOS-E:8D

Operational Repair / Protocol Changes /
Implementation Changes — ECOS-E:8E

The two bridge defects (F-8A-1 TypeError and
payload-shape divergence) remain RECORDED,
NOT REPAIRED; consumer ECOS-E:8E, now bounded
by AP-6 (repairs shall not make providers
execution-aware) and AP-7 (boundary
responsibilities belong at the boundary).

Closure Question

Does Chorais possess: One Memory System or Two Cooperating Memory Systems? What architectural relationship should exist between them?

ANSWERED (per APS-MEM-001, AP-1)

One Memory Concept, Two Architectural Layers —
Execution Memory (private, runtime-owned) and
Provider Memory (shareable, persistence-owned),
separated by a first-class intentional boundary.

Disposition
ECOS-E-FC-005

Status:
CLOSED — SUCCESSFUL
