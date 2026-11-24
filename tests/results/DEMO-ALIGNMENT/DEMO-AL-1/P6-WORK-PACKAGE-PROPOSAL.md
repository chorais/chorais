# P6 Work Package Proposal — Burn-In Consolidation

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Package:** CAND-0146 P6 (Burn-In Consolidation) — prepared as WS-6 work stream, following WS-1/WS-3 pattern
**Status:** PROPOSAL — submitted for authority direction before execution. Nothing herein self-authorises implementation.
**Date:** 2026-11-24
**Authority basis:** DEMO-AL:1-WS3-CLOSURE-01 (session-log §19): "Execution is authorised to proceed into P6 planning and consolidation activities." Decision candidates named: Runtime Background Jobs, Plugin Surfaces, Presence Dependencies, Unknown Rendering Strategy. Baseline: `WS3-MIGRATION-INVENTORY.md` (accepted as authoritative disposition baseline).

---

# 1. Purpose

To prove the consolidated operator origin is **sufficient for the
demonstration** — not to build additional layers. P6 resolves every remaining
Presence-origin dependency to one of exactly two truthful outcomes:

```text
Served truthfully from the origin
    (backed by Runtime / Governance / Evidence — D4)

Rendered explicitly as Unknown / Unavailable
    (first-class state — DA-P1)
```

No third outcome exists. A fabricated payload is prohibited.

Per the determination's Truthfulness Assessment, the posture is bound:

```text
404                 → Truthful
Fabricated Payload  → Not Truthful
Unknown             → Preferable to fabricated certainty
```

---

# 2. Scope Boundary (AD-DA-02 admission rule)

Every P6 work item maps to: Truthfulness Correction / Alignment Correction /
Readiness Improvement / Evidence Generation / Governance Preservation.

**Excluded from P6 (default deny):**

- Mesh, chaos, telemetry, performance, stability, certification capability
  wiring — classified DEMO-AL:4 by the inventory and confirmed by authority's
  Migration Inventory Assessment. Under P6 these surfaces may receive ONLY
  truthful Unknown rendering (via P6-W3), never capability porting.
- The ~117 off-origin call sites, OAuth flow disposition, chorais-web
  retirement mechanics — P7 territory.
- Any new capability, any platform expansion.

Priority order in conflict: Truthfulness > Governance > Evidence >
Readiness > Convenience.

---

# 3. Proposed Work Items

## P6-W1 — Runtime Background Jobs decision
**Inventory item:** `GET /api/runtime/background` (consumed by
`BackgroundJobsPanel` + `routes/background`; 404 on origin, observed §14).

**Findings from verification:** the sutarti runtime exposes NO background-job
state surface. The chorais-web endpoint reads web-process view models with no
origin equivalent.

**Proposed disposition:** Unknown Rendering (Option B). The panel and page
render an explicit "background job state unavailable" truthful state. No
route ported; no fabricated job list.

**Alternative requiring separate authorisation (Option A):** define a REAL
background/execution-state surface on the origin derived from the runtime's
actual execution records. Rejected for P6 default: it is new surface design
(capability shape), beyond consolidation scope. If authority wishes the
demonstration to show background activity, route it through the existing
truthful `executions` live channel already served on the origin.

## P6-W2 — Plugin Surfaces decision
**Inventory item:** `GET /api/runtime/plugins` + `/{name}` (consumed by
`PluginsPanel` + `lib/plugins/loader.ts`; 404 on origin).

**Findings from verification:** the sutarti runtime has no plugin-UI service.
However, the origin's merged registry (the same load that powers
`/api/registry/inspect`) genuinely contains a **`plugins` namespace** —
runtime-derived truth, Category A/B under D4.

**Proposed disposition:** Option C — serve a READ-gated
`GET /api/runtime/plugins` from the origin derived from the registry's
`plugins` namespace (the truthful catalogue of registered plugins), and
render plugin detail (per-plugin UI service, hot-reload) as Unknown where no
runtime truth exists. Requires: route added to `ROUTE_PERMISSIONS` + policy
surface together (WS3-AC-5 invariant), unit coverage, and the loader's
hot-reload path degraded gracefully to Unknown.

**Alternative (Option B):** Unknown render for the whole panel if authority
prefers zero surface growth in P6. Decision requested.

## P6-W3 — Unknown Rendering Strategy
The structural deliverable. A Presence-wide convention, implemented once:

- A shared typed result wrapper + UI state for API results:
  `data | unknown(reason) | unavailable(status)` — no bare error toasts, no
  perpetual spinners, no fabricated placeholders.
- Applied to every Presence surface hitting a non-served endpoint
  (background, plugins detail, mesh, chaos, performance, stability,
  certification, `WS /api/chaos/events`).
- Documented in `presence/DESIGN.md` so the convention outlives the tranche.

This is "the architecture no longer enables fabrication" made concrete: a
404 on the origin produces a designed Unknown state, deterministically.

## P6-W4 — Consolidated operator-path burn-in
One harness (`P6-BURN-IN.py`, WS-1/WS-3 pattern) exercising the full
governed chain on a dedicated port:

```text
login → role resolution → authorised observation (summary, artifacts,
registry, personas, clusters) → live channel (executions) → EXECUTE
(real run + trace hash) → policy introspection → negative path
(viewer denies) → Unknown-path probes (404 endpoints → designed responses)
```

Consolidates WS-1 (identity) + WS-3 (authority) posture into a single
re-runnable demonstration-readiness receipt.

## P6-W5 — Residual inventory re-run + retirement-readiness inputs
After W1/W2 dispositions land: re-run the Category 1 sweep, record chorais-web
shrinkage, and emit the "must-keep / retire / redirect" input list for P7.
No retirement actions (P7's act).

---

# 4. Proposed Acceptance Criteria

| Criterion | Statement |
|---|---|
| P6-AC-1 | Every Presence surface resolves to served-truthful OR designed-Unknown on the origin; no surface requests or renders a fabricated payload |
| P6-AC-2 | Any route ported under P6 (W2 if approved) is added to `ROUTE_PERMISSIONS` and the served policy map together; `/api/security/policy` remains the single published posture |
| P6-AC-3 | The Unknown Rendering Strategy is implemented, documented, and demonstrated live (at least one panel rendering Unknown from a real 404) |
| P6-AC-4 | Consolidated burn-in passes on a dedicated harness port covering the full governed operator path incl. Unknown-path probes |
| P6-AC-5 | Migration inventory refreshed; chorais-web residual shrinkage recorded with P7 disposition inputs |
| P6-AC-6 | Evidence package emitted (Runtime / Configuration / Operator / Governance), incl. refreshed session-log records |

---

# 5. Governance Conditions

- Executed under AD-DA-01 (pre-promotion execution authority). No ADR act.
  CAND-0146 remains DRAFT; promotion DEFERRED.
- DA-R2 sequence respected: Add → Validate → Burn-In → Retire. Nothing
  deleted in P6; chorais web untouched except by observation.
- Protected areas (docs/adr, docs/design, docs/architecture) untouched.
- `presence/DESIGN.md` amendment is implementation documentation, not a
  protected-area act — flagged for transparency.

---

# 6. Decisions Requested From Authority

```text
D-1  P6-W1 disposition:  Option B (Unknown render)  [proposed default]
     or Option A (new truthful background-state surface — scope growth)

D-2  P6-W2 disposition:  Option C (registry-derived plugin catalogue,
     READ-gated, detail as Unknown)  [proposed]
     or Option B (whole-panel Unknown render)

D-3  P6-AC set confirmation or amendment

D-4  Confirmation that DEMO-AL:4 surfaces receive Unknown rendering
     within P6-W3 only, with zero capability wiring
```

Upon authority direction, execution follows the WS-1/WS-3 pattern:
implementation → evidence (`P6-EVIDENCE.md`) → burn-in under a dedicated
directive → closure determination draft.
