# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 6ca145a5, 2026-12-21. Drafted-for-authority text below transcribed without amendment; the Authority's §10 SHA-256 correction note (issued with the instrument) is appended verbatim at the end of the record as issued.

---

INSTRUMENT
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01
Authored ERROR-Stage Acceptance, Normative on_error Conformance, Terminal Failure and Preservation Reconciliation

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M4
Disposition: GREEN / ACCEPT
Status: DRAFT FOR AUTHORITY ISSUE

1. Authority Decision

The Authority ACCEPTS LE-M4 AS GREEN, with the certified-surface and FCQR qualifications recorded below.

The completed WSLE-M4-BOUNDED-ERROR-STAGE-AND-ON-ERROR-REALISATION-IMPLEMENTATION-REPORT-01.md establishes that authored stage <Name>: error declarations now reach the existing runtime ERROR-stage executor, while preserving the established ON_ERROR transition contract.

LE-M4 is accepted as implementation-complete within Model A′.

This acceptance does not automatically release LE-M5.

2. Acceptance Evidence
Population	Accepted result
ENTRY01..ENTRY16	16/16 PASS
AC01..AC26	26/26 PASS
GOLD01..GOLD16	16/16 PASS
DARK01..DARK20	20/20 PASS
INT01..INT18	18/18 PASS
EH01..EH12	12/12 PASS
NORM01..NORM16	16/16 PASS
NF01..NF12	12/12 PASS
New fixture module	94 passed
Targeted regression	984 passed, 147 subtests
Full-unit regression	11,869 passed / 3 attributed failures / 12 skipped
Full-unit subtests	400 passed, 0 errors
Unexplained XM8 drift	Zero

The Authority accepts the single post-regeneration full-unit sweep as satisfying the commissioned regression requirement.

The three failures remain the previously accepted M7/DS18 preservation qualifications.

3. Accepted Model A′ Implementation

The Authority accepts the narrow implementation:

Explicit : error stage anchoring.
Existing ON_ERROR transition parsing and routing.
Existing ERROR-stage executor reuse.
Existing error.* diagnostic binding.
Canonical error taxonomy preservation.
Original diagnostic identity preservation.
Governance refusal precedence.
Handled-and-continued disposition.
Handled-and-terminated disposition.
Failed-but-complete execution.
Journal and recorded-replay integrity.
No automatic recovery, restart or retry.
Body restrictions

Authored ERROR-stage bodies remain restricted to the accepted configuration, transition and immutable let forms.

Invocation rows, conditionals, for each and with remain rejected inside ERROR-stage bodies.

The accepted typed rejection is:

scena.stage.error_stage_body_disallowed

No general exception-handling execution body is authorised.

4. Normative on_error Contract

The Authority accepts the LE-M4 normative addendum.

Binding meaning

on_error is Chord's final governed error-disposition boundary for eligible unresolved execution errors.

The accepted hierarchy remains:

Governance/security precedence.
Future eligible local handlers, if separately implemented.
Stage-level on_error.
Terminal failure.
Terminal failure

The Authority accepts COMPLETED_FAILED as a conceptual classification mapped onto existing runtime and evidence contracts.

A failed execution may be terminally complete without being suspended or restartable.

Compatibility

Existing valid on_error Chord files SHALL remain executable without rewriting.

Future try/catch/finally remains a finer-grained lexical error-handling protocol reserved for DX/RC.

It SHALL complement, not replace, on_error.

5. Certified-Surface Addendum

The Authority acknowledges the additional modification to:

chorais/scena/validation/passes/stage_validation.py

The change adds "error" to _ALLOWED_STAGE_CATEGORIES.

Determination

ACCEPT AS A NARROW CERTIFIED-SURFACE ADDENDUM.

The acceptance is limited to the exact recorded modification.

No general permission to modify unlisted surfaces is established.

The existing unsupported-stage and unsupported-construct loudness contracts remain binding.

6. Parser Regeneration

The Authority accepts:

Three-source grammar reconciliation.
ANTLR 4.13.2 regeneration.
No manual generated-file edits.
Parser-pin graduations.
Reserved-word progression 117 → 118.
Preservation of existing on_error syntax.
No locked grammar-epoch exception.
No EffectiveIR fingerprint graduation.

The regenerated parser digest is recorded as:

8602cb31…

No historical behavioural golden rewrite is authorised or implied.

7. Recovery and Pause #12

The Authority accepts the closed recovery-strategy vocabulary.

Unsupported strategies now fail explicitly with:

runtime.stage.recovery_strategy_unsupported

This prevents unrecognised strategy values from silently becoming handler-eligible.

Binding restrictions
No snapshotting.
No checkpoint/resume.
No automatic restart.
No recovery orchestration.
No new retry behaviour.
No compensation.
No new runtime lifecycle state.

Pause #12 remains binding and unmodified.

8. FM-M9 Production Conformance

The Authority accepts the production CLI evidence.

INT18 demonstrates an authored three-stage Chord using:

A tool stage.
An on_error transition.
An authored ERROR stage.
Existing error.* binding.
Failed-but-complete termination.

The execution used the ordinary production bootstrap pathway and real SP-A probe wheel in an isolated child process.

LE-M4 is accepted as production-conformant within Model A′.

This does not establish support for block-scoped handlers or try/catch/finally.

9. FCQR R-31 Disposition

The implementation registered:

R-31: Branch-body goto/when/on_error exclusion.

Reported status:

OPEN / DEFERRED, catalogue-only.

Authority determination

The Authority ACCEPTS THE REGISTRATION OF R-31 AS A DEFERRED LANGUAGE CONCERN.

This does not authorise implementation.

The concern SHALL retain:

Its exact originating language restriction.
Its accepted fail-closed behaviour.
Its successor ownership.
Its future Authority adjudication requirement.
Important distinction

R-31 is a new catalogue entry.

It does not change the accepted statuses of R-17, R-27, R-28, R-29 or R-30.

10. XM8 and Preservation

XM8 SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The accepted drift ledger advances:

31 → 32 attributed members, zero unexplained.

The newly attributed member is:

chorais/scena/validation/passes/stage_validation.py

M7 pins remain unchanged.

All thirteen standing pauses remain binding.

No XM8 re-freeze or M7 re-pin is authorised.

11. LE-M5 Progression

The next scheduled milestone is:

LE-M5: Final Language Integration, Production Conformance and Closure Readiness.

The LE-M5 commission SHALL require:

LE-M1 through LE-M4 cross-contract reconciliation.
WS6-D D2 language compatibility.
WS-7 governance, error and replay preservation.
Production CLI conformance.
Sutarti delegated execution compatibility.
FM-M9 production-surface reconciliation.
Documentation-matrix status reconciliation.
Explicit R-31 successor disposition.
Complete unit-suite regression.
XM8/M7/parser drift attribution.
Final WS-LE preservation readiness.
Important restriction

LE-M5 remains NOT RELEASED.

A separate commission must establish the acceptance gates and certified-surface boundaries.

The reserved pre-closure preservation commission remains mandatory.

12. Recording Direction

Zed SHALL:

Record this acceptance instrument verbatim.
Mark LE-M4 ACCEPTED GREEN.
Preserve the LE-M4 implementation evidence.
Record the certified-surface addendum.
Record parser-pin graduations.
Record R-31 as OPEN/DEFERRED.
Update the XM8 drift ledger additively.
Append the session log.
Update the active tranche.
Return acceptance-recording evidence.
STOP before LE-M5 implementation.

No remote push is authorised.

13. Final Authority Determinations

D-1: LE-M4 is ACCEPTED GREEN.

D-2: All commissioned acceptance populations are accepted.

D-3: Model A′ authored ERROR-stage reachability is accepted.

D-4: The normative on_error and terminal-failure contract is accepted.

D-5: The certified-surface addendum is accepted.

D-6: Strict parser regeneration and fixture graduations are accepted.

D-7: FM-M9 production conformance is accepted.

D-8: Pause #12 remains binding.

D-9: R-31 registration is ACCEPTED AS OPEN/DEFERRED.

D-10: Future try/catch/finally remains reserved for DX/RC.

D-11: LE-M5 requires separate commissioning.

D-12: Final WS-LE preservation remains mandatory.

D-13: XM8, M7, FCQR and all thirteen standing pauses remain binding.

D-14: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M4 MODEL A′ ERROR-STAGE REALISATION AND NORMATIVE TERMINAL-FAILURE CONTRACT

LE-M4: GREEN / ACCEPTED
on_error: FINAL GOVERNED DISPOSITION BOUNDARY
Terminal failure: FAILED BUT COMPLETE
R-31: OPEN / DEFERRED
Pause #12: BINDING
LE-M5: NOT RELEASED
Final preservation: MANDATORY
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01

Acceptance rationale

LE-M4 has delivered the intended authored ERROR-stage capability through the existing runtime without introducing a second error executor or recovery engine.

The accepted error-handling hierarchy preserves on_error as the final governed disposition boundary while reserving finer-grained structured exception handling for future DX/RC work.

The remaining work is LE-M5 final integration and the mandatory pre-closure preservation reconciliation.

Correction to the XM8 manifest SHA-256 in §10: the authoritative value remains:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

The value printed in §10 contains a transcription error. All other preservation determinations remain unchanged.
