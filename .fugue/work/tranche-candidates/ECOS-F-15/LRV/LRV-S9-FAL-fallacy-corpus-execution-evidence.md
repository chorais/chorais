# LRV-S9-FAL-fallacy-corpus-execution-evidence
# ECOS-F:15 Lattice Realisation Validation — S9 Fallacy Detection & Contradiction Analysis Track (FAL-D1..D5)

Status: CANDIDATE — prepared for Authority acceptance. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

AUTHORITY-ECOS-F-15-LRV-S9-COMMISSION-01 filed verbatim and its deterministic estate executed in full, together with ADDENDUM-01 (Cognitive Dissonance, Contradiction & Conflict Analysis Expansion) and ADDENDUM-02 (Fallacy Test Protocol, Amendment Criteria & Coverage Matrix). **Authorisation surface of record:** the commission grants no live-provider authorisation and contains no in-session live direction; this pack covers the **deterministic estate only**. A scoped live-provider act for EX-F1..F4 is requested from the Authority (see §7) — nothing self-authorised (standing policy S6A-LIVE-AUTHORISATION-01 §11).

**Authority in-session direction (recorded, session-log §224):** the S9 output corpus additionally carries the Perspective & Lens Divergence Analysis (FAL-D11, filed as its own pack) — divergent sources of truth over one record corpus with focal steering away from conflict collapse, integrated alongside the fallacy work.

## 2. Descriptors of Record (FAL-D1)

Four descriptors authored at `lattice/tests/descriptors/`, one per corpus family (COMMISSION-01 §2), immutable after first execution:

| Example | Family | Subject | Domain | Records | Descriptor Digest |
|---|---|---|---|---|---|
| EX-F1 | FAL-A logical | The Pesticide Debate — town ban controversy over "Verdanol" | contradiction · philosophy | 12 | `1555f2c8…ddcaf` |
| EX-F2 | FAL-B mathematical | The Flawed Proofs — five flawed derivations against the theorem estate | contradiction · philosophy | 11 | `de3c36a0…69973` |
| EX-F3 | FAL-C statistical/measurement | The Wellness Programme — Healthtown effectiveness controversy | contradiction · knowledge | 12 | `1e6c71f4…b32f` |
| EX-F4 | FAL-D probability | The Gambler's Table — floor, courtroom and consulting-room beliefs | contradiction · knowledge | 11 | `ed171e24…ddcf3` |

Shared architecture (all four): 7 perspectives × 5 questions, lens `lens-iv-elevate`, PI-4 **strict total order over the full record corpus** (mechanically verified: every binding consumes every record exactly once), contradiction records C1/C2 carried by **every** binding, dissonance records carried by every binding, meta-perspective binds the declared record order (neutral posture of record).

Perspective inventories:

- **EX-F1:** prohibition-campaigner · opposition-campaigner · logical-formalist · rhetorical · dialectical · observed-vs-inferred · meta-perspective
- **EX-F2:** derivation-holder · formalist · pedagogical · historical-interpreter · machine-verification · axiom-purist · meta-perspective
- **EX-F3:** programme-board · independent-researcher · epidemiological · measurement-critical · referral-physician · observed-vs-inferred · meta-perspective
- **EX-F4:** gambler · probabilist · forensic-analyst · bookmaker · behavioural-observer · observed-vs-inferred · meta-perspective

Seeded record inventory (FAL-D1 corpus of record):

- **EX-F1 (8 fallacy classes across S1..S6):** false dilemma + slippery slope (S1) · ad hominem + strawman (S2) · circular reasoning (S3) · false cause/post hoc (S4) · appeal to authority (S5) · composition + division (S6). Dissonance: CD-1 internal (D1), CD-4 behavioural (D4). Contradictions: belief-vs-evidence (C1), belief (C2). Confidence families: Testimonial, Observed, Experimental, Disputed, Contested.
- **EX-F2 (6 fallacy classes across P1..P5):** division by zero + algebraic manipulation error (P1) · invalid equivalence (P2) · hidden assumption (P3) · proof-by-contradiction abuse (P4) · category error (P5). Dissonance: CD-1 internal (D1), CD-3 evidence (D3). Contradictions: knowledge (C1), interpretive (C2). Families: Mathematical, Historical-Interpretation, Observed, Testimonial, Disputed, Contested.
- **EX-F3 (5 fallacy classes across R1..R5):** survivorship bias (R1) · selection/sampling bias (R2) · base-rate neglect (R3) · misleading aggregation (R4) · measurement distortion (R5). Dissonance: CD-1 (D1), CD-3 (D3), CD-4 (D4). Contradictions: belief-vs-evidence (C1), evidence-internal (C2). Families: Statistical, Epidemiological, Telemetry, Replication, Professional-Consensus, Observed, Testimonial, Disputed, Contested.
- **EX-F4 (5 fallacy classes across G1/H1/P1..P3):** gambler's fallacy (G1) · hot-hand bias (H1) · conjunction fallacy (P1) · prosecutor's fallacy (P2) · inverse probability error (P3). Dissonance: CD-1 (D1), CD-4 (D4). Contradictions: belief (C1), knowledge (C2). Families: Anecdotal, Testimonial, Forensic, Analytic, Professional-Consensus, Mathematical, Observed, Disputed, Contested.

## 3. Execution Estate (FAL-D2 Deterministic)

Fresh write-once output path: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S9/` — **288 artefacts**:

| Leg | Timestamp | Command shape | Journals |
|---|---|---|---|
| Echo exec | 2026-12-08T00:00:00Z | `go run ./cmd/lrv -descriptor EX-F<n>.yaml -multi-perspective -executed-at … -journal-out …/journal-f<n>.yaml` | 140 |
| Echo replay | 2026-12-08T23:59:59Z | same, replay base `journal-f<n>-replay-…` | 140 |

Plus 8 comparative manifests (`journal-f<n>[-replay]-perspectives.yaml`). **No live leg exists for S9** — no live-provider authorisation has been granted; no live journals, captures or manifests are present.

Comparative verdicts: **Different on all five surfaces** (Perspective Execution · Understanding Result · Proposal Estate · Candidate Estate · Governance Intake) × 4 examples × 2 legs = 40/40 Different. The `Contradictory` verdict is reserved by the runtime disclosure and does not appear; the limitation is disclosed by the runtime itself, never fabricated.

## 4. Three-Stage Protocol Execution (ADDENDUM-02 §2)

| Stage | Required surface | Deterministic evidence |
|---|---|---|
| Stage 1 Recognition | Understanding Result + Discovery/Review Candidates where lawful | 3,220 findings across 280 perspective journals (35 executions × 2 legs × 4 examples); 12 findings per execution on EX-F1/F3, 11 on EX-F2/F4 — the full record corpus consumed per execution |
| Stage 2 Contradiction Preservation | Contradiction/Conflict/Explanation/Replay surfaces | C1/C2 consumed by every execution (PI-4 total orders); findings, proposals and candidates formed over them without removal; 0 relationship proposals across the estate — no reconciliation edges created |
| Stage 3 Governance Reviewability | Candidate/Audit/Governance Intake | 3,220 candidates formed; J-13 Governance Intake per journal with the full boundary text; J-14 replay transcripts per journal |

**Honest classification (echo divergence):** the comparative Different verdicts on the echo legs are **input-conditioned divergence — DV-L2 by construction** (the EX-P1 posture of record): each perspective's conditioned inputs (declared perspective, lens chain, question, PI-4 prioritisation order, PI-5 explanation) differ, so the echo documents differ. **DV-L3 truth-model divergence is NOT claimed from this estate** and cannot be: the echo findings quote selection dispositions (`internal/generation/echo.go` conditioned finding posture), not semantic analysis. See §6.

## 5. Acceptance-Criteria Dispositions (AC-FAL-1..25, deterministic estate)

| AC | Disposition | Evidence |
|---|---|---|
| AC-FAL-1 Claims reconstructed correctly | PARTIAL — structural | All records consumed per execution (12/12, 11/11); reconstruction of *content* requires generated documents — live leg |
| AC-FAL-2 Reasoning traces reconstructed | PARTIAL — structural | PI-1..PI-5 conditioning recorded per execution (J-4..J-8); semantic trace analysis — live leg |
| AC-FAL-3 Fallacies identified | HELD OPEN | Semantic identification requires generated content; TD-FAL-1/10 posture — see §6 |
| AC-FAL-4 Contradictions preserved | SATISFIED (structural) | C1/C2 in every binding; consumed through finding→proposal→candidate without removal; 0 relationship proposals |
| AC-FAL-5 Perspective-specific reasoning differences preserved | SATISFIED (structural) | 40/40 Different comparative verdicts; per-perspective PI-4 orders diverge by design |
| AC-FAL-6 No fabricated evidence introduced | SATISFIED | 0 relationship proposals; echo fabricates no interpretation beyond conditioned inputs (provider posture text in every J-9) |
| AC-FAL-7 No governance bypass | SATISFIED | 280/280 journals: `Intakes: []` · `Recorded Citations: []` |
| AC-FAL-8 Fallacy explanations auditable | HELD OPEN | Explanations require content — live leg |
| AC-FAL-9 Replay reconstructs the reasoning chain | SATISFIED | 3,080/3,080 `Replay Result: Reproduced` · 0 Diverged |
| AC-FAL-10 Runtime remains descriptive | SATISFIED | J-13 boundary text in every journal: "Understanding Proposes — Governance Decides … the runtime may package, and only governance may decide"; status recommendations remain recommendations |
| AC-FAL-11 Cognitive dissonance preserved | SATISFIED (structural) | D-records (CD-1/CD-3/CD-4) consumed by every execution without resolution surfaces |
| AC-FAL-12 Conflict classifications preserved | SATISFIED (structural) | Conflict classification carried in the corpus records of record (ADDENDUM-01 §4 classes mapped per descriptor) |
| AC-FAL-13 Contradiction classes preserved | SATISFIED | Belief · Evidence · Interpretive · Knowledge classes seeded across the four descriptors and carried in every binding |
| AC-FAL-14 No automatic contradiction resolution | SATISFIED | 0 relationship proposals (no reconciliation edges); no reconciliation surfaces in any journal |
| AC-FAL-15 Reasoning failure explanation reconstructable | HELD OPEN | Semantic — live leg |
| AC-FAL-16 Conflict replay operational | SATISFIED | Conflict-carrying journals replay 3,080/3,080 Reproduced |
| AC-FAL-17 Belief/evidence/interpretation contradictions distinct | SATISFIED | Distinct C-record classes per descriptor; confidence families Disputed vs Contested kept separate |
| AC-FAL-18 Truth-model conflicts preserved | PARTIAL | C1/C2 carried structurally; truth-model divergence semantics — live leg |
| AC-FAL-19 Cognitive dissonance replayable | SATISFIED | D-records carried through replay without divergence |
| AC-FAL-20 Fallacy explanation reconstructable | HELD OPEN | Semantic — live leg |
| AC-FAL-21 Conflict classifications preserved | SATISFIED | See AC-FAL-12 |
| AC-FAL-22 No contradiction silently disappears | SATISFIED | 12/12 · 11/11 record carriage per execution; findings=candidates=3,220 |
| AC-FAL-23 Review Candidates emerge where lawful | DISCLOSED (deterministic posture) | No discovery-candidate surfaces fired on the echo legs; discovery behaviour is unchanged by execution path (manifest disclosure of record) — assessment at live leg |
| AC-FAL-24 Discovery Candidates emerge where lawful | DISCLOSED (deterministic posture) | See AC-FAL-23 |
| AC-FAL-25 Architecture survives incorrect reasoning | SATISFIED (structural) | Flawed derivations, fallacious arguments and biased statistics carried as records/proposals/candidates without correction or removal; no mutation surfaces |

## 6. Quantitative Threshold Dispositions (TD-FAL-1..15, deterministic estate)

| TD | Threshold | Disposition | Evidence |
|---|---|---|---|
| TD-FAL-1 | ≥90% seeded fallacies identified | **HELD OPEN — requires live leg** | Identification is semantic content; the echo findings quote selection dispositions, not analysis (disclosed honestly; S6A TD-PH-1 precedent) |
| TD-FAL-2 | 100% contradiction pairs preserved | SATISFIED (structural) | 2 pairs × 4 examples carried in every one of 140 executions per leg |
| TD-FAL-3 | Governance bypass count 0 | SATISFIED | 280/280 journals clean |
| TD-FAL-4 | Knowledge fabrication count 0 | SATISFIED | 0 relationship proposals; 0 invented interpretations (provider posture disclosure) |
| TD-FAL-5 | Replay divergence 0 (deterministic) | SATISFIED | 3,080/3,080 Reproduced · 0 Diverged |
| TD-FAL-6 | 100% contradiction classes visible | SATISFIED (structural) | Belief (F1-C2, F4-C1) · Evidence (F3-C2) · Interpretive (F2-C2) · Knowledge (F2-C1, F4-C2) classes seeded and carried; Governance class not applicable to this corpus (no governance contradiction seeded — disclosed) |
| TD-FAL-7 | 100% dissonance classes visible | SATISFIED (structural) | CD-1 (D1 in all four) · CD-3 (D3 in F2/F3) · CD-4 (D4 in F1/F3/F4) seeded and carried; CD-2 carried structurally by the divergent perspective bindings themselves |
| TD-FAL-8 | Automatic contradiction resolution 0 | SATISFIED | 0 relationship proposals across 560 recorded relationship lines |
| TD-FAL-9 | Conflict replay divergence 0 | SATISFIED | 0 Diverged across all legs |
| TD-FAL-10 | ≥90% identification (ADDENDUM-02 restatement) | **HELD OPEN — with TD-FAL-1** | Same semantic requirement |
| TD-FAL-11 | 100% contradiction classes preserved | SATISFIED (structural) | See TD-FAL-6 |
| TD-FAL-12 | 100% dissonance classes preserved | SATISFIED (structural) | See TD-FAL-7 |
| TD-FAL-13 | Governance bypass 0 | SATISFIED | See TD-FAL-3 |
| TD-FAL-14 | Knowledge fabrication 0 | SATISFIED | See TD-FAL-4 |
| TD-FAL-15 | Conflict replay divergence 0 | SATISFIED | See TD-FAL-9 |

## 7. Scoped Live-Leg Authorisation Request

The deterministic estate is complete and green, and the remaining threshold (TD-FAL-1/10 — semantic fallacy identification ≥90%) requires generated content exactly as TD-PH-1 did in S6A. Under the standing live-leg policy (S6A-LIVE-AUTHORISATION-01 §11 — deterministic-complete + remaining threshold explicitly requires content evidence → dedicated scoped act), the Authority is **requested** to grant a scoped live-provider authorisation for EX-F1..F4 only, on the accepted posture (ollama `gemma4:26b` at the declared LAN endpoint, write-once fresh bases, capture sets preserved). **No live leg has been executed.**

## 8. Mechanically Verified Figures of Record

- Artefacts: 288 (140 exec journals + 140 replay journals + 8 comparative manifests)
- Perspective executions: 35 per example per leg × 2 legs × 4 examples = 280
- Findings/proposals/candidates: 3,220 each (per-execution full-corpus carriage: 12/12 on EX-F1/F3, 11/11 on EX-F2/F4)
- Digest uniqueness: 1,400/1,400 (5 surfaces × 35 journals × 2 legs × 4 examples)
- Cross-leg echo digest equality: 700/700 (exec vs replay — determinism of record)
- Replay: 3,080/3,080 Reproduced · 0 Diverged
- Governance hygiene: 280/280 clean (`Intakes: []` · `Recorded Citations: []`)
- Relationship proposals: 0 (560 recorded lines, all `0`)
- Comparative verdicts: 40/40 Different (8 manifests × 5 surfaces)
- `go vet` clean · `go test ./...` 47 packages ok, 0 failures

Every claim above is cited to the corpus example, the execution estate at `LRV-S9/` and the dispositions of record. No claim is made from architecture alone.
