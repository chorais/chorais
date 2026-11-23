# AD3-WP3 — Lattice Demonstration Narrative Assessment

Tranche: ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
Date: 2026-11-23
Commission: Assessment Direction "Lattice Demonstration Evolution Prompt" (Authority, 2026-11-23)
Rulings applied: N-R3 · N-R3A · N-R3B · AP-1 · Authority constraint (no unimplemented federation/placement/membership/distributed-runtime implied; DF-B, DF-C uncommissioned)
Evidence base: lattice `internal/discovery/discovery.go` + `corpus_test.go`; `cmd/lattice/main.go` (certified providers); `internal/fabric/fabric.go` + tests (ALPHA-02 §9.14); :1 stubs register items 9–10 and debt §A2 disposition; sutarti `registry/distributed.py`, `mesh/clustering.py`, `runtime/core.py:join_mesh` (verified this session)

---

## 0. Implemented-Capability Inventory (the AP-1 line)

**Implemented and demonstrable today (live or suite-green):**

1. **One governance envelope across three certified heterogeneous providers** — filesystem, sqlite, postgres (`cmd/lattice/main.go` usage surfaces). Discovery corpus outcomes are **byte-identical across SQLite and PostgreSQL relative to the filesystem baseline — provider equivalence is corpus-wide, not sampled** (`internal/discovery/corpus_test.go:512-516`). Same contracts, same admission gate, same denial posture, different storage.
2. **Governed discovery** — scoped requests; per-record visibility denial **counted, never content-identified**; out-of-scope requests produce a **content-free denial record** (ADR-0126 posture) with no enumeration, no retrieval, no content evaluation; every execution (success *and* denial) persists exactly one retrievable discovery record (`discovery.go:15-21,152-160,200-215,253-270`).
3. **Admission gate** — non-conformant documents never persist (ET-1 fail closed); duplicates fail closed (`lattice persist`, ALPHA-02 §9.12).
4. **Relationship fabric** — canonical `RecordReference` edges labelled by document field, rendered deterministically from real store surfaces, with governance overlays: DENIED (retrieval-failed record), unresolved (referenced-but-absent identity) (`internal/fabric/fabric.go`, §9.14; DOT determinism tested).
5. **Determinism** — byte-identical re-execution corpus-wide; deterministic DOT rendering.

**Direction only — NOT implemented (verified this session):**

- `join_mesh` records a peer **without contacting it** (`sutarti/runtime/core.py:337-357`; :1 stubs register item 9) — **mesh membership is not implemented**.
- `MeshPropagation.merge_peer_snapshot` **is itself a stub** (`mesh/clustering.py:227+`; :1 item 9 correction) — cross-node propagation is not implemented.
- `DistributedRegistryTier.merge_snapshot` — a real deterministic merge algorithm exists (`registry/distributed.py:223-227`) but is **unwired to any live peer path**.
- DF-B, DF-C uncommissioned (standing pause); no federation.

The Authority's hypothesis is therefore evaluated against a fabric that genuinely spans **storage**, not **participants**.

---

## Deliverable 1 — Lattice Narrative Evaluation

| Dimension | A — Knowledge Fabric | B — Governed Discovery Fabric | C — Emergent Distributed Fabric |
|---|---|---|---|
| Message | "Knowledge organised under governance." | "Knowledge discovered through governed relationships." | "The network becomes more valuable than any individual node." |
| Audience memorability | Low-medium — accurate but static; no verb, no moment | **High** — discovery + boundary yields the live "denied, never content-identified" cadence, the most differentiating behaviour in the recall test | Very high — the biggest idea on the page |
| Ease of understanding | High | High — every clause maps to one visible command | Medium — requires the audience to abstract from stores to participants |
| AP-1 risk | None | **None** — organisation, discovery, relationships and governance are each implemented and live-verifiable | **High** — "network/participant/node" maps to mesh membership, propagation and federation: stubs and uncommissioned pauses. As a demonstrated claim it is not truthful today |
| Demonstration impact | Low-medium | **High** — the C-shaped visual story (D2) lands inside it | Highest *if* truthful — currently untruthful as demonstration |
| 15-minute fit (N-R3A) | Fits, undersells | Fits — 3–3.5 min with the growth beat | Does not fit truthfully — would need either unimplemented capability or a defence of abstraction the audience didn't ask for |

**Verdict:** **Position B is the truthful high-impact position.** Position C's memorability is real but currently purchasable only with AP-1 violations. Position A is what B looks like without its verb.

**The truthful seed of C:** the multi-provider envelope (inventory item 1) *is* a fabric whose value exceeds any single store — heterogeneous backends, corpus-wide byte-identical governance, zero boundary erosion. This is the honest micro-form of the network effect and is fully demonstrable.

## Deliverable 2 — Visual Story Evaluation

| Model | Story | Assessment |
|---|---|---|
| A — Standalone Fabric Graph | Node → Relationship → Discovery → Governance Boundary | Clear, static, matches the current beat 5. No growth; the audience leaves with a diagram, not an idea |
| B — Fabric Growth Narrative | Single Node → Multiple Nodes → Shared Fabric → Knowledge Network | Strongest narrative *shape* — but its stages 2–4 truthfully mean **storage growth, not participant growth** today. Shown as drawn, it implies mesh; AP-1 risk high unless the stages are renamed to what is shown (one envelope, many stores) |
| C — Governed Discovery Story | Known → Discoverable → Connected → Restricted → Denied | **Strongest audience understanding.** Each stage is exactly one live command with visible output: persist (Known), discovery (Discoverable), fabric edges (Connected), per-record visibility denial (Restricted), content-free denial record + ET-1 (Denied). It is also the *governance* arc — the demonstration's centre line, rendered in a second domain |

**Verdict:** **Model C as the spine, with one truthful Model-B beat grafted in** — "growth" performed as provider growth (persist the same document to three certified providers; discovery executes byte-identically across them; one envelope). The audience sees the fabric get bigger *without the boundary moving*, which is both the truth and the idea the Authority wants planted. Model B as literally drawn is rejected for stage use.

## Deliverable 3 — Greater-Than-The-Node Assessment

Statement: *"Lattice enables knowledge fabrics whose value exceeds the value of any individual participant."*

**Classification: SUPPORTED BY ARCHITECTURAL DIRECTION** (with a narrow implemented seed).

- **Implemented seed:** one envelope + discovery + relationship fabric across three certified storage providers, corpus-wide byte-identical outcomes. Value exceeding any single *store* is demonstrable today.
- **Direction:** the participant-level claim requires mesh membership, peer propagation and federation — `join_mesh` records without contacting, `merge_peer_snapshot` is a stub, `DistributedRegistryTier.merge_snapshot` is a real algorithm with no live peer path, DF-B/DF-C uncommissioned. None of it may be represented as implemented (Authority constraint; :1 stubs register).
- **The Authority's hypothesis** — "governance is not merely constraining the system; governance is enabling larger systems to exist safely" — is likewise **SUPPORTED BY ARCHITECTURAL DIRECTION, evidenced in implemented seed-form**: provider-agnosticism under one envelope is *proof that the governance survives heterogeneity*, which is the pre-condition for the participant story. What cannot be claimed is that multiple participants already gain that value operationally.

**Stage-safe formulation:** the growth sentence may be spoken **only as labelled architectural direction** — e.g. *"The same envelope governs three kinds of storage today; it is designed so that many nodes can join without the boundary moving."* — never as a demonstrated behaviour, never with a network diagram implying live peers. The two-node convergence demo identified in the :1 shortlist (truthful, wiring-only) remains **excluded** under this assessment's constraint ("Mesh membership is not to be represented as implemented"); recorded as a deliberate exclusion for revisit at ECOS reactivation.

## Deliverable 4 — Demonstration Evolution Recommendation

| Option | Assessment |
|---|---|
| 1 — Current ("Knowledge With Boundaries") | Safe, AP-1-clean, undersells — the Authority's instinct is correct: it omits discovery and growth, the two most memorable truths available |
| 2 — Expanded ("Knowledge With Boundaries → Shared Discovery → Network Effect") | **Recommended.** Stays inside one beat (~3–3.5 min), gains discovery (Model C stages) and a truthful growth beat (multi-provider), and closes with the labelled direction line. No new capability implementation — every shown element exists (N-R3B satisfied: discovery is *shown*, growth across providers is *shown*, node-joining is *stated as direction*) |
| 3 — Separate Mini-Arc (Governance → Discovery → Fabric → Future Distributed Fabric) | Rejected under N-R3A: a four-stage arc inflates the spine past 15 minutes, detaches Lattice from the close, and gives the unimplemented "future distributed fabric" a full stage segment it cannot truthfully fill |

**Beat 5 (revised), 11:00–14:30:**

1. **Known** — `lattice persist` a real document (fs) → `PERSISTED`; attempt a non-conformant persist → ET-1 fail closed. *(30 s)*
2. **Discoverable** — `lattice discovery` over scoped classes → results; then an out-of-scope request → **content-free denial record**, "denied, never content-identified". *(45 s)*
3. **Connected** — `lattice fabric` → deterministic DOT: real edges, labelled relationships, governance legend. *(45 s)*
4. **Restricted / Denied** — corrupt a record on disk → fabric renders the DENIED overlay; a referenced-but-absent identity renders unresolved. *(30 s)*
5. **Growth (truthful B beat)** — persist the same document to sqlite and postgres; run discovery against each; outcomes byte-identical; one envelope, three storages, boundary unmoved. *(45 s)*
6. **Direction line (labelled, 10 s)** — *"The same envelope governs three kinds of storage today; it is designed so that many nodes can join without the boundary moving."* *(spoken as architectural direction — AP-1 annotation: not a demonstrated behaviour)*

Spine impact: beat 4 (Congregation) trims ~30 s; close retains ≥45 s for the takeaway. Total holds at 15:00.

## Deliverable 5 — The Final Lattice Moment

- **Takeaway A** ("the fabric shows you the boundary, not the secret") — truthful, but boundary-only; omits discovery and growth.
- **B** ("Knowledge is governed") — flat; true of any compliant system.
- **C** ("Discovery is governed") — strong and truthful but partial.
- **D** ("The network becomes more valuable than any single participant") — **not supportable as a demonstrated claim today** (AP-1); supportable only as labelled direction.
- **E — synthesis: RECOMMENDED**, with precise wording that keeps every clause on the implemented side of the line:

> **"The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store."**

Every word is demonstrated: the boundary (ET-1, denial records, DENIED overlay), discovery (governed, content-free denials), growth beyond any single store (three certified providers, byte-identical governance). "Store" not "participant" is the AP-1 load-bearing word. The node-scale sentence then follows as clearly-labelled direction, planting the Authority's intended idea without claiming it.

---

## Acceptance Conclusion — Single Recommendation

**Lattice should be presented as a Governed Discovery Fabric (Position B), staged through the Known → Discoverable → Connected → Restricted → Denied arc (Model C) with one truthful growth beat — the same document persisted and discovered byte-identically across all three certified providers under one unchanged envelope (the implemented seed of Position C) — closing on the synthesis takeaway:**

> **"The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store."**

**followed by a single, explicitly-labelled architectural-direction sentence on many-node joining.** No mesh membership, propagation, federation or placement is represented as implemented at any point; the two-node convergence demo remains excluded under the assessment constraint. Under N-R3 this maximises memorability (the denial cadence + the growth moment), clarity (every stage is one visible command), trust (the boundary never moves while the fabric grows), repeatability (endpoint-independent — every command is local), and adds no unearned technical breadth.

### WP3 approach evaluation (opening-act amendment, answered here)

The Standalone vs Presence-Integrated question resolves *inside* this recommendation: the arc above is **standalone (CLI-driven)** — each stage is one command whose output is the visual, and the fabric DOT is the only rendered graph. A Presence-integrated fabric view would add dashboard surface without adding understanding beyond what the DOT already shows, and would put the growth beat's cross-provider story behind a second technology. **Recommendation: standalone fabric experience for Alpha; the Presence-integrated option remains available at RC-stage DX work** (where operators, not audiences, are the audience). This is a demonstration-impact judgement per the amendment's criterion, not an implementation-convenience judgement.
