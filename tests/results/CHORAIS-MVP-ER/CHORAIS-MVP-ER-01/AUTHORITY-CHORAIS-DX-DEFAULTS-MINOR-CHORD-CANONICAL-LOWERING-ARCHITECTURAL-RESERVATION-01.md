# AUTHORITY-CHORAIS-DX-DEFAULTS-MINOR-CHORD-CANONICAL-LOWERING-ARCHITECTURAL-RESERVATION-01

Future Defaults Materialisation, Minor Chord Expansion, EffectiveIR and Profile/Posture Integration Boundary

Authority: figurativelycthulhu
Executor: Zed
Classification: Architectural reservation and successor handover
Status: DRAFT FOR AUTHORITY ISSUE

## 17. Purpose

The Authority records the future architectural direction for defaults and Minor Chord expansion.

This instrument SHALL NOT open DX or GOV implementation.

Canonical principle

One Chord execution pipeline, one authoritative lowering architecture.

The accepted canonical chain is:

Chord → FileIR → EffectiveIR → canonical Scena → governed runtime.

This chain serves:

CLI execution.
Runtime execution.
Test execution.
Sutarti-delegated web execution.

No independent web or Minor-Chord runtime is authorised.

## 18. Dormant Defaults Estate

The following are recorded as outside the present execution mainline:

chord/defaults.py
chord/expander.py
chord/expansion/engine.py

They remain available for configuration management, legacy tests or future architectural assessment.

They SHALL NOT be wired into bootstrap merely to make defaults work.

The future DX programme SHALL determine whether to:

Reuse defaults data structures.
Uplift default materialisation into canonical lowering.
Retire redundant expansion machinery.
Preserve necessary test-only compatibility.

No retirement is authorised now.

## 19. Future DX Design Direction

The preferred future direction is:

Minor Chord → canonical expansion/default materialisation → explicit EffectiveIR → governed runtime.

The future design SHOULD provide:

Provider/model default candidates.
Capability-aware selection where justified.
Explicit precedence.
Authored-versus-defaulted provenance.
Immutable effective configuration.
Replay-safe resolved identities.
Compatibility with existing explicit Chord.
Minimal Chord authoring.
Future profile/posture integration hooks.
GOV boundary

Future GOV retains authority over:

Profile activation.
Posture enforcement.
Provider/model eligibility policy.
Organisation-level defaults.
Override restrictions.
Governance-controlled configuration precedence.

DX supplies authoring and materialisation machinery; GOV supplies policy authority.

Neither programme is opened by this reservation.

## 20. DX Handover Deliverables

Zed SHALL record:

DX-D01: Canonical Bootstrap and Sutarti Execution Topology.

DX-D02: Dormant Defaults/Expansion Estate Register.

DX-D03: Minor Chord → EffectiveIR Default-Materialisation Design Direction.

DX-D04: Authored/Defaulted Provenance Requirements.

DX-D05: Future GOV Integration Boundary.

DX-D06: Deferred Implementation and Retirement Questions.

These are handover records, not implementation deliverables.

## FINAL AUTHORITY DETERMINATIONS

D-1: W7-M6 is ACCEPTED WITH RECORDED QUALIFICATIONS.

D-2: RC-WS5A analysis is ACCEPTED GREEN.

D-3: Option C is AUTHORISED FOR BOUNDED IMPLEMENTATION.

D-4: The provider-identity namespace join SHALL occur at the canonical bootstrap seam.

D-5: No general defaults or provider-substitution policy is authorised.

D-6: Sutarti delegation compatibility SHALL be verified.

D-7: Strict expected-failure fixtures are authorised as temporary evidence.

D-8: Corrected examples SHALL graduate to ordinary passing conformance tests.

D-9: Historical examples and golden assertions SHALL remain preserved.

D-10: Future DX default materialisation SHALL target canonical EffectiveIR/lowering, not a second execution engine.

D-11: GOV remains reserved.

D-12: W7-M7 requires separate Authority commissioning.

D-13: XM8 re-freeze, M7 re-pin, FCQR mutation and standing-pause changes remain prohibited.

D-14: No remote push is authorised.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE RC-WS5A OPTION C IMPLEMENTATION, PRODUCTION-CONFORMANCE FIXTURES AND DX ARCHITECTURAL RESERVATION

Option C: AUTHORISED
RC-WS5A: IMPLEMENTATION COMMISSIONED
Strict xfail: TEMPORARY ONLY
Sutarti: SHARED BOOTSTRAP COMPATIBILITY REQUIRED
Minor Chord defaults: DEFERRED TO DX
GOV: RESERVED
W7-M7: NOT RELEASED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instruments.

## Drafting rationale

These instruments separate three concerns that should not be conflated:

Immediate remediation: Correct the provider-identity join so the existing production CLI can execute the shipped examples.
Regression integrity: Ensure the known failures become ordinary positive tests when corrected, without rewriting historical examples or masking unrelated failures.
Architectural continuity: Preserve a coherent future for defaults, Minor Chord and GOV without expanding the current MVP scope.

This keeps the remediation small enough to complete before W7-M7 while ensuring the same problem does not reappear as an architectural inconsistency during DX or ECOS-G.
