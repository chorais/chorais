# WS-E6-D10 — Execution Concurrency Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) ADDENDUM-02 §5–§6, §8 deliverable WS-E6-D10 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; RETENTION-DISPOSITION-01 §5 (RL-1); WS-E6-D9 compensation ordering -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`ConcurrencyMatrix`, `ConcurrencyRow`, `concurrencyFor`, `ConcurrencyClasses`, duplicate-suppression and conflict paths in `executeDecision`, `recordExecutionSuppression`, `recordExecutionConflict`)
- **Architectural basis:** ADDENDUM-02 §5 — CM-1 Single, CM-2 Idempotent, CM-3 Exclusive, CM-4 Competing; §6 — execution identity, source, digest, status + duplicate detection, suppression, replay

---

## 1. The matrix of record

`ConcurrencyMatrix()` — one row per closed consequence class; default-safety posture:

| Consequence Class | CM Class | Justification |
|---|---|---|
| Knowledge | **CM-2 Idempotent** | repeated execution of the same knowledge consequence produces the same outcome; a second accepted decision collapses onto the execution of record |
| Lifecycle | **CM-1 Single** | one decision produces one lifecycle execution; transient runtime state executes once (cross-decision re-execution is conservatively refused and classified) |
| Maturity | **CM-3 Exclusive** | maturity consequences are mutually exclusive with another execution against the same candidate — a pending reversal or a second advancement is a classified conflict |
| Confidence | **CM-2 Idempotent** | repeated execution of the same confidence consequence produces the same outcome; a second accepted decision collapses onto the execution of record |
| Relationship | **CM-3 Exclusive** | relationship consequences are mutually exclusive with another execution against the same candidate — competing corrections are a classified conflict |
| Trust | **CM-3 Exclusive** | trust consequences are mutually exclusive with another execution against the same candidate — competing reductions are a classified conflict |

**Disclosure of record:** no consequence class of record is **CM-4 Competing** — a competing-execution resolution policy is not commissioned. CM-4 is classified for catalogue completeness (closed `ConcurrencyClasses()`), and a competing execution without a resolution policy is refused, never silently resolved (WS-E6-X1).

## 2. Duplicate execution safeguards of record (ADDENDUM-02 §6)

For every execution type:

- **Execution Identity** — `ExecutionID = deriveExecutionID(DecisionID, ConsequenceClass)`: a deterministic digest; one decision yields one execution per consequence class.
- **Execution Source** — the full chain of record: `CandidateID`, `IntakeID`, `DecisionID`, decision class and provenance (`DecidedBy`, `DecidedAt`), plus RL-1 lineage.
- **Execution Digest** — the derived identity itself is the digest of record; it is re-derived at record time, at replay and at audit, and any divergence refuses as fabrication (RAT-E6-F10, F11).
- **Execution Status** — the execution of record is the single status: duplicate attempts collapse onto it (never overwritten, never duplicated), classified suppressions and conflicts are recorded as separate F-5 Operational dispatch facts.

And the three behaviours:

- **Duplicate Detection** — the identity loop in `executeDecision` (same decision) plus the cross-decision concurrency loop (different decision, same candidate + consequence) detect every duplicate class.
- **Duplicate Suppression** — same-decision and CM-2 attempts record a `DispositionExecutionSuppressed` operational outcome and preserve the execution of record; CM-3/CM-1 attempts record a `DispositionExecutionConflict` classified refusal. Nothing is silently dropped.
- **Duplicate Replay** — the preserved execution replays identically (`ReplayExecution`, `ReplayExecutionChain`); the audit's concurrency counts defect any estate where a CM-2/CM-3/CM-1 class carries more than one execution of record (WS-E-6-D6 §2.9).

## 3. Evidence of record

- `TestRATE6G8SingleApprovedDecisionExecutesOnce` — one decision, one execution of record (PASS).
- `TestRATE6G9IdempotentReplayOfExecution` — CM-2 replay reproduces the outcome (PASS).
- `TestRATE6G10DuplicateExecutionSuppressed` / `TestRATE6D6ExecutionAlreadyCompletedRecordedOutcome` / `TestRATE6F7DuplicateExecutionSucceedsTwice` — duplicate detection and suppression, with the recorded operational outcome (PASS).
- `TestRATE6D7DuplicateDecisionReplayPreservesExecution` — duplicate decision replay preserves the original execution (PASS).
- `TestRATE6D9ConcurrencyConflictClassified` — CM-3 conflict explicitly classified and refused (PASS).
- `TestRATE6G12ExecutionIdentityReplayable` / `TestRATE6F10/F11` — identity digest detects and refuses fabrication (PASS).
- CM-1 posture: `ConcurrencyMatrix` row + conservative cross-decision refusal path (classified, D9 posture).

*End of WS-E6-D10.*
