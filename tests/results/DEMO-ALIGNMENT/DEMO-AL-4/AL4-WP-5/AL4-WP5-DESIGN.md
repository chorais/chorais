# AL4-WP-5 Design — Performance Evidence Surface

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **WP:** AL4-WP-5 (WP5-B/C)
**Authority:** AL4-WP-5-COMMISSION-01 · AD-P7-WP7-REVIEW-01 R-5 · DA-P1
**Status:** COMPLETE (design as implemented)

---

## 1. Design Principle

```
Evidence, Not Simulation
```

Every displayed figure is either (a) an observed value read from real
runtime records, or (b) an arithmetic derivation over observed values,
carrying an explicit `derivation` statement. Nothing is interpolated,
percentiled, averaged where observations don't exist, or substituted.

## 2. Architecture

```
Runtime evidence records
    ├── active_executions (started_at / completed_at / status)
    ├── execution_counter
    ├── observability_log (event timestamps)
    ├── startup_time
    └── distributed_registry.get_convergence_status() → last_sync
Trace artefact corpus (artifacts_dir, read-only inventory)
    ▼
sutarti/web/performance.py   build_performance_evidence(runtime, traces_dir)
    ▼
GET /api/performance/summary  (READ-governed, require_permission(Permission.READ))
```

One derivation function, one endpoint, stateless, GET-only. No SPA contract
from the archived estate is adopted (see §5).

## 3. Metric Model

| Metric | Origin | Derivation | Producer absent → |
|---|---|---|---|
| `uptime_seconds` | `startup_time` | now − started | `"unknown"` |
| `executions.started_total` | `execution_counter` | direct | `"unknown"` |
| `executions.by_status` / `.active` | context `status` fields | direct counts | `{}` / 0 (observed absence) |
| `executions.durations.{min,max,mean,last}_seconds` | context `started_at`+`completed_at` | `completed_at − started_at` per completed context | `"unknown"` + `observed_count: 0` |
| `observability_timing.events_total / first / last` | log records | direct | `null` |
| `observability_timing.events_last_hour` | log timestamps | count within trailing hour of wall clock | 0 (observed) |
| `observability_timing.event_rate_per_minute_over_uptime` | events + uptime | `events_total / uptime_minutes` — only when both exist | `"unknown"` |
| `trace_corpus.{available,total_traces,newest_created_at}` | artefact files | read-only inventory; unparsable files counted but contribute no timestamp | `"unknown"` + available:false note |
| `registry_convergence_freshness` | registry `last_sync` | direct | `"unknown"` |

## 4. Unknown-State Behaviour (AL4-PERF-AC-4)

- Fresh runtime (never started): uptime unknown; durations unknown with
  `observed_count: 0`; rate unknown — never zero-as-fact.
- Running/failed executions: no `completed_at` recorded by the runtime →
  contribute **no duration** (no inference, no censored-at-now estimate).
- Unparsable recorded timestamps degrade to unknown (corruption surfaced,
  never masked).
- Absent trace corpus root: reported, not fabricated.
- The `unavailable` register declares every producer-less metric with a
  reason (latency percentiles, per-route throughput, utilisation, benchmark
  results, saturation/error rates).

## 5. Presentation Boundary (deliberate)

The commissioned presentation is the governed read-only API surface. The
existing dormant SPA pages (`/performance`, `/performance/[node]`,
`/performance/certification`) fetch the archived-shape
`/api/mesh/performance/dashboard` contract whose fields are all rejected
rich-fabric metrics with no producers (R-5). Mounting that path or adopting
that contract would force fabrication-shaped values, so:

- the evidence surface is served at its own truthful path
  (`/api/performance/summary`);
- the dormant pages remain truthful-unknown (unchanged);
- a truthful SPA performance view requires a successor presentation
  decision (new page consuming this evidence shape, or contract redesign) —
  recorded as a recovery candidate, not executed here.

## 6. Authorisation

- `("GET", "/api/performance/summary"): Permission.READ` in the published
  `ROUTE_PERMISSIONS` map; wired with `require_permission(Permission.READ)`.
- No POST/DELETE anywhere in the module; caller-submitted metrics are
  unauthorised by commission §3 and structurally impossible.

## 7. Traceability Chain (WP5-D)

```
Displayed figure
    → derivation statement in payload
    → runtime record (execution context / observability event / trace file / registry snapshot)
    → recomputed independently by the test suite (AL4-PERF-AC-1/AC-5)
```

## 8. Housekeeping Track (parallel, HK-1..HK-3)

Executed alongside — full dispositions in `AL4-HOUSEKEEPING.md`:

- HK-1 `chorais/runtime/distributed_routing_endpoints.py` → ARCHIVED
  (unimportable dead code: imports live-absent planner/scheduler modules;
  zero consumers) → `archive/DEMO-ALIGNMENT/chorais/runtime/`
- HK-2 dormant stability pages → RETAINED truthful-unknown, routed to
  future stability-recovery commission
- HK-3 residual inventory produced
