# LRV-H1-D2 — Runtime → Journal Mapping

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-03 (§3 J-1..J-15 structure, §6 IR checklist) + AUTHORITY-ECOS-F-15-LRV-S3B-COMMISSION-01 (§4 mandatory structure, §5 runtime mapping review, §11 AC-H1-1..12) + AUTHORITY-ECOS-F-15-LRV-PLAN-02-RATIFICATION-01 (S3b stage of the ratified sequence) -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Stage:** S3b — deliverable LRV-H1-D2
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §191; execution receipt at §192
- **Realisation surface:** `[L]` = `lattice/` — package `internal/journal/` (new, additive) + harness CLI `cmd/lrv` (new, additive)
- **Entrypoint of record (decision of commission execution):** `cmd/lrv` is the commissioned harness CLI realising the J-1..J-15 evidence journal for LRV examples. Plan-of-record LRV-PLAN-01 §5 carried the open item "harness CLI entrypoint name to be confirmed" — this pack records the decision: **`go run ./cmd/lrv`** (flags `-root -journal-out -example -corpus-version -executed-at -lenses -confidence`). No pre-existing surface was displaced; `cmd/understanding` remains the Understanding-artefact surface of ECOS-F:8:9 and is deliberately not the journal surface.
- **Additive inventory:** `internal/journal/doc.go`, `internal/journal/journal.go`, `internal/journal/builder.go`, `internal/journal/render.go`, `internal/journal/journal_test.go`, `cmd/lrv/main.go`. **Zero existing files modified** — the realised generation, perspective, lens, understanding, stimulus estates are untouched (frozen-estate discipline held).

---

## 1. Runtime Stage Vocabulary (closed)

| Runtime Stage (journal name) | Runtime Stage of Record | Maps To | Replay Twin? |
|---|---|---|---|
| Perspective Execution | RS-3 | J-5 | Yes |
| Working Set | RS-4 | J-4 / J-5 | Yes |
| Weighted Evaluation | RS-4 | J-5 | Yes |
| Lens Chain Execution | RS-5 | J-6 | Yes |
| Interpretive Synthesis | RS-6 | J-6 | **No — observed stage** |
| Reasoning Goal | RS-7 | J-7 | Yes |
| Understanding Strategy | RS-8 | J-8 | Yes |
| Provider Execution | RS-9 | J-9 | Yes |
| Understanding Result | RS-10 | J-9 | Yes |
| Understanding Event | RS-12 | J-9 | **No — observed stage** |
| Proposal Estate | RS-11 | J-10 | Yes |
| Candidate Estate | RS-13 | J-11 | Yes |
| Engram Candidate | RS-14 | J-12 | Yes |
| Governance Handoff | RS-15 | J-13 | Yes |
| Behaviour Plane | behaviour estate | J-15 | **No — observed stage** |

- 11 of 15 stages have realised Replay twins (the `Replayable()` closed set); Synthesis, Understanding Event and Behaviour Plane are observed stages with no replay twin — recorded as design, not omission (RAT-H1-D4 covers the historical-replay-only posture; F3 refuses any replay claim against an observed stage).
- RS-1 (WS-F scope) and RS-16 (governance scope) are outside the realised runtime per the S2 disposition §5 and have no journal stages — explicitly recorded, not silently omitted.

## 2. Per-Section Mapping (J-1..J-15)

| Section | Journal Field(s) | Source Runtime Surface | Source Record | Source Runtime Stage | Replay Surface | Audit Surface |
|---|---|---|---|---|---|---|
| **J-1 Example Identity** | `Identity.ExampleID / CorpusVersion / ExecutedAt` | harness CLI flags | `-example`, `-corpus-version`, `-executed-at` | caller (pre-chain) | J-1 re-derivation via `Verify` | journal digest lines (J-3 excluded) |
| **J-2 Corpus Version** | `Identity.CorpusVersion` | harness CLI flag | `-corpus-version` (default `lrv-corpus-v1`) | caller | as J-1 | as J-1 |
| **J-3 Execution Timestamp** | `Identity.ExecutedAt` | harness CLI flag | RFC3339; **never digested** (AC-H1-6) | caller | excluded from digest derivation | rendered only |
| **J-4 Input Artefacts** | `Inputs.Records`, `Inputs.WorkingSetDigest` | admission-path records | `FA-PERSPECTIVE` / `FA-LENS` records crafted through the admission route (revision 18 envelope) | RS-3/RS-4 | `ReplayWorkingSet` twin | Working Set Digest; journal digest lines |
| **J-5 Perspective** | `Perspective.*` | `perspective.Execution` | `Execution.Digest`, `PerspectiveID`, `PerspectiveVersion`; weighted-evaluation digest | RS-3 → RS-4 | `ReplayPerspective`, `ReplayWeightedEvaluation` | Perspective Digest + Evaluation Digest |
| **J-6 Lens Chain** | `Lens.*`, `Lens.Stages[]` | `lens.LensExecution` | `LensExecution.Digest`; IES + synthesis digests; per-stage `Position/Lens/Version/Participation` | RS-5 → RS-6 | `lens.Replay` via `LensReplayPin` | Lens Digest, IES Digest, Synthesis Digest |
| **J-7 Reasoning Goal** | `Goal.Aim / Digest` | generation goal estate | goal `Digest` | RS-7 | `ReplayGoal` | Reasoning Goal Digest |
| **J-8 Strategy** | `Strategy.ID / Version / Digest` | `generation.StrategyDeclaration` | strategy `Digest` | RS-8 | `ReplayStrategy` | Understanding Strategy Digest |
| **J-9 Understanding Result** | `Result.*` | generation execution result + event completion | `UnderstandingResult.Digest`; event digest (RS-12); validation outcome; counts | RS-9 → RS-12 | `ReplayProvider`, `ReplayResult`, `ReplayProposals`, `ReplayUnderstandingEvent`, `ReplayCompletion` | Result Digest + Event Digest |
| **J-10 Proposal Estate** | `Proposals.Digest / Count` | generation proposal estate | estate `.Digest` | RS-11 | `ReplayProposalEstate` | Proposal Digest |
| **J-11 Candidate Estate** | `Candidates.Digest / Count` | generation candidate estate | estate `.Digest` | RS-13 | `ReplayCandidateEstate` | Candidate Digest |
| **J-12 Engram Candidate Estate** | `Engram.Digest` | generation engram estate | estate `.Digest` | RS-14 | `ReplayEngram` | Engram Digest |
| **J-13 Governance Intake** | `Governance.Digest / Boundary / Intakes[] / Citations[]` | `generation.GovernanceHandoff` | handoff digest; per-intake `IntakeID/CandidateID/Disposition`; recorded citations (critical flag) | RS-15 | `ReplayGovernanceHandoff` | Governance Digest; raised-citation register (RAT-H1-F5) |
| **J-14 Replay Transcript** | `Replay[]` | per-stage Replay twins | `Original Digest / Replay Digest / Replay Result` (closed `Reproduced/Diverged` vocabulary) | RS-3..RS-15 (11 stages) | the transcript is the replay surface | per-entry digest pair + result |
| **J-15 Behaviour Outputs** | `Behaviour.Present / AbsenceReason / Candidates[]` | behaviour-plane candidate delivery (or disclosed absence) | `SetBehaviourPresent` / `SetBehaviourAbsent(reason)` — mandatory-reason disclosures | behaviour estate | none (observed stage) | presence/absence reason digested |

## 3. Optional-Stage Vocabulary (closed)

| Optional Stage | Maps To | Legitimate Absence |
|---|---|---|
| Understanding Confidence | J-9 posture | Absent posture is legitimate (ACM-3/ACM-5) — disclosed with reason |
| Understanding Event Persistence | J-9 carriage | the harness run persists nothing — disclosed with reason |

Every optional-stage disposition must carry an explicit reason (refused otherwise — additional fail-closed test `TestOptionalAbsentWithoutReasonRefused`).

## 4. Mapping Completeness (AC-H1-9)

Every runtime stage required by the journal is mapped: 15 closed stages + 2 optional stages, zero unmapped stages (RAT-H1-G2 golden test asserts this against the mapping). No journal section is omittable silently (RAT-H1-F1 refuses a build with any missing section).

*End of LRV-H1-D2.*
