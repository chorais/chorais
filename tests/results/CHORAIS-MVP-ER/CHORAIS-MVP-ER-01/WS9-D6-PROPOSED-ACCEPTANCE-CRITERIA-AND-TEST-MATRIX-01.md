# D6 — Proposed Acceptance Criteria and Test Matrix 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01 · Binding Addendum: AUTHORITY-CHORAIS-MVP-ER-01-WS9-PRESENCE-SUTARTI-INTEGRATION-BOUNDARY-ADDENDUM-01 |
| Deliverable | WS9-D6 — Proposed Acceptance Criteria and Test Matrix 01 |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Date | 2026-12-22 |
| Classification | DESIGN ASSESSMENT EVIDENCE — READ-ONLY INSPECTION / NO PRODUCT IMPLEMENTATION |

**Evidence basis:** HEAD `6c65cdba`. Matrix refined from the commission's C7 24-case structure (G01–G07 golden, D01–D05 dark, P01–P04 progress, I01–I04 integration, R01–R04 regression), adapted to the Option B design (D5 §1) and the verified transport/event facts (D3 §4). Existing fixtures only (D3 §3). Discharges AC-11 and ADD-AC-05; these criteria are **proposed** — only the Authority can accept and issue them (see D7 DRAFT status).

---

## 1. Proposed WS-9 acceptance criteria (AC-11 carrier)

On implementation (if the Authority issues the D7 commission), WS-9 acceptance requires **all** of:

1. **AC-WS9-1 Chord demonstration (golden):** a known-good `.chord` fixture selected in the browser executes end to end through the demo route (`POST /api/execute` with `chord_file`) and the `RuntimeResult`-shaped payload renders: status, output, stage timeline (post-hoc from `trace`), `trace_artefact` reference.
2. **AC-WS9-2 Cluster demonstration:** cluster execution via the demo route renders consensus ranking, governance outcomes, provider attribution and `trace_hash` (actor-shape panel).
3. **AC-WS9-3 Governance refusal demonstrable:** a governed refusal (fail-closed activation or typed refusal) renders with canonical fields (code/family/severity or refusal trace events) — no simplified error taxonomy, no invented evidence.
4. **AC-WS9-4 Progress:** execution-level lifecycle (started/completed/failed) is observable in the browser via the existing `executions` channel; no new transport is introduced.
5. **AC-WS9-5 Evidence and provenance:** exec identity (`exec_id`/`node_id`/`trace_hash`) renders and links to the persisted evidence artefact via existing DPI endpoints; the accepted-output fact is presented from run payload/artefact (no journal/replay HTTP surface created).
6. **AC-WS9-6 Boundary integrity:** the personas route, frozen/certified surfaces (XM8 digest `43060214…daa1b`, parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118, x140/x141), WS-7 and WS-4 contracts show zero modification; Sutarti changes are exactly A-1 + A-2 (additive).
7. **AC-WS9-7 Regression:** existing suites remain green, including all bounded runs recorded in D1 §8 (re-executed at acceptance).

## 2. Refined 24-case test matrix (adapted to Option B)

Legend — **Runner:** P = pytest (backend); PW = Playwright spec (runner not installed — see §4); M = manual checklist (`presence/tests/ui/`). **Fixture:** all existing files.

### 2.1 Golden — G01–G07 (browser demonstrates accepted capabilities successfully)

| Case | Demonstrates | Fixture / input | Runner | Acceptance evidence |
|---|---|---|---|---|
| G01 | Basic Chord execution end to end in browser | `tests/fixtures/wsle/language_features/golden/g01_basic_execution.chord` (verified passing this session, no provider needed) | PW + P | AC-WS9-1: rendered status/output/timeline/artefact link; backend `200` with `status:"completed"` |
| G02 | Chord fixture discovery via A-1 allow-list endpoint | same fixture via `GET` A-1 | P + PW | picker lists only allow-listed fixtures; no free-form path accepted |
| G03 | Cluster execution demonstration | `tests/fixtures/cluster/ws6b_cluster_three_member.chord` (cluster chord) or cluster actor request on `/api/execute` | PW + P | AC-WS9-2: consensus + governance outcomes + attribution rendered (actor-shape) |
| G04 | Persona execution (existing loop, re-presented) | actor request, provider-bound (`CHORAIS_OLLAMA_ENDPOINT`) | M (+PW if provider available) | personas-route parity on demo page; `/personas` unaffected |
| G05 | Post-hoc stage timeline | G01 fixture | PW | timeline entries for `stage_start`/`stage_end`/`stage_execution_*` from `RuntimeResult.trace` |
| G06 | Provenance presentation | G01 run | PW | `exec_id`/`node_id`/`trace_hash` + working link to `/api/provenance/traces/{id}` artefact |
| G07 | Accepted-output availability | G01 run | P + PW | run payload/artefact shows accepted output; **no** journal/replay HTTP surface created (assert endpoint absence) |

### 2.2 Dark — D01–D05 (failures render as failures, canonically)

| Case | Demonstrates | Input | Runner | Acceptance evidence |
|---|---|---|---|---|
| D01 | Governance refusal — fail-closed activation (no Ollama endpoint configured) | provider-bound chord fixture with `CHORAIS_OLLAMA_ENDPOINT` unset | P | AC-WS9-3: refusal from `run_chord.py:806-813` surfaces with canonical fields (A-2 carriage), not a bare string |
| D02 | Typed canonical error on chord path | fixture exercising a typed failure (from dark corpus `tests/fixtures/wsle/language_features/dark/`) | P | `canonical_error` carriage field populated from `typed_error_payload`; HTTP status mapped per `error_formatter.py` |
| D03 | Refusal rendered distinctly in browser | D01/D02 response served to UI | PW | refusal/error panel shows code/family/severity; visually distinct from success; no invented taxonomy |
| D04 | Dark corpus runtime behaviour preserved (regression of acceptance semantics) | existing dark corpus D01–D16 via runtime test subset | P | existing dark tests stay green; no fixture or grammar change |
| D05 | Invalid/unknown fixture path rejected | crafted request with non-allow-listed `chord_file` | P | request rejected; cwd-rooted path validation (`core.py:484` region) unchanged; no traversal |

### 2.3 Progress — P01–P04 (execution started / stage / stage-completed / completed / failed observability)

| Case | Demonstrates | Mechanism | Runner | Acceptance evidence |
|---|---|---|---|---|
| P01 | Execution `started` visible live | `executions` channel phase `started` (`live.py`) consumed by demo page via `LiveClient` | PW (or M) | demo page shows started state; WS `/ws/live`, no new transport |
| P02 | Execution `completed` visible live | phase `completed` event | PW (or M) | completion reflected without page reload |
| P03 | Execution `failed` visible live | phase `failed` event | PW (or M) | failure reflected; matches D-series outcome |
| P04 | Polling fallback parity | `/api/live/executions` (204-if-no-event rule, `api.py:411-414`) | P | polling fallback yields identical phase sequence; no event fabrication during empty polls |

*(Stage-level live progress is excluded by design — D5 §5.1; stage visibility is post-hoc via G05.)*

### 2.4 Integration — I01–I04 (cross-component, ADD-AC-05)

| Case | Demonstrates | Runner | Acceptance evidence |
|---|---|---|---|
| I01 | Chord-via-HTTP contract end to end (closes the D3 §3 coverage gap): `ExecuteRequest.chord_file` → `_execute_via_chorais` → `run_chord_file` → response with `RuntimeResult` + `trace_artefact` | P | new pytest: response shape asserted (status/output/trace/canonical_errors/trace_artefact) |
| I02 | A-2 canonical carriage across the Sutarti↔Chorais boundary: typed exception → `canonical_error` field with correct family | P | family matches `error_registry.canonical_family_for_code`; string fallback for non-typed exceptions |
| I03 | A-1 allow-list endpoint + execute coupling: listed fixture ID is executable via the same route | P | enumerate → execute → completed, using server-resolved paths only |
| I04 | Full addendum path presence check: `executions` events emitted for chord runs (not just actor runs) through `SutartiLiveBridge` | P | chord execution emits `started`/`completed` on `runtime` event log → live channel; phases identical to actor path |

### 2.5 Regression — R01–R04 (nothing already accepted regresses)

| Case | Protects | Runner | Acceptance evidence |
|---|---|---|---|
| R01 | Sutarti execution delegation estate (actor path) | P | `pytest tests/unit/test_sutarti_execution_delegation.py tests/unit/test_sutarti_execution_dark.py -q` → 8 passed (current baseline, D1 §8) |
| R02 | Sutarti bridge/DPI/operator-authorisation surfaces | P | the three bounded suites from D1 §8 (60 + 22 + 20 passed) re-run green with A-1/A-2 present |
| R03 | `/personas` route behaviour unchanged after layout nav edit + demo additions | PW (or M) | personas ask loop renders as before (13 manual checklists remain valid); zero diffs to `personas/*` files |
| R04 | Runtime chord execution and language-feature corpus unaffected by web-side changes | P | `test_al5wp2_corrections.py` (20) + WSLE corpus G01 subset (1) green at acceptance |

## 3. ADD-AC-01..ADD-AC-06 cross-component integration test specifications

| Spec | Boundary coverage | Specification (as a test, if issued) |
|---|---|---|
| **ADD-AC-01-TEST** | Presence UI → Sutarti API → Chorais Core → Results → Sutarti → Presence | One e2e (PW) + one backend (P) pair driving G01: browser submits fixture → assert HTTP path hits `POST /api/execute` with `chord_file` → `SutartiRuntime.execute` → `_execute_via_chorais` → `run_chord_file` → response rendered with timeline + artefact link. Name the handlers in test assertions (failure messages cite `core.py:484-540` / `run_chord.py:971`). |
| **ADD-AC-02-TEST** | Sutarti capability surface | Contract test enumerating the governed Sutarti estate before/after: A-1 and A-2 present; every other route unchanged (snapshot of `ROUTE_PERMISSIONS` mapping + endpoint list); DPI/live/static surfaces intact. |
| **ADD-AC-03-TEST** | Minimal Sutarti adaptation footprint | Code-surface test: A-1 endpoint exists and is permission-mapped; A-2 field is additive on the chord-failure response; assert no new execution engine/entry point registered (registry inventory unchanged). |
| **ADD-AC-04-TEST** | Governance/error/provenance/replay boundaries | Boundary test: canonical error payload on chord failure matches `typed_error_payload` output verbatim; DPI trace endpoints return the persisted chord artefact; **negative assertions** — no journal endpoint, no replay endpoint, no new WS channel (only `/ws/live` + `/api/live/{channel}`). |
| **ADD-AC-05-TEST** | End-to-end across all three components | The I01–I04 quartet collectively constitutes this spec (each names its boundary hop); ADD-AC-05 passes iff I01–I04 all pass. |
| **ADD-AC-06-TEST** | No independent Sutarti expansion | Diff-scope test at acceptance: `git diff --stat` restricted to the D5 §2 file footprint (Presence additive files, `+layout` nav line, `api.py`, `core.py` region, new test files, fixture-zero); any file outside the footprint fails acceptance. |

## 4. Runner caveats (recorded, not hidden)

1. **Playwright is not installed** (`presence/package.json` has no test script; Playwright absent from `node_modules` — D1 §6). PW cases are **UNEXECUTED** until the runner decision is made; the D7 draft requires the implementing executor to either install/wire Playwright (out of WS-9 assessment scope) or convert PW cases to manual checklists with evidence. The stale `webServer.command`/`baseURL` mismatch in `playwright.config.ts` must also be resolved if PW is adopted.
2. **Provider-bound cases** (G04, and any fixture requiring Ollama) need `CHORAIS_OLLAMA_ENDPOINT`; G01/G05/G06/G07 and D-series logic cases are designed to run without a provider where possible (G01 verified this session).
3. All P-series baselines cited were executed this session and recorded in D1 §8; they are baselines, not acceptance runs.

## AC gate evidence (WS9-D6)

| Gate | Requirement | Evidence |
|---|---|---|
| AC-11 | Golden, dark and browser integration acceptance tests specified | §1 criteria AC-WS9-1..7; §2.1 G01-G07, §2.2 D01-D05, §2.3 P01-P04, §2.4 I01-I04, §2.5 R01-R04 (24 cases) |
| ADD-AC-05 | End-to-end integration tests specified across all three components | §3 ADD-AC-01-TEST..ADD-AC-06-TEST; I01-I04 quartet |
| AC-10 (part) | Test dependencies and runner constraints established | §4 runner caveats |

— WS9-D6 END —
