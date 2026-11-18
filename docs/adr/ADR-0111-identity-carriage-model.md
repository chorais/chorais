ADR-0111
Identity Carriage Model (Execution Identity into Persisted Memory)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: ADR-0107, ADR-0110 (co-dependent pair with ADR-0110)
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0111-identity-carriage-model.md
 Ratification: FC-006 Authority Disposition (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-7, AP-8; context-free provider principle)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-EXECUTION-PERSISTENCE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-BOUNDARY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-FINDINGS-REPORT.md` (INV-005-1 identity inventory)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8B-TOPOLOGY-RECOMMENDATIONS.md` (R-1, R-4, R-5)
    - Code evidence: `chorais/memory/models.py` (`MemoryEntry.metadata`), `chorais/runtime/context.py` (`request_id`), persona runtime (`correlation_id`)
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority disposition recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-AUTHORITY-DISPOSITION.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0111.

Authority adoption (disposition, verbatim intent): Dual Identity
Carriage adopted as the canonical identity model. Execution-Unique
Identity and Replay-Deterministic Identity are both treated as
first-class concepts. `MemoryEntry.metadata` is the sanctioned
provider-side carriage surface. Provider protocols remain unchanged.
ADR-0110 and ADR-0111 are co-dependent architectural decisions and
shall be inherited together by successor work.

## Context

Execution identity exists in the runtime and is ready for persistence:
`request_id` is execution-unique (random per construction), and
`correlation_id` is replay-deterministic (derived deterministically from
persona, governance profile, payload, and memory handles — identical
inputs produce identical values, and therefore identical-input reruns
collide by design); `trace_id` adds only a build-order counter. The
provider record surface (`MemoryEntry.metadata`, an open dictionary) is
structurally ready to carry identity: every validated provider round-trips
it without protocol change.

Investigation established that no identity currently reaches provider
memory through any path: writeback payloads are plain dicts carrying a
persona label but no execution identity, the provider hop is blocked by
recorded defects, and the governed scope store stores no identity in its
payloads. The carriage mechanism is missing, not the identity. Persisted
records are therefore unattributed: nothing distinguishes whose memory a
provider record is, cross-execution overwrite on shared substrates is
demonstrated, and replay cannot reconstruct execution-visible memory from
persisted state.

## Problem Statement

Persisted memory records carry no producer identity. Without a carriage
model, provider memory cannot attribute records to the executions that
produced them, cross-execution contamination cannot be segmented after
the fact, replay cannot be reconstructed from persisted state, and the
adopted controlled-duplication model (which requires producer identity in
both representations) cannot be satisfied.

## Decision Drivers

1. Provider memory must remain context-free: identity must travel in the
   record data, not as execution context in provider calls.
2. `MemoryEntry.metadata` is already round-tripped by every validated
   provider — carriage requires no protocol change.
3. Two distinct identity semantics are needed: execution-uniqueness
   (distinguishing runs) and replay-determinism (reconstructing
   equivalent runs). A single identity cannot serve both — one is random,
   the other deterministic.
4. Attribution is the conversion point between accidental duplication
   (shape-divergent, unidentified copies) and controlled duplication
   (purpose-shaped, attributed copies).
5. Ownership boundaries are adopted: providers own storage; the boundary
   owns carriage; executions own their identities.

## Options Considered

1. **Dual-identity carriage in record metadata, written by the boundary** —
   execution-unique and replay-deterministic identities carried as
   first-class metadata keys on every promoted record, plus scena/persona
   labels where declared.
2. **Single deterministic identity only** (correlation-style) — one key.
3. **Provider-side identity derivation** — providers infer or generate
   attribution.

## Decision

**Adopt Option 1.** The identity carriage model is:

- **Carrier:** `MemoryEntry.metadata` — the sanctioned, protocol-stable
  open dictionary round-tripped by all validated providers.
- **Writers:** the Memory Boundary (on promotion) — and, for its own
  buffer-scope records, the execution memory family. Providers never
  derive identity; they store what they are given.
- **First-class keys:**
  - an **execution-unique identity** (`request_id` or a designated
    execution-unique surface) — distinguishes one run from another;
  - a **replay-deterministic identity** (`correlation_id` or equivalent
    deterministic derivation) — reconstructs replay-equivalent memory
    across identical-input runs, accepting designed collisions;
  - **scoping labels** (persona, scena where declared) as metadata, not
    ownership.
- **Semantic rule:** replay-scoped facilities must key on the
  deterministic identity; execution-distinct facilities (isolation,
  attribution, reclaim) must key on the execution-unique identity.
  Identical-input reruns colliding on the deterministic identity is
  documented, intended behaviour — not a defect.
- **Context-free compliance:** identities enter persisted records as
  record data via the boundary; no execution context object crosses into
  provider calls.

## Consequences

- **Benefits:** persisted records become attributable; cross-execution
  contamination becomes segmentable post hoc (supporting isolation and
  reclaim decisions downstream); replay reconstruction from persisted
  state becomes possible; the controlled-duplication model's attribution
  condition is satisfiable; no provider protocol change is required.
- **Costs / trade-offs:** metadata gains reserved keys that providers and
  tooling must preserve untouched through round-trips; dual identities
  add documentation and selection burden — consumers must choose the
  correct identity per purpose; every promoted record grows slightly.
- **Risks:** reserved-key collisions with application metadata — mitigated
  by namespacing the reserved keys; deterministic-identity collisions
  across identical runs may surprise consumers expecting uniqueness —
  mitigated by documenting the dual model as normative.

## Risks

- If the boundary is not implemented, carriage remains unrealised (the
  identity gap persists); this ADR is intentionally paired with the
  boundary ADR.
- Reserved-key evolution (adding keys later) needs a compatibility note in
  provider documentation so older records without new keys remain valid.

## Alternatives Rejected

- **Single deterministic identity (Option 2):** rejected — deterministic
  identity cannot distinguish identical-input reruns, which is exactly
  what execution attribution and isolation require; single-identity
  carriage would sacrifice either uniqueness or determinism.
- **Provider-side derivation (Option 3):** rejected — providers are
  context-free and execution-blind by adopted decision; identity derivation
  would require execution knowledge providers must not have, and would
  fragment attribution semantics across substrates.

## Follow-On Considerations

- Reserved-key namespacing and documentation alignment belong with the
  provider configuration documentation surface.
- Replay-memory interaction and retention semantics are downstream
  lifecycle concerns that consume this model.
- Scena-level attribution, if adopted, extends the scoping labels via a
  declared surface (composition/sharing concern).
