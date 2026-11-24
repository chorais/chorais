# AL4-WP-4 Evidence Package — Runtime-Derived Fabric Surface

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:4 Capability Alignment
**Work Package:** AL4-WP-4
**Status:** COMPLETE

---

## 1. Implementation Evidence

| Artefact | Change | Evidence |
|---|---|---|
| `sutarti/web/topology.py` | NEW — runtime-derived topology derivation (`build_topology`) | source-scan tests (AC-2/AC-3/AC-8) |
| `sutarti/web/api.py` | `GET /api/mesh/topology` route wired with `require_permission(Permission.READ)`; module docstring route register updated | AC-5 tests; inherited authorisation suite green |
| `sutarti/web/authorisation.py` | `("GET", "/api/mesh/topology"): Permission.READ` added to published `ROUTE_PERMISSIONS` | policy publication test (AC-5) |
| `presence/src/routes/mesh/+page.svelte` | SurfaceUnknown detail refreshed; Unknown health stat added (stats reconcile with total) | WP4-C |
| `chorais/web/static/_app/**` | SPA bundle refresh from `npm run build` (adapter-static → `chorais/web/static`) | disclosed churn |
| `tests/unit/test_sutarti_fabric_surface_al4wp4.py` | NEW — 30 tests asserting AL4-FABRIC-AC-1..10 by name | 30 passed |
| `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py` | `/api/mesh/topology` pin superseded with authority citation; chaos/stats pin retained | 109-test inherited run green |

No archived implementation was reinstated. No deferred estate (chaos, stress,
telemetry-recovery beyond WP-1, distributed execution) was modified.

## 2. Verification Evidence

### 2.1 Primary suite (AC-1..10 by name)

```
tests/unit/test_sutarti_fabric_surface_al4wp4.py
30 passed, 86 warnings in 4.95s   (exit 0)
```

Full output: `AL4-WP4-test-output.txt`

### 2.2 Inherited invariants (AL4-FABRIC-AC-9)

```
tests/unit/test_sutarti_operator_authorisation_x146.py   (WS-3 unified
        authorisation incl. no-unclassified-route policy integrity)
tests/unit/test_sutarti_telemetry_surface_al4wp1.py      (AL4-WP-1)
tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py (DPI-WP-1)
tests/unit/test_sutarti_p6_surface_truthfulness_x146.py  (P6 truthful-unknown)
tests/unit/test_sutarti_fabric_surface_al4wp4.py         (AL4-WP-4)

109 passed, 305 warnings in 59.26s   (exit 0)
```

Full output: `AL4-WP4-inherited-invariants-output.txt`

WS-1, WS-3, P6 and DPI invariants remain passing (AL4-FABRIC-AC-9 PASS).

### 2.3 P6 baseline supersession (declared variance)

`test_absent_capabilities_are_not_served[/api/mesh/topology]` previously
passed by asserting the endpoint 404s (P6 D-4: mesh deferred to DEMO-AL:4).
AL4-WP-4 commissions exactly this surface, so the pin was updated — the
route is now proven served, READ-governed and truthful by
`test_sutarti_fabric_surface_al4wp4.py`. `/api/mesh/chaos/stats` remains
pinned as absent (chaos recovery deferred with binding preconditions).
This is a commission-sanctioned baseline change recorded here for
provenance (PH4-AC-1 discipline carried forward).

### 2.4 Burn-in summary

| Run | Result |
|---|---|
| Targeted new suite (iterative development) | 30 passed (after one convergence-assert fix) |
| Targeted inherited invariants | 1 expected P6 pin failure → superseded → 109 passed |
| SPA build (`presence/ npm run build`) | success, static written to `chorais/web/static` |

All failures encountered are recorded above; none remain.

## 3. Provenance Trail (PH4-AC-1 discipline)

- Commissioning authority: AL4-WP-4-COMMISSION-01
- Ratified constraints: AD-AL4-WP2-REVIEW-01 (R-3 topology authority, R-4
  narrow fabric proven, R-5 rich fabric rejected), MP-1..MP-6
- Predecessor evidence: AL4-WP-2 assessment bundle (this directory's
  sibling `AL4-WP-2/`)
- Session record: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-4/session-log.md`

## 4. Residuals Recorded

- `/api/mesh/nodes/{nodeId}` (SPA node detail) remains a truthful-unknown
  surface — no node-detail producer exists; explicitly out of scope.
- No routing edges, posture, trust, certification, fastlane, provenance or
  port producers exist; all are declared in the topology `unavailable`
  register rather than invented.
- The SPA `MeshAdapter.updateTopology` POST helper remains client-side code
  with no origin endpoint (403/405); recovery/removal of that helper is a
  future narrative-hygiene candidate (AL:2 REMOVE-class discipline).
