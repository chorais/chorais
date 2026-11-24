# WS-3 Migration Inventory — Operator Origin Surface Disposition

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Stream:** WS-3 — CAND-0146 P3 (Unified Authorisation Layer)
**Status:** Evidence annex to the WS-3 Closure Determination Draft; prepared per authority direction ("prepare a concise inventory: Still Served From Chorais Web / Already Served From Presence/Sutarti / Not Yet Migrated / Explicitly Not Ported").
**Date:** 2026-11-24
**Method:** Static route-surface sweep — no code modified, nothing deleted (DA-R2). Sources: `chorais/chorais/web/app.py` (mounted routers); `chorais/sutarti/web/api.py` + `ROUTE_PERMISSIONS` in `chorais/sutarti/web/authorisation.py` (authoritative origin; published as data at `GET /api/security/policy`); Presence SPA call sites under `presence/src/` (`lib/api/*`, `lib/mesh|chaos|performance|stability|live/*`, `routes/**`); grep verification of `include_router`/registration calls for orphan determination.

---

## 1. Still Served From Chorais Web (transitional surface — mounted in `chorais/web/app.py`)

| Surface | Source module | Notes |
|---|---|---|
| `GET /api/runtime/{summary,story,artifacts,operator,background,plugins}` | `web/routes/runtime.py` | `summary` and `artifacts` are now ALSO served truthfully from the origin (Category 2). `story`/`operator` are web-only view models not consumed by Presence (see §4). `background`/`plugins` are consumed by Presence but absent on the origin (see §3). |
| `GET /api/health`, `GET /api/ready` | `web/routes/health.py` | Reachability probes; origin serves equivalents. |
| `POST /auth/login`, `POST /auth/logout`, `GET /auth/me` | `web/auth/endpoints.py` | Foreign session store — cause of burn-in finding B-1; vite proxy no longer routes here (WS-1 §8.1). |
| `GET /auth/login/{microsoft,google}`, `GET /auth/callback/{microsoft,google}` | `web/auth/endpoints.py` + `auth/providers/*` | Real OAuth capability; not exercised by the demonstration login flow (see §4 disposition). |
| `POST /api/mesh/stress/*` (`scenarios/{load,latency,resource}`, `…/{id}/run`, `GET scenarios`, `results`, `stats`) | `stress/stress_endpoints.py` | Mounted on chorais web only. |
| `/api/mesh/chaos/*` (`scenarios/{node,routing,provenance,certification,fastlane}`, `…/{id}/run`, `GET scenarios[/{id}]`, `results[/{id}]`, `stats`, `DELETE scenarios`, `DELETE reset`) | `chaos/chaos_endpoints.py` | Mounted on chorais web only; Presence chaos adapter calls it → 404 on the origin (§3). |
| `WS /ws/live`, `GET /api/live/{channel}` | `web/live/routes.py` | Truthful-but-idle duplicate: no publishers in the web process (AP-1). The origin serves the authoritative channel via `SutartiLiveBridge`. |
| SPA static mount `/` | `web/app.py` | Presence is served from the origin per consolidation; web's static mount is transitional. |

---

## 2. Already Served From Presence/Sutarti (authoritative origin — `ROUTE_PERMISSIONS`, WS3-AC-5-published)

| Route | Permission | Presence consumer |
|---|---|---|
| `GET /api/security/policy` | READ | (evidence surface — posture inspection) |
| `GET /api/runtime/summary` | READ | RuntimeSummaryPanel, operator page, dashboard |
| `GET /api/runtime/artifacts`, `GET /api/runtime/artifacts/{name}` | READ | ArtifactsPanel (incl. content modal) |
| `GET /api/live/{channel}` | READ | LiveClient polling fallback |
| `GET /api/personas`, `GET /api/clusters` | READ | personas page (selection / cluster run) |
| `GET /api/registry/inspect`, `/local`, `/distributed` | READ | providers page (registry inspect) |
| `GET /api/observe`, `GET /api/presence`, `GET /api/presence/cluster`, `GET /api/presence/nodes[/{id}]`, `GET /api/presence/health`, `GET /api/presence/observability` | READ | presence/observability views (HITL-2 REST) |
| `GET /api/cluster/list`, `GET /api/diagnostics` | READ | cluster/diagnostic views |
| `GET /api/health`, `GET /api/ready` | (exempt probes) | reachability |
| `POST /api/execute` | EXECUTE | personas page Ask/run; operator origin |
| `POST /api/cluster/proxy` | EXECUTE | proxied runtime execution |
| `POST /api/cluster/join`, `POST /api/cluster/leave` | CONFIGURE | topology mutation |
| `POST /api/registry/export`, `POST /api/registry/merge` | CONFIGURE | registry-tier mutation |
| `POST /api/shutdown` | ADMIN_ACTION | availability mutation |
| `WS /ws/live` | READ (subscription enforced in live manager) | dashboard/operator live feed |
| `WS /ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster` | (auth-gated handshake) | `lib/live/{presence,observability,registry,cluster}_ws.ts` |

Auth plane: `POST /auth/login`, `POST /auth/logout`, `GET /auth/me` (Presence wire contract preserved). Serving of the Presence SPA itself from the consolidated origin per CAND-0146 D2/D3.

---

## 3. Not Yet Migrated (defined and consumed or demonstrable — not on the origin)

| Surface | Where defined | Presence consumer | Origin behaviour | Disposition routing |
|---|---|---|---|---|
| `GET /api/runtime/background` | `web/routes/runtime.py` (mounted, web only) | `BackgroundJobsPanel`, `routes/background` | 404 (observed live, session-log §14) | **P6 decision**: port behind READ only if backed by real runtime state, else panel renders Unknown — no fabricated job list (D4). |
| `GET /api/runtime/plugins`, `GET /api/runtime/plugins/{name}` | `web/routes/runtime.py` (mounted, web only) | `PluginsPanel`, `lib/plugins/loader.ts` | 404 | **P6 decision**, same D4 rule. |
| `GET /api/mesh/topology[/{id}]`, `GET /api/mesh/nodes…`, `POST /api/mesh/topology` | `web/mesh/endpoints.py` — **unmounted even in chorais web** (orphan there too) | `lib/mesh/adapter.ts`, mesh pages | 404 (§14) | **DEMO-AL:4 Capability Alignment** (mesh recovery), only where backed by real runtime topology. |
| `/api/mesh/chaos/*` | `chaos/chaos_endpoints.py` (mounted, web only) | `lib/chaos/adapter.ts`, chaos pages | 404 (§14) | **DEMO-AL:4**, gated on real chaos-engine wiring. |
| `WS /api/mesh/telemetry/ws`, `POST /api/mesh/telemetry/events/*`, `/api/mesh/performance/*` | `web/mesh/{live_ws,telemetry_endpoints,performance_endpoints}.py` — unmounted | `lib/live/mesh_ws.ts`, `lib/performance/adapter.ts` | absent | **DEMO-AL:4**. |
| `/api/performance/certification/*`, `/api/performance/{load,stress}/test`, `/api/performance/dashboard`, `/api/performance/profiles…` | `performance/certification_endpoints.py` — unmounted anywhere | `lib/performance/certification_adapter.ts` | absent | **DEMO-AL:4 with D6 gate**: certification views may derive ONLY from recorded evidence / governed determinations / actual runtime results; synthetic certification states prohibited. If that cannot be met, render Unknown and do not port. |
| `/api/stability/*` (envelope, slo, drift, distributed-consistency) | **No web layer exists anywhere.** Runtime logic exists (`runtime/distributed_consistency.py`, `runtime/stability_envelope_drift_detection.py`, `distributed/stability_envelope_propagation.py`) but no endpoints module defines these paths | `lib/stability/adapter.ts`, `routes/stability/*` | absent | **DEMO-AL:4 at earliest**; until a real web layer exists, stability pages must render Unknown/absent — not placeholder data (DA-P1, D4). |
| `WS /api/chaos/events` | **no backend route exists anywhere** (chaos router is HTTP-only) | `routes/darkmode/runtime` | connection failure | **DEMO-AL:4** or retire the orphaned client usage. |
| OAuth flows (`/auth/login/{provider}`, `/auth/callback/{provider}`) | `web/auth/endpoints.py` (mounted, web only) | `lib/api/auth.ts` (`startOAuthFlow`) | absent | Real capability; not exercised by the demonstration. Disposition at **P7** (port to origin or record retirement). |

---

## 4. Explicitly Not Ported (recorded, nothing deleted — DA-R2)

| Item | Disposition | Reason |
|---|---|---|
| `GET /api/runtime/story`, `GET /api/runtime/operator` (web-only view models) | Not Ported (recommended) | Presence's operator surface now consumes the real `executions` live channel + `/api/runtime/summary` from the origin; these web view models are superseded. |
| `web/plugins/endpoints.py` duplicate plugin surface (`/api/runtime/plugins…` + audit logger) | Not Ported | Unmounted orphan; the mounted plugin routes come from `routes/runtime.py`. Parallel model — not carried. |
| `web/api/routing_endpoints.py` (`/api/distributed/{nodes,plan,execute,provenance,status}`) | Not Ported (recommended) | Defined, never mounted; `runtime/distributed_routing_endpoints.register_routing_endpoints` is never called. No origin enforcement path exists. |
| `simulator/mesh_endpoints.py` (`/api/mesh/simulator/*`) | Not Ported (recommended) | Not mounted anywhere; simulation surface, not operator capability. |
| WS-1 not-ported security items (recap, `WS1-EVIDENCE.md` §4) | Not Ported | Literal-`"token"` CSRF protector; email-login placeholder; orphaned per-session-hash CSRF; orphaned middlewares with cookie-flag drift; dual rate-limit implementations; hollow session stub. |
| ~117 signature-broken off-origin call sites (`enforce_permission(envelope, "STRING")`) | DEFERRED → **P7 Surface Retirement** | Authority Ruling 3: repairing an authority path that will be retired = porting the unneeded. |
| `envelope.caller_roles` retirement (D9) | DEFERRED | Distributed surface, off-origin; no origin enforcement depends on it. |
| Registry `INDEX.md` DEMO-ALIGNMENT row | PARKED | Governance Preservation Opportunity; touched at next registry-affecting act per authority. |

---

## 5. Inventory Summary

```text
Still Served From Chorais Web:      9 surface groups (transitional)
Already Served From Presence/Sutarti: 16 routes + 5 WS channels + auth plane
Not Yet Migrated:                    9 surface groups (P6 / DEMO-AL:4 / P7 routed)
Explicitly Not Ported:               11 items (incl. WS-1 §4 + WS-3 §4 deferrals)
```

Truthfulness notes for downstream work packages:

1. `GET /api/security/policy` route_permissions (WS3-AC-5) remains the single
   published description of the origin's authorisation posture; any ported
   route MUST be added to `ROUTE_PERMISSIONS` and the policy surface together.
2. Every Category 3 port must satisfy D4 (truthful mounting: runtime /
   governance / evidence derived, or explicitly Unknown) before mounting —
   a 404 is truthful; a fabricated payload is not.
3. Category 1 shrinkage is the P6/P7 progression metric: as the origin
   absorbs (or cleanly declines) each surface, chorais web's residual
   responsibility reduces toward zero, at which point retirement readiness
   (P7) can be assessed.
