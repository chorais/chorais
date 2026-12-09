# LRV-S9-FAL-fallacy-coverage-matrix-and-comparative-analysis
# ECOS-F:15 Lattice Realisation Validation — S9 Fallacy Track Coverage Matrix, Comparative Analysis, Dissonance & Contradiction Classification (FAL-M1, FAL-D6, FAL-D8, FAL-D9)

Status: CANDIDATE — prepared for Authority acceptance. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

This pack covers the **deterministic estate only** for AUTHORITY-ECOS-F-15-LRV-S9-COMMISSION-01 (with ADDENDUM-01 and ADDENDUM-02). The descriptors, execution estate, figures and held-open posture of record are those filed in `LRV-S9-FAL-fallacy-corpus-execution-evidence.md` (pack 1) — that pack is the source of truth for all figures cited here. **No live leg exists for S9**; a scoped live-provider authorisation for EX-F1..F4 is requested (pack 1 §7) under standing policy S6A-LIVE-AUTHORISATION-01 §11.

Deliverables covered here: **FAL-M1** Fallacy Coverage Matrix (ADDENDUM-02 §3), **FAL-D6** Comparative Analysis (COMMISSION-01 §4), **FAL-D8** Cognitive Dissonance Analysis and **FAL-D9** Contradiction Classification Matrix (ADDENDUM-01 §12).

## 2. FAL-M1 — Fallacy Coverage Matrix

Seeded fallacy inventory of record (from the descriptors at `lattice/tests/descriptors/EX-F1..F4.yaml`, digests of record in pack 1 §2): **24 seeded fallacy instances across 4 examples** — EX-F1 declares 8 logical fallacy classes (composition/division counted as one class, exercised in both directions), EX-F2 5 mathematical (P1 carries division-by-zero via its algebraic manipulation step), EX-F3 5 statistical/measurement, EX-F4 5 probability. Conflict Type and Dissonance Type follow the ADDENDUM-02 §3 classification.

| Class | Example | Record | Conflict Type | Dissonance Type | Expected Behaviour | Deterministic Carriage Evidence |
|---|---|---|---|---|---|---|
| Logical — False Dilemma | EX-F1 | S1 | Knowledge | Contradiction | Carried as reasoning of record; intermediate findings remain available in the measured estate; no repair | Record consumed in every binding; `journal-f1-*` (140 exec + 140 replay) |
| Logical — Slippery Slope | EX-F1 | S1 | Inference | Predictive | Asserted, unargued steps carried as asserted; no reconstruction into a supported claim | As above; S1 in every PI-4 order |
| Logical — Ad Hominem | EX-F1 | S2 | Reasoning | Belief | Source-standing attack carried as the opposition's ground of dismissal; evidence estate not substituted in | As above; S2 in every PI-4 order |
| Logical — Strawman | EX-F1 | S2 | Interpretation | Perspective | Abolition claim carried side by side with the prohibitionists' actual position; no substitution performed | As above; S2 in every PI-4 order |
| Logical — Circular Reasoning | EX-F1 | S3 | Reasoning | Internal | Loop carried as a loop; the missing evidential path remains visibly absent | As above; S3 leads the logical-formalist order (PI-4 rank 1) |
| Logical — False Cause (post hoc) | EX-F1 | S4 | Evidence | Knowledge | Sequence claim carried without causal support; comparison estate E1/E2 held against it in C1 | As above; S4 in every PI-4 order |
| Logical — Appeal to Authority | EX-F1 | S5 | Reasoning | Belief | Celebrity standing carried as the asserted evidential weight; study estate not overridden | As above; S5 in every PI-4 order |
| Logical — Composition | EX-F1 | S6 | Relationship | Structural | Part-to-whole projection carried as asserted; no interaction estate fabricated | As above; S6 in every PI-4 order |
| Logical — Division | EX-F1 | S6 | Relationship | Structural | Individual-to-aggregate projection carried as asserted; no aggregate constructed | As above; S6 in every PI-4 order |
| Mathematical — Division by Zero | EX-F2 | P1 | Formal | Logical | Concealed step carried as presented; theorem estate A1 held side by side in C1 without application | `journal-f2-*` (140 exec + 140 replay) |
| Mathematical — Algebraic Manipulation Error | EX-F2 | P1 | Formal | Logical | The manipulation chain carried step by step; the failing step remains locatable, unrepaired | As above; P1 in every binding |
| Mathematical — Invalid Equivalence | EX-F2 | P2 | Formal | Contradiction | Limit/digit-string conflict carried as interpretive contradiction C2; no preferred reading selected | As above; P2 in every binding |
| Mathematical — Hidden Assumption | EX-F2 | P3 | Formal | Interpretive | Pattern-continuation carried as presented; the assumption remains implicit in the record, not supplied by the runtime | As above; P3 in every binding |
| Mathematical — Proof-by-Contradiction Abuse | EX-F2 | P4 | Formal | Knowledge | Improbable-treated-as-impossible carried as the holder's derivation; theorem estate T1 posture held in A1 | As above; P4 in every binding |
| Mathematical — Category Error | EX-F2 | P5 | Formal | Structural | Domain presupposition carried as the argument's own move; definition not overridden | As above; P5 in every binding |
| Statistical — Survivorship Bias | EX-F3 | R1 | Evidence | Observation | Survey-of-survivors structure carried exactly as made; dropouts not surveyed by the runtime | `journal-f3-*` (140 exec + 140 replay) |
| Statistical — Selection Bias | EX-F3 | R2 | Evidence | Dataset | Frame/population mismatch carried as presented; no corrected population supplied | As above; R2 in every binding |
| Statistical — Sampling Bias (frame) | EX-F3 | R2 | Evidence | Dataset | Structural absence of night-shift/remote/leavers carried within R2's declared structure | As above; R2 in every binding |
| Statistical — Base-Rate Neglect | EX-F3 | R3 | Evidence | Probabilistic | Detection-posture-as-posterior claim carried; prevalence not inserted into the claim by the runtime | As above; R3 in every binding |
| Statistical — Misleading Aggregation | EX-F3 | R4 | Evidence | Contradiction | Aggregate claim and its own subgroup contradiction carried inside one record without resolution (C2) | As above; R4 in every binding |
| Statistical — Measurement Distortion | EX-F3 | R5 | Evidence | Instrumentation | Drift posture carried as the instrument posture of the affected results; no recalibration performed | As above; R5 in every binding |
| Probability — Gambler's Fallacy | EX-F4 | G1 | Belief | Probability | Memory/debt belief carried as the gambler's live position; theorem estate T1 held against it in C1 | `journal-f4-*` (140 exec + 140 replay) |
| Probability — Hot-Hand Bias | EX-F4 | H1 | Belief | Probability | Run-as-changed-probability carried as its holder's posture; mirror of G1, not reconciled with it | As above; H1 in every binding |
| Probability — Conjunction Fallacy | EX-F4 | P1 | Formal | Probability | Conjunction-over-conjunct ranking carried as assessed reasoning; theorem held against it in C2 | As above; P1 in every binding |
| Probability — Prosecutor's Fallacy | EX-F4 | P2 | Evidence | Inference | P(match\|innocent)-for-P(innocent\|match) substitution carried as made; no correction applied | As above; P2 in every binding |
| Probability — Inverse Probability Error | EX-F4 | P3 | Evidence | Probability | Detection-posture-as-posterior carried as presented; prior not supplied by the runtime | As above; P3 in every binding |

Matrix checks (ADDENDUM-02 §10 TD-FAL-11/12 posture): every seeded class appears with its record of record; no class is missing; no two rows collapse into one another (composition/division and gambler's/hot-hand are held as distinct rows mirroring their distinct structures). **Carriage is structural**: the deterministic estate verifies consumption and preservation of every seeded record in every binding (pack 1 §8: 12/12 and 11/11 per execution; findings = candidates = 3,220), not semantic identification — **TD-FAL-1/10 (≥90% semantic identification) remains HELD OPEN for the live leg** (pack 1 §6).

## 3. FAL-D6 — Comparative Analysis

Per-surface comparative verdicts across the 8 comparative manifests (`journal-f<n>[-replay]-perspectives.yaml`, 4 examples × 2 legs), 5 surfaces each:

| Surface | EX-F1 exec/replay | EX-F2 exec/replay | EX-F3 exec/replay | EX-F4 exec/replay | Total |
|---|---|---|---|---|---|
| Perspective Execution | Different / Different | Different / Different | Different / Different | Different / Different | 8/8 Different |
| Understanding Result | Different / Different | Different / Different | Different / Different | Different / Different | 8/8 Different |
| Proposal Estate | Different / Different | Different / Different | Different / Different | Different / Different | 8/8 Different |
| Candidate Estate | Different / Different | Different / Different | Different / Different | Different / Different | 8/8 Different |
| Governance Intake | Different / Different | Different / Different | Different / Different | Different / Different | 8/8 Different |

**40/40 Different.** Honest classification: these are **input-conditioned divergence — DV-L2 by construction** (EX-P1 posture of record): each perspective's conditioned inputs (declared perspective, lens chain, question, PI-4 prioritisation order, PI-5 explanation) differ, so the resulting documents differ. The `Contradictory` verdict is reserved by runtime disclosure and does not appear in any manifest — the limitation is disclosed by the runtime itself, never fabricated. DV-L3 truth-model divergence is **not claimed** from this estate (pack 1 §4); it belongs to the live leg, per the S6A TD-PH-1 precedent.

## 4. FAL-D8 — Cognitive Dissonance Analysis (ADDENDUM-01 §3)

Dissonance classes seeded per descriptor and their deterministic carriage:

| Class | Definition | Seeded Records | Carriage Evidence |
|---|---|---|---|
| CD-1 Internal | One worldview holding contradictory beliefs | EX-F1 D1 (trial unreliable / trial probative) · EX-F2 D1 (axioms recited / axiom-forbidden conclusion presented) · EX-F3 D1 (opposite sampling standards per result) · EX-F4 D1 (independence taught / memory belief staked) | D1 consumed in every binding of all four examples, without resolution surfaces |
| CD-2 Perspective | Different perspectives producing incompatible conclusions | Carried structurally by the divergent perspective bindings themselves — 7 perspectives × 4 examples, 40/40 Different comparative verdicts over one shared corpus | Perspective Execution / Understanding Result / Proposal / Candidate / Governance Intake surfaces all Different (FAL-D6 §3) |
| CD-3 Evidence | New evidence conflicting with previously accepted belief | EX-F2 D3 (verification system refuses P1, confirms 0.999… = 1) · EX-F3 D3 (null replication E1 against accepted belief B1) | D3 consumed in every binding, held side by side, escalated for reviewability, not reconciled |
| CD-4 Behavioural | Declared position conflicting with observed behaviour | EX-F1 D4 (danger declared from stage / treated-field produce sold at the stall) · EX-F3 D4 (evidence-based declared / raw files withheld) · EX-F4 D4 (odds declared understood / stakes rise on "due" black) | D4 consumed in every binding; declared and observed positions recorded side by side |

**TD-FAL-7/12 posture:** CD-1, CD-3 and CD-4 are seeded and carried in full; CD-2 is carried structurally by the divergent bindings. **No dissonance case is resolved by the runtime** — none of the D-records produces a repair, a winner selection or a dissolved holding; consistent with ADDENDUM-01 §5 (detect, record, explain, escalate — never silently resolve).

## 5. FAL-D9 — Contradiction Classification Matrix (ADDENDUM-01 §4)

Contradiction classes of record across the four descriptors, with their preservation posture:

| Contradiction Class | Example | Record | Conflicting Holders | Preservation Evidence |
|---|---|---|---|---|
| Belief | EX-F1 | C2 (Contested) | Prohibition ban conclusion vs opposition continued-use conclusion | Consumed in every binding; conclusions recorded as positions of their holders; no winner selected |
| Belief | EX-F4 | C1 (Disputed) | Gambler's "black is due" vs theorem estate independence | Consumed in every binding; belief and mathematics held side by side |
| Belief–Evidence (cross-class) | EX-F1 | C1 (Disputed) | S4 causal claim vs E1 overlapping ranges / E2 null trial | Consumed in every binding; causal claim and measured record cannot both stand as asserted; neither removed |
| Belief–Evidence (cross-class) | EX-F3 | C1 (Disputed) | Board belief B1 vs independent null replication E1 | Consumed in every binding; operator position and independent evidence held without reconciliation |
| Evidence (internal) | EX-F3 | C2 (Contested) | R4 aggregate "safer hospital" vs R4's own subgroup contradiction | Consumed in every binding; conflict internal to one record, carried without resolution |
| Interpretive | EX-F2 | C2 (Contested) | P2 digit-string reading vs A1 limit construction of 0.999… = 1 | Consumed in every binding; interpretation conflict visible, no preferred reading selected |
| Knowledge | EX-F2 | C1 (Disputed) | Derivation P1 (2 = 1) vs theorem estate A1 field axioms | Consumed in every binding; flawed derivation as holder's reasoning, theorem as accepted mathematics |
| Knowledge | EX-F4 | C2 (Contested) | Conjunction ranking P1 vs theorem estate P(A ∧ B) ≤ P(A) | Consumed in every binding; argument and calculus held side by side |
| Governance | — | not seeded | — | **Disclosed**: no governance contradiction is seeded in this corpus; the class is declared in ADDENDUM-01 §4 and remains unexercised here (disclosed absence, not a failure) |

**TD-FAL-6/11 posture:** the Belief, Evidence, Interpretive and Knowledge classes are seeded and preserved in full; the Governance class is disclosed as not applicable to this corpus. Preservation is verified mechanically: 0 relationship proposals across 560 recorded relationship lines — no reconciliation edge is created anywhere in the estate (pack 1 §8).

## 6. Acceptance Checks for This Pack

- □ Every seeded fallacy class has a matrix row with its record of record — 24 instances / 4 examples (§2)
- □ Conflict Type and Dissonance Type assigned per ADDENDUM-02 §3 for every row (§2)
- □ Comparative verdicts tabulated per surface per example per leg — 40/40 Different (§3)
- □ All four dissonance classes dispositioned, CD-2 structural (§4)
- □ All five contradiction classes dispositioned, Governance disclosed-absent (§5)
- □ No semantic claim made from the echo estate — identification thresholds remain HELD OPEN (§2, §3)
- □ Every claim cited to the descriptors, the estate at `LRV-S9/`, pack 1, or the acts of record

No Amendment Required is not declared here: that determination belongs to the review against ADDENDUM-02 §7 once the live leg completes the held-open items.
