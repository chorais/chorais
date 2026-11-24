# DEMO-AL2-C9-INTAKE — Ready-for-Intake Package for DEMO-AL:4

**Work stream:** E2-W3 (C9 Expansion Stream), DEMO-AL:2 Narrative Alignment
**Authority:** AD-DEMO-AL2-COMPOSITE-01 (composite authority)
**Prepared:** 2026-11-24
**Verification mode:** read-only inspection of source/config files; no source, docker, docs, or scripts modified. `archive/` untouched. Other tranches' `.fugue/history` records cited, not modified.

---

## 1. Purpose and Authority Basis

This package hands the C9 (broken chorais-web container entrypoint) scope to DEMO-AL:4 with the ruling Q3's **explicit expansion**, and incorporates ruling Q6a's deferral.

> **Ruling Q3 (from AD-DEMO-AL2-COMPOSITE-01):** C9 (broken chorais-web container entrypoint) destination is DEMO-AL:4, with scope explicitly EXPANDED to: resurrection paths; dormant affordances; stale activation routes; retired-estate reactivation vectors.

> **Ruling Q6a:** Resurrection affordances DEFER TO DEMO-AL:4, incorporated into C9 scope.

> **Ruling Q6b (context):** README quickstart text is being corrected in-tranche by a parallel stream; the affordance is recorded here as deferred regardless (Section 2, item R6).

> **Ruling Q5 (context):** `presence/src/lib/api/auth.ts` OAuth residue is being REMOVED and archived by parallel stream E2-W1 (Section 3, item D5).

> **Ruling Q2 (context):** C11 orphan export (`chorais/runtime/user_runtime/story_mode.py`) ruled ARCHIVE FINAL / DEMO-AL:4 intake candidate (Section 3, item D6).

**Governed origin (background):** DEMO-AL:1 retired the chorais/web dual-server surface. The authoritative operator origin is now `sutarti/web/api.py`, which serves the Presence SPA built into `chorais/web/static` (`sutarti/web/api.py:1009–1020`, mounted last so API/WS routes take precedence, per AC-P31-1).

---

## 2. Resurrection-Path Inventory

Each item verified by direct file read on 2026-11-24. Line numbers corrected where the briefing figures were stale.

### R1. `docker/web/Dockerfile` — broken entrypoint starting chorais-web (C9 proper)
- **Current state (verified):** Production CMD at `docker/web/Dockerfile:61–66` runs `uvicorn chorais.web.app:app` on `${WEB_PORT:-8000}` with 4 workers; development CMD at `docker/web/Dockerfile:81–85` runs the same app with `--reload`. Healthcheck at lines 45–46 probes `/health` on the same app (an endpoint the retired surface no longer mounts — see R5). Lines 35–36 copy `chorais/` and `presence/build/` into the retired image layout (`/app/presence/build`).
- **Resurrection mechanism:** `docker compose build/start` of the `chorais-web` service (see R2) builds this image and boots the retired `chorais.web.app` FastAPI, which today mounts only the deferred stress/chaos routers plus auth middleware — a live, listening network surface for the retired estate.
- **Risk if activated:** Network-exposed container running the retired app with unratified stress/chaos beats; healthcheck may permanently fail (broken entrypoint semantics), causing restart loops; TLS env wiring (`WEB_TLS_*`) promises a capability the retired surface does not possess.
- **Recommended intake disposition:** RETIRE the `docker/web/Dockerfile` image (both stages) or rewrite entrypoint to the sutarti origin; DEMO-AL:4 to decide whether a sutarti-based web container is wanted or the service is dropped entirely.
- **Preconditions for DEMO-AL:4 review:** Confirm nothing in CI/infra builds `docker/web/Dockerfile`; confirm no deployment manifests reference image tags produced from it; decide fate of the `WEB_*` env contract.

### R2. `docker/docker-compose.yml` — chorais-web service started by `make docker-up`
- **Current state (verified):** File relocated from repo root to `docker/docker-compose.yml`. The `chorais-web` service is defined at `docker/docker-compose.yml:82–110` (briefing said ~83–88 at repo root — stale on both path and extent). It builds `docker/web/Dockerfile` target `production`, exposes 8000/8443, mounts `presence-build:/app/presence/build:ro`, and depends on the `presence-build` stage (`:106–108`). `Makefile:129–133` wires `make docker-up` to `docker-compose -f docker/docker-compose.yml up -d`.
- **Resurrection mechanism:** A single `make docker-up` boots the retired estate container alongside the governed services.
- **Risk if activated:** The retired surface returns as a first-class citizen of the standard developer entrypoint; the `presence-build` volume and 8443 TLS port re-couple the retired topology.
- **Recommended intake disposition:** RETIRE the `chorais-web` service definition (and its `depends_on: presence-build` coupling) from the compose file, or re-point it to the sutarti origin per R1's decision.
- **Preconditions for DEMO-AL:4 review:** Decide whether `make docker-up` should include any web container at all; audit `docker-compose.yml` for other retired-estate references (e.g. the `presence` production service serving a standalone frontend, lines 13–30, and `presence-dev` on 5173, lines 32–44 — flagged for DEMO-AL:4 awareness as adjacent retired-topology remnants).

### R3. `pyproject.toml` — `chorais-web` console script
- **Current state (verified):** `pyproject.toml:27` registers `chorais-web = "chorais.web.standalone_cli:main"` (briefing range 22–30 correct; exact line 27). The target `chorais/web/standalone_cli.py` (73 lines) is self-labelled deprecated and forwards to `run_unified_web` (`chorais/web/unified.py:20–99`), which builds the retired `create_app` (`chorais/web/app.py`) and binds `--port` default **8080**. The equivalent `chorais web` subcommand exists at `chorais/cli/main.py:835–842` (default port 8080) and routes to the same unified implementation.
- **Resurrection mechanism:** Any operator typing `chorais-web` (or `chorais web`) boots the retired app — with stress/chaos routers mounted — as a standalone listener on 8080, with a deprecation notice that still promises "identical functionality".
- **Risk if activated:** A running process serving unratified stress/chaos capability surfaces; port 8080 collides with the documented default of the governed origin; the "identical functionality" claim is now false (retired surfaces removed), misleading operators into trusting a degraded surface.
- **Recommended intake disposition:** REVIEW then RETIRE: remove the `chorais-web` script from `pyproject.toml`, delete `standalone_cli.py`, and decide whether `chorais web` is retired or re-pointed to launch the sutarti origin.
- **Preconditions for DEMO-AL:4 review:** Confirm no scripts/docs/CI invoke `chorais-web` or `chorais web`; decide the successor command (if any) and whether the `--port 8080` default contract survives.

### R4. `install.sh` — install verification targets the chorais-web script
- **Current state (verified):** `install.sh:216` — the `verify_installation()` commands array is `("chord" "chorais" "sutarti" "cognition" "chord-sanity" "chord-test-all" "chorais-web" "cognition-ui")` (briefing said ~line 216 — exact). Missing commands only downgrade to a warning (line 223), so the check passes even if `chorais-web` is removed.
- **Resurrection mechanism:** After R3's script is retired, this line silently expects a command that no longer exists; conversely, while it exists it certifies the retired entrypoint as part of a successful install.
- **Risk if activated:** Low direct risk; it legitimises the retired command in the install path and masks R3's removal if not updated in step.
- **Recommended intake disposition:** RETIRE the `chorais-web` entry from the array in lockstep with R3 (update `install.sh:216` in the same change).
- **Preconditions for DEMO-AL:4 review:** Must be sequenced with (not before) the R3 decision; verify no downstream install docs quote the verified-command list.

### R5. `chorais/web/app.py` — still mounts stress + chaos routers
- **Current state (verified):** `chorais/web/app.py:81–85` (briefing said 82–87) imports and mounts the stress and chaos routers (`app.include_router(stress_router, tags=["mesh-stress"])`, `app.include_router(chaos_router, tags=["mesh-chaos"])`), with the comment at line 80 marking these as "the DEMO-AL:4-deferred capability surfaces". The module docstring (lines 1–13, AD-P7-PHASE4-COMPOSITE-01) confirms the duplicate operator surfaces (runtime, health, auth-session, live, SPA mount) were retired and archived at `archive/DEMO-ALIGNMENT/chorais/web/`, with stress/chaos + coupled envelope/auth machinery retained pending D-F/R-10 and DP-PH4-1. The `/api` root endpoint (lines 88–102) advertises `/api/mesh/chaos/*` and `/api/mesh/stress/*`.
- **Resurrection mechanism:** Every activation route above (R1–R3, R6-as-bootstrapping) serves this app; the stress/chaos routers are the payload. Auth middleware + OAuth config init (`app.py:74–78`, backend preserved per AD-P7-REVIEW-01 D-A) is coupled to these surfaces.
- **Risk if activated:** Serving unratified beats (mesh stress/chaos) from the retired estate — the primary hazard C9 was raised for; also exposes envelope/auth machinery whose governing decision is deferred.
- **Recommended intake disposition:** REVIEW under DEMO-AL:4's stress/chaos capability decision: either ratify the beats and migrate the routers to the sutarti origin, or retire the routers with the app. This item is the coupling point between C9 and the deferred capability decision.
- **Preconditions for DEMO-AL:4 review:** The stress/chaos ratification decision itself (D-F/R-10, DP-PH4-1); inventory of what imports `chorais.stress` / `chorais.chaos` outside this app.

### R6. `README.md` quickstart — `cd chorais/web && python app.py` no-op
- **Current state (verified):** `README.md:89–92` (briefing said ~88–94) instructs `cd chorais/web` / `python app.py`; lines 94–95 then promise `http://127.0.0.1:8080` and autogenerated admin credentials. Verified **no-op**: `chorais/web/app.py` contains no `__main__` block and no `uvicorn.run` — `python app.py` defines `create_app` and exits silently.
- **Resurrection mechanism:** None at runtime (the command does nothing), but the documented recipe primes operators toward the retired surface and, if `app.py` ever regains a runner block, becomes a live resurrection route. The promised 8080 URL cross-references the retired port.
- **Risk if activated:** Documentation-level only today; becomes a genuine activation route if R5's app gains an entrypoint.
- **Recommended intake disposition:** DEFERRED per Q6b — a parallel stream is correcting the README text in-tranche. Recorded here regardless; DEMO-AL:4 should verify the correction landed and confirm no residual retired-port references (lines 94–95).
- **Preconditions for DEMO-AL:4 review:** Check the parallel-stream README edit state at intake time; confirm promised URL/credentials text was updated alongside.

### R7. `chorais/web/routes/__init__.py` — current mount state
- **Current state (verified):** `chorais/web/routes/__init__.py:1–9` — docstring records that `runtime`, `health` and `auth_stub` route modules retired with the duplicate web surface layer (AD-P7-PHASE4-COMPOSITE-01), stress/chaos noted as "mounted from their own packages (deferred to DEMO-AL:4 intake)"; `__all__: list[str] = []` at line 9. **No open resurrection affordance in this file** — it is empty by design.
- **Resurrection mechanism:** None. (Historical route modules are archived at `archive/DEMO-ALIGNMENT/chorais/web/` per the `app.py:11–12` docstring.)
- **Risk if activated:** Only if someone re-populates this package; the docstring's own "deferred to DEMO-AL:4 intake" note makes it a signpost, not a vector.
- **Recommended intake disposition:** NO ACTION — record as verified-clean; retain as evidence of retirement state.
- **Preconditions for DEMO-AL:4 review:** None; cite alongside R5 when the stress/chaos decision is taken.

---

## 3. Dormant-Affordance Catalogue

Frontend and runtime affordances that exist in code but have no active caller on the governed surface. Import-status claims below verified by grep across `presence/src/**` on 2026-11-24.

### D1. `presence/src/lib/api/presence.ts` — dormant presence REST client
- **Current state (verified):** `presence/src/lib/api/presence.ts:35–95` (briefing ~40–95; the `API_BASE` and first fetch helper begin at 35) — five exported fetch helpers (`getNodePresence` 40, `getNodePresenceById` 52, `getClusterPresence` 64, `getPresenceHealth` 76, `getPresenceObservability` 88) targeting `/api/presence/*`. **No importers** anywhere in `presence/src/**`.
- **Resurrection mechanism:** The target endpoints **exist on the governed origin** — `sutarti/web/api.py:906–938` implements `/api/presence/nodes`, `/api/presence/nodes/{node_id}`, and related HITL-2 presence REST endpoints. Any future page importing this file reactivates a working client against the origin — this is dormant-but-aligned code, not retired-estate code.
- **Risk if activated:** Low — endpoints are live and authenticated via `OperatorAuthMiddleware` + `Permission.READ`; risk is duplicated/divergent API-client logic competing with whatever the routes currently use.
- **Recommended intake disposition:** REVIEW — DEMO-AL:4 to decide retain-as-future-surface vs archive. If retained, record it as the sanctioned presence REST client; if not, archive under `archive/DEMO-ALIGNMENT/presence/…`.
- **Preconditions for DEMO-AL:4 review:** Confirm which client module the live routes actually use for presence data, so the decision names the survivor.

### D2. `presence/src/lib/live/*_ws.ts` — WebSocket clients (corrected: five files, one live)
- **Current state (verified — SURPRISE vs briefing):** The directory contains **five** clients, not four:
  - `presence/src/lib/live/cluster_ws.ts` (205 lines) — unused
  - `presence/src/lib/live/observability_ws.ts` (191 lines) — unused
  - `presence/src/lib/live/presence_ws.ts` (231 lines) — unused
  - `presence/src/lib/live/registry_ws.ts` (216 lines) — unused
  - `presence/src/lib/live/mesh_ws.ts` (291 lines) — **LIVE**: imported by `presence/src/routes/mesh/live/+page.svelte:3–4` (`getMeshLiveTelemetryClient`, `SubscriptionRequest`). This one is NOT dormant and is NOT an intake item.
- **Resurrection mechanism:** Corresponding WS endpoints exist on the origin (`sutarti/web/api.py:845–865` initializes presence/observability/registry WS handlers; `/ws/presence` at 857+). Importing any unused client reactivates live streaming against the origin.
- **Risk if activated:** Low–medium: subscription semantics and auth handshake expectations may have drifted from the origin's implementation; four parallel WS clients create divergence debt.
- **Recommended intake disposition:** REVIEW per client — DEMO-AL:4 to decide which WS clients are the sanctioned surface (mesh_ws is already de-facto sanctioned by use) and retire/archive the rest, or retain them as future-surface code with a recorded owner.
- **Preconditions for DEMO-AL:4 review:** Verify each unused client's endpoint paths against `sutarti/web/api.py` WS routes (drift check) before deciding retain vs archive.

### D3. `presence/src/lib/stability/adapter.ts` — second divergent stability client
- **Current state (verified):** `presence/src/lib/stability/adapter.ts` — 302 lines total (briefing said ~18–131; the `StabilityEnvelopeAdapter` class spans 13–302, methods verified through `getHistoricalStatus` at 130–136 and formatting helpers beyond). Targets `/api/stability/envelope/*` endpoints. **No importers** anywhere in `presence/src/**`.
- **Resurrection mechanism:** Import + call from any component; note the target endpoints `/api/stability/envelope/*` were not observed on the sutarti origin — this adapter may target the retired or never-built backend (cf. DRIFT doc's "Stability Envelope Integration ❌ Missing", `DRIFT_DETECTION_FRAMEWORK_STATUS.md:407`).
- **Risk if activated:** Medium — likely a client for a backend that does not exist on the governed origin; activation would surface broken promises rather than dormant capability.
- **Recommended intake disposition:** ARCHIVE (leaning) — DEMO-AL:4 to confirm the endpoint absence and then archive under `archive/DEMO-ALIGNMENT/presence/…`, or explicitly park it against the deferred stability-envelope decision (the DRIFT doc itself records that integration as Missing).
- **Preconditions for DEMO-AL:4 review:** Confirm `/api/stability/envelope/*` absence on the origin; identify whether a stability envelope capability decision exists elsewhere in DEMO-AL scope.

### D4. `presence/src/lib/security/certification.ts` and `envelope.ts` — pure-frontend certification logic
- **Current state (verified):** `presence/src/lib/security/certification.ts` (194 lines; header "Runtime certification for Presence frontend (CEIT-2.8.4.9). TypeScript mirror of backend certification envelope.", lines 1–4) and `presence/src/lib/security/envelope.ts` (311 lines; "TypeScript implementation mirroring backend envelope.py", lines 1–6). **No importers** anywhere in `presence/src/**`.
- **Resurrection mechanism:** Any component importing these reintroduces client-side certification/envelope semantics — security logic duplicated in the browser with no backend counterpart enforcing it on the governed origin.
- **Risk if activated:** HIGH relative to the other dormant items — this is security-critical logic living entirely frontend-side; activation would create a facade of enforced security (deterministic, auditable envelopes) that the origin does not actually enforce.
- **Recommended intake disposition:** ARCHIVE — DEMO-AL:4 to confirm backend equivalents exist (or don't) and archive both under `archive/DEMO-ALIGNMENT/presence/…`; record the CEIT-2.8.4.8/.9 provenance in the archival note.
- **Preconditions for DEMO-AL:4 review:** Confirm the backend certification/envelope modules' status on the governed estate; confirm no test suite exercises these files (would need archiving in step).

### D5. `presence/src/lib/api/auth.ts` — OAuth residue — REMOVED UNDER E2-W1 PER Q5
- **Current state (as recorded):** Being REMOVED and archived by parallel stream **E2-W1** per ruling **Q5**; archival path `archive/DEMO-ALIGNMENT/presence/…`. Not an open item in this package. At verification time (2026-11-24) the file was still present (56 lines) with live importers (`presence/src/lib/components/Header.svelte:3`, `presence/src/routes/login/+page.svelte:3`) and a retirement note at `login/+page.svelte:101–106` (AD-P7-REVIEW-01 ruling D-A: OAuth retired from the user-facing surface; backend capability preserved; helpers retained "for future port-to-origin work") — E2-W1's removal must account for those two importer call sites.
- **Disposition:** CLOSED by E2-W1; DEMO-AL:4 intake inherits only the archival record, not the affordance.
- **Preconditions for DEMO-AL:4 review:** None beyond confirming E2-W1 completed and the archival path is recorded.

### D6. C11 orphan export: `chorais/runtime/user_runtime/story_mode.py` (Q2: ARCHIVE FINAL)
- **Current state (verified):** `StoryModeGenerator` class at `chorais/runtime/user_runtime/story_mode.py:51` (briefing ~51 — exact), with `ExecutionStep` support class above; exported via `chorais/runtime/user_runtime/__init__.py:24–27` (`from .story_mode import (ExecutionStep, StoryModeGenerator)`); live unit test at `tests/unit/test_user_runtime_story_mode_x27.py` (imports at lines 6–9; test classes from line 11).
- **Resurrection mechanism:** The `__init__.py` export makes the orphan reachable as `chorais.runtime.user_runtime.StoryModeGenerator` by any consumer; the passing unit test is the only live consumer, which both keeps the code "green" and makes deletion non-trivial.
- **Risk if activated:** Low — it is a story/step-report generator, not a network surface; the risk is orphan-capability drift rather than runtime exposure.
- **Recommended intake disposition:** ARCHIVE FINAL per ruling Q2 — DEMO-AL:4 intake candidate: archive `story_mode.py` under `archive/DEMO-ALIGNMENT/…`, remove the `__init__.py:24–27` export, and disposition the unit test with it.
- **Preconditions for DEMO-AL:4 review:** Confirm no other consumer imports `StoryModeGenerator`/`ExecutionStep` (grep beyond the test); archive test and module together; the `__init__.py` export removal must be atomic with the archival.

---

## 4. Stale-Activation-Route Register

Documentation and scripts whose instructions/claims point at the retired estate or at absent modules. Verified 2026-11-24.

### S1. `docs/guides/web-ui.md` — documents retired two-server topology
- **Current state (verified):** `docs/guides/web-ui.md:20–25` presents two web surfaces — `chorais web` (embedded, recommended, default port 8080 per quickstart lines 8–13) and `chorais presence` (standalone Presence Admin UI connecting to a Sutarti runtime endpoint, default `http://localhost:8080`, lines 14–15/29), plus the deprecated `chorais-web` at line 25. The corresponding CLI definitions live at `chorais/cli/main.py:835–842` (`web` subparser, default port 8080) and `chorais/cli/main.py:845–853` (`presence` subparser, endpoint default `http://localhost:8080`) — briefing cited ~835/845, exact.
- **Resurrection mechanism:** Operators following the guide invoke `chorais web` / `chorais-web` (R3's route) or `chorais presence` against 8080; the guide is the narrative layer that makes R3 look sanctioned.
- **Risk if activated:** Operators are directed to the retired surface with "recommended" language; the two-server topology narrative contradicts the governed single-origin model.
- **Recommended intake disposition:** REVIEW then REWRITE at DEMO-AL:4: rewrite the guide to the sutarti-origin topology once the R3 decision settles what commands survive; until then the guide should at minimum carry a retirement banner.
- **Preconditions for DEMO-AL:4 review:** Sequenced after R3 (`chorais web` fate); check whether other guides cross-link this one.

### S2. `docs/design/drift-detection/DRIFT_DETECTION_FRAMEWORK_STATUS.md` — claims `chorais.distributed` module (absent)
- **Current state (verified):** Line 19 claims "All classes properly exposed via `chorais.runtime` and `chorais.distributed`" — the `chorais.distributed` module **does not exist** in the tree (verified: no `chorais/distributed/**` paths). Lines 287–293 of the import/exports sample list `DistributedConsistencyDriftDetector` (290), `DistributedDriftConsensus` (293), and the `DistributedConsistencyDriftDetector` family, consistent with the briefing's ~287–293 citation.
- **Resurrection mechanism:** A reader treating the status report as ground truth may attempt imports from the absent module or infer the distributed drift capability is deployed — a phantom-capability activation route.
- **Risk if activated:** Misleading readiness claims ("Ready for Prod" section) built partly on a nonexistent module; wasted integration effort against absent code.
- **Recommended intake disposition:** ARCHIVE the status report as historical design-record (it is a status snapshot, not living documentation), with a correction note that `chorais.distributed` does not exist; DEMO-AL:4 to decide archive vs annotate.
- **Preconditions for DEMO-AL:4 review:** Confirm the drift-detection capability's true home (e.g. whether the detectors live under `chorais.runtime` only) before recording the correction.

### S3. `docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md` — claims absent distributed/provider modules
- **Current state (verified — path corrected):** The briefing cited `docs/design/PROVIDER_INTEGRATION_ANALYSIS.md`; the file actually lives at **`docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md`**. Claims verified: line 17 asserts "Distributed provider infrastructure in `/chorais/distributed/endpoints/` and `/chorais/distributed/schema/`"; lines 1013–1014 re-assert the directory; lines 1293–1307 list a full file tree under `chorais/distributed/`; line 1194 claims `chorais/observability/provider_telemetry.py`. **Both `chorais/distributed/**` and `chorais/observability/provider_telemetry.py` are absent** (verified by path search).
- **Resurrection mechanism:** Same phantom-capability route as S2, at larger scale — the analysis document presents absent directories as existing infrastructure with API endpoint listings (`/api/distributed/*` at 1029–1053) and readiness checkmarks.
- **Risk if activated:** Integrators build against nonexistent endpoints; the document's ✅ statuses launder absent code into "current" infrastructure.
- **Recommended intake disposition:** ARCHIVE as historical analysis with a correction note (absent-module list: `chorais/distributed/endpoints/`, `chorais/distributed/schema/`, `chorais/observability/provider_telemetry.py`); DEMO-AL:4 to decide archive vs annotate.
- **Preconditions for DEMO-AL:4 review:** Confirm no other documents cite this analysis as current; note the phase-6 roadmap items (1236–1240) reference the same absent estate.

### S4. `scripts/mesh_health_validator.py` — targets absent `/api/mesh/topology` and `/api/mesh/nodes`
- **Current state (verified):** `scripts/mesh_health_validator.py:317` fetches `/api/mesh/topology`; line 329 fetches `/api/mesh/nodes` (briefing cited ~317/~329 — exact). Neither endpoint exists on the governed sutarti origin (`sutarti/web/api.py` implements `/api/presence*`, `/api/cluster/*`, `/api/registry/*`, `/ws/*` — no `/api/mesh/topology` or `/api/mesh/nodes`).
- **Resurrection mechanism:** Running the validator against the governed origin yields systematic FAIL/unknown results — or, worse, an operator re-creates the absent endpoints to make the validator pass, actively resurrecting retired-estate API surface.
- **Risk if activated:** False-negative health signals against the governed origin; incentivises endpoint resurrection to satisfy the tool.
- **Recommended intake disposition:** RETIRE or REWRITE at DEMO-AL:4: either archive the script with the retired estate or re-point it at the sutarti origin's real health/presence endpoints (`/api/presence`, `/api/presence/health` family at `sutarti/web/api.py:664+`, 906+).
- **Preconditions for DEMO-AL:4 review:** Check CI/scheduler references to the script; identify the sutarti-origin equivalents that a rewrite would target.

---

## 5. Retained-by-Design Items

Explicitly separated so DEMO-AL:4 intake does **not** treat these as resurrection paths.

### T1. `presence/svelte.config.js` — static adapter output to `chorais/web/static`
- **Current state (verified):** `presence/svelte.config.js:7–13` — `adapter-static` with `pages: '../chorais/web/static'` and `assets: '../chorais/web/static'` (briefing cited ~6–11; the adapter block is 7–13), `fallback: 'index.html'`, `strict: true`.
- **Classification: RETAINED.** This is the governed build pipeline: `sutarti/web/api.py:1013–1018` computes `static_dir = ... / "chorais" / "web" / "static"` and mounts it at `/` (mounted last so API and WS routes take precedence, per the AD2-WP3.1/AC-P31-1 comment at lines 1014–1017). The directory name contains `chorais/web` purely as a build-artifact destination; the serving origin is sutarti.
- **Disposition:** NO ACTION. DEMO-AL:4 should treat any "chorais/web/static" reference as build-output plumbing, not the retired dual-server surface. Guard: if R1/R2 (docker web image) is retired, the Dockerfile's `COPY presence/build/` lines must not be misread as sanctioning this path — that was retired-estate layout (`/app/presence/build`), distinct from this adapter output.

---

## 6. Intake Recommendation Summary

What DEMO-AL:4 should decide per item, with effort notes already recorded.

| Item | Recommendation | Decision needed at DEMO-AL:4 | Effort notes recorded |
|------|----------------|------------------------------|------------------------|
| R1 Dockerfile entrypoint | RETIRE or re-point to sutarti origin | Retire both stages vs sutarti-based web container | None recorded in reviewed evidence |
| R2 compose chorais-web service | RETIRE (or re-point with R1) | Does `make docker-up` include any web container? Adjacent `presence`/`presence-dev` services flagged for awareness | None recorded |
| R3 `chorais-web` script + `chorais web` | REVIEW then RETIRE script; decide `chorais web` fate | Remove script + `standalone_cli.py`; successor command or none | None recorded |
| R4 `install.sh:216` | RETIRE array entry in lockstep with R3 | Sequencing only | None recorded |
| R5 stress/chaos routers in `app.py` | REVIEW — coupled capability decision | Ratify beats → migrate to sutarti origin, or retire with app | Gated by D-F/R-10 and DP-PH4-1 (recorded in `app.py` docstring) |
| R6 README quickstart | DEFERRED per Q6b (parallel stream correcting) | Verify correction landed at intake | Q6b recorded |
| R7 `routes/__init__.py` | NO ACTION (verified clean) | None | — |
| D1 presence.ts REST client | REVIEW (endpoints live on origin) | Sanctioned presence REST client vs archive | None recorded |
| D2 WS clients (4 unused; mesh_ws LIVE) | REVIEW per client; mesh_ws not an item | Which clients are sanctioned surface; drift check vs origin WS routes first | None recorded |
| D3 stability/adapter.ts | ARCHIVE (leaning) | Confirm `/api/stability/envelope/*` absence; park vs stability-envelope decision | DRIFT doc records Stability Envelope Integration as Missing (line 407) |
| D4 certification.ts + envelope.ts | ARCHIVE | Backend equivalent status; archive with CEIT-2.8.4.8/.9 provenance | None recorded |
| D5 auth.ts OAuth residue | CLOSED — removed under E2-W1 per Q5 | Confirm E2-W1 completion at intake | Q5 recorded; archival path `archive/DEMO-ALIGNMENT/presence/…` |
| D6 story_mode.py (Q2) | ARCHIVE FINAL | Archive module + `__init__.py:24–27` export + test atomically | Q2 recorded (ARCHIVE FINAL / DEMO-AL:4 intake candidate) |
| S1 web-ui.md guide | REVIEW then REWRITE | Rewrite to sutarti topology after R3 | None recorded |
| S2 DRIFT status doc | ARCHIVE as historical record + correction note | Archive vs annotate | None recorded |
| S3 provider-integration analysis | ARCHIVE as historical record + correction note | Archive vs annotate; absent-module list recorded above | None recorded |
| S4 mesh_health_validator.py | RETIRE or REWRITE to sutarti endpoints | Check CI/scheduler refs; identify origin equivalents | None recorded |
| T1 svelte adapter static output | NO ACTION (retained by design) | None | — |

Aggregate posture: **7 retire-or-decide activation routes (R1–R6 + S4), 5 review decisions (D1–D4, S1), 3 archive-leaning records (S2, S3, plus D3/D4 leaning archive), 2 closed/deferred-by-authority items (D5, R6), 2 no-action items (R7, T1), 1 archive-final item (D6).**

---

## 7. Provenance Trail

- **Determination:** E2-W3 (C9 Expansion Stream) under composite authority AD-DEMO-AL2-COMPOSITE-01, produced 2026-11-24. This file is the ready-for-intake package for DEMO-AL:4; it makes no rulings of its own — all dispositions are recommendations resting on the cited authority.
- **Authority citations:** Ruling Q3 (C9 destination DEMO-AL:4, expanded scope: resurrection paths; dormant affordances; stale activation routes; retired-estate reactivation vectors). Ruling Q6a (resurrection affordances deferred to DEMO-AL:4, incorporated into C9 scope). Ruling Q6b (README text corrected in-tranche by parallel stream; affordance deferred regardless). Ruling Q5 (auth.ts OAuth residue removed/archived by E2-W1). Ruling Q2 (story_mode.py ARCHIVE FINAL / DEMO-AL:4 intake candidate).
- **Retirement precedent cited:** AD-P7-PHASE4-COMPOSITE-01 (retired duplicate operator surfaces; recorded in `chorais/web/app.py:1–13` and `chorais/web/routes/__init__.py:4–8`; archived modules at `archive/DEMO-ALIGNMENT/chorais/web/`). AD-P7-REVIEW-01 ruling D-A (OAuth retirement from surface, backend preserved; recorded at `presence/src/routes/login/+page.svelte:101–106`). AD2-WP3 / AC-P31-1 (sutarti origin serves the SPA; `sutarti/web/api.py:1014–1018`). HITL-2 Batch G (unified web implementation; `chorais/web/unified.py:1–6`). CEIT-2.8.4 (`web`/`presence` subcommands; `chorais/cli/main.py:834, 844`).
- **Verification method:** every inventory item verified by direct file read or grep on 2026-11-24 within the chorais repository; absence claims (`chorais/distributed/**`, `chorais/observability/provider_telemetry.py`, `/api/mesh/topology`, `/api/mesh/nodes` on origin, and all "no importers" claims) verified by path search / cross-tree grep. Line numbers in this package supersede the briefing's where they differed; corrections are noted inline per item.
- **Constraints honoured:** read-only on all source/config files; no modifications to code, docker, docs, or scripts; `archive/` not modified; other tranches' `.fugue/history` records not touched. Sole write: this intake file (`tests/results/DEMO-ALIGNMENT/DEMO-AL-2/DEMO-AL2-C9-INTAKE.md`).
