# WS-E-6-D3 — Governance Decision Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §3, §6, §11 deliverable D3; ADDENDUM-01 §3–§4 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3 candidate machinery (intake, RC-3); RETENTION-DISPOSITION-01 §5 (RL-1) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`GovernanceDecision`, `IntakeDecision`, `DecisionLedger`, `MemoryDecisionLedger`, `deriveDecisionID`, `reservedExecutionMetadata`); runtime wiring in `runtime.go` (`WithDecisionLedger`, `Decisions()`)
- **Architectural basis:** ADDENDUM-01 §4 — GD-1..GD-5 as first-class, closed dispositions; commission §1 — Runtime ≠ Governance, Candidate ≠ Decision, Decision ≠ Execution

---

## 1. The decision classes (closed)

`DecisionClasses()` — exactly five, in commissioned order; the runtime shall not create additional governance states (ADDENDUM-01 §4):

| Class | Meaning | Execution |
|---|---|---|
| GD-1 Accepted | the governance act approves the candidacy | executes under the promotion classification of record |
| GD-2 Rejected | the act declines the candidacy | recorded; never executes |
| GD-3 Deferred | the act defers determination | recorded; never executes (`TestRATE6D1`, PASS) |
| GD-4 Superseded | the act is replaced by a successor | recorded; only the successor is active (`TestRATE6D3`, PASS) |
| GD-5 Expired | the act lapsed without determination | recorded; never executes (`TestRATE6D2`, PASS) |

**Every class is retained** — a non-accepted decision is recorded with a `noExecutionDetail` explanation of record (`TestRATE6D1/D2/D3`, PASS: decision ledger holds the decision, execution ledger holds nothing).

## 2. Decision identity — derived, never asserted

`DecisionID = deriveDecisionID(IntakeID, Class, DecidedBy)` — a deterministic digest over the cited intake, the decision class and the recorded provenance. A provided identity that does not reproduce is refused at intake, at ledger record and at replay (RAT-E6-F5; `TestRATE6F5ExecutionFabricatesAuthority`, PASS). The derivation means one (intake, class, provenance) triple has exactly one identity: duplicate decision replay re-derives the same identity and collapses onto the decision of record (D6/D7 posture).

## 3. Intake (`IntakeDecision`) — the runtime records, never decides

The intake sequence of record, each refusal typed and loud (rule `WS-E6-D1` unless noted):

1. **Closed classes** — an unknown class refuses (ADDENDUM-01 §4; `TestWSER6DecisionModelClosure`, PASS).
2. **Provenance** — an empty `DecidedBy` refuses: a decision without provenance fabricates authority (RAT-E6-F5; `TestWSER6DecisionProvenance`, PASS).
3. **Decision ≠ Execution at the metadata boundary** — any reserved execution metadata key (`executed`, `execution-outcome`, `execution-result`, `consequence`) refuses: a decision may never carry its own execution outcome (`TestWSER6GuardMetadataExecutionKeys`, PASS — every reserved key refused).
4. **Candidate ≠ Decision** — the decision must cite a candidate of record (AC-E6-10) whose recorded governance intake equals the cited `IntakeID`; a decision may only cite the intake of its own candidate.
5. **Identity derivation** — asserted identities refuse (RAT-E6-F5).
6. **RL-1 durable witness** — the decision embeds `SignalID`, `EventID`, `Source`, `Subjects`, `SignalType` verbatim from the recorded candidate's triggering signal (RETENTION-DISPOSITION-01 §5); lineage validation is enforced.
7. **Duplicate decision replay** — a re-intake of the same derived identity collapses onto the decision of record; when an execution of record exists it is preserved and the replay attempt is recorded as an operational outcome (`DispositionExecutionSuppressed`, F-5/RET-3 — `TestRATE6D6/D7`, PASS).
8. **Retention** — the decision is recorded, whatever its class; only then does a GD-1 decision proceed to execution.

The **recorded** decision (with its ledger-stamped timestamp) is adopted for every downstream resolution, so an executed consequence carries the decision provenance of record — decision identity, provenance and timestamp sufficient for full replay (RSQ-3; `ExecutionRecord.DecidedBy`/`DecidedAt`).

## 4. Governance remains external

The runtime has no type, path or rule by which it *creates* a governance decision: decisions arrive through `IntakeDecision` with recorded provenance, are validated against the candidate of record, and are executed only under the promotion classification of record. Candidate records are never mutated by execution (their status remains `GovernanceIntake`; `TestRATE6I7FutureEvolutionConsumptionBoundary`, PASS — no governance/execution metadata ever appears on a candidate).

## 5. Acceptance criteria evidenced

- **AC-E6-1** — `TestWSER6DecisionModelClosure`, `TestRATE6D1/D2/D3` (PASS).
- **AC-E6-10** (no execution without a recorded decision source) — `TestRATE6F1/F3` (PASS); the execution ledger's own chain floor (RSQ-2) refuses chainless records at record time.
- **AC-E6-8** (execution lineage complete) — RL-1 embedding at intake; `TestRATE6G6` (PASS).

*End of WS-E-6-D3.*
