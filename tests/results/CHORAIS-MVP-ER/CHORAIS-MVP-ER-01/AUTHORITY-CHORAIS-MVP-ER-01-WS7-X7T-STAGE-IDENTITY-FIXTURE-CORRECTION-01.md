INSTRUMENT 2
AUTHORITY-CHORAIS-MVP-ER-01-WS7-X7T-STAGE-IDENTITY-FIXTURE-CORRECTION-01
Narrow Test-Fixture Reconciliation Without Product-Source Modification

Authority: figurativelycthulhu
Executor: Zed
Classification: Single-fixture correction authority
Status: DRAFT FOR AUTHORITY ISSUE

16. Purpose

The Authority authorises correction of the pre-existing x7t test fixture.

Exact target

tests/unit/test_tool_invocation_convergence_x7t.py

Exact test

TestT2FailureProjection::test_projection_preserves_prior_metadata_contract

The regression assessment established that the fixture supplies the canonical stage identity "s1" to _invoke_tool and RuntimeState, but omits it from ToolInvocationRequest. The resulting empty request field correctly triggers the W7-M3 non-fabrication guard.

17. Authorised Correction

The Authority permits one narrowly scoped change:

ToolInvocationRequest(
    tool_id="t1",
    provider_id="provider.alpha",
    call_kind="tool",
    persona_id="persona-1",
    stage_id="s1",
)


The Executor SHALL preserve the fixture's other existing arguments and assertions.

Conditions
No product-source change.
No ErrorTerminationRecord change.
No weakening of the non-empty stage identity guard.
No fabricated identity.
No test skip or deselection.
No unrelated fixture modification.
No XM8 manifest change.
No M7 pin correction.
18. Fixture Acceptance
X7T-AC01..AC08
Gate	Required result
AC01	Original failing test reproduced or baseline evidence verified
AC02	Exact fixture location verified
AC03	Canonical "s1" identity verified
AC04	Request stage identity corrected
AC05	Original assertions preserved
AC06	Targeted x7t suite passes
AC07	W7-M3 ErrorTerminationRecord negative-path tests pass
AC08	Zero product-source and XM8 drift

8/8 PASS required.

Mandatory negative-path safeguard

The existing rejection of genuinely missing stage identity SHALL remain executable and passing.

A fixture correction must not eliminate the test coverage proving that missing mandatory evidence fails closed.

19. Recording Direction

Zed SHALL:

Record this authority verbatim.
Verify the starting fixture.
Apply only the authorised correction.
Execute X7T-AC01..AC08.
Preserve original failure evidence.
Record the changed test digest.
Append the correction to the session log.
Update Working State additively.
Return the correction result.
Make no remote push.

No additional x7t or runtime remediation is authorised.

20. Final Authority Determinations

D-1: W7-M6 evidence-integrity and replay implementation is COMMISSIONED SUBJECT TO ENTRY GATES.

D-2: Actual replay-harness consumption of ErrorTerminationRecord is mandatory.

D-3: Historical/current governance separation remains binding.

D-4: Zero-provider-call and zero-Registry-rediscovery replay remain mandatory.

D-5: RQ-5 compatibility assessment is mandatory; retirement remains reserved.

D-6: The six checkpoint questions are dispositioned under §2.

D-7: x7t fixture-only correction is narrowly authorised.

D-8: The ErrorTerminationRecord non-fabrication guard SHALL remain unchanged.

D-9: W7-M6 acceptance and targeted regression are mandatory.

D-10: XM8 re-freeze and M7 pin correction remain separately authorised.

D-11: W7-M7 requires separate Authority progression.

D-12: All thirteen standing pauses remain binding.

D-13: FCQR statuses remain unchanged.

D-14: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE W7-M6 EVIDENCE-INTEGRITY AND REPLAY IMPLEMENTATION; AUTHORISE NARROW X7T FIXTURE CORRECTION

W7-M6: AUTHORISED SUBJECT TO ENTRY GATES
x7t: FIXTURE-ONLY CORRECTION AUTHORISED
Replay-harness consumption: MANDATORY
RQ-5: COMPATIBILITY ASSESSMENT REQUIRED
Retry/recovery: NO NEW BEHAVIOUR
XM8: 405 MEMBERS, LOCKED
W7-M7: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Instruments.
