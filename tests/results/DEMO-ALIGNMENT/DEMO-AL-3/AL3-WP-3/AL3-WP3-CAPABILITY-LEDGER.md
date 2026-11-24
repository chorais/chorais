# AL3-WP-3 — Capability Ledger (AL3-P12)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Gate:** AL3-P12 Capability Non-Regression — every action records
Capability Before / Capability After / Net Change; any REDUCED finding
suspends delegated completion authority and returns the matter to
Authority review.

---

## 1. Ledger Entries

### L-A — Governed Token Mechanism (Stream A)

| Field | Value |
|---|---|
| Capability Before | CLI could not authenticate to authority-controlled endpoints; docs qualified around the gap |
| Capability After | Governed API-token mechanism implemented (`/auth/token`, `/auth/token/revoke`, bearer enforcement, CLI `login`/`logout`); docs aligned |
| Net Change | **IMPROVED** |
| Evidence | `AL3-WP3-TOKEN-MECHANISM.md`; 17 unit tests; x146/x27 suites pass |

### L-B — Chord Evidence Parity (Stream B)

| Field | Value |
|---|---|
| Capability Before | `chord run` produced no persisted runtime evidence; CLI docs advertised ghost flags |
| Capability After | DPI-aligned run-evidence artefacts persisted by default and visible through the provenance surface; docs truthful |
| Net Change | **IMPROVED** |
| Evidence | `AL3-WP3-CHORD-EVIDENCE-PARITY.md`; 10 unit tests; 7 fastlane tests |

### L-C — AL4 Presentation Consumers (Stream C)

| Field | Value |
|---|---|
| Capability Before | Telemetry and performance AL4 surfaces had no SPA consumer; the performance page could only render UNKNOWN against a dead endpoint |
| Capability After | `/telemetry` page consuming the runtime telemetry surface; `/performance` page consuming the runtime-evidence surface with the unavailable register visible; dead zero-caller write-method stubs removed |
| Net Change | **IMPROVED** |
| Evidence | `AL3-WP3-PRESENTATION-CONSUMERS.md`; build passes; guard suites pass |

Sub-entry L-C2 (dead-method removal under AL3-P8):

| Field | Value |
|---|---|
| Capability Before | `PerformanceAdapter.recordMetric` / `clearMetrics` targeted `/api/mesh/performance/metrics` POST/DELETE — an endpoint never served by the operator origin; zero callers |
| Capability After | Methods removed from the presentation adapter |
| Net Change | **UNCHANGED** |
| Preservation test (AL3-P8) | "Will the platform be less capable?" — NO: the methods could never succeed against a non-existent endpoint; no runtime capability, surface, or historical estate affected. File history retains the code. |

### L-D — MeshPropagation Disposition (Stream D)

| Field | Value |
|---|---|
| Capability Before | `sutarti/mesh/clustering.py::MeshPropagation` estate unmounted, undeployed |
| Capability After | Estate retained in place, provenance recorded, future-reconsideration preserved |
| Net Change | **UNCHANGED** |
| Evidence | `AL3-WP3-MESHPROPAGATION-DISPOSITION.md` |

---

## 2. Ledger Summary

```text
IMPROVED    3   (L-A, L-B, L-C)
UNCHANGED   2   (L-C2, L-D)
REDUCED     0
```

No entry records REDUCED. The AL3-P12 escalation rule was not triggered.

---

## 3. Non-Regression Conclusion

```text
Post-WP3 Capability >= Pre-WP3 Capability
```

Every affected domain (CLI authorisation, chord evidence, telemetry
presentation, performance presentation, mesh propagation estate) ends the
work package at least as capable as it began, with two domains strictly
improved in capability and one improved in evidence quality.
