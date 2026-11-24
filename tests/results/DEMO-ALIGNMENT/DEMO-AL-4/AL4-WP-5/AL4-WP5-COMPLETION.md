# AL4-WP-5 Completion Record — Performance Evidence Surface

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:4 · **WP:** AL4-WP-5
**Authority Basis:** AL4-WP-5-COMMISSION-01 · AD-P7-WP7-REVIEW-01 R-5 · FM-M7
**Status:** COMPLETE (FM-M7 delegated completion, COMMISSION-01 §8)

---

## 1. Execution Summary

The evidence-based performance surface is established. The operator origin
now serves `GET /api/performance/summary` — every figure an observed value
or a labelled derivation over runtime evidence (execution durations from
recorded `started_at`/`completed_at`, observability event timing, trace
corpus inventory, registry sync freshness), with every producer-less metric
declared in an `unavailable` register rather than invented.

Delivered:

- `sutarti/web/performance.py` (NEW): stateless evidence derivation; no
  simulator/mock/caller-submitted inputs; unknown preferred throughout.
- `GET /api/performance/summary` wired READ-governed and published in
  `ROUTE_PERMISSIONS` / `/api/security/policy`; GET-only.
- New AC-named suite (27 tests).
- Housekeeping: HK-1 residual archived (verified dead code, git-tracked
  rename); HK-2 dormant stability pages dispositioned (retain + route to
  future recovery); HK-3 residual inventory produced.

Explicitly not done (per commission): no synthetic metric source, no
simulator consultation, no POST surface, no archived contract adoption (the
dormant performance pages' rich-fabric contract recorded as design input
only), no SPA page construction (successor presentation decision recorded).

## 2. Acceptance Outcome

```
AL4-PERF-AC-1  PASS
AL4-PERF-AC-2  PASS
AL4-PERF-AC-3  PASS
AL4-PERF-AC-4  PASS
AL4-PERF-AC-5  PASS
AL4-PERF-AC-6  PASS
AL4-PERF-AC-7  PASS
AL4-PERF-AC-8  PASS
Housekeeping (HK-1..HK-3) ... DISPOSITIONED
Exception triggers .......... NONE FIRED
```

Under AL4-WP-5-COMMISSION-01 §8 the executor records:

```
AL4-WP-5 STATUS = COMPLETE
```

## 3. Verification Outcome

- Primary suite: 27 passed (`AL4-WP5-test-output.txt`)
- Inherited invariants (WS-3, WP-1, DPI, P6, WP-4, WP-5): 136 passed
  (`AL4-WP5-inherited-invariants-output.txt`) — no baseline supersession
  required; the new route is purely additive.

## 4. Disposition State After AL4-WP-5

| Capability | State |
|---|---|
| Governance & Provenance (D7 / DPI-WP-1) | COMPLETE |
| Telemetry & Monitoring (AL4-WP-1) | COMPLETE |
| Fabric / Mesh Topology (AL4-WP-4) | COMPLETE |
| Performance evidence (AL4-WP-5) | **COMPLETE — first evidence-based performance surface** |
| Chaos | DEFERRED (labelled simulation preconditions) |
| Stress | DEFERRED (real-load preconditions) |
| Distributed execution estate (D1) | RETIRED / ARCHIVED |
| HK-1 routing residual | ARCHIVED |

## 5. Programme Position

```
DEMO-AL:1   CLOSED
DEMO-AL:2   CLOSED
DPI-WP-1    CLOSED
DEMO-AL:4   OPEN
  AL4-WP-1  COMPLETE (committed)
  AL4-WP-2  COMPLETE (committed 0f4a2761)
  AL4-WP-4  COMPLETE (estate uncommitted)
  AL4-WP-5  COMPLETE (estate uncommitted)
DEMO-AL:3   NOT OPENED
DEMO-AL:5   NOT OPENED
```

## 6. Successor Direction

Per the ratified recovery sequence, the remaining DEMO-AL:4 recovery
candidates are:

1. **Chaos recovery** — carefully-labelled simulation; visible distinction
   between simulated events, observed events, measured outcomes (R-6).
2. **Stress recovery** — real-load execution paths preferred (R-7).

Both require dedicated commissions under binding preconditions. Non-recovery
candidates recorded for Authority selection: truthful SPA performance view
(AL4-WP5-DESIGN.md §5), node-detail producer decision, SPA narrative
hygiene (updateTopology helper). Alternatively the tranche may proceed to a
DEMO-AL:4 completion bundle.

## 7. Commit Note

AL4-WP-5 estate (module, wiring, tests, HK-1 archive move, deliverables,
session-log §11) is uncommitted, alongside the AL4-WP-4 estate. Proposed
commit split:

1. `AL4-WP-4 runtime-derived fabric surface` (still uncommitted)
2. `AL4-WP-5 performance evidence surface + housekeeping`
