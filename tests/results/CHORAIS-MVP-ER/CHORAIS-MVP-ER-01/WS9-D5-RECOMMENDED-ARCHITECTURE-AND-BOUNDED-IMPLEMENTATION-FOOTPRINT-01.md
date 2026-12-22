# D5 — Recommended Architecture and Bounded Implementation Footprint 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D5 — Recommended Architecture and Bounded Implementation Footprint 01 |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DESIGN ASSESSMENT EVIDENCE — READ-ONLY INSPECTION / NO PRODUCT IMPLEMENTATION |

**Evidence basis:** HEAD `6c65cdba`. Recommendation flows from WS9-D3 (gaps) and WS9-D4 (Option B selected). All footprints are file-level design estimates validated against inspected code — **not commitments** (§6). Discharges AC-10, AC-12, ADD-AC-03, ADD-AC-04, ADD-AC-06 and AC-05/AC-06 presentation commitments.

---

## 1. Recommended architecture (Option B, additive demo route)

```mermaid
graph TD
    A[Presence /demo route<br/>demo/+page.svelte + components] -->|POST /api/execute<br/>chord_file via apiFetch CSRF| B[Sutarti API<br/>api.py execute route + OperatorAuthMiddleware]
    A -->|/ws/live + /api/live/executions<br/>existing LiveClient| B
    A -->|GET fixture allow-list<br/>ADDITIVE A-1| B
    B -->|SutartiRuntime.execute| C[Sutarti runtime core.py]
    C -->|chord path: run_chord_file| D[Chorais Core<br/>run_chord_source → governance → DefaultRuntimeLoop]
    C -->|actor path: run_cognition_delegation| D
    D -->|RuntimeResult / ActorResult| C
    D -->|persist_run_evidence / persist_run_trace_artefact| E[outputs/traces evidence artefacts]
    C -->|executions started/completed/failed| F[SutartiLiveBridge live.py]
    F --> A
    A -->|GET /api/provenance/traces + /api/runtime/artifacts| B
```

**One path, two execution modes, one evidence model.** The demo route drives the **existing** `POST /api/execute` contract in both modes:

- **Chord mode** (primary WS-9 gap): `ExecuteRequest{chord_file, query, ...}` → `SutartiRuntime.execute` → `_execute_via_chorais` (`sutarti/runtime/core.py:484-540`) → `chord.bootstrap.run_chord.run_chord_file` (`chord/bootstrap/run_chord.py:971`) → `run_chord_source` (`:700`) → governance posture → Ollama fail-closed → `DefaultRuntimeLoop` → `RuntimeResult`. **No second execution engine, no alternative admission pathway** — the same chord bootstrap the CLI and runtime tests exercise.
- **Cluster mode** (existing capability, presented for comparison): `ExecuteRequest{actor_reference, actor_type:"cluster", ...}` → `_execute_congregation_via_chorais` (`core.py:573-696`) → `run_cognition_delegation` (`chorais/cli/cognition_integration.py:151`) → `ActorResult`. Already browser-proven on `/personas`; the demo route re-presents it so chord vs cluster demonstration sits on one page.

### 1.1 Element-by-element design

| Element | Design | Existing contract projected |
|---|---|---|
| **Entry route** | `presence/src/routes/demo/+page.svelte` (~300-400 lines) + one nav entry in `+layout.svelte` | SvelteKit file-based routing (D1 §2) |
| **Chord input** | Server-provided fixture allow-list rendered as a picker (A-1); user selects fixture + optional query; client sends `ExecuteRequest`-shaped body with `chord_file`. No client-side path entry, no file upload (keeps cwd-rooted server path validation intact, `core.py:484` region) | `ExecuteRequest.chord_file` (`api.py:166-181`) |
| **Submission/auth** | `apiFetch` with double-submit CSRF; session auth as today | `lib/api/csrf.ts`, `/auth/*` (D1 §3) |
| **Backend integration** | No new Sutarti route for execution — the governed `POST /api/execute` is reused unchanged (EXECUTE permission, `api.py:548`) | existing route |
| **Progress — execution level** | Demo page subscribes to the `executions` channel via `getLiveClient()` exactly as `/operator` does (`lib/api/live.ts`; `operator/+page.svelte:12-30`); WS `/ws/live` with polling fallback `/api/live/{channel}`. **No new transport** | `SutartiLiveBridge` phases `started/completed/failed` (`live.py:60-268`) |
| **Progress — stage level** | Post-hoc only: after the response arrives, render `output.trace` (kinds `stage_start/stage_end/stage_execution_start/end/error_raised/routing_terminated`, `runtime_classes.py:11-56`) as a timeline. Live stage streaming is **excluded** (§5) | `RuntimeResult.trace` (`runtime_loop.py:141-156`) |
| **Results** | Dedicated chord-result panel rendering the `RuntimeResult`-shaped payload: `status`, answer/output, `canonical_errors` list, observability report summary, `trace_artefact` reference; separate cluster-result panel reusing the actor-shape rendering conventions | chord payload (`core.py:536` region); `ActorResult` (`core.py:669-682`) |
| **Errors / governance refusal** | Canonical error panel rendering `UnifiedMCPError` fields (code/family/severity/detail) and, on the chord path, the additive canonical carriage field (A-2) — the browser never invents a simplified taxonomy; a refusal is distinguishable because it projects `GovernanceBlockedError`/`typed_error_payload` fields or refusal trace events (`binding_refused`/`policy_violation`) | `error_formatter.py:26-54, 125`; `errors.py:156-390, 189`; `runtime_classes.py:37-41` |
| **Provenance / evidence** | Render `exec_id`/`node_id`/`trace_hash` and link to existing DPI surfaces: `GET /api/provenance/traces[/{id}]`, `GET /api/runtime/artifacts[/{name}]` for the persisted artefact (verified chain). Accepted-output and recorded-evidence availability shown from the run payload + artefact link (journal/replay HTTP surfaces deferred/excluded, §5) | `api.py:1214-1230`, `:477-530`; `cognition_integration.py:364-488`; `chord.test_runner.evidence.persist_run_evidence` |

## 2. Full Presence–Sutarti–Chorais footprint (files)

### 2.1 Presence (all additive except one nav line)

| File | Change | Est. size |
|---|---|---|
| `presence/src/routes/demo/+page.svelte` | NEW — demo page orchestration | ~300-400 lines |
| `presence/src/lib/api/demo.ts` | NEW — fixture list + execute calls via `apiFetch` | ~80-120 lines |
| `presence/src/lib/components/demo/FixturePicker.svelte` | NEW | small |
| `presence/src/lib/components/demo/ExecutionProgress.svelte` | NEW — live phase + pending state | small |
| `presence/src/lib/components/demo/ChordResultPanel.svelte` | NEW — RuntimeResult shape + stage timeline | moderate |
| `presence/src/lib/components/demo/CanonicalErrorPanel.svelte` | NEW — canonical/refusal rendering | small |
| `presence/src/lib/components/demo/ProvenancePanel.svelte` | NEW — exec identity + DPI links | small |
| `presence/src/lib/components/+layout.svelte` | MODIFY — one nav entry | 1-3 lines |
| `lib/api/live.ts`, `lib/api/csrf.ts`, `lib/api/auth.ts`, `lib/api/personas.ts` | **NO CHANGE** (reused) | 0 |
| Tests | extend `presence/tests/` per D6 (manual checklist file(s); Playwright specs — runner caveat: Playwright not installed, D1 §6) | per D6 |

### 2.2 Sutarti (two additive adaptations — the minimal set, ADD-AC-03)

| # | Adaptation | Files | Design |
|---|---|---|---|
| **A-1** | Additive read-only `GET` endpoint enumerating **allow-listed known-good `.chord` fixtures** (e.g. `GET /api/demo/chord-fixtures`), serving server-resolved fixture paths from an explicit allow-list rooted at the fixtures tree (`tests/fixtures/wsle/language_features/golden/…`, `tests/fixtures/cluster/…`); browser never supplies free-form paths, so cwd-rooted path validation (`core.py:484` region) is untouched | `sutarti/web/api.py` (new route + `require_permission` mapping, ~40-70 lines); allow-list constant file or module-level list | Additive endpoint only; no change to `ExecuteRequest` semantics, no loosening of path verification |
| **A-2** | Additive canonical-error carriage on chord-path failure: where the chord branch currently flattens `{status:"failed", error:str(e)}` (`core.py:536-541`), attach a `canonical_error` field projected from the exception via existing `typed_error_payload` (`chorais/runtime/errors.py:371`) when the exception is typed; string fallback otherwise. Response *gains* a field; no existing field changes | `sutarti/runtime/core.py` chord branch (~10-30 lines); optionally `error_formatter.py` helper reuse | Additive response field; taxonomy unchanged (`error_registry.py` untouched); no error-model substitution |

### 2.3 Chorais core

**Zero product changes.** The execution path of record (Scena → Cluster → Persona → Registry → provider), bootstrap pipeline, canonical error taxonomy, provenance persistence and trace machinery are consumed as-is. Every frozen/certified surface retains its existing change authority.

## 3. Risk and protected-surface exposure

| Surface | Exposure | Mitigation by design |
|---|---|---|
| XM8 LOCKED 405 (digest `43060214…daa1b`) | **None** — no grammar/parser change | Demo consumes fixtures through the existing parser; pins `8602cb31`/`ab94d675`/`f1bf628f` + reserved-word pin 118 untouched |
| AD2-WP3 `/personas` route (accepted artefact) | **None** — Option B is additive; route not modified | New route composes its own panels |
| x140/x141 frozen APIs | **None** | A-1/A-2 are additive endpoint/field, not schema changes to frozen surfaces |
| WS-7 contracts (journal, replay, canonical taxonomy, attribution) | **None mutated** — journal/replay get **no** HTTP surface (deferred/excluded); taxonomy consumed read-only | ADD-AC-04 preserved (D3 §6) |
| WS-4 `ParallelCoordinator` contracts | **None** — cluster fan-out invoked via existing cluster executor path only | No new coordinator usage |
| 13 standing pauses | **None touched** | No workstream state changes in WS-9 |
| Auth/governance boundary | **Low** — demo route sits behind the same session auth + CSRF + EXECUTE permission as `/personas` | Reuses `apiFetch`/middleware; no bypass path (the Option C risk is designed out) |
| Execution loop boundary | **Low** — no new observer/publisher in `DefaultRuntimeLoop` | Live stage streaming excluded; post-hoc trace rendering only |
| `sutarti/web` governed estate | **Low** — two additive pieces, permission-mapped, error-formatter-consistent | pytest coverage required before acceptance (D6 I-series) |

## 4. Validated effort estimate

The prior assessment hypothesised **~1–2 days**. This assessment **validates the hypothesis as directionally correct but tightens the bounds: ~2–3 days total for one executor**, broken down:

| Work | Estimate | Basis |
|---|---|---|
| Presence route + components + demo client | 1–1.5 days | ~6 new files, composition of existing `apiFetch`/`live.ts`/DPI patterns; largest element is the chord-result + timeline panel |
| Sutarti adaptations A-1 + A-2 | 0.25–0.5 days | ~50-100 additive lines across `api.py` + `core.py` region, following existing route/error-formatter patterns |
| Backend pytest (Sutarti adaptations + chord-via-HTTP integration, D6) | 0.5 day | New test files; existing suites show the pattern is fast to extend (D1 §8 runs) |
| Browser tests, evidence recording, rehearsal of demo flows | 0.25–0.5 day | Manual checklists exist as precedent (`presence/tests/ui/*.md`); Playwright runner gap must be resolved or e2e recorded UNEXECUTED |

**This is an estimate, not a commitment** — actual effort depends on Authority disposition, environment readiness (Ollama endpoint for provider-bound fixtures; golden G01 fixture runs without one), and the Playwright runner decision. The ~1–2 day prior hypothesis is judged **under-bounded** mainly by the test/evidence/rehearsal segment, which the prior estimate did not itemise.

## 5. Exclusions (binding for the implementation, if issued)

1. **No live stage streaming** — no publisher/observer change in the execution loop; stage-level progress is post-hoc from `RuntimeResult.trace`.
2. **No journal HTTP surface** — `AcceptedOutputJournal` remains execution-scoped; journal presentation deferred to a successor decision.
3. **No replay HTTP surface** — `ReplayOrchestrator` stays CLI-only; WS-7 replay contracts untouched; recorded-evidence *availability* is demonstrated via persisted trace artefacts + verified chains.
4. **No new transports** — WS `/ws/live` + polling fallback reused; no SSE, no second WS channel.
5. **No governance-corpus pages beyond reuse** — DPI endpoints may be linked; no new governance UI estate.
6. **No grammar, governance, or replay changes** — parser pins and WS-7/WS-4 contracts untouched.
7. **No new fixtures** — existing fixture corpus only.
8. **No second execution engine, alternative admission pathway, or competing evidence model** (addendum-bound).
9. **No file-upload chord input** — server-side allow-list only.

## AC gate evidence (WS9-D5)

| Gate | Requirement | Evidence |
|---|---|---|
| AC-10 | Bounded implementation footprint and dependencies established | §2 file tables; §4 effort breakdown; §5 exclusions |
| AC-12 (part) | Protected surfaces and existing runtime contracts preserved | §3 exposure table (XM8, AD2-WP3, x140/x141, WS-7, WS-4, pauses) |
| AC-05 (part) | Governance refusal / canonical error rendering commitment | §1.1 error/refusal row (projection, not invention) |
| AC-06 (part) | Provenance / evidence presentation commitment | §1.1 provenance row; §5 exclusions 2-3 |
| ADD-AC-03 | Minimal Sutarti adaptation footprint proposed | §2.2 (A-1, A-2 — complete minimal set) |
| ADD-AC-04 | Governance, error, provenance and replay boundaries preserved | §3 rows (WS-7, taxonomy, DPI) + §5 exclusions 2-6 |
| ADD-AC-06 (part) | No independent Sutarti feature expansion | §2.2 scope (additive only); §5 exclusion 8 |

— WS9-D5 END —
