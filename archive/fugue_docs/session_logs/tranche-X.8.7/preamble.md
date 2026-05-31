# **Tranche X.8.7 — Shim Lifecycle Escalation**
**Preamble**
**Chorais Runtime Engine**
**Fugue Methodology Version: 2.5**
**Persona: Curator**
**Date: 2026-05-05**

---

```yaml
metadata:
  tranche: "X.8.7"
  title: "Shim Lifecycle Escalation"
  version: "v2.5"
  status: "Active"
  date: "2026-05-05"
  curator: "Curator"
  intent-type: "Technical"
  governance-mode: "Strict"
  drift-policy: "No-Drift"
  predecessor: "X.8.6 (Precedence Authoritative Mode)"
  lifecycle-phase: "intake"
  envelope-id: "envelope-d0f5d10f-ea4f-4e2c-8e48-13c29763b2ad"
  run-id: "d0f5d10f-ea4f-4e2c-8e48-13c29763b2ad"

  identity:
    initiator: "Curator"
    owner: "Curator"
    lineage:
      - "2026-05-05: Curator created tranche X.8.7 via bootstrap_bundle"

  naming-scheme: "v2.5"
  namespace-scheme: "v2.5"
  identity-propagation: "v2.5"

  namespace:
    preamble-path: "/home/calum/dev/chorus/fugue_docs/session_logs/tranche-X.8.7/preamble.md"
```

---

# 1. Mission

The mission of Tranche X.8.7 is to **escalate the shim lifecycle enforcement model from shadow/diagnostic mode to authoritative runtime enforcement**.

Tranche X.7.7 introduced `shim_lifecycle_bridge.py` which evaluates shim lifecycle stages and emits structured diagnostics — but explicitly defers all rejection and blocking to a future tranche. Tranche X.8.7 is that tranche.

X.8.7 must:

- promote `evaluate_shim_lifecycle_shadow` to a true enforcement function that **rejects** forbidden and removed shims at runtime
- introduce a `ShimLifecycleViolation` exception for lifecycle gate failures
- add an `evaluate_shim_lifecycle_authoritative` function that raises or returns structured errors on policy violation
- integrate authoritative evaluation into all three call sites: `discovery.py`, `hub.py`, `compat/provider_registry_shim.py`
- preserve backward-compatible shadow mode for callers that opt in
- produce full test coverage for the authoritative enforcement path

The mission does **not** cover:
- federation protocol extensions (X.8.8)
- behavioural matrix execution engine (X.8.9)
- replay contract integration (X.8.10)
- changes to DECOR structure or persona routing

---

# 2. Scope & Boundaries

## 2.1 In Scope

- `shim_lifecycle_bridge.py` — add authoritative evaluation function and exception
- `discovery.py` — integrate authoritative shim lifecycle gate
- `hub.py` — integrate authoritative shim lifecycle gate
- `compat/provider_registry_shim.py` — integrate authoritative shim lifecycle gate
- New exception class `ShimLifecycleViolation` (subclass of `RuntimeError`)
- New function `evaluate_shim_lifecycle_authoritative` that raises on forbidden/removed
- New diagnostic codes `X8701`–`X8704` for authoritative enforcement events
- Full unit tests for authoritative mode
- Integration tests for enforcement at each call site
- Documentation of the authoritative mode contract

## 2.2 Out of Scope

- Changes to `RegistryShimMetadata` or `ShimLifecycleContext` data structures
- Changes to `attach_shim_metadata` or `attach_shim_coupling_metadata`
- Changes to `validate_shim_metadata_shadow`
- Removal of `evaluate_shim_lifecycle_shadow` (backward compatibility must be preserved)
- Federation protocol (X.8.8)
- Replay integration (X.8.10)
- New evaluator categories outside shim lifecycle
- Changes to DECOR structure or persona routing contracts

## 2.3 Constraints

- All public symbols in `shim_lifecycle_bridge.py` must remain backward-compatible
- `evaluate_shim_lifecycle_shadow` must not raise exceptions (shadow mode contract)
- `evaluate_shim_lifecycle_authoritative` must raise `ShimLifecycleViolation` for stages `forbidden` and `removed`
- For stage `deprecated`, authoritative mode emits a warning diagnostic but does NOT raise
- For stage `active`, authoritative mode emits an info diagnostic and does NOT raise
- All diagnostics must be deterministic and sorted
- All enforcement paths must be opt-in via a `mode` parameter or separate function
- Naming: `X8701`–`X8704` diagnostic codes for authoritative enforcement

---

# 3. Governance Posture

- **Governance Mode**: Strict
- **Drift Policy**: No-Drift
- **Evaluation Mode**: Authoritative (escalated from Advisory/Shadow)
- **Enforcement Posture**: Raise on forbidden/removed; warn on deprecated; info on active
- **Backward Compatibility**: Shadow mode function preserved unchanged
- **Testing Requirements**: Full coverage of authoritative path; golden tests for diagnostic determinism
- **Documentation Requirements**: Public API documented; enforcement contract documented in code

---

# 4. Identity Propagation Rules

- All artefacts carry tranche identifier `X.8.7`
- Initiator identity: `Curator`
- Session logs: `/home/calum/dev/chorus/fugue_docs/session_logs/tranche-X.8.7/`
- DECOR: `/home/calum/dev/chorus/fugue_docs/decors/tranche-X.8.7/`
- Tickets: `/home/calum/dev/chorus/fugue_docs/tickets/tranche-X.8.7/`
- Implementation source: `/home/calum/dev/chorus/chorais/execution/shim_lifecycle_bridge.py` et al.
- Tests: `/home/calum/dev/chorus/tests/unit/` with suffix `_x87`

---

# 5. Acceptance Criteria (Governance-Level)

- `evaluate_shim_lifecycle_authoritative` is implemented and raises `ShimLifecycleViolation` for forbidden/removed stages
- `evaluate_shim_lifecycle_shadow` is unchanged (no regression)
- All three call sites (`discovery.py`, `hub.py`, `compat/provider_registry_shim.py`) use authoritative evaluation
- Diagnostic codes `X8701`–`X8704` are defined and emitted correctly
- All new unit tests pass
- No existing tests are broken
- The Auditor validates correctness and classifies no critical drift
- Reconciled DECOR reflects the authoritative lifecycle enforcement model

---

# 6. Risks & Assumptions

## 6.1 Risks

- Escalation of shim gates to authoritative mode may break runtime paths that use forbidden shims in test environments — mitigation: enforce opt-in via explicit `authoritative=True` parameter or separate function
- Call sites may depend on shadow-mode non-raising contract — mitigation: preserve shadow mode function unchanged
- Diagnostic code namespace collision with X.7.x codes — mitigation: X.8.7 uses `X8701`–`X8704`

## 6.2 Assumptions

- `evaluate_shim_lifecycle_shadow` is the only production entry point for lifecycle evaluation before this tranche
- The three identified call sites are the complete set of production callers
- Stage values are always lowercase strings matching the canonical enum: `active`, `deprecated`, `forbidden`, `removed`
- No test currently relies on `forbidden` or `removed` stages NOT raising exceptions

---

# 7. Clarifications

None required. Intent is clear from X.7.7 source code and X.8.5 preamble (which explicitly listed "shim lifecycle escalation" as out-of-scope for X.8.5, confirming it belongs to X.8.7).

---

# 8. Outputs

This preamble produces:
- Governance intent for X.8.7
- Scope and boundary definitions
- Acceptance criteria for closure

Stored at: `/home/calum/dev/chorus/fugue_docs/session_logs/tranche-X.8.7/preamble.md`

---

# 9. Handoff to Bootstrap

The Curator hands off to Bootstrap (Initiator phase) with:
- Tranche identifier: X.8.7
- Governance posture: Strict / No-Drift
- Identity propagation: v2.5
- Confirmed intent: escalate shim lifecycle from shadow to authoritative enforcement
