# AL4-HOUSEKEEPING — Residual Dispositions (AL4-WP-5 parallel track)

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **Authority:** AL4-WP-5-COMMISSION-01 §6
**Rule:** housekeeping removes residuals only; no new capability introduced.
**Status:** COMPLETE

---

## HK-1 — Distributed Routing Residual

**Target:** `chorais/runtime/distributed_routing_endpoints.py`

**Findings (verified before action):**

- Zero importers in the live tree and the test suite — the router was never
  mounted on any origin.
- Unimportable as written: it imports `chorais.runtime.distributed_planner`
  and `chorais.runtime.distributed_scheduler`, neither of which exists in
  the live tree (both survive only under `archive/P7/distributed-concepts/`).
- Matches the recorded R-8 defect (AD-AL4-WP2-REVIEW-01): "valid programme
  residual, not a blocker".

**Disposition: ARCHIVE** — moved (git-tracked rename, history preserved) to:

```
archive/DEMO-ALIGNMENT/chorais/runtime/distributed_routing_endpoints.py
```

Provenance preserved: original path recoverable from git history; the
archive copy retains its CEIT-2.7.1 header. The related live modules
`distributed_routing.py`, `distributed_consistency.py`,
`distributed_envelope_propagation.py`, `distributed_determinism_scoring.py`
were checked: `distributed_consistency` is live-imported
(`chorais/runtime/__init__.py`) and test-covered — **retained estate**, out
of HK-1 scope. No recovery executed.

## HK-2 — Dormant Stability Surfaces

**Target:** `presence/src/routes/stability/*` (6 pages: envelope,
envelope/[subsystem], consistency, drift, slo, manifest)

**Findings:**

- Every page fetches `/api/stability/*` paths; no live origin serves any
  (verified by repo-wide scan) — all render truthful-unknown via the
  `fetchSurfaceState` 404 discipline (P6 D-4).
- Pages advertise nothing: they show Unknown state, never synthetic data.
- The rich stability adapter (`$lib/stability/adapter.ts`) already lives in
  `archive/DEMO-ALIGNMENT/presence/src/lib/stability/`; the live pages use
  inline fetches, not the archived adapter.
- Sidebar still links the five stability pages (dormant navigation to
  truthful-unknown views).

**Disposition: RETAIN · ROUTE TO FUTURE RECOVERY**

Rationale: removal would simplify the tree but destroy truthful-unknown
presentation work the Authority may want when stability-envelope recovery
occurs (archived P7 concept, redesign disposition R-6 — the pages would be
redesigned against ratified topology authority, not revived). They are
truthful today and cost nothing. Recorded as a recovery candidate requiring
a future commission with binding preconditions (topology-authority
alignment, real envelope producers). No synthetic backend authorised — none
introduced.

## HK-3 — Residual Inventory (reconciled remaining deferred surfaces)

| Residual surface | State | Owner / destination |
|---|---|---|
| Dormant stability pages (`/stability/*`) | truthful-unknown, retained | future stability-recovery commission (see HK-2) |
| Dormant performance pages (`/performance`, `/performance/[node]`, `/performance/certification`) | truthful-unknown (fetch archived-shape `/api/mesh/performance/dashboard`, unserved) | successor presentation decision — new SPA page consuming `GET /api/performance/summary` evidence shape, or contract redesign; recorded in AL4-WP5-DESIGN.md §5 |
| `/api/mesh/nodes/{nodeId}` node-detail fetch (SPA mesh/[node]) | truthful-unknown; no node-detail producer | DEMO-AL:4 candidate (needs runtime producer decision) |
| SPA `MeshAdapter.updateTopology` POST helper | client-side code, no origin endpoint (403/405) | AL:2 REMOVE-class narrative-hygiene candidate |
| Chaos surfaces (`/api/mesh/chaos/stats` pinned absent; chaos pages) | DEFERRED with binding preconditions (R-6: labelled simulation) | DEMO-AL:4 chaos commission |
| Stress surfaces | DEFERRED (real-load pathways preferred, R-7) | DEMO-AL:4 stress commission |
| `sutarti.cluster` unmounted estate | unmounted, recognised (R-7) as strongest truthful distributed candidate | future dedicated commission |
| Archived concept estates (planner, scheduler, envelope propagation, provider certification) | ARCHIVED — design inputs only (R-2/R-6) | inform future redesign; never recovery targets |
| Telemetry engine estate | real code, not wired to origin; declared not-wired at surface | future wiring decision (needs engine-runtime reachability) |

No residual above is a blocker to tranche progression; all possess recorded
destinations.
