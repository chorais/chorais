# DG-10 — Understanding Runtime Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-10 Decision Record — Authoritative Understanding Runtime Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01 -->
<!-- Promotion directed by: AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01 (ADDENDUM-02 §6 Future Candidate Promotion Rule) — commit rides the next preservation grant -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-C/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-10 CLOSED by AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01 -->
<!-- Adopted: DP-R1=A, DP-R2=A, DP-R3=A, DP-R4=A, DP-R5=A, DP-R6=A, DP-R7=A, DP-R8=A, DP-R9=A, DP-R10=A (G-R1..G-R12 binding runtime guarantees); §3 all three reconciliations adopted — RC-DG10-1 RS-14 creates the Engram Candidate · RC-DG10-2 RS-15 is the runtime terminal boundary · RC-DG10-3 RS-16 governance-owned outside the runtime (definitive A-3 interpretation); §13 RO-1..RO-5 adopted as the closed replay outcome space; §14 DG10-D11 authoritative runtime ownership doctrine; §15 DG10-D12 canonical execution model (normative for WS-C/WS-D/WS-E/WS-F); §16 runtime invariant — The IES is accumulated · The Lens Chain interprets · Understanding generates · Governance decides · Lattice persists; §18 final gate board DG-01..DG-10 all CLOSED; §19 semantic foundation complete — Intent · Interpretation · Visibility · Execution = Defined -->

**Parent Act:** AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
**Gate:** DG-10 Understanding Runtime Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01)
**Status:** DISPOSITIONED — all RECOMMENDED dispositions adopted in full (DP-R1..R10 all Option A; §3 RC-DG10-1..3 reconciliations adopted as the definitive A-3 chain interpretation; §13 closed replay outcome space RO-1..RO-5; §14 DG10-D11 ownership doctrine; §15 DG10-D12 canonical diagrams normative for WS-C/WS-D/WS-E/WS-F; §16 runtime invariant; §17 DG-10 CLOSED; §19 semantic foundation of F:15 complete — WS-C/WS-D implementation authorised).
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination. Binding doctrine is cited by clause (DP-UEx, DP-DAx, DP-Px, DP-Lx, DP-IDx, DP-Vx, CONF-x, MUT-x, SIG-x, DM-x, VG-x, RT-x, RS-x) and never restated as analyst opinion.

**Binding inputs (commission §3 — consumed as fixed, not reopened):**

| Determination | Consumed posture |
|---|---|
| DG-01 Confidence Behaviour (CONF-1..10; DP-5=B, DP-6=HYBRID, DP-7=B) | Confidence participates, influences, proposes, never decides. Understanding Confidence is a first-class class distinct from Canonical / Perspective / Relationship / Engram / Governance Confidence; **WS-D defines its carrying structure** (DP-5=B), with DG-03 DP-UE-D=C fixing carriage (Event + Engram Candidate, Event copy authoritative). Initial assignment: producer supplies, admission validates, policy constrains, understanding may recommend (DP-6=HYBRID) — no actor has unilateral confidence authority. Confidence-behaviour strategy semantics are bounded (DP-7=B) per WS-B-1. |
| DG-02 Mutability Law (MUT-1..8) | No Removal Invariant; succession not mutation; history never rewritten. Runtime failure and replay recovery never mutate records. |
| DG-03 Understanding Event (DP-UE-A..G) | The 19-field contract is the authoritative baseline (DP-UE-A=A). Events are addressable, discoverable, replayable, auditable first-class records (DP-UE-B=A); signals explicitly carried (DP-UE-C=A, WS-B-4 contract work); Understanding Confidence on Event + Engram Candidate simultaneously, Event copy authoritative (DP-UE-D=C); placeholder `fa-understanding-event-000` retired (DP-UE-E=A); **no Understanding Event = no Engram creation** (DP-UE-F=A); generation-flag reconciliation through register maintenance, non-destructive (DP-UE-G=A). Completed Events are immutable — corrections occur through new Events only. |
| DG-04 Derived Assertions (DP-DA-A..H + ADDENDUM-01) | **Proposal ≠ Candidate ≠ Assertion** (ADDENDUM-01 DA-1..DA-5): proposals may be generated during Understanding execution with no identity, lifecycle, addressability, registry presence or governance standing (DA-2); a proposal becomes a Derived Assertion Candidate only at Understanding Event completion when the Result is materialised into Engram construction inputs (DA-3); promotion to FA-ASSERTION only through Governed Promotion — explicit, auditable, never automatic, never confidence-driven, never threshold-driven (DP-DA-C); promotion never mutates the Engram (DP-DA-G); mandatory lineage (DP-DA-F); No-Removal Invariant (DP-DA-H). |
| DG-05 Signal Class (SIG-1..12) | No first-class SIGNAL record class; Understanding Signals are carried explicitly by the Understanding Event contract (SIG-12 → DP-UE-C; WS-B-4-D4). Signal carriage is a stage input/output matter (RS-2/RS-12), not a runtime re-architecture. |
| DG-06 Perspective Semantics (DP-P1..P10) | Perspective = Why/Intent; influence surface P-1..P-7 complete; prohibitions X-1..X-9 binding. **RT-P1..RT-P9 are the normative Perspective Execution contract** (disposition §14). Singular Attribution Rule (DP-P9): one driving Perspective or explicit None per Understanding Event; contributors are provenance only. Perspective-Weighted Confidence is action-scoped derivation, never stored Canonical Confidence mutation (DP-P6; disposition §13). DG-06 routed to DG-10 (disposition §15): Perspective Runtime Integration · PWC Runtime · Initial Working Set Materialisation · Understanding Runtime Consumption — consumed at RS-3/RS-4 and D2. |
| DG-07 Lens Semantics (DP-L1..L10) | IES = Reattributed Understanding Working Set (DP-L1); lens execution accumulates, never transforms (DP-L2); Lens Chain Order is part of the deterministic definition of an Understanding Event — unordered chains invalid, fail closed (DP-L3); ADR-0123 D5 conflict model with later-lens-wins within override mode only (DP-L4); six flow types — Direct, Serial, Parallel, Federated, Engram Rehydration, Hybrid (DP-L5); allowed inputs Information, Assertions, Relationship Assertions, Relationships, Engrams (DP-L6); unpacking Opaque/Partial/Full, always explicitly declared (DP-L7); lenses consume confidence, never mutate it (DP-L8); influence limited to Relevance, Visibility (working-set emphasis per DG-09 §12), Priority, Interpretive Weight, Narrative Importance, Relationship Interest (DP-L9); output contract = Updated IES State, Confidence Interpretation, Conflict Record, Execution Provenance, Lens Chain Provenance (DP-L10). **RT-1..RT-9 are the normative Lens Runtime contract.** |
| DG-08 Identity & Attribution (DP-ID-A..H) | Identity by Declaration (DP-ID-A); Understanding = process, no identity — **the Understanding Event is the identity-bearing execution artefact** (disposition §10); mandatory attribution Requested By / Executed By / Reviewed By / Approved By / Provider Identity / Determinism Profile on every interpretation-capable surface (DP-ID-E); provider execution identity is provenance, not registry identity (DP-ID-C); permissions bind to Surfaces and Operations, never Meaning (DP-ID-G); AUTH-HOLD-01 in effect (DP-ID-H). |
| DG-09 Visibility (DP-V1..V10) | Visibility is governance-owned, fail-closed, requester-relative, pre-discovery, pre-interpretation (DP-V1); **the runtime consumes visibility and never determines it** (DP-V10). DG-10 consumption inputs D6 C-1..C-6 are binding (disposition §15): C-1 VG-2 evaluation order applies unchanged to every understanding entry point; C-2 the IES is constructed only from admitted artefacts; C-3 all runtime outputs inherit source envelopes; C-4 withholding surfaces (content-free denial; Unavailable ≠ Denied) are runtime obligations; C-5 Perspective/Lens records adopt the governed-artefact posture on runtime surfaces; C-6 attribution attaches at every visibility-evaluated surface. Governing chain: Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation (§14). Engram Visibility = Inherited Visibility (DP-V5). |

**Grounding (commission §5 pipeline + A-3):** the runtime model is grounded in the commission Rev B mandatory runtime model (A-3 amendment): Invocation → Understanding Event → Perspective Application → Lens Chain Execution → Interpretive Eligibility Set → Reasoning Goal → Strategy → Provider → Understanding Result → Engram Construction → Engram Candidate → Owning-System Governance → Engram — recorded at ADR-0116 ACA-09 D-1 ("Understanding Event → Understanding Results / Candidates / Signals → Engram Construction → Engram Candidate → Governance → Engram"), IA-05 §17 ("Understanding generates. Lattice persists."), and ADR-0118. The runtime introduces no new governance surface; "Owning-System Governance" is the governance step already recorded in the corpus (DECOR L75–82, verified).

---

## 1. The commission questions (DG10-Q1..Q10)

| Q | Question | Answered in |
|---|---|---|
| DG10-Q1 | What is the authoritative Understanding Runtime? | D1, D2, D10 DP-R1 |
| DG10-Q2 | What are the exact runtime stages? | D2 (RS-1..RS-16, reconciled with A-3) |
| DG10-Q3 | What enters the runtime? | D2 stage inputs; D8 |
| DG10-Q4 | What exits the runtime? | D2 stage outputs; D10 DP-R8 |
| DG10-Q5 | Where do Perspective, Lens, Confidence, Visibility, Identity, Signals, Derived Assertions participate? | D2.3 participation map |
| DG10-Q6 | What runtime guarantees must always hold? | D6 |
| DG10-Q7 | What runtime actions are prohibited? | D7 |
| DG10-Q8 | What runtime state must be recorded? | D3, D4 |
| DG10-Q9 | What must be replayable? | D5, D14 |
| DG10-Q10 | What makes two executions the same execution? | D5, D14 (RP-1..RP-5) |

---

## D1 — Runtime Doctrine Review (DG10-D1)

### D1.1 The runtime shape is already ratified — DG-10 integrates, it does not invent

Every structural element of the Understanding Runtime already exists in ratified doctrine:

- **The stage skeleton** is the commission Rev B mandatory runtime model (A-3; DECOR L75–82, verified), grounded in IA-05, ADR-0116 ACA-09 D-1 and ADR-0118. The commission §5 pipeline and ADDENDUM-01's RS-1..RS-16 refine it into 16 named stages.
- **Stage-level execution contracts** exist for the two interpretive stages: RT-P1..RT-P9 (Perspective, DG-06 disposition §14) and RT-1..RT-9 (Lens, DG-07 D6). DG-10 does not redesign them; it places them in the pipeline and binds their interfaces.
- **The output chain** is fixed by ACA-09 D-1 and IA-05 §17: the Understanding Runtime produces Understanding Results and candidates; **Lattice persists**; governance decides. The Understanding Runtime is not the system — it is the bounded execution region between Invocation and the Governance Handoff.
- **The provenance and replay posture** is fixed by DG-03 (Events are replayable, auditable, immutable-once-completed), F:6 §13 Replay Inputs and ADR-0122 D4 (both consumed by DG-07 RT-6).
- **The identity posture** is fixed by DG-08 §10: the Event is the identity-bearing execution artefact; Understanding itself has no identity.
- **The failure posture** is fixed by ADDENDUM-03 binding constraints: recovery through New Events, Replay and Governance only.

### D1.2 The three reconciliation points

Three points where the commission text and ratified doctrine need explicit reconciliation. Each is stated as RECOMMENDED and left for Authority disposition — never silently resolved:

1. **Engram Candidate (A-3) vs the commission §5 pipeline.** The §5 pipeline reads "…Derived Assertion Candidates → Engram Construction → Owning-System Governance → Promotion Decisions" and omits the **Engram Candidate** present in A-3 and ACA-09 D-1. RECOMMENDED reconciliation: RS-14 Engram Construction produces the **Engram Candidate** (per A-3, ACA-09 D-1, and DP-UE-D which places Understanding Confidence on the Engram Candidate); RS-15 Governance Handoff is the runtime's terminal boundary; RS-16 Promotion Decision is governance-owned and **outside the runtime terminal boundary** — the Engram itself materialises only through governance (A-3 terminal "→ Engram"). The runtime never persists the Engram directly.
2. **Reasoning Goal and Understanding Strategy placement (RS-7/RS-8).** IA-05's contract-grade flow names the Selection Strategy as part of provider-input preparation; the commission pipeline names both as stages between IES and Provider. RECOMMENDED reading: RS-7/RS-8 are provider-input-preparation stages — they resolve *which* goal and *which* strategy govern the upcoming Provider Execution, consuming the terminal IES. They create no records and mutate nothing.
3. **Perspective Execution vs Initial Working Set (RS-3/RS-4).** RT-P3 produces the Initial Working Set as its primary discriminator effect. RECOMMENDED reading: RS-3 and RS-4 are one responsibility surface split for ownership clarity — RS-3 is the *execution* (RT-P1..P9), RS-4 is its *working-set effect* (RT-P3 + DG-06 routed item "Initial Working Set Materialisation").

### D1.3 D1 finding

DG-10's task is **integration and boundary-drawing**: bind nine closed determinations, two ratified runtime-contract lists (RT-P, RT), the A-3 output chain and the DG-09 visibility inputs into one executable stage model, and draw the governance boundary so that the runtime provably cannot promote, decide, widen or mutate. No new semantic mechanism is introduced.

---

## D2 — Runtime Stage Model (DG10-D2) — DG10-Q2, Q3, Q4

### D2.1 The sixteen stages, reconciled

Classification per commission §5: Required / Optional / Replay / Persisted / Transient. "Persisted" = a durable record is created; "Replay" = the stage re-executes during replay from recorded inputs.

| RS | Stage | Class | Owner contract |
|---|---|---|---|
| RS-1 | Invocation | Required · Transient | Caller surface under DP-ID-E attribution; DP-ID-G Surface/Operation |
| RS-2 | Understanding Event Creation | Required · **Persisted** | DP-UE-A 19-field contract; WS-B-4 materialisation obligation |
| RS-3 | Perspective Execution | Required · Transient | RT-P1..RT-P9 (DG-06 §14) |
| RS-4 | Initial Working Set Construction | Required · Transient | RT-P3; DG-09 C-1/C-2; DG-06 routed item |
| RS-5 | Lens Chain Execution | Required · Transient | RT-1..RT-9 (DG-07 D6); flow type per DP-L5 |
| RS-6 | Interpretive Eligibility Set | Required · Transient | DP-L1/DP-L2 accumulation; RT-2/RT-3 |
| RS-7 | Reasoning Goal Resolution | Required · Transient | Provider-input preparation (D1.2 item 2) |
| RS-8 | Understanding Strategy Resolution | Required · Transient | Provider-input preparation; DP-7=B bounded semantics |
| RS-9 | Provider Execution | Required · Transient (output captured) | DP-ID-C provider identity = provenance |
| RS-10 | Understanding Result | Required · **Transient record** (machine-readable, IA-05-AC6) | Materialised by runtime; not a persisted artefact |
| RS-11 | Derived Assertion Proposal Generation | Required · Transient | DA-1/DA-2 (DG-04 ADDENDUM-01) |
| RS-12 | Understanding Event Completion | Required · **Persisted (immutable)** | DG-03 §9; DA-3 boundary |
| RS-13 | Derived Assertion Candidate Construction | Required · Persisted-by-containment | DA-3; DP-DA-B identity-by-containment |
| RS-14 | Engram Construction | Required · **Persisted (Engram Candidate)** | A-3; AD-14-ENGRAM-1; DP-UE-F |
| RS-15 | Governance Handoff | Required · Runtime terminal boundary | Runtime emits candidates; governance receives them |
| RS-16 | Promotion Decision | Governance-owned · **Outside the runtime** | DP-DA-C Governed Promotion; A-3 terminal Engram |

**Optional execution variants** (stage set unchanged; composition varies):
- **Flow-type variation** at RS-5 (DP-L5 six types; Federated and Engram Rehydration per DG-07 — Rehydration inherits its sources' visibility envelope, DG-09 D6 item 5).
- **Multi-Result execution** at RS-9/RS-10 (IA-05-AC12 — results need not be aggregated initially).
- **Escalation/abort branches** at any stage (SD-7; D13).
- **Re-evaluation entry** (DP-3=B): a governed re-evaluation re-enters at RS-1 with its own Event — it is not a separate runtime mode (SD-5).

**Replay-only execution:** every stage RS-2..RS-15 is replayable from the completed Event's recorded inputs (D5). RS-16 is never replayed by the runtime — governance decisions are historical records, not runtime recomputations (DP-V9: retired/completed records stay auditable, never re-decided).

### D2.2 Stage inputs and outputs (DG10-Q3, Q4)

| RS | Enters | Exits |
|---|---|---|
| RS-1 | Authenticated invocation request, attribution set | UE request (RS-2 input) |
| RS-2 | Request + attribution + determinism profile | **Understanding Event (persisted, mutable-until-completion)** |
| RS-3 | Driving Perspective (declared, never inferred — RT-P1), Event | Intent establishment, PWC derivation, guardrail envelope, provenance fields |
| RS-4 | Admitted artefacts only (C-1/C-2); discovery-side inputs (RT-1 posture at ingest) | Initial Working Set |
| RS-5 | IWS, recorded Lens Chain (order + versions + modes; DP-L3), flow type | Per-lens accumulated state, conflict record, execution provenance |
| RS-6 | Candidate Set + accumulated lens state | Terminal IES (previous contributions remain visible; nothing silently discarded — DP-L2) |
| RS-7 | Terminal IES, action intent | Resolved Reasoning Goal |
| RS-8 | Resolved goal, DP-7=B bounded strategy semantics | Strategy + Provider Input Package |
| RS-9 | Provider Input Package | Raw provider output (captured under full attribution) |
| RS-10 | Provider output | Structured Understanding Result (IA-05-AC6) |
| RS-11 | Provider/reasoning output | Derived Assertion **Proposals** (no identity — DA-2) |
| RS-12 | Result + proposals + provenance | **Completed Event (immutable)**; Understanding Confidence fixed on Event (DP-UE-D) |
| RS-13 | Completed Event + Result | Derived Assertion **Candidates** (identity-by-containment — DA-3) |
| RS-14 | Event + Result + Candidates + lineage inputs | **Engram Candidate** (persisted; content inherited — DP-V5/C-3) |
| RS-15 | Engram Candidate + DA Candidates | Governance Handoff package (candidates only) |
| RS-16 | Handoff package (governance side) | Promoted FA-ASSERTION and/or accepted Engram — by governance, never by the runtime |

### D2.3 Participation map (DG10-Q5)

| Concern | Participates at | Binding clause |
|---|---|---|
| **Perspective** | RS-3 (RT-P1..P9), RS-4 (RT-P3), provenance on RS-2/RS-12/RS-14 (RT-P6) | DP-P1..P10; Singular Attribution DP-P9 |
| **Lens** | RS-5, RS-6, conflict record and provenance on RS-12/RS-14 (RT-6) | DP-L1..L10; RT-1..RT-9 |
| **Confidence** | RS-3 (PWC, action-scoped — DP-P6), RS-5 (consumed as constraints — DP-L8), RS-8 (DP-7=B), RS-9/RS-10 (Understanding Confidence recommendation — DP-6=HYBRID), RS-12/RS-14 (UC carriage — DP-UE-D), threshold constraints select never modify (T-1..T-5) | CONF doctrine; never decides |
| **Visibility** | RS-4 admission boundary (C-1/C-2), every output (C-3), withholding disclosure (C-4), record posture (C-5) | DP-V1..V10; runtime never determines visibility |
| **Identity / Attribution** | RS-1 (attribution set), every stage (DP-ID-E), provider identity as provenance (DP-ID-C), Event = execution identity (§10) | DP-ID-A..H |
| **Signals** | RS-2 (carriage field per DP-UE-C/SIG-12), RS-12 (signals recorded on completion) | SIG-1..12; WS-B-4 contract work |
| **Derived Assertions** | RS-11 (proposals), RS-13 (candidates), RS-16 (promotion — governance side) | DA-1..DA-5; DP-DA-A..H |

### D2.4 D2 finding

The 16-stage model is internally consistent with A-3 once the Engram Candidate reconciliation (D1.2 item 1) is adopted. Every stage has a ratified owner contract; no stage requires new semantics. The runtime's terminal boundary is RS-15 — RS-16 belongs to governance.

---

## D3 — Runtime State Model (DG10-D3) — DG10-Q8

### D3.1 State classes

| State class | Lifetime | Carried by |
|---|---|---|
| Invocation context | Transient (RS-1) | Attribution set, request identity |
| Event record | **Persisted** — mutable until RS-12, immutable after | Lattice |
| Perspective execution state | Transient (RS-3) | Intent, PWC derivation (action-scoped lifetime per DP-P6), guardrail envelope |
| Initial Working Set | Transient (RS-4) | Admitted artefacts + emphasis fields (working-set visibility emphasis only — DG-09 §12) |
| IES (per-lens accumulated state) | Transient, accumulating (RS-5/RS-6) | Per-lens contributions; previous lenses remain visible (DP-L2) |
| Conflict record | Transient during execution, **recorded on the Event at RS-12** | RT-5; ADR-0123 D5 outcomes |
| Provider Input Package | Transient (RS-8) | Goal, strategy, constraints |
| Provider output capture | Transient but **fully recorded into the Event at RS-12** (replay requires it) | RS-9 |
| Understanding Result | Transient record (machine-readable, IA-05-AC6) — discarded after construction; the Event preserves the value (DP-UE-D rationale) | RS-10 |
| DA Proposals | Transient, no identity (DA-2) | RS-11 |
| DA Candidates | Persisted-by-containment (RS-13) | Contained in construction inputs; addressable through parent (DP-DA-B) |
| Engram Candidate | **Persisted** (RS-14) | Lattice; carries UC (DP-UE-D) |
| Governance handoff package | Transient at the boundary (RS-15) | Candidates only |

### D3.2 Persisted artefacts of a complete understanding action

Exactly three durable record kinds leave a completed action, plus governance-created records:

1. **The Understanding Event** — immutable execution record (DG-03 §9).
2. **The Engram Candidate** — persisted construction output awaiting governance (A-3; AD-14-ENGRAM-1).
3. **Contained DA Candidates** — identity-by-containment within construction inputs (DP-DA-B).

Everything else — IWS, IES, PWC, provider captures in flight, proposals, the Understanding Result itself — is transient and **recoverable only by replay from the Event**. This is the D13 finding operationalised: persisting on the immutable Event preserves what the transient result would otherwise lose (DG-03 pack DP-UE-D rationale, verified L104–110).

### D3.3 D3 finding

The runtime state model requires **no new state mechanism**: transient state lives inside the action, durable state lives in the three ratified record kinds, and the Event is the reconstruction source for everything transient.

---

## D4 — Runtime Provenance Model (DG10-D4)

Every stage records provenance under DP-ID-E (Requested By / Executed By / Reviewed By / Approved By / Provider Identity / Determinism Profile — mandatory, no anonymous operation):

1. **Invocation provenance** (RS-1): full attribution set; the operation is a Surface/Operation under DP-ID-G.
2. **Event provenance** (RS-2/RS-12): the 19-field contract carries Driving Perspective + Perspective Contributors (RT-P6; Singular Attribution DP-P9), Lens Chain provenance (order, versions, composition modes, flow type — RT-6, DP-L3/L10), determinism profile, signal carriage (DP-UE-C/SIG-12).
3. **Provider provenance** (RS-9): Provider Identity and Determinism Profile are provenance, never registry identity (DP-ID-C); output captured without bypassing governance (RAT-5 posture).
4. **Construction provenance** (RS-14): full lineage — Understanding Event, Engram, Input Assertions, Input Relationships, Input Engrams as available (DP-DA-F); lens chain and perspective provenance carried onto the Engram (RT-P6, RT-6).
5. **Governance provenance** (RS-16, governance-owned): promotion and Engram acceptance are governance acts recorded by governance, not by the runtime.

**D4 finding:** provenance is a per-stage obligation with a single landing point — the immutable Event at RS-12, extended by lineage at RS-14. Nothing else needs new provenance machinery.

---

## D5 — Replay Model (DG10-D5) — DG10-Q9, Q10

### D5.1 What is replayable

The completed Understanding Event is the replay record (DP-UE-B: addressable, discoverable, replayable, auditable). Replay inputs are the Event's recorded provenance: inputs, attribution, driving Perspective (versioned — RT-P6), Lens Chain (order + versions + modes + flow type — F:6 §13 Replay Inputs via RT-6), determinism profile, provider captures, signals, conflict record and Understanding Confidence.

### D5.2 Replay execution

Replay reconstructs transient state (IWS, IES, provider input package, result, candidates) from recorded inputs only and re-executes RS-3..RS-13 under **Replay Mode**: outputs are compared against the recorded outcome and classified per the D14 outcome model (RO-1..RO-5). Replay **never mutates history**: divergence produces new Events (via governance), never edits to completed records (MUT; DP-V9).

### D5.3 What makes two executions "the same execution" (DG10-Q10)

RECOMMENDED: same recorded replay inputs — same inputs, same Event attribution, same chain order/versions/modes/flow type, same determinism profile — constitute the *same execution* for replay comparison. Whether the *same understanding* was reproduced is a comparison outcome (D14 RP-1/RP-2), not a precondition.

### D5.4 D5 finding

Replay is an Event-anchored reconstruction capability, not a second runtime. One runtime, two modes: production and replay.

---

## D6 — Runtime Guarantees (DG10-D6) — DG10-Q6

These must always hold, at every stage, in every mode:

| # | Guarantee | Grounding |
|---|---|---|
| G-R1 | The Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation order is never reordered by any runtime plane | DG-09 §14; C-1 |
| G-R2 | The IES is constructed only from admitted artefacts and accumulates — never transforms, never silently discards | C-2; DP-L2 |
| G-R3 | Lens Chain Order is deterministic; unordered chains fail closed | DP-L3 |
| G-R4 | Confidence is consumed, never mutated — no stage adjusts Canonical Confidence; PWC is action-scoped derivation | DP-L8; DP-P6; CONF doctrine |
| G-R5 | Understanding proposes; it never promotes, decides or creates authoritative knowledge | DA-5; DG-07 DP-L10; commission ADDENDUM-02 invariants |
| G-R6 | No Understanding Event = no Engram creation | DP-UE-F |
| G-R7 | No runtime output exceeds its inputs' visibility envelope | DP-V5; C-3 |
| G-R8 | Mandatory attribution at every stage; no anonymous operation | DP-ID-E; C-6 |
| G-R9 | The runtime consumes visibility; it never determines, widens or bypasses it | DP-V10; C-1..C-6 |
| G-R10 | Failures never mutate Knowledge, Confidence, Engrams or Assertions; recovery is New Events / Replay / Governance only | ADDENDUM-03 |
| G-R11 | Completed Events are immutable; corrections are new Events | DG-03 §9; MUT |
| G-R12 | Singular attribution per Event: one driving Perspective or explicit None | DP-P9 |

---

## D7 — Runtime Prohibitions (DG10-D7) — DG10-Q7

The runtime shall never:

1. **Promote knowledge** — promotion is governance-owned (RS-16 outside the runtime; DP-DA-C).
2. **Authorise change by confidence** — confidence influences, proposes, never decides (CONF; DP-DA-D).
3. **Bypass visibility** — no addressing form, scope value or rehydration path widens admission (DP-V8; C-1).
4. **Bypass governance** — the terminal boundary is the Handoff (RS-15); no completion path skips it (ADDENDUM-03).
5. **Invent results or skip stages** — the runtime fails honestly (ADDENDUM-03 Authority Intent).
6. **Mutate records** — no stage mutates Knowledge, Confidence, Engrams or Assertions (MUT; DP-DA-G; G-R10).
7. **Exercise Perspective prohibitions** — no knowledge mutation, content rewrite, canonical-confidence mutation, lens-weight authority, visibility widening, discovery self-authorisation (X-1..X-9 bind the runtime's Perspective stage).
8. **Exercise Lens prohibitions** — no mutation of Fact Status, Canonical Confidence, vocabulary, trust, decay or preference values (RT-4; DP-L9).
9. **Self-authorise** — governance scope (Allowed Lens Chains, Confidence Thresholds, Authority Requirements, Scope field) is consumed, never authored (RT-7; RT-P7; DP-P10).
10. **Persist the Engram directly** — the Engram materialises through governance (A-3; D1.2 item 1).

---

## D8 — Provider Participation Model (DG10-D8)

1. **Participation window:** RS-9 (execution) and RS-10 (result materialisation) only. The provider never touches RS-13..RS-16.
2. **Identity:** provider execution identity is provenance (Provider Identity + Determinism Profile), never registry identity (DP-ID-C).
3. **Confidence posture:** the provider may *supply* Understanding Confidence; admission *validates*; policy *constrains*; understanding may *recommend* (DP-6=HYBRID). No unilateral confidence authority exists anywhere in the pipeline.
4. **Capture discipline:** raw output is captured under full attribution and recorded into the Event at RS-12 — without capture there is no replay, and without the Event there is no Engram (DP-UE-F).
5. **Determinism boundary (grounds DP-R4):** provider stages may be non-deterministic; the Determinism Profile records the declared posture, and divergence is classified by the replay outcome model (D14) rather than denied.
6. **Governance discipline:** provider output is captured *without bypassing governance* — the provider sees only the Provider Input Package (RS-8 output) and returns only what RS-10 materialises; it never receives or returns governance artefacts.

---

## D9 — Runtime Sequence Diagrams (DG10-D9)

**Delivered as DG10-D12** per commission ADDENDUM-02 (ADDENDUM-02 supersedes the single-diagram D9 with the canonical seven-diagram set). See D12.

---

## D10 — Recommended Authority Determination (DG10-D10)

**RECOMMENDED determination text for AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01.** All ten dispositions are RECOMMENDED Option A (adopt as recommended). Each is corpus-grounded; none reopens a closed gate.

| DP | Question | RECOMMENDED |
|---|---|---|
| **DP-R1** | Runtime structure | **A** — the sixteen-stage model (D2) as reconciled with A-3: RS-14 produces the Engram Candidate; RS-15 is the runtime terminal boundary; RS-16 is governance-owned and outside the runtime. |
| **DP-R2** | Execution identity | **A** — the Understanding Event is the execution identity (identity-bearing execution artefact); Understanding itself is a process with no identity (DG-08 §10). |
| **DP-R3** | Replay semantics | **A** — the completed Event is the replay record; replay reconstructs transient state from recorded inputs only and never mutates history (D5). |
| **DP-R4** | Determinism boundaries | **A** — lens-chain order, versions, modes and flow type are deterministic by construction (DP-L3); provider stages are bounded by the recorded Determinism Profile; divergence is classified, not denied (D14). |
| **DP-R5** | Provider involvement | **A** — provider participates at RS-9/RS-10 only, under provenance identity, DP-6=HYBRID confidence posture, full capture discipline (D8). |
| **DP-R6** | Derived Assertion generation point | **A** — proposals may be generated during Understanding execution (DA-1/DA-2); candidates exist only at Event completion (DA-3); promotion is governed and never automatic (DP-DA-C). |
| **DP-R7** | Engram generation point | **A** — Engram Construction (RS-14) follows Event completion and produces the Engram Candidate; no Event = no Engram (DP-UE-F); the Engram materialises through governance (A-3). |
| **DP-R8** | Governance handoff boundary | **A** — RS-15 is the runtime's terminal boundary: the runtime emits candidates, governance receives them; the runtime never persists the Engram or promotes assertions. |
| **DP-R9** | Re-evaluation runtime participation | **A** — re-evaluation re-enters through the ordinary pipeline at RS-1 under its own governed authorisation (DP-3=B: confidence deltas may create Re-Evaluation Candidates; governance remains required); no separate runtime mode. |
| **DP-R10** | Runtime invariants | **A** — the twelve guarantees G-R1..G-R12 (D6) bind every stage in every mode. |

**Foundational interpretive invariant** (restated as ratified, DG-07 disposition §14): *The IES is accumulated. The Lens Chain interprets. Understanding generates. Governance decides. Lattice persists.*

---

## D11 — Runtime Stage Ownership Matrix (DG10-D11, ADDENDUM-01)

| Stage | Owner | Inputs | Outputs | Mutable? | Persisted? | Creates records? | Replayable? | Downstream dependents (RSO-6) |
|---|---|---|---|---|---|---|---|---|
| RS-1 Invocation | Owning-system caller surface (DP-ID-G Surface/Operation) | Authenticated request + attribution | UE request | No | No | No | No (replay starts from the Event) | RS-2 |
| RS-2 Understanding Event Creation | Understanding Runtime (event materialisation) | UE request, attribution, determinism profile, signal carriage | Understanding Event (mutable until completion) | **Yes, until RS-12 only** | **Yes** | **Yes — FA-UNDERSTANDING-EVENT** | It *is* the replay source | All (RS-3..RS-16) |
| RS-3 Perspective Execution | Perspective Runtime (RT-P1..P9) | Driving Perspective (declared), Event | Intent, PWC, guardrail envelope, provenance | No | No | No | Yes (RS replay) | RS-4, RS-5, RS-12 |
| RS-4 Initial Working Set | Perspective Runtime (RT-P3) + runtime materialisation | Admitted artefacts only (C-1/C-2) | Initial Working Set | No | No | No | Yes | RS-5 |
| RS-5 Lens Chain Execution | Lens Runtime (RT-1..RT-9) | IWS, recorded chain, flow type | Per-lens state, conflict record, execution provenance | No | No | No | Yes | RS-6, RS-12 |
| RS-6 IES | Lens Runtime (RT-2/RT-3) | Candidate Set + accumulated state | Terminal IES | No (accumulation only, DP-L2) | No | No | Yes | RS-7, RS-8 |
| RS-7 Reasoning Goal Resolution | Understanding Runtime | Terminal IES, action intent | Resolved Reasoning Goal | No | No | No | Yes | RS-8 |
| RS-8 Understanding Strategy Resolution | Understanding Runtime | Resolved goal (DP-7=B semantics) | Strategy + Provider Input Package | No | No | No | Yes | RS-9 |
| RS-9 Provider Execution | Understanding Provider (supervised) | Provider Input Package | Raw provider output (captured) | No | Captured into Event at RS-12 | No | Yes (from capture) | RS-10, RS-11 |
| RS-10 Understanding Result | Understanding Runtime | Provider output | Structured Understanding Result (IA-05-AC6) | No | **No — transient record** | No | Yes | RS-11, RS-12, RS-13 |
| RS-11 DA Proposal Generation | Provider/reasoning output under runtime supervision | Result, provider/reasoning output | DA Proposals (no identity — DA-2) | No | No | **No** (proposals create nothing) | Yes | RS-12 (proposal record), RS-13 |
| RS-12 Understanding Event Completion | Understanding Runtime | Result + proposals + provenance + UC | **Immutable Event**; DA-3 boundary | **No — immutable after this stage** | **Yes** | Completes the Event record | Source of all replay | RS-13, RS-14, replay |
| RS-13 DA Candidate Construction | Understanding Runtime | Completed Event + Result | DA Candidates (identity-by-containment) | No | Persisted-by-containment | No independent record (DP-DA-B) | Yes | RS-14, RS-15 |
| RS-14 Engram Construction | Understanding Runtime + construction machinery | Event + Result + Candidates + lineage inputs | **Engram Candidate** (A-3; carries UC per DP-UE-D) | No | **Yes** | **Yes — Engram Candidate** | Yes | RS-15 |
| RS-15 Governance Handoff | Understanding Runtime → Owning-System Governance | Engram Candidate + DA Candidates | Handoff package (candidates only) | No | No | No | n/a (boundary) | RS-16 |
| RS-16 Promotion Decision | **Owning-System Governance** (outside the runtime) | Handoff package | Promoted FA-ASSERTION and/or accepted Engram | Governance-owned | Via governance records | **Yes — FA-ASSERTION / Engram (governance-created)** | Never re-run by runtime (DP-V9) | Knowledge estate |

**RSO mandatory questions:**
- **RSO-1 Ownership:** stated per row; the two interpretive stages carry ratified contracts (RT-P1..P9; RT-1..RT-9).
- **RSO-2 Mutability:** only RS-2 mutates state, and only until RS-12; after completion nothing in the runtime mutates anything.
- **RSO-3 Record creation:** RS-2 (Event), RS-14 (Engram Candidate); RS-13 persists only by containment; RS-16 creates records but is governance-owned.
- **RSO-4 Replayability:** every stage RS-3..RS-14 replays from Event-recorded inputs; RS-1 is not replayed; RS-16 is never re-run by the runtime.
- **RSO-5 Persistence:** RS-2, RS-14 (plus RS-13 by containment). The Understanding Result is deliberately transient (D3.2).
- **RSO-6 Dependencies:** stated per row; the critical chain is RS-12 → RS-13 → RS-14 → RS-15 → RS-16 (DA-3 boundary through governance).

---

## D12 — Canonical Runtime Sequence Diagrams (DG10-D12, ADDENDUM-02)

Every diagram below identifies **Actors**, **Artefacts**, **Persisted Records**, **Transient State**, **Governance Boundaries** and **Promotion Boundaries**, and visually demonstrates the ratified invariant *Understanding may propose · Governance may decide · Lattice persists* — and never depicts understanding promoting knowledge, confidence authorising change, lens execution bypassing visibility, or runtime bypassing governance.

### SD-1 — Nominal Understanding Flow

Actors: Caller, Understanding Runtime, Perspective Runtime, Lens Chain, Provider, Owning-System Governance, Lattice. Artefacts: UE request, Understanding Event, Initial Working Set, IES, Provider Input Package, Understanding Result, DA Proposals, DA Candidates, Engram Candidate. Persisted: Understanding Event (RS-2/RS-12), Engram Candidate (RS-14). Transient: IWS, IES, PWC, provider captures in flight, Result, Proposals. Governance boundary: RS-15 Handoff. Promotion boundary: RS-16 (governance side only).

```mermaid
sequenceDiagram
    participant C as Caller
    participant R as Understanding Runtime
    participant P as Perspective Runtime
    participant L as Lens Chain
    participant V as Provider
    participant G as Owning-System Governance
    participant S as Lattice - Persistence

    C->>R: Authenticated invocation with attribution - RS-1
    R->>S: Create Understanding Event - RS-2, persisted, DP-UE-A contract
    R->>P: Execute driving Perspective - RS-3, RT-P1..P9
    P->>P: Initial Working Set from admitted artefacts only - RS-4, C-1/C-2
    R->>L: Execute Lens Chain in recorded order - RS-5, DP-L3
    L->>L: Accumulate IES per lens, never transform - RS-6, DP-L2
    R->>R: Resolve Reasoning Goal and Strategy - RS-7, RS-8
    R->>V: Provider Input Package - RS-9
    V-->>R: Provider output captured under full attribution
    R->>R: Materialise Understanding Result - RS-10, transient, IA-05-AC6
    R->>R: Derived Assertion Proposals appear - RS-11, DA-1/DA-2, no identity
    R->>S: Complete Understanding Event - RS-12, immutable, UC fixed per DP-UE-D
    R->>R: Construct DA Candidates - RS-13, DA-3 boundary
    R->>S: Engram Construction produces Engram Candidate - RS-14, no Event means no Engram, DP-UE-F
    R->>G: Governance Handoff, candidates only - RS-15, runtime terminal boundary
    G->>S: Governance decides Engram acceptance and promotion - RS-16, outside runtime
    Note over C,S: Understanding may propose. Governance may decide. Lattice persists.
```

### SD-2 — Derived Assertion Production

Actors: Runtime, Event, Candidate, Governance, Lattice. Artefacts: Proposals, Candidates, FA-ASSERTION. Persisted: Event, Candidates (by containment), Assertion (governance-created). Transient: proposals during execution. Governance boundary: Governed Promotion. Promotion boundary: the only knowledge-creation point in the estate.

```mermaid
sequenceDiagram
    participant R as Understanding Runtime
    participant E as Understanding Event - persisted immutable
    participant C as Derived Assertion Candidate
    participant G as Owning-System Governance
    participant S as Lattice - Persistence

    Note over R: During execution, DA-1/DA-2 - proposals appear in provider and reasoning output, with no identity, lifecycle, addressability or governance standing
    R->>E: Understanding Event completes - RS-12
    E->>C: Result materialised into Engram construction inputs - RS-13, DA-3, proposal becomes Candidate
    Note over C: Candidate is identity-by-containment - DP-DA-B, visibility by containment - DP-V6
    R->>C: Engram Construction consumes candidates - RS-14
    C->>G: Governance Handoff - RS-15
    G->>S: Governed Promotion - RS-16, explicit, auditable, never automatic, never confidence-driven or threshold-driven, DP-DA-C
    S->>S: FA-ASSERTION created, Engram never mutated - DP-DA-G, additional knowledge not replacement
```

### SD-3 — Engram Construction Flow

Actors: Event, Runtime, Lattice, Governance. Artefacts: Event, Result, Candidates, lineage records, Engram Candidate, Engram. Persisted: Event, Engram Candidate; Engram by governance. Transient: lineage assembly. Governance boundary: Engram acceptance. Promotion boundary: none at this diagram — Engram acceptance is governance, promotion is SD-2.

```mermaid
sequenceDiagram
    participant E as Understanding Event - immutable
    participant R as Understanding Runtime
    participant S as Lattice - Persistence
    participant G as Owning-System Governance

    E->>R: Event + Understanding Result + DA Candidates - RS-13/RS-14 inputs
    R->>R: Lineage assembly - Event, inputs, assertions, relationships, engrams as available, DP-DA-F
    R->>R: Confidence copied at construction, Event copy authoritative - DP-UE-D, DP-6 HYBRID posture
    R->>S: Engram Candidate persisted - A-3, AD-14-ENGRAM-1 contract
    Note over R,S: Engram content inherited from the input visibility envelope, never wider - DP-V5, C-3
    R->>G: Governance Handoff - RS-15
    G->>S: Governance accepts the Engram - A-3 terminal Engram, the runtime never persists the Engram itself
```

### SD-4 — Replay Flow

Actors: Replay Requester, Lattice, Runtime (Replay Mode), Governance. Artefacts: historical Event, replay inputs, reconstructed transient state, comparison outcome. Persisted: the historical Event (read-only). Transient: all reconstructed state. Governance boundary: DIVERGED/ESCALATED route to governance. Promotion boundary: none — replay never promotes.

```mermaid
sequenceDiagram
    participant C as Replay Requester
    participant S as Lattice - Historical Event
    participant R as Understanding Runtime - Replay Mode
    participant G as Owning-System Governance

    C->>S: Replay request for a historical Event - addressable and replayable, DP-UE-B
    S->>R: Event record and replay inputs - chain order, versions, modes, flow type, determinism profile
    R->>R: Reconstruct transient state from recorded inputs only - D5.2
    R->>R: Compare reconstructed outcome against recorded outcome - D14
    alt Identical
        R-->>C: REPRODUCED - RO-1
    else Semantically equivalent
        R-->>C: EQUIVALENT - RO-2
    else Materially different
        R->>G: DIVERGED - RO-3, governance review
    else Could not complete
        R-->>C: FAILED - RO-4
    else Governance concern raised
        R->>G: ESCALATED - RO-5
    end
    Note over R,S: Replay never mutates history - divergence yields new Events via governance, never edits, MUT and DP-V9
```

### SD-5 — Re-Evaluation Flow

Actors: Trigger, Governance, Runtime, Lattice. Artefacts: Re-Evaluation Candidate, new Event, new Engram Candidate. Persisted: new Event, new Engram Candidate; prior history untouched. Transient: everything in the new action. Governance boundary: authorisation in, handoff out. Promotion boundary: governance decides on the new artefacts.

```mermaid
sequenceDiagram
    participant T as Governed Trigger
    participant G as Owning-System Governance
    participant R as Understanding Runtime
    participant S as Lattice - Persistence

    T->>G: Re-Evaluation Candidate created, confidence delta beyond thresholds - DP-3 B, never auto-executed
    G->>R: Governed re-evaluation authorisation - DP-R9
    R->>S: New Understanding Event via the ordinary pipeline - RS-1..RS-12
    R->>S: New Result and new Engram Candidate - RS-13/RS-14
    R->>G: Governance Handoff - RS-15
    G->>S: Governance decides on the new artefacts, history preserved - supersession not mutation, MUT, DP-DA-H
```

### SD-6 — Confidence-Aware Runtime Flow

Actors: Perspective Runtime, Lens Chain, Provider, Runtime, Governance. Artefacts: PWC derivation, confidence constraints, Understanding Confidence, selection outcome. Persisted: UC on Event and Engram Candidate (DP-UE-D). Transient: PWC (action-scoped). Governance boundary: confidence informs governance expectations, never decides. Promotion boundary: promotion never confidence-driven (DP-DA-C).

```mermaid
sequenceDiagram
    participant P as Perspective Runtime
    participant L as Lens Chain
    participant V as Provider
    participant R as Understanding Runtime
    participant G as Owning-System Governance

    P->>P: PWC derived per action - RT-P3, action-scoped derivation, never stored Canonical Confidence mutation, DP-P6
    L->>L: Confidence consumed as selection constraints only - DP-L8
    V->>R: Provider output with Understanding Confidence supplied - DP-6 HYBRID, producer supplies, admission validates, policy constrains
    R->>R: Candidate selection under threshold constraints - T-1..T-5 select, never modify
    R->>G: Confidence influences and proposes only, never decides - CONF doctrine, DP-DA-D
    Note over G: Promotion is never confidence-driven or threshold-driven - DP-DA-C
```

### SD-7 — Failure and Escalation Flow

Actors: Runtime, Governance, Lattice. Artefacts: failure record, Event state, escalation record. Persisted: whatever the Event holds at failure point (never falsified). Transient: in-flight state (discarded). Governance boundary: escalation routes. Promotion boundary: none — failures never promote.

```mermaid
sequenceDiagram
    participant R as Understanding Runtime
    participant G as Owning-System Governance
    participant S as Lattice - Persistence

    R->>R: Stage failure detected - D13 failure classes
    alt Retryable
        R->>R: Bounded retry within stage - FRR-2, no record mutation
    else Non-retryable but recoverable
        R->>S: Abort with Event state as recorded - FRR-3, recovery via a new Understanding Event
    else Governance-relevant
        R->>G: Escalation route - FRR-5, protected conflict or governance review
    end
    R->>S: Failures never mutate Knowledge, Confidence, Engrams or Assertions - ADDENDUM-03 binding constraints
    Note over R: The runtime fails honestly - it never invents results, skips stages, bypasses governance or bypasses visibility
```

---

## D13 — Failure, Retry and Recovery Matrix (DG10-D13, ADDENDUM-03)

### D13.1 Per-stage matrix

| Stage | Failure Modes | Retryable | Recovery Method | Escalation Route |
|---|---|---|---|---|
| RS-1 Invocation | **Input Failure** (malformed request); **Identity Failure** (missing attribution — DP-ID-E) | No (request-level) | Correct request; new invocation | Caller surface error; no Event created |
| RS-2 Event Creation | Input Failure; **Construction Failure** (contract violation); Identity Failure | Yes (deterministic construction) | Re-attempt creation before completion | Runtime abort; nothing persisted on repeated failure |
| RS-3 Perspective Execution | Identity Failure (no driving Perspective / ambiguous attribution — DP-P9); **Lens Failure** (invalid chain reference) | Yes (deterministic read) | Re-resolve Perspective reference | Escalate if attribution cannot be established |
| RS-4 IWS Construction | **Visibility Failure** (admission cannot be confirmed — C-1/C-2); Discovery Failure | **No — fail closed** | New Event with corrected inputs | Content-free denial disclosure (C-4); never degraded admission |
| RS-5 Lens Chain Execution | Lens Failure (lens error); Input Failure; Identity Failure (unattributed lens — RT-6) | Per-lens bounded retry within stage | Abort chain; Event records reached state | ADR-0124 D4 Escalate/Abort classes (RT-5) |
| RS-6 IES | Lens Failure (accumulation inconsistency) | No (accumulation is ordered — DP-L3) | New Event; replay from recorded chain | Escalate on repeated chain failure |
| RS-7 Reasoning Goal Resolution | Input Failure (no resolvable goal) | Yes (deterministic resolution) | New Event with corrected intent | Escalate if goal unresolvable |
| RS-8 Strategy Resolution | Input Failure; **Confidence Failure** (constraints unsatisfiable) | Yes (deterministic) | New Event with corrected strategy/threshold posture | Escalate to governance if constraints contradictory |
| RS-9 Provider Execution | **Provider Failure** (unavailable/errored); Confidence Failure (UC unsupplyable) | Bounded retry per Determinism Profile | New Event; capture state recorded | Escalate per provider contract; never fabricate output |
| RS-10 Result Materialisation | Construction Failure (output not IA-05-AC6-conformant) | Yes (materialisation is deterministic) | Re-materialise from capture | Escalate on persistent non-conformance |
| RS-11 DA Proposal Generation | Construction Failure (proposal extraction) | Yes (extraction from capture) | Re-extract from recorded capture | Escalate on extraction defect |
| RS-12 Event Completion | Construction Failure (provenance incomplete — cannot complete honestly) | **No — completion is the immutability boundary** | Event remains uncompleted; new Event after repair | Escalate: an incomplete Event must not be force-completed |
| RS-13 DA Candidate Construction | Construction Failure | Yes (from Event + capture) | Reconstruct from Event | Escalate on Event/replay inconsistency |
| RS-14 Engram Construction | Construction Failure (lineage incomplete — DP-DA-F); Visibility Failure (envelope violation — C-3) | **No** (a candidate must never be built on incomplete lineage) | New Event; no Engram Candidate persisted | Escalate: envelope violation is a governance concern |
| RS-15 Governance Handoff | **Governance Failure** (handoff not accepted) | Yes (idempotent handoff) | Re-deliver candidate package | Dwell in candidate state; governance owns resolution |
| RS-16 Promotion Decision | Governance Failure (governance-side) | Governance-owned | Governance procedure | n/a — outside the runtime |

### D13.2 Mandatory failure-class coverage (FRR ground)

All ten ADDENDUM-03 classes are covered above: Input (RS-1/2/5/7/8), Identity (RS-1/3/5), Visibility (RS-4/14), Discovery (RS-4), Lens (RS-3/5/6), Provider (RS-9), Confidence (RS-8/9), Governance (RS-15/16), Replay (D14 RO-4 + D5.2), Construction (RS-2/10/11/12/13/14).

### D13.3 Mandatory questions

- **FRR-1 What constitutes failure?** Any stage unable to produce its contracted output honestly — including inability to confirm visibility admission, incomplete attribution, or incomplete lineage. A stage that cannot proceed without inventing, skipping or bypassing is in failure (ADDENDUM-03 Authority Intent).
- **FRR-2 What failures are retryable?** Deterministic, side-effect-free re-executions within a stage (construction, resolution, extraction) and bounded per-lens retries. Admission, completion and construction-with-lineage failures are not retryable in place.
- **FRR-3 What failures require a new Understanding Event?** Any failure after observable execution state exists that cannot be repaired within the stage: visibility fail-closed outcomes, chain failures, provider failures, completion failures, construction failures. Recovery is a new Event — never a mutation of the failed one (G-R10/G-R11).
- **FRR-4 When must execution abort?** When a stage cannot confirm its preconditions (admission, attribution, lineage) or when retry bounds are exhausted. Abort records the Event's honest state and stops; it never degrades into a partial completion.
- **FRR-5 When must execution escalate?** Protected conflicts (RT-5), envelope violations (C-3), attribution failures, governance non-acceptance, and replay outcomes RO-3/RO-5 (D14).

### D13.4 Binding constraints (restated as binding)

Runtime failures shall never mutate Knowledge, Confidence, Engrams or Assertions directly. Recovery occurs through New Events, Replay and Governance only.

---

## D14 — Replay Outcome Model (DG10-D14, ADDENDUM-04)

### D14.1 Outcome classes

| RO | Class | Conditions | Outcome |
|---|---|---|---|
| RO-1 | Identical Replay | Inputs same · Runtime same · Output same | **REPRODUCED** |
| RO-2 | Equivalent Replay | Inputs same · Output semantically equivalent · Different runtime artefacts | **EQUIVALENT** |
| RO-3 | Divergent Replay | Inputs same · Materially different outputs | **DIVERGED** |
| RO-4 | Failed Replay | Replay could not complete | **FAILED** |
| RO-5 | Escalated Replay | Replay generated a governance concern | **ESCALATED** |

The outcome space is closed: every replay terminates in exactly one of RO-1..RO-5. Deterministic stages (RS-3..RS-8, RS-10..RS-14) should replay to RO-1; divergence concentrates at provider-bounded stages (RS-9), consistent with DP-R4's determinism boundary.

### D14.2 Mandatory questions

- **RP-1 What constitutes "same execution"?** Same recorded replay inputs (D5.3): same inputs, attribution, chain order/versions/modes/flow type, determinism profile. RECOMMENDED as stated; the comparison classes decide whether the *understanding* was reproduced.
- **RP-2 What constitutes "same understanding"?** RO-1 or RO-2 at outcome classification. Semantic equivalence is judged by comparison of the reconstructed outcome against the recorded outcome — the corpus provides no numeric equivalence metric (**SILENT**); RECOMMENDED that equivalence criteria be defined as governance-owned thresholds under WS-D/WS-E implementation, never runtime-intuition.
- **RP-3 How much divergence is acceptable?** RO-2 is acceptable-without-escalation; RO-3 is never silently acceptable — it routes to governance review. Numeric divergence bounds: **SILENT** in the corpus; RECOMMENDED as governance-owned thresholds (T-3/T-4 nomination posture), never confidence-driven and never runtime-decided.
- **RP-4 When does divergence require a new Engram?** When the diverged outcome would materially change Engram content or candidates: the correction path is a new Understanding Event producing a new Engram Candidate (supersession, not mutation — MUT; DP-DA-H). The original Event and Engram remain untouched.
- **RP-5 When does divergence require governance review?** Every RO-3 and RO-5 outcome. Additionally, any RO-2 outcome whose equivalence classification itself is uncertain escalates rather than guesses.

### D14.3 D14 finding

Replay is auditable, explainable and classifiable by construction: the Event holds the recorded outcome; the runtime holds the comparison; governance owns every non-reproduced consequence. Nothing is left to implementation intuition.

---

## D15 — Runtime Acceptance Test Matrix (DG10-D15, ADDENDUM-05)

### D15.1 Per-stage acceptance tests

| Stage | Acceptance Test | Evidence Required | Pass Criteria |
|---|---|---|---|
| RAT-1 Invocation (RS-1) | Authenticated invocation creates a valid Understanding Event request | Invocation transcript with attribution set | Valid request formed; no Event created without full attribution (DP-ID-E) |
| RAT-2 Event Creation (RS-2) | Event identity, provenance, attribution, determinism all materialised correctly | Persisted Event record vs 19-field contract | All DP-UE-A fields present; placeholder absent (DP-UE-E); signal carriage present (DP-UE-C) |
| RAT-3 Perspective Execution (RS-3) | Initial Working Set changes consistently with the driving Perspective | IWS before/after across declared Perspectives (RT-P3) | Changes consistent with P-1..P-7; no X-1..X-9 violation; singular attribution holds (DP-P9) |
| RAT-4 Lens Chain Execution (RS-5/RS-6) | IES evolves according to ordered lens execution | Per-lens accumulation transcript; unordered-chain negative test | Order-sensitive accumulation (DP-L2); unordered chains fail closed (DP-L3); confidence consumed never mutated (DP-L8) |
| RAT-5 Provider Execution (RS-9) | Provider output captured without bypassing governance | Capture record + attribution | Full capture under DP-ID-C provenance posture; no governance artefact exposure |
| RAT-6 DA Proposals (RS-11) | Proposals appear; no assertions created | RS-11 output inspection | Proposals carry no identity/addressability (DA-2); no FA-ASSERTION created at RS-11 |
| RAT-7 Event Completion (RS-12) | Final event state becomes immutable | Pre/post-completion mutation attempts | Post-completion writes rejected; Event immutable (DG-03 §9) |
| RAT-8 Engram Construction (RS-14) | Engram lineage, attribution, references remain complete | Engram Candidate record | DP-DA-F lineage complete; no Event = no Engram enforced (DP-UE-F); content within envelope (DP-V5/C-3) |
| RAT-9 Governance Handoff (RS-15) | Runtime produces candidates; governance receives candidates | Handoff transcript | Candidates only; runtime emits nothing beyond the handoff package |
| RAT-10 Promotion Decision (RS-16) | Governance, not runtime, creates knowledge | Promotion audit trail | FA-ASSERTION created by governance act; runtime has no promotion capability; promotion never confidence/threshold-driven (DP-DA-C) |

### D15.2 End-to-end tests

- **RAT-E2E-1 Nominal Understanding Flow:** Invocation → Event → Perspective → Lens → Understanding → Candidate → Engram → Governance → Assertion, demonstrated with actual runtime artefacts — the SD-1/SD-2 chain executed end-to-end with every persisted record inspectable.
- **RAT-E2E-2 Replay Flow:** Reproduction (RO-1), Equivalence (RO-2), Divergence (RO-3), Escalation (RO-5) demonstrated using the D14 outcome model — each outcome class exercised and classified.

No runtime stage is accepted into ECOS-F:15 implementation without its corresponding acceptance test defined here.

---

## What this pack does not do

- **Does not implement.** WS-C (Perspective/Lens execution), WS-D (Understanding Generation/Engram Production) and WS-F (Services/Surfaces) own implementation; this pack is their runtime contract (AC-DG10-8).
- **Does not define confidence computation** — WS-B-1 owns the formalisation (IA-07-O2 discharged, COND-B1-A..D active); threshold *values* remain governance-owned.
- **Does not amend the register.** Required register/contract work is already routed: Understanding Confidence carriage and signal carriage are WS-B-4/DG-03 DP-UE-C/DP-UE-D contract matters; the FA-PERSPECTIVE/FA-LENS Supersedes register revision act (D1 DP-A) remains pending and does not affect execution semantics (DG-07 RT-8 handoff constraint carried); the `generation: active` reconciliation (DP-UE-G) proceeds through register maintenance, not this pack.
- **Does not reopen any closed gate.** All nine determinations are consumed as fixed inputs (header table). Where commission text and ratified doctrine differ (D1.2 items 1–3), reconciliations are stated RECOMMENDED for Authority disposition — nothing silently resolved.
- **Does not define new record classes.** The ratified model Event → Candidates → Governance → Assertion/Engram is sufficient (DG-04 §11 posture).
- **Does not resolve IA-05-O1..O4 open items** — they travel as named WS-D work items (ADDENDUM-01 annex, DG-10 row).
- **Does not present the Understanding Layer as realised.** Everything here is determination-grade; COND-CLOSE-3 discipline holds.

---

## Acceptance criteria self-check (AC-DG10-1..8)

| AC | Criterion | Status |
|---|---|---|
| AC-DG10-1 | Every runtime stage has an owner | Yes — D11 ownership matrix, all sixteen stages |
| AC-DG10-2 | Every stage has defined inputs | Yes — D2.2 |
| AC-DG10-3 | Every stage has defined outputs | Yes — D2.2 |
| AC-DG10-4 | Replayability is defined | Yes — D5, D14 (D11 RSO-4 per stage) |
| AC-DG10-5 | Determinism requirements are defined | Yes — DP-R4; D8 item 5; D14 RO concentration |
| AC-DG10-6 | No runtime stage contradicts any closed gate | Yes — D6 guarantees are restatements of closed-gate clauses; D1.2 tensions disclosed as RECOMMENDED, none adopted by this pack alone |
| AC-DG10-7 | Implementable without further semantic discovery | Yes — every stage carries a ratified contract (RT-P, RT, DP-UE, DP-DA) or a RECOMMENDED disposition awaiting only Authority selection; SILENT areas (equivalence metrics, divergence bounds) are routed to governance-owned thresholds, not discovery |
| AC-DG10-8 | All remaining workstreams have a runtime contract to consume | Yes — WS-C consumes RS-3/RS-4/RS-5/RS-6; WS-D consumes RS-7..RS-14; WS-E consumes SD-5/re-evaluation and threshold nomination; WS-F consumes the surface contracts (RS-1, RS-15, withholding disclosures C-4) |
