# AL4-WP-4 Completion Record — Runtime-Derived Fabric Surface

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:4 Capability Alignment
**Work Package:** AL4-WP-4
**Authority Basis:** AL4-WP-4-COMMISSION-01 · AD-AL4-WP2-REVIEW-01 · FM-M7
**Status:** COMPLETE (FM-M7 delegated completion, COMMISSION-01 §9)

---

## 1. Execution Summary

The first truthful fabric surface is established. The operator origin now
serves `GET /api/mesh/topology` — a runtime-derived, READ-governed topology
payload whose authority is the serving `SutartiRuntime` (ratified R-3) — and
the SPA mesh page consumes it through its existing truthful-unknown fetch
path.

Delivered:

- `sutarti/web/topology.py` (NEW): stateless runtime derivation; unknown for
  every producer-less field; declared `unavailable` register.
- `GET /api/mesh/topology` wired READ-governed; published in
  `ROUTE_PERMISSIONS` / `/api/security/policy`; no POST anywhere.
- Mesh page amendments: refreshed SurfaceUnknown detail; new Unknown health
  stat so health stats reconcile with node totals.
- SPA bundle refreshed (`presence` build → `chorais/web/static`).
- New AC-named suite (30 tests) + P6 pin superseded with authority citation.

Explicitly not done (per commission non-scope): no simulator recovery, no
synthetic node/topology creation, no trust scoring, no routing-flow
visualisation, no distributed execution recovery, no latency/certification
overlays, no POST surface, no archived skin revival.

## 2. Acceptance Outcome

```
AL4-FABRIC-AC-1  PASS
AL4-FABRIC-AC-2  PASS
AL4-FABRIC-AC-3  PASS
AL4-FABRIC-AC-4  PASS
AL4-FABRIC-AC-5  PASS
AL4-FABRIC-AC-6  PASS
AL4-FABRIC-AC-7  PASS
AL4-FABRIC-AC-8  PASS
AL4-FABRIC-AC-9  PASS
AL4-FABRIC-AC-10 PASS
```

No exception trigger fired. Under AL4-WP-4-COMMISSION-01 §9 the executor
records:

```
AL4-WP-4 STATUS = COMPLETE
```

## 3. Verification Outcome

- Primary suite: 30 passed (`AL4-WP4-test-output.txt`)
- Inherited invariants (WS-3, WP-1, DPI, P6, WP-4): 109 passed
  (`AL4-WP4-inherited-invariants-output.txt`)
- SPA build: success; bundle refresh churn disclosed.

## 4. Disposition State After AL4-WP-4

| Capability | State |
|---|---|
| Governance & Provenance (D7 / DPI-WP-1) | COMPLETE — authoritative surface |
| Telemetry & Monitoring (AL4-WP-1) | COMPLETE — truthful aggregation live |
| Fabric / Mesh Topology (AL4-WP-4) | **COMPLETE — first truthful fabric surface** |
| Performance (DEMO-AL:4) | DEFERRED — evidence-derived only, preconditions binding |
| Chaos (DEMO-AL:4) | DEFERRED — labelled-simulation required; `/api/mesh/chaos/stats` remains pinned absent |
| Stress (DEMO-AL:4) | DEFERRED — real-load pathways preferred |
| Distributed execution estate (D1) | RETIRED — archived; `sutarti.cluster` noted by R-7 as future candidate for a dedicated commission |

## 5. Programme Position

```
DEMO-AL:1   CLOSED
DEMO-AL:2   CLOSED
DPI-WP-1    CLOSED
DEMO-AL:4   OPEN
  AL4-WP-1  COMPLETE (committed b7885d44)
  AL4-WP-2  COMPLETE (assessment bundle)
  AL4-WP-4  COMPLETE (this record)
DEMO-AL:3   NOT OPENED
DEMO-AL:5   NOT OPENED
```

## 6. Successor Direction

Per the ratified recovery sequence (Telemetry → Mesh → Performance → Chaos →
Stress), the next DEMO-AL:4 candidates are:

1. **Performance recovery** — derived exclusively from recorded runtime
   evidence; no mock/synthetic metrics (R-5).
2. **Chaos recovery** — carefully-labelled simulation with visible
   distinction between simulated events, observed events and measured
   outcomes (R-6).
3. **Stress recovery** — real-load execution paths preferred (R-7).

Each requires its own commissioning act satisfying its binding preconditions
before recovery execution. Alternatively the tranche may proceed to a
DEMO-AL:4 completion bundle if the Authority judges remaining recovery
scope better deferred.

## 7. Commit Note

The AL4-WP-4 estate is uncommitted in the working tree, alongside the
AL4-WP-2 assessment bundle. Recommended commit split (subject to Authority
instruction):

1. `AL4-WP-2 assessment bundle` (docs only)
2. `AL4-WP-4 runtime-derived fabric surface` (code + tests + SPA + evidence
   bundle + session log; includes static-bundle refresh)
