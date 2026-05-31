# X.5.5.C.25 Decision Log

Date: 2026-04-09
Ticket: X.5.5.C.25
Status: Final

## Decisions

1. Reuse the C.24 canonical SecurityClassBindingCanonical as the single binding type for C.25.
Reason: avoids class shadowing and preserves canonical registry semantics.

2. Tighten SecurityClassBindingCanonical validation in canonical layer.
Reason: C.25 requires deterministic normalization and non-empty binding targets.
Outcome: role/capability tuples are sorted + deduplicated; empty bindings are rejected.

3. Implement C.25 as additive extension before export surface.
Reason: preserve backward compatibility for existing orchestration symbols.
Outcome: no removals of prior public API; C.25 symbols exported via orchestration surface and runtime package.

4. Enforce floor as subset check and ceiling as forbidden-intersection check.
Reason: governance band requires principal satisfies all floor classes and none of ceiling-forbidden classes.

5. Keep replay semantics explicit in C.25 bundle.
Reason: alignment with C.20.1 determinism policy.
Outcome: replay metadata marks re-evaluation with new principal and no inheritance.

## Validation Results

- Syntax checks: passed for orchestration_legacy_surface and runtime __init__.
- C.25 targeted tests: 40 passed, 0 failed.
- Import smoke: C.25 exports available from chorais.runtime.

## Follow-up

- Keep C.26 scoped to runtime execution-hook enforcement wiring against provider/retry/termination paths.
