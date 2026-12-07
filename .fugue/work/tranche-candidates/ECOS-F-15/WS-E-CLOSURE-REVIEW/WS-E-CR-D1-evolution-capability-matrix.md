# WS-E-CR-D1 — Evolution Capability Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-CLOSURE-REVIEW-01 (COMMISSIONED) §1 purpose, §2 review questions, §4 deliverable D1, §5 closure criteria, §10 authority intent -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 Behaviour Realisation · **Review:** WS-E Closure Review — Evolution Layer Closure
- **Status:** CANDIDATE — closure evidence attached, awaiting Authority disposition
- **Inputs of record:** WS-E-1..WS-E-8 all COMPLETE · ACCEPTED by disposition (AUTHORITY-ECOS-F-15-WS-E-*-REVIEW-DISPOSITION-01 / milestone dispositions); all evidence estates at `.fugue/work/tranche-candidates/ECOS-F-15/WS-E-*/`; `lattice/internal/stimulus/behaviour/` + `internal/stimulus/family/`; fresh validation 2026-12-07 (43/43 packages ok, gofmt clean, behaviour battery 212 PASS / 0 FAIL / 0 SKIP)

---

## 1. The capability matrix of record

Each row answers the Authority's question (act §10) — *what can the realised system do now that it could not do before?* — with the estate evidence that proves it.

| # | Milestone | Capability realised | What the system can do now that it could not before | Estate evidence | Disposition of record |
|---|---|---|---|---|---|
| 1 | WS-E-1 Signal Family Contracts | The closed F-1..F-8 family doctrine: permitted/prohibited outcome classes, retention classes (RT-1..RT-4), replay guarantees, per-family signal types | The behavioural plane has a closed, doctrine-of-record contract space — every family declares what outcomes it may produce, how records are retained, and what replays | `WS-E-1-D1..D6` (registry, outcome matrix, retention registry, replay-guarantee registry, handler-contract registry, conformance report); `family.AdoptedRegistry()` | COMPLETE · ACCEPTED |
| 2 | WS-E-2 Handler Framework & Registration | Registration, conformance enforcement, dispatch ledger, dead-letter handling, replay/retention enforcement | Handlers can register only into conformance; every delivery, failure and unrouted signal is recorded; unhandleable signals escalate to a bounded dead-letter sink | `WS-E-2-D1..D6`; `runtime.go`, `ledger.go`, `deadletter.go`, `policy.go` | COMPLETE · ACCEPTED |
| 3 | WS-E-3 Review Candidate Generation | Governance-bound candidacy: signals produce Review Candidates with RL-1 lineage, HR-5 attribution, derived governance intake (RC-3), no governance carriage (RC-4) | Behaviour can propose: a signal can become a candidate that governance alone may move beyond intake | `WS-E-3` estate; `candidate.go`; RAT-E3 battery | COMPLETE · ACCEPTED |
| 4 | WS-E-4 Re-Evaluation Behaviour | Re-evaluation triggers RE-1..RE-6 producing re-evaluation candidates without collapsing into governance | Behaviour can challenge: previous understanding can be nominated for reconsideration — the runtime may propose that understanding *should* be questioned, never that it *is* wrong | `WS-E-4-D1..D6`; `reevaluation.go` | COMPLETE · ACCEPTED |
| 5 | WS-E-5 Maturity Advancement Behaviour | Maturity evidence model (ME-1..ME-5), maturity candidates, single "might" posture (MaturityMightHaveIncreased sole lawful posture) | Behaviour can recognise maturity: the runtime may conclude maturity *might* have increased — it is structurally incapable of concluding it *has* | `WS-E-5` estate + WS-E-5-REVIEW; `maturity.go` | COMPLETE · ACCEPTED |
| 6 | WS-E-6 Governance Decision Execution | Decision intake (GD-1..GD-5), decision execution, execution replay (Candidate → Decision → Execution → Outcome), audit, compensation (RB-1/RB-2), concurrency (CM-1..CM-4), promotion policy (PP-A/B/C with PP-C default) | Behaviour can execute governance decisions: *Governance Decided. What happens now?* is answered through replayable, auditable, idempotent, compensatable execution — with no execution path bypassing governance | `WS-E-6-D1..D10` + WS-E6-TM-01; `execution.go` | COMPLETE · ACCEPTED |
| 7 | WS-E-7 Replay Execution Behaviour | Replay as first-class behaviour: request → dispatch → outcome (RO-1..RO-5) → lifecycle (RET-1/RET-3) → audit; bounded RO-5 escalation | Replay operates as behaviour, not a verification utility: the system can request, dispatch, classify, audit and escalate replay — without mutating knowledge, governance, lineage or attribution | `WS-E-7` estate + WS-E-7-REVIEW; `replay.go` | COMPLETE · ACCEPTED |
| 8 | WS-E-8 Discovery Behaviour | Discovery categories DC-1..DC-6 (doctrine-determined), discovery candidates with mandatory digest-bound explanation, discovery replay/audit, governance intake | Discovery operates as behaviour: the system can notice, explain *why it believes it noticed*, and preserve that explanation through replay, audit and governance review — without ever concluding | `WS-E-8-D1..D7` + WS-E-8-REVIEW; `discovery.go` | COMPLETE · ACCEPTED |

## 2. Closure criteria (act §5) — preliminary determination

| Criterion | Determination | Evidence |
|---|---|---|
| Contracts = Realised | **Realised** | WS-E-1-D1..D6; `family.AdoptedRegistry()` encodes the F-1..F-8 doctrine of record; drift refuses as architecture defects (WSER8 drift tests, AC-E4-9 posture) |
| Enforcement = Realised | **Realised** | WS-E-2-D1..D6; conformance engine refuses non-conforming registration; dispatch ledger + dead-letter operational |
| Review = Realised | **Realised** | WS-E-3 candidacy path; F-4 requires Candidate outcomes and every review signal resolves to Candidacy or recorded de-duplication (ADR-0136 D1) |
| Re-Evaluation = Realised | **Realised** | WS-E-4 triggers RE-1..RE-6 operational; WS-E-4 disposition runtime determination Operational |
| Maturity = Realised | **Realised** | WS-E-5 evidence model ME-1..ME-5 operational; MaturityMightHaveIncreased sole lawful posture |
| Decision Execution = Realised | **Realised** | WS-E-6 AC-E6-1..25 ALL SATISFIED; execution replay/audit/compensation/concurrency operational |
| Replay = Realised | **Realised** | WS-E-7 AC-E7-1..15 ALL SATISFIED; RO-1..RO-5 complete outcome space of record |
| Discovery = Realised | **Realised** | WS-E-8 AC-E8-1..15 ALL SATISFIED; VR-1..VR-5 all ACCEPTED |

No unresolved behaviour-layer blocker is known to the executor (full assessment in WS-E-CR-D4).

## 3. Review questions (act §2) — preliminary answers, carried to WS-E-CR-D4

- **ER-1 Did WS-E realise the Evolution Layer? — YES (preliminary).** All eight closure criteria Realised (§2); the specialised branch Stimulus → Signal → Handler → Candidate → Governance → Decision → Execution → Replay → Discovery is operational end to end.
- **ER-2 Can behaviour produce governance-bound outcomes? — YES.** WS-E-3 candidacy with RC-3/RC-4; governance intake disposition `Recorded` with no decision.
- **ER-3 Can behaviour challenge previous understanding? — YES.** WS-E-4 re-evaluation triggers operational without collapsing into governance.
- **ER-4 Can behaviour recognise maturity? — YES.** WS-E-5 "might" posture structurally enforced (MaturityHasIncreased impossible).
- **ER-5 Can behaviour execute governance decisions? — YES.** WS-E-6 execution with RSQ-1 replay sequencing, compensation and concurrency control.
- **ER-6 Can replay operate as behaviour? — YES.** WS-E-7 replay request → dispatch → outcome → lifecycle → audit, all operational.
- **ER-7 Can discovery operate as behaviour? — YES.** WS-E-8 discovery with mandatory explanation, proven structurally subordinate (VR-5).
- **ER-8 Do all realised behavioural paths remain subordinate to governance? — YES.** Governance separation is enforced structurally at every layer: closed candidate lifecycles beyond intake, Review-only kind allow-list, family prohibited-outcome matrices (F-1/F-7/F-8 prohibit Candidate/Governed), registry amendment external to the runtime, PP-C promotion default, RO-5 record-then-escalate without decision creation. Full argument in WS-E-CR-D4 §3.

*End of WS-E-CR-D1.*
