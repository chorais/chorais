# P6 Migration Inventory Re-Run — Operator Origin Surface Disposition

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P6 Burn-In Consolidation (P6-AC-4)
**Baseline:** `WS3-MIGRATION-INVENTORY.md` (accepted as the authoritative
disposition baseline by DEMO-AL:1-WS3-CLOSURE-01)
**Date:** 2026-11-24
**Method:** Static route-surface sweep — no code deleted, nothing rewritten
(DA-R2). Sources: live origin route introspection (33 distinct paths
enumerated from `create_sutarti_api`), `ROUTE_PERMISSIONS` +
`/api/security/policy` publication, `chorais/chorais/web/app.py` mounted
routers, Presence call sites. Cross-checked against live burn-in
observation (`P6-BURN-IN.json`, 19/19).

---

## 1. Changes Since the WS-3 Baseline

| Surface | WS-3 disposition | P6 disposition | Authority |
|---|---|---|---|
| `GET /api/runtime/plugins` (catalogue) | Not Yet Migrated (Category 3) | **MIGRATED — origin-served** as registry-derived catalogue (READ). Route + `ROUTE_PERMISSIONS` + policy surface simultaneously (P6-AC-2); live-verified `source=registry` | D-2 |
| `GET /api/runtime/plugins/{name}` (detail) | Not Yet Migrated | **Declined — Truthful 404**. No origin route; Presence renders UNKNOWN for plugin detail (catalogue-only registration in the loader). No detail surface is invented | D-2, Truthful 404 |
| `GET /api/runtime/background` (consumer side) | Not Yet Migrated — "port behind READ only if backed by real runtime state, else Unknown" | **RESOLVED — Unknown rendering**. No origin runtime surface exists; NO new surface authorised under P6 (would be scope expansion). `BackgroundJobsPanel` renders `<SurfaceUnknown>` on 404; origin returns honest `404 {"detail":"Not Found"}` (live-verified) | D-1 |
| Presence fetch convention | — | **NEW**: `SurfaceState<T>` (`data / unknown / unavailable / error`) + `<SurfaceUnknown>` component; documented in `presence/DESIGN.md` (implementation documentation, not a protected-area act) | P6-AC-3, Truthful 404 |

No other Category changed. Nothing was deleted from chorais web (verified:
`web/routes/runtime.py` still mounts its own `/background` and `/plugins`
surfaces); the transitional surface persists unchanged pending P7.

## 2. Re-Run Categories

### 2.1 Still Served From Chorais Web (transitional — unchanged, 9 groups)

Identical to the WS-3 baseline §1. Note for P7: chorais web's plugin
surface (`web/routes/runtime.py /plugins` + `web/plugins/endpoints.py`
orphan) is a **different model** from the origin catalogue — UI-schema +
live-channels from `plugin_ui_service` vs registry-derived projection.
Presence now consumes the origin model; the web model is superseded for
demonstration purposes and is a P7 retirement candidate, not a port.

### 2.2 Already Served From Presence/Sutarti (origin — grew by 1)

WS-3 baseline §2 plus:

| Route | Permission | Presence consumer |
|---|---|---|
| `GET /api/runtime/plugins` | READ | PluginsPanel (registry-derived catalogue), `lib/plugins/loader.ts` (catalogue-only registration), `lib/api/plugins.ts` |

Full origin path inventory re-verified by introspection: 33 distinct paths
including the auth plane and `/docs`* probes; every classified route
published at `GET /api/security/policy` (WS3-AC-5 posture maintained —
unit-verified).

### 2.3 Not Yet Migrated (reduced from 9 groups to 6)

| Surface | Disposition routing |
|---|---|
| Mesh topology/nodes surfaces (`web/mesh/endpoints.py`, unmounted even in web) | DEMO-AL:4 (renders Truthful UNKNOWN now) |
| `/api/mesh/chaos/*` (mounted, web only) | DEMO-AL:4 (renders Truthful UNKNOWN now) |
| Mesh telemetry/performance + WS mesh surfaces | DEMO-AL:4 |
| Performance/certification surfaces (unmounted anywhere) | DEMO-AL:4 with D6 gate |
| Stability surfaces (no web layer exists anywhere) | DEMO-AL:4 at earliest |
| OAuth flows (`/auth/login/{microsoft,google}` + callbacks) | **P7** — real capability, unexercised by the demonstration |

Removed from this category by P6 decisions: background jobs (D-1 Unknown
rendering), plugin catalogue (D-2 migrated), plugin detail (Truthful 404,
D-2).

### 2.4 Explicitly Not Ported (grew from 11 to 13 recorded items)

WS-3 baseline §4 plus:

| Item | Disposition | Reason |
|---|---|---|
| Background-jobs origin runtime surface | Not Created (not "not ported" — never existed on the origin) | D-1: no truthful runtime state surface exists; creation = scope expansion requiring separate authority. Panel renders Unknown |
| Plugin UI-schema / hot-reload / health / enabled state on the origin catalogue | Not Created | D-2: origin has NO plugin-runtime state; absent truth is omitted, never synthesised (live-verified zero synthetic fields) |

All prior WS-3 §4 dispositions re-affirmed unchanged: web-only view models
(`/api/runtime/story`, `/api/runtime/operator`), `web/plugins/endpoints.py`
duplicate, `/api/distributed/*` routing endpoints, mesh simulator, WS-1
security items, ~117 deferred call sites → **P7**, `envelope.caller_roles`
→ deferred, registry `INDEX.md` row → parked (Governance Preservation
Opportunity).

## 3. Re-Run Summary

```text
Still Served From Chorais Web:        9 surface groups (unchanged — DA-R2)
Already Served From Presence/Sutarti: 17 routes (+1) + 5 WS channels + auth plane
Not Yet Migrated:                     6 surface groups (was 9; 3 resolved by P6 decisions)
Explicitly Not Ported / Not Created:  13 items (was 11; 2 P6 dispositions recorded)
```

## 4. P7 Retirement Inputs (forwarded)

1. **Category-1 shrinkage status:** one origin absorption (plugin
   catalogue); two consumer-side resolutions (background, plugin detail).
   Chorais web's residual responsibility unchanged in code, but Presence
   now has NO runtime dependency on web's plugin/background surfaces — the
   wire-dependency count on the transitional surface has reduced further.
2. **Superseded model:** web plugin UI-schema model is superseded by the
   origin registry catalogue for demonstration purposes → retirement (not
   port) candidate.
3. **OAuth flows:** port-to-origin or record-retirement decision at P7.
4. **~117 deferred call sites + `envelope.caller_roles`:** unchanged, P7.
5. **Unknown-rendering coverage:** the `SurfaceState` convention is wired
   for the P6 exemplars (background, plugins, plugin detail, mesh).
   Remaining DEMO-AL:4-targeted Presence pages (chaos, performance,
   stability, telemetry) still need the convention applied before P6
   burn-in closure or at DEMO-AL:4 — recorded as follow-through
   (P6-W3b), truthful 404s in the interim.
