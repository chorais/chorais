# AL5-WP2 CORRECTIONS RECORD
## Demonstration Readiness Corrections

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Commission:** AL5-WP2-COMMISSION-01
**Authority Model:** FM-M7
**Controls Active:** DA-P1, AL3-P6, AL3-P7, AL3-P12, AL3-P13, AL3-P14
**Status:** COMPLETE — submitted for AL5-WP2 Completion Review

---

# 1. Purpose

This record documents every correction executed under AL5-WP2.

Each correction follows the commissioned pattern:

```text
Before   (WP-1 validation evidence)

Correction

Verification   (proving test + live journey rerun)

Outcome
```

No correction was accepted without a proving test.
No correction introduced a fabricated producer, a fabricated
evidence source, or a capability reduction.

---

# 2. Correction Group A — Shutdown Journey

## C-A1 — R-01: stop misrouted through cluster proxy

### Before

`sutarti stop` routed its shutdown request through
`proxy_request(peer_node_id="local", ...)`. The proxy resolves
`local` as a peer node ID, which does not exist, and the request
failed with `404` — `Peer node local not found`. The operator could
not stop the runtime through the documented command.

Evidence: `../AL5-WP1/evidence/` (WP-1 shutdown journey capture),
`../AL5-WP1/AL5-WP1-RISK-REGISTER.md` R-01.

### Correction

- `sutarti/cli/client.py`: added `shutdown()` which POSTs
  `/api/shutdown` directly to the authority endpoint. Connection
  failures and HTTP status errors are converted into structured
  error payloads handled locally (the generic `_error_payload`
  recursion path — out-of-scope R-15 — is deliberately not
  triggered).
- `sutarti/cli/main.py` `_cmd_stop`: calls `client.shutdown()`;
  returns exit code `1` when the payload contains `"error"`.

### Verification

Proving tests (`tests/unit/test_al5wp2_corrections.py`):
`test_r01_stop_posts_direct_shutdown`, `test_r01_stop_error_payload_exits_1`,
`test_r01_stop_connection_error_is_truthful` — PASS.

Live rerun (hermetic server, 127.0.0.1:18099, 2026-11-24):

```text
sutarti stop  ->  exit 0
{'status': 'shutting_down', 'node_id': 'sutarti-local', ...}
```

Evidence: `evidence/stop.out`, `evidence/stop2.out`.

### Outcome

The stop journey completes. Exit code is truthful.

---

## C-A2 — R-02: shutdown handler never terminated the server

### Before

The `/api/shutdown` handler called `runtime.shutdown()` but never
signalled the HTTP server. The process survived `sutarti stop`;
the operator had to kill the process manually.

Evidence: `../AL5-WP1/AL5-WP1-RISK-REGISTER.md` R-02.

### Correction

- `sutarti/cli/main.py` `_cmd_start`: constructs
  `uvicorn.Server(uvicorn.Config(...))` explicitly and stores it on
  `app.state.uvicorn_server` before `server.run()`.
- `sutarti/web/api.py` `shutdown()` handler: after
  `runtime.shutdown()`, sets
  `app.state.uvicorn_server.should_exit = True` when the handle
  exists. TestClient-hosted apps (no uvicorn handle) are unaffected.

### Verification

Proving tests: `test_r02_shutdown_signals_uvicorn_server`,
`test_r02_shutdown_without_server_handle_is_noop` — PASS.

Live rerun (twice, across two server lifetimes):

```text
stop exit=0 ; process exited ; /api/health -> connection refused (curl exit 7)
```

Evidence: `evidence/stop.out`, `evidence/stop2.out`.

### Outcome

The documented shutdown semantics ("the server then terminates
gracefully and exits") are now runtime-true.

---

## C-A3 — R-08: shutdown documentation

### Correction

`docs/cli/sutarti/stop.md`: shutdown-semantics paragraph now states
the server exits gracefully (R-02 corrected behaviour), and the
`--endpoint` example was corrected to the working placement
`sutarti --endpoint http://127.0.0.1:9090 stop` (R-10).
`docs/user/sutarti/01-getting-started.md` stop section notes the
process exits.

### Verification

Narrative inspection confirms corrected text in place; live stop
journey matches the documented behaviour exactly.

### Outcome

Documentation = runtime behaviour.

---

# 3. Correction Group B — Runtime Evidence Parity

## C-B1 — R-03: runtime-mediated execution persisted no evidence

### Before

Chord execution through the runtime `/api/execute` path completed
without persisting any `chord_run_trace` artefact. The CLI
`chord run` path persisted evidence; the runtime path did not —
a runtime-alignment gap (Demonstrated ≠ Executed evidence).

Evidence: `../AL5-WP1/AL5-WP1-RISK-REGISTER.md` R-03.

### Correction

`sutarti/runtime/core.py` `_execute_via_chorais()`: after
`run_chord_file(...)` succeeds, the AL3-WP-3 Stream B evidence
writer is invoked (`chord.test_runner.evidence.persist_run_evidence`)
with the chord source path. The resulting artefact path is recorded
as `trace_artefact` in the execution result. Persistence failure is
truthful: `trace_artefact` is `None` and an observability warning
event is emitted — execution is never failed and no artefact path is
fabricated.

### Verification

Proving tests: `test_r03_runtime_execute_persists_chord_run_evidence`
(real chord pipeline; asserts `artefact_kind == "chord_run_trace"`,
`runtime_canonical_digest` present, actor reference = chord path),
`test_r03_evidence_persistence_failure_is_truthful` — PASS.

Live rerun (runtime `/api/execute`, 2026-11-24):

```text
result.trace_artefact =
  outputs/traces/al5wp2-evidence-journey-chord-20261124T235744611481.json
artefact_kind       = chord_run_trace
runtime_canonical_digest present
runtime status      = terminated (normal_no_transitions)
```

The artefact is served by the provenance surface:
`GET /api/provenance/traces` returns the trace with
`trace_id al5wp2-evidence-journey-chord-20261124T235744611481`,
`actor_type chord_program` — HTTP 200.

Evidence: `evidence/execute-response.json`,
`evidence/al5wp2-evidence-journey-chord-20261124T235744611481.json`,
`evidence/provenance-traces.json`.

### Outcome

Runtime-mediated execution now produces the same evidence artefact
kind as the CLI path, into the shared trace corpus. Parity achieved
through capability completion, not narrative qualification
(AL3-P14).

---

# 4. Correction Group C — State Truthfulness

## C-C1 — R-04: health `active_executions` accumulated completed executions

### Before

`active_executions` reported the length of the retained execution
corpus, so the counter accumulated completed executions after each
run (WP-1 observed 0→1→2). Health, diagnostics, telemetry and the
presence node view all overstated activity.

### Correction

- `sutarti/runtime/core.py`: added `active_execution_count()`
  counting contexts with `status == "running"`. `get_health()` now
  reports it. Completed records remain retained — the performance
  surface derives metrics from them — so no evidence was removed.
- `sutarti/web/api.py`: `runtime_summary`, `get_diagnostics` and
  `get_presence_node` use `runtime.active_execution_count()`.
- `sutarti/web/telemetry.py` `_execution_state()`:
  `active` uses `active_execution_count()` when available.

### Verification

Proving tests: `test_r04_health_reports_running_count`,
`test_r04_diagnostics_and_telemetry_report_running_count`,
`test_r04_presence_node_reports_running_count`, plus the runtime
helper test — PASS (4 tests).

Live rerun: after the R-03 journey execution completed:

```text
GET /api/health        -> active_executions: 0 (healthy)
GET /api/diagnostics   -> active_executions: 0
GET /api/telemetry/summary -> executions {source: runtime_state,
                                            started_total: 0, active: 0}
```

Evidence: `evidence/diagnostics.json`, `evidence/telemetry.json`,
`evidence/execute-response.json` (journey result).

### Outcome

Every surfaced execution-activity metric now corresponds to runtime
evidence (RA-2). No performance evidence was destroyed.

---

## C-C2 — R-05: registry CLI exited 0 on error payloads

### Before

`_cmd_registry` printed the server's structured error payload and
returned exit code `0`. Scripts could not distinguish truthful
501 absence from success.

### Correction

`sutarti/cli/main.py` `_cmd_registry`: returns exit `1` when the
result payload contains `"error"`.

### Verification

Proving tests: 4 registry exit-code tests (stub client) — PASS.

Live rerun:

```text
registry export    -> exit 1  (truthful 501 not_implemented payload)
registry snapshot  -> exit 0  (status: saved)
registry merge     -> exit 1  (truthful 501 not_implemented payload)
```

Evidence: `evidence/registry-export.out`,
`evidence/registry-snapshot.out`, `evidence/registry-merge.out`.

### Outcome

Exit codes are truthful. The 501 payloads remain the CORRECT server
behaviour per AD-P7-REVIEW-01 D-D and AD-DEMO-AL2-COMPOSITE-01 Q4 —
they were not "fixed" into success.

---

## C-C3 — R-06: `cognition inspect personas` showed 0 while `cognition run` executed analyst@1.0.0

### Correction

The personas inspection pathway was aligned to the resolution model
used by execution (major.minor versioning maps `core.Analyst@1.0`
to `analyst@1.0.0`; hub-registered entries are reported with a
truthful `resolution_note` rather than hidden). Missing stdlib
directories produce a truthful error rather than a silent zero.

### Verification

Proving tests: 3 tests (helper, end-to-end handler output,
missing-stdlib truthful error) — PASS.

Live verification (executed 2026-11-24, hermetic server):
`cognition inspect personas` lists `stdlib_scope` including
`core.Analyst@1.0` with truthful `resolution_note`; `entry_count`
remains 0 for hub-registered entries, reported truthfully.

### Outcome

What inspection shows matches what execution resolves.

---

## C-C4 — R-07: `/api/presence` reported stale "initializing"

### Before

The presence payload carried a stale stored snapshot value
(`initializing`) that did not track the live health state, and the
GET route mutated stored state on read.

### Correction

`sutarti/web/api.py` `get_presence()`: builds the presence payload
from the stored snapshot (`dict(...)`, never mutating the stored
record) and overrides `health_status` with the live
`runtime.health_status.value`.

### Verification

Proving tests: `test_r07_presence_reports_live_health`,
`test_r07_presence_shutting_down_is_live` (the latter also asserts
no mutation-on-read regression) — PASS.

Live rerun: `GET /api/presence` → HTTP 200,
`health_status: "healthy"`.

Evidence: `evidence/presence.json`.

### Outcome

Unknown/stale state no longer masquerades as current state;
`Unknown > Incorrect` and, after this correction, the presented
value is neither — it is the runtime value.

---

## C-C5 — R-09: registry export/merge documentation

### Correction

`docs/cli/sutarti/registry.md`: merge and export sections annotated
with the truthful-absence runtime status (501 not_implemented, exit
1, authority citation) and a "Runtime Status Summary" section added.
`docs/cli/sutarti/index.md`: registry subcommand list annotated;
misleading export example removed; "Snapshot and merge" example
reduced to a truthful snapshot example with a pointer.
`docs/user/sutarti/01-getting-started.md`: Workflow 2 registry-export
and Workflow 3 registry-merge steps annotated with truthful-absence
notes.

### Verification

Narrative inspection confirms corrected text in place; live exit
codes (C-C2) match the documented behaviour exactly.

### Outcome

Claimed behaviour = observed behaviour.

---

## C-C6 — R-10: `--endpoint` placement documentation

### Correction

`docs/cli/sutarti/stop.md`: example corrected to the working global
placement (`sutarti --endpoint http://127.0.0.1:9090 stop`), matching
the parser's global-flag semantics used throughout every live journey
in this work package.

### Verification

The exact documented placement was used for every CLI invocation in
the live journeys and worked every time.

### Outcome

Documented invocations execute as documented.

---

## C-C7 — `docs/guides/distributed-execution.md` — inspected, no edit required

Line 165 was inspected under R-09 scope: it is a bare command
listing with no behavioural claim, so there is nothing to correct.
Recorded here so the inspection is visible and the disposition is
explicit rather than silent.

---

# 5. Out-of-Scope Findings — Untouched

Per commission §3, R-11 through R-16 were not corrected:

```text
R-11  not touched
R-12  not touched
R-13  not touched
R-14  not touched
R-15  _error_payload recursion defect (sutarti/cli/client.py:35)
      deliberately not triggered — the new shutdown() error paths
      were written to avoid it
R-16  not touched
```

No out-of-scope code or documentation was modified.

---

# 6. Control Compliance

| Control | Compliance |
|----------|------------|
| DA-P1 Truthfulness | Every correction lowers claims to evidence or raises evidence to claims; no fabricated producer introduced |
| AL3-P6 No Deletion | No source, route, test, doc or record deleted |
| AL3-P7 Archive Routing | No retirement disposition arose; nothing required archiving |
| AL3-P12 Non-Regression | Ledger: 7 IMPROVED, 3 UNCHANGED, 0 REDUCED |
| AL3-P13 Restoration | N/A — no archive actions |
| AL3-P14 Completion over Retrenchment | R-03 and R-06 completed capability rather than lowering narrative |
| Record First, Fix Second | All findings were recorded in the WP-1 risk register before correction |

---

# 7. Provenance

- Commission: AL5-WP2-COMMISSION-01
- Findings source: `../AL5-WP1/AL5-WP1-RISK-REGISTER.md`
- Proving tests: `tests/unit/test_al5wp2_corrections.py` (20 tests)
- Non-regression: 147 operator/telemetry/performance/fabric tests,
  247 HITL tests — all passing post-correction
- Live journeys: hermetic server `127.0.0.1:18099`, 2026-11-24,
  evidence under `evidence/`

---
END OF CORRECTIONS RECORD
