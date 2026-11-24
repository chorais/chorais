# AL4-WP-5 Acceptance Record — Performance Evidence Surface

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **WP:** AL4-WP-5
**Acceptance Authority:** Delegated under FM-M7 (AL4-WP-5-COMMISSION-01 §8)
**Status:** ALL CRITERIA PASS — HOUSEKEEPING DISPOSITIONED — NO VARIANCE

---

## Part A — Performance Criteria

| Criterion | Result | Evidence |
|---|---|---|
| AL4-PERF-AC-1 — All displayed metrics derive from runtime evidence | **PASS** | `TestMetricsDeriveFromEvidence` (4 tests): durations/counts recomputed independently; real `execute()` path recorded; event figures recomputed from log |
| AL4-PERF-AC-2 — No simulator metrics present | **PASS** | `TestNoSimulatorOrMockedData`: import scan (no simulator/mock/faker imports); structural payload-key scan |
| AL4-PERF-AC-3 — No mocked data presented | **PASS** | same class; unobserved metrics render `unknown`, never zero-as-fact (`TestUnknownFallbacks`) |
| AL4-PERF-AC-4 — Unknown remains available | **PASS** | fresh runtime, running-only executions, unparsable timestamps, absent corpus — all degrade to unknown |
| AL4-PERF-AC-5 — Every metric traceable | **PASS** | `TestTraceability` (4 tests): derivation statements present; trace-corpus figures recomputed from real files; corrupt artefact surfaced; convergence freshness from registry `last_sync` |
| AL4-PERF-AC-6 — Route READ-governed | **PASS** | `ROUTE_PERMISSIONS[("GET","/api/performance/summary")] == Permission.READ`; 401 unauthenticated; 200 authenticated; policy published; no POST/DELETE in module; caller-submitted metrics rejected (403/405) |
| AL4-PERF-AC-7 — WS-1, WS-3, P6, DPI and AL4 invariants continue to pass | **PASS** | 136-test inherited run green (`AL4-WP5-inherited-invariants-output.txt`) — no baseline supersession required |
| AL4-PERF-AC-8 — Claims do not exceed evidence | **PASS** | `TestClaimsDoNotExceedEvidence`: unavailable register declares latency/throughput/utilisation/benchmarks with reasons; rejected rich-fabric metric keys appear nowhere in payload; rate not claimed without uptime evidence |

## Part B — Housekeeping Dispositions

| Item | Disposition | Detail |
|---|---|---|
| HK-1 distributed routing residual | **ARCHIVED** (executed) | `chorais/runtime/distributed_routing_endpoints.py` → `archive/DEMO-ALIGNMENT/chorais/runtime/` (git-tracked rename, provenance preserved). Verified: zero live/test importers; unimportable (imports live-absent `distributed_planner`/`distributed_scheduler`); recorded R-8 defect now dispositioned. No recovery authorised — none taken. |
| HK-2 dormant stability surfaces | **RETAINED · ROUTED TO FUTURE RECOVERY** | 6 pages under `presence/src/routes/stability/` render truthful-unknown (`fetchSurfaceState` 404 discipline); they advertise nothing and fabricate nothing. Their archived-shape adapter concepts are already in `archive/DEMO-ALIGNMENT/presence/src/lib/stability/`. Stability-envelope recovery (archived P7 concept, R-6 redesign disposition) requires a future commission with ratified topology-authority alignment. No synthetic backend authorised — none introduced. |
| HK-3 residual inventory | **PRODUCED** | See `AL4-HOUSEKEEPING.md` §3 |

## Suite Totals

- Primary suite: **27 passed** (`AL4-WP5-test-output.txt`)
- Inherited invariants: **136 passed** (`AL4-WP5-inherited-invariants-output.txt`)

## Variances

None open. Three development-time test corrections recorded in
AL4-WP5-EVIDENCE.md §2.3 (all resolved before acceptance).

## Exception Triggers

None fired:

- no new capability beyond commissioned scope;
- no truthfulness conflict (unknown preferred throughout);
- no governance boundary exceeded (GET-only, READ-governed);
- no write capability introduced;
- housekeeping introduced no capability and modified no deferred estate.

## FM-M7 Completion Delegation

```
AL4-PERF-AC-1 .. AL4-PERF-AC-8 : ALL PASS
Housekeeping dispositions ...... : COMPLETE (HK-1 executed, HK-2 routed, HK-3 produced)
Exception triggers ............. : NONE FIRED
∴ AL4-WP-5 = COMPLETE (delegated, AL4-WP-5-COMMISSION-01 §8)
```
