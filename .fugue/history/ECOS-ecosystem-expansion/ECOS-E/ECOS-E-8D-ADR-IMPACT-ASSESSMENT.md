# ECOS-E:8D — ADR Impact Assessment

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** ADR Impact Assessment (ADR-1…ADR-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Scope: impact of lifecycle/persistence/recovery findings upon
ADR-0107…0111 (ratified) and ADR-0112 (authorised, CAND-0112 in
`.fugue/work/adr-candidates/`, awaiting disposition). This concern does
not modify ADRs; recommendations only.

---

## Per-ADR assessment

| ADR | Finding | Impact | Action recommended |
|---|---|---|---|
| **ADR-0107** Memory Layer Separation | Lifecycle states, continuity classes, and recovery authority attach per layer exactly as the separation defines (Execution Memory facilities vs Provider Memory records vs boundary transitions) | **No amendment** — the lifecycle model consumes the separation; nothing in E:8D crosses a layer boundary | None |
| **ADR-0108** Execution Memory Contract | Hibernation and execution persistence are admissible only as Execution Memory facilities (AP-10-compliant design in the Execution Persistence Report); the contract's runtime-owned/execution-bound/private character is preserved | **No amendment** — the persistent-execution-memory direction was already anticipated (AP-10 successor inheritance); E:8D supplies the design without altering the contract | None |
| **ADR-0109** Provider Memory Contract | Providers remain context-free; lifecycle semantics never enter provider protocols; providers become retention-*mechanics* executors of boundary-evaluated policy (Expiration & Reclamation Report). The protocol's absence of delete/TTL surfaces is consistent with the contract; deletion mechanics are an implementation concern, not a contract change | **No amendment** — but record the implementation constraint: any future protocol-level delete surface must remain context-free and policy-executing | None (implementation constraint recorded) |
| **ADR-0110** Memory Boundary Layer | The boundary's duty list (Promotion, Persistence, Restoration, Translation, Replay Support, Attribution, Identity Carriage) already covers every transition E:8D defines — promotion, restoration/recovery, archival restore, replay selection, deletion-fact provenance carriage. E:8D adds *no new boundary duty*; it specifies the semantics of duties already owned | **No amendment** — the lifecycle model realises existing boundary duties; expiry-policy evaluation sits naturally inside Persistence/Restoration semantics already owned | None |
| **ADR-0111** Identity Carriage Model | INV-8D-3 allocates both identities: deterministic drives replay/replay-survivable class; execution-unique drives restore/attribution/isolation/point deletion; deletion-fact provenance reuses carriage keys. The semantic rule of ADR-0111 is consumed, not extended | **No amendment** — E:8D is the first heavy consumer of the carriage model | None |
| **ADR-0112** Memory Space Topology (pending) | Retention classes attach per space; expiry inheritance follows space ownership; composition views confer no lifecycle authority; S-5 permanence requires owner declaration — all consistent with the topology model, none altering it | **No amendment / no dependency conflict** — E:8D attaches lifecycle policy to spaces without changing taxonomy, ownership, visibility, sharing, composition, or namespaces | None; CAND-0112 proceeds unchanged |

## New ADR need (ADR-3, ADR-4)

**One new ADR recommended: ADR-0113 — Memory Lifecycle, Persistence &
Recovery Model.** Candidate-package route per FC-006 precedent
(candidate produced upon authorisation only — candidate generation is
an authority-authorised act, not a self-created one).

- **Purpose:** ratify as a single unified ADR: the lifecycle taxonomy
  (Ephemeral/Persistent/Archived-reserved/Deleted; Hibernated as
  Execution-Memory-facility state), owner-declared per-space retention
  classes, the execution persistence facility adoption, the
  deterministic-selection replay model, recovery authority and
  validity conditions, the revocation/deletion/expiration distinction
  with deletion-fact provenance, the policy/mechanics split for
  expiry, and the continuity-class lattice.
- **Unification rationale:** lifecycle semantics are one coherent
  model over one surface set; fragmenting into partial ADRs would
  sever the state/transition/authority relationships (same rationale
  as the ADR-0112 unification direction).
- **Depends on:** ADR-0107…0111 (normative); ADR-0112 (topology
  attachment point — dependency declared whether ADR-0112 is ratified
  before or after ADR-0113, since E:8D consumes the E:8C topology
  model either way).

## ADR guidance (ADR-5)

- ADR-0107…0111 remain normative and untouched; E:8D records no
  clarification or extension needs against any of them.
- If the authority elects **not** to commission ADR-0113, the E:8D
  deliverables stand as the governing design record, with the same
  design-not-reality caveat recorded by E:8C (Findings Report).
- No ADR was modified by this concern.

## Disposition

| Acceptance | Outcome |
|---|---|
| ADR-1 Existing ADR impacts assessed | Per-ADR table above — no impact requiring action on ADR-0107…0111 or ADR-0112 |
| ADR-2 Amendment need assessed | None — all findings consume ratified decisions without extending them |
| ADR-3 New ADR need assessed | One new ADR warranted (ADR-0113, unified lifecycle model) |
| ADR-4 ADR recommendations produced | Recommendation above; candidate generation awaits authorisation |
| ADR-5 ADR guidance produced | Guidance above; design-not-reality caveat carries if no ADR-0113 |
