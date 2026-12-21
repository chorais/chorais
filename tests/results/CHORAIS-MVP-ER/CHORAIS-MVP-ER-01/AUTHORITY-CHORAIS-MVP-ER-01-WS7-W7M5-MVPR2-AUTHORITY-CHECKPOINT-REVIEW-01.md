# WS-7 W7-M5 and MVP-R2: Authority Checkpoint Review

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

Recommended disposition: ACCEPT W7-M5 AS GREEN WITH QUALIFICATIONS. ACCEPT MVP-R2 AS GREEN WITH QUALIFICATIONS. HOLD W7-M6 UNTIL THE NEWLY IDENTIFIED CONTRACT GAPS RECEIVE EXPLICIT DISPOSITION.

Both milestones have completed their commissioned work. However, the evidence identifies two matters that should not be lost during progression:

W7-M5: Model attribution is implemented, but model-level authorisation is not part of the accepted admission contract.
MVP-R2: Anchored tool execution is production-reachable, but the corrected shipped examples still encounter a provider-binding failure through the plain CLI.

These do not necessarily invalidate the milestones. They do affect what can honestly be claimed as production-complete.

1. W7-M5 Acceptance

The completed WS7-M5-IMPLEMENTATION-REPORT-01.md supports acceptance of W7-M5 within its commissioned scope.

Population	Result
M5-ENTRY01..ENTRY12	12/12 PASS
M5-AC01..AC20	20/20 PASS
R29-AC01..AC12	12/12 PASS
R29-F01..F16	16/16 PASS
Golden/dark/pattern-library	409 passed
Targeted unit regression	2,403 passed, 3 attributed failures
MVP regression	235 passed, 16 attributed preservation failures
New unexplained drift	Zero
Accepted implementation
Authored model declaration preserved separately.
Request-resolved model established as the primary identity.
Effective request model attributable at the persona seam.
Provider-reported identity independently recorded.
Model mismatches preserved without substitution.
Missing evidence explicitly classified.
Stage/invocation identity preserved.
Additive journal and provenance carriage.
Recorded replay preserves attribution without provider reinvocation.
Live gemma4:12b conformance demonstrated.
Qualification: Prompt-stage attribution

At the prompt-stage seam, request-resolved and effective wire-model identities remain unavailable because resolution occurs inside the provider adapter.

The implementation correctly records that absence rather than fabricating evidence.

Determination: ACCEPT AS AN EVIDENCE LIMITATION.

Closing the gap would require a separately authorised provider-path change and potentially a narrow Pause #6 exception.

2. R-29 Authority Treatment

Recommendation: ACCEPT IMPLEMENTATION EVIDENCE; RETAIN R-29 OPEN PENDING FINAL CLOSURE DETERMINATION.

The accepted R-29 requirement concerns attribution of the actual selected model.

W7-M5 has demonstrated this at the persona execution boundary, including journal and replay preservation.

However, the evidence also establishes:

Provider-level admission is enforced.
Model-level admission is not implemented.
F11 passes by documenting this limitation, not by demonstrating model-level rejection.

Attribution and authorisation are different capabilities.

The absence of model-level admission should not be silently treated as an R-29 failure if R-29 requires attribution only.

I recommend retaining the model-authorisation limitation as a separately owned governance concern.

No new concern registration is authorised by this review.

3. MVP-R2 Acceptance

The completed MVP-R2-IMPLEMENTATION-REPORT-01.md supports acceptance of the bounded documentation and conformance work.

Population	Result
R2-EX01..EX12	12/12 PASS, EX07 qualified
R2-F01..F16	16/16 PASS, F12/F13 qualified
Core golden/onboarding	13 passed, 27 subtests
Targeted regression	901 passed, 20 attributed failures
MVP-R2 product-source modifications	Zero
MVP-R2 XM8 drift	Zero
Accepted work
Ten examples corrected to explicit : tool anchoring.
Registered production tool identities used.
Documentation and walkthroughs reconciled.
WS-1 composite-stage refusal preserved.
Production CLI execution demonstrated through the authorised plugin pathway.
Typed tool results and WS-3 downstream binding demonstrated.
Governance refusal remains fail-closed.
Historical examples preserved.
Important qualification

All ten corrected shipped examples still fail through the plain CLI with:

runtime.binding.provider_not_found

The identified cause is the frozen grammar's inability to accept dotted provider identifiers in the provider declaration.

This is a real production-surface gap under FM-M9, not merely a documentation limitation.

The successful plugin-path fixtures prove the tool-execution machinery works, but they do not prove that the shipped examples execute successfully under their ordinary documented configuration.

4. RC-WS5A-TOOL-BINDING-01

Recommended determination: RETAIN AS A PRODUCTION-CONFORMANCE BLOCKER.

The Authority should require a bounded solution to the provider-binding problem.

Required investigation

Determine whether the existing accepted grammar permits a valid alternative authoring form that resolves the intended provider identity.

If yes:

Correct the examples.
Preserve the grammar.
Demonstrate plain-CLI execution.

If no:

Return the smallest grammar/parser amendment.
Identify XM8 impact.
Preserve existing provider-binding semantics.
Require a separate certified-surface and parser-regeneration authority.
Critical restriction

Do not automatically authorise a grammar change merely because a dotted identifier appears convenient.

The preferred correction is the smallest compatible authoring solution.

5. Tool-Stage Journal and Replay

The following remain unproven or absent:

Capability	Status
Tool-stage accepted-output journalling	Not implemented
Tool-stage provider evidence in envelope hash	Absent
General multi-tool recorded replay	Unproven
Single-tool recorded replay	Partial positive evidence

These obligations should be retained for a separately governed EMR/replay successor.

They must not be represented as completed merely because MVP-R1 restored general CLI envelope replay.

6. Newly Surfaced x7t Failure

The regression identified:

test_projection_preserves_prior_metadata_contract

The failure arises because ErrorTerminationRecord requires a non-empty stage_id, while the test's execution path supplies an empty value.

The Executor demonstrated that this failure predates both W7-M5 and MVP-R2.

Recommended determination

ACCEPT ATTRIBUTION; DO NOT AUTHORISE AN IMMEDIATE PRODUCT CHANGE.

Before remediation, establish whether:

The fixture constructs an invalid stage identity.
The runtime legitimately permits an empty stage identity.
The M3 non-fabrication guard is correct.
The caller should supply an existing accepted identity.

The correct fix must preserve the M3 integrity contract.

No fabricated stage identity is authorised.

7. Preservation and Governance

The accepted XM8 baseline remains:

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The current attributed lockdown population is sixteen distinct members:

Fourteen previously attributed WS-7 members.
Two newly attributed W7-M5 members.

The M7 and DS18 failures remain separately recorded.

No re-freeze or re-pin is authorised.

All thirteen standing pauses remain binding.

FCQR statuses remain unchanged.

8. W7-M6 Progression

Recommended direction: HOLD PENDING BOUNDED CONTRACT DISPOSITION.

This does not require reopening W7-M5 or MVP-R2.

Before releasing W7-M6, the Authority should determine:

Whether R-29 may proceed to closure assessment based on attribution evidence.
Whether model-level authorisation remains a separate governance concern.
Whether RC-WS5A-TOOL-BINDING-01 can be solved through existing syntax.
Whether tool-stage journal/replay belongs within W7-M6 or a separate successor.
Whether the x7t failure is a fixture defect or a genuine runtime identity defect.
Whether the final tranche FM-M9 gate may accept any remaining production gaps as explicit successor dependencies.
Recommended approach

Commission a short, evidence-only reconciliation covering these six questions.

That would allow W7-M6 to proceed with a clean scope and prevent the final evidence-integrity milestone from absorbing unrelated language, tool-execution or governance work.

9. Final Recommended Authority Determinations

D-1: W7-M5 is ACCEPTED AS GREEN WITH QUALIFICATIONS.

D-2: MVP-R2 is ACCEPTED AS GREEN WITH QUALIFICATIONS.

D-3: R-29 implementation evidence is ACCEPTED, with formal concern closure reserved.

D-4: Prompt-stage model-attribution limitations are RETAINED.

D-5: Model-level authorisation remains a SEPARATE GOVERNANCE QUESTION.

D-6: RC-WS5A-TOOL-BINDING-01 remains an OPEN PRODUCTION-CONFORMANCE GAP.

D-7: Tool-stage journal/replay limitations remain SUCCESSOR-OWNED.

D-8: The x7t failure attribution is ACCEPTED; REMEDIATION NOT YET AUTHORISED.

D-9: W7-M6 remains HELD PENDING CONTRACT DISPOSITION.

D-10: XM8 re-freeze, standing-pause changes, FCQR mutation and remote push remain prohibited.

Authority Sign-off

Authority: figurativelycthulhu

Recommended disposition: ACCEPT W7-M5 AND MVP-R2 WITH QUALIFICATIONS; HOLD W7-M6 FOR BOUNDED CONTRACT RECONCILIATION

W7-M5: ACCEPTED WITH QUALIFICATIONS
MVP-R2: ACCEPTED WITH QUALIFICATIONS
R-29: IMPLEMENTATION EVIDENCE ACCEPTED, CLOSURE RESERVED
Tool binding: PRODUCTION GAP OPEN
Tool replay: SUCCESSOR DEPENDENCY
W7-M6: HOLD
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

---

The newly identified production-surface gaps, the pre-existing x7t failure and the possibility of future ScenaExecutor changes justify an additional full regression checkpoint before W7-M6.

I recommend one complete unit-suite sweep against the current accepted baseline, followed by targeted diagnosis of any failures. This should establish whether the remaining issues are genuinely isolated before further evidence-integrity or execution changes are authorised.

End of Authority Checkpoint Review.
