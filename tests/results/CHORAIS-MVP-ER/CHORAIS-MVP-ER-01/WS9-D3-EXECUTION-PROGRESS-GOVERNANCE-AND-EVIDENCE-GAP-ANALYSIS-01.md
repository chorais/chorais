# D3 — Execution Progress, Governance and Evidence Gap Analysis 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D3 — Execution Progress, Governance and Evidence Gap Analysis 01 |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DESIGN ASSESSMENT EVIDENCE — READ-ONLY INSPECTION / NO PRODUCT IMPLEMENTATION |

**Evidence basis:** HEAD `6c65cdba`, branch `main`. Every claim grounded in direct file inspection at this HEAD; line numbers cite inspected files. Items not directly verified are marked INFERRED or UNVERIFIED. Companion deliverables: WS9-D1 (inventory), WS9-D2 (coverage matrix). This deliverable discharges AC-03/AC-04/AC-05/AC-06 remainder and ADD-AC-01/ADD-AC-02 remainder/ADD-AC-04.

---

## 1. Scope and method

This analysis establishes, at the current tree:

1. the **complete Presence → Sutarti → Chorais request path** for the implemented browser loop (ADD-AC-01);
2. the **Chord-file execution gap** precisely (AC-03);
3. the **execution progress / lifecycle gap**, distinguishing existing runtime events from instrumentation that would have to be built (AC-04) — without assuming WebSockets (they already exist, §4);
4. **governance refusal and canonical typed failure** presentation gaps across **both** boundaries (Presence↔Sutarti and Sutarti↔Chorais) (AC-05);
5. **provenance / evidence / journal / replay** presentation gaps across both boundaries (AC-06);
6. a consolidated **Sutarti capability/gap register** per the Binding Addendum (ADD-AC-02 remainder), with the boundary-preservation findings (ADD-AC-04).

Method: file-level inspection of `presence/src/**`, `sutarti/web/**`, `sutarti/runtime/core.py`, `chorais/runtime/**`, `chord/bootstrap/run_chord.py`, plus the bounded test runs recorded in D1 §8. No prior assessment claim is inherited without re-verification (the stale G-12 claim "no route subscribes to the executions channel" is **corrected** in §4 — the `/operator` page does subscribe).

---

## 2. ADD-AC-01 — Presence → Sutarti → Chorais request path (verified)

### 2.1 Actor path (implemented today — persona/cluster delegation)

| # | Hop | Concrete evidence |
|---|---|---|
| 1 | **Browser UI** — user submits ask on `/personas`; `ask()` builds `ActorRequest{query, actor_reference, actor_type, provider:'ollama', model:'gemma4:12b'}` and POSTs it | `presence/src/routes/personas/+page.svelte:127-191` |
| 2 | **Client API call** — `apiFetch` (double-submit CSRF header `X-CSRF-Token`) wraps `POST /api/execute` | `presence/src/lib/api/csrf.ts`; `presence/src/lib/api/personas.ts:34-40` (request type), `:92-109` (execute call) |
| 3 | **Dev transport** — Vite proxy forwards `/api/*` to Sutarti origin (`VITE_API_ENDPOINT`, default `http://localhost:8080`) | `presence/vite.config.ts:14-33` |
| 4 | **Sutarti admission** — FastAPI route `POST /api/execute` behind `OperatorAuthMiddleware`; `require_permission(ROUTE_PERMISSIONS[...])` = EXECUTE per `chorais.web.rbac` | `sutarti/web/api.py:548` (route), middleware/permissions per D1 §5; route handler raises mapped errors via `raise_api_error` (`api.py:580-590`) |
| 5 | **Runtime dispatch** — `SutartiRuntime.execute(request)` selects actor path for persona/cluster `actor_type` | `sutarti/runtime/core.py:260` (`execute`), actor branch → `_execute_congregation_via_chorais` (`core.py:573-696`) |
| 6 | **Chorais execution of record** — `run_cognition_delegation` drives Scena → Cluster → Persona → Registry → provider; returns `ActorResult` with `trace_hash`, `governance_outcomes`, `consensus_ranking`, `provider_attribution` | `chorais/cli/cognition_integration.py:151`; cluster machinery `chorais/runtime/cluster_executor.py` (W2-M1 `:650-697`, W2-M2 `:345-443` via WS-4 `ParallelCoordinator`, W2-M3 `:292-333`) |
| 7 | **Evidence persistence** — `persist_run_trace_artefact` writes `outputs/traces/*.json` (verified artefact corpus exists) | `chorais/cli/cognition_integration.py:364-488` |
| 8 | **Response projection** — `ActorResult` → HTTP 200 JSON; live phase event published | response shaping in `core.py:669-682`; `SutartiLiveBridge` publishes `executions` phases (`sutarti/web/live.py:60-268`) |
| 9 | **Browser render** — answer / consensus / governance outcomes / confidence + dissent / trace_hash; failures rendered as failures | `+page.svelte:318-334, 335-428` |

### 2.2 Chord path (backend-complete, browser-absent)

| # | Hop | Concrete evidence |
|---|---|---|
| 1 | HTTP contract exists: `ExecuteRequest.chord_file` field | `sutarti/web/api.py:166-181` |
| 2 | Route dispatch selects chord path | `SutartiRuntime.execute` → `_execute_via_chorais` (`sutarti/runtime/core.py:484-540`) |
| 3 | Path verification (cwd-rooted) then Chorais bootstrap entry | `core.py:971` → `chord.bootstrap.run_chord.run_chord_file(chord_file, query)` |
| 4 | Chorais pipeline of record: `run_chord_source` — `chord_to_scena` → governance posture → Ollama fail-closed activation refusal (`CHORAIS_OLLAMA_ENDPOINT`, `:806-813`) → `DefaultRuntimeLoop` with `TraceEventCountingToolObserver` | `chord/bootstrap/run_chord.py:700-927` |
| 5 | `RuntimeResult` returned (status success/error/terminated, `trace`, `canonical_errors`, observability_report) | `chorais/runtime/runtime_loop.py:141-156` |
| 6 | Evidence persisted via `chord.test_runner.evidence.persist_run_evidence` → `chord_run_trace` artefact | `core.py` chord branch; D2 row 10 |
| 7 | Success payload `{exec_id, node_id, status:"completed", output: RuntimeResult, trace_artefact, ...}`; **failure flattening** `{status:"failed", error:str(e)}` | `core.py:536-541` |
| 8 | **Browser hop: ABSENT.** No UI constructs `chord_file`, no component renders the `RuntimeResult`-shaped payload | grep: string `chord` absent from all of `presence/src` (D1 §4); `ActorRequest` has no `chord_file` field (`personas.ts:34-40`) |

**ADD-AC-01 verdict:** the path is mapped end to end with concrete handlers at every implemented hop; the single unmapped hop is Presence-side chord input/rendering (§3).

---

## 3. AC-03 — Chord-file execution gap, precisely

**What exists (no rebuild needed):**

- Parser/bootstrap of record, with pins preserved (`8602cb31` / `ab94d675` / `f1bf628f`; reserved-word pin 118): `chord_to_scena` + `run_chord_source` + `run_chord_file` (`chord/bootstrap/run_chord.py:700, 971`).
- HTTP carriage: `ExecuteRequest.chord_file` (`api.py:166-171`) already routed by `SutartiRuntime.execute` (`core.py:260`).
- Runtime proof: chord execution is green at runtime level (`pytest tests/unit/test_al5wp2_corrections.py -q` → 20 passed, recorded D1 §8).
- Known-good demo fixtures exist and need no provider for G-tier: `tests/fixtures/wsle/language_features/golden/g01_basic_execution.chord` (verified passing this session); dark corpus D01–D16 in the same tree; cluster fixture `tests/fixtures/cluster/ws6b_cluster_three_member.chord` (evidence artefact verified in `outputs/traces/`); manifest `tests/fixtures/chord-fixtures-manifest.json` (196 fixtures; 18 golden / 16 dark indexed).

**What is missing (the gap, in three parts):**

1. **G-CH-1 (Presence input):** no route/component lets a user select or submit a Chord file. The `ExecuteRequest` schema already supports it; only the browser hop is missing.
2. **G-CH-2 (Presence rendering):** the chord path returns a **different payload shape** (`{status, output: RuntimeResult, trace_artefact, ...}`) than the actor path (`ActorResult`). No UI renders the `RuntimeResult` shape (status/trace/canonical_errors/observability_report). The gap is presentation-shape, not transport.
3. **G-CH-3 (fixture carriage):** the server resolves `chord_file` relative to the Sutarti working directory (`core.py` path verification, `:484` region). A browser cannot know which repo-relative paths are valid or demo-safe; today only an operator who knows the filesystem can drive the chord path over HTTP. An **allow-listed fixture enumeration** (read-only, additive, §6/A-2) closes this without loosening path validation.

**Coverage gap (test-level):** the chord-via-HTTP contract has **no dedicated test coverage** — only runtime-level tests exist (`test_al5wp2_corrections.py`); the Sutarti delegation tests (`test_sutarti_execution_delegation.py` + `test_sutarti_execution_dark.py`, 8 passed) cover the actor path. INFERRED from the D1 §8 run list and D2 row 3: no `tests/unit/test_*` file exercises `ExecuteRequest.chord_file` end-to-end. This must be corrected by the ADD-AC-05 integration tests (D6).

---

## 4. AC-04 — Execution progress and lifecycle: existing events vs needed instrumentation

**Existing runtime event sources (verified):**

- Execution-level lifecycle events are emitted by `SutartiRuntime._log_event` (`sutarti/runtime/core.py:266-272, 316-321`) and published by `SutartiLiveBridge` (`sutarti/web/live.py:60-268`) on the `executions` channel with phases **`started` / `completed` / `failed` only**.
- Two supported transports already exist and are governed: WebSocket `/ws/live` and polling fallback `GET /api/live/{channel}` (204-if-no-event, `api.py:411-414`). Only `/ws/live` is retained after the HITL-2 archive (Q1, D1 §5). **No new transport is required and none is assumed.**
- Stage-level trace events exist in Chorais: `RuntimeTraceEvent` kinds `stage_start`, `stage_end`, `stage_execution_start/end`, `binding_refused`, `policy_violation`, `error_raised`, `routing_terminated` (`chorais/runtime/runtime_classes.py:11-56`), carried in `RuntimeResult.trace` (`runtime_loop.py:141-156`) — but **post-hoc only**.

**Correction of prior assessment:** the earlier assessment's G-12 ("no route subscribes to the executions channel") is **STALE**. The `/operator` page subscribes via `getLiveClient()` (`presence/src/routes/operator/+page.svelte:12-30`; `presence/src/lib/api/live.ts`, 392 lines). The `/personas` route does **not** subscribe — its progress label + timer is client-side theatre (`+page.svelte` progressLabel region), not backend events.

**Gap decomposition:**

| Tier | Requirement (commission) | Existing event | New instrumentation needed? |
|---|---|---|---|
| P-execution | execution started / completed / failed | YES — `executions` channel over `/ws/live` + polling | **No** — a demo route subscribes to the existing `executions` channel exactly as `/operator` does |
| P-stage (live) | current stage / stage-completed / stage-failed **during** the run | **No producer anywhere** — bootstrap observer is `TraceEventCountingToolObserver()` (`run_chord.py:924-927`), counts only; live bridge publishes only execution phases (`live.py:188-251`) | **Yes** — a live per-stage publisher would be new instrumentation in the execution loop boundary |
| P-stage (post-hoc) | stage timeline visible **after** completion | YES — `RuntimeResult.trace` already carries the full stage event sequence | **No** — render the trace timeline from the returned payload |

**Finding (binding for D4/D5):** the smallest evidence-supported design satisfies P-execution live (existing channel) and P-stage post-hoc (existing `RuntimeResult.trace`), with **live stage streaming excluded as disproportionate new instrumentation** (it would touch the execution-loop observer boundary that WS-7 contracts own). The commission's "do NOT assume WebSockets" constraint is satisfied constructively: WebSockets already exist as the certified transport; the design reuses them, adds none.

---

## 5. AC-05 — Governance refusal and canonical typed failure across BOTH boundaries

### 5.1 Sutarti ↔ Chorais boundary (server side)

- **Actor path:** exceptions raised inside `run_cognition_delegation` surface at the execute route and are normalized by `sutarti/web/error_formatter.py` (`normalize_mcp_error` → `UnifiedMCPError` with mapped HTTP status, `:26-54, 125`); the route handler raises via `raise_api_error` (`api.py:580-590`). Canonical family is preserved at this boundary **when the exception is a typed error**.
- **Chord path:** refusal machinery is backend-complete — `GovernanceBlockedError` (`chorais/runtime/errors.py:189`), typed family + `typed_error_payload` (`errors.py:156-390`), taxonomy `error_registry.py` (`canonical_family_for_code:903`, `describe_canonical_error:954`), fail-closed activation refusal (`run_chord.py:806-813`), in-trace refusal events (`binding_refused`/`policy_violation`, `runtime_classes.py:37-41`). **But** the Sutarti chord branch catches exceptions and flattens them to `{status:"failed", error:str(e)}` (`core.py:536-541`) — typed payload, canonical code, family and severity are **lost at this boundary** for exception-raised failures. (`canonical_errors` returned inside `RuntimeResult` are carried but never projected as first-class response fields.)
- **Boundary gap SU-G1 (the one canonical-error carriage gap):** chord-path exceptions need an **additive** canonical-error carriage field reusing `typed_error_payload` — no new taxonomy, no error-model substitution. Everything else (in-result canonical lists, refusal trace events) already exists and can be projected verbatim.

### 5.2 Presence ↔ Sutarti boundary (browser side)

- The personas route renders a failure panel with the **error string only** (`+page.svelte:318-334`). `UnifiedMCPError` fields (code/family/severity/detail) are **not rendered on any page** (verified against the D1 route inventory; no component references canonical error fields).
- No route presents a **governance refusal as a first-class demonstrable event** — a refusal today looks identical to any other error string on `/personas`, and on the chord path would appear (if rendered at all) as a flattened string. The commission requires the browser to demonstrate governance refusal **without inventing evidence and without a simplified error taxonomy**: the design must render the canonical fields the backend already produces (`governance_outcomes` on the actor path — already rendered; canonical error payload on the chord path — to be projected).

**Gap register (governance/error):**

| Gap | Boundary | Nature |
|---|---|---|
| SU-G1 | Sutarti↔Chorais | chord-path exception flattening loses `typed_error_payload` fields (additive carriage field needed) |
| PR-G1 | Presence↔Sutarti | no canonical error rendering (code/family/severity) on any page |
| PR-G2 | Presence↔Sutarti | governance refusal not distinguishable from generic failure in the UI (actor path already returns `governance_outcomes`; chord path refusal appears only inside trace events / flattened string) |

---

## 6. AC-06 — Provenance, evidence, journal and replay across BOTH boundaries

- **Trace artefacts (implemented both boundaries):** actor path persists via `persist_run_trace_artefact` (`cognition_integration.py:364-488`); chord path persists via `chord.test_runner.evidence.persist_run_evidence` → `chord_run_trace` artefacts. Sutarti serves them verbatim: `GET /api/provenance/traces[/{id}]` (`api.py:1214-1230`), `GET /api/runtime/artifacts[/{name}]` (`api.py:477-530`). Verified corpus: `outputs/traces/ws6b_cluster_three_member-chord-20261222T140055005017.json` (verified chain + `runtime_result`).
- **Browser presentation (partial):** `/personas` renders `trace_hash` (`+page.svelte:405-408`); `/runtime` lists artefacts via `ArtifactsPanel`; **no page performs trace-artefact drill-down against the DPI provenance endpoints**. Execution identity (`exec_id`, `node_id`) and provenance chain are available over HTTP today — the demo route can render them without new backend work.
- **Accepted output journal (WS-7/EMR-I):** `AcceptedOutputJournal` (`chorais/runtime/accepted_output_journal.py:1051-1157`; `journal_for_execution:2259`, `journals_for_execution_id:2286`) is **in-memory and execution-scoped; no HTTP surface exists** (grep-verified against `api.py`). Browser cannot present journal contents without a new Sutarti surface — **deferred** (D5 exclusion): the accepted-output fact is carried in the run payload/trace artefacts the demo already consumes.
- **Replay (WS-7/EMR):** `ReplayOrchestrator` (`chorais/runtime/replay_harness.py:176`, journal-backed replay `:562`) is **CLI-only**; no Sutarti endpoint exposes replay (endpoint inventory D1 §5 grep-verified). Browser replay presentation would require a new HTTP surface over a protected WS-7 contract — **excluded from WS-9** (protected-surface risk; recorded-evidence *availability* is demonstrated instead by presenting the persisted trace artefact and its verified chain).
- **Addendum verdict (ADD-AC-04):** governance, error, provenance and replay boundaries are **preserved** by the recommended design: no replay/journal HTTP surface is created; canonical errors are projected from existing payloads (plus one additive carriage field, §5.1); provenance is read from existing DPI endpoints; the frozen/certified API surfaces (XM8 LOCKED digest `43060214…daa1b`, x140/x141, parser pins) are untouched.

---

## 7. ADD-AC-02 remainder — Sutarti capabilities and gaps (consolidated)

**Capabilities (existing, reused):** governed execute route (EXECUTE permission) with `chord_file` + actor fields; personas/clusters listing; DPI governance corpus (`/api/governance/index|records|evidence-map`, backed by read-only `GovernanceSurface`, `sutarti/web/governance.py`); DPI provenance traces + runtime artifacts; live WS + polling with the executions channel; unified error normalization; static SPA mount; operator auth + CSRF-compatible flow (Presence `apiFetch`).

**Gaps (all previously established; summarised):**

1. **SU-G0 (fixture carriage):** no allow-listed enumeration of demo-safe Chord files (browser cannot know valid cwd-relative paths) — closes with additive read-only GET endpoint.
2. **SU-G1 (canonical carriage):** chord-path exception flattening (`core.py:536-541`) loses typed payload — closes with additive response field reusing `typed_error_payload`.
3. **SU-G2 (no journal HTTP surface)** — deferred by design.
4. **SU-G3 (no replay HTTP surface)** — excluded by design (protected WS-7 contract).
5. **SU-G4 (no live stage publisher)** — excluded (new instrumentation in the loop boundary); post-hoc trace timeline suffices.

Both closes (SU-G0, SU-G1) are **additive endpoints/fields on `sutarti/web`** — no second execution engine, no alternative admission pathway, no competing evidence model, and no change to frozen/certified API surfaces (their existing change authority is untouched).

---

## 8. Execution-status carriage across the addendum path

Full addendum path with carriage status at each segment (Presence UI → Sutarti API → Chorais Core → Execution Results/Evidence → Sutarti → Presence):

| Segment | Request carriage | Execution-status carriage | Result/evidence carriage |
|---|---|---|---|
| Presence UI → Sutarti API | `ActorRequest` (no `chord_file` — **G-CH-1**) | n/a (request only) | n/a |
| Sutarti API → Chorais Core | `ExecuteRequest` → `run_chord_file`/`run_cognition_delegation` (complete) | post-hoc via returned status/trace (complete); live via `executions` channel at execution granularity (complete); stage-level live (**absent — SU-G4, excluded**) | `RuntimeResult` / `ActorResult` + persisted artefacts (complete) |
| Chorais Core → Sutarti (response) | n/a | `{status:"completed"|"failed"}` (complete); typed failure payload on chord exceptions (**G-CH/SU-G1**) | full payload + `trace_artefact` reference (complete) |
| Sutarti → Presence | n/a | `/api/live/executions` + `/ws/live` (complete, consumed by `/operator`, not `/personas` — **PR-G3: demo route must subscribe**) | HTTP response body (shape mismatch on chord path — **G-CH-2**) + DPI endpoints for drill-down (complete) |

**PR-G3** added to the gap register: the demo route must replicate `/operator`'s live subscription (`getLiveClient()`, `lib/api/live.ts`) — zero new machinery.

---

## AC gate evidence (WS9-D3)

| Gate | Requirement | Evidence |
|---|---|---|
| AC-03 | Chord-file execution gap precisely established | §3 (G-CH-1/2/3 + test-coverage gap); D2 row 3 |
| AC-04 | Progress and lifecycle presentation gap established | §4 tier table; §8 carriage table; stale-G-12 correction |
| AC-05 | Governance refusal and canonical error rendering assessed | §5.1/§5.2 both boundaries; SU-G1, PR-G1, PR-G2 |
| AC-06 | Provenance and execution evidence presentation assessed | §6 (DPI surfaces present; drill-down absent; journal/replay deferred/excluded with reasons) |
| ADD-AC-01 | Presence → Sutarti → Chorais request path mapped | §2.1/§2.2 hop tables with concrete file/handler names |
| ADD-AC-02 (part) | Existing Sutarti API capabilities and gaps identified | §7 consolidated register (completes D2 ADD-AC-02 evidence) |
| ADD-AC-04 | Governance, error, provenance and replay boundaries preserved | §5.1 verdict, §6 addendum verdict, §7 closes are additive-only |

— WS9-D3 END —
