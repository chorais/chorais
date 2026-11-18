# ECOS-E:8C — Namespace Model Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Namespace Model Report (CMP-4; C-6 area)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0109 (namespace = declaration config; identifies the
space, not the writer), ADR-0110 (namespace travels as configuration;
context-free out), ADR-0111 (identity carriage; reserved-key namespacing
duty), E:8B Memory Namespace Report (two families; collision prevention
= operator burden; no discovery of spaces within a backend), code
evidence: Redis flat prefix (`redis_memory.py` L43–53), Qdrant one
collection (`qdrant_memory.py` L41–44), SQLite db + `(namespace, key)`
KV (`sqlite_memory.py` L173–184), `persona:{id}:{scope}` helper
(`adapter.py` L121–127).

---

## Three-layer namespace model (CMP-4)

The namespace model composes three orthogonal layers (R-2 discipline —
compose, never conflate):

| Layer | Names what | Lives in | Determinism |
|---|---|---|---|
| **L-1 Substrate partition** (exists) | Physical storage partition | Declaration config: Redis `prefix`, Qdrant `collection`, SQLite `db_path` + KV `namespace` | Deployment-stable |
| **L-2 Space name** (new, this design) | Logical memory space | Derived from owning construct identity + space kind | Declared, replay-stable |
| **L-3 Execution scope** (exists, Family A) | Working-memory kind/lifetime | Fixed scope vocabulary `short_term/long_term/persona/session` | Process-local |

**L-2 canonical space name:** a hierarchical logical name derived from
the owning construct's declared identity, e.g.
`{space-kind}:{owner-id}` per segment of the containment hierarchy —
`global:{deployment}`, `lane:{owner-id}:{lane-name}`,
`assembly:{assembly-id}`, `scena:{scena-id}`, `persona:{persona-id}`.
Segments are declared identities (persona/scena/assembly ids are
registry-unique and stable), so space names are deterministic across
runs and replay-safe.

**Execution-unique segments are excluded from shared space names.**
`request_id` (random per run) must never name a shared space — that
would fracture determinism. Execution-private persistence namespaces,
if E:8D adopts them, key on execution-unique identity and remain
Execution Memory facilities (AP-10), outside L-2.

## How spaces are named and collisions avoided (C-6)

- **Named:** by derivation from declared construct identities — no
  operator-invented free-form names for construct-owned spaces. Shared
  lanes carry an owner-chosen name segment within the owner's namespace
  (`lane:{owner-id}:{name}`), so collisions are bounded by the owner's
  id segment.
- **Collision avoidance becomes a platform expectation** (E:8B
  namespace report, recommendation 4): (a) construct ids are
  registry-unique, so derived names cannot collide across constructs;
  (b) entry ids are namespace-scoped — the P-B2 cross-execution
  overwrite surface (bare deterministic ids) is closed by scoping ids
  within L-2 names plus attribution keys (ADR-0111); (c) reserved
  metadata keys are namespaced under a platform-reserved prefix (e.g.
  `chorais.*`) so identity/attribution keys cannot collide with
  application metadata (ADR-0111 risk mitigation — the key-name scheme
  lands in the provider documentation surface per ADR-0111 Follow-On).
- **Intended-vs-accidental overwrite** (E:8B §B-1 finding): within a
  space, overwrite of an attributed record is a governed write whose
  provenance is visible; overwrite *across* spaces is impossible
  without a grant.

## How composed spaces are represented (C-6)

Compositions are **named declaration constructs, not namespaces**. A
composition's name identifies the view; storage remains in the member
spaces' own L-2 names resolved onto L-1 partitions. The boundary (or
its future implementation) resolves a composition into per-space
substrate calls — namespace travels as configuration, never as
execution context (ADR-0110 direction of knowledge; provider protocols
stay context-free per ADR-0109). No data duplication occurs at
composition time; duplication exists only where the boundary promotes
records (controlled duplication, AP-8).

## How attribution is preserved (C-6)

- Every record carries ADR-0111 carriage: execution-unique identity,
  replay-deterministic identity, scoping labels — in
  `MemoryEntry.metadata` (protocol-stable, round-tripped by all
  validated providers).
- Composed results are returned **per source space with provenance
  attached** — a merged view never launders attribution; consumers can
  always determine which space produced which record.
- Ownership labels are metadata, not ownership (ADR-0111); the space
  owner is a declaration fact, not a record field.

## Provider/backed-reality note (honest findings)

L-2 does not exist in code today; current providers expose exactly one
flat partition each (Redis prefix / Qdrant collection / SQLite db) plus
the narrow `persona:{id}:{scope}` and `(namespace, key)` precedents.
Realising L-2 requires namespace-resolution machinery at the
boundary/declaration layer — an implementation concern outside E:8C
scope, routed to the boundary implementation consumer (E:8E) and future
provider work, governed by ADR-0110's "home" determination.

## Disposition

| Acceptance | Outcome |
|---|---|
| CMP-4 Namespace impact assessed | Three-layer composed model; L-2 specified |
| C-6 naming / collisions / composed representation / attribution | Determined above; reserved-key scheme routed to documentation surface |
