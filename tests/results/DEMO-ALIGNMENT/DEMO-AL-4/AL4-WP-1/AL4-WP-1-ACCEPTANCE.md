# AL4-WP-1 ACCEPTANCE — Telemetry & Monitoring Recovery

**Work Package:** AL4-WP-1 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §9
**Disposition Model:** FM-M7 delegated completion (§ evaluation recorded
by executor; exception-only escalation)

---

## AL4-T1 — Telemetry data originates from runtime state

**PASS**

Aggregates are computed exclusively from `SutartiRuntime.observability_log`,
`execution_counter`, `active_executions`, `get_health()` and
`startup_time`. The suite independently recomputes every breakdown from
the real event list and requires exact equality
(`TestTelemetryOriginatesFromRuntimeState`, 3 tests).

## AL4-T2 — No fabricated telemetry exists

**PASS**

No inferred totals (no message-text parsing; no `failed_total` /
`completed_total` fields). Only observed event values appear in
breakdowns. The unmounted engine telemetry estate is declared
`present_at_origin: false` / `state: unknown` with reason and authority
citation — never substituted with synthetic metrics
(`TestNoFabricatedTelemetry`, 4 tests).

## AL4-T3 — Live observability signals visible through governed pathways

**PASS**

Authenticated `GET /api/telemetry/summary` reflects real seeded events
over HTTP; the live-feed callback wiring is observable
(`live_feed_subscribers`); the raw `/api/observe` tail remains available
(`TestLiveSignalsThroughGovernedPathways`, 3 tests).

## AL4-T4 — Telemetry routes participate in established authorisation controls

**PASS**

Route classified `Permission.READ` in `ROUTE_PERMISSIONS`, published in
`/api/security/policy` as `read`; unauthenticated requests receive 401;
mutation methods are refused by the authorisation middleware (403) — no
mutation pathway exists (`TestTelemetryAuthorisation`, 3 tests). The
inherited unclassified-route invariant remains green
(`AL4-inherited-invariants-output.txt`).

## AL4-T5 — Unknown remains the fallback state where evidence is absent

**PASS**

Fresh runtime renders `uptime_seconds: unknown`,
`last_event_at: unknown`, empty breakdown maps, and engine telemetry
`state: unknown` (`TestUnknownFallback`).

## AL4-T6 — Recovery demonstrably improves operator visibility

**PASS**

The summary provides type/level/component breakdowns, full-history
totals, execution activity and live-feed wiring posture that the raw
two-event tail cannot provide — demonstrated directly against the same
runtime (`TestOperatorVisibilityImproved`).

---

## Variance Record

None. No acceptance criterion failed; no exception trigger fired.

## Completion

```text
AL4-T1  PASS
AL4-T2  PASS
AL4-T3  PASS
AL4-T4  PASS
AL4-T5  PASS
AL4-T6  PASS

AL4-WP-1 STATUS = COMPLETE (delegated completion, FM-M7)
```

---

**Acceptance Status:** COMPLETE
