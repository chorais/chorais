# ECOS-E-FC-006 — Boundary Architecture Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Assessment Area:** F6-3 Boundary Architecture
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — recommendations only; ADR disposition reserved to authority
**Authority:** figurativelycthulhu

Consumes (normative): APS-MEM-001 (AP-7, AP-8; constraints C-3, C-6) ·
FC-005 Boundary Report + Addendum A1, Bridge Report, Duplication Report,
Ownership Report · E:8B Topology Recommendations · direct code evidence
cited below.

---

## F6-3 Questions

Does a boundary layer exist? Should it exist? Who owns it? Where should
it live? — for the six boundary responsibilities: promotion, persistence,
restoration, replay, attribution, identity carriage.

## Does a Boundary Layer Exist Today? — No

The evidence is unambiguous (FC-005):

1. **No owner.** The Ownership Report's discontinuity finding: execution
   owns the buffer, the process owns the scope store, deployment owns the
   declaration, the provider owns the stored bytes — and **nobody owns**
   the promotion of execution memory into persisted memory, the
   attribution of records, or the lifecycle bridging the layers.
2. **No component.** The only boundary-like code is the persona/scena
   bridge pair (`memory_writeback` / `memory_retrieve` in
   `chorais/memory/runtime.py`, L122/L76) — and these are side-effects of
   persona memory rules, not an owned boundary: the write→provider hop is
   blocked (F-8A-1 TypeError + payload-shape divergence), the persistent
   queue is stubbed (runtime.py L141–147), the retrieval merge is
   transient (never committed back into `memory_state.entries`), and the
   stage-executor family has no bridge at all.
3. **No home.** The bridge code lives inside the *provider* package while
   receiving `ExecutionContext` — on the wrong side of its own boundary
   (Addendum A1, wrinkle 1: "the bridge should live on the boundary, not
   inside either package").

## Should It Exist? — Yes (authority-adopted, not advisory)

This is no longer open. APS-MEM-001 **AP-7 adopts the boundary as a
first-class architectural surface**: promotion, persistence, restoration,
identity carriage, attribution, and execution↔provider translation
"belong to neither Execution Memory nor Provider Memory directly." The
commission's C-3 and C-6 require the boundary to be the only lawful
cross-execution exchange route (via provider-backed surfaces) and permit
execution memory to persist through provider memory — both impossible to
govern without an owned boundary. FC-005's controlled-duplication
adoption (AP-8) likewise requires an owner of the translation between the
two purpose-shaped representations.

## Recommended Boundary Architecture (advisory — ADR-006D content)

**Name:** the **Memory Boundary** — the promotion/translation layer
between Execution Memory and Provider Memory.

**Owned responsibilities (AP-7 verbatim scope):**

| Responsibility | Content | Evidence basis |
|---|---|---|
| Promotion | Execution Memory → Provider Memory transfer (the working writeback hop, made to work and owned) | Bridge Report BR-1 |
| Persistence | The durable transfer path (currently the stubbed persistent queue — runtime.py L141–147) | Bridge Report BR-3 |
| Restoration | Provider Memory → Execution Memory re-entry (currently transient-only merge) | Bridge Report BR-4 |
| Replay | Deterministic reconstruction of execution-visible memory from persisted, attributed records | INV-005-1; E:8B R-5 |
| Attribution | Producer identity attached to persisted records | Ownership Report gap; E:8B R-1/R-4 |
| Identity Carriage | `request_id` (execution-unique) / `correlation_id` (replay-deterministic) / scena identity into `MemoryEntry.metadata` | INV-005-1; carrier verified round-trip by all E:8A providers |
| Translation | dict↔`MemoryEntry` shape agreement — the second recorded bridge defect | Duplication Report (controlled duplication requires agreed translation) |

**Who owns it:** the boundary itself — a distinct architectural surface,
owned by neither family, governed by neither family's protocols. It is a
runtime-side concern (it serves execution memory's persistence needs) but
must not acquire execution-awareness on the provider side (AP-6 is
inviolable: providers stay context-free; the boundary absorbs the
execution context and emits only context-free provider calls).

**Where it should live — options assessed:**

| Option | Assessment |
|---|---|
| **(a) Inside `chorais/memory/` (status quo for bridge fns)** | ❌ Rejected. Puts execution-aware code in the context-free family; already the drift concentration (A1 wrinkle 1). |
| **(b) Inside `chorais/runtime/` alongside Family A** | ⚠️ Workable — preserves the one-way dependency direction (runtime → memory, A1.1); the boundary is runtime-adjacent. But it blurs Family A's self-containment (A1: zero imports from `chorais.memory`) and re-couples the adapter to the boundary. |
| **(c) A dedicated boundary module (own module, importing both families' public surfaces)** | ✅ **Recommended.** Matches AP-7 (neither family owns it), matches the A1 corollary ("on the boundary"), preserves the import direction (boundary → memory is the same one-way direction as runtime → memory; boundary → runtime is execution-adjacent by design), and gives promotion/restoration/attribution a single nameable home that E:8C/8D/8E can inherit. Candidate location: a new top-level memory-boundary module (e.g. `chorais/memory_boundary/`) — exact placement is an ADR-006D ratification detail, not an FC-006 implementation act. |

**What the boundary must NOT do** (commission non-scope + adopted
constraints): define sharing policy (E:8C), define namespace policy
(E:8C), define retention/lifecycle/hibernation policy (E:8D), repair
F-8A-1 or the payload divergence itself (E:8E), make providers
execution-aware (AP-6), or turn Execution Memory into a registry
participant (AP-9).

## Relationship to the Two Bridge Defects

The boundary architecture does **not** repair F-8A-1 or the payload-shape
divergence — that is E:8E implementation scope. The boundary ADR defines
*where repairs must land* and *what shape they must produce*: an owned
promotion path that translates purpose-shaped representations and carries
identity, rather than a positional-context protocol patch. This is
exactly the E:8B R-4 guidance (entry metadata as the seam) elevated to
architectural position.

## Determination (advisory)

A boundary layer **should exist** as a first-class, separately-owned
architectural surface (already authority-adopted via AP-7); it does not
exist today; it should be created by ADR (ADR-006D) as the **Memory
Boundary** — the owner of promotion, persistence, restoration, replay,
attribution, identity carriage, and translation — resident in its own
module, absorbing execution context on the execution side and emitting
only context-free provider calls on the provider side.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| ARC-3 | Boundary architecture assessed | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
boundary code created; ADR disposition remains an authority act.
