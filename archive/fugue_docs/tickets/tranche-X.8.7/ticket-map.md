# **Tranche X.8.7 — Shim Lifecycle Escalation**
## Ticket Map
**Persona: Conductor (Practical Mode)**
**Date: 2026-05-05**
**Lifecycle: Phase 4 — Orchestration**

---

```yaml
metadata:
  tranche: "X.8.7"
  title: "Shim Lifecycle Escalation"
  version: "v2.5"
  status: "Active"
  date: "2026-05-05"
  conductor: "Conductor (Practical)"
  lifecycle-phase: "orchestration"
  governance-mode: "Strict"
  drift-policy: "No-Drift"

  identity:
    initiator: "Curator"
    owner: "Conductor"
    lineage:
      - "2026-05-05: Ticket Map generated from Day-0 DECOR by Conductor"

  decor:
    source: "fugue_docs/decors/tranche-X.8.7/day-0-decor.md"
    reconciled: "fugue_docs/decors/tranche-X.8.7/reconciled-decor.md"

  ticket-namespace: "fugue_docs/tickets/tranche-X.8.7/"
  total-tickets: 6
```

---

## Ticket Map Summary

X.8.7 escalates the shim lifecycle enforcement model from shadow/diagnostic-only mode to authoritative runtime enforcement. The ticket sequence introduces the exception class, the authoritative function, updates the three call sites, adds full test coverage, and closes with governance artefact reconciliation.

---

## Ticket Index

| ID | Title | Persona | Requires Fill | Deps |
|----|-------|---------|---------------|------|
| X.8.7.1 | ShimLifecycleViolation Exception | Implementer | false | — |
| X.8.7.2 | evaluate_shim_lifecycle_authoritative | Implementer | false | X.8.7.1 |
| X.8.7.3 | discovery.py authoritative integration | Implementer | false | X.8.7.2 |
| X.8.7.4 | hub.py authoritative integration | Implementer | false | X.8.7.2 |
| X.8.7.5 | compat/provider_registry_shim.py authoritative integration | Implementer | false | X.8.7.2 |
| X.8.7.6 | Full test suite (unit + integration + golden) | Implementer | false | X.8.7.3, X.8.7.4, X.8.7.5 |

---

## Ticket Definitions

---

### X.8.7.1 — ShimLifecycleViolation Exception

```yaml
id: "X.8.7.1"
title: "ShimLifecycleViolation Exception"
persona: "Implementer"
requires-fill: false
file: "chorais/execution/shim_lifecycle_bridge.py"

description: >
  Define the ShimLifecycleViolation exception class as a subclass of RuntimeError.
  The class must carry: stage (str), entry_name (str), category (str),
  diagnostic (dict). It must be exported in __all__. It must have a clear
  __str__ representation showing stage, entry_name, and category.

decor:
  categories: ["D", "I"]
  surfaces: ["D-002", "I-003", "I-005"]
  metadata:
    implementation-required: true

dependencies:
  required: []

acceptance:
  conditions:
    - "ShimLifecycleViolation is a subclass of RuntimeError"
    - "Fields: stage, entry_name, category, diagnostic are present and populated"
    - "ShimLifecycleViolation appears in __all__"
    - "str(exc) includes stage, entry_name, category"
    - "Importable: from chorais.execution.shim_lifecycle_bridge import ShimLifecycleViolation"
```

---

### X.8.7.2 — evaluate_shim_lifecycle_authoritative

```yaml
id: "X.8.7.2"
title: "evaluate_shim_lifecycle_authoritative function"
persona: "Implementer"
requires-fill: false
file: "chorais/execution/shim_lifecycle_bridge.py"

description: >
  Implement evaluate_shim_lifecycle_authoritative(entry, context) → list[dict].
  - Calls detect_shim_usage; if False, returns [].
  - Normalises stage to lowercase.
  - active → X8701 info diagnostic, returns [diag], no raise.
  - deprecated → X8702 warning diagnostic, returns [diag], no raise.
  - forbidden → X8703 error diagnostic, raises ShimLifecycleViolation(stage='forbidden', ...).
  - removed → X8704 error diagnostic, raises ShimLifecycleViolation(stage='removed', ...).
  - unknown stage → X8705 warning diagnostic, returns [diag], no raise.
  - Fallback path: X8708 warning, no raise (same as shadow X7708 but different code).
  The function must be in __all__.
  The shadow function evaluate_shim_lifecycle_shadow must remain UNCHANGED.

decor:
  categories: ["D", "I", "E"]
  surfaces: ["D-001", "D-004", "I-001", "I-002", "I-004", "I-005", "E-001"]
  metadata:
    implementation-required: true

dependencies:
  required: ["X.8.7.1"]

acceptance:
  conditions:
    - "evaluate_shim_lifecycle_authoritative is importable"
    - "active stage: returns info diagnostic X8701, no raise"
    - "deprecated stage: returns warning diagnostic X8702, no raise"
    - "forbidden stage: raises ShimLifecycleViolation with code X8703"
    - "removed stage: raises ShimLifecycleViolation with code X8704"
    - "unknown stage: returns warning diagnostic, no raise"
    - "shadow function evaluate_shim_lifecycle_shadow unchanged and non-raising"
    - "evaluate_shim_lifecycle_authoritative in __all__"
```

---

### X.8.7.3 — discovery.py authoritative integration

```yaml
id: "X.8.7.3"
title: "discovery.py authoritative integration"
persona: "Implementer"
requires-fill: false
file: "chorais/execution/discovery.py"

description: >
  Update both shim lifecycle call sites in discovery.py to use
  evaluate_shim_lifecycle_authoritative instead of evaluate_shim_lifecycle_shadow.
  Import ShimLifecycleViolation. Let the exception propagate naturally (do not swallow).
  Update the import block accordingly.

decor:
  categories: ["D"]
  surfaces: ["D-003"]
  metadata:
    implementation-required: true

dependencies:
  required: ["X.8.7.2"]

acceptance:
  conditions:
    - "Both call sites in discovery.py use evaluate_shim_lifecycle_authoritative"
    - "ShimLifecycleViolation is imported in discovery.py"
    - "evaluate_shim_lifecycle_shadow import removed from discovery.py (or kept for other uses)"
    - "No silent swallowing of ShimLifecycleViolation"
```

---

### X.8.7.4 — hub.py authoritative integration

```yaml
id: "X.8.7.4"
title: "hub.py authoritative integration"
persona: "Implementer"
requires-fill: false
file: "chorais/execution/hub.py"

description: >
  Update the shim lifecycle call site in hub.py (line ~1695) to use
  evaluate_shim_lifecycle_authoritative instead of evaluate_shim_lifecycle_shadow.
  Import ShimLifecycleViolation. Let the exception propagate naturally.
  Update the import block accordingly.

decor:
  categories: ["D"]
  surfaces: ["D-003"]
  metadata:
    implementation-required: true

dependencies:
  required: ["X.8.7.2"]

acceptance:
  conditions:
    - "Call site in hub.py uses evaluate_shim_lifecycle_authoritative"
    - "ShimLifecycleViolation is imported in hub.py"
    - "No silent swallowing of ShimLifecycleViolation"
```

---

### X.8.7.5 — compat/provider_registry_shim.py authoritative integration

```yaml
id: "X.8.7.5"
title: "compat/provider_registry_shim.py authoritative integration"
persona: "Implementer"
requires-fill: false
file: "chorais/execution/compat/provider_registry_shim.py"

description: >
  Update the shim lifecycle call site in compat/provider_registry_shim.py to use
  evaluate_shim_lifecycle_authoritative instead of evaluate_shim_lifecycle_shadow.
  Import ShimLifecycleViolation. Let the exception propagate naturally.
  Update the import block accordingly.

decor:
  categories: ["D"]
  surfaces: ["D-003"]
  metadata:
    implementation-required: true

dependencies:
  required: ["X.8.7.2"]

acceptance:
  conditions:
    - "Call site in compat/provider_registry_shim.py uses evaluate_shim_lifecycle_authoritative"
    - "ShimLifecycleViolation is imported in compat/provider_registry_shim.py"
    - "No silent swallowing of ShimLifecycleViolation"
```

---

### X.8.7.6 — Full test suite (unit + integration + golden)

```yaml
id: "X.8.7.6"
title: "Full test suite — unit, integration, golden"
persona: "Implementer"
requires-fill: false
files:
  - "tests/unit/test_shim_lifecycle_bridge_x87.py"
  - "tests/unit/test_shim_lifecycle_bridge_integration_x87.py"
  - "tests/unit/test_shim_lifecycle_bridge_golden_x87.py"

description: >
  Produce three test files covering the authoritative enforcement path:

  test_shim_lifecycle_bridge_x87.py:
    - TestShimLifecycleViolation: test exception fields, str, inheritance
    - TestAuthoritativeEvaluation: test all 5 stage cases + fallback + non-shim entry
    - TestShadowModeNonRegression: confirm shadow mode still works and does not raise

  test_shim_lifecycle_bridge_integration_x87.py:
    - TestDiscoveryAuthoritativeIntegration: confirm discovery raises ShimLifecycleViolation
    - TestHubAuthoritativeIntegration: confirm hub raises ShimLifecycleViolation
    - TestCompatShimAuthoritativeIntegration: confirm compat shim raises ShimLifecycleViolation

  test_shim_lifecycle_bridge_golden_x87.py:
    - TestGoldenAuthoritativeOutput: golden snapshots for each stage diagnostic output

decor:
  categories: ["D", "C"]
  surfaces: ["C-003", "I-001", "I-002"]
  metadata:
    implementation-required: true

dependencies:
  required: ["X.8.7.3", "X.8.7.4", "X.8.7.5"]

acceptance:
  conditions:
    - "All tests in test_shim_lifecycle_bridge_x87.py pass"
    - "All tests in test_shim_lifecycle_bridge_integration_x87.py pass"
    - "All tests in test_shim_lifecycle_bridge_golden_x87.py pass"
    - "Existing tests test_shim_lifecycle_bridge_x77.py, _integration_x77.py, _golden_x77.py all still pass"
    - "No test in the _x77 suite is broken by X.8.7 changes"
```

---

## Dependency Graph

```yaml
dependency-graph:
  nodes:
    - "X.8.7.1"
    - "X.8.7.2"
    - "X.8.7.3"
    - "X.8.7.4"
    - "X.8.7.5"
    - "X.8.7.6"
  edges:
    - "X.8.7.1 -> X.8.7.2"
    - "X.8.7.2 -> X.8.7.3"
    - "X.8.7.2 -> X.8.7.4"
    - "X.8.7.2 -> X.8.7.5"
    - "X.8.7.3 -> X.8.7.6"
    - "X.8.7.4 -> X.8.7.6"
    - "X.8.7.5 -> X.8.7.6"
  acyclic: true
  notes: >
    Sequential implementation: exception → function → 3 call sites (parallelizable) → tests.
```

---

## Persona Routing Summary

```yaml
persona-routing:
  implementer:
    - "X.8.7.1"
    - "X.8.7.2"
    - "X.8.7.3"
    - "X.8.7.4"
    - "X.8.7.5"
    - "X.8.7.6"
  architect: []
  hybrid: []
```

---

## Governance Notes

```yaml
governance:
  invariants:
    - "Shadow mode must not raise under any circumstances (I-001)"
    - "Authoritative mode must raise for forbidden and removed (I-002)"
    - "Exception fields must be complete (I-003)"
    - "Diagnostic codes X8701–X8705, X8708 in X87xx namespace (I-004)"
    - "All new public symbols in __all__ (I-005)"
  risks:
    - "R-001: Undiscovered call sites in dynamic imports"
    - "R-002: Test fixtures using forbidden/removed stages without expecting raise"
    - "R-003: Exception handling in discovery error hierarchy"
  mitigations:
    - "Full grep search of codebase to confirm 3 call sites only"
    - "Audit existing tests before escalating call sites"
    - "Let ShimLifecycleViolation propagate without swallowing"
```
