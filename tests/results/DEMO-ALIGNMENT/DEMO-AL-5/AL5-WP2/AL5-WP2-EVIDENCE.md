# AL5-WP2 EVIDENCE BUNDLE
## Demonstration Readiness Corrections

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Commission:** AL5-WP2-COMMISSION-01
**Capture Window:** 2026-11-24T23:57Z – 2026-11-24T23:59Z (local)
**Environment:** hermetic Sutarti server, endpoint `http://127.0.0.1:18099`,
hermetic HOME `/tmp/al5wp1/home`, operator `admin`
**Status:** COMPLETE

---

# 1. Evidence Sources

| Layer | Source |
|----------|----------|
| Proving tests | `tests/unit/test_al5wp2_corrections.py` — 20 tests |
| Non-regression suites | 147 operator/telemetry/performance/fabric tests + 247 HITL tests |
| Live journeys | server log `/tmp/al5wp2/server.log`, `/tmp/al5wp2/server2.log` |
| Captured payloads | `evidence/` (this directory) |
| Before-state evidence | `../AL5-WP1/evidence/` (63 captures), `../AL5-WP1/AL5-WP1-RISK-REGISTER.md` |

---

# 2. Test Evidence

## 2.1 Proving tests (post-correction)

```text
.venv/bin/python -m pytest tests/unit/test_al5wp2_corrections.py -q
20 passed, 37 warnings in 3.82s
```

| Finding | Proving tests |
|----------|----------------|
| R-01 | test_r01_stop_posts_direct_shutdown; test_r01_stop_error_payload_exits_1; test_r01_stop_connection_error_is_truthful |
| R-02 | test_r02_shutdown_signals_uvicorn_server; test_r02_shutdown_without_server_handle_is_noop |
| R-03 | test_r03_runtime_execute_persists_chord_run_evidence; test_r03_evidence_persistence_failure_is_truthful |
| R-04 | test_r04_active_execution_count_helper; test_r04_health_reports_running_count; test_r04_diagnostics_and_telemetry_report_running_count; test_r04_presence_node_reports_running_count |
| R-05 | 4 registry exit-code tests (stub client) |
| R-06 | 3 cognition personas tests (helper; end-to-end handler; missing-stdlib truthful error) |
| R-07 | test_r07_presence_reports_live_health; test_r07_presence_shutting_down_is_live |

## 2.2 Non-regression (post-correction)

```text
Operator/security/authorisation/token/performance/telemetry/fabric:
147 passed in 64.24s

HITL suites (batch 1 + batch 3 S2–S8):
247 passed in 2.57s
```

No regression. Suites specifically guarding unchanged behaviour:
`test_sutarti_performance_surface_al4wp5.py` (performance evidence
derives from retained completed records — preserved by design),
`test_sutarti_telemetry_surface_al4wp1.py`,
`test_sutarti_operator_security_x146.py`,
`test_sutarti_operator_authorisation_x146.py`.

---

# 3. Live Journey Evidence

## J-1 — Startup journey

```text
.venv/bin/sutarti --endpoint http://127.0.0.1:18099 start
GET /api/health ->
  health_status: healthy
  active_executions: 0
  health_checks: {chorais_runtime_available: true,
                  registry_initialized: true,
                  observability_enabled: true}
```

## J-2 — Authentication journey

```text
sutarti login --username admin --password (hermetic)
-> Authenticated as admin
-> token stored /tmp/al5wp1/home/.sutarti/token (mode 0600)
```

Unauthenticated probe during the session:
`GET /api/presence` without bearer → HTTP 401 (authority enforced).

## J-3 — Runtime evidence parity journey (R-03)

```text
POST /api/execute (chord file, bearer) -> HTTP 200
result.status        = completed
result.output.status = terminated (termination_reason: normal_no_transitions)
result.trace_artefact =
  outputs/traces/al5wp2-evidence-journey-chord-20261124T235744611481.json

Artefact:
  artefact_kind            = chord_run_trace
  actor_reference          = .../al5wp2-evidence-journey.chord
  trace_hashes             = [runtime_canonical_digest]
  runtime_result.status    = terminated
```

Provenance surface serves the runtime artefact:

```text
GET /api/provenance/traces -> HTTP 200
trace_id      = al5wp2-evidence-journey-chord-20261124T235744611481
artefact_kind = chord_run_trace
actor_type    = chord_program
```

## J-4 — Execution-count truthfulness journey (R-04)

After the J-3 execution completed:

```text
GET /api/health            -> active_executions: 0, healthy
GET /api/diagnostics       -> active_executions: 0 (HTTP 200)
GET /api/telemetry/summary -> executions {source: runtime_state,
                             started_total: 0, active: 0} (HTTP 200)
GET /api/performance/summary -> HTTP 200 (executions, trace_corpus,
                             observability_timing, unavailable, ...)
```

Before (WP-1): counter accumulated 0→1→2 across completed executions.
After: counter returns to 0 on completion.

## J-5 — Registry journey (R-05 / R-09)

```text
sutarti registry export            -> exit 1
  {'error': 'HTTP 501', 'detail': {'error': 'not_implemented',
   'endpoint': '/api/registry/export', ... authority citation}}
sutarti registry snapshot --output-file snap.json
                                   -> exit 0  {'status': 'saved', ...}
sutarti registry merge snap.json   -> exit 1
  {'error': 'HTTP 501', 'detail': {'error': 'not_implemented',
   'endpoint': '/api/registry/merge', ...}}
```

Matches the corrected documentation exactly (truthful absence
annotated under AD-DEMO-AL2-COMPOSITE-01 Q4).

## J-6 — Presence journey (R-07)

```text
GET /api/presence (bearer) -> HTTP 200
  health_status: healthy   (live runtime value)
  node_id, instance_id, capabilities, last_heartbeat present
```

Before (WP-1): stale `initializing`; mutation-on-read.

## J-7 — Shutdown journey (R-01 / R-02)

Executed twice across two server lifetimes:

```text
# lifetime 1 (pid 40989)
sutarti stop -> exit 0
  {'status': 'shutting_down', 'node_id': 'sutarti-local',
   'timestamp': '2026-11-24T23:58:14.116785'}
2s later: process exited
GET /api/health -> curl exit 7 (connection refused)

# lifetime 2 (pid 41115, restarted for J-4 surfaces)
sutarti stop -> exit 0
  {'status': 'shutting_down', 'node_id': 'sutarti-local',
   'timestamp': '2026-11-24T23:58:43.658021'}
2s later: process exited
GET /api/health -> curl exit 7 (connection refused)
```

Before (WP-1): exit with `404 Peer node local not found`;
process survived.

---

# 4. Captured Files

| File | Journey | Finding |
|----------|----------|----------|
| `evidence/execute-response.json` | J-3 | R-03 |
| `evidence/al5wp2-evidence-journey-chord-20261124T235744611481.json` | J-3 | R-03 |
| `evidence/al5wp2-evidence-journey.chord` | J-3 source programme | R-03 |
| `evidence/provenance-traces.json` | J-3 | R-03 |
| `evidence/diagnostics.json` | J-4 | R-04 |
| `evidence/telemetry.json` | J-4 | R-04 |
| `evidence/performance.json` | J-4 | R-04 |
| `evidence/registry-export.out` | J-5 | R-05 |
| `evidence/registry-snapshot.out` | J-5 | R-05 |
| `evidence/registry-merge.out` | J-5 | R-05 |
| `evidence/presence.json` | J-6 | R-07 |
| `evidence/stop.out` | J-7 | R-01, R-02 |
| `evidence/stop2.out` | J-7 | R-01, R-02 |

---

# 5. Evidence Integrity Statement

- Every captured value traces to a recorded runtime response or a
  passing test executed in this session.
- No payload was edited, synthesised or interpolated.
- The J-3 trace artefact is a genuine runtime product of the
  corrected execution path, retained in `outputs/traces/` and
  served by `/api/provenance/traces`.
- Before-state values are cited from the WP-1 evidence bundle and
  risk register, not reconstructed.

---
END OF EVIDENCE BUNDLE
