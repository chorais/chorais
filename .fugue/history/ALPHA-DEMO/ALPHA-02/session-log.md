# ALPHA-DEMO:2 — Session Log

**Tranche:** ALPHA-DEMO:2 — Implementation and Demonstration Integration
**Session ID:** ALPHA-DEMO:2-OPEN (opening session)
**Date of opening:** 2026-11-22
**Mode:** ALPHA-DEMO Implementation and Demonstration Integration
**Status:** OPEN

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | ALPHA-DEMO:2 |
| Formal name | Implementation and Demonstration Integration |
| Programme | ALPHA-DEMO (Demonstration, Validation and Adoption Programme — OPEN) |
| Authority | Programme Authority |
| Technical Lead | Authority |
| Executor | Zed |
| Mode | ALPHA-DEMO Implementation and Demonstration Integration |
| Location | `.fugue/history/ALPHA-DEMO/ALPHA-02/` |
| Results | `tests/results/ALPHA-DEMO/ALPHA-02/` |
| Purpose | Perform the minimum implementation, integration and visibility work required to transform the verified AP-6 baseline into a complete three-perspective Alpha demonstration (commissioning act §Purpose) |
| DECOR anchor | DECOR-ALPHA-DEMO.2 (ALPHA-DEMO:2 Tranche Activation) |
| Charter provenance | TIER-2 — authority-verbatim charter issued directly with closure: ALPHA-DEMO:2 Commissioning Authority Act (`.fugue/history/ALPHA-DEMO/ALPHA-01/AUTHORITY-COMMISSIONING-ALPHA-02.md`); named binding substitutes: ALPHA-01-GAP-ASSESSMENT.md, ALPHA-DEMO programme-charter.md, AD-A1, AD-AMD-01, FM-M7 Closure Determination (opening act §Governing Inputs) |
| Lineage | Second tranche of ALPHA-DEMO; first delivery tranche; ECOS DORMANT (CT-1 closure position upheld) |
| Predecessor batch | ALPHA-DEMO:1 (record ALPHA-01) — CLOSED 2026-11-22 · PASS (FM-M7 Fast-Fugue); evidence: `AUTHORITY-CLOSURE-ALPHA-01.md`, `closure-record.md`, `TRANCHE_CLOSURE_REPORT.md` (`.fugue/history/ALPHA-DEMO/ALPHA-01/`); inter-tranche reference `.fugue/state/ALPHA-DEMO/prior-tranche.md` |
| Successor batches | ALPHA-DEMO:3 "Demonstration Readiness and Rehearsal" (recorded successor expectation, commissioning act Completion Condition) |

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| N-R2 | Demonstration First Prioritisation (ADOPTED — opening act) | Where competing implementation choices exist, prioritise: 1. End-User Demonstration Path; 2. Governed Congregation Execution; 3. Operator Visibility; 4. Developer Workflow Polish; 5. Ancillary Tooling. Justified by the ALPHA-DEMO:1 finding that Perspective C is the primary implementation gap while Perspectives A/B are predominantly Exists/Wiring. |

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | `.fugue/state/ALPHA-DEMO/` (tranche-map, prior-tranche, programme-inputs, programme-open-report) and `.fugue/history/ALPHA-DEMO/` (charter, completion model, map, debt register with §A dispositions) — consumed this opening |
| P2 | Predecessor closure evidenced | MET | ALPHA-DEMO:1 CLOSED · PASS (FM-M7, 2026-11-22): `AUTHORITY-CLOSURE-ALPHA-01.md` + `closure-record.md` + `TRANCHE_CLOSURE_REPORT.md` |
| P3 | AP-6 demonstration baseline intact | MET | chorais HEAD `bb596dbe` = origin/main (AP-6 baseline); lattice `a48b2e4` (ALPHA-D1 evidence); delta is additive governance records only (22 uncommitted paths; no baseline content modified — `git status`, 2026-11-22) |
| P4 | Governing inputs available (opening act §Governing Inputs) | MET | ALPHA-01-GAP-ASSESSMENT.md (`tests/results/ALPHA-DEMO/ALPHA-01/`); programme-charter.md (AD-A1, AD-AMD-01 recorded within); FM-M7 closure determination + commissioning act (verbatim, ALPHA-01 directory) |

No PENDING-DECISION, PAUSED, UNMET, or UNKNOWN preconditions were queued; **no A3 decisions were required**.

## 4. Initial Scope & Non-Goals

**Scope (work packages — commissioning act):**
- AD2-WP1 Wiring and Integration Batch — replay assertion wiring; `lattice persist` command; chord visualise path correction; X.9 session-log redirect; VITE_API_ENDPOINT consumption; Presence router mounting; Presence live endpoint integration; arbitration label correction; removal/replacement/exclusion of fabricated metrics from demonstration paths
- AD2-WP2 Live Cognition Demonstration Path — one authoritative provider-backed route via the certified cluster pathway (DP-7-compliant, governed, repeatable, observable, evidence-producing); provider expansion not authorised
- AD2-WP3 End User Demonstration Surface — Prompt → Governed Congregation → Consensus → Governance Evidence → Trace Hash
- AD2-WP4 Lattice Demonstration Visualisation — discovery, governance decisions, fail-closed outcomes, fabric relationships

**Design centre (opening act):** "one screen, one prompt, one congregation, one result, one explanation." Success measured against D1–D4 (+D5 naming where useful).

**Non-goals:** provider ecosystem expansion; governor-runtime activation; mesh federation; DF-B; DF-C; cross-node transparency work; certification systems; stability programmes; RC-focused activities; GOV programme scope; DX programme scope outside demonstration necessity; new concepts beyond ALPHA-DEMO:1-evidenced implementation paths; final product experience; standing-pause lifts; ECOS-G/H/I scope.

## 5. Opening Record

**A1 — Standing-pause lifts:** none required. No standing pause names ALPHA-DEMO:2 or tranche-opening; the opening act binds the tranche to "AP-1 … all standing pauses" (carried, not lifted). Full carried set: `.fugue/history/ALPHA-DEMO/programme-debt-register.md` §B1–§B9 + commissioning-act out-of-scope list.

**A2 — Opening authorisation (verbatim):**

> Authority Confirmation
> ALPHA-DEMO:2 Opening
>
> Programme
> ALPHA-DEMO
>
> Tranche
> ALPHA-DEMO:2
>
> Title
> Implementation and Demonstration Integration
>
> Status
> APPROVED FOR OPENING
>
> …
>
> Authority Outcome
> ALPHA-DEMO:2
>
> OPENING APPROVED
>
> Personnel Pattern:
> Cnfirmed
>
> DECOR-ALPHA-DEMO.2:
> Approved
>
> N-R2:
> Adopted
>
> FM-M7 Progression:
> Authorised
>
> Proceed with fugue-tranche-open for ALPHA-DEMO:2 – Implementation and
> Demonstration Integration. Based on the assessment, this is now the tranche
> most likely to determine whether ALPHA-DEMO succeeds or fails.

Full verbatim act: `AUTHORITY-OPENING-ALPHA-02.md` (this directory). The FM-M7 Closure Determination for ALPHA-DEMO:1 and the ALPHA-DEMO:2 Commissioning Authority Act are recorded verbatim in the ALPHA-01 directory (`AUTHORITY-CLOSURE-ALPHA-01.md`, `AUTHORITY-COMMISSIONING-ALPHA-02.md`).

**A3 — Per-precondition decisions:** none required — all entry preconditions MET with cited evidence (§3).

**DECOR anchor:** DECOR-ALPHA-DEMO.2 (APPROVED — opening act, "DECOR-ALPHA-DEMO.2: Approved").

**Standing pauses carried forward:** ADR-RX-01; post-closure cluster activation authority gate; O-R10; DP-7 claim boundary (remote Ollama `gemma4:12b` — governs AD2-WP2/AC-4); XM8 freeze; HITL-3 corpus sentinels; protected areas; thirteen ECOS-F pauses incl. Lattice DF-B/DF-C uncommissioned; AP-6 baseline preservation; commissioning-act out-of-scope list.

**Transition confidence score:** 55 (MEDIUM) — TIER-2 provenance (−10) offset by explicit predecessor closure + FM-M7 evidence +15, complete grants +10, all preconditions MET +15, consistent lineage +10, state/repo agreement +10. Disclosure: programme-open artefacts serve as the startup-state evidence base (same disclosed substitution as :1); registry row (refresh 41, OPEN · INTER-TRANCHE) matched observed state at consult; this opening changes programme state and a registry refresh is proposed, not self-applied.

## 6. Authority Context (FM-M3 — informational)

Captured from the opening act (informational, non-authoritative, non-scope-creating):

> I would explicitly state:
>
> ALPHA-DEMO:2 is not auhorised to broaden scope beyond the implementation
> paths already evidenced by ALPHA-DEMO:1.
>
> Success should be measured against: D1 D2 D3 D4 (+ D5 naming where useful)
> rather than introducing new concepts.
>
> The strongest finding in the assessment was:
>
> "one screen, one prompt, one congregation, one result, one explanation."
>
> That should remain the design centre of the tranche.

Expected exit condition (verbatim shape): Developer Create→Validate→Execute→Replay→Inspect; Operator Observe→Trace→Govern→Verify; End User Ask→Receive→Understand→Trust — each demonstrable end-to-end; "the 'Governed Congregation' scenario becomes executable outside the test suite and visible to all three audience types."

Governing Inputs bound by the act: ALPHA-01-GAP-ASSESSMENT.md findings; ALPHA-DEMO Charter; AD-A1; AD-AMD-01 (AD-S-11 [sic — AD-SC-11] and AD-SC-12); FM-M7 Closure Determination for ALPHA-DEMO:1; ALPHA-DEMO:2 Commissioning Authority Act.

Full verbatim record: `AUTHORITY-OPENING-ALPHA-02.md`.

## 7. Opening Session Actions

- Phase 1: governance core + decor-model loaded; programme artefacts consumed; registry consulted (refresh 41, ALPHA-DEMO OPEN · INTER-TRANCHE — matched observed state).
- Phase 2: all transition preconditions PASS — inter-tranche state evidenced (prior-tranche.md; tranche-map :1 `[x]`); no active-tranche marker; predecessor closure evidenced; TIER-2 charter consumed (authority-verbatim commissioning act + named substitutes); no dormancy marker in the ALPHA-DEMO domain.
- Phase 3: interview satisfied by the opening act (identity, personnel, anchor, N-R2, governing inputs, scope, exit expectations); A1 none required; A2 captured verbatim; A3 none required.
- Phase 3A: authority context captured from the act (§6); no additional context requested.
- Phases 4–7: active-tranche marker, tranche DECOR (five sections per decor-model §3), promoted records (this log, DECOR, open summary), tranche-map `[>]`, open report, results directory.
- No implementation work performed during opening; opening is a governance operation only.

*End of opening record.*

## 8. Execution Commencement (2026-11-22)

- Authority direction received and recorded verbatim: `AUTHORITY-EXECUTION-ALPHA-02.md` — ALPHA-DEMO:2 execution authorised to begin immediately under FM-M7 / AP-1 / AP-2 / AP-6 / N-R2.
- Execution order bound: Priority 1 = D1 (UI↔backend addressing), D3 (execution surface exposure), D2 (live cognition route rehearsal); Priority 2 = D4 (explanation surface — governance outcomes, consensus ordering, dissent visibility, trace hash visibility); Priority 3 = operator surfaces (Presence router mounting, live endpoint integration, event production, fabricated-metric removal); Priority 4 = developer polish (replay assertion wiring, lattice persist, chord visualise correction, arbitration naming correction); Priority 5 = Lattice DOT visualisation + governance overlay + fail-closed visibility.
- First demonstrable milestone: One Screen · One Prompt · One Congregation · One Result · One Explanation — to be demonstrated before secondary visualisation or polish work.
- Implementation constraint reiterated: no work materially expanding scope beyond ALPHA-DEMO:1 findings; excluded: provider expansion, governor runtime activation, mesh membership, mesh placement, cross-node transparency, certification, stability, general ECOS reactivation.
- Progress assessed against the ability to execute the "Governed Congregation" scenario outside the test environment, visible through the emerging end-user experience.

*Execution records follow in §9+.*

## 9. Execution Records (2026-11-22)

### §9.1 — D2: Live Cognition Route (deterministic evidence COMPLETE; live crossing BLOCKED on endpoint)

**Key discovery (plan reshaping):** the certified demo path does not use `cognition/provider/ollama.py`. The CLI `--provider` route goes `handle_cognition_run` → `build_cli_provider_transport` (`chorais/cli/provider_transport.py`) → `execute_delegated_provider_request` → hub provider registry → the production transport (`chorais/providers/ollama_runtime_transport.py` — `think:false`/`stream:false`/600s timeout/loud `TypedProviderError`, Batch N N1 ratified). Legacy-client fixes (think/stream, error-as-answer, timeout) were **re-scoped out**: legacy client untouched per AP-6; its error-as-answer marker contract is codified by `tests/verification/test_providers_dark.py` and stays excluded from demo claims per AC-6.

Implemented:
1. `chorais/cli/provider_transport.py` — added `activate_ollama_production_backend(hub, *, provider_name="ollama")` + `OLLAMA_PRODUCTION_METADATA_EXTENSIONS`. Base URL from **`CHORAIS_OLLAMA_ENDPOINT`** (loud `ValueError` if absent — no silent localhost; deliberately does NOT consume legacy `OLLAMA_ENDPOINT`, which is path-suffixed `.../api/generate` and would double-suffix). Timeout from `OLLAMA_TIMEOUT_SECONDS` (default 600). Idempotent. Registers via `register_ollama_production_provider` with fc003b-ratified metadata pattern (from `tests/results/ECOS/ECOS-E/fc003b-validation-live-consumption.py`).
2. `chorais/cli/cognition_integration.py` — handler calls activation when `provider_name == "ollama"` inside the existing `if provider_name:` branch (deterministic unset path byte-identical).
3. New suite `tests/unit/test_alpha_demo_02_ollama_activation.py` — 5 tests: registration conformant (backend type, transport endpoint, `configuration_admission.status=="admitted"`), loud no-endpoint failure, idempotency, handler-route loud failure without endpoint, handler route reaching transport against inert endpoint `http://127.0.0.1:9` (loud failure).

**D2 blocker (recorded, not fabricated):** DP-7 endpoint `http://192.168.68.86:11434` unreachable (connection refused). Per PR4 posture ("skipped stays skipped, never recorded as passed") the live crossing is NOT claimed. Live CLI rehearsal (command recorded in tranche plan) to be run and evidenced here when the endpoint returns.

### §9.2 — D3: Execution Surface Exposure (COMPLETE)

Implemented:
1. `sutarti/runtime/core.py` — `execute()` restructured: `if chord_file:` (unchanged), `elif actor_reference or provider:` → `_execute_congregation_via_chorais(execution_context)`; else legacy `"No chord file specified"` failure (pre-existing contract preserved byte-shape: error + exec_id, no status key). New method mirrors handler Mode B wiring exactly: `_build_chorais_delegation_hub()` (injectable seam → `build_runtime_hub()`), ollama activation seam, `build_cli_delegation_request`/`build_cli_provider_context`/`build_cli_provider_transport`, `run_cognition_delegation(..., trace_collector=...)`, `persist_run_trace_artefact(...)` (default `outputs/traces/`); returns completion dict with `output`, `selected_persona_id`/`consensus_ranking` (persona shape `outputs["output"]`/`outputs["provider"]` and cluster shape `outputs["selected_output"]`/`outputs["ranked_persona_ids"]` both handled), `provider_attribution`, `governance_outcomes`, `trace_hash`, `trace_artefact`. Loud pre-checks (actor_reference / actor_type∈{persona,cluster} / provider / model); exception → `status:"failed"` + `error` (AP-1: never error-as-output).
   - **Truthfulness gate amendment (recorded):** the original gate `actor_reference AND provider` routed provider-only or actor-only requests to the misleading legacy chord-file message; amended to `actor_reference OR provider` so half-specified congregation requests fail on the loud pre-checks instead (AP-1). True legacy case (neither field) untouched.
2. `sutarti/web/api.py` — `ExecuteRequest` gains optional `actor_reference/actor_type/provider/model`; `/api/execute` passes them through (additive; absent fields = unchanged behaviour).
3. New suite `tests/unit/test_alpha_demo_02_congregation_endpoint.py` — 7 tests via FastAPI `TestClient` over a real `SutartiRuntime` whose delegation seam returns the real `build_runtime_hub()` + registered `MockProviderAdapter` (ECOS-D:5 R5 harness pattern): (1) full persona congregation POST → completed, output==mock, provider attribution, trace_hash non-empty, real trace persistence redirected to tmp; (2) legacy no-chord contract preserved; (3) missing model / (4) unsupported actor_type / (5) empty actor_reference / (6) missing provider loud pre-checks; (7) unknown provider loud failure.

**Contract finding (recorded, not a defect):** the plain provider path carries `governance_outcomes == {}` per ratified D-M5.3-4 (`governance_outcomes={}, traces=()` on the provider path; HITL-3 Batch M). Governance outcomes populate when governance evaluation stamps metadata. The D4 explanation surface must render outcomes when present and never fabricate them when absent (AP-1). Trace hash is the always-present determinism evidence on this path.

### §9.3 — D1 + D4: End-User Surface and Backend Addressing (code complete; live demo pending DP-7 endpoint)

**D1 — UI↔backend addressing (COMPLETE):**
1. `sutarti/web/api.py` — `create_sutarti_api` gains `CORSMiddleware` (origins from `SUTARTI_CORS_ORIGINS`, comma-separated, default `*` as an explicit demonstration posture — not a production claim, AP-1; `allow_credentials=False`). Without this the browser blocks the preflighted POST `/api/execute` from the Presence dev server (different origin from the runtime endpoint) — the missing interoperability layer behind the D1 wiring gap, authorised under Charter §6 runtime enhancements.
2. `presence/src/lib/api/config.ts` — first consumer of `VITE_API_ENDPOINT` (produced by `chorais/cli/presence_runner.py:86-90`, previously read by nothing). Empty/undefined falls back to same-origin relative paths, preserving the existing relative-fetch behaviour of all other API modules (additive).
3. Evidence: `tests/results/ALPHA-DEMO/ALPHA-02/AD2-D1-wiring-smoke.py` + `.log` — real uvicorn-served Sutarti API: browser-shaped CORS preflight (Origin + Access-Control-Request-Method) returns CORS headers; Origin'd POST `/api/execute` reachable cross-origin; congregation route without `CHORAIS_OLLAMA_ENDPOINT` fails loudly (error names the missing config, no `output` key — AP-1); legacy no-chord contract preserved. **PASS (6/6 checks).**

**D4 — End-user demonstration surface (COMPLETE):**
1. `presence/src/lib/api/congregation.ts` — typed client for the congregation path; response types mirror the runtime contract (`_execute_congregation_via_chorais`); module docstring carries the AP-1 rendering rule.
2. `presence/src/routes/congregation/+page.svelte` — the one-screen surface: one prompt (textarea, Enter to ask) → governed congregation (persona `analyst@1.0.0`, DP-7 route `ollama`/`gemma4:12b`) → answer panel → explanation panel ("Why you can trust this answer"): executed-by attribution + provider, consensus ranking when present, governance outcomes when present (plain provider path carries `{}` per D-M5.3-4 — rendered only when populated, never fabricated), trace hash, execution identity. Failures render as failures, never as answers (AP-1). Sidebar nav link "Congregation" added (first item).
3. `npm run build` verified — static site written to `chorais/web/static` per INTEGRATION.md build path (bundle refresh is the designed build output; user commits).

**Demo posture note (recorded):** the congregation route sits behind the existing Presence auth gate (layout contract unchanged — AP-6 additive). The runbook includes the login step. Friction assessment deferred to rehearsal (ALPHA-DEMO:3) if the Authority finds it unacceptable for the end-user journey.

**Live first-milestone demo remains pending the DP-7 endpoint** (§9.1 blocker): page → CORS → API → pipeline wiring is verified deterministically (TestClient + real-HTTP smoke + build); the gemma4:12b crossing completes the milestone when `http://192.168.68.86:11434` returns.

### §9.4 — Validation evidence (cumulative, post-D1/D4)

- `tests/results/ALPHA-DEMO/ALPHA-02/AD2-WP2-WP3-D1-validation-suite.log` — **73 passed**: D2 activation 5, D3 endpoint 7, ECOS-D:5 real-wired 10, sutarti execution fastlane/golden + local service fastlane/golden + integration + X.27 security (46) + the CORS-affected suites re-run.
- `tests/results/ALPHA-DEMO/ALPHA-02/AD2-D1-wiring-smoke.log` — real-HTTP D1 wiring smoke PASS.
- Earlier runs this session: D2 suite + ECOS-D:5 regressions 15/15; provider cluster path + 4 provider suites 22 passed 1 skipped (the skip is the DP-7 live crossing — stays skipped per PR4).

### §9.5 — Next

1. D2 live crossing + first-milestone demo when the DP-7 endpoint returns (§9.1 blocker).
2. Priority 3 — operator surfaces: Presence router mounting, live endpoint integration, event production, fabricated-metric removal from demo paths (`/api/runtime/summary` fixtures, `chorais sutarti start` banner, hardcoded presence metrics, replay-validator `is_valid=True`).
3. Priority 4 — developer polish: replay assertion wiring, lattice persist, chord visualise correction, arbitration naming correction.
4. Priority 5 — Lattice DOT fabric visualisation + governance overlay + fail-closed visibility.

### §9.6 — Priority 3 Commission Received: AD2-WP3-OPS (Operator Visibility and Truthfulness Integration) (2026-11-22)

**Commission recorded.** The Authority commissioned the Priority 3 package (AD2-WP3-OPS) with five work packages: WP3.1 Presence Runtime Activation; WP3.2 Live Event Production; WP3.3 AP-1 Truthfulness Audit; WP3.4 Operator Execution Traceability; WP3.5 Demonstration Operator Dashboard Certification. Parallelisation: WP3.1+WP3.2+WP3.3 → converge WP3.4 → WP3.5. Scope quoted verbatim from the Authority commission (binding; transcription artefacts in the source are noted in the record header, not corrected).

**WP3.3 pre-implementation verification (evidence-led, per executor mode):**

1. `sutarti/web/api.py` `/api/observe` (L272-294) — REAL: reads `runtime.observability_log`. `/api/presence` (L298-302) — REAL: runtime presence state. `/api/presence/cluster` (L304-316) — REAL: mesh membership state.
2. **`/api/presence/health` (L573-586) — NOT fully real (AP-1 risk confirmed):** `healthy_count` is derived by counting only the local node (`# Simplified` — all peers implicitly counted unhealthy), and `avg_response_time_ms: 5.0` is hardcoded with no measurement source. Disposition: Replaced (compute healthy/unhealthy from actual peer health status; remove the unmeasurable fabricated latency metric).
3. **`/api/presence/observability` (L588-597) — partially real:** `total_events` is real; `events_per_second: 10.0`, `error_rate: 0.0`, `average_latency_ms: 5.0` are hardcoded constants. Disposition: Replaced (retain real `total_events`; remove fabricated rate/latency/error constants that have no measurement source).
4. **Consumer check:** `presence/src/lib/api/presence.ts` defines client functions for both endpoints, but no Presence route/page imports them — the fabricated fields are on **no current demonstration path**. The HITL-2 tests (`tests/test_hitl_2_presence_websockets.py`) are self-mocking (construct their own response dicts; never call the real endpoints), so the fixture shapes are not pinned by tests. Fixing the endpoints is therefore safe and improves AP-1 posture; the frontend interface types are updated in the same motion.
5. Web-app fixture routes (`chorais/chorais/web/routes/runtime.py` `/summary|/story|/artifacts|/operator`) — confirmed entirely fabricated (hardcoded 0.95 confidences, canned narrative, `envelope_hash="abc123def456"`). Disposition per handoff plan: Excluded from demonstration paths (demo serves operator surfaces from the sutarti origin; fixtures left in place per AP-6 — web-app process has no execution to report).
6. W6 wiring gap confirmed: `chorais/web/live/` machinery complete but mounted nowhere in `chorais/web/app.py`. WP3.1 mounts it.
7. Blocking-execute risk confirmed: sutarti `/api/execute` is `async def` but calls sync `runtime.execute(...)` directly — a 600 s provider timeout would freeze the event loop and starve WS heartbeats (AC-P35-1 "observed from initiation through completion" impossible). Fix: `run_in_executor` offload (Charter §6 execution plumbing).

**Implementation posture (recorded):** operator demo backend = the sutarti process (single origin: real execution + real observability). Sutarti gains a live bridge reusing `chorais.web.live` machinery (AP-4): WS `/ws/live` (session=None — RBAC check skipped by design for the demonstration origin), polling `GET /api/live/{channel}`, real `GET /api/runtime/summary` and `GET /api/runtime/artifacts`, execution event production from real observability callbacks + real route-level completion/failure publication, and a guarded SPA static mount at `/`. `chorais/web/app.py` additionally mounts the live router (satisfies W6 literally); its feed is truthful-but-idle (no publishers in that process).

### §9.7 — WP3.1–WP3.5 Implementation Record (2026-11-23)

All five operator packages implemented additively (AP-6); the fixture-backed web-app routes were left in place, excluded from demonstration paths per §9.6 disposition.

1. **Additive live events** (`chorais/chorais/web/live/events.py`): `ExecutionEvent` (channel `executions`; carries exec_id/phase/actor/provider/trace_hash/governance_outcomes/output/error — result fields populated only when real, never fabricated per AP-1) and `ArtifactsListEvent` (channel `artifacts`, shape `{data:{artifacts:[...]}}` matching the dashboard contract). Both added to the `LiveEvent` union.
2. **`sutarti/web/live.py` — `SutartiLiveBridge`** (WP3.2): reuses `chorais.web.live` machinery (AP-4). Sources: `runtime_summary` from real `get_health()`; `artifacts` from real trace dir listing (default `outputs/traces/`, cwd-rooted; `create_sutarti_api(runtime, artifacts_dir=...)` param added); `executions` — started/failed translated from real observability callbacks (regex `exec-\d+` on real log messages, params from context), completed/result-failed published at route from the real result dict via `publish_execution_result()`. Sync observability callbacks bridge to the running loop via `attach_loop()` + `run_coroutine_threadsafe`.
3. **`sutarti/web/api.py` wiring** (WP3.1): bridge created after the CORS block; startup event publishes an initial real snapshot (summary + artifacts); WS `/ws/live` (session=None — documented demonstration posture); polling `GET /api/live/{channel}` (204 when empty — AP-1, nothing invented); real `GET /api/runtime/summary` + `GET /api/runtime/artifacts`; **execute route offloaded to `run_in_executor`** (§9.6 finding 7 — a 600 s provider timeout can no longer freeze the event loop), then publishes completion/failure from the real result; guarded SPA static mount at `/` (after all routes; `chorais/web/static` from `Path(__file__).parents[2]`).
4. **WP3.3 truthful fixes**: `/api/presence/health` — healthy/unhealthy now derived from real peer health status; the fabricated `avg_response_time_ms: 5.0` removed. `/api/presence/observability` — retains real `total_events`; fabricated `events_per_second/error_rate/average_latency_ms` constants removed. Frontend interface types updated in `presence/src/lib/api/presence.ts` (HITL-2 tests are self-mocking and do not pin these shapes — §9.6 finding 4).
5. **W6 closure**: `chorais/chorais/web/live/routes.py` (WS `/ws/live` + polling `/api/live/{channel}`, session extracted from `websocket.state` with try/except), mounted in `chorais/web/app.py` before the static mount. Truthful-but-idle in that process.
6. **Banner fix** (`sutarti/cli/main.py`): `_print_startup_banner` gains a `status` param; the banner is printed AFTER `runtime.startup()` with the real status (was a pre-startup placeholder).
7. **New suite `tests/unit/test_alpha_demo_02_operator_live.py` — 12/12 PASS**: AC-P31-1/2/3, AC-P32-1/2/3, AC-P33-4, AC-P34-1/2/3/5, WS subscription (session=None), empty-channel 204, presence health/observability truthfulness, web-app router paths. Harness mirrors the congregation suite: real `build_runtime_hub()` + `MockProviderAdapter` (`ecosd5-mock`), `persist_run_trace_artefact` redirected to tmp, bridge `artifacts_dir` pointed at the same tmp.
8. **Presence `/operator` surface** (`presence/src/routes/operator/+page.svelte`): executions event feed (exec_id/phase/actor/trace hash/governance-when-present/output/error), real `/api/runtime/summary` status strip, truthful empty state; never fabricates absent governance. Sidebar "Operator" link added. `npm run build` verified → `chorais/web/static` refreshed.

### §9.8 — Live Evidence: DP-7 Endpoint Returned; WP3.5 Certification and D2 Rehearsal PASS (2026-11-23)

**The §9.1 blocker has cleared.** The DP-7 endpoint `http://192.168.68.86:11434` is UP (`/api/tags` lists `gemma4:12b`). Live provider crossings now work. Evidence:

1. **WP3.5 LIVE certification: PASS (14/14)** — `tests/results/ALPHA-DEMO/ALPHA-02/AD2-WP35-OPS-CERTIFICATION.py` + `.log`. Real uvicorn sutarti server (real `runtime.startup()`), live congregation execution `ollama`/`gemma4:12b`, 62 s elapsed, real model output, real trace hash present, real trace artefact persisted, completion event on the polling channel matching the real result, artifacts channel updated with the real trace, failure event from unknown provider rendered truthfully, 204 on empty channel, SPA served at `/`. Command: `CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434 python tests/results/ALPHA-DEMO/ALPHA-02/AD2-WP35-OPS-CERTIFICATION.py`.
2. **D2 live CLI rehearsal: PASS** — `tests/results/ALPHA-DEMO/ALPHA-02/AD2-D2-live-rehearsal.log` + `AD2-D2-live-rehearsal-trace.json` (3350 bytes). Command: `CHORAIS_OLLAMA_ENDPOINT=... python -m chorais.cli.main cognition run "..." --persona analyst@1.0.0 --provider ollama --model gemma4:12b --trace-out ...`. Real envelope, 194 completion tokens, `done_reason: stop`, `trace_hash: ea702c122b9098dabc21dbf7a318a953692e98f8847de9b6bc78add909c33592`, `replay_metadata.delegation_identity` present. The Priority 2 live cognition route (AD2-WP2) is now demonstrated against the certified provider.

Standing note for all future claims: never assert the live crossing is blocked without rechecking `curl -s -m 5 http://192.168.68.86:11434/api/tags`.

### §9.9 — Persona-Container Presentation Decision (2026-11-23)

**Live-output finding:** the analyst persona output is a JSON container (provider metadata `container_type: "json"`) with fields `argument`, `confidence` (e.g. 0.95), `dissent` (array). Raw JSON renders poorly on the one-screen surface and hides exactly the trust surfaces AD-SC-12 requires.

**Decision (AP-1-compliant):** presentation-only extraction. The congregation answer panel renders `container.argument` when the real output parses as the persona container contract `{argument, confidence, dissent, ...}`; persona-reported confidence and recorded dissent render in the explanation panel, labelled by persona-report provenance; the full raw container remains visible under a "Raw output" `<details>` toggle. The operator surface applies the same extraction to the output display (argument, falling back to raw). The displayed values are the real output's own fields, never invented; non-container outputs render raw unchanged. Implemented in `presence/src/routes/congregation/+page.svelte` and `presence/src/routes/operator/+page.svelte`; `npm run build` verified → `chorais/web/static` refreshed (09:21).

### §9.10 — Validation Bundle (cumulative, post-WP3 + presentation extraction) (2026-11-23)

- `tests/unit/test_alpha_demo_02_operator_live.py` + `tests/unit/test_alpha_demo_02_congregation_endpoint.py` — 19 passed.
- Regression bundle — **238 passed**: web-app X.27, HITL-2 presence websockets (`tests/test_hitl_2_presence_websockets.py`), plugin web metadata X.27, `tests/unit/web/live`, HITL-1 Batch B, operator-live suite, congregation endpoint suite.
- Live evidence: §9.8 (WP3.5 14/14; D2 rehearsal PASS).
- WP3.5 re-run posture: certification already PASSED live; the congregation template edit does not affect the operator certification path — the bundle refresh (09:21) covers the presentation change. Re-run only if operator surfaces change materially.

### §9.11 — Next

1. Truthfulness audit report (WP3.3, AC-P33-5) — see `tests/results/ALPHA-DEMO/ALPHA-02/AD2-WP3-OPS-TRUTHFULNESS-AUDIT.md`.
2. Priority 5: Lattice DOT fabric visualisation + governance overlay + fail-closed visibility.
3. Then AC-1…AC-7 posture assessment; remaining work is scenario preparation, rehearsal, presentation, runbook production (ALPHA-DEMO:3 commissioning).

### §9.12 — Priority 4 Execution Record: Developer Polish Batch (2026-11-23)

All four Priority 4 items implemented and validated (developer polish, subordinate to the end-user path per N-R2):

1. **Replay assertion wiring** (`chord/test_runner/replay_validator.py`, `chord/test_runner/cli.py`): `validate_replay` gains `expected_digest` — with an expected digest it performs a real assertion (validity = computed canonical SHA-256 equals expected; mismatch reported, never silently accepted); without one it computes the digest and reports honestly that no assertion was performed (AP-1). `run_pipeline` wires the recorded golden payload's digest as the expected digest whenever a golden file exists and the run is not generating/updating it — the replay stage is now a genuine recorded-payload assertion, additive to the existing golden-stage comparison (a replay failure implies a golden failure; no new false failures possible). Ingestion stub docstring removed.
2. **`chord visualise` path correction** (`chord/cli.py`, `chord/cli_helpers/visualiser.py`): `generate_mermaid_from_chord` parses `.chord` sources through the frozen ingestion contracts (same chain as `lint_chord_source`: `parse_chord_text` → `IRBuilder` → default-scena fallback → `EffectiveIRBuilder`) and renders stages/transitions as a scena-shaped Mermaid diagram via the existing generator (AP-4, no execution, no export intermediate). `_handle_visualise` no longer refuses the input it advertises; ingestion failures surface loudly (`[error]`, exit 1), never as diagrams (AP-1). Verified live: `python -m chord.cli visualise examples/chord/basic.chord` renders the real ReadFile→ValidateAndSplit→Complete graph with goto/on_error labels; malformed input exits 1 with the parse error.
3. **Arbitration label correction** (`chorais/runtime/cluster_executor.py`): the default host arbitration is first non-empty output in sorted persona order — relabelled `"strategy": "first_non_empty"` (was the dishonest `"first_success"`). Consensus-into-arbitration wiring was NOT implemented (O-R10 forbids it without its own discipline); the label is corrected, not the strategy upgraded. Three pinned tests updated (`test_cluster_executor.py`, delegation golden + integration). No other consumers of the label exist; historical ECOS evidence XMLs untouched per AP-6.
4. **Lattice persist subcommand** (`lattice/cmd/lattice/main.go`): `lattice persist -provider P -location L [-payload TEXT | -file PATH]` exercises the realised `Store.Persist` surface (IA-01) — document validated against the generated contract layer, atomic persist, duplicate identity ET-1 fail closed, validation failure ET-1 fail closed. Usage text updated. Four new CLI tests (`main_test.go`): persist+enumerate round-trip (`PERSISTED: FA-ASSERTION/asrt-positive-001`), usage errors (exit 2), duplicate fail-closed (exit 1, `record already exists`), invalid document fail-closed. **Lattice build green; `go test ./cmd/lattice/` PASS.**

**Validation:** chord/cluster suites 60 passed (cluster executor, delegation golden + integration, HITL-1 Batch A visualiser, CLI-unification fastlane — one fastlane fake updated for the new `expected_digest` kwarg); replay/golden sweep 80 passed + 25 subtests (HITL-3 Batch D replay validation, P3 CLI trace persistence, replay_golden, distributed replay golden X.27); demo suites + provider cluster path 29 passed.

**Audit amendment:** truthfulness audit item 8 disposition updated from DEFERRED to CORRECTED (see `AD2-WP3-OPS-TRUTHFULNESS-AUDIT.md`).

### §9.13 — Next

1. Priority 5: Lattice DOT fabric visualisation + governance overlay + fail-closed visibility.
2. Then AC-1…AC-7 posture assessment; remaining work is scenario preparation, rehearsal, presentation, runbook production (ALPHA-DEMO:3 commissioning).

### §9.14 — Priority 5 Execution Record: Lattice Fabric Visualisation (AD2-WP4) (2026-11-23)

AD2-WP4 implemented and validated (Priority 5 per N-R2 — demonstration asset, not critical path):

1. **Fabric package** (`lattice/internal/fabric/fabric.go`): `Build(store, classes)` walks real store surfaces only — `Enumerate` → revalidating `Retrieve` → generic `RecordReference` tree-walk of `{target_class, identifier}` mappings labelled by enclosing document field. Nodes = persisted records; edges = canonical references (sorted, deduped — deterministic). **Governance overlay:** stored record that fails retrieval validation renders as a DENIED node (fail-closed visible per AC-5); referenced-but-absent identity renders as an unresolved node (dashed). `DOT()` emits a digraph with class-coloured nodes plus a legend cluster stating the admission-gate/fail-closed contract. No fabricated nodes or edges: a record with no references produces no edges (truthful).
2. **Regeneration-gate constraint discovered and honoured:** the initial implementation placed a hand-written accessor (`ContractClassIDs()`) in `internal/contract/gen/` — `TestCertificationMatrixPasses` (`internal/certify/certify_test.go`) failed it as "unexpected file in generated dir". Fix: the accessor was moved into `engineTemplate` (`internal/registergen/generate.go`, with `"sort"` added to the generated import block) and the hand-written file deleted. Regenerated via `go run ./cmd/registergen`; `go run ./cmd/registergen -verify` REGENERATION GATE: PASS (empty diff). `fabric.go` imports the generated accessor via the standard `gen` alias, matching the fs-provider pattern.
3. **`lattice fabric` subcommand** (`lattice/cmd/lattice/main.go`): `lattice fabric -provider P -location L [-class CLASS]...` (repeatable classes; default = all known classes). Usage text updated. Live CLI verification: persist of `tests/fixtures/generated/fa-collection-positive-full.yaml` (`PERSISTED: FA-COLLECTION/fa-collection-001`) then `lattice fabric -provider filesystem -location …` renders the real DOT graph with the governance legend; the collection record correctly shows no edges (`Lineage: {}` is empty — truthful). Missing provider/location fail closed loudly (ET-1).
4. **Tests** (`lattice/internal/fabric/fabric_test.go`, 4 tests): fixture build with 4 labelled edges + unresolved target; corrupt-on-disk record → DENIED overlay; DOT determinism (two builds byte-identical); legend + node rendering.

**Validation:** `go build ./...` OK; `go test ./...` all packages PASS, including `internal/fabric`, `cmd/lattice`, `internal/registergen`, and `internal/certify` — `TestCertificationMatrixPasses` PASS (0.08s), confirming regeneration and drift gates hold with the template-emitted accessor. Live smoke re-run post-regeneration (persist + fabric) PASS.

**AP-1 posture:** every node, edge and overlay state in the fabric output originates from real store surfaces; no fixture, placeholder or synthetic relationship is rendered. AC-5 surfaces (discovery, fabric navigation, governance denial, fail-closed behaviour) are covered by `lattice discovery` + `lattice fabric` + fail-closed persist semantics, using real Lattice artefacts.

**Scope note (flagged, not assumed):** AD2-WP4 specifies "a visual representation … supporting demonstration objectives", which the DOT CLI command satisfies. Surfacing the fabric inside the presence dashboard would be additional scope and is NOT commissioned under ALPHA-DEMO:2.

### §9.15 — Acceptance-Criteria Posture Assessment (2026-11-23)

AC-1…AC-7 posture assessed and recorded in `tests/results/ALPHA-DEMO/ALPHA-02/AD2-AC-POSTURE-ASSESSMENT.md`:

- AC-1 Developer — READY, PENDING REHEARSAL (chain implemented and suite-validated; continuous scripted journey belongs to :3).
- AC-2 Operator — SATISFIED (WP3.5 certification 14/14, truthfulness audit).
- AC-3 End User — SATISFIED (D1–D4 live, DP-7 route, persona-container presentation).
- AC-4 Governed Congregation — SATISFIED (live multi-persona, real governance artefacts; `first_non_empty` honestly labelled; O-R10 respected).
- AC-5 Lattice — SATISFIED (discovery + fabric DOT + fail-closed persist, real artefacts, certification gates green).
- AC-6 AP-1 — SATISFIED (9/9 dispositions, item 8 CORRECTED).
- AC-7 Alpha Readiness — READY, PENDING REHEARSAL; residual is scenario preparation, rehearsal, presentation, runbook production.

Recommendation recorded: commission ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal. One scope decision flagged for the Authority (not assumed): surfacing `lattice fabric` in the presence dashboard would exceed the :2 commission, which the DOT CLI command satisfies.

### §9.16 — Next

Awaiting Authority determination on ALPHA-DEMO:2 completion and ALPHA-DEMO:3 commissioning.

---

## 10. Tranche Closure (2026-11-23)

**ALPHA-DEMO:2 CLOSED · PASS** — FM-M7 Fast-Fugue Acceptance and Closure Act (authority-verbatim: `AUTHORITY-CLOSURE-ALPHA-02.md`, this directory).

Acceptance findings AF-1…AF-6 all PASS. Authority accepted the assessed AC posture (`AD2-AC-POSTURE-ASSESSMENT.md`); the strategic determination "ALPHA-DEMO no longer lacks implementation capability. The primary remaining challenge is demonstration quality, coherence, repeatability and audience communication." governs the programme transition from construction into readiness and rehearsal activity.

Successor commissioned authority-verbatim (`AUTHORITY-COMMISSIONING-ALPHA-03.md`, this directory): **ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal**. AD3-WP3 determines Lattice is a first-class demonstration asset (AC-3.5 integration into the demonstration experience), resolving the scope question this tranche had flagged in §9.15. Successor expectation after :3: ALPHA-DEMO Demonstration Validation Review and Programme Closure Determination.

Close summary: `TRANCHE_CLOSE_SUMMARY.md` (this directory). Executor log closes at §10; all standing pauses carried unlifted.

**ALPHA-DEMO:2 — STATUS: CLOSED (PASS). Session log end.**


