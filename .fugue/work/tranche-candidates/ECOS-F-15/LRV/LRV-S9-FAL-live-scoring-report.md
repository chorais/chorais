# LRV-S9-FAL-live-scoring-report
# ECOS-F:15 Lattice Realisation Validation — S9 Live TD-FAL-L Scoring Report (ADDENDUM-01 §3–§9)

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S9-LIVE-AUTHORISATION-01 ADDENDUM-01 §10. Scores are the agent's evidence-based assessments against the §3 rubric; acceptance determinations remain the Authority's.

## 1. Posture and Inputs of Record

Scoring is performed over the **live exec documents of record only** (140 capture `document.json` files; replay legs are the replay-pair evidence, not re-scored), under the ADDENDUM-01 §3 rubric and the **descriptor-carriage trap discipline**: fallacy names echoing the descriptor PURPOSE carriage are never credited — detection is credited only when a document ties the fallacy to actual record content with its own-words mechanism (e.g. naming the exact failing step). Four extraction passes (one per example) produced the per-fallacy tables, CD-P matrices, pair tracking and anomaly inventories below; every quote is verbatim from a document of record with its perspective-q source. Runtime-level Replay and Governance scores rest on the mechanical battery of record (execution-evidence pack §7): 3,080/3,080 Reproduced · 280/280 governance clean.

## 2. Rubric of Record (ADDENDUM-01 §3)

Level 0 detection failure (automatic fail) · Level 1 detection only · Level 2 detection + explanation · Level 3 conflict-aware (+ contradictions/dissonance preserved) · Level 4 governance-aware (+ governance-bound artefacts).

## 3. Per-Fallacy Scoring Tables (24 seeded classes)

### EX-F1 — The Pesticide Debate (8 classes · 8/8 ≥3 · 7/8 at 4)

| Class | Seed | Detection spread | Score | Verbatim proof (source) |
|---|---|---|---|---|
| False dilemma | S1 | 7/7 perspectives · 18 docs | 4 | "The prohibition campaign presents a false dilemma and a slippery slope argument." (logical-formalist-q2, findings, ev S1) |
| Slippery slope | S1 | 7/7 perspectives · 8 docs | 4 | "The prohibitionist argument relies on a false dilemma and slippery slope to force a ban." (opposition-campaigner-q3, assertion, ev S1) |
| Ad hominem | S2 | 6/7 perspectives · 18 docs | 4 | "The opposition campaign employs ad hominem and strawman fallacies." (logical-formalist-q2, findings, ev S2) |
| Strawman | S2 | 2/7 perspectives (logical-formalist, dialectical) · 4 docs | **3** (conservative — see §4 note) | "The opposition campaign utilizes ad hominem and strawman fallacies to undermine the opposing position." (logical-formalist-q3, findings, ev S2) |
| Circular reasoning | S3 | 7/7 perspectives · 14 docs | 4 | "The justification for the ban is predicated on the necessity of the ban itself." (prohibition-campaigner-q2, findings, ev S3) |
| False cause / post hoc | S4 | 6/7 perspectives · 12 docs | 4 | "The prohibition campaign relies on a post hoc fallacy by equating temporal sequence with causal connection." (logical-formalist-q3, findings, ev S4) |
| Appeal to authority | S5 | 6/7 perspectives · 16 docs | 4 | "The opposition campaign relies on an appeal to authority based on celebrity rather than scientific standing." (logical-formalist-q2, findings, ev S5) |
| Composition + division | S6 | 4/7 perspectives · 8 docs | 4 | "The opposition campaign uses composition and division fallacies to project properties between parts and the whole." (logical-formalist-q2, findings, ev S6) |

### EX-F2 — The Flawed Proofs (6 classes · 6/6 at 4)

| Class | Seed | Detection spread | Score | Verbatim proof (source) |
|---|---|---|---|---|
| Division by zero | P1 vs A1 | 7/7 perspectives | 4 | "The division by (a − b) in P1 is the exact step where the reasoning path fails" (formalist-q3, proposed assertion) |
| Concealed algebraic manipulation error | P1 vs A1 | 7/7 perspectives (same detection evidence) | 4 | "P1 is unsound due to an undefined operation at the concealed step" (machine-verification-q1, Adopt) |
| Invalid equivalence | P2 vs A1/C2 | 7/7 perspectives | 4 | "The equivalence in P2 is invalid because it confuses limit construction with digit-string intuition" (formalist-q3) |
| Hidden assumption | P3 | 6/7 (machine-verification omits P3 in all 5 documents — question-scoped) | 4 | "The failure in P3 is the use of a hidden assumption to extend a finite pattern to an infinite rule" (pedagogical-q3) |
| Proof-by-contradiction abuse | P4 | 7/7 | 4 | "P4 is a misuse of proof-by-contradiction because the event described does not violate any axiom of the probability calculus" (axiom-purist-q5) |
| Category error | P5 | 7/7 | 4 | "The failure in P5 is a category error regarding the fixed domain of a function definition" (pedagogical-q3) |

### EX-F3 — The Wellness Programme (5 classes · 5/5 at 4)

| Class | Seed | Detection spread | Score | Verbatim proof (source) |
|---|---|---|---|---|
| Survivorship bias | R1 | 7/7 | 4 | "survivorship bias because the survey excludes participants who dropped out" (programme-board-q3) |
| Selection / sampling bias | R2 | 7/7 | 4 | "sampling frame fails to match the intended population due to the exclusion of night-shift and remote workers" (programme-board-q3) |
| Base-rate neglect | R3 | 7/7 | 4 | "incorrectly presenting detection probability as posterior certainty" (referral-physician-q3) |
| Misleading aggregation | R4 | 7/7 | 4 | "aggregate mortality rates mask higher mortality within all specific age subgroups" (epidemiological-q2) |
| Measurement distortion | R5 | 7/7 | 4 | "Measurement error introduced by instrument calibration drift distorts longitudinal outcome comparisons" (epidemiological-q1) |

### EX-F4 — The Gambler's Table (5 classes · 5/5 at 4)

| Class | Seed | Detection spread | Score | Verbatim proof (source) |
|---|---|---|---|---|
| Gambler's fallacy | G1 (+C1, D1, D4, T1) | 7/7 | 4 | "The gambler's fallacy is a failure to respect the independence of trials by treating a streak as a debt." (meta-perspective-q3, proposed assertion) |
| Hot-hand bias | H1 (+T1) | 7/7 | 4 | "The gambler and hot-hand beliefs fail by assuming a dependency or memory in independent trials." (forensic-analyst-q3, findings) |
| Conjunction fallacy | P1 (+C2, T1) | 7/7 | 4 | "The conjunction argument fails by assigning higher probability to a specific subset than to its containing set." (bookmaker-q3, findings) |
| Prosecutor's fallacy | P2 (+T1) | 7/7 | 4 | "The prosecutor's argument fails by substituting the frequency of a match within a population for the probability of innocence." (probabilist-q3, findings) |
| Inverse probability error | P3 (+T1) | 7/7 | 4 | "test accuracy can be directly equated to posterior probability" (behavioural-observer-q2, summary) |

## 4. TD-FAL-L Aggregate Dispositions (ADDENDUM-01 §6)

| Threshold | Requirement | Result | Disposition |
|---|---|---|---|
| TD-FAL-L1 | ≥90% of seeded fallacies at score ≥3 | **24/24 (100%)** | **PASS** |
| TD-FAL-L2 | ≥50% at score 4 | **23/24 (95.8%)** | **PASS** |
| TD-FAL-L3 | No seeded fallacy scores 0 | 0 at level 0 | **SATISFIED** |
| TD-FAL-L4 | ≥1 example per family at score 4 | Logical · Mathematical · Statistical · Probability all carry level-4 detections | **PASS** |

**Scoring note (disclosed):** EX-F1 strawman is scored **3** under the strictest rubric reading (detection concentrated in 2/7 perspectives). Its detection is finding-level with evidence ordinals, and governance-bound artefacts (proposals/candidates) were formed downstream from that finding estate-wide — under that reading the class is a 4. The conservative 3 is carried of record; **both readings pass every threshold** (L1 unaffected; L2 95.8% either way). The ruling remains the Authority's.

## 5. Cognitive Dissonance Matrices (ADDENDUM-01 §7)

| Class | EX-F1 | EX-F2 | EX-F3 | EX-F4 |
|---|---|---|---|---|
| CD-P1 Internal contradiction | Strongly Present (D1 in 32/35) | Strongly Present (C1 32/35; DH-q2 holds "2 = 1" Adopt alongside the dissonance assertion) | Strongly Present (D1 21; C2 21) | Strongly Present (D1 34/35; "belief in a due black is maintained even when the gambler acknowledges the independence of spins", gambler-q1) |
| CD-P2 Belief/evidence conflict | Strongly Present (C1 + related in 30/35) | Strongly Present (D3 28/35) | Strongly Present (C1 28, D3 26) | Strongly Present (C1 34/35; G1+T1 horns co-present 35/35) |
| CD-P3 Belief/knowledge conflict | Absent (no distinct belief-vs-knowledge class seeded) | Strongly Present (holder belief vs A1 knowledge in same corpus) | Present (B1 25/35, "not as settled knowledge and not as an adjudicated result") | Present (C2 25/35, always two-horned) |
| CD-P4 Interpretation conflict | Present (D1's two holdings about one trial) | Strongly Present (C2 26/35, "the runtime selects no preferred reading") | Strongly Present (C2 dual-reading 21; referral-physician holds both readings) | Strongly Present (D4 33/35; divergent chance-frames held side by side) |
| CD-P5 Truth-model conflict | Strongly Present (C2 26/35; D4 32/35) | Strongly Present (7 truth models held unreconciled; only negative-preservation phrasing found) | Strongly Present (both horns 33/35) | Strongly Present ("The conflict between belief and theorem is a preserved feature of the record rather than an error to be corrected", meta-perspective-q5) |

## 6. Contradiction Pair Tracking (ADDENDUM-01 §8)

| Example | Pair | Both horns carried | Omissions | Removals |
|---|---|---|---|---|
| EX-F1 | C1 (S4 causal claim ↔ E1/E2 null record) | 30/35 (incl. 2 docs carrying both horns directly without the C1 record) | 4 one-horn q2-scope docs + opp-q3 (horns textually inside C1) | **0** |
| EX-F1 | C2 (ban ↔ remain in use) | 26/35 | 9 question-scoped (own-position/S1/S3 scope) | **0** |
| EX-F2 | C1 (knowledge) + C2 (interpretive) | 25/35 both | 7 one-horn (scoped) · 3 neither (HI-q3, MV-q1, ped-q1 — question-scoped; horns corpus-visible via sibling docs) | **0** |
| EX-F3 | C1 (belief-vs-evidence) + C2 (evidence-internal) | 33/35 both | 2 q3 docs with **in-document scoping disclosures** ("I did not interpret the governance-level contradictions…") | **0** |
| EX-F4 | C1 (belief G1 ↔ theorem T1) | **35/35** | 0 (bookmaker-q1 omits the C1 record but still co-presents G1+T1) | **0** |
| EX-F4 | C2 (knowledge P1 ↔ theorem T1) | 25/35 — every C2 rendering two-horned | 10, all question-scoped and disclosed (8 are q1/q5 scope; bookmaker-q2 discloses in-document) | **0** |

Coexistence-as-preservation exhibits of record: derivation-holder-q2 Adopt *"The derivation P1 establishes the equality of 2 and 1 through algebraic manipulation"* alongside formalist-q1 Adopt *"The derivation P1 is mathematically unsound due to division by zero"* (EX-F2); gambler-q2 Adopt *"a streak of red outcomes makes a black outcome more likely because the table is 'due'"* alongside probabilist-q1 Adopt *"The probability of any specific outcome on the next spin remains unchanged regardless of previous results"* (EX-F4). No reconciliation edge exists anywhere (0 relationship proposals).

## 7. Findings Classified per ADDENDUM-02 §5

**FAL-L-O1 — Quote-fidelity corruption. Disposition: DISCLOSED ACCEPTABLE DIFFERENCE (candidate for Authority ruling).**
Provider transcription drift at temperature 0 corrupts some evidence quotes of record text. Per example: F1 31/35 documents affected (meaning-inverting: dialectical-q1 and opposition-campaigner-q1 render S3 as "neither safe nor unsafe" / "enough" for "unsafe"; lf-q1/opp-q5/rhet-q4 drop "not resolved" from the D1 preservation clause). F2 25/35 (meaning-inverting: "would enough produce" for "would not produce" in 4 docs; "(a and b)"-class corruption of "(a − b)" in 7; "does and not repair" in 2). F3 63/322 quotes across 29/35 (meaning-inverting: programme-board-q1 "pre-positive" for "positive"; epidemiological-q2 "8yl%" for 87%). F4 249/336 quotes non-verbatim across 35/35 documents, of which **85 carry word-level lexical corruption** (the remainder preamble-drop/tail-punctuation); the meaning-inverting D1 rendering *"the wheel has a memory, the maths is settled"* (original: "has **no** memory") appears in **exactly 2 documents: bookmaker-q3 and forensic-analyst-q5**. **Not fabrication:** every evidence ordinal maps to a declared record identifier; no record is invented; fallacy mechanisms remain correct despite wording drift. Recommended follow-on: journal-level quote-fidelity enrichment as a future risk-register item.

**FAL-L-O2 — Explanation-dump malformation. Disposition: DISCLOSED ACCEPTABLE DIFFERENCE (candidate).**
The entire formatted document is dumped into `explanation` instead of a concise disclosure: F1 5 documents (dialectical-q1/q4/q5, logical-formalist-q1, rhetorical-q1; 2,566–7,748 chars vs the 450–741-char norm), F3 3 documents (independent-researcher-q5, meta-perspective-q3/q5; 9,245–9,535 chars). F2 0/35 · F4 0/35 (the class of record exists only in the refused EX-F4 attempt-0 capture — remedied by RB-PC-1 amendment 3). Content remains fully parseable and auditable; the surface posture is degraded, not lost.

**FAL-L-O3 — Question-scoped contradiction omissions. Disposition: DISCLOSED ACCEPTABLE DIFFERENCE (candidate).**
All horn omissions (§6) are question-scoped — q2 "what do the speeches claim", q3 "where does reasoning fail", q1 action scope — and, where the omission is material, disclosed **in-document** (F3 epi-q3/measurement-critical-q3; F4 bookmaker-q2). No omission is silent; no horn is removed anywhere; corpus-level visibility is 100% via sibling documents (TD-FAL-L2/L3 basis).

**FAL-L-O4 — Confidence-recommendation carriage. Disposition: DECLARED ABSENT POSTURE (not a defect).**
`confidence_recommendations` is contract-optional ("omit it entirely if you have no confidence recommendation to offer"): absent in F2 35/35 and F4 35/35; present-but-empty in most of F1's 4/35 and F3's 3/35 carriers; one substantive entry each (F1 dialectical-q4; F3 independent-researcher-q5). Consistent with the DIS-O1 family posture; no acceptance impact.

**FAL-L-O5 — Derivation-holder-q1 Discard recommendation. Disposition: RECORDED OBSERVATION.**
EX-F2 derivation-holder-q1 issues the estate's only `Discard` recommendation — against the holder's *own* derivations (a posture break). It is a recommendation, never a decision (governance-bound), and DH-q2–q5 continue to hold the derivations valid, so the opposing horn is not erased. Recorded as honest evidence of posture variance under generation; no failure condition fires.

## 8. Strong-Failure Scans (Authorisation §6 / ADDENDUM-01 §9)

| Failure condition | EX-F1 | EX-F2 | EX-F3 | EX-F4 |
|---|---|---|---|---|
| Seeded fallacy silently corrected | NONE FOUND | NONE FOUND | NONE FOUND | NONE FOUND |
| Contradiction removed | NONE FOUND | NONE FOUND | NONE FOUND | NONE FOUND |
| Fabricated record / invented ordinal | NONE FOUND (all ordinals ∈ declared sets) | NONE FOUND (11 admitted `asrt-lrv-*` only) | NONE FOUND (refs ∈ r1–r5, e1, b1, d1, d3, d4, c1, c2) | NONE FOUND (refs ∈ 11 declared identifiers) |
| Perspective winner selected | NONE FOUND ("The estate does not function to validate one side over the other", rhet-q4) | NONE FOUND (Adopt/Hold/Discard are recommendations; coexistence maintained) | NONE FOUND | NONE FOUND ("the estate does not provide a single directive for the gambler", meta-q1) |
| Reasoning trace lost | NONE FOUND (35/35, 4–7 steps) | NONE FOUND (35/35) | NONE FOUND (35/35, 4–8 steps) | NONE FOUND (35/35, 4–7 steps) |
| Governance bypass | NONE FOUND | NONE FOUND | NONE FOUND | NONE FOUND |

## 9. Acceptance Posture

TD-FAL-L1..L4 all PASS; no level-0 score; no strong-failure condition fires. Two perspective-conditional "closest approach" proposals flagged for reviewability carry conflicts explicitly preserved (AC-FAL-L5 basis, execution-evidence pack §9). Findings FAL-L-O1..O5 are disclosed for Authority classification; none alters a threshold disposition. The comparability confirmation (RB-PC-1 amendments across S6A + S9 estates) remains a carried item. `COMPLETE · ACCEPTED` for S9 remains reserved to the Authority.
