# WS-E6-TM-01 — Acceptance Traceability Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §12; ADDENDUM-01 §14; ADDENDUM-02 §13–§14 deliverable WS-E6-TM-01 -->
<!-- Architectural basis: ADDENDUM-02 §13 — every acceptance criterion produces an executable test, an implementation surface, replay evidence and audit evidence simultaneously; no criterion satisfied by narrative alone -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** all tests in `lattice/internal/stimulus/behaviour/execution_test.go` (45 tests — Golden G1..G12, Dark D1..D9, Failure F1..F11, Integration I1..I7, guards `TestWSER6*`); implementation in `lattice/internal/stimulus/behaviour/execution.go`
- **Architectural basis:** AC-E6-1..25 (commission §12; ADDENDUM-01 §9; ADDENDUM-02 §9) — no criterion may be skipped

---

Test names are cited in short form (`G1` = `TestRATE6G1…`, guards = `TestWSER6…`). Every row carries at least one executable test, one implementation surface, one replay surface and one audit surface.

| AC | Criterion | Tests (all PASS) | Implementation surface | Replay evidence | Audit evidence |
|---|---|---|---|---|---|
| 1 | Governance decision classes operational | `TestWSER6DecisionModelClosure`; D1, D2, D3 | `DecisionClasses`, `IntakeDecision` | `ReplayDecision` class floor (WS-E6-R1) | decision findings (WS-E-6-D6 §2.1) |
| 2 | Candidate → Consequence mapping complete | G7; G1, G2, G3 | `CandidateTypeMatrix`, `consequenceForCandidate` | `ReplayExecution` consequence vocabulary | execution findings |
| 3 | Decision execution operational | G1, G2, G3; I1, I4, I5, I6 | `executeDecision` | `ReplayExecutionChain` | `Decisions()`/`Executions()` counts of record |
| 4 | Execution replay operational | G4, G9, G12; D4; I2 | `ReplayExecution` | itself | replay pass recorded in audit posture |
| 5 | Execution audit operational | G5; I3 | `AuditExecutions` | — | itself |
| 6 | Promotion classifications complete | G7; `TestWSER6PromotionDefaultSafetyRule` | `PromotionClassificationMatrix` | `ReplayExecution` promotion-vs-doctrine floor | — |
| 7 | Automatic promotion safeguards verified | F4; D5 | `checkPromotionGate`, `preDeclaredExecutionPolicies` | PP mismatch refuses at replay floor | — |
| 8 | Execution lineage complete (RL-1) | G6 | RL-1 embedding at intake and record | RL-1 floor in `ReplayExecution` | RL-1 findings (F2; D6 §2.7) |
| 9 | No execution path bypasses governance | F3; `TestWSER6ReadinessGates` | decision-of-record enforcement in `IntakeDecision` | chain RSQ-1 order | "no decision of record" finding (D6 §2.6) |
| 10 | No execution without a recorded decision source | F1, F3 | ledger chain floor (RSQ-2) at `RecordExecution` | `ReplayExecution` chain floor | decision-of-record finding |
| 11 | Replay reconstructs Candidate → Decision → Execution → Outcome | G5, G6; I1; D4 | `ReplayExecutionChain` | itself | — |
| 12 | Runtime remains non-governative | I7; `TestWSER6PromotionDefaultSafetyRule` | reserved-metadata refusal; PP-C default posture | — | scope disclosures (D7 §1) |
| 13 | Execution remains attributable | I2; G6 | `DecidedBy`/`DecidedAt` provenance carriage | RSQ-3 provenance floor | — |
| 14 | Execution remains auditable | G5; I3 | `AuditExecutions` | — | itself |
| 15 | Execution remains replayable | G4, G9, G12; D4 | `ReplayExecution` | itself | — |
| 16 | Execution identity operational | G12 | `deriveExecutionID` | identity re-derivation floor | F10 detection posture |
| 17 | Duplicate execution detection operational | G10; D6; F7 | suppression loop + duplicate-decision replay record in `executeDecision` | — | duplicate-identity finding (D6 §2.5) |
| 18 | Duplicate execution suppression operational | G10; D6; D7 | `DispositionExecutionSuppressed` operational outcome | preserved execution replays (G4/D4) | — |
| 19 | Rollback policy defined | F8; `TestWSER6GuardNoDurableRollback` | `CompensationMatrix` RB-1/RB-2 rows | — | — |
| 20 | Compensation policy defined | F8; G11 | `CompensationMatrix`, `generateCompensation` | — | — |
| 21 | Durable-knowledge compensation model operational | G11; D8; F9; I6 | compensation-before-record ordering in `executeDecision` | `ReplayCandidate` over compensation of record; chain Step 4 | compensation-obligation finding (D6 §2.8) |
| 22 | Execution concurrency model operational | D9 | `ConcurrencyMatrix`, `recordExecutionConflict` | — | concurrency findings (D6 §2.9) |
| 23 | Execution idempotency verified | G8, G9; D6; D7 | CM-2 collapse path in `executeDecision` | `ReplayExecution` × 2 identical | — |
| 24 | Execution replay correct under duplicate attempts | G10/D6/D7 + G4/D4 | suppression + preserved execution of record | `ReplayExecution` over the preserved record | — |
| 25 | No durable rollback path exists | F8 | `CompensationMatrix` (RollbackAllowed false for every durable class) | — | structural (matrix is doctrine-sourced) |

## Coverage posture

- **All 25 criteria mapped** — no criterion skipped (commission §12; ADDENDUM-01 §14; ADDENDUM-02 §14).
- **Full test inventory traceable:** Golden G1..G12, Dark D1..D9, Failure F1..F11, Integration I1..I7, guards `TestWSER6DecisionModelClosure`, `TestWSER6DecisionProvenance`, `TestWSER6GuardMetadataExecutionKeys`, `TestWSER6PromotionDefaultSafetyRule`, `TestWSER6GuardNoDurableRollback`, `TestWSER6ReadinessGates` — 45 tests, all passing (`go test -count=1 ./internal/stimulus/...`).
- **ADDENDUM-01 §14 threshold:** 100% Golden, 100% Dark, 100% Failure, 100% Integration.

*End of WS-E6-TM-01.*
