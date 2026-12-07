# WS-E-6-D1 — Candidate Consequence Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §5, §11 deliverable D1; ADDENDUM-01 §2–§3 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-1..WS-E-5 dispositions (fixed inputs); WS-E-3/4/5 candidate-production packs -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`CandidateTypeMatrix`, `CandidateTypeRow`, `consequenceForCandidate`, `candidateTypeOf`)
- **Architectural basis:** commission §4 — a definitive Candidate Type Matrix covering all realised candidate-producing branches; §5 — candidate → consequence mapping

---

## 1. The matrix of record

`CandidateTypeMatrix()` returns four rows — every currently realised candidate-producing branch, with no field left blank (ADDENDUM-01 §7 posture applied to D1):

| CandidateType | Identification | DecisionClasses | Consequences | ExecutionMechanism | ReplayRequirement | Promotion |
|---|---|---|---|---|---|---|
| `Review` (WS-E-3) | plain candidacy — no nominated branch, no compensation carriage | closed GD-1..GD-5 | Knowledge | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Re-Evaluation` (WS-E-4) | commissioned trigger nomination carried (RE-1..RE-6 of record) | closed GD-1..GD-5 | Knowledge | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Maturity` (WS-E-5) | `MaturityMightHaveIncreased` posture over ME-1..ME-5 evidence | closed GD-1..GD-5 | Maturity | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Compensation` (WS-E-6) | compensation-kind carriage referencing an execution of record (D9) | closed GD-1..GD-5 | all six classes — derived from the candidate's `compensation-target` carriage (ConsequencesNote of record) | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |

The Review/Re-Evaluation/Maturity rows discharge commission §4's minimum scope ("and any others discovered in the estate"): the estate scan found one further realised branch — **Compensation candidacy**, produced by WS-E-6's own execution layer (D9 pack). It is a first-class row, not a special case.

## 2. Type derivation — structural, never asserted

`candidateTypeOf(c)` discriminates by the candidate's structural carriers, in precedence order:

1. `Metadata["compensation-kind"]` non-empty → **Compensation** (the WS-E-6 carriage);
2. `c.Maturity != nil` → **Maturity** (the WS-E-5 nomination);
3. `c.ReEvaluation != nil` → **Re-Evaluation** (the WS-E-4 nomination);
4. otherwise → **Review** (plain WS-E-3 candidacy).

No caller may assert a type: the consequence of an accepted decision derives from the type (`consequenceForCandidate`), and a compensation candidate's consequence derives from its `compensation-target` carriage — which must cite a closed consequence class or the decision is refused (`WS-E6-E1`; `TestRATE6F6ReplayFabricatesExecutionOutcome` posture).

## 3. Closed vocabularies underneath the matrix

- **Decision classes** — `DecisionClasses()` returns exactly GD-1 Accepted, GD-2 Rejected, GD-3 Deferred, GD-4 Superseded, GD-5 Expired (`TestWSER6DecisionModelClosure`, PASS — including refusals of `GD-6`, `"Accepted"`, `""`).
- **Consequence classes** — `ConsequenceClasses()` returns exactly Knowledge, Lifecycle, Maturity, Confidence, Relationship, Trust (commission §10; `TestWSER6GuardNoDurableRollback` covers the matrix over all six).
- **Candidate type of an unknown carrier** — a candidate type outside the matrix carries no execution mechanism and is refused by name (`WS-E6-E1`, `consequenceForCandidate` default limb).

## 4. Acceptance criteria evidenced

- **AC-E6-2** (mapping complete) — `TestRATE6G7PromotionClassificationMatrixComplete` (PASS: every row fully populated; decision classes equal the closed set; replay requirement AUTHORITATIVE; promotion classification derives from the matrix). Golden `TestRATE6G1/G2/G3` (PASS) demonstrate the Review → Knowledge, Re-Evaluation → Knowledge and Maturity → Maturity derivations of record.
- **AC-E6-12/AC-E6-9** — the matrix is the sole execution-mechanism source: nothing outside it executes (`TestRATE6F3ExecutionBypassesGovernance`, PASS — a forged bypass is detected mechanically).

*End of WS-E-6-D1.*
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
# WS-E-6-D2 — Promotion Policy Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §7–§9, §11 deliverable D2; ADDENDUM-01 §5–§6 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-5-REVIEW-DISPOSITION-01 (default-safety posture inherited); ADDENDUM-01 §6 default rule -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`PromotionClassificationMatrix`, `PromotionRow`, `checkPromotionGate`, `preDeclaredExecutionPolicies`, `PromotionClasses`)
- **Architectural basis:** commission §7 Promotion Policy Review (PP-1..PP-3), §9 Default Safety Rule; ADDENDUM-01 §5–§6

---

## 1. The three commissioned pathways evaluated (commission §7)

| Pathway | Commission question | Determination of record |
|---|---|---|
| **PP-A Automatic** (PP-1) | can any candidate type be safely promoted automatically? | **No.** No candidate type of record satisfies the APS-1..5 safeguards evidence today (no reversible-consequence evidence exists for any durable class), so no automatic pathway is justified. The classification is refused structurally even if a future matrix edit attempted it (`checkPromotionGate` → ET-1, `RAT-E6-F4`). |
| **PP-B Managed** (PP-2) | which outcomes may execute under a pre-declared operator policy? | **None today.** The mechanism is implemented — a managed classification proceeds only when a pre-declared execution policy of record exists for the candidate type — and `preDeclaredExecutionPolicies()` returns the empty map: WS-E-6 declares no managed policies (ADDENDUM-01 §5 posture; `TestRATE6D5PolicyManagedExecutionUnavailable`, PASS — decision retained, execution absent). |
| **PP-C Human Review** (PP-3) | which outcomes require deliberate governance review? | **Every candidate type of record.** The recorded accepted decision with provenance *is* the governance review and approval; the runtime realises it, never promotes by itself. |

## 2. The default safety rule, made executable

Commission §9: *Human Review Required is the default classification; automatic pathways must be justified — never assumed.* The implementation makes the default structural, not conventional:

- `PromotionClassificationMatrix()` derives every row from the D1 doctrine matrix; every row is **PP-C** with a justification that cites the default safety rule (`TestWSER6PromotionDefaultSafetyRule`, PASS).
- `promotionClassificationFor` is the sole classification source — the runtime cannot self-authorise a pathway (`TestRATE6G7`, PASS — classification of record derives from the matrix).
- `checkPromotionGate(classification, candidateType)` refuses PP-A by name (ET-1, rule `WS-E6-E1`, citing RAT-E6-F4 and APS-1..5) and lawfully withholds PP-B when no policy exists (`TestRATE6F4AutomaticPromotionWithoutSafeguards`, `TestRATE6D5`, PASS).

## 3. Promoted-outcome classification (ADDENDUM-01 §7 — no row may be left blank)

Every candidate type → **PP-C Human Review Required**; see the D8 pack for the full row-by-row matrix with justifications. The promotion class is carried on every execution record (`ExecutionRecord.PromotionClass`) and re-derived at replay — a replayed execution claiming a promotion class other than the classification of record is refused as fabrication (`ReplayExecution` promotion-class floor; `RAT-E6-F6` posture).

## 4. Acceptance criteria evidenced

- **AC-E6-6** (classifications complete) — `TestRATE6G7`, `TestWSER6PromotionDefaultSafetyRule` (PASS).
- **AC-E6-7** (automatic safeguards verified) — `TestRATE6F4`, `TestRATE6D5` (PASS).
- **AC-E6-12** (runtime non-governative) — the PP-C default is the governance boundary in miniature: the runtime executes a decision governance already made; it never manufactures the authority to execute (`TestWSER6ReadinessGates`, PASS — Gate E READY).

*End of WS-E-6-D2.*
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
# WS-E-6-D5 — Execution Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §3, §11 deliverable D5; ADDENDUM-01 §2–§3 (RSQ-1..3) -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; RETENTION-DISPOSITION-01 §5 (RL-1); WS-E-6-D1/D3/D4 packs (fixed inputs) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`ReplayDecision`, `ReplayExecution`, `ExecutionChain`, `ReplayExecutionChain`) — rule of record `WS-E6-R1`
- **Architectural basis:** ADDENDUM-01 §2 — replay must explain execution; execution must never explain replay; §3 — RSQ-1 order (Candidate → Decision → Execution → Outcome), RSQ-2 (no replay from Outcome Only or Execution Only), RSQ-3 (decision reference, identity, timestamp, provenance)

---

## 1. Replay never re-decides and never re-executes

Replay is a **derivation over records of record**, deterministic and fabrication-refusing. Both replay functions return an equivalent reconstruction (`reflect.DeepEqual` against the ledger record) or a named, typed refusal — never a silent success and never a fabricated state.

## 2. `ReplayDecision` — identity re-derivation over recorded provenance

Refusals of record, each named:

1. **Closed classes** — an unknown decision class refuses (ADDENDUM-01 §4).
2. **Provenance** — an empty `DecidedBy` refuses: replay would fabricate authority (RAT-E6-F5).
3. **Intake derivation** — an intake that does not derive from the decision's own candidate refuses: replay would fabricate the decision reference (RAT-E6-F6).
4. **Identity derivation** — `DecisionID` must reproduce from (`IntakeID`, `Class`, `DecidedBy`); a mismatch refuses by name (RAT-E6-F6).
5. **RL-1 lineage** — `SignalID`, `EventID`, `Source`, non-empty `Subjects` validated.

Evidence: `TestRATE6G4DecisionReplayReproducesExecution`, `TestRATE6F5/F6` — all PASS.

## 3. `ReplayExecution` — the floors of record

Refusals of record, in enforcement order:

1. **RSQ-2 chain floor** — a missing candidate, intake or decision reference refuses: replay may not begin from Execution Only (RAT-E6-F1 posture; `TestRATE6F1ExecutionWithoutDecision`, PASS).
2. **RSQ-3 provenance floor** — a zero `DecidedAt` or empty `DecidedBy` refuses: replay would fabricate authority (`TestRATE6F5ExecutionFabricatesAuthority`, PASS).
3. **GD-1-only rule** — an execution of any decision class other than GD-1 Accepted refuses (WS-E6-E1).
4. **Closed vocabularies** — unknown consequence, concurrency or promotion classes refuse (WS-E6-E1/X1).
5. **Promotion-class vs doctrine matrix** — the recorded promotion classification must equal `PromotionClassificationMatrix()` for the recorded candidate type: replay would otherwise fabricate the promotion policy (WS-E6-E1).
6. **RL-1 lineage floor** — full durable-witness validation.
7. **Execution identity re-derivation** — `ExecutionID` must reproduce from (`DecisionID`, `ConsequenceClass`); a mismatch refuses as fabrication (RAT-E6-F6, F10, F11 — `TestRATE6F6ReplayFabricatesExecutionOutcome`, `TestRATE6F10ExecutionIdentityFabricated`, `TestRATE6F11ReplayAcceptsDivergentExecutionIdentity` — all PASS).

## 4. `ReplayExecutionChain` — RSQ-1 in order, never from Outcome Only

`ReplayExecutionChain` reconstructs the full chain from the ledgers of record, in RSQ-1 order; every broken link is a named fabrication refusal:

1. **Candidate** — the cited candidate must exist and itself replay (`ReplayCandidate`); a dangling candidate reference refuses (RSQ-1).
2. **Decision** — the decision of record must exist, cite the chain's candidate intake, and reproduce; an execution without a recorded decision refuses (RSQ-1; AC-E6-10; RAT-E6-F1).
3. **Execution** — `ReplayExecution` must pass, and its provenance must equal the decision of record's (`DecidedBy`, `DecidedAt`): divergence refuses as a fabricated execution link (RSQ-3).
4. **Outcome** — the compensation candidates of record generated by this execution, discovered by their `compensation-of` metadata citing the execution identity — the chain closes over its own governance-bound consequence.

Evidence: `TestRATE6G4DecisionReplayReproducesExecution`, `TestRATE6G6CandidateDecisionExecutionLineageComplete`, `TestRATE6G9IdempotentReplayOfExecution`, `TestRATE6G12ExecutionIdentityReplayable`, `TestRATE6D4HistoricalExecutionReplay` (equivalent reconstruction), `TestRATE6I2DecisionExecutionReplay` — all PASS.

## 5. Determinism

All replay inputs are ledger records; all timestamps are clock-injected (never `time.Now` in reproducible paths). Identical ledgers produce identical reconstructions — the conformance model is replayable and auditable (AC-E6-15; commission WS-E-1 AC-E1-10 posture preserved).

*End of WS-E-6-D5.*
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
# WS-E-6-D7 — Decision Execution Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §11 deliverable D7; ADDENDUM-01 §14 (decision threshold); ADDENDUM-02 §14 (traceability), §15 (thresholds) -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-6-D1..D6, D8..D10 packs; WS-E6-TM-01 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`VerifyExecutions`, `ExecutionVerification`, `ReadinessExecutions`, `ExecutionReadiness`, `ExecutionGate`)
- **Architectural basis:** commission §12 — acceptance gate; §14 — automatic failure conditions; ADDENDUM-02 §13 — executable test + implementation surface + replay evidence + audit evidence per criterion

---

## 1. Verification of record

`VerifyExecutions(rt)` composes the audit findings (WS-E-6-D6) plus the WS-E-6 scope disclosures of record, over snapshots of the decision and execution ledgers. The four disclosures:

1. **Governance Decision Model** — the decision set is closed over GD-1..GD-5; the runtime records decisions made by governance and never decides for itself; only GD-1 Accepted decisions execute (ADDENDUM-01 §4).
2. **Promotion Policy** — every candidate type of record is PP-C Human Review Required (default safety rule, ADDENDUM-01 §6); no PP-A pathway exists, and no pre-declared managed-execution policy of record exists, so the PP-B mechanism is unavailable — guard-tested (RAT-E6-D5).
3. **Rollback & Compensation** — durable knowledge compensates (RB-2); transient lifecycle state may roll back (RB-1); no direct durable rollback path exists (ADDENDUM-02 §4; MUT-1..8 posture preserved).
4. **Concurrency Model** — the concurrency catalogue is closed over CM-1..CM-4; no consequence class of record is CM-4 Competing (a competing-execution resolution policy is not commissioned — classified for catalogue completeness, WS-E6-D10).

## 2. Readiness gates of record

`ReadinessExecutions(rt)` derives the five acceptance gates of the estate; a gate is READY when no blocking defect bears on its rules of record. **Disclosure (executor structuring):** the commission defines no lettered gates; the executor structured the commission's acceptance posture (§12 criteria; §14 automatic failure conditions; ADDENDUM-01 §14; ADDENDUM-02 §15) into five gates — this structuring is disclosed for Authority review, not assumed as doctrine.

| Gate | Name | Rules of record | Basis of record |
|---|---|---|---|
| A | Decision Intake | WS-E6-D1 | closed decision set with recorded provenance and identity-derived decision references (WS-E6-D1; ADDENDUM-01 §4) |
| B | Decision Execution | WS-E6-E1 | GD-1-only execution under the promotion classification of record — every candidate type PP-C (WS-E6-E1; ADDENDUM-01 §5–§9) |
| C | Replay Sequencing | WS-E6-R1 | replay reconstructs Candidate → Decision → Execution → Outcome in order, never from Outcome Only or Execution Only (WS-E6-R1; RSQ-1..3) |
| D | Execution Safety | WS-E6-X1, RL-1 | execution identity derivation, duplicate detection/suppression, concurrency classification, compensation obligations; no durable rollback path (WS-E6-X1; ADDENDUM-02 §2–§8; RL-1) |
| E | Governance Separation | WS-E6-D1, WS-E6-E1 | Runtime ≠ Governance, Candidate ≠ Decision, Decision ≠ Execution — the runtime records and realises; it never decides, promotes or mutates the knowledge plane (commission §1, §14) |

Each gate's basis carries the runtime evidence of record (decision and execution counts) and, when blocked, the named blocking findings.

## 3. Guard evidence of record

- `TestWSER6ReadinessGates` — all five gates READY over a lawful, defect-free estate; the report is deterministic (PASS).
- `TestWSER6DecisionModelClosure` — GD closure (Gate A posture, PASS).
- `TestWSER6DecisionProvenance`, `TestWSER6GuardMetadataExecutionKeys` — decision provenance and Candidate ≠ Decision at the metadata boundary (Gate A/E posture, PASS).
- `TestWSER6PromotionDefaultSafetyRule` — every type PP-C; the doctrine matrix is the sole source of promotion classifications (Gate B posture, PASS).
- `TestRATE6F4AutomaticPromotionWithoutSafeguards`, `TestRATE6D5PolicyManagedExecutionUnavailable` — PP-A refusal and PP-B unavailability are executable behaviour (Gate B posture, PASS).
- `TestWSER6GuardNoDurableRollback` — no direct durable rollback path exists in the compensation matrix (Gate D posture, PASS).

## 4. Automatic failure posture (commission §14; ADDENDUM-02 §15 REJECT conditions)

Structurally excluded of record: governance decisions appear inside the runtime (no creation path — D3); execution bypasses governance (GD-1-only + decision-of-record floors — F1/F3); promotion without policy (promotion gate — F4); lineage lost (RL-1 floors — F2); replay cannot reconstruct execution (RSQ-1..3 floors — F6/F11); duplicate execution succeeds (identity derivation + suppression + ledger floor + audit finding — G10/D6/F7); durable rollback exists (RB-1/RB-2 matrix — F8, `TestWSER6GuardNoDurableRollback`).

All golden (G1..G12), dark (D1..D9), failure (F1..F11) and integration (I1..I7) tests pass — see WS-E6-TM-01 for the full AC-E6-1..25 mapping.

*End of WS-E-6-D7.*
# WS-E6-D8 — Promotion Classification Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §7–§9, §11 deliverable D2 (Promotion Policy Matrix); ADDENDUM-01 §5–§9 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3 RC-3/RC-4 (candidate ≠ governance-approved, never asserts); RETENTION-DISPOSITION-01 §5 (RL-1) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`PromotionClassificationMatrix`, `PromotionRow`, `promotionClassificationFor`, `checkPromotionGate`, `preDeclaredExecutionPolicies`)
- **Architectural basis:** ADDENDUM-01 §6 — default rule: every candidate class is PP-C Human Review Required until justification is provided; no candidate class may begin as PP-A by default; §7 — no row may be left blank

---

## 1. The matrix of record

`PromotionClassificationMatrix()` returns one row per candidate type of record (derived from the D1 matrix, so the two can never drift); **no row is blank**:

| Candidate Type | PP-A | PP-B | PP-C | Justification |
|---|---|---|---|---|
| `Review` (WS-E-3) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); the runtime records the governance decision and realises it, never promotes by itself |
| `Re-Evaluation` (WS-E-4) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); challenge propositions never promote themselves |
| `Maturity` (WS-E-5) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); the runtime concluded a might, governance alone concludes a has, and its execution is recorded — never self-advanced |
| `Compensation` (WS-E-6) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); a compensation candidate counteracts a previous action only under its own governance decision |

No justification for PP-A or PP-B exists in the WS-E-6 estate: the automatic-promotion safeguards (APS-1..5, ADDENDUM-01 §8) have not been positively argued for any candidate class, so the default rule holds everywhere.

## 2. The classification is doctrine-sourced, never self-authorised

`promotionClassificationFor(candidateType)` is a lookup into the doctrine matrix of record — the runtime has no configuration path by which a promotion classification can be widened (WS-E5 posture VR-4 preserved). The classification is enforced twice: at execution (`checkPromotionGate`) and again at replay (`ReplayExecution` promotion-class vs doctrine matrix).

## 3. The promotion gate of record (`checkPromotionGate`)

- **PP-A refused outright** — automatic promotion without verified APS-1..5 safeguards is refused (RAT-E6-F4; `TestRATE6F4AutomaticPromotionWithoutSafeguards`, PASS). This is structurally unreachable while the matrix classifies everything PP-C, and guard-tested so a future doctrine change cannot silently open an automatic path.
- **PP-B lawful withholding** — PP-B proceeds only when a pre-declared execution policy of record exists; `preDeclaredExecutionPolicies()` declares none, so a managed classification lawfully withholds execution — the decision is retained, execution absent, with a withholding detail of record (RAT-E6-D5; `TestRATE6D5PolicyManagedExecutionUnavailable`, PASS). The mechanism is implemented and guard-tested, and remains unavailable until an Authority-authorised pre-declared policy exists.
- **PP-C proceeds** — the recorded accepted decision with provenance **is** the governance review and approval (ADDENDUM-01 §6): Human Review does not mean no execution; it means no execution without a recorded governance act.

## 4. Evidence of record

- `TestRATE6G7PromotionClassificationMatrixComplete` — matrix complete, no blank rows, every classification PP-C, justifications present (PASS).
- `TestWSER6PromotionDefaultSafetyRule` — default safety rule holds for every type of record; doctrine matrix is sole source (PASS).
- `TestRATE6F4`, `TestRATE6D5` — gate behaviour executable (PASS).
- Replay floor: promotion-vs-doctrine mismatch refuses at `ReplayExecution` (WS-E6-R1; `TestRATE6F11ReplayAcceptsDivergentExecutionIdentity` posture).

*End of WS-E6-D8.*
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
