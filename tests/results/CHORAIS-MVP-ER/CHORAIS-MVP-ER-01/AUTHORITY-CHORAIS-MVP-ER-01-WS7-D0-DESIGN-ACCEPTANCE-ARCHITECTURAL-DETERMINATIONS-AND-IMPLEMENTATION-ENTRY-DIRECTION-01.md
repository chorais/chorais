# AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01

WS-7 Architectural Ratification, Canonical Error Contracts, ON_ERROR Reconciliation, Governance Evidence and Implementation-Entry Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: D0, Final Architectural Determinations
Classification: Binding design acceptance, architectural ratification and pre-implementation readiness direction
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Controlling instruments

- AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
- WS7-READINESS-AUTHORITY-CHECKPOINT-REVIEW-01
- WS7-D0-AUTHORITY-DESIGN-REVIEW-01
- WS-6 Final Closure and Preservation Acceptance.
- Applicable FCQR, standing-pause, certified-surface, governance and replay instruments.

## Authoritative design evidence

WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-REPORT-01.md, including WS7-D0-D01..D20 and AD-1..AD-14.

## 1. Purpose

The Authority accepts the completed WS-7 D0 design assessment and establishes the architectural contracts governing subsequent implementation.

This instrument SHALL:

- Accept WS-7 D0 design.
- Ratify AD-1..AD-14.
- Establish the canonical error model.
- Establish error-routing ownership and target architecture.
- Define transition precedence and ambiguity handling.
- Preserve governance refusal and replay integrity.
- Establish retry and recovery boundaries.
- Ratify provider/model attribution requirements.
- Determine R-29's WS-7 destination.
- Establish certified-surface approval conditions.
- Preserve all thirteen standing pauses.
- Ratify WS-LE prerequisite contracts.
- Establish W7-M1..M7 implementation sequencing.
- Require a formal pre-implementation evidence package.
- Reserve behavioural implementation for a separate commission.

Architectural ratification does not itself authorise behavioural implementation.

## 2. D0 Design Acceptance

The Authority determines:

WS-7 D0: ACCEPTED WITH CONDITIONS.

| Acceptance population | Result |
|---|---|
| WS7-D0-AC01..AC24 | 24/24 PASS |
| WS7-D0-D01..D20 | 20/20 delivered |
| Governance design | Evidenced |
| Error taxonomy | Evidenced |
| ON_ERROR reconciliation | Evidenced |
| Execution provenance | Evidenced |
| Replay integrity | Evidenced |
| FCQR review | Complete |
| Standing-pause review | 13/13 |
| WS-LE prerequisites | Evidenced |
| Behavioural implementation | Not performed |

The design findings and corrections to earlier readiness assumptions are accepted as the authoritative design evidence.

No earlier historical record SHALL be retrospectively rewritten.

## 3. Binding WS-7 Scope

The Authority reaffirms: WS-7 owns Governance, Provenance and Execution Evidence.

### Included

- Governance decision attribution.
- Canonical error identity and classification.
- Error propagation.
- Existing error-transition reconciliation.
- Execution termination evidence.
- Provider/model provenance.
- Source-of-origin provenance.
- Replay and evidence integrity.
- WS-LE prerequisite contracts.

### Excluded

- Durable restart.
- Checkpoint recovery.
- Mesh recovery.
- Registry rediscovery.
- Execution rebinding.
- New recovery schedulers.
- General automatic retry implementation.
- Distributed recovery.
- Chord on error language syntax.

Runtime Resilience remains a separately governed successor.

## 4. Architectural Determinations AD-1..AD-14

### AD-1: Canonical Error-Taxonomy Ownership

Determination: RATIFY OPTION B.

The existing runtime.* canonical error vocabulary SHALL be the authoritative execution-time error vocabulary.

The runtime canonical error constructor and its accepted records remain the primary execution contract.

Binding requirements:

- Preserve existing canonical runtime error codes.
- Produce a consolidated design-time taxonomy.
- Establish explicit mappings for legacy and subsystem vocabularies.
- Preserve originating error identity.
- Distinguish canonical codes from diagnostic aliases.
- Preserve existing replay and termination compatibility.
- Reject unsupported mappings explicitly.
- Avoid introducing a competing runtime error registry.

#### error_registry.py

The existing Error Registry SHALL be reconciled as a recoverability/classification source.

Its final retention or retirement requires an implementation-level compatibility assessment.

No deletion or replacement is authorised by this determination.

Acceptance: the implementation design SHALL establish one authoritative owner for every matchable error code.

### AD-2: Severity Authority and Compatibility

Determination: RATIFY OPTION B.

The Authority adopts:

- V5: Authoritative execution-time severity vocabulary.
- V4: Authoritative Scena canonical-output severity vocabulary.

A formal compatibility mapping SHALL connect them.

Required semantics — the mapping SHALL:

- Preserve info.
- Preserve warning.
- Preserve error.
- Explicitly reconcile fatal and critical.
- Preserve original severity evidence.
- Reject unsupported conversion.
- Avoid silent severity downgrading.
- Preserve legacy output contracts.

Mandatory design rule: `fatal` and `critical` SHALL be treated as explicitly mapped top-tier severities, not unrelated values.

Zed SHALL define the exact bidirectional conversion and negative-path behaviour before implementation.

Acceptance: round-trip tests SHALL demonstrate that severity information is not silently lost.

### AD-3: CanonicalError Representation

Determination: RATIFY OPTION B.

The two existing representations SHALL remain distinct:

- Runtime CanonicalError TypedDict.
- Scena CanonicalError frozen dataclass.

Authorised target: an explicit conversion contract SHALL be established at the accepted Chord/Scena execution boundary.

Mandatory fields — the conversion SHALL preserve, where available:

- Canonical error code.
- Original subsystem code.
- Severity.
- Origin.
- Execution scope.
- Error category.
- Metadata.
- Causal reference.
- Governance classification.
- Evidence reference.

Restrictions:

- No string-only lossy conversion.
- No fabricated metadata.
- No silent replacement with a generic error.
- No public-signature change without separate certified-surface authority.

The exact conversion schema SHALL be evidenced before behavioural implementation.

### AD-4: X5 and SCENA Error Identity

Determination: RATIFY OPTION A.

X5 error identity SHALL survive canonicalisation.

The existing lossy collapse into `SCENA_UNKNOWN_ERROR` SHALL NOT remain the intended canonical contract.

Required design:

- Preserve X5 identity.
- Establish explicit compatibility mappings.
- Retain legacy diagnostic attribution.
- Distinguish genuinely unknown errors from known X5 codes.
- Preserve error severity.
- Preserve causal provenance.
- Reject ambiguous mappings.
- Provide compatibility tests for accepted Scena fixtures.

Implementation condition: because canonicalisation changes may affect frozen output fingerprints, the implementation commission SHALL identify exact certified surfaces and compatibility consequences.

No canonicalisation modification is authorised by this instrument.

### AD-5: Stage-Level and Graph-Level ON_ERROR Ownership

Determination: RATIFY OPTION A AS TARGET, OPTION B AS TRANSITIONAL.

The Authority adopts a single authoritative error-transition selection contract as the target architecture.

Target architecture: graph-level ErrorRouteIR SHALL be assessed for lowering into the canonical executable transition representation.

The accepted stage-level DefaultTransitionRouter remains the preferred selection mechanism.

Transitional architecture — until compatibility is demonstrated:

- Stage/Scena routing and assembly-node routing remain explicitly separated.
- No execution may silently mix the two routing domains.
- Existing assembly-node ErrorRouter behaviour remains preserved.
- No graph route is silently discarded.
- No implicit migration is authorised.

Mandatory compatibility assessment — Zed SHALL determine:

- Whether SyncExecutionEngine is on a certified execution path.
- Whether graph-node and stage identities can be mapped safely.
- How wildcard `any` matching is represented.
- How multiple fallback nodes are represented.
- How fail_fast semantics are preserved.
- How existing authored transitions interact with graph routes.
- Whether lowering changes execution order.
- Whether existing replay evidence remains compatible.
- Whether one consumer can support both representations without semantic loss.
- Which legacy fixtures require preservation.

Authority condition: Option A is the target, not permission to remove the existing graph-level consumer immediately.

If lossless lowering cannot be demonstrated, Zed SHALL return for architectural adjudication.

### AD-6: Error-Transition Precedence

Determination: RATIFY AUTHORED-ORDER PRECEDENCE AS TARGET.

The Authority rejects incidental lexicographic target-stage ordering as the intended language contract.

Binding principles:

- Authored order SHALL be preserved.
- Explicit priority SHALL be honoured where supported.
- Selection SHALL be deterministic.
- Governance refusal retains precedence.
- Multiple matching transitions SHALL have a defined ambiguity contract.
- The selected transition SHALL be attributable.
- Replay SHALL reconstruct the recorded selection.

Multiple ON_ERROR transitions — the Authority adopts the following design direction:

Multiple matching routes without an unambiguous authorised precedence SHALL fail explicitly.

Zed SHALL assess two compatible mechanisms:

- Explicit priority followed by authored source order.
- Pre-dispatch rejection of ambiguous same-priority routes.

The final rule SHALL preserve existing authored compatibility wherever possible.

Required compatibility gate — before changing runtime selection:

- Inventory existing multi-error-transition fixtures.
- Identify current lexicographic outcomes.
- Compare proposed authored-order outcomes.
- Identify changed results.
- Identify any previously valid Scena that would become invalid.
- Return a compatibility-impact matrix.

No silent change to accepted routing semantics is authorised.

### AD-7: Dormant ON_ERROR Attribute Branch

Determination: RATIFY REMOVAL.

The dormant `getattr(transition, "on_error", False)` branch SHALL be removed during the authorised transition-reconciliation milestone.

Conditions:

- Confirm the executable transition type lacks the attribute.
- Preserve the authoritative predicate_ir.kind == "error" mechanism.
- Demonstrate byte-compatible behaviour for unaffected routes.
- Preserve governance refusal precedence.
- Run targeted transition-router regression.
- Attribute any XM8 drift.

No removal is authorised before the relevant implementation milestone.

### AD-8: Existing Retry Governance

Determination: ADOPT THE FOUR-SURFACE INVENTORY.

The Authority accepts the D0 classification.

| Mechanism | Determination |
|---|---|
| M1: Stage max_retries | RECONCILE |
| M2: ProviderInvocationEngine | RECONCILE |
| M3: X.4.6.3 execute_with_retry | RECONCILE AND RESTRICT |
| M4: Governance backoff gate | RETAIN AS CONFORMANT |

Binding restrictions:

- No new retry engine.
- No general retry expansion.
- No automatic recovery implementation.
- No retry of governance refusals.
- No uncontrolled repeated side effects.
- No assumption that computed backoff is actually slept.
- No implicit retry through ON_ERROR.

M3 priority: the existing M3 behaviour requires particular scrutiny because it:

- Classifies failures using message-text matching.
- Has different empty-retry_on semantics from M2.
- Does not distinguish governance failures at its own layer.
- Can return an error rather than raise it.

Implementation condition: any behavioural restriction or correction to M1–M3 requires separate Authority approval.

WS-7 may design and implement error-classification evidence within its original scope, but SHALL NOT introduce Runtime Resilience machinery.

### AD-9: Provider and Model Provenance

Determination: RATIFY REQUEST-RESOLVED MODEL AS PRIMARY.

The Authority adopts:

- Request-resolved model: Primary execution-model identity.
- Provider-reported model: Independent corroborating evidence where available.
- Authored model declaration: Preserved separately.

Mandatory evidence — each applicable execution record SHALL identify:

- Authored model declaration.
- Resolved model identity.
- Provider identity.
- Effective request model.
- Provider-reported model, if supplied.
- Execution identity.
- Stage/invocation identity.
- Evidence source.
- Evidence classification.
- Relevant digest or journal reference.

Missing evidence: where the provider does not report a model identity, the field SHALL remain absent with explicit classification.

No provider identity may be inferred solely from authored configuration.

RQ-3: the accepted WS-6 model-attribution qualification SHALL remain open until actual execution and replay evidence proves the enhancement.

### AD-10: R-29 Destination

Determination: RECONCILE IN WS-7.

The Authority establishes WS-7 as the intended implementation destination for:

R-29: Stage-Level Attribution of the Actual Selected Model in Stage Provenance.

Conditions:

- Preserve R-29's original closure requirement.
- Preserve its current OPEN status.
- Preserve its historical ownership and evidence.
- Implement only through separately authorised provenance work.
- Require actual selected-model attribution.
- Preserve existing provenance contracts.
- Demonstrate replay compatibility.
- Return closure evidence for separate Authority disposition.

This determination establishes the destination, not concern closure.

### AD-11: Certified-Surface Permissions and XM8

Determination: APPROVE THE D0 SCHEDULE AS THE PLANNING BASELINE.

The certified-surface inventory in D0-D14 is accepted for implementation planning.

Implementation authority: certified-surface modification SHALL be granted by milestone, not globally.

Each implementation commission SHALL identify:

- Exact path.
- Starting digest.
- XM8 membership.
- M7 pin status.
- Permitted change.
- Frozen public contract.
- Relevant standing pause.
- Required regression.
- Expected drift.
- Re-freeze dependency.

Unpinned surfaces: unpinned but load-bearing error and provenance surfaces SHALL be assessed for later XM8 membership.

No automatic admission is authorised.

Starting XM8:

- Manifest: tests/fixtures/mvp/lockdown_manifest.json
- SHA-256: 43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b
- Membership: 405
- Status: X.M.8 LOCKED

No manifest modification or re-freeze is authorised now.

### AD-12: Standing-Pause Exceptions

Determination: NO EXCEPTIONS GRANTED.

All thirteen standing pauses remain binding.

#### Pause #6

A narrow provider-path exception MAY be requested for W7-M5 if implementation requires modification of provider-facing surfaces.

It SHALL identify: exact files; required model-attribution changes; governance controls; live acceptance requirements; expiry; preservation obligations.

#### Pause #12

No exception is granted. Recovery, checkpointing, restart and related machinery remain outside WS-7.

#### Pause #11

Governance Runtime surfaces remain separately approval-gated.

#### Pause #3

Protected-file modifications require the accepted interim-drift and re-freeze discipline.

Continuing restrictions: the expired WS6-D pause #1/#5 exceptions remain expired. No standing pause is permanently released.

### AD-13: WS-LE Prerequisite Contract

Determination: RATIFY.

The Authority accepts WSLE-01..WSLE-06 as mandatory WS-7 successor deliverables.

| Gate | Required WS-7 output |
|---|---|
| WSLE-01 | Canonical error vocabulary |
| WSLE-02 | Error matching and handler eligibility |
| WSLE-03 | ON_ERROR transition semantics |
| WSLE-04 | Handler scope and continuation |
| WSLE-05 | Governance, retry and recovery boundaries |
| WSLE-06 | Replay and provenance obligations |

WS-LE restrictions — WS-LE SHALL NOT need to introduce:

- A second error taxonomy.
- A second transition engine.
- A separate recovery scheduler.
- An alternative governance-admission mechanism.

Scheduling: WS-LE remains unified and scheduled after WS-7.

No WS-LE opening or implementation is authorised.

### AD-14: Implementation Milestones and RQ-5

#### Determination A: RATIFY W7-M1..M7

| Milestone | Scope |
|---|---|
| W7-M1 | Governance and execution evidence |
| W7-M2 | Canonical error taxonomy |
| W7-M3 | Error propagation and termination |
| W7-M4 | ON_ERROR transition reconciliation |
| W7-M5 | Provider/model and source provenance |
| W7-M6 | Evidence integrity and replay |
| W7-M7 | Live conformance, final regression and preservation |

Every milestone SHALL have an Authority checkpoint.

Regression policy:

- Normal milestones: affected and tight blast-radius regression.
- Parser regeneration: complete unit suite mandatory.
- Final W7-M7: complete unit suite mandatory.
- Preservation-only work: no automatic full-suite rerun.

#### Determination B: RQ-5 RETAINED PENDING COMPATIBILITY ASSESSMENT

The Authority does not ratify retirement of legacy collective-result replay at this stage.

Zed SHALL assess:

- Existing WS6-C replay promises.
- Consumers of CollectiveResultRecord.
- Whether collective-outcome replay covers the same historical use cases.
- Frozen-contract compatibility.
- Whether legacy collective-result records must remain independently replayable.
- Whether retirement would invalidate accepted evidence.

Required return: Zed SHALL produce a bounded RQ-5 compatibility assessment before W7-M6 implementation authority.

No legacy replay capability may be silently removed.

## 5. Additional Architectural Findings Requiring Implementation Planning

The D0 report identified several issues beyond AD-1..AD-14. The Authority directs Zed to include them in the implementation-entry evidence package.

### 5.1 Governance ingress carve-out

Assess the existing broad runtime.policy.* ingress exception.

Required: exact current behaviour; intended phase-specific exception; trace-consistency implications; proposed narrowing; negative-path fixtures.

No change is authorised yet.

### 5.2 Governance evidence identity

Specify: enforcement-point classification; policy identity and version; decision identity; governed subject; evidence digest; execution disposition.

### 5.3 Refusal vocabulary

Reconcile: runtime.policy.*; runtime.governance.blocked; X9 admission codes; GovernanceBlockedError; existing GovernanceValidationError classes.

No refusal may become handler-eligible merely through conversion.

### 5.4 Silent exception swallowing

Assess the identified conversion-failure paths in provider_adapter.py and tool_invoker.py.

Propose explicit error preservation without introducing unapproved provider behaviour.

### 5.5 MCP error collapse

Determine how timeout, connection and unreachable errors retain their original identities.

### 5.6 Tool-stage error handling

Determine whether route_to_error_stage should become executable or remain an annotation-only contract.

### 5.7 Canonical execution identity

Establish how journal, trace, audit and replay identities correlate without introducing incompatible identity semantics.

### 5.8 Durable error and termination evidence

Propose digest-protected error and termination records.

No durable restart is authorised.

### 5.9 Declared provenance modules

Assess whether currently declared-but-unwired provenance modules should be: integrated within WS-7; retained as declared-only; deferred; proposed for retirement.

### 5.10 Packaging and record errata

Assess: retired error vocabulary copies under build/lib and archive; Stream G FCQR row-numbering inconsistency.

No historical rewriting or FCQR mutation is authorised.

## 6. Mandatory Pre-Implementation Evidence Checklist — WS7-PIE01..PIE32

The following checklist SHALL be completed before the WS-7 behavioural implementation commission is issued.

A PASS requires concrete evidence, not merely an architectural recommendation.

### A. Authority and baseline

| Gate | Requirement |
|---|---|
| PIE01 | This instrument recorded verbatim |
| PIE02 | WS-6 closure and WS-7 scope verified |
| PIE03 | Repository HEAD and working tree attributed |
| PIE04 | XM8 digest, membership and status verified |
| PIE05 | All thirteen standing pauses reconciled |
| PIE06 | FCQR concern statuses verified unchanged |

### B. Canonical error model

| Gate | Requirement |
|---|---|
| PIE07 | AD-1 taxonomy ownership recorded |
| PIE08 | Consolidated error-code inventory prepared |
| PIE09 | AD-2 severity mapping specified |
| PIE10 | AD-3 CanonicalError conversion specified |
| PIE11 | AD-4 X5 identity-preservation mapping specified |
| PIE12 | Governance refusal and integrity classifications specified |

### C. ON_ERROR architecture

| Gate | Requirement |
|---|---|
| PIE13 | Stage-level routing contract baselined |
| PIE14 | Graph-level routing consumer and certified-path status verified |
| PIE15 | Graph-to-stage compatibility matrix prepared |
| PIE16 | Authored-order precedence compatibility matrix prepared |
| PIE17 | Multiple matching ON_ERROR ambiguity rule specified |
| PIE18 | Dormant branch removal test plan prepared |

### D. Governance and retry

| Gate | Requirement |
|---|---|
| PIE19 | Four retry mechanisms inventoried and classified |
| PIE20 | No-governance-retry invariants specified |
| PIE21 | Existing backoff behaviour documented accurately |
| PIE22 | Ingress carve-out and trace-consistency assessment prepared |

### E. Provenance and replay

| Gate | Requirement |
|---|---|
| PIE23 | Request-resolved model attribution contract specified |
| PIE24 | Provider-reported model evidence contract specified |
| PIE25 | Execution-event identity correlation specified |
| PIE26 | Error/termination provenance record contract proposed |
| PIE27 | Replay integrity and zero-provider-call acceptance specified |
| PIE28 | RQ-5 compatibility assessment scheduled before W7-M6 |

### F. Implementation readiness

| Gate | Requirement |
|---|---|
| PIE29 | Exact milestone-certified-surface schedule prepared |
| PIE30 | W7-M1..M7 acceptance and regression plan prepared |
| PIE31 | WSLE-01..WSLE-06 handover obligations mapped to milestones |
| PIE32 | No behavioural implementation, XM8 edit, pause lift or FCQR mutation undertaken |

WS7-PIE01..PIE32 SHALL BE INDIVIDUALLY EVIDENCED.

Passing standard — the pre-implementation package passes only when:

- 32/32 gates are satisfied.
- All unresolved architectural dependencies are identified.
- Every proposed certified-surface change has an Authority basis.
- No standing-pause restriction is bypassed.
- No frozen public contract is silently reinterpreted.
- The milestone implementation plan contains executable acceptance criteria.

A documented unresolved implementation dependency may be carried only where the corresponding milestone remains explicitly gated.

## 7. Pre-Implementation Evidence Deliverables

Zed SHALL produce:

- WS7-PIE-D01: Baseline and Authority Ratification Record.
- WS7-PIE-D02: Consolidated Canonical Error-Code Inventory.
- WS7-PIE-D03: Severity and CanonicalError Conversion Contract.
- WS7-PIE-D04: X5/SCENA Identity-Preservation Matrix.
- WS7-PIE-D05: Stage/Graph ON_ERROR Compatibility Assessment.
- WS7-PIE-D06: Authored-Order and Ambiguity Fixture Specification.
- WS7-PIE-D07: Retry Governance and Ingress Carve-Out Assessment.
- WS7-PIE-D08: Governance Evidence and Refusal Classification.
- WS7-PIE-D09: Provider/Model Attribution Contract.
- WS7-PIE-D10: Execution Identity, Error and Termination Provenance.
- WS7-PIE-D11: Replay Integrity and RQ-5 Compatibility Schedule.
- WS7-PIE-D12: Certified-Surface and XM8 Impact Register.
- WS7-PIE-D13: Standing-Pause and FCQR Reconciliation.
- WS7-PIE-D14: W7-M1..M7 Implementation and Acceptance Runbook.
- WS7-PIE-D15: WS-LE Prerequisite Handover Schedule.
- WS7-PIE-D16: Final Pre-Implementation Readiness Recommendation.

## 8. Mandatory Implementation Acceptance Design

Each future W7 milestone SHALL define:

- Positive-path fixtures.
- Negative-path fixtures.
- Governance-refusal fixtures.
- Identity and provenance assertions.
- Error classification assertions.
- Replay and integrity assertions.
- Legacy compatibility tests.
- XM8 drift checks.
- Milestone-end Authority checkpoint.
- Stop and rollback conditions.

W7-M7 final evidence: the accepted W7-FINAL01..FINAL16 population remains mandatory.

In particular: actual governance attribution; canonical error identity preservation; severity conversion; error propagation; ON_ERROR routing; provider/model attribution; source-of-origin tracing; digest-protected error and transition evidence; replay without provider calls; tamper rejection; legacy WS-1..WS-6 compatibility; final XM8 reconciliation.

The complete unit suite SHALL run at W7-M7.

## 9. Certified-Surface Authority

This instrument ratifies the architectural schedule but does not grant unrestricted source-edit authority.

Required implementation approach: each milestone commission SHALL identify the exact surfaces it may modify.

Protected surfaces — any XM8-pinned change SHALL require:

- Starting digest verification.
- Explicit Authority basis.
- Interim drift ledger.
- Targeted regression.
- Final preservation reconciliation.

Provider-path changes: pause #6 remains binding. W7-M5 SHALL obtain a narrow provider-path exception before any affected implementation.

Governance Runtime: pause #11 remains binding. No Governance Runtime modification is authorised without a separate applicable Authority determination.

Recovery: pause #12 remains binding. No recovery, checkpointing or restart implementation is authorised.

## 10. Regression and Milestone Checkpoints

The accepted WS6-D testing discipline SHALL apply.

Normal milestones — run:

- Directly affected tests.
- Tight blast-radius regression.
- Negative-path conformance.
- Frozen-contract compatibility.
- XM8 preservation checks.

Parser regeneration — any authorised grammar/parser regeneration SHALL trigger:

- Authoritative parser regeneration.
- Grammar/specification reconciliation.
- Chord sanity.
- Complete unit regression.
- Drift attribution.

Final milestone: W7-M7 SHALL execute the complete unit suite against the final behavioural baseline.

Checkpoints: Zed SHALL stop after each milestone and await CONTINUE / HOLD / RETURN / STOP.

No silent progression is authorised.

## 11. Implementation-Entry Decision Gates

The Authority establishes three distinct states.

**State A: Architectural design accepted** — granted by this instrument. AD-1..AD-14 are ratified subject to the conditions recorded above.

**State B: Implementation commission ready** — requires: WS7-PIE01..PIE32 complete; WS7-PIE-D01..D16 delivered; certified-surface schedule reconciled; outstanding compatibility decisions identified; no blocking standing-pause conflict.

**State C: Behavioural implementation authorised** — requires a separate Authority commission.

State B does not automatically grant State C.

## 12. Stop Conditions

Zed SHALL stop and return if:

- The accepted XM8 baseline cannot be verified.
- A canonical error conversion would lose identity.
- Severity mapping cannot preserve top-tier meaning.
- Graph-to-stage routing cannot preserve required semantics.
- Authored-order precedence creates an unadjudicated compatibility break.
- Governance refusal becomes handler-eligible.
- Retry behaviour changes during evidence preparation.
- Provider/model attribution requires unauthorised provider modification.
- A second routing engine becomes necessary without approved transitional separation.
- Replay integrity would be weakened.
- An excluded recovery surface requires modification.
- A standing pause prohibits the proposed activity.
- FCQR status would require mutation.
- Historical evidence would require rewriting.
- Unexplained XM8 drift appears.

Return the smallest corrective Authority decision input.

## 13. Execution Direction

Zed SHALL complete one bounded FM-M7 Fugue-Fast pre-implementation evidence cycle.

Authorised:

- Record this instrument verbatim.
- Verify the baseline.
- Prepare compatibility matrices.
- Prepare taxonomy and conversion contracts.
- Prepare proposed acceptance fixtures.
- Reconcile certified surfaces.
- Reconcile standing pauses.
- Reconcile FCQR.
- Prepare milestone implementation plans.
- Produce additive evidence.
- Update governance records additively.

Not authorised:

- Behavioural implementation.
- Error Registry modification.
- Error-code mutation.
- ON_ERROR rewiring.
- Retry changes.
- Provider transport changes.
- Governance Runtime changes.
- Chord grammar/parser changes.
- EMR/replay changes.
- XM8 manifest modification.
- Standing-pause lift.
- FCQR concern closure or reassignment.
- WS-LE opening.
- Remote push.
- Historical rewriting.
- New .fugue/work/ population.

## 14. Recording and Authority Return

Zed SHALL:

- Record this instrument verbatim.
- Complete WS7-PIE01..PIE32.
- Produce WS7-PIE-D01..D16.
- Preserve the accepted D0 report.
- Record AD-1..AD-14 determinations.
- Preserve unresolved implementation gates.
- Record the certified-surface schedule.
- Preserve all thirteen standing pauses.
- Preserve FCQR statuses.
- Preserve XM8.
- Append the readiness milestone to the session log.
- Update Working State additively.
- Return one consolidated pre-implementation evidence package.
- STOP before behavioural implementation.

No silent progression is authorised.

## 15. Final Authority Determinations

- D-1: WS-7 D0 is ACCEPTED WITH CONDITIONS.
- D-2: AD-1..AD-14 are RATIFIED AS SPECIFIED IN THIS INSTRUMENT.
- D-3: Runtime canonical errors are the execution-time authority.
- D-4: V5/V4 severity mapping is mandatory.
- D-5: Dual CanonicalError representations remain, with explicit conversion.
- D-6: X5 error identity SHALL be preserved.
- D-7: One error-routing architecture is the target; transitional domain separation is mandatory.
- D-8: Authored-order transition precedence is the target, subject to compatibility acceptance.
- D-9: Existing retries remain unchanged pending separately authorised reconciliation.
- D-10: Request-resolved model identity is the primary provenance source.
- D-11: R-29 is designated for WS-7 reconciliation and remains OPEN.
- D-12: RQ-5 remains pending compatibility assessment.
- D-13: W7-M1..M7 are adopted as the implementation milestone structure.
- D-14: WSLE-01..WSLE-06 are accepted as successor prerequisites.
- D-15: WS7-PIE01..PIE32 and WS7-PIE-D01..D16 are mandatory.
- D-16: No behavioural implementation is authorised.
- D-17: XM8 remains locked at 405 members.
- D-18: All thirteen standing pauses remain binding.
- D-19: WS-LE remains unified, post-WS-7 and unopened.
- D-20: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT WS-7 D0 ARCHITECTURE; RATIFY AD-1..AD-14; COMMISSION PRE-IMPLEMENTATION EVIDENCE READINESS

- WS-7 D0: ACCEPTED WITH CONDITIONS
- AD-1..AD-14: RATIFIED WITH IMPLEMENTATION GATES
- Pre-implementation evidence: AUTHORISED
- Behavioural implementation: NOT AUTHORISED
- XM8: 405 MEMBERS, LOCKED
- Standing pauses: RETAINED
- WS-LE: UNIFIED, POST-WS-7
- Remote push: NOT AUTHORISED

End of Authority Instrument.

---

## Drafting rationale (recorded as supplementary authority communication)

This instrument settles the fourteen architectural decisions while deliberately retaining compatibility gates for the most consequential changes.

The 32-point pre-implementation checklist ensures we cannot proceed from a plausible design into behavioural implementation without first proving the error-taxonomy mappings, routing compatibility, governance boundaries, provenance contracts and certified-surface requirements.

It also keeps the programme's sequencing intact: WS-7 establishes the error and execution-evidence foundation; unified WS-LE follows after WS-7 delivers its prerequisites.
