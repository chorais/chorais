# DG-07 — Lens Semantics Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-07 Decision Record — Authoritative Lens Semantics Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01 -->
<!-- Promotion directed by: AUTHORITY-ECOS-F-15-DG-07-PRESERVATION-GRANT-01 (refresh 170) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-C/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-07 CLOSED by AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01 -->
<!-- Adopted: DP-L1=A, DP-L2=A, DP-L3=A, DP-L4=A, DP-L5=A, DP-L6=A, DP-L7=A, DP-L8=A, DP-L9=A, DP-L10=A; LC-1 RATIFIED, LC-2 RATIFIED (precedence-chain clarification), LC-3 RATIFIED AS MODIFIED (Information added as input class), LC-4 RATIFIED AS MODIFIED (six flow types), LC-5 RATIFIED -->
<!-- Promotion executed per AUTHORITY-ECOS-F-15-DG-07-PRESERVATION-GRANT-01 -->

**Parent Act:** AUTHORITY-ECOS-F-15-DG-07-COMMISSION-01
**Gate:** DG-07 Lens Semantics Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-07-DISPOSITION-01)
**Status:** DISPOSITIONED — all RECOMMENDED postures adopted in full (DP-L1..L10 all Option A; LC-1/LC-2/LC-5 RATIFIED, LC-3/LC-4 RATIFIED AS MODIFIED). WS-C implementation planning authorised.
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination.

**Binding inputs (commission §8 — consumed as fixed, not reopened):**

| Determination | Reference | Consumed as |
|---|---|---|
| Confidence Behaviour | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (CONF-1..CONF-10; DP-1..DP-7) | Fixed — esp. D13 row 4 lens/confidence posture |
| Mutability Law | AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 (MUT-1..MUT-8; DP-A..DP-H) | Fixed — lens versions immutable, Supersedes succession |
| Signal Class | AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 (SIG-1..SIG-12) | Fixed |
| Understanding Event | AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01 (DP-UE-A..G) | Fixed — 19-field contract, signal carriage, confidence carriage |
| Derived Assertions | AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 + ADDENDUM-01 | Fixed — proposal ≠ candidate ≠ assertion |
| Identity & Attribution | AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01 (DP-ID-A..H) | Fixed — mandatory attribution on interpretive surfaces |

---

## 1. The commission questions (DG07-Q1..Q10)

| # | Question | Answered in |
|---|---|---|
| DG07-Q1 | What is a Lens? | D1 |
| DG07-Q2 | What behaviours may a Lens alter? | D1, D6, DP-L9 |
| DG07-Q3 | What behaviours may a Lens never alter? | D1, DP-L9 |
| DG07-Q4 | How does the Interpretive Eligibility Set operate? | D2, DP-L1, DP-L2 |
| DG07-Q5 | What enters the IES? | D2, DP-L1, DP-L6 |
| DG07-Q6 | What survives between Lens stages? | D2, DP-L2 |
| DG07-Q7 | How do multiple Lenses compose? | D3, DP-L3 |
| DG07-Q8 | How are Lens conflicts resolved? | D4, DP-L4 |
| DG07-Q9 | How do flow types differ? | D5, DP-L5 |
| DG07-Q10 | Relationship between Perspective, Lens, Confidence, Understanding during execution? | D6, DP-L8, DP-L9 |

---

## D1 — Lens Doctrine Review (DG07-D1)

### D1.1 The ratified identity of a Lens

**Lens = the executable configuration layer; Lens = How.**

- F:4.2 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` L116 ff.): the Lens is "the concrete mechanism through which a Perspective is applied" — carrying Goals, Filters, Vocabulary, Relationship Preferences, Fact Thresholds, Confidence Thresholds.
- ADR-0121 D1.1 (`chorais/docs/adr/ADR-0121-perspective-and-lens-registry-model.md`): "Perspective = Why, Lens = How" ratified at responsibility grade.
- F:6 §6 (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` L318–358): "Perspectives answer Why / Lenses answer How / Understanding answers What Does This Mean?" — and the Lens Chain contributes **Filtering, Weighting, Vocabulary, Classification, Significance** during Understanding (L322–334).

**The epistemic line is hard and already ratified (commission §8 — not reopened, restated as boundary):**

- A Lens "does not create Knowledge. A Lens influences Understanding" — "No lens or perspective state ever acquires Fact Status, Canonical Confidence or any ADR-0117 epistemic property" (ADR-0121 D1.1; ImplementationGaps-01 `chorais/docs/conversations/lattice/ImplementationGaps-01.md` L52–55).
- Thresholds **select, never modify** knowledge (ADR-0121 D3.1, L292–326; ADR-0121 D6.3 Knowledge Preservation Principle — interpretation "may Prioritise, Weight, Rank, Suppress… but may never remove, invalidate, demote or destroy knowledge").
- Vocabulary is **by reference only** — a lens can never create or redefine a vocabulary entry (ADR-0121 D4.1/D4.3).
- IA-05 §6.5 Non-Knowledge Rule and §12.1 Non-Mutation (including Confidence, Trust, Decay, Preference Values) (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-05-understanding-and-evaluation-contract.md` §12, L660 ff.).

### D1.2 Lens inputs, accumulation and the intermediate execution state

- **Five input classes** — F:4.7 (`perspective-model.md` L504–523): **Information, Assertions, Relationship Assertions, Relationships, Engrams**. (The session concurrence LC-3 omitted *Information*; see LC table — RATIFY AS MODIFIED.)
- **Accumulation, not transformation** — F:4.4/F:4.6/F:4.7 (L587–605): the working set moves through an "accumulation process rather than a single transformation"; each lens adds its per-lens state rather than replacing prior state.
- **Intermediate Execution State** — F:4.7: each executed lens adjusts Importance Scores, Fact Acceptance Thresholds, Relationship Visibility, Relationship Classification Preferences and Vocabulary Selection on the working set.
- **Unpacking modes** — F:4.8 (L615/679/697/711; composition summary F:4.11 L1419–1467): **Opaque / Partial / Full** unpacking governs how deeply a lens may read structured inputs.

### D1.3 Lens outputs and influence dimensions

- **IA-05 §4.4 output dimensions** (`IA-05-understanding-and-evaluation-contract.md` §4, L236 ff.): lenses emit adjustments across **Relevance, Visibility, Priority, Interpretive Weight, Narrative Importance, Relationship Interest** — the ratified lens influence surface.
- **D13 row 4** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 §2/§7; CONF doctrine): lenses **consume** confidence as selection constraints and **emit** a Confidence Interpretation; lenses never mutate confidence values of any class. (DG-07 consumes this; DP-L8.)
- **Working-set state fields** — IA-05 §6.3/§6.4: per-entry attribution state carrying Relevance, Priority, Visibility, Interpretive Weight, Narrative Importance, Selection Eligibility (see D2).

### D1.4 Lens lifecycle, versioning and engram carriage

- **Six-state lifecycle** — F:4.15 (`perspective-model.md` L2792–2811): Draft → Review → Approved → Active → Superseded → Archived; ratified at responsibility grade in ADR-0121 D7 (L440 ff., immutable versions, version recorded on resulting Engram, no-auto-invalidation, separate evolution tracks).
- **Behavioural changes create new versions** — F:4.15 Lens Versioning (L2917–2935): Vocabulary, Filter, Threshold, Relationship Preference and Conflict Rule changes all constitute behavioural changes. "Lens Behaviour = Understanding Behaviour" (L2941–2945). DG-02 already fixed Supersedes succession semantics for FA-LENS (AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 DP-B) — register revision pending, execution semantics may proceed (handoff constraint).
- **Engram impact of lens change** — F:4.15 Engram Impact (L2951–2971): a Lens change does **not** automatically invalidate existing Engrams; reconstructable Engrams may be marked Stale / Requires Review / Eligible For Rebuild per governance policy. Consistent with ADR-0121 D7 no-auto-invalidation.
- **Historical reproducibility** — F:4.15 (L3033–3049), F:4.20 (L3793–3803), ADR-0122 D4 (`chorais/docs/adr/ADR-0122-engram-model.md` L471 ff.): the **Lens chain, versions and execution ordering** plus Perspective version are recorded on the resulting Engram for replay/audit.
- **Perspective lifecycle governed separately** — F:4.20 (L3806–3808): "Perspective changes constitute changes to Understanding intent and must therefore be governed separately from Lens changes."

### D1.5 Composition and reuse doctrine (context for D3)

- **Many-to-many, no ownership** — one Perspective → many Lenses; one Lens → many Perspectives; reuse creates no ownership, dependency or lifecycle coupling (ADR-0121 D1.3; F:4 Lens Reuse).
- **Assembly** — the Perspective Definition assembles an ordered Lens Chain; "composition order is part of the deterministic definition" (ADR-0121 D1.2).
- **Composition is the sole reuse mechanism** — structural perspective inheritance explicitly rejected (ADR-0121 D1.6).

### D1.6 Engram carriage of Lenses — recorded gap (routing, not reopening)

- **AD-14-ENGRAM-1 gap**: implemented FA-ENGRAM carries Perspective Identity/Contributors only; **Lenses are not covered as an engram field** (`F14-D4-D11-understanding-capability-matrix.md` §4 alignment table, L97–101; `fa-knowledge.yaml:902` contributors typed to FA-PERSPECTIVE only).
- This is already routed as **WS-B-5-D1 Lens Reference Contract** (AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 §WS-B-5). DG-07 defines the *semantics* the contract must carry (D6); it does not produce the contract.

### D1.7 Current capability posture (F14-D4-D11 baseline)

FA-LENS: Defined/Stored/Addressable **IMPLEMENTED**; Discovery **PARTIAL** (scope-set exclusion, B-7 withholding G-1/G-7; `discover` exposes no lens input surface); Executable **DEFERRED** (no lens execution machinery); Evolvable **MISSING** (UPS-9 typed refusal) — `F14-D4-D11` §2 Lens row (L35–47). Lens Execution is in the F:15 boundary (AD-14-UL-3).

---

## D2 — Interpretive Eligibility Set Model (DG07-D2)

### D2.1 IES identity

**Fact:** the planning reconciliation identifies the IES as the **Reattributed Understanding Working Set** (`Tranche-15-Understanding-Realisation/AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md` L423).

**Fact:** the IES is the state object that Lens execution operates on and mutates (as interpretive state only) between and during lens stages: IA-05 §6.3/§6.4 (per-entry references + attribution state), F:4.7 (Intermediate Execution State), D13 confidence thresholds (selection constraints).

### D2.2 What enters the IES (DG07-Q5)

IES entries are references, never copies (references-not-copies, F:5.5; ADR-0120). Entry sources:

1. **Discovery discharge** — the Understanding Input contract's discovery-side inputs (Discovery Tree, Current Activation State, Candidate Set) populated by Discovery at pipeline stage 5 (ADR-0126 D8, `chorais/docs/adr/ADR-0126-discovery-model.md` L941–947; ADR-0123 Understanding Input contract). **Discovery always precedes interpretation** — the Governance Filter → Collection Filter → Discovery ordering is non-reorderable (ADR-0126 D4/D10; ADR-0133 D7), and lenses can never widen visibility (ImplementationGaps-02 L104–109).
2. **Lens-admissible input classes** — the five F:4.7 classes (Information, Assertions, Relationship Assertions, Relationships, Engrams) enter as typed references subject to the lens's unpacking mode (D1.2).
3. **Understanding-level inputs** — Reasoning Goal and Understanding Strategy participate as execution configuration (F:6 §7–8), not as IES entries.

**Inference (Reasoning):** governance/visibility filtering is upstream and outside the IES; the IES therefore contains only admitted, visible artefacts. Confidence: HIGH — monotonic narrowing + fail-closed denial are ratified (ADR-0133 D4/D7; ADR-0126 D4).

### D2.3 Proposed IES field schema (RECOMMENDED — not ratified)

Corpus state: the field material exists in fragments (IA-05 §6.3/§6.4 state fields; F:4.7 intermediate state; D13 threshold bindings) but **no consolidated IES schema exists in the corpus — SILENT**. The planning reconciliation requires IES/lens state to be **serialisable for rehydration** (`AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md` L182). RECOMMENDED responsibility-grade schema:

```text
IES (Reattributed Understanding Working Set)
├─ Event Binding        owning Understanding Event reference (DG-03 DP-UE-A)
├─ Entries[]
│  ├─ Target            typed reference (Assertion / Relationship /
│  │                    Relationship Assertion / Engram / Information)
│  ├─ Unpacking         Opaque / Partial / Full (as applied)
│  ├─ Attribution State Relevance · Priority · Visibility ·
│  │                    Interpretive Weight · Narrative Importance ·
│  │                    Selection Eligibility   (IA-05 §6.3/§6.4)
│  ├─ Lens Accretions[] per-lens accumulated adjustments, in chain order
│  │                    (source lens + chain position + adjustment deltas)
│  ├─ Confidence Binding  threshold constraint applied (D13 row 4 —
│  │                    constraint reference, never a confidence mutation)
│  └─ Provenance        admission source (discovery discharge / lens input)
├─ Execution State      current chain position · flow type (D5) ·
│                       determinism profile (F:6 §12)
└─ Conflict Record      per-stage conflict outcomes (D4)
```

**Design constraints honoured:** entries are references; accretions are additive and order-preserving (LC-1); no field admits Fact Status, Canonical Confidence mutation or vocabulary creation (D1.1); the schema is a serialisable responsibility-grade structure, not storage technology.

### D2.4 What survives between Lens stages (DG07-Q6)

**RECOMMENDED Option A:** everything accretes; nothing is discarded between stages. Each lens stage appends its per-lens adjustments to `Lens Accretions` and updates the entry's aggregate attribution state. Removal/overwrite of a prior lens's accretions is not a lens behaviour — conflict between lenses is resolved by the D4 model, not by silent overwriting. Basis: accumulation-not-transformation (F:4.4 L587–605); ADR-0121 D6.3 (suppress ≠ remove); ADR-0123 D5 conflict execution semantics.

---

## D3 — Lens Composition Model (DG07-D3)

### D3.1 Composition structure

- The Perspective **assembles** an ordered Lens Chain; **chain order is part of the deterministic definition** (ADR-0121 D1.2; ADR-0121 D7 — ordering part of the deterministic definition of the resulting Engram).
- Composition modes — **Additive / Override / Merge / Protected** — are governance controls declared on the composition, not runtime improvisation (ADR-0121 D6 composition modes; ADR-0124 Context L22–28 note: "composition modes Additive/Override/Merge/Protected as governance controls").
- Reuse is many-to-many without ownership coupling (D1.5).

### D3.2 Composition semantics (DP-L3 basis)

**RECOMMENDED Option A:**

1. A Lens Chain executed during an Understanding Event is executed in its **recorded order**; no default ordering is inferred at runtime. An unordered chain is **invalid input** and fails closed.
2. Each lens position is recorded on the Understanding Event (chain, order, lens versions, composition modes) — DG-03 DP-UE-A baseline + replay inputs (F:6 §13 Replay Inputs L735–761).
3. Composition modes are declared per composition and are consumable configuration — the runtime reads them, never invents them.
4. Lens composition is the only reuse mechanism; no lens-in-lens inheritance is authorised (ADR-0121 D1.6).

**Determinism note:** given a recorded chain (order + versions + modes) and a determinism profile, outcomes are reproducible — ADR-0121 (ordering part of deterministic definition), ADR-0123 D3/D5 chain-order determinism. Non-deterministic behaviour is a property of the provider/determinism profile (F:6 §12), never of the chain.

---

## D4 — Conflict Resolution Model (DG07-D4)

### D4.1 The ratified model (verified verbatim this session)

**ADR-0123 D5** (`chorais/docs/adr/ADR-0123-understanding-model.md` L627–762) ratifies the six-mode conflict execution model:

```text
Override · Merge · Preserve · Abort · Escalate · Least Privilege
```

with precedence:

```text
field-level resolution
    → composition-level mode (composition mode takes precedence
      over field-level mode)
    → chain order
```

deterministic given the recorded chain, order, versions and modes. **Override mode is later-lens-wins** (the later lens in chain order replaces the earlier lens's conflicting behaviour) — but the governing headline is the precedence chain, not a directional slogan.

- **Governance conflicts:** Protected portions are immutable; a Composable-vs-Protected conflict resolves **only** via Abort or Escalate — "Protection is enforced by execution, not negotiated by it" (ADR-0123 D5).
- **Outcomes recorded, never epistemic:** conflict outcomes are recorded on the Event conflict record and the Engram Conflict State; conflict resolution **never** alters Fact Status, Confidence or Relationship Acceptance (ADR-0123 D5).
- **Divergence discipline:** intentional divergence = **branched event lineage** — never one event producing multiple primary Engrams (ADR-0123 D5; ADR-0123 D3 "one primary Engram, one attribution, one conflict record").
- **Taxonomy separation:** lens-execution conflict ≠ Relationship Contradiction (ADR-0118) ≠ Assertion Challenge (ADR-0117) — ADR-0121 D6.6; ADR-0122 D2/D9/D10 (Engram Conflict ≠ Assertion Conflict ≠ Relationship Contradiction). *Locator correction to the session record: the ADR-0122 Engram-Conflict content sits in Determinations 2/9/10 (L351–356, L867–871, L939–944); ADR-0122 D5 is Engram Structure (L493–590).*

### D4.2 Escalation routing (verified verbatim this session)

**ADR-0124 D4** (`chorais/docs/adr/ADR-0124-governance-stewardship-model.md` L667–745) ratifies the ownership split (DD-7, L224–228): **conflict model = ADR-0121; conflict execution = ADR-0123; escalation policy = Governance (ADR-0124)**. Escalation classes:

```text
Conflict Escalation      a lens-chain conflict escalated for governance
                         review (Escalate resolution mode)
Abort Escalation         an aborted Understanding Event requiring
                         governance attention
Replay Escalation        a replay outcome requiring a governance decision
                         beyond standing policy
Governance Breach        a policy violation discovered in an artefact or
                         an execution
Cross-Domain Escalation  disputes between owning subsystems — Lattice,
                         Synaptic, RegistryHub, Understanding
```

Outcomes route through the ratified challenge outcome set (No Action, Additional Evidence, Contradiction, Invalidation, Review Escalation, Branch, Reconstruction — F:7 §9); "Governance conflict resolution never mutates Knowledge or Meaning" (ADR-0124 D4 invariants, L737–745).

### D4.3 Recommended determination (DP-L4)

**RECOMMENDED Option A:** ratify ADR-0123 D5 as the executable lens-conflict semantics, with escalation routing per ADR-0124 D4. Runtime responsibilities (D6) implement the precedence chain exactly; no runtime-defined resolution mode is authorised. This is the LC-2 disposition (see LC table).

---

## D5 — Flow Type Model (DG07-D5)

### D5.1 The ratified set is SIX (verified verbatim this session)

**F:4.14** (`perspective-model.md` L2439–2761) and **ADR-0123 D3** (L502–519) ratify **six** flow types:

```text
Direct · Serial · Parallel · Federated · Engram Rehydration · Hybrid
```

F:4.11 (L1253–1467) additionally records four **compound** lens data-flow shapes (Serial, Parallel, Federated, Rehydration) as data-flow patterns within that set — the session concurrence LC-4's four-type list reflects F:4.11, not the ratified F:4.14/ADR-0123 D3 set.

**The load-bearing ratified line (ADR-0123 D3):** "the semantic consequences of each flow type are identical — one primary Engram, one attribution, one conflict record." Flow-type selection is an **Understanding Strategy concern recorded on the Event for replay** (Understanding Strategy candidate structure carries the execution configuration — F:6 §16 Understanding Strategy Definition, understanding-model.md L1103–1143).

### D5.2 Flow-type semantics (DP-L5)

**RECOMMENDED Option A — adopt the six-type set:**

| Flow type | Execution semantics | Semantic invariants (all types) |
|---|---|---|
| Direct | single lens, single pass | one primary Engram · one attribution · one conflict record · chain+order+versions+flow type recorded on Event |
| Serial | lenses execute in recorded chain order, sequentially accumulating | " |
| Parallel | lenses execute concurrently over a common snapshot of the IES; results reconciled per D4 before continuation | " |
| Federated | lens execution distributed across partitions; results reassembled per D4 | " |
| Engram Rehydration | a prior Engram's recorded lens state is reloaded as IES substrate (serialisable IES — planning reconciliation L182) | " |
| Hybrid | composition of the above within one Event, recorded per stage | " |

**RECOMMENDED constraints:** (a) flow type is declared in the Understanding Strategy/Event, never inferred at runtime; (b) replay must re-execute under the recorded flow type (F:6 §13); (c) flow type never changes the epistemic boundary — no flow type grants mutation authority; (d) Federated and Rehydration **runtime binding details are SILENT in the corpus** (F:4.11 L1354–1416 records the shapes; no provider contract exists) — routed to WS-D Understanding Runtime, not invented here.

### D5.3 LC-4 disposition

LC-4 is **RATIFY AS MODIFIED** — six types, not four (see LC table).

---

## D6 — Lens Runtime Responsibilities (DG07-D6)

The executable obligations of the Lens Execution runtime (F:15 Lens Execution capability; F14-D4-D11 Lens row "Executable: DEFERRED"):

**RT-1 Ingest.** Receive the Understanding Input contract with discovery-side inputs populated (ADR-0126 D8). Fail closed if discovery-side inputs are absent or if the governance/visibility pre-filters cannot be confirmed (monotonic narrowing; ADR-0126 D4/D10; ADR-0133 D7).

**RT-2 Establish the IES.** Construct the IES per D2 from the Candidate Set and lens-admissible inputs; bind the Event, chain (order + versions + modes), flow type and determinism profile.

**RT-3 Execute the chain.** Execute lenses in recorded order under the recorded flow type; per-lens: apply unpacking mode (F:4.8), consume confidence as selection constraints (D13 row 4), emit the six IA-05 §4.4 influence dimensions, accrete per-lens state (D2.4).

**RT-4 Enforce guardrails.** No mutation of Fact Status, Canonical Confidence, vocabulary, trust, decay, preference values (ADR-0121 D3.1/D6.3/D4.x; IA-05 §12.1); suppression ≠ removal; Derived Assertion proposals emitted as proposals only (DG-04 ADDENDUM-01 DA-1/DA-2 — the runtime may propose, never create authoritative knowledge).

**RT-5 Resolve conflicts.** Per D4 precedence chain; record outcomes on the Event conflict record; route Escalate/Abort to ADR-0124 D4 classes.

**RT-6 Record provenance.** Emit to the Understanding Event and (at Engram construction) the lens chain, execution ordering, lens versions, composition modes, flow type and confidence interpretation (F:6 §13 Replay Inputs; ADR-0122 D4; F:4.15 Historical Reproducibility). Every interpretive surface operates under DG-08 DP-ID-E mandatory attribution — no anonymous lens execution.

**RT-7 Consume governance scope.** Allowed Lens Chains, Confidence Thresholds and Authority Requirements are governance-controlled inputs (F:6 §11 Governance Scope, understanding-model.md L655–677). The runtime reads governance; it does not self-authorise.

**RT-8 Respect lifecycle posture.** Only Approved/Active lens versions participate in production Understanding without escalation; Draft-version participation is provisional (F:4.15 Draft: results "generally… provisional") and must be recorded as such on the Event. Superseded/Archived versions participate only for replay/reconstruction. (FA-LENS Supersedes succession *implementation* remains blocked pending the register revision act; execution semantics are unaffected — handoff constraint carried.)

**RT-9 Complete.** Hand the terminal IES + conflict record + confidence interpretation to Understanding Result materialisation; per DG-04 ADDENDUM-01 the lifecycle continues: Understanding Result → Understanding Event Completion → Derived Assertion Candidate → Engram Construction → Governance → Promoted Assertion.

---

## D7 — Recommended Authority Determination (DG07-D7)

### D7.1 DP-L disposition table

| # | Question | RECOMMENDED disposition |
|---|---|---|
| DP-L1 | IES structure | **Option A** — IES = Reattributed Understanding Working Set; per-entry typed reference + attribution state + per-lens accretions (D2.3 schema at responsibility grade, subject to Authority ratification; no storage technology selected) |
| DP-L2 | IES accumulation | **Option A** — accumulation, not transformation (F:4.4); per-lens accretion, order-preserving; nothing silently discarded between stages (D2.4) |
| DP-L3 | Composition ordering | **Option A** — recorded chain order is part of the deterministic definition (ADR-0121 D1.2); unordered chain = invalid input, fail closed; composition modes are declared configuration, never runtime-invented |
| DP-L4 | Conflict resolution | **Option A** — ratify ADR-0123 D5 six-mode model with field → composition → chain-order precedence; escalation per ADR-0124 D4; outcomes recorded, never epistemic (LC-2 ratified accordingly) |
| DP-L5 | Flow types | **Option A (six-type set)** — Direct, Serial, Parallel, Federated, Engram Rehydration, Hybrid (ADR-0123 D3, F:4.14); identical semantic consequences across types; flow type declared on Event; Federated/Rehydration runtime binding routed to WS-D (LC-4 modified) |
| DP-L6 | Allowed Lens inputs | **Option A (five classes)** — Information, Assertions, Relationship Assertions, Relationships, Engrams (F:4.7 L504–523) (LC-3 with Information added) |
| DP-L7 | Unpacking | **Option A** — Opaque / Partial / Full per F:4.8 (L615/679/697/711), declared per lens, recorded on Event |
| DP-L8 | Lens confidence interaction | **Option A (consumes D13 — not reopened)** — lenses consume confidence as selection constraints and emit Confidence Interpretation; lenses never mutate any confidence class (D13 row 4; ADR-0121 D3.1) |
| DP-L9 | Lens influence boundaries | **Option A** — lenses influence the six IA-05 §4.4 dimensions + intermediate execution state (F:4.7); prohibited: Fact Status, Canonical Confidence, vocabulary creation, trust, decay, preference values, removal/invalidation/demotion/destruction of knowledge, governance authority (ADR-0121 D6.3; IA-05 §6.5/§12.1) |
| DP-L10 | Lens output contract | **Option A** — lens emits: adjusted IES state (accretions + aggregate attribution state), Confidence Interpretation, conflict records, provenance (chain/order/versions/modes/flow type); Engram carriage of lens references completed via WS-B-5-D1 (AD-14-ENGRAM-1 gap noted, D1.6) |

### D7.2 LC concurrence ratification table

| # | Session concurrence | RECOMMENDED disposition | Basis |
|---|---|---|---|
| LC-1 | Order sensitivity; per-lens accumulation preserves execution ordering | **RATIFY** | F:4.4/F:4.6/F:4.7 (L587–605 accumulation); IA-05 §4.2; ADR-0121 (ordering part of deterministic definition); ADR-0123 D3/D5 chain-order determinism |
| LC-2 | "Earlier Goal Wins" model superseded by richer corpus strategies | **RATIFY — with precision** | The ratified model is the ADR-0123 D5 **six-mode conflict execution model** with the field → composition → chain-order precedence chain. Within Override mode the later lens wins; the disposition is the precedence chain, not "later-goal-wins". Do not record this as a directional slogan. |
| LC-3 | Lens input scope: Assertions, Relationships, Relationship Assertions, Engrams; Opaque/Partial/Full unpacking | **RATIFY AS MODIFIED** — add **Information** | F:4.7 (L504–523) has **five** input classes; unpacking per F:4.8 (L615/679/697/711) + F:4.11 (L1419–1467) |
| LC-4 | Flow types: Serial, Parallel, Federated, Rehydration | **RATIFY AS MODIFIED** — six types, not four | F:4.14 (L2439–2761) + ADR-0123 D3 (L502–519): Direct, Serial, Parallel, Federated, Engram Rehydration, Hybrid. F:4.11's four compound shapes are data-flow patterns within the six-type set. |
| LC-5 | Boundary guardrails (Confidence, Identity, Mutability, Signal, Derived Assertion determinations bind lens execution) | **RATIFY** | D13 row 4; ADR-0121 D3 position 1 ("Thresholds select; they never modify", L292–326); DG-02 lens-version immutability; DG-04 ADDENDUM-01 DA-5; DG-08 DP-ID-E; D3 SIG stratification |

### D7.3 Gate-board posture after recommended adoption

```text
DG-01 Confidence Behaviour     CLOSED  AUTHORITY-ECOS-F-15-D13-DISPOSITION-01
DG-02 Mutability Law           CLOSED  AUTHORITY-ECOS-F-15-D1-DISPOSITION-01
DG-03 Understanding Event      CLOSED  AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01
DG-04 Derived Assertions       CLOSED  AUTHORITY-ECOS-F-15-DG-04-DISPOSITION-01 (+ADDENDUM-01)
DG-05 Signal Class             CLOSED  AUTHORITY-ECOS-F-15-D3-DISPOSITION-01
DG-06 Perspective Semantics    OPEN    (not commissioned — rides on IA-05 §2–§4 + ADR-0123 D3/D4 for Q10; WTW-4 row 3 scope-set)
DG-07 Lens Semantics           THIS PACK — recommends CLOSED
DG-08 Identity & Attribution   CLOSED  AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01
DG-09 Visibility               OPEN
DG-10 F:15 Runtime             OPEN
```

---

## SILENT areas (stated as SILENT — not inferred into existence)

1. **Exact IES serialisation format.** Serialisability is required (planning reconciliation L182); the concrete wire/storage format is SILENT — implementation concern (WS-D), non-authoritative materialisation per ADR-0120.
2. **Federated / Rehydration runtime provider contracts.** F:4.11 (L1354–1416) records the shapes; no provider contract exists in the corpus — SILENT. Routed to WS-D. (DP-L5 constraint (d).)
3. **Perspective-record visibility classification doctrine.** ADR-0121 is SILENT on perspective-specific visibility (ImplementationGaps-02 L114–119: "No knowledge found in corpus"). DG-09 territory.
4. **Topology ↔ Lens relationship.** TOP-06 Unresolved with controlling evidence report; no semantic edge may be promoted (ImplementationGaps-02 L66–68). Out of DG-07 scope.
5. **Lens Chord representation.** Deferred — F4-FC4, ADR-0121 D10.2.
6. **Lens identity grammar / wildcard addressability.** ED-30 open; "no agreed interpretation currently exists" (ImplementationGaps-01 L70–71).
7. **Paradigm.** Intentionally undefined (F4-OQ4/F4-FC1; ADR-0121 D10.2).
8. **Trust-evolution policy content, telemetry formality.** Deferred elsewhere (F7-OQ3; F12-FC2 per D3 DP-S6) — not reopened.

## What this pack does not do

- **Does not reopen any closed gate** (commission §8). D13/D1/D3/DG-03/DG-04/DG-08 dispositions are consumed as fixed inputs throughout.
- **Produces no register amendment.** The FA-LENS Supersedes binding remains pending its explicit register revision act (DG-02 DP-B); lens *execution* semantics herein may proceed while succession *implementation* remains blocked on that act.
- **Produces no implementation.** WS-C implementation is authorised only after Authority disposition of this pack; WS-B-5-D1 (Lens Reference Contract) and WS-D runtime binding consume D6/D7 outputs by reference.
- **Does not disposition DG-06, DG-09 or DG-10.** DG-07-Q10 is answered from IA-05 §2–§4 and ADR-0123 D3/D4 within existing ratified doctrine; opening Perspective semantics remains DG-06's commission.
- **Never quotes from memory.** Every locator in this pack was verified against primary text this session (2026-12-03); the one session-record locator correction (ADR-0122 D5) is disclosed at D4.1.
