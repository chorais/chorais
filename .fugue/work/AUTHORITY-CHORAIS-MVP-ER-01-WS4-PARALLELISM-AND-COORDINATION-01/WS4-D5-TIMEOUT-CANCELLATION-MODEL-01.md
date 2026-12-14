# WS4-D5-TIMEOUT-CANCELLATION-MODEL-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D5; Commission §6)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§14 zero language change)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D3-JOIN-SEMANTICS-CONTRACT-01 (§4, §7), `tests/unit/test_ws4_stage_executor_parallel.py` (timeout unit family), `tests/unit/test_ws4_probe_conformance.py` (P4-07), `tests/unit/test_ws4_runtime_loop_parallel.py` (Level-S deadlines).
**Status:** COMPLETE — smallest coherent model realised and recommended for Authority confirmation (D3 AI-2).

---

## 1. Purpose

Commission §6 directs the Executor to investigate execution timeout, stage timeout, cancellation and deferred cancellation, and to **recommend the smallest coherent model**. D5 records what was investigated, what was realised, and the recommendation. No distributed scheduler is authorised or proposed.

## 2. Investigation outcomes

| Commission §6 concept | Authored surface | Realised? | Evidence |
|---|---|---|---|
| **Execution timeout** (an invocation terminates independently) | `timeout <dur> continue` — participant-level deadline (each participant bounded from its dispatch) | **YES** — per-participant deadline | P4-07 (child-process): `timeout 500ms continue` over a 1.5 s participant — deadline enforced, participant recorded `timeout`, stage fails explicitly, unfinished work drains; unit: `test_timeout_continue_defaults_and_host_clamp_causes_participant_timeout` |
| **Stage timeout** (a stage terminates while constituent work continues) | `timeout <dur> partial` (scope deadline; successful subset aggregated) and `timeout <dur> freeze` (scope deadline; stage fails loudly) | **PARTIALLY** — admitted, not yet consumed | `partial`/`freeze` parse, survive EffectiveIR and are admitted at Locus B (L-ADMIT); runtime consumption is CONTRACT-REALISED (D3 §7) and **not yet demonstrated end-to-end** — recorded honestly as the remaining D5 gap |
| **Cancellation** (unused work stopped) | No cancellation keyword exists in the grammar | **NO hard cancellation** | Forced termination would require supervision inside excluded provider surfaces (`tool_invoker.py`, `provider_adapter.py` — WS-1 excluded). Standing limitation; hard cancellation requires a future Authority act |
| **Deferred cancellation** (unfinished work continues but is excluded from aggregation) | Emergent behaviour of early-completing strategies + drain | **YES** | Deferred cancellation with bounded drain (D3 §4): join decides at the strategy completion point; remaining participants are excluded from aggregation immediately and drained to record their natural outcomes as post-join evidence (`abandoned`); drain records (`drain`, `cancelled_keys`, participant `post_join` flags) present in join evidence (P4-04/P4-06/P4-07) |

## 3. The recommended smallest coherent model

1. **One authored deadline clause, three modes** (`continue | partial | freeze`) — all already in the grammar; no new syntax.
2. **`continue` = participant deadline** (realised, P4-07). The authored duration is **min-ed with the host `execution_limits.timeout_ms`**; authoring can never loosen the host limit (unit-verified via host-clamp test).
3. **`partial`/`freeze` = scope deadlines** (contract defined, D3 §7; consumption pending — first candidate for a narrow follow-on validation act).
4. **No cancellation primitive.** Early-completing strategies and timeouts apply **deferred cancellation with bounded drain**: excluded work continues to natural completion, is never aggregated, never decision-bearing, and is fully recorded as post-join evidence — which is exactly what P4-04/P4-05/P4-06 require to be *proven*.
5. **No distributed scheduler, no second timeout pathway.** Deadlines resolve in the single canonical coordinator (`parallel_coordinator.py` + `resolve_join_deadlines` in the loop); invalid modes fail loud **before dispatch** (`test_invalid_timeout_mode_fails_loud_before_dispatch`).

## 4. Why this is the smallest coherent model

- Every element is either existing authored language (timeout clause + modes) or emergent coordinator behaviour (drain); zero grammar/AST/EffectiveIR change (Determination §14).
- It covers all four Commission §6 concepts with explicit semantics or explicit, recorded limitations — nothing silently absent.
- Alternative models considered and rejected: forcibly terminating participant subprocesses (requires excluded-surface modification — prohibited); silent abandonment without drain records (violates WS4-I/E evidence requirements — abandoned participants must remain attributable).

## 5. Authority decision inputs

| ID | Decision | Recommendation |
|---|---|---|
| **AI-2** | Adopt deferred cancellation with bounded drain as the WS-4 cancellation model; hard cancellation out of scope | **Adopt** |
| **AI-6** (new) | `partial`/`freeze` runtime consumption remains pending; record as a bounded residual follow-up, not a WS-4 gate failure | **Record as residual** |

---

*Prepared under the WS-4 commission. Evidence cited executed 2026-12-13. No excluded provider surface was touched; no distributed scheduler introduced.*

---

## Dated addendum (2026-12-13): corrective phase — partial and freeze consumption realised (RC-WS4-3)

The admitted-without-consumption inconsistency identified in this model (AI-6 / RC-WS4-3) is **resolved**. Corrections executed under Addendum WS4-C within the permitted surfaces (`parallel_coordinator.py`, `runtime_loop.py`, `stage_executor.py`); `scena/ast.py` untouched; D3 semantics unchanged.

- **`continue`** — unchanged and re-verified (T3-01, T3-16).
- **`partial`** — scope deadline expires → coordinator completes with the successful subset aggregated per strategy; distinguishable partial outcome (`timeout_partial` metadata; `runtime.join.timeout_partial` warning rides in canonical_errors while the stage remains SUCCESS, per D3 §7); unfinished participants excluded from aggregation and attributed via bounded drain; late results cannot alter the completed join (T3-02, T3-03, T3-04, T3-08, T3-14a/c).
- **`freeze`** — scope deadline expires → stop waiting; explicit stage failure attributed to the authored timeout (`runtime.join.timeout_freeze`); unfinished participants drained post-join; late results cannot convert failure to success; no forced subprocess termination (T3-06, T3-07, T3-14b).
- **Host-limit precedence verified for all three modes** (T3-09 + executor host-clamp tests): the effective deadline never exceeds the host ceiling; authoring may tighten only.
- **Invalid mode** refused loudly before dispatch (`runtime.join.invalid_timeout_mode`) — T3-10 — including the fix of four latent `StrategyError`-handler crash sites in the loop flush locus.
- **Determinism/replay** (WS4-C §6): semantic decisions stable across repeated execution (T3-12); wall-clock timestamps excluded from canonical evidence fingerprints.

Full matrix: `WS4-CD3-COMBINED-ACCEPTANCE-TEST-MATRIX-01.md`. Status: RC-WS4-3 recommended RESOLVED (closure reserved to the Authority).
