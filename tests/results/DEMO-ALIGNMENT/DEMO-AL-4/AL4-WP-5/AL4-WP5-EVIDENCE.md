# AL4-WP-5 Evidence Package — Performance Evidence Surface

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **WP:** AL4-WP-5
**Status:** COMPLETE

---

## 1. Implementation Evidence

| Artefact | Change |
|---|---|
| `sutarti/web/performance.py` | NEW — evidence-based performance derivation (`build_performance_evidence`) |
| `sutarti/web/api.py` | `GET /api/performance/summary` wired READ-governed; docstring route register updated |
| `sutarti/web/authorisation.py` | `("GET", "/api/performance/summary"): Permission.READ` published |
| `archive/DEMO-ALIGNMENT/chorais/runtime/distributed_routing_endpoints.py` | HK-1: moved from live tree (git-tracked rename) — unimportable dead code, zero consumers |
| `tests/unit/test_sutarti_performance_surface_al4wp5.py` | NEW — 27 tests asserting AL4-PERF-AC-1..8 by name |

No new capability beyond commission scope. No deferred estate modified.
Dormant stability and performance SPA pages untouched (truthful-unknown
retained).

## 2. Verification Evidence

### 2.1 Primary suite (AC-1..8 by name)

```
tests/unit/test_sutarti_performance_surface_al4wp5.py
27 passed, 84 warnings in 4.06s   (exit 0)
```

Full output: `AL4-WP5-test-output.txt`

### 2.2 Inherited invariants (AL4-PERF-AC-7)

```
tests/unit/test_sutarti_operator_authorisation_x146.py    (WS-3)
tests/unit/test_sutarti_telemetry_surface_al4wp1.py       (AL4-WP-1)
tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py  (DPI-WP-1)
tests/unit/test_sutarti_p6_surface_truthfulness_x146.py   (P6)
tests/unit/test_sutarti_fabric_surface_al4wp4.py          (AL4-WP-4)
tests/unit/test_sutarti_performance_surface_al4wp5.py     (AL4-WP-5)

136 passed, 387 warnings in 63.03s   (exit 0)
```

Full output: `AL4-WP5-inherited-invariants-output.txt`

WS-1, WS-3, P6, DPI and AL4 invariants continue to pass — no baseline
supersession was required this work package (the new route is additive;
P6 pins unaffected since `/api/performance/*` was never pinned absent).

### 2.3 Burn-in summary

| Run | Result |
|---|---|
| Targeted new suite (iterative) | 20 passed → 7 failures diagnosed → fixed → 27 passed |
| Inherited invariants | 136 passed |

Recorded failures during development (all resolved):

1. Truthfulness-word substring scans tripped on the module's own
   documentation and the `unavailable` declaration text — replaced with
   structural checks (import scan; payload-key scan).
2. Derivation-statement assertion asserted substring-in-text rather than
   key presence — corrected.
3. `registry_convergence_freshness`: the registry snapshot exposes
   `last_sync` (null when never synced), not `snapshot_timestamp` — module
   updated to prefer `last_sync`, null → `"unknown"`.

## 3. Provenance Trail

- Commissioning authority: AL4-WP-5-COMMISSION-01 (recorded verbatim at
  `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL4-WP5-COMMISSION-01.md`)
- Binding constraints: AD-P7-WP7-REVIEW-01 R-5; AD-AL4-WP2-REVIEW-01;
  DA-P1; AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01
- Predecessor surfaces: AL4-WP-1 (telemetry), AL4-WP-4 (fabric) — this
  surface builds on both and reuses their conventions
- Session record: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-4/session-log.md`

## 4. Traceability Demonstration (WP5-D)

Representative chains proven by test:

1. `executions.durations.mean_seconds` → `durations.derivation` →
   `active_executions[exec].started_at/completed_at` → recomputed in
   `test_durations_recomputed_from_recorded_timestamps`
2. `observability_timing.events_last_hour` → `events_last_hour_derivation`
   → `observability_log[n].timestamp` → recomputed in
   `test_event_figures_recomputed_from_log`
3. `trace_corpus.newest_created_at` → artefact file `created_at` →
   recomputed in `test_trace_corpus_figures_recomputed_from_real_files`
4. `registry_convergence_freshness` → `get_convergence_status()["last_sync"]`
   → `test_convergence_freshness_from_registry`
5. `executions.started_total` → `execution_counter` (real `execute()` path)
   → `test_real_execute_path_records_evidence`

## 5. Residuals Recorded

- Dormant SPA performance pages remain truthful-unknown; their archived-shape
  contract recorded as design input (AL4-WP5-INVENTORY.md §4, HK-3).
- No per-request latency, throughput, utilisation, benchmark, or error-rate
  producers exist; all declared in `unavailable` — recovery requires real
  producers, which is successor-commission territory.
- HK-1 archive provenance: git rename preserves history; the archived file's
  dead imports (live-absent `distributed_planner`/`distributed_scheduler`)
  recorded in AL4-HOUSEKEEPING.md.
