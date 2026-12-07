# E7-R-D2 — Outcome Assignment & Lifecycle Review (Sections C, D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-7-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections C/D, §4 checklists D3/D4 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-7 Replay Execution Behaviour · **Review areas:** Section C — Replay Outcome Assignment (WS-E-7-D3); Section D — Replay Lifecycle Model (WS-E-7-D4)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/replay.go` (`replayCandidateLocked`, `classifyCandidateReplay`, `replayExecution`, `MemoryReplayLedger.RecordReplay`); packs WS-E-7-D3, WS-E-7-D4

---

## 1. Section C — Replay Outcome Assignment (WS-E-7-D3): checklist

- **RO-1..RO-5 complete? — YES.** All five classes of the DG-10-DISPOSITION-01 §13 closed space are assigned by real assignment paths: RO-1 (candidate reproduction; execution chain reproduction), RO-2 (candidate field-difference disclosure), RO-3 (candidate material divergence — abstention, refused proposal, identity non-reproduction, governance-metadata carriage), RO-4 (missing artefact or unresolvable/unusable handler of record, both target kinds), RO-5 (refused execution chain → record-then-escalate). Evidence: G6 (catalogue of five rows, PASS); RO-path tests ×4 (PASS); G1/G3/G7/D2 (RO-1/RO-4/RO-5, PASS).
- **No unclassified outcomes? — YES.** `replayOutcomeClassLawful` closes the space; an unclassified class refuses at `RecordReplay` (WS-E7-X1 — RAT-E7-F6/"RO-6", PASS) and defects in the audit if ever observed. `TestWSER7ReplayOutcomeClosure` (PASS) additionally refuses case variants and near-misses (`""`, `RO-0`, `RO-6`, `reproduced`, `REPRODUCED`) — the space is closed against manufacturing, not merely enumerated.
- **Assignment exhaustive? — YES (VR-4 — see E7-R-D5 §2.4).** Candidate targets assign {RO-1, RO-2, RO-3, RO-4}; execution targets assign {RO-1, RO-4, RO-5}; the union is the full closed space with no unassigned class. Per-target reachability is disclosed, not assumed (finding F-2).
- **Candidate path correct? — YES.** `replayCandidateLocked` mirrors the WS-E-3 production derivation: resolve the candidate of record → resolve its handler of record → require CandidateEmitter capability → re-derive the proposal through the recorded lineage with Source forced to Replay → validate the proposal and any WS-E-4/WS-E-5 nomination floors → re-derive trigger and candidate identity → classify field-by-field. Every failure branch names its outcome class and cites its RAT test in the detail of record (D2 dark-path citation convention). The derived candidate is never written to the candidate ledger — classification only (no mutation, F1).
- **Execution path correct? — YES.** `replayExecution` re-derives the executed consequence of record in RSQ-1 order via `ReplayExecutionChain` (Candidate → Decision → Execution → Outcome — the WS-E-6 estate as fixed input), records RO-1 with the re-derived `ChainDigest`, or records RO-5 and escalates. The recorded digest reproduces deterministically (G7/I7, PASS).
- **Fabrication impossible? — YES.** Three fabrication surfaces, all closed: replay identity (runtime-derived, re-derived at record/dispatch/audit — forged identity refuses, RAT-E7-F6 posture + `TestWSER7GuardRequestIdentity`, PASS); candidate identity (derived candidate identity must reproduce the recorded identity or RO-3 records the divergence — never silently accepted); chain digest (re-derived from the chain of record; a forged digest produces a named WS-E7-R1 audit finding and blocks Gate D — `TestWSER7ReadinessGates`, PASS). Replay fabricating lineage or attribution refuses at RL-1/HR-5 floors (F3/F4 posture).

Required evidence: G3 (PASS — outcome of record assigned exactly once), G6 (PASS), F5 (PASS — stage bypass refused), F6 (PASS — unclassified class refused), RO-path tests ×4 (PASS). All present, all executable.

## 2. Section D — Replay Lifecycle Model (WS-E-7-D4): checklist

- **Request carriage transient? — YES.** The replay request dispatches as a transient RET-1 carriage in the dispatch ledger (F-8 Operational → RET-1); `TestRATE7I5ReplayRetention` (PASS) asserts the carriage retention.
- **Outcome record historical? — YES.** The replay outcome records at the RET-3 Historical floor (RL-2 — the outcome, not the request, bears the F-8 replay guarantee); `RecordReplay` refuses anything below the floor (X1); G4/I3 (PASS — `Retention == RetentionHistorical`, stage Completed, ledger-stamped `At`).
- **RL-1 preserved? — YES.** The outcome record embeds the request's full RL-1 lineage (SignalID, EventID, Source, Subjects) and `RecordReplay` revalidates it as its first floor; the audit re-checks RL-1 over every recorded outcome.
- **RL-2 preserved? — YES.** RET-3 Historical floor at record and audit; no retention dimension weakened anywhere in the estate (carriage RET-1, outcome RET-3 — both per the F-8 family matrix).
- **Lifecycle stages closed? — YES.** The lifecycle of record has exactly one recordable stage: `Completed` — assignment is never bypassed, so a pre-assignment stage refuses at the ledger (RAT-E7-F5, PASS). The two-carriage model (transient request → historical outcome) is the whole lifecycle; no intermediate stage exists to bypass.
- **Duplicate overwrite impossible? — YES.** A duplicate replay identity refuses at `RecordReplay` (X1) and the duplicate *request* collapses onto the outcome of record without re-recording (RAT-E7-D5, PASS — `reflect.DeepEqual` over the ledger of record); the ledger appends only, and `Entries()` returns a defensive copy.

Required evidence: G4 (PASS), I3 (PASS), D5 (PASS), F5 (PASS), F6 (PASS). All present, all executable.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| — | No defect of any commissioned class identified in Sections C or D | — |

**No REPLAY, AUDIT, RETENTION, CLASSIFICATION, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Sections C, D.** Every checklist item is evidenced by the named tests, all PASS.

*End of E7-R-D2.*
