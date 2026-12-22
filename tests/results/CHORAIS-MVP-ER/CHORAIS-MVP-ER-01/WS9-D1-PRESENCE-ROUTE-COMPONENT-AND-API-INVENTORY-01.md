# D1 — Presence Route, Component and API Inventory 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D1 — Presence Route, Component and API Inventory 01 |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DESIGN ASSESSMENT EVIDENCE — READ-ONLY INSPECTION / NO PRODUCT IMPLEMENTATION |

**Evidence basis (AC-01 baseline):** HEAD `6c65cdba`, branch `main`, 27 pre-existing untracked scratch entries preserved, zero tracked-file modifications by this executor. Every claim below is grounded in direct file inspection of the working tree at this HEAD. Line numbers cite the inspected files.

---

## 1. Application shape

- `presence/` is a SvelteKit 2 + Svelte 4 + Vite 5 application **inside this monorepo** with its own `presence/package.json` (v2.8.4.4, `"chorais-presence"`) and `presence/tests/`. Scripts: `dev`, `build`, `preview`, `lint` (`presence/package.json:8-13`). **No `test` script exists** — the Playwright e2e specs under `presence/tests/e2e/` have no package-level runner wiring (see §6).
- Styling: Tailwind 4 + SCSS (`src/styles/*.scss`, `tailwind.config.cjs`, `src/tailwind.css`); adapter `@sveltejs/adapter-static` (static build; `svelte.config.js`).
- Backend origin model (single operator origin, WS-1/DEMO-AL:1): the Vite dev/preview proxy forwards `/auth/*`, `/api/*`, `/ws/*` to the Sutarti runtime (`VITE_API_ENDPOINT`, default `http://localhost:8080`) — `presence/vite.config.ts:14-33`. Embedded mode serves the built SPA from `sutarti/web/api.py:1236-1241` (static mount of `chorais/web/static`).
- Docker entry points (`docker/docker-compose.yml`): `presence-build`/`presence`/`presence-dev` services build from `docker/presence/Dockerfile` (production CMD `node build`, dev CMD `npm run dev -- --host`); `sutarti` service runs `command: ["sutarti"]`; `chorais-web` service runs `docker/web/Dockerfile`. **Note (verified):** the compose `sutarti` service command is bare `sutarti` (CLI, no `start` subcommand), so the compose file alone does not wire a running Sutarti HTTP origin for Presence; the documented dev posture is `sutarti start` + `npm run dev` with the Vite proxy. Compose wiring is marked PARTIAL/STALE — verified by reading `docker/docker-compose.yml` and `sutarti/cli/main.py:152-161`.
- Server entry point of record: `sutarti start` → `SutartiRuntime` + `_create_chorais_runtime_hub()` (all eight Chorais registries) + `create_sutarti_api(runtime)` + uvicorn (`sutarti/cli/main.py:516-610`, `344-367`).

## 2. Presence route inventory (file-based routing, `presence/src/routes/`)

| Route | File | Purpose | Status |
|---|---|---|---|
| `/` | `+page.svelte` | Landing | Implemented (entry shell) |
| `+layout` | `+layout.svelte`, `+layout.ts` | App shell, nav | Implemented |
| `/login` | `login/+page.svelte` | Session login (`/auth/login`) | Implemented |
| `/personas` | `personas/+page.svelte` (767 lines) | **End-user persona/cluster delegation ask surface** (AD2-WP3/ALPHA-DEMO:2) | Implemented — the core MVP loop surface; see §4 |
| `/operator` | `operator/+page.svelte` | Operator execution traceability; **subscribes to the `executions` live channel** via `getLiveClient()` + `/api/runtime/summary` | Implemented |
| `/runtime` | `runtime/+page.svelte` | Dashboard: `RuntimeSummaryPanel` + `ArtifactsPanel` | Implemented |
| `/telemetry` | `telemetry/+page.svelte` | Telemetry summary | Implemented |
| `/background` | `background/+page.svelte` | Background jobs | Implemented |
| `/mesh`, `/mesh/[node]`, `/mesh/live` | 3 files | Topology, node detail, live feed (`mesh_ws.ts`) | Implemented |
| `/chaos` + `certification`, `fastlane`, `node`, `provenance`, `routing` | 6 files | Chaos surfaces | Implemented |
| `/performance`, `/performance/[node]`, `/performance/certification` | 3 files | Performance evidence | Implemented |
| `/providers` | `providers/+page.svelte` | Registry inspector (`/api/registry/inspect`) | Implemented |
| `/plugins`, `/plugins/[plugin]` | 2 files | Plugin catalogue + dynamic plugin route | Implemented |
| `/darkmode`, `/darkmode/runtime` | 2 files | Appearance/theme | Implemented |
| `/settings` | `settings/+page.svelte` | Settings | Implemented |
| `/stability/{envelope,envelope/[subsystem],consistency,drift,manifest,slo}` | 6 files | Stability surfaces | Implemented |

28 `+page.svelte` files total under `presence/src/routes/` (verified by `find`).

## 3. Components and client-side libraries

- Components (`presence/src/lib/components/`): `Header.svelte`, `Sidebar.svelte` (nav sections Operate/Mesh/Chaos/Performance/Registry/Stability/System; `Sidebar.svelte:18-64`), `RuntimeSummaryPanel.svelte`, `ArtifactsPanel.svelte`, `BackgroundJobsPanel.svelte`, `PluginsPanel.svelte`, `SurfaceUnknown.svelte`.
- API clients (`presence/src/lib/api/`): `personas.ts` (109 lines), `runtime.ts` (90), `live.ts` (392 — `LiveClient`: WebSocket `/ws/live` with automatic polling fallback to `/api/live/{channel}`, reconnect/backoff, channel subscriptions), `auth.ts` (46), `csrf.ts` (34 — double-submit `X-CSRF-Token` via `apiFetch`), `background.ts`, `config.ts`, `plugins.ts`, `surface.ts`.
- Other client state: `lib/stores/auth.ts` (session store), `lib/darkmode/{stores,theme}.ts`, `lib/live/mesh_ws.ts`, `lib/performance/*` adapters/stores, `lib/plugins/{loader,registry,types}.ts`, `lib/chaos/adapter.ts`, `lib/mesh/adapter.ts`, `lib/telemetry/adapter.ts`.
- State-management pattern: Svelte stores + per-page component state; the personas route keeps execution state locally (`runs`, `progressLabel`, `elapsed` — `personas/+page.svelte:80-93`); the live surfaces use `LiveClient` stores.

## 4. The personas route in detail (the prior assessment's "core MVP loop" claim — verified)

`presence/src/routes/personas/+page.svelte`:
- Two modes: `personas` (multi-select stdlib personas, sequential governed delegations) and `cluster` (single declared cluster manifest) (`:7-13, 78-93`).
- Catalog loading from `/api/personas` + `/api/clusters` on mount (`:95-106`); grouped by namespace (`:111-119`).
- Execution: `ask()` builds delegations and posts each through `executeActor()` → `POST /api/execute` with `query`, `actor_reference`, `actor_type`, hardcoded `provider: 'ollama'`, `model: 'gemma4:12b'` (`:127-191`, `:170-176`; `lib/api/personas.ts:92-109`).
- **Progress:** client-side only — a `progressLabel` ("executing X (i of N)") and an elapsed-seconds timer (`:134, 158-161`). There is **no backend event consumption** on this route; no `LiveClient` usage. Per-run states are `pending → running → done` (`:69-76, 162-183`).
- **Result presentation** (`:325-428`): answer text; provider/model; consensus ranking; governance outcomes (rendered only when carried, `:374-387`); confidence/dissent relabelled as PIPELINE DEFAULTS per ALPHA-DEMO:3 F-1 (`:29-46`); trace hash (`:405-408`); raw output `<details>`. **Failures render as failures, never as answers** (`:329-334`, AP-1).
- API types (`lib/api/personas.ts`): `ActorResult` carries `exec_id, status, provider_attribution, output, selected_persona_id, consensus_ranking, governance_outcomes, trace_hash, trace_artefact, error` (`:48-65`) — mirrors `SutartiRuntime._execute_congregation_via_chorais` return shape (`sutarti/runtime/core.py:573-696`).
- **No Chord-file input exists anywhere in the route or the API client** — `ActorRequest` has no `chord_file` field (`lib/api/personas.ts:34-40`). Verified: the string `chord` does not appear in `presence/src` at all (grep-verified).

**Assessment of the prior finding:** the "personas route implements the core MVP loop" claim is **CONFIRMED against current code** for the persona/cluster delegation loop; the "lacks Chord-file execution" claim is **CONFIRMED**; the earlier "no live progress feed" claim is now **PARTIALLY STALE** — the `/operator` page (added under AD2-WP3.4) already subscribes to the `executions` live channel, but the personas route itself still has no backend-event progress. (The prior G-12 "no demo route subscribes to `executions`" statement in the recorded assessment package is superseded by `operator/+page.svelte`.)

## 5. Sutarti web API inventory (`sutarti/web/api.py`, 1241 lines; `create_sutarti_api`)

Governed estate: `OperatorAuthMiddleware` (session + API token + rate limit, `security.py`), per-route `require_permission(...)` from `ROUTE_PERMISSIONS` (`authorisation.py`) with `Permission` from `chorais.web.rbac`, policy-driven CORS (`api.py:288-318`). Auth router at `/auth/*` (login/logout/me/token lifecycle, `security.py build_auth_router`).

Endpoints (all verified at the cited lines):

| Endpoint | Line | Permission | Purpose |
|---|---|---|---|
| `GET /api/security/policy` | 341 | READ | Security posture + route-permission map |
| `WS /ws/live` | 382 | session auth | Governed live channel (shared `chorais.web.live` machinery) |
| `GET /api/live/{channel}` | 405 | READ | Polling fallback; **204 when no real event** (never fabricated) |
| `GET /api/telemetry/summary` | 419 | READ | Truthful telemetry aggregation |
| `GET /api/mesh/topology` | 433 | READ | Runtime-derived topology |
| `GET /api/performance/summary` | 450 | READ | Evidence-based performance |
| `GET /api/runtime/summary` | 464 | READ | Health-derived runtime summary + `active_executions` |
| `GET /api/runtime/artifacts` · `/{name}` | 477 · 516 | READ | Trace-artefact listing / drill-down (outputs/traces) |
| `GET /api/personas` · `/api/clusters` | 488 · 502 | READ | Actor catalogs (stdlib registry; declared `clusters/*.json`) |
| **`POST /api/execute`** | 548 | **EXECUTE** | **Chord-file OR persona/cluster execution** — see §7 |
| `GET /api/registry/inspect` | 594 | READ | `chorais registry inspect` equivalent |
| `GET /api/runtime/plugins` | 607 | READ | Registry-derived plugin catalogue |
| `GET /api/registry/local` | 625 | READ | Explicit unimplemented signal (AD-P7-REVIEW-01 D-D) |
| `GET /api/registry/distributed` | 657 | READ | Distributed snapshot |
| `POST /api/registry/export` · `/merge` | 674 · 709 | READ | Explicit unimplemented signals (AD-DEMO-AL2-COMPOSITE-01 Q4) |
| `GET /api/observe` | 745 | READ | Observability events |
| `GET /api/presence`, `/api/presence/cluster`, `/api/presence/nodes[/{node_id}]`, `/api/presence/health`, `/api/presence/observability` | 774-1135 | READ | Mesh presence |
| `POST /api/cluster/join` · `/leave` · `GET /api/cluster/list` · `POST /api/cluster/proxy` | 814-881 | varies | Mesh operations (proxy EXECUTE-gated) |
| `POST /api/shutdown` | 948 | elevated | Shutdown (governed path) |
| `GET /api/diagnostics` | 977 | READ | Diagnostics |
| `GET /api/health` · `/api/ready` | 531 · 536 | none | Health/readiness probes |
| `GET /api/governance/index` | 1163 | READ | DPI-A: allow-listed governance-corpus overview |
| `GET /api/governance/records[/{record_id:path}]` | 1180 · 1195 | READ | DPI-A: governance records verbatim |
| `GET /api/governance/evidence-map` | 1206 | READ | DPI-C: Claim→Evidence→Artefact→Authority chains |
| `GET /api/provenance/traces[/{trace_id}]` | 1214 · 1222 | READ | DPI-B: recorded execution-trace corpus (outputs/traces) verbatim |
| static `/` mount | 1236-1241 | — | SPA served from `chorais/web/static` (embedded mode) |

WebSocket note: the four archived HITL-2 WS channels were removed under Q1 (AD-AL3-WP1-REVIEW-01); only `/ws/live` is retained (`api.py:41-48`). **The existing supported transports are therefore: the authenticated `/ws/live` WebSocket and the `/api/live/{channel}` polling fallback — both already built, certified machinery; no new transport is required.**

## 6. Presence tests

- `presence/tests/ui/*.md` — 13 test **specification checklists** (CEIT-2.8.4.4), e.g. `test_runtime_page_x27.md`, `test_login_flow_x27.md`, `test_live_reconnect_behavior_x27.md`. Markdown documents, not executable suites.
- `presence/tests/e2e/*.spec.ts` — 9 Playwright specs (`login`, `runtime_live`, `plugins_live`, `plugins_dynamic`, `security_csrf`, `security_rate_limit`, `security_session_expiry`, `oauth`, `mesh_adapter` spec at `tests/mesh_adapter.spec.ts`) + `playwright.config.ts` (testDir `./tests/e2e`, baseURL `localhost:5173`, three browser projects).
- **Playwright is not installed:** `@playwright/test` is absent from `presence/package.json` devDependencies and `presence/node_modules` (verified by directory listing). The e2e specs are therefore **not runnable as wired** (UNEXECUTED — see §8). The config's `webServer.command` (`npm run build && node build`) also does not match `baseURL: 5173` — marked PARTIAL/STALE.
- Relevant Python suites (executed during this assessment — see §8): `tests/unit/test_alpha_demo_02_congregation_endpoint.py` (the `/api/execute` delegation path through the real pipeline), `tests/unit/test_al5wp2_corrections.py` (runtime-mediated `chord_file` execution + evidence parity), `tests/unit/test_sutarti_bridge_x27.py`, `test_sutarti_dpi_provenance_surface_dpiwp1.py`, `test_sutarti_operator_authorisation_x146.py`, `test_sutarti_execution_delegation.py`, `test_sutarti_execution_dark.py`.

## 7. The Chord execution path that already exists server-side (verified)

- `POST /api/execute` accepts `ExecuteRequest(chord_file | persona | scenario | query | actor_reference | actor_type | provider | model)` (`api.py:166-181`).
- With `chord_file`: `SutartiRuntime.execute` → `_execute_via_chorais` (`sutarti/runtime/core.py:260-315, 484-540`): verifies the path exists, calls `chord.bootstrap.run_chord.run_chord_file(chord_file, query=query)`, persists the same `chord_run_trace` evidence artefact the CLI path persists via `chord.test_runner.evidence.persist_run_evidence` (AL5-WP2 R-03 evidence parity), and returns `{exec_id, node_id, status: "completed", output: RuntimeResult, trace_artefact, query, persona, scenario}`; exceptions flatten to `{status: "failed", error: str(e)}`.
- With `actor_reference`: `_execute_congregation_via_chorais` (`core.py:573-696`) through `chorais.cli.cognition_integration.run_cognition_delegation` — the certified delegated-cognition pipeline.
- The `chord_file` HTTP contract is exercised at the runtime level by `tests/unit/test_al5wp2_corrections.py:218,251` (`runtime.execute(chord_file=...)`) but has **no HTTP-level test** (grep-verified: no test posts `chord_file` through the FastAPI `TestClient`).

## 8. Bounded test runs executed for this inventory (read-only w.r.t. tracked files)

| Command | Outcome |
|---|---|
| `.venv/bin/python -m pytest tests/unit/test_sutarti_execution_delegation.py tests/unit/test_sutarti_execution_dark.py -q` | **8 passed** |
| `.venv/bin/python -m pytest tests/unit/test_sutarti_bridge_x27.py tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py -q` | **60 passed** |
| `.venv/bin/python -m pytest tests/unit/test_sutarti_operator_authorisation_x146.py -q` | **22 passed** |
| `.venv/bin/python -m pytest tests/unit/test_alpha_demo_02_congregation_endpoint.py -q` | **7 passed** |
| `.venv/bin/python -m pytest tests/unit/test_al5wp2_corrections.py -q` | **20 passed** |
| `.venv/bin/python -m pytest tests/unit/test_wsle_m5_language_feature_corpus.py -q -k "G01 or g01"` | **1 passed** (LE-M5-CF-G01 golden Chord fixture executes through the production bootstrap) |
| Presence e2e (`presence/tests/e2e/`) | **UNEXECUTED** — no `@playwright/test` dependency installed; specs require a built app + live backend origin; marked UNEXECUTED, not skipped silently |

## AC gate evidence (WS9-D1)

| Gate | Requirement (C6/§4 addendum) | Evidence in this file |
|---|---|---|
| AC-01 | Current Presence application and route inventory verified | §1-§4, §6 (file-by-file, line-cited) |
| AC-02 (part) | Existing backend execution capabilities mapped | §5, §7 (Sutarti API + dispatch) |
| ADD-AC-01 | Presence → Sutarti → Chorais request path mapped | §4 (Presence client) → §5 (Sutarti API) → §7 (Chorais dispatch) |
| ADD-AC-02 | Existing Sutarti API capabilities identified | §5 full endpoint table |

— WS9-D1 END —
