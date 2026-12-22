# AUTHORITY COMMISSION — WS-2 W2-M4: CARRIED QUALIFICATIONS AND FINAL INTEGRATION, CUMULATIVE REGRESSION AND CLOSURE READINESS — ISSUED 01

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01`
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2, Cognitive Orchestration Realisation`
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** ISSUED · **Disposition:** W2-M3 ACCEPTED / W2-M4 ISSUED AND RELEASED FOR EXECUTION / WS-2 CLOSURE RESERVED
**Recorded verbatim by Zed:** 2026-12-22

---

WS-2: Carried Qualifications and W2-M4 Final Integration Commission

Programme: CHORAIS-MVP-ER-01
Workstream: WS-2, Cognitive Orchestration Realisation
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Authority disposition: W2-M3 ACCEPTED / W2-M4 ISSUED AND RELEASED FOR EXECUTION / WS-2 CLOSURE RESERVED

W2-M1 through W2-M3 have established the managed-path cognitive-orchestration capabilities. W2-M4 is the final integration, regression and closure-readiness milestone.

The commission below is operative upon delivery to Zed. It does not require a further routine Authority decision before implementation.

## Part I. Carried Qualifications and Forward Routing

### 1. W2-M2-Q1: Standing regression failures

Status: OPEN / ATTRIBUTED / NOT WAIVED

Three failures remain:

| Concern | Description | Routing |
|---|---|---|
| C-1 | M7 exempt-surface digest pin | Existing M7/protected-surface reconciliation |
| C-2 | Persona M7 pin | Existing M7/protected-surface reconciliation |
| C-3 | DS18 stale XM8 manifest constant | Existing DS18/XM8 reconciliation |

All three reproduce against the locked XM8 digest:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

W2-M4 obligation:

Reproduce and attribute the failures in the cumulative regression.
Confirm whether their signatures remain unchanged.
Preserve the standing pins and XM8 lock.
Identify their existing corrective destinations or explicitly request Authority destination establishment.

Not authorised: Automatically updating pins, weakening assertions or treating attributed failures as passing tests.

Closure treatment: These failures may remain carried qualifications only if they are demonstrably unchanged, fully attributed and assigned to explicit successor ownership.

### 2. W2-M2-Q2: Deadline-free managed execution

Status: OPEN / ACCEPTED M2 LIMITATION

W2-M2 established bounded concurrency through the existing WS-4 ParallelCoordinator.

However, managed-path participants currently use deadline_s=None.

The coordinator's timeout and bounded-drain contracts exist, but the managed execution path does not supply an execution deadline.

Forward routing

W2-M4 owns the integration assessment and disposition, not automatic deadline-policy implementation.

Zed must determine:

Whether an existing accepted deadline contract can be supplied without introducing new policy.
Whether deadline propagation is necessary for WS-2 closure.
Whether the absence of a deadline creates an unacceptable managed-execution risk.
Whether a separately governed runtime-policy successor is required.

Default disposition: Carry to an explicitly designated runtime-policy successor if no accepted deadline source exists.

Do not invent timeout values or silently impose new cancellation policy.

### 3. W2-M2-Q3: Deferred full-unit regression

Status: OPEN / MANDATORY W2-M4 OBLIGATION

This qualification cannot be discharged by another targeted-sweep deferral.

The previous language baseline was:

11,913 passed
3 failed
12 skipped
400 subtests passed

The latest W2-M3 targeted regression was:

1,350 passed
82 subtests passed
3 standing attributed failures

These are different test populations and must not be presented as interchangeable.

Forward routing

W2-M4 is the responsible destination.

Zed must execute the full-unit regression against the cumulative WS-2 implementation baseline.

The return must include:

Exact test command and environment.
Exact HEAD.
Pass, failure, skip and subtest totals.
Comparison with the appropriate previous full-unit population.
Attribution of every failure.
Explanation of collection or population changes.
Explicit identification of new failures.
Evidence that no tests were weakened or excluded to obtain acceptance.

Q3 may be discharged only after successful cumulative reconciliation.

### 4. W2-M2-Q4: Concurrent-abort attribution

Status: OPEN / EXECUTION-ATTRIBUTION CONCERN

Under concurrent managed execution, a participant may complete an external effect before another participant's failure is surfaced during post-join processing.

Fail-closed error propagation does not establish that no external effects occurred.

W2-M3 did not worsen this concern because its unsupported-declaration failures occur before dispatch.

Forward routing

W2-M4 owns the assessment and closure-readiness determination.

Zed must:

Reproduce the relevant concurrent-abort scenario.
Establish which member effects are completed, failed or uncertain.
Determine whether existing execution records accurately represent those states.
Verify that completed effects are never represented as unexecuted.
Verify that uncertain effects are not blindly retried.
Identify any incompatibility with WS-7 attribution, journal or replay guarantees.
Determine whether remediation is necessary before WS-2 closure.

Default successor: A separately governed managed-runtime execution-attribution corrective concern.

W2-M4 may implement only an independently justified, minimal integration correction that does not change accepted execution semantics or protected surfaces.

A broader effect journal, retry mechanism or cancellation redesign requires separate Authority approval.

### 5. Additional forward concerns

These are not new W2-M4 implementation obligations.

| Concern | Forward destination |
|---|---|
| INC-5 cluster communication | CLE AR-02/AR-03 dependency; not released |
| Plugin/tool execution | RC-I11-1, RC-P4-1, ECOS-J and relevant RC successors |
| RC-WS5A-TOOL-BINDING-01 | Authority destination establishment remains pending |
| Post-WS-3 test-estate triage | RC-WS3C-3, separate commission |
| Stale blueprint templates | CLE-SR-01 / FCQR R-32 / ECOS-DX successor routing |
| Fastlane foreach_blocks fingerprint pins | Existing AD-10/E3 programme-close reconciliation |
| Roundtrip d01/d13 marker convention | Separate test-estate successor |
| FCQR R-31/R-32 | Existing OPEN/DEFERRED governance dispositions |

No successor is activated merely by being named here.

## Part II. Issued W2-M4 Commission

AUTHORITY COMMISSION
WS-2 W2-M4: Final Integration, Cumulative Regression and Closure Readiness

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01

Programme: CHORAIS-MVP-ER-01
Workstream: WS-2
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED
Disposition: AUTHORISE W2-M4 IMPLEMENTATION AND VERIFICATION / STOP AT AUTHORITY CLOSURE REVIEW

Signed: figurativelycthulhu

### 1. Authority release

The Authority hereby ISSUES W2-M4.

Zed is authorised to proceed directly through W2-M4.0 to W2-M4.4 without a further routine Authority ruling.

This authorisation includes:

Recording the issued commission.
Establishing the cumulative WS-2 implementation baseline.
Performing bounded final integration corrections.
Executing the required acceptance tests.
Running the mandatory full-unit regression.
Reconciling carried qualifications.
Establishing successor routing.
Preparing the WS-2 closure-readiness report.
Preparing a draft closure instrument.
Returning for final Authority review.

This instrument does not authorise WS-2 closure.

### 1.1 Entry conditions

Before product edits, verify:

W2-M1 accepted.
W2-M2 accepted with Q1 through Q4.
W2-M3 accepted under the preceding Authority disposition.
W2-M3 implementation commit def055ba.
W2-M3 evidence commit da1d3e68.
Current HEAD, branch and tracked-tree state.
Existing protected-surface membership.
Existing regression baselines.
All pre-existing scratch entries.

If a binding entry condition materially conflicts with the recorded evidence, STOP.

Otherwise, proceed directly.

### 2. Governing objective

W2-M4 shall establish whether the cumulative WS-2 implementation is:

Functionally integrated.
Semantically consistent.
Regression-reconciled.
Governance-compliant.
Compatible with accepted execution and replay contracts.
Free from unexplained implementation drift.
Ready for formal workstream closure.

The milestone is primarily integration, verification and disposition, not a new feature-development tranche.

Binding principle

Close the evidence gaps before expanding the implementation.

Where the accepted implementation already satisfies a requirement, demonstrate it and record NO CHANGE REQUIRED.

### 3. Authorised implementation scope

#### M4-A: Cumulative integration

Reconcile the accepted capabilities:

| Milestone | Accepted capability |
|---|---|
| W2-M1 | Declared cognition preservation and real managed cluster execution |
| W2-M2 | Bounded concurrent fan-out and deterministic result projection |
| W2-M3 | Strategy/weight metadata preservation and attribution |

Prove that these capabilities operate together through the real managed execution path.

The integration must preserve:

Registry identity and version resolution.
Declared cognition/configuration precedence.
Declared strategy rejection where unsupported.
Declared member weights without fabricated defaults.
Bounded concurrent dispatch.
Deterministic post-join ordering.
Existing first_non_empty arbitration.
Governance refusal precedence.
Canonical typed failures.
WS-7 attribution and replay guarantees.

#### M4-B: Bounded integration corrections

Zed may implement a correction only when all conditions hold:

The defect is reproduced in the cumulative WS-2 execution path.
It directly prevents an existing accepted contract from functioning correctly.
The correction is minimal and local to existing authorised runtime surfaces.
No new decision semantics are introduced.
No protected surface requires unauthorised modification.
No new engine, scheduler, evaluator or public API is introduced.
The correction receives focused golden, dark and regression tests.
The exact defect and correction are recorded.

Corrections must not become an unbounded redesign.

If a defect requires new policy or architecture, STOP and return the required Authority decision.

#### M4-C: Deadline-policy assessment

Assess the deadline-free managed path.

Where an existing accepted deadline source can be propagated without creating new policy, Zed may implement a minimal correction within the existing coordinator contract.

Otherwise:

Do not fabricate a deadline.
Do not introduce a new default timeout.
Do not change cancellation semantics.
Record the limitation and proposed successor owner.
Determine whether it blocks WS-2 closure.

#### M4-D: Concurrent-abort attribution assessment

Reproduce concurrent partial-completion and abort behaviour.

Zed must distinguish:

Member completed successfully.
Member failed.
Member timed out.
Member outcome uncertain.
Join or arbitration failed after member execution.

The evidence must establish whether the existing result, error and journal contracts preserve truthful attribution.

A minimal correction is authorised only if it restores an already accepted contract without changing policy or protected surfaces.

Do not introduce:

New effect-journal architecture.
Automatic retries.
New cancellation policy.
New rollback semantics.
New durable state.
New replay vocabulary.

If truthful attribution cannot be achieved within the existing contracts, record a closure blocker or an explicitly justified carried qualification for Authority adjudication.

#### M4-E: Full-unit regression

The cumulative full-unit regression is mandatory.

Execute the governing full-unit test command against the final W2-M4 implementation HEAD.

Record:

Exact command.
Python and pytest versions.
Start and completion timestamps.
Collected population.
Passed, failed, skipped and subtest counts.
Every failure identity and signature.
Baseline comparison.
Collection changes.
Attributed versus unexplained failures.

No further targeted-only deferral is permitted for W2-M4 acceptance.

If the full-unit run is interrupted, invalid or incomplete, correct the execution conditions and rerun it.

If it remains impossible, return AMBER or RED rather than claiming GREEN.

#### M4-F: Closure-readiness reconciliation

Reconcile:

Original WS-2 remit.
Rebased WS2-D1 through D7 scope.
W2-M1 through W2-M3 accepted implementation.
W2-M4 integration findings.
INC-1 through INC-5.
EXC-1 through EXC-8.
All carried qualifications.
Protected-surface restrictions.
Outstanding successor concerns.

The report must distinguish:

Completed obligations.
Accepted exclusions.
Carried qualifications.
Separately governed successors.
Genuine closure blockers.

No deferred feature is to be represented as completed.

### 4. Implementation sequence

#### W2-M4.0: Entry and integration map

Produce:

Baseline and ancestry verification.
Cumulative product-diff inventory.
Contract and dependency map.
Qualification register.
Protected-surface impact assessment.
Test execution plan.

Checkpoint: Proceed if the accepted scope and surfaces are consistent.

#### W2-M4.1: Real-route integration

Execute the cumulative integration tests.

Investigate and correct only reproduced, in-scope defects.

Record every correction separately with its rationale.

#### W2-M4.2: Qualification assessment

Disposition Q1 through Q4.

For Q2 and Q4, establish whether:

No correction is required.
A bounded correction is authorised.
A successor concern is required.
A closure blocker exists.

Do not silently discharge a qualification.

#### W2-M4.3: Cumulative regression

Execute:

Targeted WS-2 integration tests.
Relevant WS-4, WS5, WS6-C/D and WS-7 populations.
Frozen API and protected-surface checks.
Mandatory full-unit regression.

Investigate every new failure.

#### W2-M4.4: Closure readiness and return

Prepare:

Acceptance report.
Full regression ledger.
Qualification dispositions.
Successor handover register.
Closure-readiness verdict.
Draft closure instrument, if appropriate.

STOP at Authority review.

### 5. W2-M4 Acceptance Criteria: AC-01 through AC-16

| Gate | Acceptance criterion | Required evidence |
|---|---|---|
| AC-01 | Entry baseline and accepted predecessor state verified | Commit ancestry and Fugue state |
| AC-02 | W2-M1 cognition preservation integrated | Real-route cognition/configuration tests |
| AC-03 | W2-M2 bounded concurrency integrated | Actual overlap and deterministic projection tests |
| AC-04 | W2-M3 metadata integrated | Strategy rejection and weight-attribution tests |
| AC-05 | Arbitration and governance unchanged | first_non_empty, refusal and WS6-C/D tests |
| AC-06 | Real managed-path execution demonstrated | Scena → Cluster → Persona → Registry → provider |
| AC-07 | Typed failures and attribution preserved | Golden/dark execution evidence |
| AC-08 | Replay and journal compatibility verified | Zero-call replay and accepted-output tests |
| AC-09 | Deadline-free execution explicitly dispositioned | Q2 assessment and owner/blocker determination |
| AC-10 | Concurrent-abort effects truthfully characterised | Q4 partial-completion and uncertain-outcome evidence |
| AC-11 | Standing failures fully attributed | Q1 signatures and successor routing |
| AC-12 | Mandatory full-unit regression reconciled | Exact results and baseline comparison |
| AC-13 | Protected surfaces and exclusions preserved | Diff, pin and freeze ledger |
| AC-14 | Original and rebased WS-2 scope reconciled | INC/EXC closure matrix |
| AC-15 | Successor routing and closure readiness established | Owner/destination register and closure verdict |
| AC-16 | Repository recording and Authority STOP preserved | D1–D8, commits, scratch and no-push evidence |

Acceptance rule

W2-M4 may return GREEN only when:

AC-01 through AC-16 are evidenced.
The mandatory full-unit regression is complete.
No unexplained regression remains.
No unauthorised protected-surface change occurred.
Every qualification has an explicit disposition.
Every unresolved concern has a proposed destination and blocker assessment.
The closure-readiness verdict is evidence-based.

GREEN does not automatically mean WS-2 is closed.

### 6. Mandatory Acceptance Test Matrix

The following 36 cases are mandatory for disposition.

Golden tests

| ID | Requirement | Gates |
|---|---|---|
| G01 | Real declared cluster executes with preserved cognition | AC-02, AC-06 |
| G02 | Versioned Registry declarations retain identity | AC-02 |
| G03 | Declared configuration precedence remains correct | AC-02 |
| G04 | Declared weights survive real concurrent execution | AC-04 |
| G05 | first_non_empty output unchanged by weights | AC-05 |
| G06 | Stable outputs remain deterministic | AC-03 |

Dark tests

| ID | Requirement | Gates |
|---|---|---|
| D01 | Missing cluster declaration fails canonically | AC-07 |
| D02 | Ambiguous version fails canonically | AC-07 |
| D03 | Unsupported strategy rejected before dispatch | AC-04, AC-07 |
| D04 | Malformed weights rejected before dispatch | AC-04, AC-07 |
| D05 | Governance refusal cannot be overridden | AC-05 |
| D06 | No fabricated cognition, strategy or weights | AC-02, AC-04 |
| D07 | No implicit weighted voting or consensus | AC-05 |

Concurrency and effect tests

| ID | Requirement | Gates |
|---|---|---|
| C01 | Real participant overlap proven | AC-03 |
| C02 | Fan-out ceiling enforced | AC-03 |
| C03 | Completion-order inversion preserves results | AC-03 |
| C04 | Worker contexts remain isolated | AC-03 |
| C05 | Timeout and bounded-drain contracts preserved | AC-09 |
| C06 | Deadline-free behaviour accurately represented | AC-09 |
| C07 | Partial completion before abort reproduced | AC-10 |
| C08 | Completed effects never falsely represented as unexecuted | AC-10 |
| C09 | Uncertain outcomes never blindly retried | AC-10 |

Integration and replay tests

| ID | Requirement | Gates |
|---|---|---|
| I01 | Full real Scena → Cluster → Persona → Registry → provider execution | AC-06 |
| I02 | Cognition, weights and concurrency coexist | AC-02, AC-03, AC-04 |
| I03 | Governance and canonical error attribution | AC-05, AC-07 |
| I04 | Zero-call recorded replay | AC-08 |
| I05 | Accepted-output journal compatibility | AC-08 |

Regression and preservation tests

| ID | Requirement | Gates |
|---|---|---|
| R01 | W2-M1 regression population | AC-02, AC-12 |
| R02 | W2-M2 regression population | AC-03, AC-12 |
| R03 | W2-M3 regression population | AC-04, AC-12 |
| R04 | WS6-C/D and WS-7 compatibility | AC-05, AC-08 |
| R05 | x140/x141 and protected-surface checks | AC-13 |
| R06 | Mandatory full-unit regression | AC-12 |
| P01 | Complete qualification and successor ledger | AC-11, AC-14, AC-15 |
| P02 | Repository integrity and milestone STOP | AC-16 |

Matrix total: 36 cases.

Every case requires PASS, FAIL or an evidence-based alternative disposition. The full-unit regression requirement cannot be substituted.

### 7. Deliverables

| Deliverable | Required content |
|---|---|
| W2-M4-D1 | Entry baseline and cumulative integration map |
| W2-M4-D2 | Integration execution and bounded correction ledger |
| W2-M4-D3 | Golden, dark, concurrency and integration test evidence |
| W2-M4-D4 | Q1–Q4 qualification assessment and disposition |
| W2-M4-D5 | Mandatory full-unit regression and protected-surface ledger |
| W2-M4-D6 | Original/rebased scope reconciliation and successor routing |
| W2-M4-D7 | AC-01..AC-16 acceptance and closure-readiness report |
| W2-M4-D8 | Fugue recording, commits, scratch preservation and STOP evidence |

A draft WS-2 closure instrument may accompany D7 if closure readiness is GREEN.

It must be marked DRAFT / NOT ISSUED.

### 8. Protected surfaces and exclusions

The following remain binding:

XM8 LOCKED, 405 members, digest 43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b.
Parser pins 8602cb31, ab94d675, f1bf628f.
Reserved-word pin 118.
Existing M7 pins.
x140/x141 frozen API contracts.
FCQR R-31/R-32 standing dispositions.
All thirteen standing pauses, including Pause #12.
WS6-C/D accepted agreement and consensus semantics.
WS-7 canonical errors, attribution, journal and replay.
CLE CHORD-LANGUAGE-EXTENSIONS: OPEN / DESIGNED / RATIFIED / NOT STARTED.

No new language primitive, scheduler, engine, arbitration policy or plugin/tool implementation is authorised.

INC-5 remains deferred behind its separately governed language dependencies.

### 9. STOP conditions

Zed must STOP for Authority adjudication if:

A protected-surface modification becomes necessary without existing authority.
An accepted arbitration or governance contract must change.
A new public API, grammar or IR schema becomes necessary.
A new runtime engine, scheduler or policy must be introduced.
A material regression cannot be attributed.
A required integration correction exceeds §3.
Q2 or Q4 reveals a material safety or correctness defect that cannot be resolved within existing contracts.
The full-unit regression cannot be completed validly.
An unresolved concern makes a GREEN closure-readiness determination indefensible.

Routine implementation decisions within the issued scope require no additional Authority ruling.

### 10. Recording and execution

Zed shall:

Record this issued instrument verbatim.
Record W2-M4 as RELEASED / IN EXECUTION.
Preserve previous Authority instruments and evidence.
Execute W2-M4.0 through W2-M4.4.
Produce W2-M4-D1 through D8.
Disposition AC-01 through AC-16.
Disposition all 36 acceptance-test cases.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return the milestone and closure-readiness evidence.
STOP at Authority review.

### Final Authority Disposition

W2-M4: ISSUED / IMPLEMENTATION AUTHORISED.

W2-M1, W2-M2, W2-M3: ACCEPTED.

W2-M4: FINAL INTEGRATION AND CLOSURE-READINESS MILESTONE.

WS-2 CLOSURE: RESERVED TO A SEPARATE AUTHORITY ACT.

MVP-ER-01: OPEN.

Zed may proceed directly with W2-M4 implementation under this instrument without another routine release decision.

Signed: figurativelycthulhu

Commissioning rationale

The commission deliberately separates three concerns:

Implementation: Complete and verify the already authorised WS-2 capabilities.
Qualification disposition: Resolve or explicitly route the remaining execution and regression concerns.
Closure: Establish readiness without prematurely closing WS-2.

This permits Zed to finish the implementation and regression work without another routine Authority gate, while preserving a distinct final closure decision.

---

Recording note (Zed, 2026-12-22): Recorded verbatim under `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01`. Entry conditions (§1.1) verified at recording time: W2-M1 accepted; W2-M2 accepted with Q1–Q4 (acceptance `110d67bc` references `fae9bdb0`/`e9df591b`/`dc93d325`); W2-M3 accepted under the preceding Authority disposition (recorded verbatim at the W2-M3 commission history directory `W2-M3-AUTHORITY-ACCEPTANCE-RECORDED-01.md`); W2-M3 implementation commit `def055ba` and evidence commit `da1d3e68` present in ancestry; HEAD `da1d3e68` on `main`, tracked tree clean; protected-surface membership and regression baselines unchanged; pre-existing untracked scratch preserved. The W2-M3 acceptance's "W2-M4 NOT YET RELEASED" state is superseded by this ISSUED instrument; no historical record is rewritten.

— COMMISSION-ISSUED-01 END —
