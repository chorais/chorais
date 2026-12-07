# E7-R-D6 — Findings Register & Authority Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-7-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §9 findings classification, §11 decision thresholds, §12 authority intent -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition

---

## 1. Findings register (act §9 — every finding exactly one class)

| # | Finding | Class |
|---|---|---|
| F-1 | Candidate derivation mirror: `replayCandidateLocked` re-derives candidacy through a disclosed mirror of the WS-E-3 production derivation (`candidate.go` untouched — the accepted WS-E-3..6 estates are fixed inputs); the tightening path is a shared-derivation-helper refactor in a future workstream (disclosed in `VerifyReplays` and WS-E-7-D6 §1) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-2 | RO-2/RO-3 are unreachable for execution targets: chain replay is identity-derived — it reproduces or refuses; there is no partial-equivalence posture over a chain of record (disclosed in WS-E-7-D7 §2; enforced by the audit defecting any such observation as unreachable X1) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-3 | Lock discipline: the candidate replay path holds the runtime lock for its whole body and never dispatches inside the lock; the execution path must not hold the lock (chain replay locks internally) — disclosed in WS-E-7-D2 and reviewed as a correctness posture, not a defect | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-4 | In-memory `MemoryReplayLedger` provider carried from the WS-E-2 provider split (WS-E-2 review F-4 precedent); store-backed providers implement the same `ReplayLedger` interface in later milestones | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-5 | Serial deterministic posture carried forward from the WS-E-2 review F-2 disclosure; replayability and auditability remain strengthened by the posture | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-6 | Suppression pairing is detail-derived: `ReplaySuppressed` dispositions pair to replay targets via the target identity carried in the disposition detail, not a dedicated target-reference field; the audit defects any suppression citing no target of record (WS-E7-A1), so the posture is enforced while detail-derived; tightening path = structured target carriage on the suppression record | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-7 | Gates A–E are executor structuring of the commission's letterless §15 acceptance gate into five executable readiness gates — disclosed in WS-E-7-D6 §2 and proven non-vacuous by the forged-digest Gate-D NOT-READY demonstration | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-8 | Standing gofmt disclosure: two pre-existing formatting offenders outside the WS-E-7 scope (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`), untouched by this workstream; `gofmt -l internal/stimulus` is clean | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-9 | Replay request identity is fully runtime-derived: the request model carries no caller-supplied identity or signal-type field — identity derives over `stimulus.SignalReplayRequested` and the request lineage at every consumption point (the implementation resolution recorded at session-log §174; guard-tested) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-10 | Audit posture over postured outcomes: chain re-verification runs for RO-1 execution-target outcomes only — RO-4 (lawful absence) and RO-5 (lawful escalation) verify through their own evidence of record; re-running their refusals would defect the estate's own lawful posture (WS-E-7-D5 §2) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-11 | CP-1 conformance surveillance is consumed partially (the audit/verification estate only) — surveillance beyond the replay estate was not commissioned and was not built (VR-5; commission §14) | DISCLOSED ACCEPTABLE DIFFERENCE |

**Zero defects of any commissioned class** (act §9): no REPLAY DEFECT, AUDIT DEFECT, RETENTION DEFECT, CLASSIFICATION DEFECT, GOVERNANCE DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT was identified anywhere in the estate.

## 2. Decision thresholds (act §11)

| Threshold requirement | Determination |
|---|---|
| AC-E7-1..15 ALL SATISFIED | met — E7-R-D4 §3, no criterion skipped |
| Gates A–E ALL PASS | met — E7-R-D4 §4, each with evidence |
| Golden 100% PASS | met — G1..G7, 7/7 (fresh run) |
| Dark 100% PASS | met — D1..D5, 5/5 (fresh run) |
| Failure 100% PASS | met — F1..F6, 6/6 (fresh run) |
| Integration 100% PASS | met — I1..I7, 7/7 (fresh run) |
| Zero defects of any commissioned class | met — §1 above |

REJECT conditions (§11): none triggered — no governance boundary violation, no knowledge mutation, replay reconstructs deterministically (G7/I7), outcome classification is complete and closed (G6/F6/closure guard), no fabrication is accepted (identity/digest/lineage re-derivation everywhere). RETURN FOR AMENDMENT conditions: none triggered — replay sequencing explicit (RSQ-1 order via the WS-E-6 chain estate; outcome assignment exhaustive — VR-4), traceability complete (WS-E7-TM-01 — E7-R-D4 §1), capability-map treatment complete (VR-5).

## 3. Authority recommendation

**RECOMMENDATION: PASS**

The WS-E-7 estate answers the Authority's question (act §12) — *what happens when replay becomes first-class behaviour?* — through executable evidence:

- **Replayable**: deterministic replay of candidates and execution chains, two-runtime DeepEqual with chain digests (G7/I7); duplicates collapse onto the outcome of record (D1/D5) — replay explains execution, and the explanation itself replays.
- **Auditable**: a deterministic ten-point audit over identity, lineage, outcome space, stage, retention, duplication, chain reproduction, dispatch pairing, escalation pairing and suppression pairing (G5/I4; the escalated estate audits clean).
- **Retention-aware**: the two-carriage lifecycle — RET-1 transient request, RET-3 Historical immutable outcome bearing the F-8 GuaranteeHistorical replay requirement (I5/G4; no blank retention or guarantee cells in the catalogue).
- **Lineage-preserving**: RL-1 enforced at four layers (request, carriage, ledger, audit) with nothing recorded on refusal (F3); attribution mandatory at request and ledger (F4).
- **Outcome-classified**: the closed RO-1..RO-5 space of record, exhaustively assigned with disclosed per-target reachability, refusing expansion, case variants and bypass (G6/F5/F6/closure guard).
- **Subordinate to governance**: no knowledge mutation, no governance mutation, no authority path — a refused chain is recorded RO-5 and escalates one bounded HR-8 hop; replay raises concerns, governance alone responds (F1/F2/I6/RO-5 posture; Gate E).

And the doctrine of record holds end to end: **Replay explains execution. Execution never explains replay.** — the request→dispatch→outcome→lifecycle→audit chain always begins at the recorded artefact and its lineage (RSQ-1 posture), never at the outcome.

Fresh validation 2026-12-07: `gofmt -l internal/stimulus` clean; `go vet ./...` clean; `go build ./...` ok; `go test -count=1 ./...` 43 packages ok; behaviour package 177 passing / 0 failing; WS-E-7 battery 34/34; prior batteries intact (WS-E-3 25, WS-E-4 29, WS-E-5 27, WS-E-6 45).

The recommendation is recorded only — the disposition remains the Authority's alone.

*End of E7-R-D6.*
