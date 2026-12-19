# AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01

WS-7 Scope Ratification Preparation, Runtime Resilience, Error Taxonomy, Recovery Boundaries, FCQR Reconciliation and WS-LE Prerequisite Assessment

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7
Classification: Evidence-only scope and implementation-entry readiness commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing instruments

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-IMPLEMENTATION-ACCEPTANCE-AND-D7-DISPOSITION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-FINAL-PRESERVATION-ACCEPTANCE-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-AND-WS6-FINAL-CLOSURE-AND-SUCCESSOR-PROGRESSION-COMMISSION-01
- WS-6 Final Closure Attestation.
- Applicable FCQR, standing-pause, error-taxonomy, governance, replay and preservation instruments.
- WS-LE scheduling and explicit-local-mutability amendments.

## Starting preservation baseline

Manifest: `tests/fixtures/mvp/lockdown_manifest.json`

SHA-256: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`

Membership: 405
Version: X.M.8
Status: LOCKED

Last reported closure commit: 2d243862

Zed SHALL independently verify the complete repository HEAD, manifest digest, membership and working-tree state before assessment.

## 1. Purpose

The Authority commissions a bounded assessment of WS-7's intended scope and implementation readiness.

The assessment SHALL establish:

- WS-7's authoritative objectives.
- Its relationship to completed WS-1 through WS-6 capabilities.
- Existing runtime resilience and recovery functionality.
- Canonical execution-error taxonomy.
- Existing ON_ERROR transition contracts.
- Governance-controlled recovery and retry boundaries.
- Replay versus recovery responsibilities.
- Failure handling across Scena, stage, member and provider scopes.
- Outstanding FCQR concerns relevant to WS-7.
- Standing pauses requiring temporary exceptions.
- Certified surfaces requiring implementation.
- Required acceptance and regression populations.
- WS-LE prerequisites.
- A milestone-based implementation runbook.
- Unresolved architectural decisions requiring Authority adjudication.

This commission authorises assessment only. It does not authorise WS-7 behavioural implementation.

## 2. WS-7 Scope Boundary

### 2.1 Required authoritative reconciliation

Zed SHALL locate and examine the original WS-7 definition in the programme's governing records.

The Executor SHALL distinguish:

- Explicitly commissioned WS-7 obligations.
- Existing deferred obligations assigned to WS-7.
- Dependencies inherited from earlier workstreams.
- Runtime Resilience successor obligations.
- Language-evolution obligations reserved for WS-LE.
- New proposals not yet ratified.

Binding rule

WS-7 scope SHALL be established from authoritative programme records and verified architectural dependencies.

The assessment SHALL NOT silently absorb every outstanding recovery, execution or language concern into WS-7.

If the original WS-7 scope conflicts with the proposed resilience and error-handling work, Zed SHALL report the conflict rather than resolve it unilaterally.

## 3. Proposed WS-7 Capability Assessment

The following is a candidate assessment schedule, not a ratified implementation scope.

| ID | Candidate capability | Required investigation |
|---|---|---|
| WS7-CAP01 | Canonical error taxonomy | Consolidation of error codes and classifications |
| WS7-CAP02 | Error propagation | Stage, member, Scena and execution boundaries |
| WS7-CAP03 | ON_ERROR transition contract | Existing transition representation and semantics |
| WS7-CAP04 | Governed recovery | Authorised recovery actions and restrictions |
| WS7-CAP05 | Retry policy | Eligibility, limits, idempotency and governance |
| WS7-CAP06 | Execution checkpointing | Accepted recovery boundaries |
| WS7-CAP07 | Stage restart | Deterministic restart from accepted evidence |
| WS7-CAP08 | Replay/recovery separation | Historical reconstruction versus new execution |
| WS7-CAP09 | Provider failure handling | Timeouts, unavailable providers and invalid outputs |
| WS7-CAP10 | Member failure handling | Failure classification and collective eligibility |
| WS7-CAP11 | Partial execution | Accepted outputs and incomplete execution state |
| WS7-CAP12 | Recovery provenance | Attempt, authority, result and integrity evidence |
| WS7-CAP13 | Durable restart | Feasibility and separate authority requirements |
| WS7-CAP14 | Re-resolution and rebinding | Ownership and standing-pause implications |
| WS7-CAP15 | WS-LE error-handler prerequisites | Taxonomy and transition-contract deliverables |
| WS7-CAP16 | Recovery conformance | Deterministic, negative-path and live tests |

Required classification

Each capability SHALL be classified:

- IMPLEMENTED AND REUSABLE
- PARTIALLY IMPLEMENTED
- DECLARED BUT UNIMPLEMENTED
- DESIGN REQUIRED
- SEPARATE AUTHORITY REQUIRED
- DEFER OUTSIDE WS-7

The classification SHALL identify the relevant source files and authoritative instruments.

## 4. Canonical Error-Code Taxonomy

This is a priority investigation.

### 4.1 Required inventory

Zed SHALL inspect the existing error and termination surfaces, including:

- Error Registry.
- Provider/model error definitions.
- Runtime stage errors.
- Governance refusal classifications.
- Scena execution errors.
- WS-3 binding failures.
- Parser and validation errors.
- EMR journal and replay errors.
- Orchestration termination classifications.
- Existing ON_ERROR transition handling.

Required taxonomy fields

For each canonical error:

| Field | Requirement |
|---|---|
| Code | Exact existing identifier |
| Origin | Subsystem producing the error |
| Classification | Validation, execution, governance, integrity, etc. |
| Severity | Existing authoritative severity, if defined |
| Recoverability | Recoverable, terminal or undetermined |
| Propagation | Scope and destination |
| Retry eligibility | Existing rule or explicit absence |
| Governance effect | Admission, refusal or prohibition |
| Replay treatment | Recorded failure or reuse classification |
| Handler eligibility | Whether WS-LE may eventually match it |
| Authority basis | Governing contract |

Important restriction

No new error-code taxonomy is ratified by this assessment.

Zed SHALL first identify the existing authoritative taxonomy and any inconsistencies.

## 5. Execution Failure Versus Valid Non-Convergence

The accepted WS6-D architecture distinguishes execution completion from collective decision success.

WS-7 SHALL preserve that distinction.

Valid collective outcomes

Examples include:

- NO_AGREEMENT
- DEADLOCK
- MODEL_CONFLICT
- VETOED
- ESCALATED
- AUTHORITY_UNAVAILABLE
- CEILING_EXCEEDED

These are not automatically execution errors.

Actual failure categories

Examples include:

- Invalid authored configuration.
- Malformed provider output.
- Schema validation failure.
- Missing required reference.
- Integrity failure.
- Unauthorised execution.
- Provider transport failure.

Mandatory investigation

Zed SHALL determine whether the existing execution and error contracts consistently distinguish:

- Valid unresolved collective outcomes.
- Recoverable execution failures.
- Terminal execution failures.
- Governance refusals.
- Integrity failures.
- Cancellation and timeout.
- Historical replay mismatches.

A valid unresolved decision SHALL NOT trigger an error handler merely because no collective decision was reached.

## 6. ON_ERROR Transition Assessment

The existing ON_ERROR transition kind was identified during the WS6-D language assessment.

WS-7 SHALL determine its actual contract.

### 6.1 Required questions

- Where is ON_ERROR declared?
- Which execution subsystem consumes it?
- Does it currently execute?
- Which error classifications can trigger it?
- Is handler selection deterministic?
- What is the handler's scope?
- Does it change execution state?
- Can it retry an operation?
- Can it alter governance decisions?
- How is handler selection recorded?
- How does replay reconstruct the transition?
- Does the contract support future Chord on error syntax?

Critical distinction

WS-7 owns the underlying transition and failure-handling contract.

WS-LE owns the future Chord on error language construct.

WS-7 SHALL NOT introduce new Chord handler grammar unless separately authorised.

## 7. Recovery, Retry and Replay

The Authority requires a clear separation.

### 7.1 Historical replay

Historical replay reconstructs accepted recorded evidence.

It SHALL NOT:

- Reinvoke providers.
- Rediscover Registry candidates.
- Re-execute CSP selection.
- Re-run institutional adjudication.
- Replace historical outcomes.

### 7.2 Recovery

Recovery attempts to continue or restore an execution after failure.

It may require:

- New execution actions.
- Governance revalidation.
- Checkpoint selection.
- New provider invocations.
- New resolution events.
- Explicit recovery provenance.

Recovery SHALL NOT be misrepresented as historical replay.

### 7.3 Retry

Retry is a separately governed recovery operation.

Zed SHALL assess:

- Retry eligibility.
- Attempt ceilings.
- Backoff rules.
- Idempotency.
- Provider/tool side effects.
- Governance admission.
- Error classification.
- Journal identity.
- Cancellation.
- Termination.

No automatic retry is authorised by this commission.

## 8. Durable Restart and Execution State

WS6-C/D established in-memory journalling and same-process recorded replay.

Durable restart was not demonstrated.

WS-7 SHALL assess whether durable restart is:

- Within its original scope.
- A Runtime Resilience successor obligation.
- A dependency requiring separate infrastructure.
- Outside the current tranche.

Required evidence

- Journal persistence model.
- Execution-state identity.
- Checkpoint boundaries.
- Accepted-output integrity.
- Restart idempotency.
- Partial execution handling.
- Recovery provenance.
- Governance revalidation.
- External side-effect safety.

No durable restart capability may be claimed without actual persistence and recovery evidence.

## 9. FCQR Concern Reconciliation

### 9.1 Mandatory complete review

Zed SHALL inspect the full authoritative FCQR population, including:

- FCQR index.
- FCQR current-state register.
- Stream-level concern records.
- Residual concerns register.
- Deferred concern destinations.
- Earlier WS-7 assignments.
- Runtime Resilience dependencies.
- Governance and replay concerns.

Known concerns

| Concern | Current status | Required assessment |
|---|---|---|
| R-17 | OPEN | Determine whether Level-S tool-work obligations affect WS-7 recovery |
| R-27 | OPEN | Determine whether persona/tool co-execution affects retry or recovery |
| R-28 | CLOSED | Preserve closure |
| R-29 | OPEN | Assess model-provenance implications |
| R-30 | OPEN | Assess provider-binding implications |

The review SHALL also include relevant RC-WS3D, WS-4, EMR, governance and distributed-runtime concerns.

### 9.2 Concern allocation

Every relevant concern SHALL receive:

- Exact identifier.
- Original definition.
- Current status.
- Existing owner.
- WS-7 relevance.
- Proposed implementation destination.
- Required acceptance evidence.
- Standing-pause implications.
- Proposed Authority action.

Classification

- IMPLEMENT IN WS-7
- RECONCILE IN WS-7
- DEPENDENCY ONLY
- DEFER TO SUCCESSOR
- RETAIN OPEN
- ALREADY CLOSED

No concern may be closed, reassigned or merged under this assessment.

## 10. Standing-Pause Review

All thirteen standing pauses SHALL be individually reviewed.

The accepted WS6-D temporary exceptions to pauses #1 and #5 have expired.

Pause #2 continuing-use remains bounded.

O-R10 is complete for its authorised WS6-D purpose.

Required assessment

For every pause:

- Exact identifier.
- Governing wording.
- Current status.
- WS-7 relevance.
- Proposed affected capability.
- Temporary exception requirement.
- Proposed scope.
- Proposed expiry.
- Evidence required for exception.
- Post-WS-7 release recommendation.
- Continuing restrictions.

Priority

Particular attention SHALL be given to:

- Pause #12, where error handling or recovery may be restricted.
- Any pause affecting Registry rediscovery or rebinding.
- Any pause affecting provider retry.
- Any pause affecting execution-state recovery.
- Any pause affecting durable persistence.

No standing pause is lifted or excepted by this commission.

## 11. Certified-Surface Assessment

Zed SHALL prepare a proposed implementation schedule covering:

- Error Registry.
- Provider/model error definitions.
- Runtime execution.
- Scena orchestration.
- ON_ERROR transitions.
- Governance.
- Checkpoint and recovery machinery.
- EMR journal.
- Replay contract.
- Replay harness.
- Execution-state persistence.
- Registry-resolution consumers.
- Relevant tests and fixtures.

For each proposed change:

- Exact path.
- Current SHA-256.
- XM8 membership.
- Frozen-contract status.
- Proposed modification.
- Authority basis.
- Standing-pause dependency.
- Test requirements.
- Alternative avoiding the change.

Starting baseline

XM8 remains locked at 405 members.

No manifest modification is authorised.

## 12. WS-LE Prerequisite Contract

WS-7 SHALL return a specific handover package for unified WS-LE.

### Mandatory prerequisites

A. Canonical error taxonomy

WS-LE must be able to identify:

- Matchable error codes.
- Error scopes.
- Recoverability.
- Terminal classifications.
- Governance refusal.
- Integrity failure.
- Handler eligibility.

B. ON_ERROR transition contract

WS-LE must know:

- Transition trigger.
- Handler selection.
- Handler scope.
- Error context.
- Execution continuation.
- Termination behaviour.
- Replay evidence.

C. Recovery boundaries

WS-LE must know which actions are:

- Permitted.
- Prohibited.
- Retryable.
- Terminal.
- Governance-dependent.
- Reserved for Runtime Resilience.

D. Language integration constraints

The handover SHALL identify the requirements for future:

```
on error ...
```

without implementing the grammar.

The existing WS-LE schedule remains unified and post-WS-7.

## 13. Proposed WS-7 Milestone Runbook

Zed SHALL assess the following provisional structure.

| Milestone | Objective |
|---|---|
| W7-0 | Scope, taxonomy and architectural decisions |
| W7-1 | Canonical error classifications |
| W7-2 | Error propagation and ON_ERROR transitions |
| W7-3 | Governed recovery and retry |
| W7-4 | Execution checkpointing and restart boundaries |
| W7-5 | Recovery provenance and replay separation |
| W7-6 | Integration and negative-path conformance |
| W7-7 | Live acceptance, final regression and preservation |

This is a proposal only.

Zed SHALL determine whether each milestone belongs in WS-7, should be deferred, or requires a separate Authority act.

## 14. Mandatory Readiness Checklist
WS7-AP01..AP24

| Gate | Required evidence |
|---|---|
| AP01 | Original WS-7 scope identified |
| AP02 | WS-6 closure reconciled |
| AP03 | HEAD and XM8 baseline verified |
| AP04 | Existing error taxonomy inventoried |
| AP05 | Error-code conflicts identified |
| AP06 | ON_ERROR transition contract assessed |
| AP07 | Error propagation boundaries assessed |
| AP08 | Valid non-convergence distinguished from failure |
| AP09 | Recovery versus replay boundary specified |
| AP10 | Retry governance and idempotency assessed |
| AP11 | Provider/tool failure handling assessed |
| AP12 | Checkpoint and restart feasibility assessed |
| AP13 | Durable restart ownership determined |
| AP14 | Registry re-resolution/rebinding ownership determined |
| AP15 | Full FCQR population reviewed |
| AP16 | Relevant concerns allocated provisionally |
| AP17 | All thirteen standing pauses reviewed |
| AP18 | Temporary exception candidates identified |
| AP19 | Certified-surface schedule prepared |
| AP20 | WS-LE prerequisites specified |
| AP21 | Milestone runbook proposed |
| AP22 | Acceptance and regression strategy prepared |
| AP23 | No behavioural implementation undertaken |
| AP24 | Final readiness recommendation returned |

WS7-AP01..AP24 SHALL be individually evidenced.

A gate may PASS by establishing a documented limitation or Authority decision requirement.

It does not imply that the underlying capability is implemented.

## 15. Required Deliverables

- WS7-AP-D01: Governing Instrument and Scope Inventory.
- WS7-AP-D02: WS-6 Closure and XM8 Baseline Reconciliation.
- WS7-AP-D03: Existing Error-Code Taxonomy Inventory.
- WS7-AP-D04: Error Classification and Propagation Assessment.
- WS7-AP-D05: ON_ERROR Transition-Contract Assessment.
- WS7-AP-D06: Recovery, Retry and Governance Boundary.
- WS7-AP-D07: Historical Replay Versus Recovery Assessment.
- WS7-AP-D08: Execution Checkpointing and Restart Feasibility.
- WS7-AP-D09: Provider, Tool and Member Failure Handling.
- WS7-AP-D10: Complete FCQR Concern Reconciliation.
- WS7-AP-D11: Thirteen-Pause Inventory and Exception Schedule.
- WS7-AP-D12: Certified-Surface and XM8 Impact Schedule.
- WS7-AP-D13: WS-LE Error-Handling Prerequisite Contract.
- WS7-AP-D14: Proposed WS-7 Milestone Runbook.
- WS7-AP-D15: Deterministic, Negative-Path and Live Acceptance Plan.
- WS7-AP-D16: Residual Risks and Authority Decision Register.
- WS7-AP-D17: Final WS-7 Readiness Recommendation.

## 16. Readiness Classification

Zed SHALL return one of:

PASS — The scope is sufficiently defined for bounded implementation-entry approval.

PASS WITH CONDITIONS — The scope is feasible but requires specific Authority decisions, certified-surface permissions or standing-pause exceptions.

RETURN FOR ARCHITECTURAL ADJUDICATION — A foundational contract or ownership conflict remains unresolved.

BLOCKED — Required evidence or preservation integrity is unavailable.

The return SHALL separately state readiness for:

- Detailed scoped design.
- Implementation commission preparation.
- Behavioural implementation.

These are distinct permissions.

## 17. Execution Direction

The Authority commissions one bounded evidence-only assessment cycle.

Authorised activities

- Read-only repository inspection.
- Contract and architecture inventory.
- FCQR analysis.
- Standing-pause analysis.
- Error taxonomy reconciliation.
- Recovery and replay assessment.
- Proposed acceptance fixtures.
- Certified-surface planning.
- Additive evidence production.
- Additive governance recording.

Prohibited activities

Zed SHALL NOT:

- Implement WS-7 behaviour.
- Modify the Error Registry.
- Change canonical error codes.
- Modify ON_ERROR execution.
- Introduce retries.
- Implement checkpoint/restart.
- Modify Registry APIs.
- Modify EMR or replay behaviour.
- Modify Chord grammar/parser.
- Modify XM8.
- Lift standing pauses.
- Close or reassign FCQR concerns.
- Open WS-LE.
- Push remotely.
- Rewrite historical evidence.
- Create new .fugue/work/ population.

## 18. Stop Conditions

Zed SHALL stop and return if:

- The accepted WS-6 closure baseline cannot be verified.
- The original WS-7 scope cannot be reconciled.
- The authoritative error taxonomy is contradictory.
- The ON_ERROR transition contract conflicts with governance.
- Recovery would require unapproved provider or Registry actions.
- Replay integrity would be weakened.
- A standing pause prohibits the assessment.
- An excluded certified surface would require modification during assessment.
- An unexplained XM8 discrepancy appears.
- Historical evidence would require rewriting.

A finding that future implementation needs an exception is not itself a stop condition for this read-only assessment.

## 19. Recording and Authority Return

Zed SHALL:

- Record this commission verbatim.
- Verify the starting baseline.
- Complete WS7-AP01..AP24.
- Produce WS7-AP-D01..D17.
- Reconcile the full FCQR population.
- Reconcile all thirteen standing pauses.
- Identify required Authority decisions.
- Prepare the proposed milestone runbook.
- Define WS-LE prerequisites.
- Append the assessment milestone to the session log.
- Update Working State additively.
- Preserve WS-6 closure.
- Preserve the XM8 manifest.
- Return one consolidated evidence package.
- Await separate implementation authority.

No silent progression is authorised.

## 20. Final Authority Determinations

- D-1: WS-7 scope and implementation-entry readiness assessment is COMMISSIONED.
- D-2: Original WS-7 scope reconciliation is mandatory.
- D-3: Canonical error taxonomy and ON_ERROR assessment are mandatory.
- D-4: Recovery, retry and replay responsibilities SHALL remain distinct.
- D-5: Complete FCQR reconciliation is mandatory.
- D-6: All thirteen standing pauses SHALL be individually assessed.
- D-7: WS-LE prerequisite deliverables are mandatory.
- D-8: WS7-AP01..AP24 and WS7-AP-D01..D17 are mandatory.
- D-9: No standing pause is lifted.
- D-10: No FCQR concern is closed or reassigned.
- D-11: No behavioural implementation is authorised.
- D-12: XM8 remains locked at 405 members.
- D-13: WS-LE remains unified, post-WS-7 and unopened.
- D-14: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: COMMISSION WS-7 SCOPE AND IMPLEMENTATION-ENTRY READINESS ASSESSMENT

- WS-6: CLOSED WITH QUALIFICATIONS
- WS-7: READINESS ASSESSMENT ONLY
- WS-LE: UNIFIED, POST-WS-7, UNOPENED
- Error taxonomy: ASSESS
- ON_ERROR: ASSESS
- Recovery/replay: RECONCILE
- FCQR: COMPLETE REVIEW
- Standing pauses: ALL THIRTEEN REVIEWED, NONE LIFTED
- XM8: 405 MEMBERS, LOCKED
- Behavioural implementation: NOT AUTHORISED
- Remote push: NOT AUTHORISED

**End of Authority Commission.**
