# WS-E6-D9 — Compensation Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §10, ADDENDUM-02 §3–§4, §7 deliverable WS-E6-D9 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; RETENTION-DISPOSITION-01 §5 (RL-1); MUT-1..8 posture; WS-E-3 candidate machinery (RC-3: governance-eligible, not governance-approved) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`CompensationMatrix`, `CompensationRow`, `compensationFor`, `generateCompensation`, `compensationNotePending`)
- **Architectural basis:** ADDENDUM-02 §4 — durable knowledge must use compensation; transient execution state may use rollback; no direct rollback of durable knowledge is authorised

---

## 1. RB-1 / RB-2 of record

- **RB-1 Rollback** — the achieved state is removed and restored. Permitted **only** for transient execution state.
- **RB-2 Compensation** — a new action counteracts a previous action. **Required** for all durable knowledge. Consistent with MUT-1..8 and the governing doctrine: Understanding Proposes, Governance Decides, Execution Realises.

## 2. The matrix of record

`CompensationMatrix()` — one row per closed consequence class; no blank rows:

| Consequence Class | Rollback Allowed? | Compensation Required? | Compensation Type | Code | Replay Consequences |
|---|---|---|---|---|---|
| Knowledge | ✗ | ✓ | Knowledge Correction Candidate | `KnowledgeCorrection` | the executed knowledge consequence remains the fact of record; the correction candidate re-enters governance intake against the same lineage |
| Lifecycle | ✓ | ✗ | — | — | transient execution state (RB-1) — a recorded fact whose transient state may be restored without a compensation candidate |
| Maturity | ✗ | ✓ | Maturity Reversal Candidate | `MaturityReversal` | the executed maturity consequence remains the fact of record; the reversal candidate re-enters governance intake against the same lineage (ADDENDUM-02 §3) |
| Confidence | ✗ | ✓ | Confidence Correction Candidate | `ConfidenceCorrection` | the executed confidence consequence remains the fact of record; the correction candidate re-enters governance intake against the same lineage |
| Relationship | ✗ | ✓ | Relationship Correction Candidate | `RelationshipCorrection` | the executed relationship consequence remains the fact of record; the correction candidate re-enters governance intake against the same lineage (ADDENDUM-02 §3) |
| Trust | ✗ | ✓ | Trust Reduction Candidate | `TrustReduction` | the executed trust consequence remains the fact of record; the reduction candidate re-enters governance intake against the same lineage (ADDENDUM-02 §3) |

The catalogue matches ADDENDUM-02 §3 examples exactly (Maturity Advanced → Maturity Reversal Candidate; Relationship Established → Relationship Correction Candidate; Trust Raised → Trust Reduction Candidate) and closes over the full consequence set of record.

## 3. The compensation candidate of record (`generateCompensation`)

Every compensation candidate is an **ordinary F-4 Review candidacy at governance intake** — not a new candidate class, not a governance act:

- **Signal type of record** — `ExecutionCompensation:<Code>` (e.g. `ExecutionCompensation:MaturityReversal`).
- **Identity, trigger digest and intake derive exactly as WS-E-3 candidacy does** (`deriveTriggerDigest(signalType, EventID, Subjects)` → `deriveCandidateID(FamilyReview, trigger)` → `deriveIntakeID(candidateID)`), so replay reproduces the candidate deterministically and a pending compensation of record collapses without duplication (RAT-E6-D8; `TestRATE6D8CompensationCandidateAlreadyPending`, PASS).
- **Metadata carriage of record** — `compensation-kind`, `compensation-target` (the executed consequence class, closed), `compensation-of` (the execution identity of record), `compensation-decision` (the decision identity of record).
- **RL-1** — the candidate embeds the lineage at the root of its executed chain (signal, event, source, subjects verbatim from the execution record): lineage never dangles after any retention expiry (RETENTION-DISPOSITION-01 §5).
- **Attribution** — "WS-E-6 Execution Layer"; the rationale cites the executed decision, compensation type and consequence class.
- **RC-3/RC-4 preserved** — the compensation candidate is governance-eligible, not governance-approved: it executes nothing until its own governance decision arrives (its consequence class derives from its `compensation-target` carriage under the D1 matrix — never asserted, WS-E6-E1).
- **Handler carriage** — copied from the executed chain's delivery identity, so the candidate remains cross-referenceable to its dispatch record (WS-E3-A1 posture).

## 4. Ordering of record

The compensation candidate is generated **before** `RecordExecution` (WS-E6-D4 step 7): a compensation generation failure refuses the execution, so an execution of record without its governance-bound compensation candidate cannot exist — a bypass is refused, never completed (RAT-E6-F9; `TestRATE6F9CompensationBypassed`, PASS).

## 5. Evidence of record

- `TestRATE6G11CompensationCandidateGeneratedCorrectly` — the executed durable consequence produced its governance-bound compensation candidate with complete carriage (PASS).
- `TestRATE6D8CompensationCandidateAlreadyPending` — pending compensation collapses without duplication; the posture is carried in the execution `Detail` of record (PASS).
- `TestRATE6F8DurableRollbackAttempted` — no direct durable rollback path exists (PASS); `TestWSER6GuardNoDurableRollback` — the matrix structurally authorises rollback for no durable consequence class (PASS).
- `TestRATE6F9CompensationBypassed` — bypass refused (PASS).
- `TestRATE6I6MaturityCandidateDecisionExecution` — the full maturity chain closes over its compensation candidate of record (PASS).
- Audit floor: `executionAuditFindings` defects any durable execution lacking its compensation candidate of record (WS-E-6-D6 §2.8).

*End of WS-E6-D9.*
