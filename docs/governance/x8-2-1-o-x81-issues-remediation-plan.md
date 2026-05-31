# Durable Extraction

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Extracted from archive/fugue_docs/governance/x8-2-1-o-x81-issues-remediation-plan.md.

# X.8.2.1.O — X.8.1 Issue List & Remediation Plan
Status: Complete
Date: 2026-04-14

## Summary
Blocking issues: 0
Non-blocking issues: 1

## Issue Register

| ID | Severity | Area | Finding | Impact | Status |
|---|---|---|---|---|---|
| X81-O-001 | Medium | Test Infrastructure | Direct import path through [chorais/execution/hub.py](../../chorais/execution/hub.py) can trigger an existing provider/runtime circular import in unrelated X.4 test contexts. | Can cause collection-time failures in broad legacy hub tests, independent of X.8.1 scena functionality. | Open (non-blocking for X.8.1 closure) |

## Root Cause Notes

- The observed import cycle traverses provider/runtime compatibility modules in legacy execution paths.
- X.8.1 scena closure tests are green and do not rely on that legacy import chain.
- The cycle does not invalidate X.8.1 contract semantics or implementation completeness.

## Remediation Plan

1. Isolate provider/runtime compatibility imports in execution compatibility shims with lazy import boundaries.
2. Add a dedicated import-safety test for hub initialization paths that previously required broad module import.
3. Refactor affected modules to remove package-level imports that reference each other transitively during module load.
4. Re-enable full legacy hub collection in a dedicated remediation slice before broad trunk regression gating.

## Ownership and Target Tranche

- Owner: Runtime execution compatibility maintainers
- Suggested tranche: X.8.2 compatibility hardening preflight
- Blocker status for X.8.2 start: No blocker

## Verification Criteria for Remediation

- `tests/unit/test_registry_hub_x4registries.py` imports cleanly without collection-time ImportError.
- Hub/runtime compatibility tests pass without requiring fixture-level import workarounds.
- No regressions in X.8.1.K through X.8.1.N scena bundle.


---
Archival remainder: archive/fugue_docs/governance/x8-2-1-o-x81-issues-remediation-plan.md
