# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ERROR-HANDLING-SCOPE-RECOVERY-AND-TERMINATION-ASSESSMENT-ADDENDUM-01
Block-Scoped Error Handling, Exception Classification, Call Traces, Graceful Termination and Restart/Replay Semantics

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Assessment milestone: LE-M0
Prospective implementation milestone: LE-M4
Classification: Additive, evidence-only architectural assessment
Status: DRAFT FOR AUTHORITY ISSUE

Parent: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-01

### Governing contracts

- WS-7 W7-M2 canonical error taxonomy.
- W7-M3 error propagation, termination and non-fabrication.
- W7-M4 ON_ERROR transition reconciliation.
- W7-M5 provider/model and source provenance.
- W7-M6 error-termination journalling and replay.
- W7-M7 final evidence-integrity acceptance.
- Existing EMR restart/replay contracts.
- WS6-D immutable lexical scope and conditional execution.
- FM-M9 production-surface conformance.
- Standing Pause #12 and applicable recovery restrictions.

## 1. Purpose

The Authority extends LE-M0 to determine the appropriate long-term Chord error-handling model.

The assessment SHALL establish:

- Whether on error should exist only at stage/Scena scope.
- Whether handlers should be block-scoped.
- Whether nested handlers are appropriate.
- Whether on error should evolve into try/catch/finally.
- How handlers distinguish error categories and identities.
- What call-trace information is available.
- Whether a handler may produce a graceful termination.
- Whether an error freezes execution for restart.
- Whether an execution may terminate as failed but complete.
- How handling, termination, recovery, restart and replay remain distinct.

No new error-handling or recovery behaviour is authorised by this addendum.

## 2. Fundamental Error-Handling Distinctions

Zed SHALL assess five separate operations.

| Operation | Meaning |
|---|---|
| Detection | An execution condition produces an error |
| Handling | An authorised handler examines or responds to the error |
| Termination | The execution reaches a terminal outcome |
| Recovery | Execution attempts to restore or continue useful work |
| Restart/replay | Execution is resumed or reconstructed under an accepted evidence contract |

These operations SHALL NOT be conflated.

In particular:

- An error does not inherently imply restart eligibility.
- Likewise, a handler catching an error does not automatically mean that the overall execution succeeded.

## 3. Handler Scope Assessment
EH-SCOPE01..SCOPE10

Zed SHALL compare the following models.

**Model A: Stage/Scena-level on error**

A handler applies to an existing stage or execution boundary.

Advantages:

- Reuses W7-M4 transition semantics.
- Minimises language expansion.
- Preserves existing error ownership.

Potential limitation:

- Insufficient granularity for complex nested language constructs.

**Model B: Block-scoped on error**

A handler applies to a lexical block, potentially including:

- Conditional branches.
- Iteration bodies.
- Nested expressions.
- Tool invocation groups.
- Published-binding operations.

The assessment SHALL determine whether block scope can be introduced without creating competing execution or routing semantics.

**Model C: try/catch/finally**

```
// Illustrative future syntax
try {
    // Governed operations
}
catch error.runtime.provider_unavailable {
    // Handle a specific error
}
catch error.runtime {
    // Handle a broader error category
}
finally {
    // Deterministic finalisation
}
```

This syntax is conceptual and not confirmed valid Chord.

Zed SHALL determine whether this model provides meaningful capabilities beyond existing ON_ERROR and block-scoped handlers.

### Mandatory comparison

Assess:

- Scope boundaries.
- Handler visibility.
- Nested-handler precedence.
- Error propagation.
- Interaction with stage transitions.
- Governance refusal.
- Journal evidence.
- Replay.
- Implementation complexity.
- MVP/ECOS-F necessity.

The preferred model SHALL be the smallest one that supports the accepted use cases without duplicating WS-7 routing.

## 4. Error Classification and Matching

The assessment SHALL use the existing WS-7 taxonomy as its starting point.

Zed SHALL determine whether handlers can match errors by:

- Exact canonical error code.
- Canonical error family.
- Error origin subsystem.
- Severity.
- Stage identity.
- Invocation identity.
- Tool/provider identity.
- Typed diagnostic attributes.
- Explicitly declared catch-all.
- Original diagnostic code.

### Mandatory precedence questions

- Does exact-code matching outrank family matching?
- Does the nearest lexical handler take precedence?
- Can a stage-level ON_ERROR override a block handler?
- Are multiple matching handlers permitted?
- What happens when no handler matches?
- Can a handler rethrow or propagate an error?
- Can governance errors be intercepted?

### Governance restriction

An authored handler SHALL NOT convert a governance refusal into authorised execution.

The assessment must distinguish observable refusal handling from permission to resume the refused operation.

## 5. Chord Error and Call-Trace Contract
EH-TRACE01..TRACE12

Zed SHALL inventory the call and execution trace currently available to Chord.

At minimum, inspect whether evidence includes:

- Execution ID.
- Scena identity.
- Stage identity.
- Invocation identity.
- Persona/member identity.
- Tool/provider identity.
- Canonical error code.
- Original diagnostic code.
- Causal-chain references.
- Transition-selection evidence.
- Journal record reference.
- Source location or authored construct reference.

### Required determination

For each field, classify:

- Available to runtime only.
- Recorded in journal.
- Available through production CLI.
- Available to authored Chord handlers.
- Available through replay.
- Unavailable.

Runtime evidence existing internally does not mean authored Chord can inspect it.

### Security

Any future handler-visible trace SHALL respect:

- Secret redaction.
- Provider payload restrictions.
- Governance evidence visibility.
- Tenant/security boundaries.
- Authorised diagnostic disclosure.

No unrestricted stack-trace exposure is authorised.

## 6. Graceful Termination and Recovery

The Authority requires Zed to distinguish three possible outcomes.

**Outcome A: Handled and continued**

An error is handled, and execution continues under an authorised continuation contract.

**Outcome B: Handled and terminated**

An error is handled for cleanup, reporting or finalisation, but the execution terminates.

The final result may remain FAILED.

**Outcome C: Unhandled and terminated**

The error propagates to the accepted termination boundary.

### Mandatory assessment

Zed SHALL determine whether a handler can:

- Emit a diagnostic result.
- Publish a partial output.
- Record an error disposition.
- Request termination.
- Continue to a permitted next stage.
- Propagate the original error.
- Execute cleanup.
- Record compensation intent.
- Request recovery.
- Request restart.

Each capability SHALL be classified separately.

Recording compensation or recovery intent does not authorise performing compensation or recovery.

## 7. Failed but Complete Execution

The Authority establishes a required analytical distinction:

An execution may be terminally complete even when its business or runtime outcome is FAILED.

Zed SHALL investigate whether existing contracts distinguish:

- Execution lifecycle completion.
- Business outcome.
- Error disposition.
- Journal finalisation.
- Restart eligibility.
- Recovery eligibility.

### Proposed conceptual states

| State | Meaning |
|---|---|
| COMPLETED_SUCCESS | Terminal execution with successful outcome |
| COMPLETED_FAILED | Terminal execution with failed outcome and finalised evidence |
| SUSPENDED_RECOVERABLE | Nonterminal execution explicitly eligible for recovery |
| SUSPENDED_BLOCKED | Nonterminal execution awaiting Authority or external resolution |
| ABORTED | Execution terminated without ordinary successful completion |

These are analytical labels only, not authorised additions to the runtime state machine.

### Required investigation

Determine:

- Which equivalent states exist today.
- Whether failed terminal runs are already representable.
- Whether journal finalisation is independent of success.
- Whether a failure automatically creates a restart checkpoint.
- Whether a restart requires explicit eligibility.
- Whether a completed failed run can be replayed for evidence.
- Whether replay differs from resuming execution.
- Whether recovery changes the original execution identity.
- Whether a new execution should be created for retry.
- Whether governance refusal can be terminally complete.

No automatic freeze-on-error rule is authorised.

## 8. Restart, Replay and Recovery Semantics

The assessment SHALL explicitly distinguish:

**Recorded replay** — reconstructs historical evidence without reinvoking providers or tools.

**Restart** — begins or resumes execution under a separately defined restart contract.

**Recovery** — performs authorised corrective actions after a failure.

**Retry** — attempts an operation again under an explicit retry policy.

These operations may share evidence but SHALL NOT be treated as equivalent.

### Mandatory safety properties

- No provider/tool reinvocation during recorded replay.
- No historical evidence rewriting.
- No fabricated continuation identity.
- No implicit retry.
- No implicit recovery.
- No governance bypass.
- No automatic promotion of failed runs to successful outcomes.
- No unapproved mutation of terminal records.

## 9. finally and Cleanup Semantics

Zed SHALL assess whether a future finally construct is necessary.

Questions include:

- Should it run after success?
- Should it run after handled failure?
- Should it run after unhandled failure?
- Should it run after governance refusal?
- Should it run after cancellation?
- Should it run after process termination?
- What happens if cleanup itself fails?
- Can cleanup invoke tools or providers?
- Can cleanup mutate external state?
- Can cleanup override the original outcome?

### Required design principle

A finalisation construct must not silently override the original error or governance disposition.

Any side-effecting cleanup must remain subject to ordinary governance admission.

No universal cleanup guarantee across process crashes may be assumed.

## 10. Required Analytical Fixtures
EH-F01..F20

| Fixture | Required assessment |
|---|---|
| F01 | Existing stage-level ON_ERROR semantics |
| F02 | Existing handler grammar |
| F03 | Existing block-scope capability |
| F04 | Nested handler feasibility |
| F05 | Exact-code error matching |
| F06 | Error-family matching |
| F07 | Handler precedence |
| F08 | Governance-refusal precedence |
| F09 | Error trace availability |
| F10 | Handler-visible diagnostic scope |
| F11 | Handled-and-continued outcome |
| F12 | Handled-and-terminated outcome |
| F13 | Unhandled terminal failure |
| F14 | Failed-but-complete representation |
| F15 | Restart eligibility after failure |
| F16 | Recorded replay of failed execution |
| F17 | Recovery versus replay distinction |
| F18 | finally cleanup feasibility |
| F19 | Cleanup failure precedence |
| F20 | Minimum LE-M4 implementation recommendation |

A fixture may PASS by demonstrating that a capability is absent or requires separate authority.

## 11. Additional LE-M0 Acceptance Gates
EH-AC01..AC16

| Gate | Required determination |
|---|---|
| AC01 | Existing ON_ERROR contract established |
| AC02 | Stage-only versus block-scoped handling compared |
| AC03 | try/catch/finally feasibility assessed |
| AC04 | Nested-handler precedence proposed |
| AC05 | Error matching and classification defined |
| AC06 | Governance refusal preserved |
| AC07 | Call-trace availability inventoried |
| AC08 | Handler-visible evidence boundary established |
| AC09 | Graceful termination semantics assessed |
| AC10 | Failed-but-complete outcome assessed |
| AC11 | Restart eligibility distinguished from failure |
| AC12 | Replay distinguished from restart/recovery |
| AC13 | finally cleanup semantics assessed |
| AC14 | Journal and evidence implications established |
| AC15 | Pause #12 and certified-surface implications identified |
| AC16 | Minimum LE-M4 implementation recommendation returned |

16/16 evidenced assessments required.

These gates are additive to LE-M0-AC01..AC24.

The combined LE-M0 assessment therefore requires:

- 24/24 parent gates
- 16/16 error-handling gates
- 20/20 parent analytical fixtures
- 20/20 error-handling analytical fixtures

No capability is deemed implemented merely because its assessment passes.

## 12. Required Deliverables

- EH-D01: Existing ON_ERROR Contract Inventory.
- EH-D02: Stage/Block/try-catch-finally Alternatives.
- EH-D03: Error Matching and Handler Precedence.
- EH-D04: Call-Trace and Diagnostic Visibility Matrix.
- EH-D05: Graceful Termination and Failed-Complete Contract.
- EH-D06: Restart, Recovery, Retry and Replay Separation.
- EH-D07: finally and Cleanup Feasibility.
- EH-D08: Governance and Security Preservation.
- EH-D09: Journal/EMR and Evidence Implications.
- EH-D10: Pause #12 and Certified-Surface Assessment.
- EH-D11: EH-F01..F20 Evidence.
- EH-D12: EH-AC01..AC16 Matrix.
- EH-D13: Minimum LE-M4 Implementation Recommendation.

The parent LE-M0 report SHALL incorporate these deliverables.

## 13. LE-M4 Milestone Checklist Amendment

The provisional LE-M4 checklist SHALL be extended to include:

- Stage-only versus block-scoped handling decided.
- try/catch/finally disposition recorded.
- Nested handler precedence established.
- Exact-code and family matching defined.
- Governance-refusal handling remains fail-closed.
- Handler-visible call trace bounded.
- Handled-and-continued semantics defined.
- Handled-and-terminated semantics defined.
- Failed-but-complete outcome supported or explicitly deferred.
- Restart eligibility is explicit.
- Recorded replay does not restart execution.
- Recovery and retry remain separately authorised.
- Cleanup/finalisation semantics defined.
- Cleanup failure cannot silently erase original failure.
- Journal evidence remains deterministic.
- Pause #12 disposition recorded.
- Production-conformance evidence completed.

The checklist is provisional until LE-M0 acceptance.

## 14. Scope Restrictions

This addendum authorises analysis only.

It SHALL NOT authorise:

- New on error syntax.
- try/catch/finally implementation.
- New runtime lifecycle states.
- Automatic freeze-on-error.
- Automatic restart.
- Retry or recovery behaviour.
- Side-effecting cleanup.
- New handler-visible secrets or privileged diagnostics.
- Error taxonomy mutation.
- Governance-refusal weakening.
- Journal schema mutation.
- Parser regeneration.
- XM8 re-freeze.
- M7 re-pin.
- FCQR mutation.
- Standing-pause exceptions.
- Remote push.

## 15. Recording Direction

Zed SHALL:

- Record this addendum verbatim.
- Integrate EH-AC01..AC16 into LE-M0.
- Execute EH-F01..F20 as evidence-only assessments.
- Produce EH-D01..D13.
- Update the provisional LE-M4 checklist.
- Identify the smallest viable handler model.
- Distinguish immediate MVP requirements from later language evolution.
- Preserve Pause #12.
- Return the combined LE-M0 evidence package.
- STOP before LE-M1 or LE-M4 implementation.

## 16. Final Authority Determinations

- D-1: LE-M0 error-handling architecture assessment is EXPANDED.
- D-2: Stage-only, block-scoped and try/catch/finally models SHALL be compared.
- D-3: Error matching, handler precedence and diagnostic visibility SHALL be established.
- D-4: Failed-but-complete execution SHALL be assessed as distinct from suspended/recoverable execution.
- D-5: Errors SHALL NOT be presumed to create automatic restart eligibility.
- D-6: Recorded replay, restart, retry and recovery SHALL remain distinct.
- D-7: Governance refusal and non-fabrication remain binding.
- D-8: finally cleanup semantics SHALL be assessed, not implemented.
- D-9: Pause #12 remains binding.
- D-10: LE-M4 implementation remains separately commissioned.
- D-11: No grammar, runtime, EMR, XM8, M7 or FCQR modification is authorised.
- D-12: No remote push is authorised.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE LE-M0 ERROR-HANDLING, BLOCK-SCOPE, FAILED-COMPLETE AND RESTART/REPLAY ARCHITECTURAL ASSESSMENT

- LE-M0: EXPANDED ANALYTICAL SCOPE
- LE-M4: IMPLEMENTATION NOT RELEASED
- Block-scoped handling: ASSESSMENT REQUIRED
- try/catch/finally: DESIGN ALTERNATIVE
- Failed-but-complete: MANDATORY ASSESSMENT
- Automatic freeze/restart: NOT AUTHORISED
- Pause #12: BINDING
- XM8: LOCKED
- Remote push: NOT AUTHORISED

End of Authority Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ERROR-HANDLING-SCOPE-RECOVERY-AND-TERMINATION-ASSESSMENT-ADDENDUM-01
