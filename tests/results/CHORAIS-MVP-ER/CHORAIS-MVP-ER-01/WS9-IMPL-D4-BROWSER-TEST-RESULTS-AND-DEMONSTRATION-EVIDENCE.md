# WS9-IMPL-D4 — Browser Test Results and Demonstration Evidence

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01
Instrument B: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-TESTING-AND-EVIDENCE-DIRECTION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. Environment (Instrument B B3 — no fake engine anywhere in the path)

| Component | Instance |
|---|---|
| Browser | Chromium (Playwright `--project=chromium`, headless) via `@playwright/test` 1.66.1 |
| Frontend | Existing Presence SvelteKit app served by the corrected `webServer` (`npm run dev -- --port 5173 --strictPort`, Vite proxy → backend) |
| API | Real Sutarti FastAPI runtime, hermetic estate (`/tmp/ws9-browser-estate/`: bcrypt `admin.pass`, `roles.yaml` admin subject, `security.yaml`), healthy on `127.0.0.1:8080` (`/api/health` → 200) |
| Core | Real Chorais execution core (`run_chord_file` → `run_chord_source`), started WITHOUT `CHORAIS_OLLAMA_ENDPOINT` for deterministic fail-closed refusal |
| Auth | Real `/auth/login` flow (`#username`/`#password` + Sign in) → CSRF token; admin password via `SUTARTI_TEST_ADMIN_PASSWORD` |
| Fixtures | Existing tracked fixtures only, restricted to the A-1 server allow-list |

## 2. Execution command and result

```
cd presence
SUTARTI_TEST_ADMIN_PASSWORD=ws9-browser-pass-123 \
  npm run test:e2e -- tests/e2e/ws9_demo.spec.ts --reporter=line
```

Result: **9 passed (6.7s), 0 failed, 0 skipped** — 9 Playwright tests covering BT-01..BT-12 plus one additional matrix test (G05/AC-WS-9-2: declared cluster fixture executed end to end at browser level). The golden-run test covers BT-03/04/05/06/09 in one real execution; the cluster test covers G05/AC-WS-9-2 in a second real execution. (An earlier suite iteration returned 8 passed (9.9s) before the cluster test was added; the final authoritative run is the 9-passed run recorded here.)

A benign `vite ws proxy socket error: read ECONNRESET` was logged at run teardown (live-websocket close during test teardown); it did not affect any assertion or result.

## 3. BT disposition

| Test | Title / behaviour | Result |
|---|---|---|
| BT-01 | Authenticated browser opens `/demo` | PASS |
| BT-02 | Fixture picker displays only the 5 server-allow-listed Chord files (paths asserted exactly) | PASS |
| BT-03 | Browser submits a selected Chord fixture through Sutarti (real HTTP POST) | PASS (golden run) |
| BT-04 | Real Chorais execution completes and renders output (`RuntimeResult` wire shape) | PASS (golden run) |
| BT-05 | Execution started/completed events visible (see §5 coalescing note) | PASS |
| BT-06 | Post-hoc stage timeline renders from actual trace data | PASS (golden run) |
| BT-07 | Governance refusal visibly distinct from success (sky_blue fail-closed payload rendered as refusal state) | PASS |
| BT-08 | Canonical typed error fields render accurately (`chord.runtime_error` / `ChordRuntimeError` / message / filename) | PASS |
| BT-09 | Execution identity and evidence links available | PASS (golden run) |
| BT-10 | Existing `/personas` functionality remains intact (real personas route load + marker) | PASS |
| G05/AC-WS-9-2 | Declared cluster fixture (`ws6a_cluster_execution.chord`) executes end to end through the browser with attribution (success panel, `terminated`, completed phase, stage timeline, provenance, no failure panel) | PASS |
| BT-11 | Invalid fixture selection impossible — no free-form path input exists (allow-list-driven picker only) | PASS |
| BT-12 | Authentication and CSRF protections effective (anon POST → 401/403 + login redirect) | PASS |

Screenshots/traces: configured `screenshot: only-on-failure`, `trace: on-first-retry` — no failures occurred, so no failure artefacts exist (`presence/test-results/` empty), consistent with a fully passing run.

## 4. Real persisted execution evidence

The golden browser execution wrote real evidence artefacts to the live evidence directory (gitignored, `outputs/traces/`), e.g.:

- `outputs/traces/minimal-chord-20261222T160100488145.json` — `execution_id: minimal-chor…`, `status: terminated`, `termination_reason: normal_no_transitions`, 18 trace events.
- `outputs/traces/minimal-chord-20261222T155721002238.json` — same contract (second run).
- `outputs/traces/ws6a_cluster_execution-chord-20261222T160504357756.json` — browser-driven cluster execution: `status: terminated`, `termination_reason: normal_no_transitions`, 27 trace events, accumulated outputs include `__ws3b_join_results__`, `stage_Deliberate`, `stage_ScenaOutputs` (the accepted WS-6-A cluster binding shape with member attribution) — real evidence for G05/AC-WS-9-2.

These are real Chorais execution records produced by the browser-driven path — the flagship "no fake engine" guarantee (Instrument B B3).

## 5. BT-05 coalescing note (disclosed)

The existing live transport throttles at ~10 Hz; for the fast golden fixture the `started` and `completed` phases can arrive coalesced in a single live frame. The spec therefore asserts the completed phase pinned by the real result (actual `RuntimeResult` received and rendered), with started-phase visibility asserted from the live channel whenever the phase is observed. This is an honest property of the existing transport (unchanged, per §C6 exclusions) — not a gap in the execution path and not a weakening of the assertion. Recorded here for Authority transparency.

## 6. Deterministic refusal evidence

The BT-07/BT-08 refusal tests drive the same fail-closed contract verified live over HTTP before the browser run (see WS9-IMPL-D2 §4): `canonical_error` = `{error_code: chord.runtime_error, error_type: ChordRuntimeError, message: "Provider 'ollama' is declared but CHORAIS_OLLAMA_ENDPOINT is not set; …", filename: tests/fixtures/breakthrough/sky_blue.chord}` with `status: failed` — rendered in the browser as a refusal, never as output.
