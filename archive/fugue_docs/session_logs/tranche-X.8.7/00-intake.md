# Tranche X.8.7 — Shim Lifecycle Escalation
## 00 — Intake Log
**Persona: Curator**
**Date: 2026-05-05**
**Phase: Intake (Phase 0)**

---

```yaml
metadata:
  tranche: "X.8.7"
  title: "Shim Lifecycle Escalation"
  lifecycle-phase: "intake"
  persona: "Curator"
  date: "2026-05-05"
  envelope-id: "envelope-d0f5d10f-ea4f-4e2c-8e48-13c29763b2ad"
  run-id: "d0f5d10f-ea4f-4e2c-8e48-13c29763b2ad"
  predecessor: "X.8.6 (Precedence Authoritative Mode — Sealed/Closed)"
  governance-mode: "Strict"
  drift-policy: "No-Drift"
  status: "Active"

  identity:
    initiator: "Curator"
    owner: "Curator"
    lineage:
      - "2026-05-05: Tranche X.8.7 created via mcp_fugue_create_tranche"
      - "2026-05-05: bootstrap_bundle executed — envelope-d0f5d10f produced"
      - "2026-05-05: Intake phase commenced — Curator"
```

---

## 1. Intake Summary

**Tranche**: X.8.7 — Shim Lifecycle Escalation
**Context**: Follows X.8.6 (Precedence Authoritative Mode). X.8.7 was explicitly deferred from X.8.5 (Governance Posture) as out-of-scope, confirming its placement here.

**Core Problem Statement**: The shim lifecycle bridge (`chorais/execution/shim_lifecycle_bridge.py`) was introduced in X.7.7 in **shadow mode** — it evaluates and diagnoses shim lifecycle stage violations but does not block or reject. The function `evaluate_shim_lifecycle_shadow` explicitly notes "authoritative enforcement deferred to X.8/X.9" in its `stage == 'removed'` diagnostic message.

X.8.7 delivers that enforcement.

---

## 2. Context Assessment

### 2.1 Current State (Pre-X.8.7)

| Surface | Status |
|---------|--------|
| `evaluate_shim_lifecycle_shadow` | Advisory only — emits diagnostics, never raises |
| `discovery.py` call site | Shadow evaluation only |
| `hub.py` call site | Shadow evaluation only |
| `compat/provider_registry_shim.py` call site | Shadow evaluation only |
| `forbidden` stage | Emits error diagnostic, but does NOT block execution |
| `removed` stage | Emits error diagnostic, but does NOT block execution |
| `ShimLifecycleViolation` | Does not exist |

### 2.2 Target State (Post-X.8.7)

| Surface | Target |
|---------|--------|
| `evaluate_shim_lifecycle_authoritative` | New function — raises `ShimLifecycleViolation` for `forbidden`/`removed` |
| `evaluate_shim_lifecycle_shadow` | Unchanged (backward compatibility preserved) |
| `discovery.py` call site | Uses authoritative evaluation |
| `hub.py` call site | Uses authoritative evaluation |
| `compat/provider_registry_shim.py` call site | Uses authoritative evaluation |
| `forbidden` stage | Raises `ShimLifecycleViolation` |
| `removed` stage | Raises `ShimLifecycleViolation` |
| `ShimLifecycleViolation` | Defined as subclass of `RuntimeError` |

---

## 3. Governance Decisions

| Decision | Value |
|----------|-------|
| Backward compatibility | REQUIRED — shadow mode preserved |
| Enforcement trigger | `forbidden` and `removed` → raise; `deprecated` → warn only; `active` → info only |
| Exception type | `ShimLifecycleViolation(RuntimeError)` |
| Diagnostic codes | `X8701` (active-authoritative), `X8702` (deprecated-authoritative), `X8703` (forbidden-violation), `X8704` (removed-violation) |
| Test strategy | Unit + integration + golden (same pattern as X.7.7) |
| Test file naming | `_x87` suffix |

---

## 4. Artefacts Registered

| Artefact | Path | Status |
|----------|------|--------|
| Preamble | `fugue_docs/session_logs/tranche-X.8.7/preamble.md` | ✅ Created |
| This intake log | `fugue_docs/session_logs/tranche-X.8.7/00-intake.md` | ✅ Created |
| Day-0 DECOR | `fugue_docs/decors/tranche-X.8.7/day-0-decor.md` | Pending |
| Ticket Map | `fugue_docs/tickets/tranche-X.8.7/ticket-map.md` | Pending |
| Implementation | `chorais/execution/shim_lifecycle_bridge.py` et al. | Pending |
| Tests | `tests/unit/test_shim_lifecycle_bridge_x87*.py` | Pending |

---

## 5. Handoff

- **Next Phase**: Phase 2 — Bootstrap (Initiator)
- **Next Persona**: Architect (Phase 3 — DECOR Derivation)
- **Handoff Strategy**: Deterministic
