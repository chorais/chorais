# AL4-WP-1 INVENTORY — Telemetry & Monitoring Sources

**Work Package:** AL4-WP-1 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §8
**Classification:** Assessment Record (W1/W2)
**Truthfulness Rule:** Only mounted, reachable sources are recorded as
available. Absent capability is recorded as absent, never assumed.

---

## 1. Reachable Runtime Sources (operator origin)

| Source | Location | State | Truthful Content |
|----------|----------|-------|------------------|
| Observability event log | `SutartiRuntime.observability_log` (`sutarti/runtime/core.py:118`) | MOUNTED | Append-only `RuntimeObservabilityEvent` records: `timestamp`, `event_type`, `component`, `level`, `message`, `context` |
| Observability callbacks | `SutartiRuntime.observability_callbacks` (`core.py:119`) | MOUNTED | Live-feed wiring indicator; the live bridge registers one callback at construction |
| Execution state | `SutartiRuntime.active_executions`, `execution_counter` | MOUNTED | Real execution activity (started count, currently active executions) |
| Health state | `SutartiRuntime.get_health()` (`core.py:318`) | MOUNTED | Health status, mesh connectivity, registry convergence, active executions |
| Startup time | `SutartiRuntime.startup_time` | MOUNTED (may be None) | Uptime derivation; None means Unknown |
| Live feed broadcast | `SutartiLiveBridge._on_observability_event` (`sutarti/web/live.py:252`) | MOUNTED | Real observability events published to `/ws/live` channels |
| Persisted trace artefacts | `outputs/traces/` via `bridge.list_artifacts()` | MOUNTED | Already exposed at `/api/runtime/artifacts` and `/api/provenance/traces` (DPI-WP-1) |
| Existing raw event tail | `GET /api/observe` (`sutarti/web/api.py:678`) | MOUNTED | Raw observability event tail with filter; no aggregation |

## 2. Existing-but-Unmounted Sources

| Source | Location | State | Disposition |
|----------|----------|-------|-------------|
| Engine telemetry subsystem | `sutarti/engine/telemetry/` (`TelemetryRuntime`, `StructuredLogger`, `DeterministicMetrics`, `DeterministicTracer`, exporters, governance enforcers) | UNMOUNTED at origin | The operator origin (`SutartiRuntime`) holds no engine reference; execution goes through `run_chord_file` (`chord/bootstrap/run_chord.py`), which does not consume `TelemetryRuntime`. The subsystem is real, governed code, but **no truthful runtime signal from it reaches the operator origin.** Recovery of the engine estate is out of scope for AL4-WP-1; the origin must report this absence truthfully rather than synthesize substitute metrics. |
| Archived mesh telemetry endpoints | `archive/DEMO-ALIGNMENT/chorais/web/mesh/telemetry_endpoints.py` | RETIRED (Phase 4 archive) | Not recovered; mesh topology remains deferred with binding preconditions |
| Prometheus/OTLP exporters | `sutarti/engine/telemetry/exporters/` | UNMOUNTED at origin | Engine-side only; no distributed metric exposure configured on the origin |

## 3. Identified Gap (recovery target)

The origin exposes raw event tails (`/api/observe`) and health summaries
(`/api/runtime/summary`) but **no governed telemetry aggregation view**:
no counts by event type, level, or component; no execution activity
totals; no explicit statement of which telemetry estates are wired versus
unmounted. An operator cannot currently answer "what has this node been
doing" from one truthful, authorised surface.

## 4. Fabrication Risks Identified

- Deriving failure counts by parsing event message text would be inference
  — prohibited; only direct state reads are used.
- Reporting engine telemetry capability as available because the code
  exists would violate DA-P1 — the origin reports it as not-wired.
- Reporting uptime when `startup_time` is None would fabricate a value —
  rendered as Unknown.
- Subsystem/coverage claims beyond observed event history would imply
  unobserved activity — not emitted.

---

**Inventory Status:** COMPLETE
**Residual Unknowns:** engine telemetry wiring depth (recorded as
unmounted-at-origin; no further investigation authorised under this WP)
