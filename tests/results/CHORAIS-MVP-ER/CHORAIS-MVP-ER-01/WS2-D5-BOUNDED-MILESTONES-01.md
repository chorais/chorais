# WS2-D5 — Proposed Bounded WS-2 Implementation Milestones (DESIGN ONLY — NOT RELEASED)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Status:** draft proposal for Authority review. Nothing below is authorised, scheduled or resourced. These milestones exist to show that a bounded, separately acceptable WS-2 slice is feasible without protected-surface damage.

## 1. Slice decomposition (smallest coherent units, independently acceptable)

### W2-M1 — Cognition preservation on the managed path (INC-1 + INC-2)

**Objective:** declared cognition/config on persona and cluster references reaches managed-path execution; the scena cluster stage is either executable against declared members or fails with an explicit unsupported-stage error.

| Item | Content |
|---|---|
| Changes | `cluster_executor.py` `_route_personas` (carry declared cognition fields, additive); `assembly_executor.py` `_build_persona_ir`/`_build_cluster_ir` (carry declared cognition); `scena_executor.py:776-796` (resolve target declarations or fail explicit) |
| Mechanism | Carry-over only — no new engine, resolver or scheduler; reuses existing registry payloads and declaration sources |
| Candidate acceptance | Golden: declared cognition observed in persona/cluster execution metadata for registry-route, assembly-route and scena-stage routes. Dark: collision/override semantics (config-overrides-cognition preserved per `merge_cognition_and_config`); unresolvable target fails typed and documented. Integration: managed-path scena with persona + cluster stages end-to-end; no WS-7 regression on existing populations |
| Blast radius (estimated) | 3 files + tests; no certified-surface change if metadata carriage is additive; x140 surface unchanged (no API signature change) |
| Rollback | Single-commit revert; additive metadata keys dropped |

### W2-M2 — Bounded parallel fan-out with deterministic merge (INC-4)

**Objective:** managed-path cluster fan-out executes through the accepted WS-4 `ParallelCoordinator` with a deterministic sorted-order post-join merge and recorded timeout/cancellation semantics.

| Item | Content |
|---|---|
| Changes | `cluster_executor.py` fan-out loop → `ParallelCoordinator().join(...)` (already imported and accepted machinery; no new coordinator) |
| Determinism | Post-join merge iterates sorted persona keys (identical to current output ordering); replay evidence unchanged |
| Candidate acceptance | Golden: same outputs as sequential baseline on fixed fixtures (byte-equal arbitration metadata). Dark: participant timeout → `runtime.join.participant_timeout` typed failure; deadline partial classification. Integration: recorded replay with zero reinvocation preserved |
| Blast radius (estimated) | 1 file + tests; behaviour-preserving ordering; no surface change |
| Rollback | Single-commit revert |

### W2-M3 — Strategy/weight evidence in arbitration metadata (INC-3)

**Objective:** declared strategy/weights recorded honestly in arbitration metadata; no new selection machinery; first_non_empty default unchanged.

| Item | Content |
|---|---|
| Changes | `cluster_executor.py` `_arbitrate` metadata: additive keys for declared strategy/weights when present |
| Candidate acceptance | Golden: metadata records declared values when authored. Dark: absent declaration → unchanged metadata shape. Integration: WS6-C distinction preserved (arbitration ≠ consensus) |
| Blast radius (estimated) | 1 file, additive metadata only |
| Rollback | Drop additive keys |

### W2-M4 — Integration and residual reconciliation

**Objective:** end-to-end managed-path journeys; retire the scena cluster-route test mask (x1111 fake executor) with a real-routing integration test; WS7-M regression.

| Item | Content |
|---|---|
| Candidate acceptance | Full-unit regression under the established discipline; every failure/skip attributed; no test weakened to obtain passing results (RC-WS3C-3 posture) |
| Explicitly out of scope | The post-WS-3 triage commission (separate); only populations touched by W2-M1..M3 are re-verified here |

**INC-5 (cluster communication) is deliberately absent from the milestone list** — deferred to CLE AR-02/AR-03; no activation without separate Authority design work.

## 2. Cross-cutting requirements for any W2-M release

1. Separate implementation commission per milestone or for the bounded set (Authority decides); Commission-02 §4 rule honoured: no blanket Phase-0-style completion requirement without evidenced dependency.
2. Sequencing preference: after WS-LE preservation/closure gates (Authority sequencing).
3. Protected-surface reconciliation before merge: x140 freeze list, XM8 members, M7 pins untouched; if any carriage touches a pinned surface, stop for re-freeze authority.
4. Every milestone returns its own evidence report with GREEN/AMBER/RED and attributed failure accounting.

## 3. Estimated blast radius summary

| Milestone | Files (est.) | New modules | Certified-surface risk |
|---|---|---|---|
| W2-M1 | ~3 source + tests | 0 | Low (additive metadata) |
| W2-M2 | 1 source + tests | 0 | Low (behaviour-preserving) |
| W2-M3 | 1 source + tests | 0 | Low (additive metadata) |
| W2-M4 | tests only | 0 | None |

No second evaluator, resolver or scheduler is introduced at any point; no new runtime module is created.

— WS2-D5 END —
