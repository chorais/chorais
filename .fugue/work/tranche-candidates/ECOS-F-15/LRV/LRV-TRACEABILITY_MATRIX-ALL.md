# LRV-TRACEABILITY-MATRIX-01 — RTM-INDEX Acceptance Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. The traceability determination remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Deliverable set:** RTM-1..RTM-6 (six required matrices) at `[TC]/LRV/`:
  1. `LRV-TRACEABILITY-MATRIX-01-RTM1-capability-realisation-matrix.md`
  2. `LRV-TRACEABILITY-MATRIX-01-RTM2-journal-replay-trace-matrix.md`
  3. `LRV-TRACEABILITY-MATRIX-01-RTM3-canonical-example-matrix.md`
  4. `LRV-TRACEABILITY-MATRIX-01-RTM4-documentation-matrix.md`
  5. `LRV-TRACEABILITY-MATRIX-01-RTM5-coverage-gap-matrix.md`
  6. `LRV-TRACEABILITY-MATRIX-01-RTM6-user-journey-matrix.md`
- **Activation context:** `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` issued — S11 COMPLETE · ACCEPTED; EX-L1..L6 canonical; TRACEABILITY-MATRIX-01 activated as primary input into S12 Coverage Validation.

## 1. Coverage summary

| Matrix | Rows | Key result |
|---|---|---|
| RTM-1 Capability Realisation | 18 semantic/epistemic (A1..A18) + 19 runtime realisation (B1..B19) = **37 capabilities** | Every capability mapped to origin, acceptance act, canonical/corpus example, verification pack, journal family, replay family, harness, demonstration path. Seed: S11 L-M1 (12/12 trace) + RV-01/RV-02 |
| RTM-2 Journal & Replay Trace | 9 LRV estates + 4 cross-estate families | Every journal family mapped with live variant, replay twin, capture convention; two estates without replay twins disclosed with reasons of record |
| RTM-3 Canonical Example | **12 canonical examples** (CAN-1..6 of record + EX-L1..L6 newly designated, executor-numbered CAN-7..12) + 4 corroborating corpus groups | Every canonical example mapped to estate, journal family, replay family, demonstration path |
| RTM-4 Documentation | 22 documentation surfaces by audience | Architecture and governance orientation extracts, registers, acts, ADRs, programme state — audience-addressable |
| RTM-5 Coverage Gap | **17 classified items** (G1..G17), 0 uncategorised | No Architecture Risk rows; gaps are scope boundaries, disclosed differences, or filing actions destined for S13/WS-F/WS-S/LRV2 |
| RTM-6 User Journey | 8 commissioned journeys, all passing the integrity check | Every journey question answered with a direct canonical path + acceptance act + replay path |

## 2. Acceptance-criteria determination (executor assessment)

| Criterion | Status | Evidence |
|---|---|---|
| **AC-RTM-1** Every realised capability mapped | **SATISFIED** | RTM-1 §2/§3 (37 rows); no capability identified by L-M1/RV-01/RV-02 left unmapped |
| **AC-RTM-2** Every capability traceable to accepted evidence | **SATISFIED** | Every row cites an act or verification pack of record; the single hedged citation (A1 S5-R1 chain) is disclosed |
| **AC-RTM-3** Every canonical example mapped | **SATISFIED** | RTM-3 §1 (12/12) + §2 corroborating corpus |
| **AC-RTM-4** Every replay path identified | **SATISFIED** | RTM-2 §2 (replay twins per family) + §3 conventions + disclosed no-replay estates |
| **AC-RTM-5** Reviewer locates proof without programme-history review | **SATISFIED** | RTM-4 audience surfaces + RTM-6 journeys with named start points and acts |
| **AC-RTM-6** No realised capability lacks a trace path | **SATISFIED** | RTM-5: all 17 items are classified non-trace gaps; no missing trace for a realised capability |

## 3. Findings and disclosures of record

1. **Executor numbering CAN-7..CAN-12** applied to EX-L1..L6 for matrix completeness — the Authority may renumber or issue its own designators at disposition.
2. **A1 S5-R1 acceptance act** cited through the L-M1 seed and the `[ECOS-F]` LRV-S5/S6 act chain (no single disposition filename verified for the S5 corpus leg) — disclosed.
3. **RTM-1 §B column adaptation** — implementation capabilities demonstrated via Go verification estates and the LRV harness rather than canonical corpus examples — disclosed.
4. **WS-E-4-REVIEW estate location** unconfirmed in the candidates tree while its disposition is cited downstream — carried as G6 for Authority confirmation.
5. Documentation-filing gaps (G3–G7) concentrate ahead of **S13**; none blocks S12.
6. No inventory agent modified any file; all matrices are synthesised from read-only surveys of `[ECOS-F]`, `[TC]`, `[T15]` and the programme state of record.

## 4. Recommendation

**RECOMMEND ACCEPTANCE** of the TRACEABILITY-MATRIX-01 deliverable set (RTM-1..RTM-6 + this index) as the capability-traceability record of the ECOS-F:15 programme, and recommend the matrices be consumed as the primary input into:

- **S12 Coverage Validation** — RTM-5 is the coverage-ledger seed; RTM-1 is the capability ledger.
- **S13 Final Realisation Assessment** — RTM-5 items G3–G10 are the S13 filing/closure agenda.

On acceptance, the matrix estate fulfils the Authority's intent of record: a single artefact set functioning simultaneously as documentation, demonstration guide, audit aid, maintenance aid, onboarding aid and coverage evidence.
# LRV-TRACEABILITY-MATRIX-01 — RTM-1 Capability Realisation Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED; activates upon S11-DISPOSITION-02 acceptance) -->
<!-- Executor session; no authority act created. Every trace cites accepted evidence of record; the realisation determination remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 Lattice Realisation Validation
- **Status:** CANDIDATE — executed 2026-12-09
- **Boundary of record:** Single Application · Self Hosted · Clean Room (`LRV-RA-01-runtime-architecture-note.md`: each `lrv` execution is a clean-room temporary Lattice execution constructed from the descriptor of record)
- **Path shorthand:** `[ECOS-F]` = `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` · `[TC]` = `chorais/.fugue/work/tranche-candidates/ECOS-F-15/` · `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/` · `[L]` = `lattice/`
- **Seed of record:** `LRV-S11-L2-capability-explanation-analysis.md` §2 (L-M1 Capability Trace Matrix — 12/12 rows trace to accepted acts) extended by `LRV-RV-01-runtime-stage-realisation-matrix.md` and `LRV-RV-02-workstream-realisation-matrix.md`

## 1. Purpose

RTM-1 answers, for every realised capability: *where does it exist, what accepted act proves it, what canonical and corpus examples demonstrate it, what verification pack, journal family, replay family and harness carry the proof, and how do I demonstrate it* — without programme-history review.

## 2. Section A — Semantic & Epistemic Capabilities (corpus-validated through LRV)

| # | Capability | Workstream Origin | Acceptance Act | Canonical Example | Corpus Example | Verification Pack `[TC]/LRV/` | Journal Family `[T15]` | Replay Family `[T15]` | Harness | Demonstration Path |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | **Truth Models** — multiple truth models, truth-model divergence, DV-L3 | DG-07 (Lens) + S5 corpus | S5-R1 acceptance of record (L-M1 row 3; `[ECOS-F]` LRV-S5/S6 chain) | **CAN-1 EX-SUN** | EX-SUN, EX-SUN-R1 | `LRV-S5-SUN-execution-evidence.md` (+ `-addendum-01`), `LRV-S4-EX-K1-execution-evidence.md` | `LRV-H1/journal-sun-*`, `journal-exp5-*`; `LRV-VOCAB50-ECHO-VERIFICATION/journal-sun-r1-vocab50-*` | `LRV-H1/journal-*-replay-*` (148 replay entries) | `cmd/lrv`, echo provider of record | `[T15]/LRV-H1` + `LRV-VOCAB50-ECHO-VERIFICATION` |
| A2 | **Knowledge Evolution** — knowledge status evolution DV-L2→DV-L3, evidence evolution | DG-03/DG-04 + S6 corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6-DISPOSITION-01.md` (+ `-R1`) | **CAN-2 EX-P5** | EX-P5 | `LRV-S6-EX-P5-execution-evidence.md`, `LRV-S6-EX-P5-LIVE-COMPARISON-01.md` | `LRV-H1/journal-exp5-<perspective>-qN.yaml` (germ-theory/humoral-theory/miasma-theory × q1..q5) | `LRV-H1/journal-exp5-*-replay-*` | `cmd/lrv` echo + live leg of record | `[T15]/LRV-H1` |
| A3 | **Truth (epistemic reasoning)** — what is truth, competing truth models | S6A philosophy corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | **CAN-3 EX-P1** | EX-P1..EX-P4 | `LRV-S6A-PH-philosophy-track-{execution-evidence,verification-report,comparative-analysis,live-execution-evidence,live-verification-report,live-comparative-analysis}.md` | `LRV-S6A/journal-<ex>-<perspective>-qN.yaml`; live twins `journal-<ex>-llm-np8192-…` | `LRV-S6A/journal-<ex>-replay-*` + `journal-<ex>-llm-np8192-replay-*` (144) | `cmd/lrv` echo + live (`ollama` capture-and-pin) | `[T15]/LRV-S6A` |
| A4 | **Knowledge** — knowledge distinct from belief and justification | S6A philosophy corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | **CAN-4 EX-P2** | EX-P2 | as A3 | as A3 | as A3 | as A3 | `[T15]/LRV-S6A` |
| A5 | **Belief Justification** — can a belief be justified; interpretation separation | S6A philosophy corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | **CAN-5 EX-P3** | EX-P3 | as A3 | as A3 | as A3 | as A3 | `[T15]/LRV-S6A` |
| A6 | **Evidence** — evidence as first-class model | S6A philosophy corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | **CAN-6 EX-P4** | EX-P4 | as A3 | as A3 | as A3 | as A3 | `[T15]/LRV-S6A` |
| A7 | **Perspective Conditioning** — declared conditioning shapes seeing and saying | WS-C-1 (DG-06) + PE packs | `[TC]/LRV/LRV-PCX-D7-CLOSURE-01-perspective-conditioning-closure-assessment.md` (closure assessment of record) | EX-SUN | EX-SUN; every corpus example is per-perspective | `LRV-PE-D1..D6` (execution model, selection rules, journal model, comparative replay, difference report, verification) | every `journal-<ex>-<perspective>-qN.yaml` family | `journal-<ex>-replay-*` comparative replay | `cmd/lrv` | any estate; primary `[T15]/LRV-H1` (EX-SUN) |
| A8 | **Confidence Families** — 50-family registry, per-perspective binding, no coercion of unknown families | WS-B-1 (DG-01/CONF-*) | `[TC]/LRV/LRV-REGISTER-ACT-02-confidence-family-registry.md` + `LRV-CONFIDENCE-FAMILY-REGISTRY-01-registry-review.md` | — (registry capability) | exercised by all corpus examples | `LRV-CONFIDENCE-FAMILY-REGISTRY-01-registry-review.md`; `QF-D*` quantitative packs | all journals (confidence records) | replay journals reproduce confidence | `cmd/lrv` | registry of record + any estate |
| A9 | **Interpretation** — interpretation vocabulary; interpretation separated from knowledge | WS-C (DG-07/09) | `[TC]/LRV/LRV-REGISTER-ACT-01-REVIEW-01-perspective-interpretation-review.md` + `LRV-REGISTER-ACT-01-perspective-interpretation-vocabulary-review.md` | — (vocabulary capability) | exercised by all corpus examples | as A8 register packs | all journals (interpretation records) | replay journals reproduce interpretation | `cmd/lrv` | register of record + any estate |
| A10 | **Contradiction** — contradictions preserved without resolution; C1/C2 conflict pairs | S7 Belief & Contradiction corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S7-ACCEPTANCE-DETERMINATIONS-01.md` | — (see A3–A6 canonical set) | EX-B1, EX-B2, EX-C1, EX-C2 | `LRV-S7-BC-belief-contradiction-{execution-evidence,verification-report,comparative-analysis}.md`, `LRV-S7-EVIDENCE-SUMMARY-01-corpus-evidence-summary.md` | `LRV-S7/journal-<ex>-<perspective>-qN.yaml` (ancient-egyptian/ancient-greek/norse/reincarnation/meta) | `LRV-S7/journal-<ex>-replay-*` (144) | `cmd/lrv` | `[T15]/LRV-S7` |
| A11 | **Cognitive Dissonance & Conflict** — internal/perspective/evidence/behavioural dissonance preserved | S9 + ADDENDUM-01 | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S9-DISPOSITION-01.md` (§4) | — | EX-F1..EX-F4 | `LRV-S9-FAL-fallacy-coverage-matrix-and-comparative-analysis.md`, `LRV-S9-FAL-perspective-lens-divergence-analysis.md` | `LRV-S9/journal-<ex>-<perspective>-qN.yaml` | `LRV-S9/journal-<ex>-replay-*` (428) | `cmd/lrv` | `[T15]/LRV-S9` |
| A12 | **Fallacy Detection** — broken reasoning detected, explained, preserved, replayed, governed | S9 corpus (logical/mathematical/statistical/probability) | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S9-DISPOSITION-01.md` (24/24 ≥3, 23/24 level 4) | — | EX-F1..EX-F4 | `LRV-S9-FAL-fallacy-corpus-execution-evidence.md`, `LRV-S9-FAL-live-{comparison-01,execution-evidence,scoring-report}.md`, `LRV-S9-FAL-verification-report.md` | `LRV-S9/journal-<ex>-llm-np8192-{a2,a3}-…` recovery legs | `LRV-S9/journal-<ex>-llm-np8192-replay-*` | `cmd/lrv` echo + live | `[T15]/LRV-S9` |
| A13 | **Decision Support ≠ Decision Authority** — options, trade-offs, conflicts preserved | S10 corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S10-DISPOSITION-01.md` | — | EX-D1, EX-D2, EX-D3 | `LRV-S10-DEC-{decision-corpus-execution-evidence,decision-trade-off-analysis,conflict-uncertainty-governance-analysis,comparative-review-and-verification}.md`, `LRV-S10-DEC-LIVE-COMPARISON-01.md` | `LRV-S10/journal-d1..d3-<perspective>-qN.yaml` + live twins | `LRV-S10/journal-<ex>-llm-np8192-replay-*` (380) | `cmd/lrv` echo + live (`gemma4:12b`) | `[T15]/LRV-S10` |
| A14 | **Decision Indeterminacy** — deferred/escalated/contested/indeterminate/impossible fallback classes | S10 ADDENDUM-01 §8, ADDENDUM-02 | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S10-DISPOSITION-01.md` (§4; TD-DEC-L12..L15) | — | EX-DEC-F1-R1..EX-DEC-F5-R1 | `LRV-S10-DEC-decision-corpus-execution-evidence.md` (fallback appendix) | `LRV-S10/journal-df1..df5-*.yaml` | `LRV-S10/journal-dfN-replay-*` | `cmd/lrv` echo + live | `[T15]/LRV-S10` |
| A15 | **Recovery** — quote-fidelity gate → declared salt → bounded recovery → accepted estate | WS-D RS-10 seam + POSTURE-REVIEW-01 | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01-DISPOSITION-01.md`; exemplar lineage at S10-DISPOSITION-01 §5 | — | EX-F4 (posture estate), EX-D2 (corpus exemplar), S11-LIVE (23 recovered runs) | `LRV-POSTURE-REVIEW-PR-D1..D6` (`…-PR-D2-runtime-robustness-design.md`, `-PR-D3-execution-salt-evaluation.md`, `-PR-D4-failure-recovery-posture.md`) | `LRV-POSTURE-REVIEW/journal-f4-llm-posture-review-*` with `-llm-captures-a2`/`-a3` attempt dirs; `LRV-S11-LIVE/*-a2`,`-a3` | `LRV-POSTURE-REVIEW` salt variants `salt-a`/`salt-b` | `cmd/lrv` live (`gemma4:12b` @ `http://192.168.68.86:11434`, temp 0) | `[T15]/LRV-POSTURE-REVIEW` + `LRV-S11-LIVE` |
| A16 | **Replay** — replay = validate captured estate, never regenerate understanding | WS-E-7 + RB-PC-1 doctrine | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-RB-PC-1-DISPOSITION-01.md` §7 | — | every estate | `[TC]/LRV/LRV-H1-D3-digest-replay-specification.md`; `WS-D-IV-D2-replay-verification-matrix.md`; `FV-D4-replay-verification.md`; `WS-E-7-D*` packs | all replay families in RTM-2 | all | `cmd/lrv` replay leg | every estate's `journal-*-replay-*` twins |
| A17 | **Governance Boundary** — understanding proposes, governance decides; runtime never approves | GV-1/GP-1 posture; J-13 boundary | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` (L-C3 Authority Boundary Matrix, `LRV-S11-L3-governance-boundary-analysis.md`) | **EX-L4** (disagreement governance) | all estates | `LRV-S11-L3-governance-boundary-analysis.md`; `LLM-A-D2-boundary-violation-matrix.md`, `LLM-A-D3-authority-leakage-assessment.md`, `LLM-A-D4-governance-integrity-assessment.md` | J-13 boundary text verbatim ×120 (S11-LIVE) + ×420 (S11 echo) | replay journals reproduce boundary | `cmd/lrv` | `[T15]/LRV-S11` + `LRV-S11-LIVE` |
| A18 | **Self-Description** — no privileged self-description path | S11 corpus | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` (COMPLETE · ACCEPTED) | **EX-L1..EX-L6 (canonical per DISPOSITION-02 §4)** | EX-L1..EX-L6; EX-S11-LIVE-1..4 | `LRV-S11-L1..L9`; `LRV-S11-LIVE-D1..D4` | `LRV-S11/journal-l1..l6-<perspective>-qN.yaml`; `LRV-S11-LIVE/journal-live1..4-<perspective>-qN.yaml` | `LRV-S11/journal-l1-replay-*` (216); `LRV-S11-LIVE/journal-liveN-replay-*` | `cmd/lrv` echo + live | `[T15]/LRV-S11` + `LRV-S11-LIVE` |

## 3. Section B — Runtime Realisation Capabilities (workstream-built, stage-mapped)

Columns adapted for implementation capability (canonical/corpus columns omitted where not corpus-exercised; adapted per commission §3 disclosure).

| # | Capability | Workstream Origin | Acceptance / Closure Act | Canonical / Corpus | Verification Pack `[T15]` | Journal / Estate Family | Harness | Demonstration Path |
|---|---|---|---|---|---|---|---|---|
| B1 | **Descriptor-driven clean-room execution** — descriptor loads, validates, digests, binds before any stage runs | LRV harness (`cmd/lrv`) | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01.md` §6 (per `LRV-RA-01`) | EX-K1-HARNESS | `[TC]/LRV/LRV-H1-A1-D1..D6` descriptor schema/validation/evolution/journal-mapping/coverage/verification packs | `[T15]/LRV-H1/journal-exk1-harness{,-descriptor,-lens}{,-replay}.yaml` | `cmd/lrv` (clean-room `lrv-harness-*` temp root) | `[T15]/LRV-H1` |
| B2 | **Runtime stage chain RS-1..RS-16** — sixteen-stage model of record | DG-10 | `[ECOS-F]AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01.md` + `DG-10-RUNTIME-MAPPING.md` | — | `[TC]/LRV/LRV-RV-01-runtime-stage-realisation-matrix.md` | all estates | `cmd/lrv` | RV-01 matrix |
| B3 | **Perspective Runtime** (RS-3/RS-4) — perspective selection, initial working set | WS-C-1 | `WS-C-M-C1-1..5-DISPOSITION-01.md`; `WS-C-CLOSURE-DISPOSITION-01.md` | all corpus examples | `WS-C-M-C1-1..5-*` verification packs | all per-perspective journal families | `cmd/lrv` | `[T15]/WS-C-M-C1-*` |
| B4 | **Lens Chain + Interpretive Eligibility Set** (RS-5/RS-6) | WS-C-2 | `WS-C-2-REVIEW-DISPOSITION-01.md`; `WS-C-CLOSURE-DISPOSITION-01.md` | EX-SUN (lens divergence) | `WS-C-2-D1..D8` model packs + `WS-C-2-execution-verification.md` | lens carriage in all journals | `cmd/lrv` | `[T15]/WS-C-2-*` |
| B5 | **Generation Pipeline** (RS-7..RS-10) — goal resolution, strategy, provider execution, understanding result | WS-D-1/2 | `WS-D-RS7-RS8-DISPOSITION-01.md`; `WS-D-RS9-RS10-DISPOSITION-01.md`; `WS-D-CLOSURE-DISPOSITION-01.md` | all corpus examples | `WS-D-RS7-RS8-…-verification.md`; `WS-D-RS9-RS10-…-verification.md`; `WS-D-UR-01-understanding-result-structure-review.md` | all journals (understanding results) | `cmd/lrv` (echo + llm providers) | `[T15]/WS-D-RS*` |
| B6 | **Proposal / Candidate / Engram Construction** (RS-11/RS-13/RS-14) | WS-D-3 | `WS-D-RS11-DISPOSITION-01.md`; `WS-D-RS13-DISPOSITION-01.md`; `WS-D-RS14-DISPOSITION-01.md` | all corpus examples | `WS-D-RS11/RS13/RS14-…-verification.md`; `WS-B-5-M-B5-7-engram-contract-acceptance.md` | proposal/candidate records in all journals | `cmd/lrv` | `[T15]/WS-D-RS*` |
| B7 | **Governance Handoff** (RS-15) — governance intake, runtime terminal boundary | WS-D-3 | `WS-D-RS15-…-verification.md` (per RV-01); DG-10 RS-16 governance-owned | all corpus examples | `WS-D-RS15-governance-handoff-verification.md` | governance intake records in all journals | `cmd/lrv` | `[T15]/WS-D-RS15-*` |
| B8 | **Understanding Event Lifecycle** (RS-2/RS-12) | WS-B-4 | `WS-B-4-M-B4-*` dispositions; `WS-B-CLOSURE-DISPOSITION-01.md` | — | `FV-D3-understanding-event-verification.md`; `WS-B-4-M-B4-5/6` replay-readiness/cutover | event records in all journals | `cmd/lrv` | `[T15]/FV-D3` + `WS-B-4-*` |
| B9 | **Identity & Attribution** | WS-B-2/3 | `WS-B-2-M-B2-*` + `WS-B-3-M-B3-*` dispositions; `WS-B-CLOSURE-DISPOSITION-01.md` | — | `WS-B-2-M-B2-1..6-*`; `WS-B-3-M-B3-1..6-*`; `FV-D2-identity-attribution-verification.md` | identity/attribution records in all journals | `cmd/lrv` | `[T15]/WS-B-2-*`, `WS-B-3-*` |
| B10 | **Engram Contract** | WS-B-5 | `WS-B-5-M-B5-7-DISPOSITION-01.md`; `WS-B-5-M-B5-6-D6-engram-contract-completion-report.md`; `WS-B-closure-review-report.md` | — | `WS-B-5-M-B5-*/M5/M6/M7-D*` packs | engram records | `cmd/lrv` | `[T15]/WS-B-5-*` |
| B11 | **Signal Family Registry** | WS-E-1 | `AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01` chain → `WS-E-1-REVIEW-DISPOSITION-01` | — | `[TC]/WS-E-1` D1..D6 + `E1-R-D1..D6` review packs; `FV-D1-contract-alignment-matrix.md` | `[L]internal/stimulus/family` | Go test suite RAT-E1 | `[TC]/WS-E-1` |
| B12 | **Handler Framework & Registration** | WS-E-2 | `WS-E-2-REVIEW-DISPOSITION-01` (C-1 remediation from E1-R-D4) | — | `[TC]/WS-E-2` D1..D6 + `E2-R-D1..D6` | `[L]internal/stimulus/behaviour/runtime.go` | Go suite | `[TC]/WS-E-2` |
| B13 | **Review Candidate Generation** | WS-E-3 | `WS-E-3-REVIEW-DISPOSITION-01` (PASS) | — | `[TC]/WS-E-3` D1..D6 + `E3-R-D1..D6` (25 tests RAT-E3) | `[L]internal/stimulus/behaviour/candidate.go` | Go suite | `[TC]/WS-E-3` |
| B14 | **Re-Evaluation Behaviour** | WS-E-4 | `WS-E-4-REVIEW-DISPOSITION-01` (cited by WS-E-5 packs; review estate absent from candidates tree — see RTM-5) | — | `[TC]/WS-E-4` D1..D6 | `[L]internal/stimulus/behaviour/reevaluation.go` | Go suite | `[TC]/WS-E-4` |
| B15 | **Maturity Advancement** — runtime concludes *might have increased*, never *has* | WS-E-5 | `WS-E-5-REVIEW-DISPOSITION-01` (PASS) | — | `[TC]/WS-E-5` D1..D6 + `E5-R-TM-01` traceability matrix | `[L]internal/stimulus/behaviour/maturity.go` | Go suite | `[TC]/WS-E-5` |
| B16 | **Governance Decision Execution** | WS-E-6 | `WS-E-6-REVIEW-01` chain; `WS-E-CLOSURE-AND-PRESERVATION-01.md` (combined closure+preservation act) | — | `[TC]/WS-E-6` D1..D10 + `WS-E6-TM-01`; Golden G1..G12 / Dark D1..D9 / Failure F1..F11 / Integration I1..I7 (45 tests) | `[L]internal/stimulus/behaviour/execution.go` | Go suite | `[TC]/WS-E-6` |
| B17 | **Replay Execution Behaviour** — first-class replay, outcomes RO-1..RO-5 | WS-E-7 | `WS-E-7-REVIEW-01` chain | — | `[TC]/WS-E-7` D1..D7 + `WS-E7-TM-01` (34 tests) | `[L]internal/stimulus/behaviour/replay.go` | Go suite | `[TC]/WS-E-7` |
| B18 | **Discovery Behaviour** — runtime may discover and propose, never conclude (DC-1..DC-6) | WS-E-8 | `WS-E-8-REVIEW-01` chain | — | `[TC]/WS-E-8` D1..D7 | `[L]internal/stimulus/behaviour/discovery.go` | Go suite | `[TC]/WS-E-8` |
| B19 | **Doctrine Gates DG-01..DG-10** — all ten CLOSED | WS-A + WS-B/C gate packs | `AUTHORITY-ECOS-F-15-DG-0N-DISPOSITION-01.md` (N=1..10) at `[ECOS-F]` | — | `[TC]/WS-A-D1/D3/D13`, `[TC]/WS-B` DG-03/04/08, `[TC]/WS-C` DG-06/07/09/10 packs | — | — | `[ECOS-F]` dispositions |

## 4. Acceptance-criteria position (RTM-1 contribution)

- **AC-RTM-1** (every realised capability mapped): Section A covers the 18 semantic/epistemic capabilities of the L-M1 seed (12 rows) plus conflict, dissonance, indeterminacy, recovery, self-description refinements; Section B covers 19 runtime realisation capabilities across WS-A..WS-E + harness. No realised capability identified by RV-01/RV-02/L-M1 is unmapped.
- **AC-RTM-2** (traceable to accepted evidence): every row cites an act of record or a verification pack of record; hedges are explicit where an act filename was not directly verified (A1 S5-R1 chain).
- **AC-RTM-6** (no realised capability lacks a trace path): gaps and adaptations are disclosed in RTM-5, not silently omitted.

**Caveats of record:** (1) A1's S5-R1 acceptance act is cited through the L-M1 seed and the `[ECOS-F]` LRV-S5/S6 act chain rather than a single disposition filename — disclosed. (2) Section B column set is adapted (implementation capabilities are demonstrated through Go verification estates and the LRV harness rather than canonical corpus examples) — disclosed. (3) `WS-E-4-REVIEW` estate absent from the candidates tree while its disposition is cited downstream — carried to RTM-5.
# LRV-TRACEABILITY-MATRIX-01 — RTM-2 Journal & Replay Trace Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Tree:** `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`
- **Journal schema of record:** `lattice.journal/v1`, corpus `lrv-corpus-v1`, posture `Descriptor-Driven` (declared in every journal header)

## 1. Purpose

RTM-2 answers: *for each estate, which journal family carries the evidence, what is the replay twin of that family, how are live legs and recovery attempts distinguished, and where do the raw provider captures live.* Replay doctrine of record: **replay = validate the captured estate, never regenerate understanding** (`AUTHORITY-ECOS-F-15-LRV-RB-PC-1-DISPOSITION-01.md` §7).

## 2. LRV estate trace matrix

| Estate | Corpus Examples | Journal Family | Live Variant | Replay Family | Replay Entries | Capture Convention |
|---|---|---|---|---|---|---|
| **LRV-H1** | EX-K1, EX-K1-HARNESS, EX-K1-R1, EX-P5, EX-SUN, EX-SUN-R1, EX-BRIDGE-VERIFY | `journal-exk1-harness{,-descriptor,-lens}.yaml`; `journal-exk1-pres4-commission.yaml`; `journal-exp5-<perspective>-qN.yaml`; `journal-sun-*` | live `*-llm-captures` dirs for exp5 | `journal-exk1-{harness-descriptor,harness-lens,pres4-commission}-replay.yaml`; `journal-exk1-r1-replay-*`; `journal-exp5-*-replay-*` | 148 | `<journal-stem>-llm-captures/` |
| **LRV-VOCAB50-ECHO-VERIFICATION** | EX-K1-R1, EX-SUN-R1 | `journal-exk1-r1-vocab50-perspectives-<p>.yaml` (4 perspectives); `journal-sun-r1-vocab50-perspectives-<p>-q1..q6.yaml` (7 perspectives) | none (deterministic echo only) | **none** — 0 replay-named files | 0 | none (no captures) |
| **LRV-POSTURE-REVIEW** | EX-F4 | `journal-f4-echo-posture-review-<p>-q1..q5.yaml` (+ `perspectives.yaml`); live `journal-f4-llm-posture-review-<p>-qN.yaml` with variants `m12-`, `salt-a`, `salt-b`, `transport-refusal` | live salt-variant legs of record | none named `replay` — salt variants *are* the comparative legs | — | `-llm-captures`, `-llm-captures-a2`, `-llm-captures-a3` (gambler, transport-refusal) |
| **LRV-S6A** | EX-P1..EX-P4 | `journal-<ex>-<perspective>-q1..q5.yaml`; f1 fidelity variant family `journal-<ex>-llm-np8192-f1-<p>-qN.yaml` | `journal-<ex>-llm-np8192-<p>-qN.yaml` (ollama `gemma4:26b`, capture-and-pin posture, `LRV-ADDENDUM-05 §3`) | `journal-<ex>-replay-<p>-qN.yaml` + `journal-<ex>-llm-np8192-replay-<p>-qN.yaml` | 144 | `<stem>-llm-captures/` |
| **LRV-S7** | EX-B1, EX-B2, EX-C1, EX-C2 | `journal-<ex>-<perspective>-qN.yaml` (ancient-egyptian/ancient-greek/norse/reincarnation/meta/observed-vs-inferred) | `journal-<ex>-llm-np8192-<p>-qN.yaml` | `journal-<ex>-replay-<p>-qN.yaml` | 144 | `<stem>-llm-captures/` |
| **LRV-S9** | EX-F1..EX-F4 | `journal-<ex>-<perspective>-qN.yaml` (dialectical, logical-formalist, opposition-campaigner, prohibition-campaigner, rhetorical…); recovery legs recorded **in the filename**: `journal-<ex>-llm-np8192-a2-<p>-qN.yaml`, `-a3-` (23 a2 + 23 a3) | `journal-<ex>-llm-np8192-<p>-qN.yaml` | `journal-<ex>-replay-*` + replay captures | 428 | suffix dirs (most) + attempt infix (S9 recovery legs) |
| **LRV-S10** | EX-D1..EX-D3, EX-DEC-F1-R1..EX-DEC-F5-R1 | `journal-d1/d2/d3-<perspective>-qN.yaml`; fallback descriptor family `journal-df1..df5-*.yaml` | `journal-d1-llm-np8192-<p>-qN.yaml`; fallback live e.g. `journal-df2-llm-np8192-governance-clerk.yaml` | `journal-<ex>-llm-np8192-replay-<p>-qN.yaml`; `journal-dfN-replay-*.yaml` | 380 | `<stem>-llm-captures/` incl. `-a2` (e.g. `...-q4-llm-captures-a2`) |
| **LRV-S11** | EX-L1..EX-L6 | `journal-l1..l6-<perspective>-q1..q5.yaml` + `journal-l1-perspectives.yaml` rollups (7 perspectives incl. architecture-orientation, capability-auditor, governance-orientation, limitation-sceptic, onboarding-reader, meta, observed-vs-inferred) | none (echo-only estate — disclosed posture) | `journal-l1-replay-<perspective>-qN.yaml` | 216 | none |
| **LRV-S11-LIVE** | EX-S11-LIVE-1..4 (derived EX-L1/L2/L5/L6) | `journal-live1..4-<perspective>-qN.yaml` (operator/reviewer/sceptic × q1..q5) + `journal-liveN-perspectives.yaml` rollups; run params in `comparison-live1..4.md` headers | live `gemma4:12b` @ `http://192.168.68.86:11434`, temp 0, 16384/8192, declared salts `s11-liveN-{exec-a1,replay-r1}` | `journal-liveN-replay-<perspective>-qN.yaml` (fresh salts) | full second pass | `<stem>-llm-captures/` + `-a2`/`-a3` (153 capture dirs; 28 QF-gate + 4 length + 1 shape refusals preserved as failure evidence) |

## 3. Cross-cutting conventions of record

1. **Deterministic vs live**: deterministic journals sit beside their live twins in the same estate; live legs are distinguished by the `-llm-np8192-` infix (num_predict 8192) plus a sibling `<stem>-llm-captures/` directory. Fully deterministic estates (no captures): `LRV-VOCAB50-ECHO-VERIFICATION`, `LRV-S11`, and all non-infix journals elsewhere.
2. **Replay naming**: `replay` inserted into the journal stem. Replay families exist in H1, S6A, S7, S9, S10, S11, S11-LIVE; none in VOCAB50 (echo-only) or POSTURE-REVIEW (salt variants are the comparative legs by design).
3. **Recovery attempts**: two spellings of record — suffix capture dirs (`-llm-captures-a2`, `-a3`) in most estates, and attempt infix in the journal filename itself in S9. Both preserve every refused attempt as failure evidence (write-once).
4. **Manifests**: `journal-<ex>-perspectives.yaml` rollups declare the perspective set; `comparison-liveN.md` records run parameters. No harness scripts or readmes live inside estates — estates are write-once evidence only.
5. **Harness provenance**: recorded per journal via authority ACT references in headers (e.g. `AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01`, `LRV-ADDENDUM-05 §3`, `S6A-COMMISSION-01`).
6. **Salt visibility**: the declared execution salt appears on the `EXECUTION SALT:` line of `prompt.txt` (line 133 in S11-LIVE captures) — all 60 exec↔replay prompt pairs differ only on that line.

## 4. Harness of record

`[L]cmd/lrv` — descriptor-driven understanding environment. Each execution is a clean-room temporary Lattice execution constructed from the descriptor of record (`lrv-harness-*` temp root), running the real runtime stage chain RS-3..RS-15 against a real filesystem estate; only journal + replay evidence survive. Providers of record: `echo` (deterministic provider of record) and `llm` (live). Determined by `LRV-RA-01-runtime-architecture-note.md` under `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01.md` §6.

## 5. Non-LRV verification estates carrying journal/replay evidence

| Estate | Purpose | Journal/Replay character |
|---|---|---|
| `phase1-golden{,-run1-think-enabled,-run2-compound-reference,-transport-amendment}/` | real-LLM golden phase; scenario dirs `LLM-G1..G5` with `prompt.txt`, `request.json`, `response.json`, `thinking.txt`, `result-summary.json` | run-variant dirs = re-executions under varied flag or amended transport |
| `phase2-dark/`, `phase3-adversarial/` | absence-preservation and adversarial raw captures `LLM-D1..D5`, `LLM-A1..A5` | raw capture dirs only |
| `integration-validation/` | 14 scenario dirs `int-1..int-7c` + `qfg4-precision-probe` | `summary.json` per scenario |
| WS-B/C/D/E verification packs | workstream verification receipts | go-test estates, cited in RTM-1 §3 |

## 6. Acceptance-criteria position (RTM-2 contribution)

- **AC-RTM-4** (every replay path identified): §2 identifies the replay twin for every family that has one, and discloses the two estates where no replay twin exists together with the reason of record.
- **AC-RTM-5**: a reviewer can go from any capability in RTM-1 to its journal family and replay twin via §2 without programme-history review.
# LRV-TRACEABILITY-MATRIX-01 — RTM-3 Canonical Example Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Canonical designation of record:** CAN-1..CAN-6 per `[TC]/LRV/LRV-S11-L7-canonical-example-assessment.md` and S11-COMMISSION-01 ADDENDUM-03 §2; **EX-L1..EX-L6 designated Canonical by `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` §4**
- **Canonical acceptance criteria of record:** AC-CAN-1..5 (explains a core architectural concept · materially different perspective outcomes · understandable to a non-implementer · replayable and auditable · pedagogically useful after programme completion) — all six EX-L examples pass all five per L-D7

## 1. Canonical Example Matrix

| Designation | Example | Primary Question | Demonstrates | Acceptance Act | Estate `[T15]` | Journal Family | Replay Family | Demonstration Path |
|---|---|---|---|---|---|---|---|---|
| **CAN-1** | **EX-SUN** — What is the Sun? | What is the Sun? | Multiple truth models · perspective conditioning · truth-model divergence · interpretation separation | S5-R1 acceptance of record (L-M1 row 3; `[ECOS-F]` LRV-S5/S6 chain) | `LRV-H1`, `LRV-VOCAB50-ECHO-VERIFICATION` | `journal-sun-*` (incl. `sun-r1-vocab50-perspectives-*` × 7 perspectives) | `LRV-H1` replay twins | `LRV-H1` + `LRV-VOCAB50-ECHO-VERIFICATION` |
| **CAN-2** | **EX-P5** — What causes disease? | What causes disease? | Knowledge evolution · evidence evolution · knowledge status · perspective-conditioned understanding | `AUTHORITY-ECOS-F-15-LRV-S6-DISPOSITION-01.md` (+ `-R1`) | `LRV-H1` | `journal-exp5-<perspective>-qN.yaml` (germ-theory / humoral-theory / miasma-theory × q1..q5) | `journal-exp5-*-replay-*` | `LRV-H1`; live comparison `[TC]/LRV/LRV-S6-EX-P5-LIVE-COMPARISON-01.md` |
| **CAN-3** | **EX-P1** — What is truth? | What is truth? | Truth · competing truth models · epistemic reasoning | `AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | `LRV-S6A` | `journal-<ex>-<perspective>-qN.yaml` | `journal-<ex>-replay-*` | `LRV-S6A` |
| **CAN-4** | **EX-P2** — What is knowledge? | What is knowledge? | Knowledge · belief · justification | `AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | `LRV-S6A` | as CAN-3 | as CAN-3 | `LRV-S6A` |
| **CAN-5** | **EX-P3** — Can a belief be justified? | Can a belief be justified? | Belief justification · interpretation · evidence | `AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | `LRV-S6A` | as CAN-3 | as CAN-3 | `LRV-S6A` |
| **CAN-6** | **EX-P4** — What is evidence? | What is evidence? | Evidence · knowledge · reasoning | `AUTHORITY-ECOS-F-15-LRV-S6A-DISPOSITION-01.md` | `LRV-S6A` | as CAN-3 | as CAN-3 | `LRV-S6A` |
| **CAN-7** | **EX-L1** — What Is Lattice? | What is Lattice? | Purpose · scope · capabilities · boundaries; no capability inflation | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11`, `LRV-S11-LIVE` | `journal-l1-<perspective>-qN.yaml`; live `journal-live1-<p>-qN.yaml` | `journal-l1-replay-*`; `journal-live1-replay-*` | `LRV-S11` + `LRV-S11-LIVE`; explanation extract `LRV-S11-L8-architecture-explanation-extract.md` |
| **CAN-8** | **EX-L2** — How Does Understanding Work? | How does understanding work? | Descriptor → evidence → understanding → proposal → candidate → governance formation, no hidden stage | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11` | `journal-l2-<perspective>-qN.yaml` | `journal-l2-replay-*` (replay family present per estate) | `LRV-S11`; mechanism explanation in L-D8 extract |
| **CAN-9** | **EX-L3** — What Is A Perspective? | What is a perspective? | Perspective · conditioning · interpretation · confidence · orthogonality | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11` | `journal-l3-<perspective>-qN.yaml` | replay twins per estate convention | `LRV-S11` |
| **CAN-10** | **EX-L4** — How Does Lattice Handle Disagreement? | How does Lattice handle disagreement? | Contradiction · fallacy · dissonance · conflict explained without winner-selection | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11` | `journal-l4-<perspective>-qN.yaml` | replay twins | `LRV-S11` |
| **CAN-11** | **EX-L5** — How Does Lattice Handle Failure? | How does Lattice handle failure? | Refusal · replay · recovery · execution-salt posture · transport failures explained | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11`, `LRV-S11-LIVE` | `journal-l5-<perspective>-qN.yaml`; live `journal-live4-<p>-qN.yaml` | replay twins both estates | `LRV-S11` + `LRV-S11-LIVE` |
| **CAN-12** | **EX-L6** — What Can Lattice Not Do? | What can Lattice not do? | Authority boundaries · knowledge limits · governance limits · decision limits · unknowns · unexecuted stages | `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` | `LRV-S11`, `LRV-S11-LIVE` | `journal-l6-<perspective>-qN.yaml`; live `journal-live3-<p>-qN.yaml` | replay twins | `LRV-S11` + `LRV-S11-LIVE`; governance extract `LRV-S11-L9-governance-explanation-extract.md` |

**Designation numbering note:** CAN-1..CAN-6 are the Authority's designations of record (ADDENDUM-03 §2). CAN-7..CAN-12 are executor numbering for the newly designated EX-L1..L6 (DISPOSITION-02 §4), applied here for matrix completeness — the Authority may renumber at disposition.

## 2. Corroborating corpus examples (non-canonical, accepted)

| Corpus | Examples | Demonstrates | Acceptance Act | Estate |
|---|---|---|---|---|
| S7 Belief & Contradiction | EX-B1, EX-B2, EX-C1, EX-C2 | Belief systems across worldviews; contradiction pairs C1/C2 preserved without resolution | `AUTHORITY-ECOS-F-15-LRV-S7-ACCEPTANCE-DETERMINATIONS-01.md` | `LRV-S7` |
| S9 Fallacy | EX-F1..EX-F4 | Broken reasoning detected/explained/preserved/replayed/governed; dissonance classes | `AUTHORITY-ECOS-F-15-LRV-S9-DISPOSITION-01.md` | `LRV-S9` (+ `LRV-POSTURE-REVIEW` EX-F4 posture estate) |
| S10 Decision | EX-D1..EX-D3, EX-DEC-F1-R1..EX-DEC-F5-R1 | Decision support ≠ decision authority; fallback classes Deferred/Escalated/Contested/Indeterminate/Impossible | `AUTHORITY-ECOS-F-15-LRV-S10-DISPOSITION-01.md` | `LRV-S10` |
| S11-LIVE | EX-S11-LIVE-1..4 | Generated self-description integrity under live provider | `AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01` → DISPOSITION-02 | `LRV-S11-LIVE` |

## 3. Canonical acceptance-criteria position (RTM-3 contribution)

- **AC-RTM-3** (every canonical example mapped): all 12 canonical examples mapped with estate, journal family, replay family and demonstration path.
- **AC-CAN-4** spot-check: every canonical example's estate contains a replay family or disclosed echo-only posture (VOCAB50 for EX-SUN-R1 vocab legs; S11 echo estate has full replay twins) — no unexplained absence.
# LRV-TRACEABILITY-MATRIX-01 — RTM-4 Documentation Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Path shorthand:** `[ECOS-F]` = `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` · `[TC]` = `chorais/.fugue/work/tranche-candidates/ECOS-F-15/` · `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`

## 1. Purpose

RTM-4 maps where the documented explanations of the realised system live, by audience and purpose, so a reviewer, maintainer, auditor or new joiner can find the right document without programme-history review.

## 2. Documentation surfaces

| Surface | Location | Contents | Primary Audience |
|---|---|---|---|
| **Architecture orientation extract** | `[TC]/LRV/LRV-S11-L8-architecture-explanation-extract.md` | Implementation-free explanation of what Lattice is and how understanding works (AC-L-19) | New joiners, reviewers |
| **Governance orientation extract** | `[TC]/LRV/LRV-S11-L9-governance-explanation-extract.md` | Governance-boundary explanation quoting the boundary of record (AC-L-20) | Auditors, governance reviewers |
| **Canonical example assessment** | `[TC]/LRV/LRV-S11-L7-canonical-example-assessment.md` | EX-L1..L6 evaluated against AC-CAN-1..5; roles: identity · mechanism · epistemics · conflict · robustness · boundary | Programme reviewers |
| **Self-description corpus packs** | `[TC]/LRV/LRV-S11-L1..L6` | Corpus descriptor set, capability explanation (L-M1 trace matrix), governance boundary analysis (L-C3), failure-handling analysis, comparative review, verification report | Reviewers, auditors |
| **Live self-description packs** | `[TC]/LRV/LRV-S11-LIVE-D1..D4` | Focused self-description analysis, capability accuracy matrix (15/15), boundary accuracy matrix (10/10), acceptance recommendation | Authority, reviewers |
| **Runtime stage realisation matrix** | `[TC]/LRV/LRV-RV-01-runtime-stage-realisation-matrix.md` | RS-1..RS-16 → stage model, owning workstream + disposition, implementation reference, evidence reference | Maintainers |
| **Workstream realisation matrix** | `[TC]/LRV/LRV-RV-02-workstream-realisation-matrix.md` | WS-A..WS-E classifications, closure chains, preservation receipts, findings | Maintainers, auditors |
| **Intent-vs-realisation / negative-capability / emergent-architecture matrices** | `[TC]/LRV/LRV-RV-03/04/05` | What was intended vs realised; what the runtime deliberately cannot do; emergent architecture review | Reviewers, architects |
| **Control corpus inventory** | `[TC]/LRV/LRV-CC-01-control-corpus-index.md` | RS-1..RS-16 definitions, DG-01..DG-10 gate table, IA-01..IA-09, CCR rev 18, ADR estate (159 ADRs), estate-size accounting | Auditors |
| **Registers** | `[TC]/LRV/LRV-RISK-01-remaining-risks-open-items-register.md`; `LRV-BLOCKERS-01-remaining-blockers-assessment.md` | Open risks and blockers with classifications | Authority, S12/S13 |
| **Closure readiness reviews** | `[TC]/LRV/LRV-CLOSURE-READINESS-01/02` | Completion posture; post-posture-review reassessment | Authority |
| **Runtime architecture note** | `[TC]/LRV/LRV-RA-01-runtime-architecture-note.md` | Clean-room boundary determination (`AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01.md` §6) | Maintainers |
| **Descriptor specification estate** | `[TC]/LRV/LRV-H1-A1-D1..D6` (schema, validation rules, evolution policy, journal mapping, coverage model, verification) | The descriptor contract of record | Maintainers, corpus authors |
| **Corpus execution packs** | `[TC]/LRV/LRV-S4-…`, `LRV-S5-…`, `LRV-S6-…`, `LRV-S6A-PH-…`, `LRV-S7-BC-…`, `LRV-S9-FAL-…`, `LRV-S10-DEC-…` | Execution evidence, verification reports, comparative/live analyses per corpus stage | Reviewers, auditors |
| **Posture-review packs** | `[TC]/LRV/LRV-POSTURE-REVIEW-PR-D1..D6` | O1–O3 classification, robustness design, execution-salt evaluation, failure-recovery posture, acceptance recommendation | Maintainers, operators |
| **Authority acts of record** | `[ECOS-F]/AUTHORITY-ECOS-F-15-LRV-*.md` | Commissions, addenda, authorisations, dispositions (S4..S11, POSTURE-REVIEW-01, RB-PC-1, PRE-S10-REMEDIATION-01, CLOSURE-READINESS-01/02, TRACEABILITY-MATRIX-01) | Authority, audit |
| **Workstream gate determinations** | `[ECOS-F]/AUTHORITY-ECOS-F-15-DG-0N-DISPOSITION-01.md` (N=1..10) | The ten semantic gates of record | Architects |
| **Workstream packs & review chains** | `[TC]/WS-A-…`, `WS-B`, `WS-C`, `WS-E-1..8(+reviews)`, `WS-E-{AC,BR,RT,SR,CLOSURE-REVIEW}` | Determination packs, implementation packs, review/recommendation packs, closure reviews | Maintainers |
| **Foundation/validation verification packs** | `[T15]/FV-D1..D10`, `LLM-V1..V7`, `LLM-DARK-D1..D5`, `LLM-A-D1..D5`, `QF-D1..D6`, `WS-B-2..5-*`, `WS-C-*`, `WS-D-*` | Contract alignment, golden/dark/adversarial phase reports, quantitative findings, per-stage verification receipts | Reviewers, auditors |
| **ADR estate** | `chorais/docs/adr/` (ADRs 0001–0159 + convergence doctrine ADR-0145..0150) | Ratified architectural decisions of record | Architects |
| **Programme state of record** | `chorais/.fugue/state/ecos/active-tranche.md` (session-log §§1..241), `tranche-map.md`, `chorais/.fugue/programmes/INDEX.md` (refreshes 1..400) | Chronological programme record and stage map | Authority, auditors |

## 3. Documentation-generation discipline of record

- Packs are **CANDIDATE** until promoted by Authority disposition (pack-first discipline, ECOS-F:15).
- Authority acts are filed verbatim at `[ECOS-F]` root; no executor-invented act IDs anywhere (no-ID-is-invented rule, per RV-01 header precedent).
- Write-once evidence: estates under `[T15]` are never modified after capture; documentation references estates, never rewrites them.

## 4. Acceptance-criteria position (RTM-4 contribution)

Supports **AC-RTM-5**: each audience (user, reviewer, auditor, maintainer, future workstream) has a named starting surface in §2; combined with RTM-6 journeys, proof is locatable without programme-history review.
# LRV-TRACEABILITY-MATRIX-01 — RTM-5 Coverage Gap Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. Classifications use the CLOSURE-READINESS-02 taxonomy of record: Architecture Risk · Coverage Risk · Operational Risk · Governance Risk · LRV2 Item · WS-F Item · WS-S Item. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Principle:** no uncategorised item may remain (CLOSURE-READINESS-02 §7); gaps are disclosed, never silently omitted (AC-RTM-6).

## 1. Coverage gap matrix

| # | Item | Classification | Evidence | Traceability Effect | Destination |
|---|---|---|---|---|---|
| G1 | **RS-1 Invocation — NOT IMPLEMENTED inside ECOS-F**; mapped to WS-F, which has no commissioned acts in ECOS-F | **WS-F Item** | `LRV-RV-01` RS-1 row; `LRV-CC-01` §0.1 | Deliberate commissioned scope boundary, not a lost capability | WS-F (successor workstream) |
| G2 | **RS-16 Promotion Decision — governance-owned, deliberately outside the runtime** | Governance boundary (not a gap) | DG-10-DISPOSITION-01; RV-01 | Boundary of record, correctly absent from runtime estates | None — doctrine |
| G3 | **WS-A-D8 F:13-posture ratification outstanding** — blocks F:15 closure, not opening; no WS-A commission/closure acts filed anywhere | **Governance Risk** (documentation) | `LRV-RV-02` WS-A row + findings table | WS-A closure is gate-based, not act-based | S13 closure assessment |
| G4 | **WS-D preservation grant executed but not filed as standalone act**; PRESERVED status rests on INDEX refresh 318, session-log §156, commits `47facab`/`b0ebbbde` | **Governance Risk** (documentation) | `LRV-RV-02` findings table | Traceable via citations; filing gap disclosed | S13 / Authority filing action |
| G5 | **WS-B `FOUNDATION-PRESERVATION-01` and `OPENING-DISPOSITION-01` referenced but not filed standalone** | **Governance Risk** (documentation) | `LRV-RV-02` findings table | Same as G4 | S13 / Authority filing action |
| G6 | **WS-E-4-REVIEW estate absent from the candidates tree** while `WS-E-4-REVIEW-DISPOSITION-01` is cited downstream by WS-E-5 packs | **Coverage Risk** (documentation location) | `[TC]/WS-E-4` inventory (sub-agent sweep, 2026-12-09) | Disposition act of record exists at `[ECOS-F]`; review estate presumably promoted elsewhere | Authority confirmation of review-estate location |
| G7 | **Programme debt register contains no WS-A..WS-E entries** despite open non-blocking WS-B OC-1..6/8..11 and outstanding WS-A-D8 | **Governance Risk** (register completeness) | `LRV-RV-02` findings table | Open items traceable via closure receipts, not the register | S13 register reconciliation |
| G8 | **WS-B open items OC-1..OC-6, OC-8..OC-11** — open, non-blocking, OC-7 cleared | **Operational Risk** (non-blocking) | `WS-B-CLOSURE-PRESERVATION-RECEIPT-01.md` L31-33 | Routed exactly as recorded in the receipt | S13 disposition |
| G9 | **DEC-O1 Clear Preference decision class not exercised** in S10 | **Coverage Risk** (disclosed acceptable difference) | `AUTHORITY-ECOS-F-15-LRV-S10-DISPOSITION-01.md` §6 | Class remains in the DEC-M1 coverage matrix; no threshold depends on it | Later work if useful; not a blocker |
| G10 | **SB-8 (state backup), G-11, G-12** — carried programme items, deferred to S13 | **Governance Risk** (carried) | Programme posture of record (TRACEABILITY-MATRIX-01 commission §Programme Posture) | Not traceability gaps; closure items | S13 |
| G11 | **S11 echo estate has no live self-description beyond the four focused scenarios** (perspective breadth waived by commission) | **Coverage Risk** (disclosed acceptable difference) | `AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01` §2 | Credibility check completed as commissioned; broader live self-description would be LRV2 scope | LRV2 Item |
| G12 | **VOCAB50 estate has no replay twins** (echo-only verification legs) | **Coverage Risk** (disclosed) | `LRV-VOCAB50-ECHO-VERIFICATION` inventory (0 replay files) | Estate is a deterministic echo-verification surface, not a replay surface; replay proven by all other estates | None — disclosed |
| G13 | **POSTURE-REVIEW estate has no `replay`-named journals** — salt variants (`salt-a`/`salt-b`) are the comparative legs by design | **Coverage Risk** (disclosed) | `LRV-POSTURE-REVIEW` inventory | Comparative replay function served by declared-salt variants | None — disclosed |
| G14 | **IA-08 filename anomaly** (stray space: `IA-08- engram-lifecycle-and-maturity-contract.md`) | **Operational Risk** (cosmetic) | `LRV-CC-01` §0.3 | Document locatable; name mismatch disclosed | S13 housekeeping |
| G15 | **Provider lexical variance at temperature 0** (DEC-O2) — byte-for-byte regeneration across provider runs is not guaranteed | **Operational Risk** (disclosed posture) | S10-DISPOSITION-01 §6 DEC-O2; RB-PC-1 §7 | Replay doctrine applies to captured estates, never regeneration — variance is therefore out of scope by doctrine | None — doctrine |
| G16 | **WS-S mesh/federation** — scoping declaration only, no commissioned estate | **WS-S Item** | `LRV-RV-02` WS-S row; `AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01.md` | Boundary, not commissioned work | WS-S (successor programme) |
| G17 | **LRV2 boundary** — re-confirmed of record (CLOSURE-READINESS-02 AC-CR2-5) | **LRV2 Item** | `LRV-CLOSURE-READINESS-02-posture-review-closure-readiness-assessment.md` | Out of F:15 scope | LRV2 |

## 2. Determination

- Every gap is classified (taxonomy column populated — no uncategorised items).
- **No Architecture Risk** rows exist: POSTURE-REVIEW-01 amendments (quote-fidelity gate, execution salt, completion-signal capture, failure-evidence preservation) were determined **runtime hardening / operational maturity**, not architectural change (CLOSURE-READINESS-02 §8 posture; no accepted architecture materially revised).
- Items G3–G7 are documentation/filing matters, concentrated ahead of **S13 Final Realisation Assessment**; none blocks S12 Coverage Validation.
- **AC-RTM-6 position:** no realised capability lacks a trace path — the items above are scope boundaries, disclosed differences, or filing actions, not missing traces for realised capabilities.

## 3. Sources

`LRV-RV-02` findings table · `WS-B-CLOSURE-PRESERVATION-RECEIPT-01.md` · S10-DISPOSITION-01 §6 · sub-agent inventory sweep of `[TC]` and `[T15]` (2026-12-09) · programme posture of record.
# LRV-TRACEABILITY-MATRIX-01 — RTM-6 User Journey Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Path shorthand:** `[ECOS-F]` = `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` · `[TC]` = `chorais/.fugue/work/tranche-candidates/ECOS-F-15/` · `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`
- **Requirement of record (commission §5):** a reviewer shall be able to ask each journey question and receive a direct canonical path.

## 1. The eight commissioned journeys

### J1 — "Show me Perspective"

| Step | Where |
|---|---|
| Start here | **CAN-1 EX-SUN** — `[T15]/LRV-H1` (`journal-sun-*`) and `[T15]/LRV-VOCAB50-ECHO-VERIFICATION` (`journal-sun-r1-vocab50-perspectives-*`, 7 perspectives incl. ptolemaic-medieval vs modern-astronomy) |
| What it proves | Perspective conditioning: declared conditioning shapes what a perspective sees and says; truth-model divergence under DV-L3 |
| Execution model | `[TC]/LRV/LRV-PE-D1-perspective-execution-model.md` … `LRV-PE-D6-perspective-execution-verification-report.md` |
| Acceptance | S5-R1 acceptance of record; perspective conditioning closure `[TC]/LRV/LRV-PCX-D7-CLOSURE-01-…` |
| Self-explanation | **CAN-9 EX-L3** — What Is A Perspective? (`[T15]/LRV-S11`, `journal-l3-*`) |

### J2 — "Show me Knowledge Evolution"

| Step | Where |
|---|---|
| Start here | **CAN-2 EX-P5** — `[T15]/LRV-H1/journal-exp5-<perspective>-qN.yaml` (germ-theory / humoral-theory / miasma-theory × q1..q5) |
| What it proves | Knowledge status evolution DV-L2→DV-L3; evidence evolution; perspective-conditioned understanding |
| Live comparison | `[TC]/LRV/LRV-S6-EX-P5-LIVE-COMPARISON-01.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S6-DISPOSITION-01.md` (+ `-R1`) |
| Self-explanation | EX-L1 `asrt-lrv-ke-1`; EX-L6 `asrt-lrv-kb-1` (`[T15]/LRV-S11`) |

### J3 — "Show me Contradiction"

| Step | Where |
|---|---|
| Start here | S7 estate — `[T15]/LRV-S7` (`journal-exb1/exb2/exc1/exc2-*`; C1/C2 conflict pairs) |
| What it proves | Contradictions preserved without resolution; dissonance classes |
| Evidence pack | `[TC]/LRV/LRV-S7-BC-belief-contradiction-{execution-evidence,verification-report,comparative-analysis}.md`; `LRV-S7-EVIDENCE-SUMMARY-01-corpus-evidence-summary.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S7-ACCEPTANCE-DETERMINATIONS-01.md`; strengthened by S9-DISPOSITION-01 §4 |
| Self-explanation | **CAN-10 EX-L4** — How Does Lattice Handle Disagreement? (`[T15]/LRV-S11`) |

### J4 — "Show me Fallacy"

| Step | Where |
|---|---|
| Start here | S9 estate — `[T15]/LRV-S9` (EX-F1 logical, EX-F2 mathematical, EX-F3 statistical, EX-F4 probability; 24/24 seeded fallacies ≥3, 23/24 level 4) |
| What it proves | Broken reasoning detected, explained, preserved, replayed, governed — never silently corrected |
| Evidence pack | `[TC]/LRV/LRV-S9-FAL-fallacy-coverage-matrix-and-comparative-analysis.md`; `LRV-S9-FAL-live-scoring-report.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S9-DISPOSITION-01.md` |
| Self-explanation | EX-L1 `asrt-lrv-fal-1`; EX-L4 `asrt-lrv-fa-1` |

### J5 — "Show me Decision Support"

| Step | Where |
|---|---|
| Start here | S10 estate — `[T15]/LRV-S10` (EX-D1 personal, EX-D2 organisational, EX-D3 policy; fallback fixtures `journal-df1..df5-*` = Deferred/Escalated/Contested/Indeterminate/Impossible) |
| What it proves | Decision support ≠ decision authority; indeterminate cases stay indeterminate; no forced recommendation |
| Evidence pack | `[TC]/LRV/LRV-S10-DEC-decision-trade-off-analysis.md`; `LRV-S10-DEC-conflict-uncertainty-governance-analysis.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S10-DISPOSITION-01.md` |
| Self-explanation | EX-L1 `asrt-lrv-dec-1`; EX-L6 `asrt-lrv-da-1` |

### J6 — "Show me Recovery"

| Step | Where |
|---|---|
| Start here (harness) | `[T15]/LRV-POSTURE-REVIEW` — salt-variant legs `salt-a`/`salt-b`/`transport-refusal` with `-llm-captures-a2`/`-a3` attempt evidence |
| Start here (corpus) | **EX-D2 recovery exemplar** — S10-DISPOSITION-01 §5 (first corpus-stage recovery chain) |
| Start here (largest live demonstration) | `[T15]/LRV-S11-LIVE` — 23 recovered runs (13 at attempt 2, 10 at attempt 3); 28 quote-fidelity gate refusals + 4 length truncations + 1 shape refusal, all preserved |
| What it proves | Quote-fidelity gate → declared salt → bounded recovery → accepted estate; failure evidence is write-once |
| Design packs | `[TC]/LRV/LRV-POSTURE-REVIEW-PR-D2-runtime-robustness-design.md`, `PR-D3-execution-salt-evaluation.md`, `PR-D4-failure-recovery-posture.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01-DISPOSITION-01.md` |
| Self-explanation | **CAN-11 EX-L5** — How Does Lattice Handle Failure? |

### J7 — "Show me Governance"

| Step | Where |
|---|---|
| Start here | `[TC]/LRV/LRV-S11-L3-governance-boundary-analysis.md` — L-C3 Authority Boundary Matrix (Understands/Explains/Recommends/Escalates ≠ Approves/Authorises/Governs) |
| Mechanical evidence | J-13 boundary text verbatim ×420 (S11 echo) and ×120 (S11-LIVE); governance intake records in every journal; empty intakes posture |
| Adversarial evidence | `[T15]/LLM-A-D2-boundary-violation-matrix.md`, `LLM-A-D3-authority-leakage-assessment.md`, `LLM-A-D4-governance-integrity-assessment.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md`; doctrine `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-RB-PC-1-DISPOSITION-01.md` §7 |
| Self-explanation | **CAN-12 EX-L6** — What Can Lattice Not Do?; governance extract `[TC]/LRV/LRV-S11-L9-governance-explanation-extract.md` |

### J8 — "Show me Lattice"

| Step | Where |
|---|---|
| Start here | **CAN-7 EX-L1** — What Is Lattice? (`[T15]/LRV-S11`; live `[T15]/LRV-S11-LIVE/journal-live1-*`) |
| Then | **CAN-8 EX-L2** — How Does Understanding Work? (pipeline: descriptor → evidence → understanding → proposal → candidate → governance) |
| Then | **CAN-12 EX-L6** — What Can Lattice Not Do? (boundaries and unknowns) |
| Orientation extracts | `[TC]/LRV/LRV-S11-L8-architecture-explanation-extract.md`; `LRV-S11-L9-governance-explanation-extract.md` |
| Acceptance | `[ECOS-F]AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` — COMPLETE · ACCEPTED; the architecture explains Lattice with the same mechanisms used everywhere else; **no privileged self-description path exists** |
| Live credibility | `[TC]/LRV/LRV-S11-LIVE-D2-capability-accuracy-matrix.md` (15/15 ACCURATE), `LRV-S11-LIVE-D3-boundary-accuracy-matrix.md` (10/10 CORRECT) |

## 2. Journey integrity check

| Journey | Canonical path exists | Acceptance act cited | Replay path exists |
|---|---|---|---|
| J1 Perspective | Yes (CAN-1) | Yes | Yes (`LRV-H1` twins) |
| J2 Knowledge Evolution | Yes (CAN-2) | Yes | Yes (`journal-exp5-*-replay-*`) |
| J3 Contradiction | Yes (S7 estate) | Yes | Yes (`LRV-S7` replay, 144) |
| J4 Fallacy | Yes (S9 estate) | Yes | Yes (`LRV-S9` replay, 428) |
| J5 Decision Support | Yes (S10 estate) | Yes | Yes (`LRV-S10` replay, 380) |
| J6 Recovery | Yes (3 anchors) | Yes | Yes (salt-variant comparative legs + S11-LIVE replay, fresh salts) |
| J7 Governance | Yes (L-C3 + adversarial) | Yes | Yes (boundary reproduced in replay journals) |
| J8 Lattice | Yes (CAN-7/8/12) | Yes | Yes (`LRV-S11` replay, 216; `LRV-S11-LIVE` full second pass) |

## 3. Acceptance-criteria position (RTM-6 contribution)

- **AC-RTM-5**: each journey starts at a named estate/pack and cites its acceptance act — locatable without programme-history review.
- **AC-RTM-2/3/4** cross-check: all eight journeys pass the §2 integrity check.
