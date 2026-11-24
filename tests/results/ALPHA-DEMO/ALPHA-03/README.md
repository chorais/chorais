# ALPHA-DEMO:3 Evidence Directory

Tranche: ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal (**CLOSED 2026-11-23 · PASS · OBJECTIVE ACHIEVED**, FM-M7 Closure Act; DECOR-ALPHA-DEMO.3 discharged). Programme determination (same act): **ALPHA-DEMO COMPLETE · SUCCESS** — defining message: "Governed determinism you can watch." Verbatim: `.fugue/history/ALPHA-DEMO/ALPHA-03/AUTHORITY-CLOSURE-ALPHA-03.md`.

This directory receives the tranche's evidence artefacts: demonstration scripts, scenario rehearsal logs, runbook validation runs, and 24-Hour Recall evaluations. Naming convention follows ALPHA-02 (`AD3-*` prefixed artefacts).

## Artefact Index

| Artefact | Status | Content |
|---|---|---|
| `AD3-WP1-NARRATIVE-V1.md` | **v1.0 AUTHORITATIVE (2026-11-23, Authority commission §6.16)** | Authoritative demonstration narrative: six-beat spine maintained; WP1A stage directions per beat; WP1B FM-M3 Final Moment Ranking (evidence-based, component-rehearsal observations; revision trigger at full rehearsal); WP1C AP-1 presentation notes (F-1/F-3 incorporated, binding phrasings); WP1D audience variants |
| `AD3-WP1-NARRATIVE-DRAFT.md` | v0.2 — SUPERSEDED by v1.0; retained as history | FM-M3 three-moments determination; 15-minute spine (7 beats); fallbacks; AP-1 annotations |
| `AD3-WP2-SCENARIO-A-DEVELOPER.md` | AUTHORED — commands re-verified live 2026-11-23 | Author→Validate→Execute→Observe→Replay→Inspect; Compiler Refuses To Guess + Same Source Same Hash; golden-correction disclosure |
| `AD3-WP2-SCENARIO-B-OPERATOR.md` | AUTHORED — rehearsed evidence captured | Observe→Trace→Govern→Verify; Denied Before The Model; X.9 block, safety denial, replay-oracle match; endpoint-independent |
| `AD3-WP2-SCENARIO-C-ENDUSER.md` | **LIVE REHEARSAL COMPLETE — PASS (12/12, 2026-11-23)** | Ask→Congregation→Answer→Explanation→Trust; Governed Congregation; §8 rehearsal record with RC-1..RC-5 evidence and findings F-1/F-2/F-3 |
| `AD3-SCC-LIVE-REHEARSAL.py` + `.log` | Run 2: 12/12 PASS (run 1: 11/12, harness-side bridge-dir mismatch, root-caused) | Clean-environment harness: real SutartiRuntime + uvicorn; cluster manifest `assets/alpha-congregation.json`; 19.8 s congregation; trace hash `32281b01…`; evidence JSON |
| `AD3-WP4-SCENARIO-4-GOVERNED-DISCOVERY-FABRIC.md` | **Stage 4 corruption staging RE-VERIFIED live (2026-11-23, fresh store)** | Six-stage Governed Discovery Fabric arc; byte-identical fs/sqlite/postgres discovery; verified corrupt→DENIED→restore staging commands; labelled-future-direction rule |
| `AD3-WP2A-MOMENT-SCORING.md` | COMPLETE | Per-scenario five-measure scores; superlative verdicts; Authority hypotheses SUPPORTED (with end-user refinement on Most Memorable) |
| `AD3-WP3-LATTICE-NARRATIVE-ASSESSMENT.md` | ACCEPTED (Authority, 2026-11-23) | Position B Governed Discovery Fabric ADOPTED; standalone experience SELECTED; distributed-fabric direction labelled-only |

Scenario-to-WP4 mapping: WP2 Scenario A ≈ WP4 Scenario 2 (Compiler Refuses To Guess); WP2 Scenario B ≈ WP4 Scenario 3 (Denied Before The Model); WP2 Scenario C ≈ WP4 Scenario 1 (Governed Congregation); WP4 Scenario 4 has its own script above.

### AD3-WP5 Operations Suite (AUTHORITATIVE, written against the v1.0 script)

| Artefact | Status | Content |
|---|---|---|
| `AD3-WP5-OPERATOR-RUNBOOK.md` | COMPLETE | WP5A operator-only procedures: environment prep, service startup (`sutarti start` one-origin posture), health verification, per-beat scenario startup, Lattice staging incl. verified corruption/restore, DP-7 provider verification, live rehearsal procedure, shutdown; assumes no prior knowledge |
| `AD3-WP5-PRESENTER-GUIDE.md` | COMPLETE | WP5B beat-by-beat narrative with transition lines, expected timing (rehearsed actuals), audience-reaction notes, pause points, recovery paths, audience-variant delivery notes |
| `AD3-WP5-FALLBACK-MATRIX.md` | COMPLETE | WP5C per-beat fallback matrix + dedicated sections for DP-7 unavailable, congregation execution failure, artefact failure, operator-channel failure, Lattice staging failure, latency blowout; every fallback rehearsed with a scripted line |
| `AD3-WP5-AP1-CHECKLIST.md` | COMPLETE | WP5D one-page signed presenter gate: pipeline-default confidence/dissent values (F-1 — never presented as self-reports or live signals), arbitration labelling, governance present/absent states, future-direction labels, store-vs-participant, standing :2 discipline, lineage honesty |
| `AD3-WP5-GONOGO-CHECKLIST.md` | COMPLETE | WP5E pre-demonstration Go/No-Go: provider, congregation, operator, replay, lattice routes + assets + timing; only two pre-authorised degradations (recorded-run; two-store growth) |

### Full End-to-End Rehearsal (AUTHORITATIVE EVIDENCE)

| Artefact | Status | Content |
|---|---|---|
| `AD3-E2E-REHEARSAL-RECORD.md` | **COMPLETE — 2× full-spine PASS (2026-11-23)** | Go/No-Go GO verdict; Run 1 + Run 2 per-beat results and wall-clock timings; repeatability bar MET (two consecutive runs, zero unrehearsed fallbacks); FM-M3 rankings re-affirmed; F-2 evidence returned to the Authority; runbook amendment recommendation (sqlite dir) |
| `assets/E2E-RUN1-POLLER.log` · `assets/E2E-RUN2-POLLER.log` | PRESERVED | Operator second-window capture for both runs: harness origin (8791) events observed; main origin (8080) truthful-idle — F-2 evidence |
| `AD3-SCC-LIVE-REHEARSAL-RECORDED-FALLBACK.log` · `assets/exec-0-recorded-fallback.json` | PRESERVED | Pre-existing recorded-run fallback evidence (FB-DP7 asset), preserved before the live E2E runs |

### Validation and Recall Evaluation (AUTHORITATIVE, post-E2E)

| Artefact | Status | Content |
|---|---|---|
| `AD3-AC3X-VALIDATION-REPORT.md` | **COMPLETE — READY FOR READINESS REVIEW (AD3-VAL-01)** | AC-3.1–AC-3.6 SATISFIED on recorded evidence; AC-3.7 PARTIALLY SATISFIED (Authority determination reserved to Readiness Review); capability-complete YES with two named governance conditions; no NOT SATISFIED criteria |
| `AD3-WP6-24H-RECALL-EVALUATION.md` | **COMPLETE — NARRATIVE OBJECTIVE ACHIEVED (AD3-WP6)** | Four observer-class primary memories (evidence-backed); FM-M3 all six rankings CONFIRMED, no revision; Lattice message survival assessment with framing dependency; strategic question answered: why, not merely what |
| `AD3-READINESS-REVIEW.md` | **COMPLETE — READY WITH CONDITIONS (AD3-RR-01)** | RR-1..RR-6 answered directly (all YES / governance-and-presentation-only); F-2 resolved OPTION A and posture documented in WP5 suite; conditions C-1 baseline commits (blocks closure only), C-2 runbook amendment, C-3 first-delivery FM-M3 confirmations; closure recommendation issued |
| `AD3-CLOSURE-READINESS-NOTE.md` | **COMPLETE — C-1 + C-2 SATISFIED (Pre-Closure Determination executed, 2026-11-23)** | Baseline commits pushed and evidenced (chorais `415e85ce`→`b47c1a05`, lattice `f46fc39`; origin/main verified both); C-2 runbook amendments recorded; C-3 non-blocking restated; scratch disclosure and observations; ALPHA-DEMO:3 Eligible For Closure Determination |

## Recorded session actions of note

- `chord test` golden-comparison `NameError` root-caused and corrected (one-line `import json`, demonstration-necessary additive correction, **ratification pending**); golden leg verified passing (replay hash `c7143191ce…`, stable across sessions). See session-log §6.7.
- Scenario 4 growth stage re-verified live: request `s4-disc-alpha` byte-identical across filesystem/sqlite/postgres (`record_sha256 e3c46a94…`, `ordering_digest 7c40f47b…`). See session-log §6.9.
- Import-json golden correction **RATIFIED** by the Authority as a Truthfulness Correction (not Capability Expansion). See session-log §6.12.
- Scenario C live rehearsal: congregation `alpha_congregation@1.0.0` (analyst/creative/ethicist) executed live through the governed pipeline twice from clean environments; consensus ranking `ethicist → creative → analyst` both runs. Findings for the Authority: F-1 confidence/dissent displayed are pipeline defaults, not persona self-reports (AP-1 relabelling needed); F-2 one-screen UI still sends a single persona (cluster path proven live but not UI-wired); F-3 governance evidence on this path is one truthful line. See session-log §6.13–§6.14 and scenario script §8.

Closure record: `AUTHORITY-CLOSURE-ALPHA-03.md` + `TRANCHE_CLOSE_SUMMARY.md` (authority-verbatim; includes the ALPHA-DEMO Programme Success Assessment — COMPLETE · SUCCESS) at `.fugue/history/ALPHA-DEMO/ALPHA-03/`; state archive `ALPHA-03/state/`.

Governing records: `.fugue/history/ALPHA-DEMO/ALPHA-03/session-log.md`; commissioning act verbatim at `.fugue/history/ALPHA-DEMO/ALPHA-02/AUTHORITY-COMMISSIONING-ALPHA-03.md`.
