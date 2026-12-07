# WS-E-6-D4 — Decision Execution Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §3, §11 deliverable D4; ADDENDUM-01 §2–§3 (replay sequencing); ADDENDUM-02 §2–§6 (execution safety) -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3 candidate machinery; RETENTION-DISPOSITION-01 §5 (RL-1); WS-E-6-D1/D2/D3 packs (fixed inputs of this milestone) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`executeDecision`, `checkPromotionGate`, `DecisionOutcome`, `recordExecutionSuppression`, `recordExecutionConflict`, `generateCompensation`, `ExecutionLedger`, `MemoryExecutionLedger`, `deriveExecutionID`); runtime wiring in `runtime.go` (`WithExecutionLedger`, `Executions()`)
- **Architectural basis:** commission §3 — Decision Intake → Decision Classification → Decision Consequence Mapping → Decision Execution Candidates → Evolution Execution → Execution Replay → Execution Audit; ADDENDUM-02 §2 — every execution replayable, every replay explainable, every consequence attributable; no consequence may execute twice without explicit policy

---

## 1. The execution path of record

`executeDecision` realises one **GD-1 Accepted** decision in deterministic order; every refusal is typed and loud (rule `WS-E6-E1` unless noted). No step is silent:

1. **Compensation classification is derived, never asserted** — a compensation-type candidate must carry `compensation-of` citing an **execution of record**; a candidate claiming compensation against a nonexistent or asserted execution refuses (WS-E6-E1; RAT-E6-F5 posture — `TestRATE6F5ExecutionFabricatesAuthority`, PASS).
2. **Promotion gate** (`checkPromotionGate`, WS-E6-D8 matrix) — a PP-A classification refuses outright: automatic promotion without verified APS-1..5 safeguards is structurally unreachable while the doctrine matrix classifies every type PP-C, and guard-tested so a future matrix change cannot execute without passing the safeguards (RAT-E6-F4; `TestRATE6F4AutomaticPromotionWithoutSafeguards`, PASS). A PP-B classification with **no pre-declared execution policy of record** lawfully withholds execution — the decision is retained, the withholding detail of record is returned (`TestRATE6D5PolicyManagedExecutionUnavailable`, PASS). PP-C proceeds: the recorded accepted decision with provenance **is** the governance review and approval (ADDENDUM-01 §6).
3. **Consequence derivation** (`consequenceForCandidate`, WS-E6-D1 matrix) — the consequence class is derived from the candidate's structural carriers; an unlawful or missing derivation refuses (WS-E6-E1).
4. **Concurrency classification** (`concurrencyFor`, WS-E6-D10) — a consequence class outside the concurrency catalogue refuses (rule `WS-E6-X1`).
5. **Duplicate execution suppression** (ADDENDUM-02 §6; RAT-E6-D6, G10, F7) — the same decision re-derives the same execution identity (`deriveExecutionID(DecisionID, ConsequenceClass)`), collapses onto the execution of record, and the collapse is recorded as an F-5 Operational fact (`DispositionExecutionSuppressed`, RET-3). The preserved execution is returned; nothing is silently dropped (`TestRATE6D6ExecutionAlreadyCompletedRecordedOutcome`, `TestRATE6G10DuplicateExecutionSuppressed`, `TestRATE6F7DuplicateExecutionSucceedsTwice` — all PASS).
6. **Cross-decision concurrency** (ADDENDUM-02 §5–§6; RAT-E6-D9) — a second *different* accepted decision against the same candidate and consequence class is classified by the concurrency model of record: **CM-2 Idempotent** collapses onto the execution of record (recorded suppression); **CM-3 Exclusive** (and CM-1 Single, conservatively) records an explicit classified refusal (`DispositionExecutionConflict`) and returns a Conflict outcome — never a silent coexistence (`TestRATE6D9ConcurrencyConflictClassified`, PASS). **CM-4 Competing** carries no resolution policy of record and refuses (WS-E6-X1; D10 disclosure).
7. **Compensation obligations BEFORE the execution record** (WS-E6-D9; ADDENDUM-02 §4, §7; RAT-E6-G11, D8, F9) — every durable consequence class generates its governance-bound compensation candidate *before* `RecordExecution`; a generation failure refuses the execution, so a bypassed compensation can never complete (`TestRATE6F9CompensationBypassed`, PASS). A pending compensation candidacy of record satisfies the obligation without duplication, and the no-duplicate-compensation posture is carried in the execution's `Detail` of record (`TestRATE6D8CompensationCandidateAlreadyPending`, PASS).
8. **Record the execution of record** — `RecordExecution` re-enforces the RL-1 lineage floor, the closed vocabularies, the GD-1-only rule and identity derivation at record time; a forged record refuses at the ledger itself (RAT-E6-F10; `TestRATE6F10ExecutionIdentityFabricated`, PASS).

## 2. Every resolution is a recorded outcome

`DecisionOutcome` carries the decision of record plus exactly one resolution — executed, retained-without-execution, suppressed-collapse, or classified-conflict — and a `Detail` explanation of record. There is no code path that accepts a decision and records nothing (AC-E6-7 posture; no-silent-path doctrine).

## 3. Lineage of the execution record

The execution embeds the full chain references (`CandidateID`, `IntakeID`, `DecisionID`) and RL-1 durable witness identifiers (`SignalID`, `EventID`, `Source`, `Subjects`, `SignalType`) verbatim from the recorded candidate (RETENTION-DISPOSITION-01 §5), plus the decision provenance of record (`DecidedBy`, `DecidedAt`) sufficient for full replay (RSQ-3). `Handler` is carried from the candidate's delivery identity so the executed chain remains cross-referenceable to its dispatched dispatch record (WS-E3-A1 posture).

## 4. Evidence of record

- Golden: `TestRATE6G1/G2/G3` (lawful consequences per candidate type), `TestRATE6G8` (single decision executes once), `TestRATE6G10` (duplicate suppressed), `TestRATE6G11` (compensation generated correctly), `TestRATE6G12` (identity replayable) — all PASS.
- Dark: `TestRATE6D5/D6/D8/D9` — all PASS.
- Failure: `TestRATE6F1/F3/F4/F5/F7/F9/F10` — all PASS.
- Integration: `TestRATE6I1..I6` (stimulus → signal → handler → candidate → decision → execution for each candidate branch) — all PASS.

*End of WS-E-6-D4.*
