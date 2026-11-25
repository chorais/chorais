# AL5-WP1-OPERATOR-JOURNEYS — Stream A Validation Record

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

## 1. Scope

Stream A validates complete operator workflows end-to-end against the live
estate, executed under the E-LIVE method defined in
`AL5-WP1-VALIDATION-PLAN.md`. Every observation below cites a captured
evidence file. No implementation changes were performed during validation.

---

## 2. Journey J-1 — Runtime Startup (PASS)

Steps executed exactly as an operator would:

1. `sutarti --endpoint http://127.0.0.1:18099 start` — server banner healthy.
2. `GET /api/health` → 200 `healthy`, `registry_initialized: true`,
   `observability_enabled: true` (`evidence/e-live-1-health.json`).
3. `GET /api/ready` → 200 `{"status":"ready"}`.

No undocumented intervention required beyond the global-flag placement
variance (R-14). **PASS.**

## 3. Journey J-2 — Runtime Shutdown (FAIL)

1. `sutarti stop` → `{'error': 'HTTP 404', 'detail': 'Peer node local not found'}`
   (`evidence/e-live-2-stop-output.txt`). Runtime unaffected.
2. Governed `POST /api/shutdown` (ADMIN_ACTION) → 200 `shutting_down`
   (`evidence/e-live-2-direct-shutdown.txt`); health then reports
   `health_status: shutting_down` but keeps serving; process never exits
   (`evidence/e-live-2-after-shutdown.txt`).
3. Runtime could only be stopped by killing the process outside the estate.

The operator cannot stop the estate through any documented command.
**FAIL — R-01, R-02.**

## 4. Journey J-3 — Operator Authentication (PASS)

1. Unauthenticated `GET /api/runtime/summary` → 401 `Authentication required`.
2. `POST /auth/token` with wrong password → 401 `Invalid credentials`.
3. `POST /auth/token` with correct password → 200 governed token +
   `roles: ["admin"]` (`evidence/e-live-3-token-issued.json`).
4. `sutarti login` → token stored `~/.sutarti/token` mode 0600;
   `sutarti status` / `sutarti health` succeed as governed commands.
5. `/auth/me` → identity-plane surface classified and enforced
   (`evidence/e-live-auth-me.json`).

Authority controls are visible and enforced; deny-by-default posture
confirmed live. **PASS.**

## 5. Journey J-4 — Registry (PASS with variances)

1. `GET /api/registry/inspect`, `/api/registry/distributed` → 200 with live
   registry evidence.
2. `GET /api/registry/local` → 501 truthful absence citing
   AD-P7-REVIEW-01 ruling D-D (`evidence/e-live-registry-local.json`).
3. `sutarti registry export --object-type personas` and
   `sutarti registry merge` → 501 truthful absence citing
   AD-DEMO-AL2-COMPOSITE-01 ruling Q4 — but CLI exit code 0 (R-05).
4. `sutarti registry snapshot --output-file` → works; file written.

Registry narrative (inspect/distributed/snapshot) matches behaviour;
export/merge are truthfully absent but documented as working (R-09).
**PASS with variances.**

## 6. Journey J-5 — Presence (PASS with variance)

1. `GET /api/presence` → 200; node identity, capabilities and mode rendered
   from runtime state; no fabricated peers (`evidence/e-live-presence.json`).
2. Variance: `health_status: initializing` while `/api/health` reports
   `healthy` — stale snapshot (R-07).

Unknown-state handling is truthful; no fabricated state observed. **PASS
with variance.**

## 7. Journey J-6 — Telemetry (PASS)

1. `GET /api/telemetry/summary` → every field carries
   `source: runtime_state`; engine telemetry rendered as truthful unknown
   with authority citation AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §7
   (`evidence/e-live-telemetry-summary.json`).
2. After two live executions: `started_total: 2`, events incremented —
   counters track observed activity (`evidence/e-live-telemetry-post-exec.json`).

Every displayed value traces to evidence. **PASS.**

## 8. Journey J-7 — Performance (PASS)

1. `GET /api/performance/summary` → `source: runtime_evidence`; unavailable
   metrics explicitly enumerated in `unavailable[]` with reasons
   (`evidence/e-live-performance-summary.json`).
2. After one completed execution: `durations.observed_count: 1`, `active: 0`
   — correctly reflects completion (`evidence/e-live-performance-post-exec.json`).

`Unavailable != Hidden` satisfied verbatim. **PASS.**

## 9. Journey J-8 — Governed Execution (PASS with finding)

1. `sutarti exec examples/chord/basic.chord` → `status: completed`; 3 stages
   success; full observability trace; 0 policy violations
   (`evidence/e-live-exec-basic-chord.txt`, `evidence/e-live-exec-2.txt`).
2. Finding: no persistent trace artefact is produced by the runtime path —
   provenance corpus unchanged before/after (151 traces, newest pre-exec)
   (`evidence/e-live-provenance-traces-post-exec.json`). Contrast: CLI-direct
   `chord run` persists a 11.7 KB artefact (`evidence/e-cli-run-basic.txt`).
   **R-03.**
3. `/api/health` `active_executions` accumulated 0 → 1 → 2 across completed
   executions while the performance surface correctly reported `active: 0`
   (`evidence/e-live-health-post-exec-2.json`). **R-04.**

**PASS with findings.**

---

## 10. Journey Summary

| Journey | Status | Blocking? |
|---------|--------|-----------|
| J-1 Startup | PASS | — |
| J-2 Shutdown | FAIL | Yes — operator cannot stop the estate |
| J-3 Authentication | PASS | — |
| J-4 Registry | PASS w/ variances | — |
| J-5 Presence | PASS w/ variance | — |
| J-6 Telemetry | PASS | — |
| J-7 Performance | PASS | — |
| J-8 Governed Execution | PASS w/ findings | No — but weakens the runtime-evidence story |

## Provenance

- Raw captures: `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/evidence/`
- Findings register: `AL5-WP1-RISK-REGISTER.md`
- Gate record: `AL5-WP1-E-LIVE.md`
