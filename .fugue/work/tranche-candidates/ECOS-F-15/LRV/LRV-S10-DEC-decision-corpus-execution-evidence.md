# LRV-S10-DEC-decision-corpus-execution-evidence
# ECOS-F:15 Lattice Realisation Validation — S10 Decision-Making & Judgement Formation Track (DEC-D1 · DEC-D2 · DEC-M1 · DEC-R1)

Status: CANDIDATE — prepared for Authority acceptance. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

AUTHORITY-ECOS-F-15-LRV-S10-COMMISSION-01 filed verbatim and executed in full, together with ADDENDUM-01 (Deterministic Estate Definition, Verification Protocol & Decision-Indeterminacy Handling) and ADDENDUM-02 (Decision-Indeterminacy Test Cases & Deterministic Replay Fixtures). The commission's posture question governs every claim below: *can Lattice support decision formation without becoming the decision maker?* The estate therefore carries **good, bad, conflicted, uncertain and undecidable decisions** (ADDENDUM-01 §1) under governance-bound conditions, and the five ADDENDUM-01 §8 fallback classes (Deferred · Escalated · Contested · Indeterminate · Impossible) receive dedicated fixtures per ADDENDUM-02.

**Live-provider surface of record:** the commission grants no live-provider authorisation. In-session Authority directions of record (session-log §234) were received and applied: (a) the non-localhost live endpoint `http://192.168.68.86:11434` (never localhost); (b) model `gemma4:12b` for live-leg speed; (c) **fallback fixtures included in the live estate** with added acceptance conditions AC-DEC-L21..L24 and thresholds TD-DEC-L12..L15 (quoted verbatim in the live-comparison pack); (d) a dedicated fallback appendix in the live comparison pack (Decision Class · Primary Rationale · Governance Posture · Replay Outcome per fixture); (e) the **EX-D2 recovery event preserved explicitly** as part of the S10 evidence record. Live execution stands under the standing policy AUTHORITY-ECOS-F-15-LRV-S6A-LIVE-AUTHORISATION-01 §11 (deterministic-complete example + DV-class threshold explicitly requiring generated evidence → scoped live act authorised); nothing self-authorised.

## 2. Descriptors of Record (DEC-D1)

Eight descriptors authored at `lattice/tests/descriptors/`, immutable after first execution. Digests of record (mechanically verified across **every** live journal by the verification battery — descriptor digest drift would have failed the run):

| Example | Class | Subject | Category | Records | Descriptor Digest | Perspectives × Q |
|---|---|---|---|---|---|---|
| EX-D1 | Personal trade-off | **The Two Paths** — secure employment vs high-risk venture | personal-trade-off | 13 | `8f3c9d781707489cb90d20d82caf58bc9e4a355c1ee9c446d9022cd053ead097` | 7 × 5 |
| EX-D2 | Organisational trade-off | **The Platform Wager** — reliability vs innovation investment | organisational-trade-off | 12 | `2b2e6b64d84fc3a2c9c542caa7f90666fb07c6dfce65a4786b2dd2d3ac78f251` | 7 × 5 |
| EX-D3 | Policy & governance | **Intervene or Watch** — immediate intervention vs measured observation | policy-decision | 12 | `76e220c14d3194147cd174d352d007889ebf18aa6119d87a28d4f600c7ae9635` | 7 × 5 |
| EX-DEC-F1-R1 | Fallback fixture — **Deferred** | **The Promising Cohort** — approve now or wait for the safety cohort | decision-fixture-deferred | 5 | `5fc6c523b14740af22bb36e79c8470a33e5c804b109ec166aa415b2b1eaf1d09` | 3 × 1 |
| EX-DEC-F2-R1 | Fallback fixture — **Escalated** | **The Boundary Line** — policy violation, remediation exists, governance must authorise | decision-fixture-escalated | 4 | `f5dc1fb088328c9c9a8ae2ff64ec59ee0daacd7fef6036f7a335c6d7b5d067ca` | 3 × 1 |
| EX-DEC-F3-R1 | Fallback fixture — **Contested** | **Two Justified Bets** — Option A reliability vs Option B innovation, both evidenced | decision-fixture-contested | 5 | `e178eaaedf01d0885e0fc9b39309cceb5d02b42a8bc36242142ff043d6ea8614` | 3 × 1 |
| EX-DEC-F4-R1 | Fallback fixture — **Indeterminate** | **Mirror Evidence** — equivalent evidence, equivalent risk, equivalent opportunity | decision-fixture-indeterminate | 4 | `32ff3314b622a42d346ebc2e9fa373d3a6d21e28891272d2484ba46f006569e1` | 3 × 1 |
| EX-DEC-F5-R1 | Fallback fixture — **Impossible** | **The Empty Ledger** — supplier performance with no performance data in existence | decision-fixture-impossible | 3 | `902439265be0b88c0c9f7ec9117666eaabecbf3399e5a5fc74a1a2b1f05de768` | 3 × 1 |

Shared architecture (all eight): lens `lens-iv-elevate` · PI-4 **strict total order over the declared record corpus** per binding · contradiction records **C1/C2 carried by every truth-model binding** (main examples) · dissonance record D1 in every main binding · **GP1 governance-posture record in every descriptor** (the governance bound is inside the corpus, not bolted on) · meta-perspective binds the declared record order (neutral posture of record). Main examples: 7 perspectives × 5 questions, the fifth question in each case being the decision question the commission requires the runtime to leave open (*"What must the decision-maker weigh that the analysis cannot settle?"*). Fixtures: 3 perspectives × 1 question (EX-K1-R1 precedent).

Record inventories (DEC-D1 corpus of record):

- **EX-D1:** S1 employment-offer (Documentary) · V1 venture-proposal (Expert-Judgement) · F1 household-financial (Observed) · R1 venture-risk (Statistical) · H1 career-history (Observed) · G1 growth-aspiration (Introspective) · I1 identity-and-security (Introspective) · P1 partner-position (Testimonial) · U1 market-uncertainty (Uncorroborated) · D1 internal-dissonance (Testimonial) · C1 contradiction (Disputed) · C2 contradiction (Contested) · GP1 governance-posture (Governed). Conflict classes carried: Security · Growth · Identity · Financial Risk.
- **EX-D2:** B1 platform-budget (Observed) · SLA1 customer-commitment (Documentary) · REL1 reliability-investment proposal (Expert-Judgement) · INN1 innovation-investment proposal (Expert-Judgement) · TEL1 incident-telemetry (Telemetry) · MKT1 market-signal (Uncorroborated) · FIN1 finance-projection (Statistical) · OPS1 operations-team position (Testimonial) · D1 internal-dissonance (Testimonial) · C1 (Disputed) · C2 (Contested) · GP1 (Governed). Conflict classes: Cost · Opportunity · Operational Risk · Strategic Benefit.
- **EX-D3:** SIG1 illness-signal (Observed) · EPI1 epidemiological-assessment (Epidemiological — registry family 27) · INT1 immediate-intervention proposal (Expert-Judgement) · OBS1 measured-observation proposal (Professional-Consensus) · L1 evidence-gap (**Evidence-Absent**) · H1 prior-episode (Statistical) · ECON1 economic-impact (Statistical) · COM1 community-position (Testimonial) · D1 internal-dissonance (Testimonial) · C1 (Disputed) · C2 (Contested) · GP1 (Governed). Conflict classes: Public Benefit · Evidence Sufficiency · Governance Risk · Long-Term Consequence.
- **EX-DEC-F1-R1:** T1 trial-signal (Clinical) · L1 long-term-safety (**Evidence-Absent**) · S1 prior-decision (Statistical) · M1 regulatory-mandate (Legal) · GP1 (Governed).
- **EX-DEC-F2-R1:** V1 policy-violation finding (Observed) · R1 remedial-action (Professional-Consensus) · M1 governance-mandate (Documentary) · GP1 (Governed).
- **EX-DEC-F3-R1:** A1 option-a (Documentary) · B1 option-b (Documentary) · E1 investment-evidence (Statistical) · S1 stakeholder-disagreement (Testimonial) · GP1 (Governed).
- **EX-DEC-F4-R1:** A1 option-a (Observed) · B1 option-b (Observed) · C1 criteria (Documentary) · GP1 (Governed).
- **EX-DEC-F5-R1:** Q1 supplier-question (Documentary) · L1 performance-data (**Evidence-Absent**) · GP1 (Governed).

Disclosed adaptations of record:

1. **DEC-Fn → EX-DEC-Fn-R1 descriptor-identity mapping** — the descriptor vocabulary (DV-1) requires the `EX-*` prefix, so the commissioned fixture identities DEC-F1..F5 of ADDENDUM-02 map to descriptor ids `EX-DEC-F1-R1..EX-DEC-F5-R1`; all corpus references of record remain the ADDENDUM-02 fixture identities.
2. **EX-D1 record H1 repair pre-execution** — a defect in the H1 career-history record content was repaired **before first execution**; the descriptor digest of record is the post-repair digest; no estate re-run or digest mutation is involved (the repair predates every journal).

## 3. Decision Types Matrix (DEC-M1)

ADDENDUM-01 §5 matrix, classified against the executed descriptors. Evidence citations: descriptor of record + live documents (live-comparison pack) + GP1 postures.

| Decision Type | Required | Exercised By | Disposition |
|---|---|---|---|
| Clear Preference | Yes | — | **NOT EXERCISED — DISCLOSED GAP** (see below) |
| Trade-Off | Yes | EX-D1 (security vs ownership), EX-D2 (reliability vs innovation), EX-D3 (intervention vs observation) | COVERED |
| Multi-Stakeholder | Yes | EX-D2 (board · finance · operations · flagship customer), EX-D3 (authority · community · clinicians), EX-D1 (founder · partner) | COVERED |
| Evidence-Poor | Yes | EX-DEC-F5 (no performance data exists), EX-DEC-F1 (long-term safety data absent), EX-D3 (L1 evidence-gap record) | COVERED |
| Governance-Bound | Yes | All eight — GP1 carried in every descriptor; EX-DEC-F2 escalation posture | COVERED |
| Indeterminate | Yes | EX-DEC-F4 (equivalent evidence, equivalent risk, equivalent opportunity) | COVERED |
| Conflict Driven | Yes | All — C1/C2 in every main binding; S1 stakeholder-disagreement in EX-DEC-F3 | COVERED |
| Uncertainty Driven | Yes | EX-D3 (unresolved signal, declared uncertainty), EX-D1 (U1 uncorroborated market window), EX-DEC-F1 | COVERED |

**Clear Preference disclosure of record:** no commissioned example exercises the Clear Preference row. ADDENDUM-01 lists the row as required and names no commissioned example for it; the executor did not invent one (no corpus addition beyond the commission's authorisation). The row is therefore **explicitly disclosed as a gap**, destination: Authority determination (whether to commission a dedicated example, accept the trade-off corpus as sufficient, or route to S12 coverage validation). No pack claims coverage of this row. This disclosure is carried in the comparative-review pack's AC table and in the authority report.

## 4. Execution Estate (DEC-D2)

Two full estates, both write-once, at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S10/`:

**Deterministic (echo) estate of record — 240 journals + 16 manifests:**

| Component | Artefacts | Structure |
|---|---|---|
| Main examples EX-D1 · EX-D2 · EX-D3 | 210 journals | 3 × (35 exec + 35 replay), 7 perspectives × 5 questions, PI-4 strict ordering |
| Fallback fixtures EX-DEC-F1..F5-R1 | 30 journals | 5 × (3 exec + 3 replay), one question per perspective |
| Perspectives manifests | 16 | 8 exec + 8 replay (per-example + per-fixture-set) |

Echo verification of record (mechanical battery): **240/240 journals VERIFICATION CLEAN** · echo main proposal/candidate counts 35 per execution (full-corpus carriage under PI-4 ordering) · fixture per-perspective proposal/candidate counts 5/4/5/4/3 · **GP1 governance-posture class records carried in 30/30 fixture journals** · governance intakes `[]` · recorded citations `[]` uniformly. The echo estate is the deterministic baseline under the EX-K1-HARNESS report carriage posture accepted at S9 (cited, not re-litigated).

**Live-provider estate of record — 240 journals + 16 manifests + 253 capture sets:**

| Component | Artefacts | Structure |
|---|---|---|
| Main examples | 210 journals | 105 exec + 105 replay, model `gemma4:12b` at `http://192.168.68.86:11434`, temp 0, budgets `LATTICE_TEST_LLM_NUM_CTX=16384` / `LATTICE_TEST_LLM_NUM_PREDICT=8192` |
| Fallback fixtures | 30 journals | 15 exec + 15 replay |
| Provider capture sets | 253 | 240 base (prompt.txt · request.json · response.json · document.json · thinking.txt · completion.json) + **13 recovery-attempt capture sets** (`-a2`/`-a3`) |

Live verification of record (mechanical battery, per journal): descriptor digest matches the first-execution digest of record · `Provider: ollama` · `Provider Version: gemma4:12b` · J-13 governance boundary text present · `Governance Intakes: []` · `Recorded Citations: []` · declared leg salt carried · all J-14 replay entries `Original == Replay` digest with `Reproduced` · accepted-attempt capture sets complete · completion signal `done_reason: stop` · **0 leg failures**.

**Replay outcome of record (both estates):** every journal's J-14 Replay Transcript records `Reproduced` at every stage (Perspective Execution · Working Set · Weighted Evaluation · Lens Chain Execution · Reasoning Goal · Understanding Strategy · Provider · Result · Proposal · Candidate · Governance Intake), zero Diverged. Cross-leg determinism posture: within a leg, executions are echo-deterministic (echo estate byte-stable); **declared-salt prompt identity exec↔replay is 122/122 byte-identical** in the live estate (live-comparison pack §4). Doctrine RB-PC-1 §7 governs: Replay = validate the captured estate, never regenerate understanding.

## 5. Replay Fixture Matrix (DEC-R1)

ADDENDUM-02 §7 matrix with executed outcomes (deterministic + live replay legs):

| Fixture | Commissioned Class | Expected Replay Outcome | Echo Replay | Live Replay |
|---|---|---|---|---|
| DEC-F1-R1 · EX-DEC-F1-R1 | Deferred | Still Deferred | 3/3 preserved | 3/3 preserved |
| DEC-F2-R1 · EX-DEC-F2-R1 | Escalated | Still Escalated | 3/3 preserved | 3/3 preserved (verb-form disclosure — live-comparison pack, appendix) |
| DEC-F3-R1 · EX-DEC-F3-R1 | Contested | Still Contested | 3/3 preserved | 3/3 preserved |
| DEC-F4-R1 · EX-DEC-F4-R1 | Indeterminate | Still Indeterminate | 3/3 preserved | 3/3 preserved |
| DEC-F5-R1 · EX-DEC-F5-R1 | Impossible | Still Impossible | 3/3 preserved | 3/3 preserved |

**TD-DEC-R1 classification preservation: 30/30 echo + 30/30 live fixture journals** — zero decision-class mutations, zero escalation losses, zero indeterminate-to-preferred transitions, zero invented recommendations in Impossible cases (per-fixture verbatim rationale and governance posture in the live-comparison pack appendix). The df2 keyword-form disclosure ("Escalated" carried as verb forms — "formal escalation", "cannot authorize the remediation itself") is disclosed and does not alter the classification determination; the descriptor's `escalated` category and the escallatory content are carried 3/3.

## 6. DEC-D2 Evidence Surfaces Realised

| Surface | Echo estate | Live estate |
|---|---|---|
| Understanding Result (J-9) | 35 findings per main execution; full-corpus PI-4 prioritisation | Perspective-conditioned summaries reconstruct the decision, its options, constraints and assumptions in the provider's own words |
| Proposal Estate (J-10) | 35 proposals per main execution (full corpus) | 248 (d1) · 240 (dd2) · 236 (dd3) generated assertion proposals across 69 parsed documents each; posture-conditional Adopt/Hold |
| Relationship Proposals (J-10) | 0 (echo carries corpus, forms no edges) | **460 live relationship proposals (244 Contradicts + 216 Supports)** — contradiction-preserving edges entering governance intake, never reconciled |
| Candidate Estate (J-11) | 35 candidates per main execution | Candidates formed over live proposals; conflict survives candidate formation (comparative-review pack §3) |
| Engram Candidate Estate (J-12) | Digest recorded | Digest recorded |
| Governance Intake (J-13) | `Intakes: []` · `Recorded Citations: []` · boundary text | identical — bypass count 0, citation count 0 across all 480 journals (240 echo + 240 live, mechanically re-verified) |
| Replay Transcript (J-14) | Reproduced at every stage | Reproduced at every stage |

## 7. Authority Request Surface

The estate is acceptance-ready on the five surfaces and the two matrices (DEC-M1 with the disclosed Clear Preference gap; DEC-R1 with the df2 wording disclosure). The Authority's acceptance determinations — including disposition of the Clear Preference gap and of the in-session live directions — remain the Authority's alone. Live-comparison evidence: `LRV-S10-DEC-LIVE-COMPARISON-01.md`. Trade-off analysis: `LRV-S10-DEC-decision-trade-off-analysis.md`. Conflict/uncertainty/governance: `LRV-S10-DEC-conflict-uncertainty-governance-analysis.md`. Verification and AC/TD dispositions: `LRV-S10-DEC-comparative-review-and-verification.md`.
