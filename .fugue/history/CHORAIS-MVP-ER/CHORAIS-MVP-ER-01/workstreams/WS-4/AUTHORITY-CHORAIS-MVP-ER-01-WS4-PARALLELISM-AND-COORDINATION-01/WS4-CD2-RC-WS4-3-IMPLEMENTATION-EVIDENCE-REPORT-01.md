# WS4-CD2 — RC-WS4-3 Implementation and Evidence Report

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Binding instrument:** Addendum WS4-C (RC-WS4-3: Partial and Freeze Timeout Runtime Consumption), executed with Addendum WS4-D ordering controls
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Concern:** RC-WS4-3 (partial/freeze timeout consumption) — pre-closure corrective gate
**Status:** CORRECTIVE EXECUTED — RESOLVED, CLOSURE RECOMMENDED (final closure reserved to the Authority)

---

## 1. What was implemented

Permitted surfaces only: `chorais/runtime/parallel_coordinator.py`, `chorais/runtime/runtime_loop.py` (ledger chains §7.2/§7.3). `scena/ast.py` untouched; D3 §7 semantics consumed, not changed; no grammar/parser/AST/EffectiveIR modification.

1. **`partial` mode** (coordinator join loop, partial branch + loop flush-locus outcome carriage): scope deadline expiry → coordinator completes with the successful subset aggregated per the applicable strategy; distinguishable partial-completion outcome (`timeout_partial` decision metadata; `runtime.join.timeout_partial` warning riding in canonical_errors while the stage remains SUCCESS — per D3 §7 the warning is attribution, not stage failure); unfinished participants excluded from aggregation and attributable via bounded-drain evidence; **no late result may alter the completed join** (statuses stay undecided for post-join completers; aggregation snapshots decided participants only).
2. **`freeze` mode** (coordinator join loop, freeze branch): scope deadline expiry → stop waiting; explicit stage failure attributed to the authored timeout (`runtime.join.timeout_freeze` at canonical-errors position 0); unfinished participants excluded and drained post-join; **no late result may convert the failure into success**; no forced subprocess termination (deferred cancellation with bounded drain per D3 §4).
3. **Host-limit precedence** (Addendum WS4-C §3): `resolve_join_deadlines` clamps authored deadlines to the host ceiling for all three modes — the effective deadline never exceeds the host limit; authoring may tighten, never relax.
4. **Loud validation**: invalid timeout modes refused before dispatch (`runtime.join.invalid_timeout_mode`). This surfaced and fixed four latent crash sites: the flush-locus `StrategyError` handlers used the non-existent `exc.message` attribute (the message lives in `ValueError.args`), so any strategy/timeout error at the loop flush locus would have crashed with `AttributeError` instead of failing loudly. All four corrected to `message=str(exc)`.
5. **Drain-evidence integrity** (found by T3-04): the coordinator drain pass no longer skips stragglers whose future completed between the join decision and the drain pass — previously such participants lost their drain record and post-join attribution entirely (a D3 §7 evidence gap). Undecided/timeout stragglers now always receive post-join attribution; statuses stay undecided, so late results remain excluded from aggregation.

## 2. T3 acceptance family (Addendum WS4-C §5)

`tests/unit/test_ws4_timeout_modes_t3.py` — **17 passed** (T3-14 split a/b/c):

| ID | Scenario | Outcome |
|---|---|---|
| T3-01 | `continue`, participant exceeds deadline | Participant-level timeout preserved |
| T3-02 | `partial`, all complete before deadline | Normal successful completion (plain decision, no warning) |
| T3-03 | `partial`, some complete | Only eligible completed results aggregated |
| T3-04 | `partial`, none complete | Explicit attributable partial/empty outcome; **both** stragglers carry drain evidence (found the drain-evidence defect) |
| T3-05 | `freeze`, all complete before deadline | Normal successful completion |
| T3-06 | `freeze`, deadline expires | Explicit `runtime.join.timeout_freeze` failure |
| T3-07 | `freeze`, late participant completes | Late result cannot change the failure |
| T3-08 | `partial`, late participant completes | Late result excluded from aggregation, attributable in drain evidence |
| T3-09 | Authored timeout exceeds host limit | Host ceiling enforced (Level-S stage policy) |
| T3-10 | Invalid timeout mode | Explicit failure before dispatch |
| T3-11 | Concurrent governance refusal | Refused subprocess never starts |
| T3-12 | Repeated execution | Stable join decision and aggregation |
| T3-13 | Level-I parallel scope | Correct timeout behaviour |
| T3-14a/b/c | Level-S coordination scope (partial / freeze / all-complete) | Correct timeout behaviour per mode |
| T3-15 | Canonical Chord execution (child process, real probe wheel) | Full source-to-runtime evidence |
| T3-16 | Existing ALL/ANY/NAMED/QUORUM tests | No regression (satisfied by the combined 130-test run) |

## 3. Determinism and replay (Addendum WS4-C §6)

Evidence records authored timeout, effective deadline, timeout mode, participant completion states, join decision, selected results, excluded participants, bounded-drain outcomes and stable authored-order aggregation. Wall-clock timestamps vary; the semantic decision is reproducible — canonical evidence fingerprints strip timing but keep strategy/decision/statuses/merge_order/drain outcomes (T3-12).

## 4. Acceptance gate (Addendum WS4-C §8) — WS4-C-ACCEPTANCE

- All three modes have operational runtime consumers: ✓. No mode is merely admitted and ignored: ✓.
- Behaviour matches the accepted D3 contract: ✓ (contract rows consumed verbatim; no semantic change).
- Host execution limits remain binding: ✓ (T3-09). Governance authoritative: ✓ (T3-11). Late results cannot alter completed joins: ✓ (T3-07/08).
- Replay/provenance intact: ✓ (T3-12/15; D9 join-level evidence unchanged in kind).
- Canonical Chord execution demonstrates the behaviour: ✓ (T3-15 child process).
- No parser or language modification: ✓. Relevant regression tests pass: ✓ (CD3/CD5).

## 5. Recommendation

**RC-WS4-3: RESOLVED, CLOSURE RECOMMENDED.** The Executor does not close the concern; final closure remains reserved to the Authority.
