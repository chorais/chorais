# WS-E-6-D6 — Execution Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §3, §11 deliverable D6; ADDENDUM-01 §3 (RSQ), ADDENDUM-02 §6 (duplicate safeguards), §13 (evidence requirements) -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; RETENTION-DISPOSITION-01 §5 (RL-1); WS-E-6-D1/D3/D4/D5/D9/D10 packs -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`AuditExecutions`, `ExecutionAuditReport`, `executionAuditFindings`)
- **Architectural basis:** commission §3 — Execution Audit; ADDENDUM-02 §13 — every acceptance criterion must produce executable, audit-surface evidence; no criterion satisfied by narrative

---

## 1. The audit surface of record

`AuditExecutions(rt)` produces a deterministic audit over the decision and execution ledgers — decision count, execution count, and findings in deterministic order. Identical runtimes produce identical reports.

## 2. Findings of record (`executionAuditFindings`)

**Decisions of record** (rule `WS-E6-D1`):

1. **Decision replay** — every recorded decision is replayed; a record that does not reproduce from its own provenance is a conformance defect.
2. **Duplicate decision identities** — the same derived `DecisionID` twice in the ledger is a defect: decision intake is ambiguous.
3. **Candidate ≠ Decision** — every decision must cite a candidate of record whose recorded governance intake equals the decision's cited intake; a dangling or inconsistent decision reference is a defect (AC-E6-10).

**Executions of record**:

4. **Execution replay** — every execution is replayed (`ReplayExecution`); any floor failure (RSQ-2 chain, RSQ-3 provenance, GD-1-only, closed vocabularies, promotion-vs-doctrine, identity) is a conformance defect (rule `WS-E6-R1`).
5. **Duplicate execution identities** — the same derived `ExecutionID` twice in the ledger is a defect: duplicate execution succeeded twice (RAT-E6-F7; rule `WS-E6-X1`).
6. **Decision-of-record checks** — an execution whose decision does not exist is a defect (AC-E6-10; RAT-E6-F1, rule `WS-E6-E1`); an execution of a non-accepted decision class is a defect (GD-1-only).
7. **Candidate-of-record checks (RL-1)** — an execution whose candidate does not exist is a defect: the executed chain would dangle (RL-1; rule `WS-E6-A1`) — `TestRATE6F2ExecutionWithoutLineage`, PASS.
8. **Compensation obligations (WS-E6-D9)** — every execution of a durable consequence class must have its governance-bound compensation candidate of record (`compensation-of` citing the execution identity); a bypassed compensation is a defect (RAT-E6-F9; rule `WS-E6-X1`).

**Concurrency over the estate** (rule `WS-E6-X1`):

9. **Concurrency counts** — executions are grouped by (`CandidateID`, `ConsequenceClass`); more than one execution of a **CM-3 Exclusive** or **CM-1 Single** consequence is a classified defect (competing executions must be classified, never coexist silently — RAT-E6-D9); more than one of a **CM-2 Idempotent** consequence is a defect (idempotent classification requires a single execution of record).

## 3. Defects vs disclosures

`ExecutionAuditReport.Defects()` returns findings that block acceptance (conformance defects); `Disclosures()` returns declared scope disclosures (`KindDisclosed`) for the review's DISCLOSED ACCEPTABLE DIFFERENCE classification. The audit itself asserts nothing beyond the records of record — it is deterministic, replayable and auditable (AC-E6-5, AC-E6-14).

## 4. Evidence of record

- `TestRATE6G5ExecutionAuditReconstructsCandidateHistory` — the audit reconstructs candidate → decision → execution history with zero defects (PASS).
- `TestRATE6I3DecisionExecutionAudit` — audit over the full intake path (PASS).
- Negative posture: `TestRATE6F1/F2/F3/F7/F9` demonstrate the named defect classes are detected (PASS); `TestRATE6G8/G10/D6/D7` demonstrate the estate stays defect-free under duplicate execution and duplicate decision replay.

*End of WS-E-6-D6.*
