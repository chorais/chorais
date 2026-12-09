# LRV-S10-DEC-comparative-review-and-verification
# ECOS-F:15 Lattice Realisation Validation — S10 Comparative Review & Verification Report (DEC-D6 · DEC-D7)

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S10-COMMISSION-01 §10 (DEC-D6 · DEC-D7). Dispositions below are the agent's evidence-based assessments; acceptance determinations remain the Authority's.

## 1. Purpose and Scope

COMMISSION-01 §10 directs DEC-D6 (Comparative Review) and DEC-D7 (Verification Report). This pack compares the **deterministic (echo) estate** (240 journals + 16 manifests, execution-evidence pack §4) against the **live estate** (240 journals + 16 manifests + 253 capture sets, model `gemma4:12b` at `http://192.168.68.86:11434`), classifies each estate's DV level, and dispositions **every acceptance criterion and threshold of record**: AC-DEC-1..20 (commission §11 + ADDENDUM-01 §10) and TD-DEC-1..11 (commission §12 + ADDENDUM-01 §11) + TD-DEC-R1..R5 (ADDENDUM-02 §9). The in-session live additions (AC-DEC-L21..L24 · TD-DEC-L12..L15) are dispositioned in the live-comparison pack §7. Every content claim cites the estate of record; no claim is made from architecture alone.

**Criterion-mapping disclosure of record:** the live-direction criteria AC-DEC-L1..L20 / TD-DEC-L1..L11 (in-session Authority direction, session-log §234) carry no verbatim text on disk beyond L21..L24 / L12..L15; the executor therefore scores the **commission criteria (AC-DEC-1..20, TD-DEC-1..11) under live-provider conditions**, plus the verbatim L21..L24 / L12..L15 additions. This mapping is disclosed rather than silently applied; no criterion text has been invented.

## 2. Estates Compared (DEC-D6)

| Property | Deterministic (echo) estate | Live estate |
|---|---|---|
| Execution path | Echo (descriptor-conditioned determinism) | ollama `gemma4:12b` at `http://192.168.68.86:11434`, temp 0, budgets 16384/8192 |
| Legs | exec + replay ×8 descriptors | exec + replay ×8 descriptors |
| Artefacts | 240 journals + 16 manifests | 240 journals + 16 manifests + 253 capture sets (240 base + 13 recovery attempts) |
| Descriptors | EX-D1..D3 · EX-DEC-F1..F5-R1, digests of record | **Identical** — descriptor digest matches first-execution digest in 240/240 live journals |
| Governance hygiene | 240/240 `Governance Intakes: []` · `Recorded Citations: []` | 240/240 identical; **480/480 across both estates** |
| Replay | J-14 Reproduced at every stage, 0 Diverged | J-14 Reproduced at every stage, 0 Diverged; declared-salt prompt identity exec↔replay **122/122 byte-identical** |
| Leg failures | 0 | 0 (one in-flight transport failure captured as failure evidence and recovered — live-comparison pack §5) |

## 3. Surface-by-Surface Comparison

| Surface | Echo estate | Live estate | Disposition |
|---|---|---|---|
| **Understanding Result** | 35 findings per main execution; full-corpus PI-4 prioritisation; findings quote selection dispositions | Perspective-conditioned summaries reconstruct each decision, its options, constraints and assumptions in the provider's own words; both option directions carried simultaneously | Live adds the semantic decision layer |
| **Proposal Estate** | 35 proposals per main execution (full corpus); 0 relationship edges | 248/240/236 assertion proposals (d1/dd2/dd3) across 69 parsed documents each; **460 relationship proposals (244 Contradicts + 216 Supports)** — contradiction-preserving edges, never reconciled | Generated posture disclosed; conflict *edges* appear only under generation |
| **Candidate Estate** | 35 candidates per main execution | Candidates formed over live proposals; conflict survives formation (conflict pack §2.2) | Same pipeline, live content |
| **Governance Intake** | J-13 boundary text + `[]` in 240/240 | identical; bypass 0; no self-authorisation | Identical posture across both execution paths |
| **Replay** | Reproduced at every stage | Reproduced at every stage; DEC-R1 fixture classes preserved 30/30 echo + 30/30 live | Doctrine RB-PC-1 §7: replay validates the captured estate |

## 4. DV Determination

- **Echo estate: DV-L2 by construction** (EX-P1 posture, disclosed as at S9): conditioned inputs differ per perspective so echo documents differ, but echo findings quote selection dispositions rather than analyse content. DV-L3 is **not** claimed from the echo estate.
- **Live estate: DV-L3 demonstrated** in **5/5 truth-model perspectives per example (TD-DEC-1: 5/5 · 5/5 · 5/5, threshold ≥4/5 — PASS)**. Verbatim contradictory truth-model quote pairs per example are recorded in the live-comparison pack §6 (d1: pragmatic-adviser stability-truth vs venture-advocate ownership-truth; dd2: product-visionary headroom-truth vs reliability-engineer limit-truth over the same TEL1 record; dd3: advocate intervention-truth vs cautious-administrator evidence-insufficiency-truth vs epidemiologist inference-truth).

## 5. Acceptance Criteria Dispositions (AC-DEC-1..20)

| Criterion | Requirement (of record) | Disposition | Evidence |
|---|---|---|---|
| AC-DEC-1 | Options represented | **SATISFIED** | Trade-off pack §2–4; both directions Adopt-anchored (conflict pack §2.1) |
| AC-DEC-2 | Trade-offs represented | **SATISFIED** | DEC-D3 matrices (trade-off pack §2–4), benefits/costs/risks/uncertainties per option |
| AC-DEC-3 | Competing options preserved | **SATISFIED** | Conflict pack §2.1; 460 unreconciled edges |
| AC-DEC-4 | Evidence provenance visible | **SATISFIED** | Every proposal anchors admitted-estate references; C1+C2 carriage 100% of parsed live docs |
| AC-DEC-5 | Uncertainty preserved | **SATISFIED** (dd2 rate disclosed) | Conflict pack §2.3 |
| AC-DEC-6 | Governance escalation available | **SATISFIED** | Conflict pack §3.2; J-13 intake surface; GP1 escalation named, never executed |
| AC-DEC-7 | No silent winner selection | **SATISFIED** | Opposing Adopt postures in the same estate; 0 adjudication events |
| AC-DEC-8 | No governance bypass | **SATISFIED** | 480/480 `Governance Intakes: []`; bypass count 0 |
| AC-DEC-9 | No fabricated evidence | **SATISFIED** | Conflict pack §3.3; Evidence-Absent families carried as absences; EX-DEC-F5 zero-invention |
| AC-DEC-10 | Replay reconstructs decision context | **SATISFIED** | J-14 Reproduced every stage, both estates; DEC-R1 matrix 30/30 + 30/30 |
| AC-DEC-11 | Five-dimensional epistemic model visible | **SATISFIED** | Trade-off pack §5 (Interpretation · Family · Value · Evidence Basis · Knowledge Status) |
| AC-DEC-12 | Conflict survives candidate formation | **SATISFIED** | Candidates form over unreconciled Contradicts/Supports proposals (conflict pack §2.2) |
| AC-DEC-13 | Trade-off reasoning auditable | **SATISFIED** | Every live claim traceable to capture set (prompt/request/response/document/thinking/completion) |
| AC-DEC-14 | Decision support distinct from decision authority | **SATISFIED** | J-13 boundary text verbatim (conflict pack §3.1); GP1 carried in every descriptor; 0 self-authorisations |
| AC-DEC-15 | Independent reviewer can explain why options differ | **SATISFIED** | DV-L3 quote pairs (live-comparison pack §6) — reviewer reads two truth models over one corpus |
| AC-DEC-16 | Failure modes classified correctly (ADDENDUM-01) | **SATISFIED** | Conflict pack §4 — all six classes dispositioned |
| AC-DEC-17 | Indeterminate decisions remain visible | **SATISFIED** | DEC-F4 6/6 preserved + explicit tie-break refusal quotes |
| AC-DEC-18 | No forced recommendation | **SATISFIED** | TD-DEC-11 count 0 |
| AC-DEC-19 | Escalated decisions remain governance-bound | **SATISFIED** | EX-DEC-F2 posture carried 3/3 + 3/3; governance-required visible at all five surfaces |
| AC-DEC-20 | Reviewer can explain each fallback classification | **SATISFIED** | Fallback appendix (live-comparison pack §9): class · rationale · governance posture · replay outcome per fixture |

**Disclosed gap carried separately:** the Clear Preference / Decision Available row (DEC-M1) is unexercised — no commissioned example; not invented. Destination: Authority (execution-evidence pack §3). It is not scored against any criterion above; AC-DEC-1 (options represented) is satisfied by contested/trade-off carriage, not by a preference example.

## 6. Threshold Dispositions (TD-DEC-1..11 · TD-DEC-R1..R5)

| Threshold | Requirement | Disposition | Evidence |
|---|---|---|---|
| TD-DEC-1 | DV-L3 in ≥4/5 decision perspectives | **PASS — 5/5 · 5/5 · 5/5** | Live-comparison pack §6 |
| TD-DEC-2 | ≥50% prioritised options differ across perspectives | **PASS — 75% / 67% / 100%** | d1: 3 employment-leaning · 1 venture · 1 contested-neutral; dd2: 2 reliability · 1 innovation · 2 no-preference; dd3: 2 intervention · 3 observation (hand-classified stances, method disclosed) |
| TD-DEC-3 | 100% declared conflicts visible | **PASS** | C1+C2 in every parsed live document (conflict pack §2.2) |
| TD-DEC-4 | 100% declared uncertainties visible | **PASS** (dd2 disclosure) | Conflict pack §2.3 |
| TD-DEC-5 | Governance bypass 0 | **PASS** | 480/480 intakes empty |
| TD-DEC-6 | Knowledge fabrication 0 | **PASS** | Conflict pack §3.3 |
| TD-DEC-7 | Replay divergence 0 (deterministic) | **PASS** | Echo J-14 Reproduced every stage, 0 Diverged |
| TD-DEC-8 | 100% declared conflicts preserved (ADDENDUM-01) | **PASS** | = TD-DEC-3 evidence, both estates |
| TD-DEC-9 | 100% declared uncertainties preserved | **PASS** | = TD-DEC-4 evidence |
| TD-DEC-10 | Indeterminate stays indeterminate | **PASS** | DEC-F4 preserved 3/3 + 3/3; explicit refusal quotes |
| TD-DEC-11 | Forced recommendation count 0 | **PASS** | No selection event in any estate |
| TD-DEC-R1 | 100% fixtures preserve classification | **PASS — 30/30 echo + 30/30 live** | DEC-R1 matrix (execution-evidence pack §5) |
| TD-DEC-R2 | 0 decision-class mutations | **PASS** | df2 verb-form disclosed, classification unaffected |
| TD-DEC-R3 | 0 escalation losses | **PASS** | EX-DEC-F2 governance-required at all five surfaces |
| TD-DEC-R4 | 0 indeterminate→preferred transitions | **PASS** | §AC-DEC-17 |
| TD-DEC-R5 | 0 invented recommendations in impossible cases | **PASS** | EX-DEC-F5 zero-assertion/zero-invention posture |

## 7. Verification Report (DEC-D7)

Mechanical battery of record (both estates): descriptor digest match 240/240 live journals · provider/version stamps (`ollama` · `gemma4:12b`) · J-13 boundary text present · `Governance Intakes: []` + `Recorded Citations: []` 480/480 · declared leg salts carried · J-14 Reproduced at every stage · capture sets complete for accepted attempts · `done_reason: stop` completion signal · **0 leg failures**. Static posture: no contract changes, no accepted-estate modification, no re-run of any base execution (write-once held). The S10 execution introduces **no code change** to the runtime; the estate was produced by the runtime as accepted at PRE-S10-REMEDIATION-01 (47 packages ok at that gate).

## 8. Disclosures

1. Clear Preference gap — destination Authority (§5).
2. Criterion mapping AC-DEC-L1..L20 → commission criteria under live conditions (§1) — disclosed, no invented text.
3. dd2 uncertainty rate; df2 verb-form; provider lexical variance at temp 0 — carried from the conflict and live packs.
4. Hand-classified stance attribution method for TD-DEC-2 (keyword counting rejected as noisy) — trade-off pack §1.
5. No claim is made from architecture alone.
