# LRV-CEM-D1 — Coverage Evidence Matrix

**Programme:** ECOS-F:15 LRV · **Commission:** AUTHORITY-ECOS-F-15-LRV-COVERAGE-EVIDENCE-MATRIX-01 (companion to S12)
**Status:** CANDIDATE — executor matrix, awaiting Authority disposition
**Purpose:** for every substantive capability claim about Lattice, answer *where did this come from, where is it explained, implemented, demonstrated, tested, accepted* — permitting a future agent to answer **"why do we believe this capability exists?"** without programme-history review.
**Inputs:** RTM-1..6, CV-D1..D6, two read-only lineage sweeps (2026-12-09: RTM inventory + code/docs lineage), accepted dispositions.
**Row key:** one row per realised capability (37, matching CV-D1). Coverage Status reproduces CV-D1 verbatim. Traceability Path = RTM-1 §row · CV-D1 ID.

## Lineage postures of record (disclosed, apply across rows)

1. **Act-governed runtime layer:** the clean-room runtime (descriptor, confidence, interpretation, salt, quote-fidelity gate, journal) has **zero ADR coverage**; its design sources of record are commission acts, runtime contracts and workstream packs. Recorded as a lineage *category*, not a gap (CEM-D2).
2. **Section B column adaptation** (RTM-1, disclosed at MATRIX-01): implementation capabilities evidenced through Go verification estates + harness journals + corpus carriage.
3. **Hedge:** capability A1's originating act is cited as the S5-R1 act chain (no S5 disposition file located at `[ECOS-F]` root — disclosed in CV-D6 §6.2).
4. **Code locations** are package/file-level from the 2026-12-09 sweep; B9/B10 are recorded at package level (disclosed, CEM-D2).

## Section A — Semantic & Epistemic Capabilities (A1..A18)

| # | Capability / Claim | Origin | Design Source | Code Location | Runtime Surface | Demonstration Example | Test Evidence | Acceptance Act | Traceability Path | Coverage Status |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Truth Models — multiple truth models on one subject, divergence preserved | Canonical question "What is the Sun?" (multi-truth-model design concern) | ADR-0140 (object schema inheritance) + programme planning of record (PLANNING-RECONCILIATION-01) | Understanding + perspective layers (`internal/understanding/`, `internal/perspective/`) | Truth-model records + interpretation separation in journals; reproduced in replay | CAN-1 EX-SUN (LRV-H1 + VOCAB50) | `LRV-S5-SUN-execution-evidence(+addendum-01)`; H1 verification | S5-R1 act chain (hedged citation — disclosed) | RTM-1 §A1 · CV-D1 A1 | FULLY COVERED |
| A2 | Knowledge Evolution — knowledge status changes as evidence evolves | EX-P5 disease question (knowledge-evolution concern) | Programme planning of record; act/contract pack (disclosed category) | Understanding/knowledge-status layer (`internal/understanding/`) | Knowledge-status + evidence-evolution records; replay reproduction | CAN-2 EX-P5 (LRV-H1) | S6 execution + live comparison packs | `S6-DISPOSITION-01(+R1)` | RTM-1 §A2 · CV-D1 A2 | FULLY COVERED |
| A3 | Truth (epistemic reasoning as a subject) | EX-P1 "What is truth?" | Philosophy Track commission (S6A); act/contract pack (disclosed) | `internal/understanding/` + perspective layers | Epistemic reasoning records; replay reproduction | CAN-3 EX-P1 (LRV-S6A) | PH packs (echo + live); S6A verification report | `S6A-DISPOSITION-01` | RTM-1 §A3 · CV-D1 A3 | FULLY COVERED |
| A4 | Knowledge (concept as subject) | EX-P2 "What is knowledge?" | as A3 | as A3 | as A3 | CAN-4 EX-P2 (LRV-S6A) | as A3 | `S6A-DISPOSITION-01` | RTM-1 §A4 · CV-D1 A4 | FULLY COVERED |
| A5 | Belief Justification | EX-P3 "Can a belief be justified?" | as A3 | as A3 | as A3 | CAN-5 EX-P3 (LRV-S6A) | as A3 | `S6A-DISPOSITION-01` | RTM-1 §A5 · CV-D1 A5 | FULLY COVERED |
| A6 | Evidence (concept as subject) | EX-P4 "What is evidence?" | as A3 + WS-D-UR-01 §5 (quotation-only evidence posture) | as A3 | Evidence-record carriage; quote-fidelity gate protects evidence integrity | CAN-6 EX-P4 (LRV-S6A) | as A3 | `S6A-DISPOSITION-01` | RTM-1 §A6 · CV-D1 A6 | FULLY COVERED |
| A7 | Perspective Conditioning — per-perspective understanding, orthogonality | Perspective/lens design concern (canonical pair CAN-1 in action / CAN-9 as concept) | **ADR-0121** (perspective/lens) | `internal/perspective/` + `internal/lens/` | Per-perspective journals ×all estates; comparative replay model (PE-D4) | CAN-1 + CAN-9 (all estates) | `LRV-PE-D1..D6`; `PCX-D7-CLOSURE-01` | `PCX-D7-CLOSURE-01-DISPOSITION-01` | RTM-1 §A7 · CV-D1 A7 | FULLY COVERED |
| A8 | Confidence Families — 50-family registry, unknown refused not coerced | REGISTRY-ARCHITECTURE programme (vocabulary/registry concern) | `REGISTER-ACT-01/02` + `CONFIDENCE-FAMILY-REGISTRY-01` review pack (act-governed — no ADR, disclosed) | `internal/confidence/confidence.go` | Confidence records in all journals; reproduced in replay | CAN-9 (explicit secondary subject) | QF-D* quantitative packs | `REGISTER-ACT-02` (+REVIEW-01) | RTM-1 §A8 · CV-D1 A8 | FULLY COVERED |
| A9 | Interpretation Vocabulary — closed 8-class vocabulary, separated from knowledge | REGISTRY-ARCHITECTURE programme | `REGISTER-ACT-01` (act-governed — no ADR, disclosed) | `internal/confidence/confidence.go` (interpretation records) | Interpretation records in all journals; reproduced in replay | CAN-9 / CAN-5 (secondary) | `REGISTER-ACT-01-REVIEW-01` | `REGISTER-ACT-01(+REVIEW-01)` | RTM-1 §A9 · CV-D1 A9 | FULLY COVERED |
| A10 | Contradiction — competing positions preserved without resolution | S7 commission (belief & contradiction design concern) | S7 commission acts + doctrine packs (act-governed, disclosed) | Conflict/contradiction carriage in understanding layer (`internal/understanding/`) | C1/C2 conflict-pair records; replay reproduction | LRV-S7 (EX-B1/B2/C1/C2) + CAN-10 | BC packs (echo + live); S7 verification report | `S7-ACCEPTANCE-DETERMINATIONS-01` | RTM-1 §A10 · CV-D1 A10 | FULLY COVERED |
| A11 | Cognitive Dissonance & Conflict — five dissonance classes preserved | S9 commission (dissonance classes) | S9 commission acts (act-governed, disclosed) | `internal/understanding/` conflict carriage | Dissonance-class records; replay reproduction | LRV-S9 (EX-F families) + CAN-10 | S9 comparative/coverage packs | `S9-DISPOSITION-01` §4 | RTM-1 §A11 · CV-D1 A11 | FULLY COVERED |
| A12 | Fallacy Detection — broken reasoning preserved, never silently corrected | S9 commission (fallacy taxonomy) | S9 commission acts (act-governed, disclosed) | `internal/understanding/` fallacy records | Fallacy classification + explanation records; replay | LRV-S9 (24/24 seeded ≥3; 23/24 =4) + CAN-10 | FAL packs incl. live scoring report | `S9-DISPOSITION-01` | RTM-1 §A12 · CV-D1 A12 | FULLY COVERED |
| A13 | Decision Support ≠ Decision Authority — options/trade-offs/conflicts without silent winner | S10 commission (decision formation concern) | S10 commission + addenda (act-governed, disclosed) | `internal/understanding/` decision records | Trade-off matrix + governance-intake records | CAN-7 `asrt-lrv-dec-1` + CAN-12 (secondary); LRV-S10 (EX-D1..D3) | DEC packs + live comparison pack | `S10-DISPOSITION-01` | RTM-1 §A13 · CV-D1 A13 | FULLY COVERED |
| A14 | Decision Indeterminacy — fallback classes never collapse into preference | S10 ADDENDUM-02 (indeterminacy fixtures) | S10 addenda (act-governed, disclosed) | `internal/understanding/` decision-failure-mode records | Fallback-class records (`journal-df1..df5`); replay | CAN-12 `asrt-lrv-da-1`; LRV-S10 fallback fixtures echo + live | Fallback appendix in S10 live pack | `S10-DISPOSITION-01` §4 | RTM-1 §A14 · CV-D1 A14 | FULLY COVERED |
| A15 | Recovery — quote-fidelity gate → declared salt → bounded retry → accepted estate | POSTURE-REVIEW-01 (O1 quote-fidelity corruption; recovery design) | PR-D2 runtime-robustness design + PR-D3 salt evaluation (act-governed, disclosed) | QF gate + explanation-shape `cmd/lrv/recovery.go`; salt `cmd/lrv/main.go -llm-salt` (~L117–199) | Recovery attempt dirs; `EXECUTION SALT:` prompt line; completion signals | CAN-11 EX-L5; 3 anchors: POSTURE-REVIEW salt legs · EX-D2 exemplar (S10 §5) · S11-LIVE 23 recoveries | PR-D4 failure-recovery posture pack | `POSTURE-REVIEW-01-DISPOSITION-01` | RTM-1 §A15 · CV-D1 A15 | FULLY COVERED |
| A16 | Replay — validate captured estate, never regenerate (RB-PC-1 §7 doctrine) | H1 replay/digest spec concern | `LRV-H1-D3-digest-replay-specification` + RB-PC-1 act | `internal/understandingevent/replay.go` (J-14 reproduction) + replay twins across estates | J-14 Replay Transcript (stage digests Original=Replay); replay journals | CAN-8 + CAN-11; 7 of 9 estates carry replay families (1,000+ entries) | Digest-replay spec + replay matrices (RTM-2) | `RB-PC-1-DISPOSITION-01` §7 | RTM-1 §A16 · CV-D1 A16 | FULLY COVERED |
| A17 | Governance Boundary — understanding proposes, governance decides; 0 bypass | Governance-boundary doctrine (runtime never self-governs) | **ADR-0124/ADR-0141** (governance) + DG-10 | Intake seam `internal/journal/journal.go` (J-13) + `cmd/lrv/main.go` RS-15 (~L531) | J-13 governance boundary text verbatim ×540; empty intake posture; adversarial estates | CAN-10 + CAN-12; LLM-A-D2/D3/D4 adversarial packs | Adversarial verification packs; S11 L-C3 boundary matrix | `S11-DISPOSITION-02` (L-C3); DG-10 | RTM-1 §A17 · CV-D1 A17 | FULLY COVERED |
| A18 | Self-Description — Lattice explains itself with no privileged path | S11 commission (self-demonstration falsification attempt) | S11 commission + addenda (act-governed, disclosed) | Same runtime flow as every subject (`cmd/lrv/` + `internal/harness/` — no special-case path) | EX-L1..L6 journals; live scenario journals; claim scan with evidence_ordinals | CAN-7..CAN-12 (the subject itself); S11-LIVE 4 scenarios | L1..L9 + LIVE-D1..D4 packs; 15/15 + 10/10 accuracy | `S11-DISPOSITION-02` | RTM-1 §A18 · CV-D1 A18 | FULLY COVERED |

## Section B — Runtime Realisation Capabilities (B1..B19)

| # | Capability / Claim | Origin | Design Source | Code Location | Runtime Surface | Demonstration Example | Test Evidence | Acceptance Act | Traceability Path | Coverage Status |
|---|---|---|---|---|---|---|---|---|---|---|
| B1 | Descriptor-driven clean-room execution — every run begins at descriptor validation | Descriptor-execution design concern (WS-A / H1 harness) | `LRV-H1-A1-D1..D6` descriptor packs + `WS-A-D13` + `LRV-RA-01` | `internal/descriptor/descriptor.go` | Descriptor digest in every journal; harness journals | CAN-8 (descriptor explicit); `journal-exk1-harness{,-descriptor,-lens}` | H1-A1-D6 verification report | `PC02-DISPOSITION-01` §6 (per RA-01) | RTM-1 §B1 · CV-D1 B1 | FULLY COVERED |
| B2 | Runtime stage chain RS-1..RS-16 executed per stage model | Stage-model design concern (DG-10 doctrine + runtime mapping) | DG-10 determination pack + `LRV-RV-01` stage matrix | `cmd/lrv/main.go` (RS orchestration) | Stage identifiers in journals; J-14 per-stage reproduction | CAN-8 (pipeline = chain); all estates RS-3..15 | RV-01 matrix + estate verification reports | `DG-10-DISPOSITION-01` + runtime mapping | RTM-1 §B2 · CV-D1 B2 | FULLY COVERED |
| B3 | Perspective Runtime (RS-3/RS-4) selection + working set | WS-C milestone concerns (C1-1..5) | WS-C-1 dispositions + `LRV-RA-01` | `internal/perspective/` | Per-perspective journals ×all estates | CAN-9 | C1 verification packs (M-C1-1..5) | `WS-C-M-C1-1..5-DISPOSITION-01`; `WS-C-CLOSURE-DISPOSITION-01` | RTM-1 §B3 · CV-D1 B3 | FULLY COVERED |
| B4 | Lens Chain + Eligibility Set (RS-5/RS-6) | Lens-divergence design concern | WS-C-2 packs (D1..D8) + `LRV-RA-01` | `internal/lens/` | Lens carriage in journals; lens divergence at CAN-1 | CAN-1 (ptolemaic vs modern astronomy) + CAN-9 | WS-C-2-D1..D8 + execution verification | `WS-C-2-REVIEW-DISPOSITION-01` (+closure) | RTM-1 §B4 · CV-D1 B4 | FULLY COVERED |
| B5 | Generation Pipeline (RS-7..RS-10) — echo + llm providers, UR structure | Understanding-generation design concern | **ADR-0123** (understanding) + ADR-0104 (candidate sets) + ADR-0116 (assertions) | `internal/generation/` (candidate/proposal/result/echo.go) | Understanding-result records in journals; echo byte-identical on replay | CAN-8 | WS-D stage verification packs; WS-D-UR-01 review | `WS-D-RS7-RS8`, `WS-D-RS9-RS10` dispositions; `WS-D-CLOSURE-DISPOSITION-01` | RTM-1 §B5 · CV-D1 B5 | FULLY COVERED |
| B6 | Proposal / Candidate / Engram construction (RS-11/13/14) — candidates are conditions, never records | Candidate/engram design concern | **ADR-0104** (candidate sets) + **ADR-0122** (engram) | `internal/generation/` (proposal/engram) + `internal/understandingevent/construct.go` | Proposal/candidate/engram records in journals + replay | CAN-8 (formation narrative) | WS-D stage verification packs | `WS-D-RS11/RS13/RS14` dispositions | RTM-1 §B6 · CV-D1 B6 | FULLY COVERED |
| B7 | Governance Handoff (RS-15) — intake only, generators never execute governance | Governance-handoff doctrine concern | **ADR-0124/ADR-0141** (governance) + DG-10 RS-16 boundary | `internal/journal/journal.go` (J-13) + `cmd/lrv/main.go` RS-15 | J-13 boundary verbatim ×540; intake-empty posture; escalation records | CAN-12 + CAN-10 | WS-D RS-15 verification; adversarial packs | `WS-D-RS15` verification; DG-10 | RTM-1 §B7 · CV-D1 B7 | FULLY COVERED |
| B8 | Understanding Event Lifecycle (RS-2/RS-12) — completion boundary sole-path, immutable after Complete | Event-lifecycle design concern | WS-B-4 milestone packs + `WS-B-CLOSURE-DISPOSITION-01` | `internal/understandingevent/` (construct/completion/signals.go) | Event records in journals; replay reconstruction | CAN-8 | `FV-D3` + M-B4-4 completion-boundary verification | `WS-B-4-M-B4-*` dispositions | RTM-1 §B8 · CV-D1 B8 | FULLY COVERED |
| B9 | Identity & Attribution — attribution records carried with understanding | Identity/attribution design concern (WS-B-2/3) | WS-B-2/WS-B-3 disposition chains + `WS-B-1-D1..D3` foundation packs (act-governed — no ADR, disclosed) | Package-level `internal/understandingevent/` (disclosed) | Identity/attribution records in journals + replay | Indirect via CAN-8 formation narrative | `FV-D2` verification | `WS-B-2-M-B2-*`, `WS-B-3-M-B3-*` dispositions | RTM-1 §B9 · CV-D1 B9 | PARTIALLY COVERED |
| B10 | Engram Contract — construction contract of record | Engram-contract design concern (WS-B-5) | `WS-B-5-M-B5-7-DISPOSITION-01` chain + `M-B5-6-D6` completion report (act-governed — no ADR for contract posture, disclosed) | `internal/generation/engram.go` (package-level ref — disclosed) | Engram records in journals + replay | Indirect via CAN-8 | Engram packs + completion report | `WS-B-5-M-B5-7-DISPOSITION-01` | RTM-1 §B10 · CV-D1 B10 | PARTIALLY COVERED |
| B11 | Signal Family Registry (WS-E stimulus layer) | Stimulus-family design concern | WS-E-1 chain packs (act-governed — no ADR, disclosed) | `internal/stimulus/family` | Stimulus-family records surfaced via runtime behaviour layer | None (MC-3 enrichment destination — LRV2/WS-F) | RAT-E1 Go suite | `WS-E-1-REVIEW-DISPOSITION-01` chain | RTM-1 §B11 · CV-D1 B11 | PARTIALLY COVERED |
| B12 | Handler Framework & Registration | Handler-registration design concern | WS-E-2 chain (C-1 remediation) (act-governed, disclosed) | `internal/stimulus/behaviour/runtime.go` | Handler registration behaviour | None (MC-3) | WS-E-2 D/E packs + Go suite | `WS-E-2-REVIEW-DISPOSITION-01` | RTM-1 §B12 · CV-D1 B12 | PARTIALLY COVERED |
| B13 | Review Candidate Generation | Review-candidate design concern | WS-E-3 chain (act-governed, disclosed) | `internal/stimulus/behaviour/candidate.go` | Review candidate proposals | None (MC-3) | 25-test RAT-E3 suite | `WS-E-3-REVIEW-DISPOSITION-01` (PASS) | RTM-1 §B13 · CV-D1 B13 | PARTIALLY COVERED |
| B14 | Re-Evaluation Behaviour | Re-evaluation design concern | WS-E-4 chain (act-governed, disclosed) | `internal/stimulus/behaviour/reevaluation.go` | Re-evaluation behaviour | None (MC-3) | WS-E-4 D1..D6 packs + Go suite (estate location unconfirmed — G6) | `WS-E-4-REVIEW-DISPOSITION-01` | RTM-1 §B14 · CV-D1 B14 | PARTIALLY COVERED |
| B15 | Maturity Advancement — "might have increased, never has" | Maturity design concern | WS-E-5 chain (act-governed, disclosed) | `internal/stimulus/behaviour/maturity.go` | Maturity advancement behaviour | None (MC-3) | WS-E-5 D/E packs + `E5-R-TM-01` | `WS-E-5-REVIEW-DISPOSITION-01` (PASS) | RTM-1 §B15 · CV-D1 B15 | PARTIALLY COVERED |
| B16 | Governance Decision Execution — strongest Go-verification estate in WS-E | Governance-decision-execution design concern | WS-E-6 chain + `WS-E-CLOSURE-AND-PRESERVATION-01` (act-governed, disclosed) | `internal/stimulus/behaviour/execution.go` | Governance decision execution (stimulus layer) | None (MC-3) | 45-test battery (Golden/Dark/Failure/Integration) | `WS-E-6-REVIEW-01` chain + closure act | RTM-1 §B16 · CV-D1 B16 | PARTIALLY COVERED |
| B17 | Replay Execution Behaviour (RO-1..RO-5, stimulus level) | Replay-behaviour design concern | WS-E-7 chain (act-governed, disclosed) | `internal/stimulus/behaviour/replay.go` | Stimulus-level replay behaviour (corpus replay separately evidenced at A16) | None (MC-3) | `WS-E7-TM-01` (34 tests) | `WS-E-7-REVIEW-01` chain | RTM-1 §B17 · CV-D1 B17 | PARTIALLY COVERED |
| B18 | Discovery Behaviour (DC-1..DC-6) — runtime may discover and propose, never conclude | Discovery design concern | WS-E-8 chain (act-governed, disclosed) | `internal/stimulus/behaviour/discovery.go` | Discovery proposals | None (MC-3) | WS-E-8 D1..D7 packs + Go suite | `WS-E-8-REVIEW-01` chain | RTM-1 §B18 · CV-D1 B18 | PARTIALLY COVERED |
| B19 | Doctrine Gates DG-01..DG-10 — declared posture in every estate | Programme doctrine layer (gates as governing posture) | DG-03/04/06/07/10 determination packs + RV-01/RV-02/RV-03/RV-04 matrices (act-governed, disclosed) | Gate posture declared in every journal header; enforcement distributed across validation/orchestration (not separately located — disclosed) | "Descriptor-Driven" posture line ×all journals; gate semantics exercised + replay-verified | Embodiment in all canonical estates (disclosed — no gate-dedicated canonical, MC-6) | Ten CLOSED dispositions + determination packs | `AUTHORITY-ECOS-F-15-DG-0N-DISPOSITION-01.md` (N=1..10) | RTM-1 §B19 · CV-D1 B19 | FULLY COVERED |

## Matrix totals

- **Rows:** 37 (18 Section A + 19 Section B) — one per realised capability, matching RTM-1 and CV-D1.
- **Coverage column:** 27 FULLY / 10 PARTIALLY / 0 INSUFFICIENTLY / 0 FUTURE — identical to CV-D1 (no re-classification).
- **Source categories connected:** ADRs (A1, A7, B5, B6, B7) · design packs (DG, WS-B-1, WS-A-D13, H1-A1, RA-01, PE, RV) · commission acts (runtime-layer rows — disclosed category) · code locations (37/37) · runtime surfaces (37/37) · demonstration examples (Section A 18/18 canonical; Section B 9/19 capability-dedicated — remainder disclosed) · test evidence (37/37) · acceptance acts (37/37) · traceability paths (37/37).
- **Every row answers "why do we believe this capability exists?"** via Origin → Design Source → Code → Surface → Example → Test → Act.
# LRV-CEM-D2 — Lineage Gaps Report

**Programme:** ECOS-F:15 LRV · **Commission:** AUTHORITY-ECOS-F-15-LRV-COVERAGE-EVIDENCE-MATRIX-01
**Status:** CANDIDATE
**Purpose:** identify any capability lacking Origin / Code / Demonstration / Verification / Acceptance traceability. Inputs: CEM-D1, lineage sweeps (2026-12-09), CV-D3.

## 1. Determination

**No blocking lineage gaps exist.** All 37 CEM-D1 rows carry: a code location (37/37), a runtime surface (37/37), test evidence (37/37), an acceptance act (37/37) and a traceability path (37/37). Origin and design-source cells are populated for every row; where a design source is an act rather than an ADR, that is a disclosed lineage posture (§2.1), not a missing lineage.

## 2. Non-blocking lineage observations of record

| # | Observation | Class | Why non-blocking | Destination |
|---|---|---|---|---|
| L-1 | **Act-based design sources (category).** The runtime layer (descriptor, confidence, interpretation, execution salt, quote-fidelity gate, journal) has zero ADR coverage; its design lineage is commission acts + runtime contracts + workstream packs. Relevant ADRs exist where architecture was pre-existing (ADR-0121 perspective/lens; ADR-0123/0104/0116 understanding & candidates; ADR-0122 engram; ADR-0124/0141 governance; ADR-0140 object schema). | Lineage posture (category) | Every row still has a named design source; traceability is complete; acceptance acts govern | CEM-D1 discloses per row; future documentation should treat acts as first-class design sources |
| L-2 | **A1 S5-R1 act-chain citation hedge.** No S5 disposition file located at `[ECOS-F]` root; CEM-D1 cites the chain hedged. | Citation hedge | A1 evidence unaffected (two estates, verification packs, 148 replay entries, CAN-1) | S13 housekeeping (carried from CV-D3) |
| L-3 | **G6 — WS-E-4-REVIEW estate location unconfirmed** (disposition of record exists). | Location uncertainty | Downstream citations intact; disposition authoritative | Authority confirmation at S13 |
| L-4 | **RTM-4 surface count 21 vs 22 claimed.** Row 10 "Registers" plausibly spans two files — inference, unreconciled. | Documentation count anomaly | No capability or journey affected | S13 housekeeping (carried from CV-D3 §4.1) |
| L-5 | **B9/B10 package-level code references.** Identity/attribution and engram rows cite package level rather than file level. | Code-reference granularity | Records are carried and replay-verified in every journal; the contract is disposition-governed | Future documentation refinement (no act required) |
| L-6 | **B11..B18 single-workstream-chain dependencies (WS-E).** Evidence is Go verification estates + disposition chains; no corpus replay estate; no canonical demonstration. | Evidence-density concentration (principal CV-D2 finding) | Chains are multi-pack (implementation + review + disposition); by-design test-based estates (disclosed RTM-1 §B adaptation) | CV-D1 PARTIALLY COVERED with named deficiencies; MC-3 canonical enrichment → LRV2/WS-F |
| L-7 | **Canonical density gaps MC-1..MC-6** (CV-D4): confidence families, interpretation vocabulary, WS-E stimulus layer, identity/engram, positive decision support, doctrine gates — each lacks a *capability-dedicated* canonical example while being covered as secondary/embodied. | Canonical-density enrichment | Canonical corpus of record is ratified as-is; 0 material redundancies; all Section A capabilities canonically supported under the disclosed rule | LRV2 enrichment (MC-1..MC-6) |

## 3. Coverage of the five lineage dimensions

| Dimension | Coverage | Gaps |
|---|---|---|
| Origin | 37/37 populated (canonical questions, design concerns, commissions, registry programme, posture review) | 0 |
| Code | 37/37 populated (file/package level per sweep) | 0 (granularity notes L-5) |
| Demonstration | 18/18 Section A canonical; Section B: 9 capability-dedicated / remainder embodied-or-none (disclosed) | MC-1..MC-6 enrichment only |
| Verification | 37/37 (verification packs, quantitative packs, Go suites, adversarial estates, live scoring) | 0 |
| Acceptance | 37/37 (accepted dispositions of record) | 0 (A1 hedge L-2 disclosed) |

## 4. Bottom line

Every realised capability has a complete evidence lineage from design intent through implementation, demonstration, verification and acceptance. The recorded observations are disclosed postures, granularity notes, enrichment destinations and S13 housekeeping items — **none blocks S13, documentation generation, or future workstream consumption of the matrix**.
# LRV-CEM-D3 — Documentation Generation Readiness Assessment

**Programme:** ECOS-F:15 LRV · **Commission:** AUTHORITY-ECOS-F-15-LRV-COVERAGE-EVIDENCE-MATRIX-01
**Status:** CANDIDATE
**Purpose:** determine whether future agents could reliably generate User / Developer / Governance / Architecture documentation from the CEM-D1 matrix alone (with CV-D1..D6 and accepted packs as supporting evidence).

## 1. Audience assessments

| Audience | Readiness | Basis | Caveats |
|---|---|---|---|
| **User Documentation** | **HIGH** | CV-D5: 10/10 user journeys PASS, each with a canonical example, acceptance act and replay path; CAN-1..12 explanations pass AC-CAN-1..5 (understandable to a non-implementer, per S11 L-D7/L8); S11 orientation extracts (L8/L9) already exist as reusable packages | None material |
| **Developer Documentation** | **HIGH-MEDIUM** | CEM-D1: 37/37 code locations (file/package level), runtime surfaces, test evidence and acceptance acts; descriptor/validation/orchestration packages identified with file-level precision | B9/B10 recorded at package level (L-5); B11..B18 evidence is Go-test estates rather than corpus walkthroughs — developer docs should cite the RAT suites and disposition chains directly |
| **Governance Documentation** | **HIGH** | A17/B7: J-13 boundary carriage ×540, intake-empty posture, adversarial estates; L-C3 Authority Boundary Matrix (S11); RB-PC-1 §7 replay doctrine; recovery governance (PR-D4); 0 governance bypass across the programme | None material |
| **Architecture Documentation** | **HIGH** | RV-01 stage matrix + DG-10 doctrine + LRV-RA-01 runtime architecture note + S11 L8 architecture extract; CEM-D1 lineage columns give origin→design→code→surface per capability | Act-governed runtime layer (L-1): architecture docs must present commission acts and contract packs as first-class design sources alongside ADRs, since the runtime layer has no ADR coverage |

**Overall: READY.** The matrix supports reliable documentation generation for all four audiences.

## 2. Generation-readiness tests

1. **Per-claim provenance test:** for every CEM-D1 row, a future agent can assemble a claim → evidence → replay → acceptance chain without programme-history review. **PASS (37/37).**
2. **Journey test:** the ten user journeys resolve to example + act + replay path directly. **PASS (10/10).**
3. **Concept test:** the canonical corpus (12 examples, 0 material redundancies) supplies primary explanatory material for all Section A concepts. **PASS.**
4. **Boundary test:** governance and authority boundaries are evidenced in-estate (J-13 verbatim, adversarial packs, fallback fixtures) — docs can quote accepted estates rather than narrative claims. **PASS.**
5. **Negative-posture test:** what Lattice does *not* do (no self-authorisation, no silent winner, no silent correction, replay = validate captured estate) is as well-evidenced as what it does. **PASS.**

## 3. Residual generation risks (disclosed)

1. **RTM-4 count anomaly (L-4)** — documentation-surface inventory should be reconciled at S13 before bulk generation.
2. **Act-source density (L-1)** — generation prompts should be instructed to cite acts/contract packs, not to expect ADRs, for runtime-layer rows.
3. **Canonical enrichment MC-1..MC-6** — concepts currently covered only as secondary subjects will need supporting prose from the acts/registries (REGISTER-ACT-01/02) rather than a dedicated canonical walkthrough.

None of the three blocks generation; all are instructions for the generating agent, not evidence deficiencies.

## 4. Determination

**Documentation Generation Readiness: READY.** CEM-D1 + CV-D1..D6 + the accepted packs constitute a sufficient evidence index for User, Developer, Governance and Architecture documentation, and serve as the primary evidence-lineage input into **S13 Final Realisation Assessment** and all future documentation workstreams.
