# DG-04 — Derived Assertion Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 (as amended by AUTHORITY-ECOS-F-15-DG-04-ADDENDUM-01) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-04 Decision Record — Authoritative Derived Assertion Baseline -->
<!-- Promotion recommended by: ECOS-F-15-WS-B-1-review-report.md §11 (first F:15 foundation package) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/ (candidate original preserved, marked HISTORICAL-CANDIDATE) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-04 CLOSED by AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01, as amended by AUTHORITY-ECOS-F-15-DG-04-ADDENDUM-01 -->
<!-- Adopted: DP-DA-B (identity-by-containment), DP-DA-C (governed promotion), DP-DA-D (confidence recommends, never promotes), DP-DA-E (standard FA-ASSERTION; no new class; no record-class register amendment), DP-DA-F (mandatory lineage), DP-DA-G (promotion never mutates the Engram), DP-DA-H (no-removal confirmed) -->
<!-- AMENDED: DP-DA-A superseded by ADDENDUM-01 (DA-1..DA-5): proposals may be generated DURING Understanding execution (no identity, no lifecycle, no addressability, no governance standing); formal Derived Assertion Candidate exists only at Understanding Event completion + Result materialisation into Engram construction inputs; promotion remains governed. Lifecycle: Execution → Proposal → Result → Event Completion → Candidate → Engram Construction → Governance → Promoted Assertion -->
<!-- Governing interpretation: "Understanding creates candidates. Governance decides. Lattice persists. Knowledge emerges." -->
<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: Tranche-15-Understanding-Realisation/DG-04-derived-assertion-determination-pack.md (promoted copy) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 + AUTHORITY-ECOS-F-15-DG-04-ADDENDUM-01; promotion per ECOS-F-15-WS-B-1-review-report.md §11 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — the promoted tranche-record copy is authoritative -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-5 "PARTIAL AUTHORISATION"; §WS-B-4-D4 readiness assessment)
**Gate:** DG-04 Derived Assertion Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 + ADDENDUM-01; the final foundational semantic gate)
**Binding inputs:** D1 DP-C=B (engrams evolve only through Understanding Events); D1 DP-H (no-removal invariant extends to Derived Assertion Lineage); D13 §10 (confidence participates, never decides); D13 DP-5=B + DG-03 DP-UE-D (Understanding Confidence carriage); DG-08 DP-ID-D (identity-by-containment until promotion, promotion governed by DG-04)
**Status:** DISPOSITIONED — all foundational semantic gates now dispositioned (DG-01/02/03/04/05/08 CLOSED). Note: the pack's DP-DA-A was refined by ADDENDUM-01 (the completion boundary now formalises *candidates*; *proposals* may arise during execution); the pack's DP-DA-E field-shape recommendation for the FA-ENGRAM encapsulation field remains a WS-B-5 obligation under AD-14-ENGRAM-1 — the disposition's "no register amendment required" ruling governs the record-class question only.
**Date:** 2026-12-03
**Evidence classification:** All findings re-verified this session at the cited file + locator. SILENT stated as SILENT. Analyst recommendations labelled RECOMMENDED.

---

## 1. The gate questions (ADDENDUM-01, DG-04)

> When does a derived assertion exist? When does it become promotable? Is promotion: automatic / governed / manual / confidence-based? What lineage must be preserved?

## D1 — Ground truth: what the corpus actually says about Derived Assertions

### D1.1 The authoritative capability matrix row

F14-D4-D11 §2, Derived Assertion row (`F14-D4-D11-understanding-capability-matrix.md` L39–45):

> "**Derived Assertion** — PARTIAL — doctrine-defined (UD-2 output; AD-14-UL-3); no dedicated record class in Register Revision 14; carried structurally as Understanding Results/Candidates in the ECOS-UNDERSTANDING artefact (`internal/understanding/admission.go:314-316`)" — storage: "MISSING — no derived-assertion record materialised in any executed demonstration"; addressing: MISSING; discovery: MISSING; production: "**DEFERRED** — echo producer returns pinned results only (`cmd/understanding/main.go` `echoProducer`); no generation machinery → **Derived Assertions** in F:15 boundary"; evolution: "DEFERRED — AD-14-UL-3".

F14-D4-D11 §3 (L54–58): "Not storable through any executed surface: Derived Assertion records and FA-UNDERSTANDING-EVENT records (contract-declared, no materialisation demonstrated)."

### D1.2 The doctrine definitions

- **UD-2 — Understanding as a Process** (`AUTHORITY-ECOS-F-14-4-DECISION-01.md` L138–139): "Inputs: Assertions, Relationships, Perspectives, Lenses, Goals, Context, Existing Engrams. **Outputs: Interpretation, Derived Assertions, Engrams.**"
- **AD-14-ENGRAM-1** (same act, L107–110): the Engram definition comprises "Source Assertions / Derived Assertions / Relationships / Perspectives" — and F14-D4-D11's engram row records the coverage gap: "no Derived Assertions, Lenses or Evidence References as engram fields". WS-B-5 exists to close this.
- **Planning reconciliation §2.6** (promoted RC-15-1, L248–255): Derived Assertions are "**Encapsulated, not independently addressed** — structural fields only … no record ever materialised. Recommended posture: derived assertions exist **within** the engram whose inputs make them derivable; promotion to standalone record class requires an Authority Register revision (row 8 / F14-RC-D6 row 8)."
- **DG-08 DP-ID-D** (now CLOSED): "Derived Assertions remain identity-by-containment while encapsulated. Promotion to independently addressable records remains governed by DG-04."

### D1.3 The term collision the corpus itself creates (flagged, not resolved)

The corpus uses "Derived Assertion" for **two distinct mechanisms**:

1. **Synaptic derived knowledge** (`shared-understanding/synaptic-model.md` §8 L341–380): "Synaptic may cause new Assertions to emerge… Result: Derived Assertion: Image was taken in Madrid. The relationship evidence remains Synaptic concern. **The newly created Assertion becomes a Lattice concern.**" — a ratified promotion path where relationship-evidence consolidation yields a **standard Lattice Assertion**.
2. **Understanding-derived assertions** (UD-2 outputs; AD-14-ENGRAM-1; F14-D4-D11 row): assertions produced by understanding execution, encapsulated in the Engram.

Operational-model Tier 3 (L277–293) additionally lists Derived Assertions under "**Optional Persistence**" alongside Discovery Results, Candidate Sets, Activation Windows — a persistence-tier classification, not a record-class ratification.

**Consequence:** DG-04 must rule which mechanism it governs and record the distinction, or the term stays ambiguous across WS-D/WS-E. The gate's position in the WS-B commission (blocking WS-B-5 materialisation, WS-D Engram Production, WS-E Derived Assertions) indicates the *understanding-derived* mechanism is the governed subject; the synaptic mechanism already has its own ratified path.

### D1.4 Realised ground truth

- No derived-assertion record class exists in the register (F14-D4-D11 row: "no dedicated record class in Register Revision 14").
- Derived outputs exist only as **structural fields**: `lattice/internal/understanding/admission.go` L309–315 — `UnderstandingResults []map[string]any` and `UnderstandingCandidates []map[string]any` on the ECOS-UNDERSTANDING artefact digest input; content maps, not addressed records.
- FA-ENGRAM has **no** Derived Assertions field today (AD-14-ENGRAM-1 gap; WS-B-5-D1..D3 contract work).
- ADR-0123 D-2 candidate kinds already include **Assertion Candidates** (`fa-knowledge.yaml` L1187–1197): "Candidate kinds per ADR-0123 D-2 (Assertion, Relationship, Confidence Adjustment, Metadata, Classification Candidates)… Candidate discipline: Understanding may propose; owning systems decide." INV-3 (L1254–1258): "execution never directly mutates Lattice or Synaptic state; outputs are candidates pending owning-system decision."

## D2 — Gate questions answered (RECOMMENDED)

**Q1 — When does a derived assertion exist?**

RECOMMENDED: a derived assertion **exists at Understanding Event completion**, as encapsulated structured content of the Engram Candidate (and, per DP-UE-D, alongside the Understanding Confidence copy). Before completion it is transient Understanding Result content (D1 DP-E: results are transient); at completion it becomes part of the persisted immutable Event/Engram historical record. It never exists as an independently addressed record before promotion (DP-ID-D). Existence is therefore: *completion-of-producing-Event* — not LLM-response time, not candidate-emission time.

**Q2 — When does it become promotable?**

RECOMMENDED: promotable once **all four** hold:
1. the producing Understanding Event is **Completed** (Lifecycle enum, `fa-knowledge.yaml` L1230) — an immutable historical basis exists;
2. attribution is complete (DG-08 DP-ID-E mandatory set: Requested/Executed/Reviewed/Approved By, Provider Identity, Determinism Profile);
3. a **producer confidence recommendation** is carried (DP-6: understanding may recommend);
4. the owning-system governance act selects it.

Condition 3 makes promotability *recommendable*; condition 4 makes it *actual*. No promotability before Event completion — a transient result can propose, never promote.

**Q3 — Is promotion automatic / governed / manual / confidence-based?**

RECOMMENDED: **governed** — in the precise ADR-0123 D-2 sense. Never automatic (INV-3; IA-05 §12.1 mutation boundaries); never purely manual whim (it is a governance act on a candidate, reviewable and auditable); never confidence-decided (D13 §10: confidence may rank, prioritise, recommend, escalate — never accept, approve, authorise, promote). Confidence thresholds may **nominate** derived-assertion candidates for governance review (mirroring D3 §5's IA-08-O3 posture); governance decides.

**Q4 — What lineage must be preserved?**

RECOMMENDED mandatory lineage, grounded in existing ratified structures:
- producing **Understanding Event** reference (the authoritative execution record — DG-03 §9);
- source **Input Knowledge** references (Assertions/Relationships/Engrams consumed — Event field, L1146–1155);
- engram **containment** reference (the encapsulating engram's identity — DP-ID-D);
- **provider identity + determinism profile** (already Event fields — carried through by reference, never duplicated as separate truth);
- producer **confidence recommendation** at derivation time;
- promotion record: the governance act that promoted (Reviewed/Approved By).

D1 DP-H already extends the no-removal invariant to "Derived Assertion Lineage" — lineage is append-only history, never deletable.

## D3 — Determination points (RECOMMENDED options)

| ID | Question | Options | RECOMMENDED |
|---|---|---|---|
| DP-DA-A | Existence semantics | (A) exists at Event completion, encapsulated. (B) exists at LLM-response time. (C) exists only on promotion | **A** — DP-E transience + DP-D immutability pin the boundary at completion; C contradicts the corpus's usage of encapsulated existence |
| DP-DA-B | Promotion target | (A) promotion yields a **standard FA-ASSERTION** carrying lineage provenance to Event+Engram (synaptic-model §8 precedent: "The newly created Assertion becomes a Lattice concern"). (B) new DERIVED-ASSERTION record class (register revision, F14-RC-D6 row 8) | **A** — no register expansion; reuses the ratified Assertion admission path and candidate discipline; B remains available later via the row-8 register revision if the Authority ever wants an addressed derived-assertion plane |
| DP-DA-C | Promotion trigger class | (A) governed (candidate discipline). (B) automatic on threshold. (C) confidence-based | **A** — INV-3, IA-05 §12.1, D13 §10; thresholds nominate only (D3 §5 posture) |
| DP-DA-D | Engram-side effect of promotion | (A) **none** — the engram is not mutated; its contained copy remains as encapsulated history; the promoted Assertion carries the lineage. Any engram-side record of promotion occurs only through a new Understanding Event (DP-C=B). (B) engram gains a "promoted" marker in place | **A** — DP-C=B (engrams evolve only through Understanding Events) forbids in-place marking; MUT-8/DP-H forbid removal of the contained copy; the Assertion's lineage reference is the single source of promotion truth |
| DP-DA-E | Encapsulation contract shape (AD-14-ENGRAM-1) | (A) FA-ENGRAM gains a Derived Assertions field carrying structured encapsulated records (content, producer confidence recommendation, status class, lineage references) — register amendment under WS-B-5. (B) derived assertions remain free-form maps inside other fields | **A** — AD-14-ENGRAM-1 names Derived Assertions as a *field-level* engram obligation; free-form maps are what F:14 found insufficient (F14-D4-D11 row) |
| DP-DA-F | Synaptic term collision | (A) DG-04 governs the understanding-derived mechanism only; synaptic derived knowledge stands unchanged under synaptic-model §8 / ADR-0118; the distinction is recorded as a lexicon note for future reconciliation. (B) unify both under one mechanism now | **A** — unifying would reopen ADR-0118/ratified synaptic doctrine (out of F:15 scope); the collision is flagged, not dissolved (recorded-deferral discipline) |
| DP-DA-G | Confidence on encapsulated derived assertions | (A) each encapsulated derived assertion carries a producer confidence recommendation (DP-6 Understanding-may-recommend class), distinct from Engram Confidence and Understanding Confidence. (B) no per-assertion confidence until promotion | **A** — DP-6 makes recommendation possible at derivation time; the value is a *recommendation*, never an authority signal; its confidence class stewardship follows ADR-0117 D7 (understanding-derived class, distinct from Canonical). If the Authority prefers B for scope control, A remains implementable at WS-D time — flagged as an open sub-choice |
| DP-DA-H | Maturity interaction | (A) derived-assertion status is not maturity; maturity machinery (WS-E) may consume encapsulated derived assertions as *evidence* only, per DP-4=B | **A** — confidence/derived content participates, never decides maturity |

## D4 — What DG-04 disposition unblocks

| Consumer | Unblocked by |
|---|---|
| WS-B-5 (Derived Assertion portion + WS-B-5-D4 readiness assessment) | DP-DA-E contract shape |
| WS-D Engram Production | DP-DA-A existence semantics + DP-DA-G confidence carriage |
| WS-E Derived Assertions / Re-Evaluation | DP-DA-B/C/D promotion and mutation model |
| WS-B-4 (no direct dependency) | — |

## D5 — SILENT areas (recorded, not invented)

- No corpus text defines the internal structure of an encapsulated derived assertion (beyond "structural fields" evidence). DP-DA-E's field shape is a RECOMMENDED design, subject to the WS-B-5 contract amendment review.
- No corpus text defines batch-promotion semantics (one Event producing many derived assertions). RECOMMENDED: each promotion is its own governance act on its own candidate; no batch act is assumed.
- No corpus text defines de-promotion. Under DP-H/MUT-8, a promoted Assertion's *removal* is not an evolution strategy; supersession via normal Assertion lifecycle remains the only retirement path. Encapsulated copies are immutable history regardless.

## D6 — What this pack does not do

- It does not implement or materialise anything (pack-first discipline).
- It does not close DG-04 — only the Authority disposition does.
- It does not amend FA-ENGRAM or any contract (WS-B-5 work, post-disposition, register pathway only).
- It does not reopen synaptic doctrine (ADR-0118) or F14-RC-D6 row 8.
