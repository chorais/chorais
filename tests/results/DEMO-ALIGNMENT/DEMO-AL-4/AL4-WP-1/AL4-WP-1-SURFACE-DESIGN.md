# AL4-WP-1 SURFACE DESIGN — Telemetry & Monitoring Recovery

**Work Package:** AL4-WP-1 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §8–§9
**Classification:** Design Record (W3)

---

## 1. Recovered Surface

`GET /api/telemetry/summary` — a governed, read-only telemetry aggregation
view on the operator origin, built exclusively from the serving runtime's
own state.

## 2. Data Sources (all runtime state; AL4-T1)

| Field Group | Source |
|-------------|--------|
| `node_id`, `health_status` | `SutartiRuntime` identity and `get_health()` |
| `uptime_seconds` | `startup_time` derivation; `unknown` when unrecorded |
| `observability.total_events` / `by_event_type` / `by_level` / `by_component` / `last_event_at` | direct aggregation over `observability_log` |
| `observability.live_feed_subscribers` | `len(observability_callbacks)` — real wiring indicator |
| `executions.started_total` / `active` | `execution_counter`, `active_executions` |
| `engine_telemetry` | truthful-absence declaration (see §4) |

## 3. Truthfulness Rules Applied

- Only observed event values appear in breakdowns; an empty history
  aggregates to empty maps, never invented coverage (AL4-T2).
- No failure/success totals are derived by parsing event message text —
  that would be inference (AL4-T2).
- `uptime_seconds` is `unknown` unless a real startup timestamp exists
  (AL4-T5).
- Every aggregate is independently recomputable from
  `runtime.observability_log` (AL4-T1, test-enforced).

## 4. Engine Telemetry Estate — Truthful Absence

The `sutarti/engine/telemetry` subsystem (TelemetryRuntime, deterministic
metrics/tracing, governed exporters) is real governed code, but no engine
runtime is reachable from the operator origin (execution flows through
`chord.bootstrap.run_chord.run_chord_file`). The surface therefore declares:

```text
present_at_origin: false
state: unknown
reason: engine telemetry subsystem is not wired to the operator origin;
        no truthful runtime source exists for it here. No metrics are
        invented.
```

This follows the DEMO-AL:1 unknown-state convention and the binding
telemetry preconditions (AD-P7-WP7-REVIEW-01 R-3). Wiring the engine
estate into the origin would be new capability scope and is not
authorised under AL4-WP-1; it is recorded as a candidate for a successor
work item if the demonstration requires it.

## 5. Authorisation Posture

- Route registered as `("GET", "/api/telemetry/summary"): Permission.READ`
  in `ROUTE_PERMISSIONS` and published via `GET /api/security/policy`
  (AL4-T4).
- GET-only; mutation methods are refused by the authorisation middleware
  (403) — no mutation pathway exists (DPI T-5 posture inherited).
- The WS-3 unclassified-route invariant remains green.

## 6. Relationship to Existing Surfaces

| Surface | Relationship |
|---------|--------------|
| `GET /api/observe` | unchanged; raw event tail. The summary adds aggregation the tail cannot provide (AL4-T6). |
| `GET /api/runtime/summary` | unchanged; health-derived posture. |
| `GET /api/provenance/traces` (DPI-WP-1) | unchanged; persisted trace artefacts. |
| `/ws/live` observability channels | unchanged; real events continue to broadcast. |

## 7. Deliberate Non-Scope

- Engine telemetry wiring (recorded as truthful absence; successor item).
- Mesh telemetry recovery (deferred, binding preconditions).
- Prometheus/OTLP distributed exposure (engine-side, unmounted).
- Presence SPA telemetry page (API-level surface only, matching DPI-WP-1
  posture; UI is a successor concern).

---

**Design Status:** COMPLETE
