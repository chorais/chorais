# AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-PRODUCTION-CONFORMANCE-REGRESSION-FIXTURE-AUTHORITY-01

Strict Expected-Failure Evidence, Positive-Promotion Tests and Historical Example Preservation

Authority: figurativelycthulhu
Executor: Zed
Classification: Narrow test/fixture implementation authority
Status: DRAFT FOR AUTHORITY ISSUE

## 13. Purpose

The Authority authorises a bounded regression fixture set that makes the existing production-conformance deficiency executable and visible.

The test population SHALL:

Exercise the ten affected shipped examples.
Preserve the original examples.
Establish their current plain-CLI failure behaviour.
Use strict expected-failure classification where appropriate.
Detect unexpected success.
Promote passing examples into positive conformance tests after Option C.
Preserve governance and negative-path coverage.
Important sequencing rule

Strict xfail is an interim diagnostic state, not the final acceptance state.

A fixed example must become an ordinary passing test.

## 14. Fixture Lifecycle
Phase A: Baseline

Before the Option C implementation:

Execute the affected examples through the ordinary CLI.
Record actual failures.
Mark only the verified known provider-binding failures as xfail(strict=True).
Preserve the exact expected error identity.
Ensure unrelated failures remain real failures.
Phase B: Implementation transition

After Option C:

Run the same fixture population.
Any unexpected success SHALL produce XPASS(strict).
Record the transition.
Remove the expected-failure marker.
Require an ordinary PASS.
Phase C: Final conformance

The accepted state SHALL be:

All ten shipped examples have ordinary positive conformance tests.

No permanent expected-failure classification is authorised for a corrected example.

## 15. Fixture Acceptance
RC-TST-AC01..AC10
Gate	Requirement
AC01	Ten affected examples inventoried
AC02	Historical originals preserved
AC03	Baseline failure identities recorded
AC04	Strict xfail correctly detects unexpected success
AC05	No unrelated failure masked
AC06	Option C transition recorded
AC07	Expected-failure markers removed
AC08	Ten positive conformance tests pass
AC09	Governance negative paths remain effective
AC10	Zero unauthorised product-source changes

10/10 PASS required.

Restriction

If any example remains non-executable for a reason other than the corrected provider-binding defect, Zed SHALL report the distinct blocker.

It SHALL NOT broaden Option C to fix an unrelated failure.

## 16. Test Authority Boundaries

Permitted:

New RC-WS5A-specific test files.
Additive fixture manifests.
Example-specific test runners.
Test evidence and reports.

Not permitted:

Rewriting historical examples.
Changing golden assertions.
Altering provider transport.
Changing Chord grammar.
Broad test-suite refactoring.
Silencing unexpected failures.
Permanent xfail after successful correction.
