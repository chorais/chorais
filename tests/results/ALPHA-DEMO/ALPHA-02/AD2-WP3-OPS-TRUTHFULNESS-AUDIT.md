# AD2-WP3-OPS — AP-1 Truthfulness Audit Report

**Tranche:** ALPHA-DEMO:2 — Implementation and Demonstration Integration
**Work Package:** AD2-WP3.3 (AP-1 Truthfulness Audit)
**Date:** 2026-11-23
**Governing rule:** AP-1 Truthful Demonstration — no capability represented as implemented unless implemented; no simulated capability described as operational; no mock portrayed as production.
**Evidence basis:** WP3.3 pre-implementation verification (session log §9.6), implementation record (§9.7), live certification (§9.8: `AD2-WP35-OPS-CERTIFICATION.log`, 14/14 PASS).

## Demonstration Path Definition

The demonstration route set (single origin = the sutarti runtime process):

| Surface | Route | Source |
|---------|-------|--------|
| End User (Congregation) | `/congregation` → `POST /api/execute` | real `SutartiRuntime.execute()` |
| Operator | `/operator` → `WS /ws/live` + `GET /api/live/{channel}` + `GET /api/runtime/summary` | real execution events + real health |
| Dashboard | `/runtime` → live channels + real summary/artifacts endpoints | real events + real trace dir |

## Per-Surface Dispositions

### 1. Web-app fixture routes — `chorais/chorais/web/routes/runtime.py`

**Surfaces:** `/api/runtime/summary`, `/api/runtime/story`, `/api/runtime/artifacts`, `/api/runtime/operator` (hardcoded 0.95 confidences, canned narrative, `envelope_hash="abc123def456"`).

**Disposition: EXCLUDED from demonstration paths.**

Rationale: the demonstration serves all operator surfaces from the sutarti origin, which has real execution state to report. The web-app process has no executions to report; its fixtures are left in place (AP-6 — no deletion of completed ECOS implementation work) and are not reachable from any demonstration route. No demonstration claim references these endpoints.

### 2. `/api/presence/health` — `sutarti/web/api.py`

**Risk (§9.6 finding 2):** `avg_response_time_ms: 5.0` hardcoded with no measurement source; healthy count derived by counting only the local node.

**Disposition: REPLACED.** Healthy/unhealthy now derived from real peer health status; the unmeasurable fabricated latency metric removed. Frontend interface types updated (`presence/src/lib/api/presence.ts`). Verified by `tests/unit/test_alpha_demo_02_operator_live.py` (presence health truthfulness tests).

### 3. `/api/presence/observability` — `sutarti/web/api.py`

**Risk (§9.6 finding 3):** `events_per_second: 10.0`, `error_rate: 0.0`, `average_latency_ms: 5.0` hardcoded constants; `total_events` real.

**Disposition: REPLACED.** Real `total_events` retained; fabricated rate/latency/error constants removed (no measurement source). Frontend types updated. Verified by the same suite.

### 4. `/ai/artifacts`

**Disposition: NOT PRESENT.** No such surface exists in the codebase (verification confirmed); nothing to disposition. Recorded to close the audit item as commissioned.

### 5. `chorais sutarti start` startup banner — `sutarti/cli/main.py`

**Risk:** banner printed before `runtime.startup()` with placeholder status.

**Disposition: REPLACED.** `_print_startup_banner` now prints after `runtime.startup()` with the real returned status.

### 6. Sutarti runtime surfaces — `/api/observe`, `/api/presence`, `/api/presence/cluster`

**Disposition: RETAINED (verified real).** All three read real runtime state (`runtime.observability_log`, runtime presence state, mesh membership state). §9.6 verification findings 1.

### 7. Presence performance/stability/chaos pages (hardcoded metrics)

**Disposition: EXCLUDED from demonstration paths.** The demonstration route set is Congregation + Operator + Dashboard. Pages carrying hardcoded performance/stability metrics are outside this set and are not presented during demonstration; left in place per AP-6.

### 8. Replay-validator `is_valid=True` (developer polish item)

**Disposition: CORRECTED under Priority 4 (executed 2026-11-23).** `validate_replay` now performs a real replay assertion whenever an expected digest is supplied (validity = computed digest equals expected digest; mismatch reported, never silently accepted), and `chord test` wires the recorded golden payload's digest as the expected digest, so the replay stage carries a genuine recorded-payload assertion. Runs without an expected digest report honestly that no assertion was performed. No claim of replay-validation success is made where no assertion ran.

### 9. Legacy `OllamaClient` error-as-answer — `chorais/cognition/provider/ollama.py`

**Disposition: ALREADY DISPOSITIONED (§9.1).** The certified demonstration path does not use this legacy client (production transport `chorais/providers/ollama_runtime_transport.py`, Batch N N1 ratified). Untouched per AP-6; excluded from demonstration claims; contract codified by `tests/verification/test_providers_dark.py`.

## Live-Path Confirmation (§9.8 evidence)

The WP3.5 live certification (14/14 PASS) exercised the full demonstration path against the real DP-7 provider (`gemma4:12b @ http://192.168.68.86:11434`) and confirmed:

- completion event content matches the real result dict (not a fixture);
- trace artefact is a real persisted execution trace;
- failure event from unknown provider rendered truthfully (never error-as-output);
- empty channel serves 204 (nothing invented);
- SPA surfaces render only what arrives from the real channels.

## AC-P33 Compliance Summary

| Criterion | Status |
|-----------|--------|
| AC-P33-1 — every AP-1 risk receives a disposition | SATISFIED (items 1–9 above) |
| AC-P33-2 — no fabricated governance evidence on demonstrated path | CONFIRMED — governance outcomes render only when the real run carried them (`{}` on plain provider path surfaced as absent per D-M5.3-4) |
| AC-P33-3 — no fabricated confidence metrics on demonstrated path | CONFIRMED — persona-reported confidence renders only from the real output container (§9.9), never invented |
| AC-P33-4 — no fabricated runtime telemetry on demonstrated path | CONFIRMED — fabricated health/observability constants removed (items 2–3); events originate from real observability callbacks |
| AC-P33-5 — traceable truthfulness report produced | SATISFIED (this document) |

## Residual Truthful-But-Limited Surfaces (documented, not fabricated)

- `chorais/web/app.py` live router: mounted and truthful, but truthful-and-idle in that process (no publishers). Not part of the demonstration path (operator origin is sutarti).
- WS `/ws/live` on sutarti runs with `session=None` (RBAC check skipped) — documented demonstration posture, not a production security claim.

**Audit result: the demonstrated path is AP-1 compliant. No fabricated governance evidence, confidence metric, or runtime telemetry is reachable from any demonstration route.**
