# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 53c85b47, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01
Normative Error-Disposition Hierarchy, Terminal Failure Semantics, Existing Chord Compatibility and Future DX/RC Exception Handling

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M4
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01
Classification: Binding normative specification and additive implementation-scope clarification
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
W7-M2 Canonical Error Taxonomy.
W7-M3 Error Propagation, Termination and Non-Fabrication.
W7-M4 ON_ERROR Transition Reconciliation.
W7-M6 Error-Termination Replay.
LE-M0 Error-Handling Scope, Recovery and Termination Assessment.
LE-M0 Acceptance and Model A′ Ratification.
LE-M4 Authored ERROR-Stage Implementation Commission.
Applicable FM-M7, FM-M9, XM8, M7, FCQR and standing-pause instruments.
1. Normative Purpose

The Authority establishes the long-term relationship between:

Local structured exception handling.
Stage-level on_error transitions.
Governed ERROR-stage execution.
Terminal failure.
Recovery, restart and recorded replay.

The central determination is:

on_error SHALL remain Chord's final governed error-disposition boundary for eligible unresolved execution errors before terminal failure.

Future try/catch/finally semantics SHALL provide finer-grained lexical error handling.

They SHALL NOT replace, deprecate, redefine or require migration of existing on_error constructs.

This contract applies to LE-M4 and to any future DX or RC implementation of structured exception handling.

2. Normative Terminology

The following terms SHALL have distinct meanings.

Term	Normative meaning
Error raised	An operation produces a canonical execution error
Error handled	An authorised mechanism resolves or dispositions an eligible error
Error propagated	An unresolved error moves to an enclosing handling boundary
Local handler	A future lexical catch mechanism
Stage error transition	Existing authored on_error transition
ERROR stage	Governed execution destination selected by an eligible error transition
Terminal failure	Execution reaches an authoritative failed terminal outcome
Finalisation	Authorised activity performed when leaving a scope or execution
Recorded replay	Reconstruction of historical execution evidence without reinvocation
Restart	A separately authorised new or resumed execution
Recovery	Separately authorised corrective execution following failure

Handling, finalisation, termination, replay, restart and recovery SHALL NOT be treated as interchangeable operations.

3. Normative Error-Disposition Hierarchy

For eligible execution errors, the intended future hierarchy SHALL be:

Governance and security precedence.
Nearest eligible lexical catch, where implemented.
Eligible enclosing lexical handlers, where implemented.
Existing stage-level on_error transition.
Terminal failure.
EH-N01: Governance precedence

Governance refusal SHALL remain authoritative.

An authored handler SHALL NOT convert a prohibited operation into an authorised one.

Critical policy failures that the accepted taxonomy classifies as non-interceptable SHALL remain terminal according to their governing contracts.

EH-N02: Local handling

Future lexical handlers MAY resolve eligible errors within their declared scope.

A successfully handled error SHALL not automatically trigger stage-level on_error.

EH-N03: Propagation

An error not resolved by an eligible local handler SHALL propagate towards the stage boundary.

EH-N04: Stage-level disposition

At the stage boundary, the existing on_error transition SHALL remain available to eligible unresolved errors.

EH-N05: Terminal failure

If no eligible handling or transition remains, execution SHALL terminate with an attributable failed outcome.

No silent success conversion is permitted.

4. on_error: Final Governed Disposition Boundary

The Authority adopts the following normative description:

on_error is Chord's final governed opportunity to disposition an eligible unresolved execution error before terminal failure.

This is the formal meaning of the previously discussed "before you panic" model.

Permitted responsibilities

An authorised ERROR stage MAY, within its accepted contract:

Inspect permitted error metadata.
Record diagnostic evidence.
Preserve the original error identity.
Produce an authorised fallback result.
Select an existing permitted continuation.
Terminate gracefully.
Preserve journal and replay evidence.
Prohibited implications

on_error SHALL NOT automatically:

Retry an invocation.
Restart execution.
Restore a snapshot.
Resume suspended work.
Substitute a provider.
Bypass governance.
Rewrite historical error evidence.
Convert a failure into success without an explicit authorised disposition.
Existing implementation boundary

The current ON_ERROR mechanism remains a stage transition.

LE-M4 Model A′ SHALL make the existing runtime ERROR-stage destination author-reachable.

No new general-purpose exception engine is authorised by this addendum.

5. Terminal Failure Semantics
5.1 Terminal failure definition

A terminal failure occurs when execution has reached a final failed outcome under the accepted runtime contract.

Terminal failure SHALL mean:

No further ordinary execution stages remain scheduled.
The final outcome is FAILED or its accepted runtime equivalent.
The originating canonical error identity is preserved.
Original diagnostic identity is preserved where available.
Termination reason is recorded.
Applicable governance evidence is preserved.
Required error and termination evidence is recorded.
No implicit retry or restart is scheduled.
The execution cannot silently resume as the same active run.
Historical evidence remains available under its accepted retention contract.
Essential distinction

Terminal failure is a completed execution lifecycle with an unsuccessful outcome.

It is not inherently a suspended execution.

It is not inherently recoverable.

It does not automatically establish restart eligibility.

5.2 Failed but complete

The Authority recognises:

COMPLETED_FAILED

as a normative conceptual classification.

It SHALL describe an execution that:

Has terminated.
Has a failed outcome.
Has preserved its required evidence.
Has no active continuation.
Has no implicit recovery or restart pending.

This designation SHALL NOT require introducing a new runtime enum or lifecycle state where the existing accepted termination representation is sufficient.

Required implementation mapping

LE-M4 SHALL map this conceptual classification onto the existing:

Runtime result status.
Error-termination record.
Journal evidence.
CLI outcome.
Recorded-replay contract.

No new state machine is authorised solely to represent COMPLETED_FAILED.

6. Terminal Failure Versus Other Outcomes
Outcome	Execution complete?	Failed outcome?	Automatic restart?
Successful terminal completion	Yes	No	No
Handled and continued	No, until later termination	Not necessarily	No
Handled and terminated as failed	Yes	Yes	No
Unhandled terminal failure	Yes	Yes	No
Suspended for recovery	Not terminal	Depends on future contract	Not authorised
Recorded replay of failed execution	Reconstructs historical outcome	Preserved	No
Normative rule

A completed failed execution SHALL NOT be retroactively reclassified as successful merely because an ERROR stage executed successfully.

Successful error handling and successful business execution are different facts.

7. Error Identity and Evidence Preservation

Terminal failure evidence SHALL preserve, where applicable:

Execution identity.
Scena identity.
Stage identity.
Invocation identity.
Canonical error code.
Original diagnostic code.
Origin subsystem.
Severity.
Causal-chain references.
Handler or transition selection.
Governance disposition.
Termination kind.
Termination reason.
Journal record identity.
Integrity digest.

Unavailable evidence SHALL be classified explicitly.

No identity or causal reference may be fabricated to satisfy the record contract.

Journal finalisation qualification

The existing journal's actual lifecycle and retention behaviour SHALL be preserved.

This addendum does not imply that a new persistent checkpoint or recovery snapshot is created at terminal failure.

8. Future try/catch/finally Compatibility
8.1 Architectural reservation

The Authority reserves structured exception handling for a future separately commissioned DX or RC programme.

The future programme SHALL determine:

Exact lexical syntax.
Handler matching.
Nested propagation.
finally execution rules.
Diagnostic visibility.
Journal and replay carriage.
Security restrictions.
Interaction with existing stage transitions.

No DX or RC implementation is opened by this addendum.

8.2 Relationship to on_error

Future try/catch/finally SHALL be treated as a finer-grained error-handling protocol.

Its purpose is to provide local handling within authored execution scopes.

It SHALL NOT replace the stage-level error-disposition model.

Binding compatibility rule

Every currently valid Chord file using on_error SHALL remain valid and retain its accepted execution semantics when try/catch/finally is introduced.

This includes:

Existing grammar acceptance.
Existing transition identity.
Existing authored-order precedence.
Existing ERROR-stage routing.
Existing governance refusal behaviour.
Existing termination semantics.
Existing journal and replay evidence.

No migration to try/catch/finally SHALL be required.

9. No-Local-Handler Equivalence

A future Chord document that contains no lexical try/catch/finally constructs SHALL execute its existing on_error transitions exactly as before.

Required future conformance

For an unchanged authored Chord:

Before structured exception handling:

Error → on_error → ERROR stage or terminal failure

After structured exception handling:

Error → on_error → ERROR stage or terminal failure

The introduction of lexical handlers SHALL NOT alter this path.

Compatibility acceptance

A future DX/RC commission SHALL demonstrate:

Same selected transition.
Same canonical error identity.
Same termination disposition.
Same governance admission/refusal.
Equivalent journal/replay semantics.
No new provider/tool invocation.
No additional required authoring.

No-local-handler equivalence is mandatory.

10. Local Handler Coexistence

Where future lexical handlers are present, the intended behaviour SHALL be:

A. Eligible error handled locally

The local handler resolves the error.

The stage-level on_error transition is not selected solely because that resolved error occurred.

B. Error remains unresolved

The error propagates to the stage boundary.

Existing on_error transition selection applies.

C. Local handler fails

The new handler error is recorded with its causal relationship to the original error.

Unresolved failure propagates to the next eligible boundary.

D. Governance refusal

The refusal remains governed by the existing non-interceptable policy.

No local handler or stage transition may authorise the prohibited operation.

E. Finalisation failure

A future finally failure SHALL NOT silently erase the original error or governance disposition.

The exact precedence and dual-error evidence contract remain for future DX/RC design.

11. finally Is Not Automatic Recovery

The Authority establishes:

finally SHALL be understood as governed lexical finalisation, not automatic execution recovery.

A future finalisation block MAY support:

Recording diagnostic evidence.
Releasing authorised resources.
Completing permitted cleanup.
Preserving error context.
Recording finalisation outcomes.

It SHALL NOT inherently grant:

Retry.
Restart.
Snapshot restoration.
Compensation.
Provider substitution.
Governance override.

Any side-effecting finalisation remains subject to ordinary governance admission.

No universal guarantee of execution after process failure or crash may be assumed.

12. Replay, Restart and Recovery
Recorded replay

Recorded replay SHALL reconstruct the accepted historical outcome.

For a terminally failed execution, replay SHALL preserve:

Failed outcome.
Error identity.
Transition/handler disposition.
Termination evidence.
Governance evidence.

It SHALL NOT reinvoke providers or tools.

Restart

Restart requires a separate accepted execution contract.

Terminal failure SHALL NOT automatically create a restartable checkpoint.

Recovery

Recovery requires separately authorised corrective behaviour.

A failed-but-complete run SHALL NOT be silently reopened.

Retry

Retry remains subject to existing explicit retry policy.

This addendum does not authorise additional retry behaviour.

13. LE-M4 Normative Acceptance Gates

The following gates are added to the LE-M4 acceptance contract.

LE-M4-NORM01..NORM16
Gate	Required result
NORM01	on_error final-disposition role documented
NORM02	Existing stage-transition semantics preserved
NORM03	Governance refusal remains non-interceptable
NORM04	Existing ERROR-stage execution reused
NORM05	Handled-and-continued outcome correctly classified
NORM06	Handled-and-terminated outcome correctly classified
NORM07	Unhandled terminal failure correctly classified
NORM08	Failed-but-complete mapping evidenced
NORM09	Successful ERROR-stage execution does not silently imply successful overall execution
NORM10	Canonical and original error identities preserved
NORM11	Termination and governance evidence preserved
NORM12	No implicit restart, recovery or snapshot
NORM13	Recorded replay preserves failed outcome
NORM14	Existing on_error Chord files remain executable without rewriting
NORM15	Future local-handler coexistence contract recorded
NORM16	DX/RC structured-exception successor reservation recorded

16/16 PASS required.

These gates are additive to the existing LE-M4 acceptance criteria.

14. Mandatory Conformance Fixtures
LE-M4-NF01..NF12
Fixture	Required demonstration
NF01	Existing on_error source parses unchanged
NF02	Existing on_error transition selection unchanged
NF03	Authored ERROR stage handles eligible failure
NF04	Governance refusal bypass rejected
NF05	Handled-and-continued path
NF06	Handled-and-terminated failed path
NF07	Unhandled terminal failure
NF08	Failed-but-complete CLI outcome
NF09	Original error identity preserved after handling
NF10	Journal/replay preserves terminal failure
NF11	No implicit restart/recovery
NF12	No-local-handler compatibility evidence recorded for future DX/RC
Fixture classification
NF01..NF11 require executable evidence where the current accepted runtime supports the behaviour.
NF12 may be satisfied by a deterministic compatibility contract and baseline fixture inventory because future try/catch/finally is not implemented.

12/12 evidenced results required.

15. Future DX/RC Acceptance Obligations

Any future structured exception-handling commission SHALL include:

No-local-handler equivalence.
Existing on_error grammar compatibility.
Existing stage-transition precedence.
Local-handler matching and propagation.
Governance refusal precedence.
Nested-handler determinism.
finally outcome preservation.
Original-error causal evidence.
Terminal failure compatibility.
Recorded replay integrity.
No implicit recovery/restart.
FM-M9 production conformance.

These obligations are reserved, not implemented by LE-M4.

16. Scope Restrictions

This addendum SHALL NOT authorise:

try/catch/finally implementation.
Block-scoped handlers.
Nested lexical handlers.
New runtime lifecycle states.
Automatic freeze-on-error.
Automatic restart.
Snapshot/checkpoint machinery.
Recovery orchestration.
New retry behaviour.
Compensation.
Governance weakening.
Historical error-evidence rewriting.
XM8 re-freeze.
M7 re-pin.
FCQR mutation.
Standing-pause exceptions.
Remote push.
17. Recording Direction

Zed SHALL:

Record this addendum verbatim.
Incorporate NORM01..NORM16 into LE-M4 acceptance.
Incorporate NF01..NF12 into LE-M4 fixture evidence.
Preserve existing on_error source compatibility.
Verify terminal failure semantics.
Record the future DX/RC structured-exception reservation.
Preserve Pause #12.
Produce the additional acceptance evidence.
Return the combined LE-M4 milestone package.
STOP before LE-M5.
18. Final Authority Determinations

D-1: on_error is designated Chord's final governed error-disposition boundary for eligible unresolved errors.

D-2: Existing on_error transition semantics remain binding.

D-3: Terminal failure is a completed failed execution, not an automatically suspended or recoverable execution.

D-4: COMPLETED_FAILED is a conceptual classification, not a mandatory new runtime state.

D-5: Successful ERROR-stage handling SHALL NOT silently convert overall failure into success.

D-6: Recorded replay SHALL preserve the terminal failed outcome without reinvocation.

D-7: No automatic restart, recovery or snapshot is authorised.

D-8: Future try/catch/finally SHALL be a finer-grained lexical error-handling protocol.

D-9: Future structured exception handling SHALL coexist with, not replace, on_error.

D-10: Existing valid on_error Chord files SHALL require no rewriting or migration.

D-11: No-local-handler equivalence is mandatory for future DX/RC implementation.

D-12: finally SHALL not imply recovery authority.

D-13: LE-M4-NORM01..NORM16 and LE-M4-NF01..NF12 are mandatory.

D-14: Future structured exception handling remains reserved for a separately commissioned DX or RC programme.

D-15: Pause #12 and all other standing restrictions remain binding.

D-16: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ADOPT NORMATIVE ON_ERROR TERMINAL-FAILURE AND FUTURE STRUCTURED-EXCEPTION COMPATIBILITY CONTRACT

LE-M4: NORMATIVE SCOPE EXTENDED
on_error: FINAL GOVERNED ERROR-DISPOSITION BOUNDARY
Terminal failure: FAILED BUT COMPLETE
try/catch/finally: FUTURE DX/RC, NOT IMPLEMENTED
Existing Chord compatibility: MANDATORY
Automatic recovery/restart: NOT AUTHORISED
Pause #12: BINDING
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Addendum.

---

Drafting rationale (recorded additively by the Executor; not part of the normative text)

This addendum establishes three durable contracts.

on_error remains the final governed error-disposition mechanism. It continues to serve existing Chord files unchanged.
Terminal failure is a legitimate completed outcome. Failure does not automatically freeze, suspend or restart execution.
try/catch/finally is a future finer-grained protocol. It complements stage-level error routing and must preserve existing Chord compatibility.

The result is an extensible error-handling architecture without forcing LE-M4 to implement structured exception handling or prematurely opening DX, RC or recovery work.
