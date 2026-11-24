# AL4-WP-5 Inventory — Performance Evidence Sources

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **WP:** AL4-WP-5 (WP5-A)
**Authority:** AL4-WP-5-COMMISSION-01 §3 (authorised inputs only)
**Status:** COMPLETE

---

## 1. Authorised Sources Found (with producers)

| # | Source | Location | Evidence it yields | Producer status |
|---|---|---|---|---|
| S1 | Execution contexts | `SutartiRuntime.active_executions` | `started_at`, `completed_at`, `status` per execution → observed durations | REAL — written by `SutartiRuntime.execute()` (core.py:282, 307) |
| S2 | Execution counter | `SutartiRuntime.execution_counter` | started-total | REAL |
| S3 | Observability log | `SutartiRuntime.observability_log` | event timestamps → totals, first/last, trailing-hour counts, rate-over-uptime | REAL — every event carries `timestamp` (core.py:451) |
| S4 | Trace-artefact corpus | `artifacts_dir` (default `outputs/traces/`) | file count, newest `created_at` | REAL files; read-only inventory (DPI-B convention) |
| S5 | Registry convergence | `distributed_registry.get_convergence_status()` | `last_sync` freshness evidence | REAL (null → unknown) |
| S6 | Startup time | `SutartiRuntime.startup_time` | uptime | REAL |
| S7 | Telemetry summary | `GET /api/telemetry/summary` (AL4-WP-1) | cross-check / complementary aggregates | REAL (already ratified) |

## 2. Authorised-but-Absent (declared, not invented)

| Metric | Why absent |
|---|---|
| per-request latency percentiles | no per-request timing producer at the origin |
| per-route throughput | no request-counting producer |
| cpu/memory utilisation | no resource producer wired to the origin |
| benchmark results | no benchmark suite wired; synthetic benchmarks excluded by R-5 |
| saturation/error rates | would require inference, not observation |

## 3. Unauthorised Sources (excluded by commission §3)

- simulator metrics — estate retired under P7 (D8); not consulted
- caller-submitted metrics — the archived estate's `POST /api/mesh/performance/metrics`
  pattern is explicitly not revived; no POST surface exists
- archived mesh performance endpoints (`chorais/web/mesh` estate) — archived;
  shape rejected as recovery target (R-5)
- mock performance results / fabricated latency or throughput — prohibited (DA-P1)

## 4. Rejected Contract Finding (recorded)

The live dormant SPA performance pages fetch
`/api/mesh/performance/dashboard` whose `PerformanceDashboard` contract
(`presence/src/lib/performance/adapter.ts`) is built entirely on rejected
rich-fabric metrics: `avg_routing_latency`, `avg_schema_validation_time`,
`avg_fastlane_hit_rate`, `avg_error_rate`, per-node certification timing.
No producer exists for any field; mapping the evidence surface onto that
contract would require fabrication-shaped values. The contract is recorded
as a **design input only**; the dormant pages keep truthful-unknown. See
AL4-WP5-DESIGN.md §5 and AL4-HOUSEKEEPING.md HK-3.
