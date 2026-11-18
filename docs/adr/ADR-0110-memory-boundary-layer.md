ADR-0110
Memory Boundary Layer (Promotion / Persistence / Restoration)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: ADR-0107, ADR-0108, ADR-0109
 Blocks: None (co-dependent with ADR-0111 — the pair is ratified and inherited together)
 Source Candidate: .fugue/work/adr-candidates/CAND-0110-memory-boundary-layer.md
 Ratification: FC-006 Authority Disposition (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-7, AP-8, AP-9, AP-10)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-BOUNDARY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-REGISTRY-BOUNDARY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-EXECUTION-PERSISTENCE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-BRIDGE-ASSESSMENT-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT-ADDENDUM-A1-LOCATION-DISPOSITION.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-DUPLICATION-ASSESSMENT-REPORT.md`
    - Code evidence: `chorais/memory/runtime.py` (bridge functions L76/L122; persistent stub L141–147)
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority disposition recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-AUTHORITY-DISPOSITION.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0110.

Authority adoption (disposition, verbatim intent): the Memory Boundary
Layer is adopted as a dedicated architectural concern owning Promotion,
Persistence, Restoration, Translation, Replay Support, Attribution, and
Identity Carriage. "Boundary concerns shall not remain embedded inside
Provider Memory." The ratified architectural target is: Boundary-Owned,
Execution-Aware In, Context-Free Out. ADR-0110 and ADR-0111 are
co-dependent architectural decisions and shall be inherited together by
successor work.

## Context

The execution memory layer and the provider memory layer are separate
architectural concerns, and the boundary between them is adopted as a
first-class architectural surface whose responsibilities — promotion,
persistence, restoration, identity carriage, attribution, and
execution↔provider translation — belong to neither layer directly.

Today the boundary exists only as a partial, unowned attempt: a pair of
bridge functions embedded in the provider package that receive execution
contexts, duplicate entries into the execution buffer, and attempt
provider writes that fail (a positional-context protocol mismatch plus a
payload-shape divergence: plain dicts versus `MemoryEntry` records); a
persistent-mode queue that is appended to and never drained; a retrieval
merge that returns combined views without committing provider state into
execution state; and no connection at all from the governed scope store
to any provider. No component owns promotion, attribution, or the
lifecycle bridging the layers. Package-level import topology confirms the
bridge lives on the wrong side of its own boundary.

## Problem Statement

The adopted memory model requires a lawful, owned connection between a
private execution layer and a shared persistence layer, but no such
connection exists as an owned architectural surface: exchange is ambient
side-effect code in the wrong package, promotion and restoration are
unowned, persisted records are unattributed, and the two layers'
representations of the same logical record are shape-divergent.

## Decision Drivers

1. The boundary's responsibilities are adopted as belonging to neither
   family directly — the boundary is an architectural surface in its own
   right.
2. Cross-execution exchange must occur through provider-backed surfaces;
   execution memory may persist through provider memory; both require a
   mediator.
3. Controlled duplication between the layers is adopted — permitted when
   it preserves determinism, isolation, replay, and recovery — which
   requires an agreed translation and attribution, i.e. an owner.
4. Providers must remain context-free: any execution context crossing the
   boundary must be absorbed on the execution side and reduced to
   context-free provider calls.
5. Known repair scope (protocol mismatch, payload divergence, stubbed
   queue) must land *somewhere*; the boundary defines where repairs belong
   and what shape they must produce.

## Options Considered

1. **Create a dedicated Memory Boundary layer** — an owned module
   responsible for promotion, persistence, restoration, replay support,
   attribution, identity carriage, and translation; execution-aware on
   the execution side, context-free on the provider side.
2. **Keep the boundary as distributed bridge code inside the provider
   package** (status quo, made to work).
3. **Push the boundary into the execution memory family** — the adapter
   gains provider-writing duties.

## Decision

**Adopt Option 1.** Create the **Memory Boundary** as a distinct,
separately-owned architectural layer.

- **Owned responsibilities:** promotion (execution → provider transfer);
  persistence (durable transfer path, replacing the stubbed queue);
  restoration (provider → execution re-entry, currently transient-only);
  replay support (deterministic reconstruction from attributed records);
  attribution (producer identity attached to persisted records); identity
  carriage (execution-unique and replay-deterministic identities into
  record metadata); translation (agreed mapping between purpose-shaped
  representations — the resolution of the recorded shape divergence).
- **Direction of knowledge:** the boundary absorbs execution context on
  the execution side and emits only context-free provider calls
  (`MemoryEntry` + configuration) on the provider side. Providers never
  become execution-aware.
- **Home:** a dedicated boundary module importing both families' public
  surfaces, preserving the established one-way dependency direction
  (runtime → memory). Exact package placement is a ratification detail;
  the architectural requirement is that the boundary is neither family's
  internals.
- **Registry stance:** the boundary is not a registry participant and
  negotiates nothing; where execution-persistence facilities use
  registry-selected providers as substrates, that substrate use is
  runtime/boundary-configured, not declaration-negotiated.
- **Non-responsibilities:** sharing policy, namespace policy, retention,
  lifecycle, hibernation policy — each belongs to its designated
  downstream concern; the boundary implements what those concerns decide.
- **Repair routing:** the recorded protocol mismatch and payload
  divergence are repaired *as boundary translation*, not as provider
  protocol extension.

## Consequences

- **Benefits:** promotion/restoration/attribution gain an owner; the
  unowned discontinuity between "execution owns its buffer" and "provider
  owns its bytes" is closed architecturally; the two recorded bridge
  defects acquire a defined destination and required shape; controlled
  duplication becomes governable; execution persistence facilities
  (snapshots, recovery, hibernation) have a sanctioned substrate route.
- **Costs / trade-offs:** a new architectural surface must be built and
  maintained; the existing embedded bridge functions become migration
  debt; one more module must be kept honest about not leaking execution
  context into provider calls.
- **Risks:** the boundary could accrete into a second memory system;
  mitigated by its defined non-responsibilities and by the layer contracts
  (separate ADRs) which forbid policy definition here.

## Risks

- Translation drift: if execution-buffer shapes and provider record shapes
  evolve independently, the boundary's translation becomes a maintenance
  hotspot — mitigated by making the translation the single sanctioned
  mapping point.
- Dual-write consistency (buffer and provider copies) — the boundary owns
  ordering; failure semantics (e.g. provider write fails after buffer
  append) must be defined by the operational work unit that repairs the
  path.

## Alternatives Rejected

- **Status quo bridge-in-provider-package (Option 2):** rejected — it
  places execution-aware code in the context-free family, is the recorded
  drift concentration, and leaves promotion/restoration unowned.
- **Boundary inside the execution family (Option 3):** rejected — it
  re-couples the execution adapter to provider internals, breaks the
  family's verified self-containment, and makes the private layer
  responsible for persistence policy it does not own.

## Follow-On Considerations

- Implementation of the boundary (including the recorded repairs) is
  implementation scope for the operational memory work unit; this ADR
  defines the target architecture only.
- Future execution persistence facilities (snapshots, recovery,
  hibernation) build on this boundary; their behavioural policies belong
  to the lifecycle/persistence work unit.
- Identity carriage details are specified in CAND-0111.
