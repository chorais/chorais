# AL3-WP-3 Stream C — AL4 Presentation Consumers

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion — Stream C
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Origin:** AD-AL3-WP1-REVIEW-01 Q7; AD-AL3-WP2-REVIEW-01 Finding E
**Controls:** DA-P1 Truthfulness; AL3-P1..P14; AL4-FABRIC / AL4-PERF invariants unchanged
**Status:** IMPLEMENTED

---

## 1. Commission Requirement

Stream C of AL3-WP-3-COMMISSION-01 §6:

> Create demonstrable operator-facing presentation surfaces for existing
> AL4 capability estates.

Candidate domains: Telemetry, Governance, Provenance, Performance.

Success condition: one or more presentation consumers exist for capability
already present within the API surfaces.

Constraint (commission §6 Stream C): the work is classified as
**Capability Expansion**, not Capability Correction.

---

## 2. Consumers Delivered

Two presentation consumers are delivered, both consuming **existing,
READ-governed AL4 API surfaces** — no new runtime capability, no new
endpoint, no authority-model change.

### 2.1 Telemetry consumer (AL4-WP-1 surface)

- `presence/src/lib/telemetry/adapter.ts` (NEW) — truthful payload model
  mirroring `/api/telemetry/summary` (`sutarti/web/telemetry.py:76-99`,
  mounted `sutarti/web/api.py:417-421`, READ-governed):
  `TelemetrySummary:37`, `TelemetryObservability:13`,
  `TelemetryExecutionState:23`, `EngineTelemetryStatus:30`.
  Truthful rendering helpers: `renderValue` (52) renders
  `null`/`undefined`/`"unknown"` as the literal **Unknown**;
  `formatUptime` (60) and `formatTimestamp` (73) preserve unknown state.
- `presence/src/routes/telemetry/+page.svelte` (NEW) — follows the
  established surface-state pattern (`fetchSurfaceState`,
  `presence/src/routes/telemetry/+page.svelte:20-24`): a 404 from the
  operator origin renders UNKNOWN via `SurfaceUnknown` (56-60), never a
  fabricated metric. Renders health, uptime, event totals, execution
  state, and the three observability breakdowns.
- **Engine telemetry truthful-unknown:** the origin declares the engine
  telemetry subsystem not wired (`sutarti/web/telemetry.py:56-73`,
  `present_at_origin: false`). The page renders this as a distinct
  UNKNOWN panel carrying the origin's recorded reason and authority
  reference — not an error, and never substituted with synthetic metrics
  (`+page.svelte:161-172`).
- Navigation wired: `presence/src/lib/components/Sidebar.svelte`
  ("Operate" section, `{ href: '/telemetry', label: 'Telemetry' }`).

### 2.2 Performance consumer (AL4-WP-5 surface)

- `presence/src/routes/performance/+page.svelte` (REWRITTEN) — the page
  previously consumed the dead `/api/mesh/performance/dashboard` endpoint
  (never served; the page could only ever render UNKNOWN). It now consumes
  the runtime-evidence endpoint `/api/performance/summary`
  (`sutarti/web/performance.py:218-232`, mounted
  `sutarti/web/api.py:448-452`, READ-governed) via `fetchSurfaceState`
  (`+page.svelte:24-29`).
- Renders: uptime, executions started/active + status breakdown,
  observability timing (first/last event, trailing hour, rate with its
  recorded derivation string), trace-corpus inventory (including its
  truthfully-absent branch), registry convergence freshness, and the
  **unavailable-metric register rendered as a visible table**
  (`+page.svelte:169-197`) so metrics without real producers are declared,
  not hidden (`sutarti/web/performance.py:191-215`).
- `presence/src/lib/performance/adapter.ts` — added the evidence payload
  model: `PerformanceEvidence:90` and the execution/timing/corpus/
  unavailable interfaces; truth helpers `renderEvidenceValue` (103),
  `formatEvidenceUptime` (111).
- **Dead write-capability removed:** `PerformanceAdapter.recordMetric` and
  `PerformanceAdapter.clearMetrics` (previously
  `adapter.ts:102-112` and `122-130`) targeted
  `/api/mesh/performance/metrics` POST/DELETE — an endpoint that does not
  exist on the operator origin and had **zero callers** (verified by
  project search). Removing them eliminates a dead write path from the
  presentation estate; no live capability was touched. The read methods
  used by `performance/[node]` are unchanged.

---

## 3. Truthfulness Compliance

| DA-P1 requirement | Evidence |
|---|---|
| Unknown over invention | 404 → `SurfaceUnknown` on both pages; unknown-valued fields render the literal "Unknown" |
| No fabricated producers | Both consumers derive solely from `/api/telemetry/summary` and `/api/performance/summary`; engine telemetry and the unavailable register are declared, not simulated |
| Traceable values | Every rendered field maps to a named payload field of `telemetry.py:76-99` / `performance.py:218-232` |
| No authority expansion | GET-only consumption of already-READ-governed routes; no CSRF surface; no WS-3 change |

---

## 4. Validation

| Check | Result |
|---|---|
| `npm run build` (presence, SvelteKit adapter-static) | PASS — site written to `chorais/web/static`; committed bundle regenerated (`_app` hash set updated, telemetry node emitted) |
| Editor diagnostics on all four touched files | PASS — no errors or warnings |
| Dead-method caller verification | PASS — zero references to `recordMetric`/`clearMetrics` before removal |
| Endpoint existence + governance | PASS — both endpoints GET-mounted with `require_permission(Permission.READ)` (`api.py:417-421`, `448-452`) |

---

## 5. Capability Ledger Entry (Stream C)

| Field | Value |
|---|---|
| Capability Before | Telemetry and performance AL4 API surfaces existed with no SPA consumer; performance page permanently rendered UNKNOWN against a dead endpoint |
| Capability After | Two operator-facing consumers render runtime-derived evidence truthfully; dead write path removed |
| Net Change | **IMPROVED** |

---

## 6. Provenance

- Commission: `AD-AL3-SCCD-01` / `AL3-WP-3-COMMISSION-01` §6 Stream C
- Runtime sources: `sutarti/web/telemetry.py`, `sutarti/web/performance.py`, `sutarti/web/api.py`
- Presentation estate: `presence/src/lib/telemetry/adapter.ts`, `presence/src/routes/telemetry/+page.svelte`, `presence/src/routes/performance/+page.svelte`, `presence/src/lib/performance/adapter.ts`, `presence/src/lib/components/Sidebar.svelte`
- Built bundle: `chorais/web/static/_app` (regenerated by `npm run build`)
