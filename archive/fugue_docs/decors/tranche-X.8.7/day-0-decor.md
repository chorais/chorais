# Archival Remainder

Durable extraction restored to docs/design/tranches/decors--tranche-X.8.7--day-0-decor.md.

## Day-0 DECOR
**Persona: Architect**
**Date: 2026-05-05**
**DECOR Specification: v2.3**

---

```yaml
metadata:
  tranche: "X.8.7"
  title: "Shim Lifecycle Escalation"
  decor-version: "2.3"
  status: "Active"
  date: "2026-05-05"
  architect: "Architect"
  lifecycle-phase: "orchestration"
  decor-stage: "Day-0"

  identity:
    initiator: "Curator"
    owner: "Architect"
    lineage:
      - "2026-05-05: Day-0 DECOR derived by Architect from preamble and X.7.7/X.8.6 codebase context"

  predecessor-decor: "X.8.6 day-0-decor.md (Precedence Authoritative Mode)"
  source-files:
    - "chorais/execution/shim_lifecycle_bridge.py"
    - "chorais/execution/discovery.py"
    - "chorais/execution/hub.py"
    - "chorais/execution/compat/provider_registry_shim.py"
    - "chorais/execution/registry_shim_boundary_migration_contract.py"
```

---

# 1. DESIGN

## D-001: Authoritative Enforcement Function
Introduce `evaluate_shim_lifecycle_authoritative(entry, context)` as the authoritative counterpart to `evaluate_shim_lifecycle_shadow`. The function:
- Raises `ShimLifecycleViolation` for stages `forbidden` and `removed`
- Returns structured diagnostics for stages `active` and `deprecated` (no raise)
- Uses diagnostic codes `X8701`–`X8704`
- Is deterministic and pure (no side effects beyond raising)

**Design decision**: Separate function (not a mode flag on the existing shadow function) to preserve the shadow contract cleanly and make enforcement explicit at call sites.

## D-002: ShimLifecycleViolation Exception
Define `ShimLifecycleViolation(RuntimeError)` with fields:
- `stage: str` — the lifecycle stage that triggered violation
- `entry_name: str` — the entry that was rejected
- `category: str` — the shim category
- `diagnostic: dict` — the structured diagnostic that triggered the violation
- `message: str` — human-readable description

The exception must be importable from `shim_lifecycle_bridge` and must be in `__all__`.

## D-003: Authoritative Call Site Integration
All three call sites must be updated to use `evaluate_shim_lifecycle_authoritative`:
- `chorais/execution/discovery.py` (two call sites at lines ~493 and ~749)
- `chorais/execution/hub.py` (one call site at line ~1695)
- `chorais/execution/compat/provider_registry_shim.py` (one call site)

Each call site must:
- Import `evaluate_shim_lifecycle_authoritative` and `ShimLifecycleViolation`
- Replace the shadow call with the authoritative call
- Handle `ShimLifecycleViolation` appropriately (propagate or surface as a runtime error)

## D-004: Backward Compatibility Preservation
`evaluate_shim_lifecycle_shadow` must remain unchanged. All existing shadow-mode callers continue to work without modification. No existing test must be broken.

---

# 2. EXTENSIONS

## E-001: Diagnostic Codes X8701–X8704
The following codes are introduced by X.8.7:

| Code | Stage | Severity | Message |
|------|-------|----------|---------|
| X8701 | active | info | Shim lifecycle stage is Active (authoritative mode) |
| X8702 | deprecated | warning | Shim lifecycle stage is Deprecated (authoritative mode) |
| X8703 | forbidden | error | Shim lifecycle stage is Forbidden — execution rejected |
| X8704 | removed | error | Shim lifecycle stage is Removed — execution rejected |

These codes are in the `X87xx` namespace, distinct from `X77xx` (shadow mode codes).

## E-002: ShimLifecycleViolation in __all__
`ShimLifecycleViolation` must be exported in `__all__` from `shim_lifecycle_bridge.py`.

---

# 3. CONSIDERATIONS

## C-001: Call Site Error Handling Strategy
When `evaluate_shim_lifecycle_authoritative` raises `ShimLifecycleViolation`, the call site may:
(a) Propagate the exception up to the runtime caller (strict mode)
(b) Catch and re-raise as a domain-specific error

For X.8.7, option (a) — propagation — is the correct posture. Call sites should NOT silently swallow the violation.

## C-002: Stage String Normalisation
The stage value must be normalised to lowercase before comparison. The function must handle edge cases: empty string, None, unknown values. Unknown/unrecognised stages should produce a warning diagnostic but not raise.

## C-003: Test Coverage Requirements
The following test scenarios must be covered:
- `active` stage: authoritative call returns info diagnostic, no raise
- `deprecated` stage: authoritative call returns warning diagnostic, no raise
- `forbidden` stage: authoritative call raises `ShimLifecycleViolation`
- `removed` stage: authoritative call raises `ShimLifecycleViolation`
- Unknown stage: authoritative call returns warning, no raise
- Shadow mode unchanged: existing shadow tests all pass
- Call site integration: each of the 3 call sites tested in isolation

---

# 4. OPPORTUNITIES

## O-001: Future Policy Configuration
The enforcement policy (which stages raise vs warn) could be made configurable via a `ShimLifecyclePolicy` dataclass in a future tranche. X.8.7 hardcodes the policy but should leave a clear extension point.

## O-002: Structured Violation Logging
`ShimLifecycleViolation` instances can be captured by a future runtime event bus for audit trail purposes. The structured `diagnostic` field enables this.

---

# 5. RISKS

## R-001: Undiscovered Call Sites
The three identified call sites are based on a grep search. If additional call sites exist in provider plugins or dynamic imports, they would not receive authoritative enforcement. Mitigation: run `pytest` to confirm no regressions.

## R-002: Test Environment Shims
Some test fixtures may use `forbidden` or `removed` stages to test boundary conditions without expecting a raise. These tests must be audited and updated to use shadow mode or mock the enforcement function.

## R-003: Exception Handling in Discovery
`discovery.py` has complex error handling. The `ShimLifecycleViolation` must propagate correctly through the discovery error hierarchy without being swallowed.

---

# 6. INVARIANTS

## I-001: Shadow Mode Non-Regression
`evaluate_shim_lifecycle_shadow` MUST NOT raise under any input. This invariant was established in X.7.7 and must be preserved.

## I-002: Authoritative Mode Determinism
`evaluate_shim_lifecycle_authoritative` MUST produce the same result (raise or not raise, same diagnostic) for the same inputs every time. No side effects.

## I-003: Exception Field Completeness
`ShimLifecycleViolation` instances MUST carry `stage`, `entry_name`, `category`, and `diagnostic` fields. Missing fields are a governance violation.

## I-004: Diagnostic Code Namespace
Authoritative mode codes MUST be in the `X87xx` range. Shadow mode codes remain in `X77xx`. These namespaces must not overlap.

## I-005: __all__ Completeness
All new public symbols (`ShimLifecycleViolation`, `evaluate_shim_lifecycle_authoritative`) MUST appear in `__all__`.

---

# 7. OPEN QUESTIONS

## Q-001: Authoritative Mode in Provider Registry Shim
`compat/provider_registry_shim.py` uses shadow mode in a compat path. Should `forbidden`/`removed` shims in the compat layer raise immediately, or should the compat layer emit a different error type? **Resolved**: Same enforcement — raise `ShimLifecycleViolation` and let the compat caller handle it.

## Q-002: Fallback Path Enforcement
When `context.fallback_triggered = True`, should authoritative mode apply stricter treatment? **Resolved**: No. Fallback diagnostics remain at warning severity regardless of mode. The fallback is a separate concern from lifecycle stage enforcement.

---

# ✔️ Day-0 DECOR Complete

This DECOR is:
- deterministic
- metadata-aligned
- structurally complete
- compliant with DECOR Specification v2.3
- aligned with the X.8.7 Preamble
- ready for Conductor interpretation and Ticket Map generation
