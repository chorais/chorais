# AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01

Authority Implementation Commission: Canonical Chord-Authored Single-Persona Execution

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS5-A
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS5-SCOPE-AND-PHASE-BOUNDARY-01
Classification: Bounded implementation commission with mandatory opening authority gates
Status: DRAFT FOR AUTHORITY ISSUE

> Recording provenance (additive note, recorded 2026-12-15): recorded verbatim in programme history on delivery to the Executor. WS5-A COMMISSIONED UPON ISSUE (sign-off); recorded as issued with this recording per session precedent. Opening verification per §2/§3 may proceed; behavioural implementation remains gated by Gate WS5-A0, including the narrow persona-dispatch certified-surface Authority act, which this commission does NOT itself grant.

## 1. Purpose

The Authority commissions WS5-A to connect Chord-authored persona declarations to the existing Chorais persona execution machinery.

Primary acceptance objective

A Chord-authored persona SHALL execute through the canonical runtime with its authored identity, supported cognition configuration and governance intact, producing an attributable result consumable through the accepted WS-3 output model.

The implementation SHALL achieve R4 runtime realisation before any R5 end-user claim.

## 2. Implementation authority

Upon formal issue, Zed MAY undertake:

- Opening verification.
- Persona-carriage design.
- Scope and surface classification.
- Certified-surface decision preparation.
- D-REQ-1 currency verification.
- Regression-baseline establishment.
- Additive acceptance-test preparation.

Behavioural implementation remains gated by §3.

No excluded certified surface may be modified before the required Authority determination.

## 3. Gate WS5-A0: Mandatory opening verification

Before behavioural modification, Zed SHALL:

- Verify the current repository HEAD and working-tree state.
- Confirm CHORAIS-MVP-ER-01 remains OPEN.
- Verify WS-1/3/4 accepted baselines.
- Reconcile all thirteen standing pauses.
- Demonstrate disjointness from cluster cognition under pauses #1/#2.
- Identify exact certified surfaces requiring modification.
- Obtain the narrow persona-dispatch certified-surface Authority act.
- Verify the current XM8 manifest and protected-file digests.
- Verify D-REQ-1 status.
- Establish the supported cognition-authoring vocabulary.
- Verify grammar and parser invariance.
- Establish the current regression and persona-test baselines.
- Confirm existing Fugue evidence locations.

Required opening record

WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01.md

Gate WS5-A0: PASS required before behavioural implementation.

If any required Authority decision remains unresolved, Zed SHALL stop the affected implementation activity.

## 4. Certified-Surface Boundary

The Authority recognises that persona dispatch touches surfaces excluded by the earlier CS-B determination.

Zed SHALL prepare a narrowly scoped certified-surface request identifying:

- Exact files and functions.
- Original exclusion.
- Proposed permitted modification.
- Governance implications.
- Required tests.
- Frozen API implications.
- Rollback requirements.

The separate act SHALL authorise only the minimum persona-dispatch bridge.

This commission does not lift pause #6 or independently authorise excluded-surface modification.

## 5. Authored Persona Carriage

Zed SHALL preserve the authored persona through the existing Chord-to-runtime pathway.

Required behaviour

- Preserve persona name.
- Preserve authored version.
- Preserve identity attributes.
- Preserve supported cognition configuration.
- Preserve relevant provider binding.
- Preserve governance metadata.
- Preserve source attribution.

The implementation SHALL not replace authored identity with a synthetic default persona.

Acceptance

- PA-01: Authored persona reaches runtime dispatch.
- PA-02: Name and version remain unchanged.
- PA-03: Supported cognition fields survive lowering.
- PA-04: Unsupported fields fail explicitly.

## 6. Cognition Configuration Contract

Before implementing cognition carriage, Zed SHALL inventory the accepted Chord authoring vocabulary.

The contract SHALL distinguish:

- Existing authored fields.
- Existing runtime-consumed fields.
- Fields requiring mapping.
- Unsupported fields.
- Provider-specific settings.

No unsupported provider or model key may be treated as authorable merely because the runtime accepts a similarly named configuration value.

Mandatory design choice

Where existing syntax cannot express a required value, Zed SHALL:

- Record the missing authoring capability.
- Determine whether an existing permitted representation suffices.
- Propose the smallest language extension if necessary.
- Return for Authority adjudication.

No grammar or parser change is authorised.

## 7. Canonical Persona Dispatch

The implementation SHALL reuse the existing PersonaExecutor.

Zed SHALL establish:

Chord source → PersonaIR → effective representation → executable plan → persona stage-kind dispatch → PersonaExecutor → runtime result.

The bridge SHALL:

- Use the canonical runtime.
- Preserve existing stage identity.
- Avoid inline cognition reimplementation.
- Avoid registry-mediated reconstruction.
- Preserve governance admission.
- Return the actual persona result.

Acceptance

- PA-05: Persona stage executes.
- PA-06: Existing PersonaExecutor invoked.
- PA-07: No competing execution engine introduced.
- PA-08: Unsupported persona situations remain fail-closed.

## 8. Provider Governance

The accepted initial conformance posture is:

MOCK/INJECTABLE PROVIDER FIRST.

Zed SHALL:

- Use deterministic mock-provider behaviour for acceptance.
- Preserve existing provider admission.
- Preserve authored provider selection where supported.
- Keep real transport default OFF.
- Preserve DP-7 restrictions.
- Avoid requiring external credentials.

No live-provider demonstration is mandatory for WS5-A acceptance.

Acceptance

- PA-09: Correct mock provider selected.
- PA-10: Unauthorised provider use refused.
- PA-11: Real transport remains disabled by default.

## 9. Persona Governance

Governance SHALL be evaluated before persona execution.

The existing admission mechanism remains authoritative.

Negative acceptance

A refused persona SHALL:

- Produce the accepted refusal classification.
- Prevent provider invocation.
- Preserve authored identity.
- Produce attributable evidence.
- Prevent successful result publication.

Acceptance

- PA-12: Admission succeeds when authorised.
- PA-13: Refusal X9.E002 is preserved.
- PA-14: Refused execution cannot publish a successful output.

## 10. WS-3 Binding and Output Integration

Persona results SHALL use the existing WS-3 binding model.

Required behaviour:

- Stage-qualified result storage.
- Correct value type.
- Downstream reference resolution.
- Declared composition output.
- CLI OUTPUTS presentation.
- Provenance correlation.

No persona-specific binding namespace is authorised.

Acceptance

- PA-15: Persona result available through stages.
- PA-16: Downstream tool consumes the result.
- PA-17: Declared composition output displays the result.

## 11. Provenance and Replay

The Executor SHALL preserve:

- Authored persona identity.
- Persona version.
- Source declaration.
- Executing stage.
- Provider selection.
- Governance decision.
- Produced result.
- Replay attribution.

Acceptance

- PA-18: Provenance names the authored persona.
- PA-19: Determinism ceilings remain enforced.
- PA-20: Replay reproduces accepted decisions and results within the existing contract.

## 12. Parallel Persona Boundary

WS5-A SHALL NOT implement Level-S parallel persona execution.

Parallel persona rows outside the accepted scope SHALL continue to fail explicitly.

The Executor SHALL preserve:

- No silent participant omission.
- No synthetic success.
- No ungoverned execution.
- No alteration to WS-4 join strategies.

Acceptance

- PA-21: Unsupported parallel persona rows fail loudly.
- PA-22: WS-4 coordination regression remains green.

WS5-B receives the parallel-persona implementation obligation.

## 13. End-to-End Acceptance Matrix

The Executor SHALL implement the following tests.

| ID | Scenario | Required outcome |
| --- | --- | --- |
| T1 | Chord-authored persona execution | Actual PersonaExecutor dispatch and CLI output |
| T2 | Identity carriage | Authored name/version preserved |
| T3 | Cognition carriage | Supported authored fields consumed |
| T4 | Provider selection | Correct mock provider |
| T5 | Governance refusal | X9.E002, no provider execution |
| T6 | Unsupported persona situation | Loud failure |
| T7 | WS-3 binding | Persona output consumed downstream |
| T8 | Parallel persona row | Explicit refusal within WS5-A |
| T9 | HITL-3 sentinel | Green |
| T10 | XM8 | Controlled drift followed by authorised re-freeze |
| T11 | Replay | Existing contract preserved |
| T12 | Regression | No new unexplained failures |
| T13 | Grammar invariance | No unauthorised grammar/parser changes |

Evidence requirement

T1, T4, T5 and T7 SHALL include actual canonical Chord execution.

Component-only tests are insufficient.

## 14. Fixture Corpus

Zed SHALL create additive .chord fixtures demonstrating:

- Successful single-persona execution.
- Authored identity/version.
- Supported cognition configuration.
- Mock-provider selection.
- Governance refusal.
- Persona result binding.
- Downstream result consumption.
- Unsupported parallel persona refusal.

Fixtures SHALL use accepted syntax.

No existing fixture may be weakened or rewritten merely to make tests pass.

## 15. Regression and XM8 Preservation

The Executor SHALL:

- Verify the accepted XM8 manifest baseline.
- Identify every pinned implementation surface.
- Record pre-change digests.
- Establish an attributable WS5-A drift ledger where authorised.
- Run XM8 lockdown at implementation gates.
- Reconcile every discrepancy.
- Prepare a separate re-freeze request.
- Execute re-freeze only under a specific Authority act.

The previous WS-3 re-freeze remains the accepted baseline.

No automatic re-pin is authorised.

D-REQ-1

Zed SHALL verify the current D-REQ-1 status against the accepted manifest and preservation history.

If the concern is already satisfied, return a currency-correction recommendation.

If it remains open, preserve its precise outstanding obligation.

## 16. Documentation Designators

At acceptance, Zed SHALL update the additive documentation matrices:

- docs/examples-matrix.md
- docs/walkthrough-matrix.md
- docs/tutorials-matrix.md

Required topics:

- First executable persona.
- Persona identity and cognition.
- Provider selection.
- Governance refusal.
- Persona result binding.
- Persona troubleshooting.

Existing DOC-WT-006 and DOC-TUT-009 remain EVIDENCE-PENDING until supported by accepted evidence.

No full tutorial generation is authorised.

## 17. Recording and Preservation

WS5-A SHALL use the FM-M8 lifecycle.

Session log

.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md

Working State

.fugue/state/CHORAIS-MVP-ER/active-tranche.md

Test evidence

tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/

Authority instruments

.fugue/history/CHORAIS-MVP-ER/programme-history/

Every substantial evidence artefact SHALL be cited by path and stable locator.

No default .fugue/work/ population is authorised.

## 18. Required Deliverables

- A-D1: Opening Baseline and Authority Reconciliation.
- A-D2: Certified-Surface Request and Disposition Record.
- A-D3: PersonaIR and Identity Carriage Report.
- A-D4: Cognition Authoring and Runtime Consumption Matrix.
- A-D5: Persona Dispatch Implementation Report.
- A-D6: Provider Governance and Refusal Evidence.
- A-D7: WS-3 Binding and Output Evidence.
- A-D8: Provenance and Replay Report.
- A-D9: T1..T13 and PA-01..PA-22 Acceptance Matrix.
- A-D10: Chord Fixtures and Sanity Report.
- A-D11: Regression and XM8 Preservation Report.
- A-D12: R-17/C-7b and Residual Concern Update.
- A-D13: Documentation Designator Updates.
- A-D14: Authority Completion Recommendation.

## 19. Mandatory Acceptance Gates

| Gate | Requirement |
| --- | --- |
| WS5-A0 | Opening authority and baseline verified |
| WS5-A1 | Authored persona and identity carriage |
| WS5-A2 | Cognition configuration |
| WS5-A3 | Canonical PersonaExecutor dispatch |
| WS5-A4 | Provider governance |
| WS5-A5 | Refusal integrity |
| WS5-A6 | WS-3 output binding |
| WS5-A7 | Provenance and replay |
| WS5-A8 | Unsupported parallel persona fail-closed |
| WS5-A9 | Chord fixtures and sanity |
| WS5-A10 | Regression and XM8 |
| WS5-A11 | Documentation and future-concern recording |

All gates are mandatory.

## 20. Stop Conditions

Zed SHALL stop and return to the Authority if:

- A certified-surface modification lacks explicit approval.
- A grammar or parser change becomes necessary.
- A second persona execution engine is required.
- A new binding resolver becomes necessary.
- Cluster cognition or consensus becomes implicated.
- Governance admission cannot be preserved.
- Authored identity cannot survive dispatch.
- Provider selection requires unauthorised transport changes.
- A restricted value or refused persona produces successful output.
- An unsupported parallel persona row executes silently.
- Unexplained XM8 drift appears.
- D-REQ-1 cannot be reconciled.
- A standing pause prohibits the work.
- An unapproved working-state location is required.

## 21. Completion Determination

Zed SHALL recommend one of:

- PASS
- PASS WITH RESIDUAL CONCERNS
- RETURN FOR CORRECTION
- BLOCKED

The report SHALL distinguish:

- R4 runtime realisation.
- Any R5 end-user evidence.
- Certified-surface compliance.
- Authored identity and cognition fidelity.
- Governance and refusal.
- WS-3 output integration.
- Regression and preservation.
- R-17 remaining obligations.
- WS5-B readiness.

Zed SHALL NOT self-certify WS5-A closure.

## 22. Final Authority Direction

The Authority commissions bounded WS5-A realisation, subject to its mandatory opening gates.

The intended outcome is:

- ONE CHORD-AUTHORED PERSONA EXECUTES THROUGH THE CANONICAL RUNTIME.
- AUTHORED IDENTITY AND CONFIGURATION ARE PRESERVED.
- EXISTING PERSONAEXECUTOR IS REUSED.
- GOVERNANCE AND PROVIDER ADMISSION REMAIN BINDING.
- PERSONA RESULTS USE WS-3 BINDINGS AND OUTPUT.
- CLUSTER COGNITION REMAINS EXCLUDED.
- PARALLEL PERSONA EXECUTION REMAINS WS5-B.
- XM8 RE-FREEZE REQUIRES SEPARATE AUTHORITY.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
Classification: BOUNDED IMPLEMENTATION, OPENING-GATED
WS5-A: COMMISSIONED UPON ISSUE
WS5-B: NOT OPENED
WS-6: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Commission.
