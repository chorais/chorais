# W2-M3-D2 — Implementation Diff and Strategy/Weight Metadata Carriage Trace

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded at HEAD `110d67bc`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `110d67bc`
**Status:** implementation complete in the working tree at time of writing; committed in D7.

---

## 1. Diff inventory (verified: `git diff --stat` = **3 files changed, 107 insertions(+), 0 deletions(−)**)

| File | Change |
|---|---|
| `chorais/runtime/scena_executor.py` | +15: `_resolve_stage_cluster` carries declared top-level `weights`/`strategy` into `ClusterIR.cognition` via `setdefault` (LP-1) |
| `chorais/runtime/assembly_executor.py` | +11: `_build_cluster_ir` carries declared top-level `weights`/`strategy` into `ClusterIR.cognition` via `setdefault` (LP-2) |
| `chorais/runtime/cluster_executor.py` | +81: module-level `_value_ir_to_plain` renderer; `_declared_metadata_disposition` admission method; `execute` calls admission FIRST (pre-routing, pre-dispatch) and appends `declared_weights` to `arbitration_metadata` ONLY when declared (LP-3/LP-4) |
| `tests/unit/test_ws2_w2m3_metadata.py` | NEW, 24 tests + 6 subtests covering matrix cases G01–G06, D01–D06, C01–C04, I01–I03 |

No new module, scheduler, coordinator, executor, engine, evaluator, resolver, grammar or IR schema. `parallel_coordinator.py` diff: **0 lines** (verified). No public signature change; `ScenaExecutor`/`ClusterExecutor`/`AssemblyExecutor` internal additions only (x140/x141 freeze suites pass — D5 row 4).

## 2. Carriage trace — loss point by loss point (per D1 §map)

### LP-1 `scena_executor._resolve_stage_cluster`
Declared top-level payload keys `weights` and `strategy` are converted through the existing W2-M1 `_plain_value_to_value_ir` converter and carried into `ClusterIR.cognition` by `setdefault` — the **declared cognition block wins collision**, matching the established `persona_ids` carriage precedence exactly (test `test_declared_cognition_wins_collision_over_top_level_key`). Non-convertible values are skipped, never fabricated. `strategy` carriage deliberately precedes execution: the declared value is preserved in the IR (metadata realisation) independently of the executor's typed unsupported-strategy disposition (two independent acts; G01/G04). Absent declaration → no key at all (absence, not an empty mapping — `test_no_declared_metadata_leaves_ir_key_free`).

### LP-2 `assembly_executor._build_cluster_ir`
Identical carriage convention for the assembly cluster route: declared `weights`/`strategy` via `setdefault` after the member-list carriage, before the declared-config block. Registry lookup failure preserves pre-W2-M3 behaviour (no payload → no carriage, no failure — existing populations unaffected). Strategy carriage through assembly is asserted **by construction** (test `test_assembly_build_cluster_ir_carries_declared_weights`): the reconstructed IR carries `strategy` as `StringIR` and weights as `MapIR`; execution/attribution is proven on the equivalent weights-only IR through the real `ClusterExecutor` route, because any declared strategy is correctly typed-rejected at admission by design (D01) — the implementation behaving as commissioned.

### LP-3 `cluster_executor.execute` — admission disposition
`_declared_metadata_disposition(cluster_ir, context)` is called **FIRST, before `_initialize_context`, routing and dispatch**. Two dispositions:
- **Declared `strategy`** (any value, read from cognition-then-config fields, including `ClusterEffectiveIR.fields`): typed `ClusterRoutingError` "unsupported execution strategy '<value>'" — the managed cluster path has NO declared strategy vocabulary; its coordinator join (`"all"`) and `first_non_empty` arbitration are runtime-internal contracts (AC-01 distinction; commission M3-F). Never silently interpreted, never routed into the coordinator, never allowed to alter arbitration. Because rejection precedes dispatch, **zero member/provider effects occur** (Q4-aligned fail-closed; tests assert `hub.backend.calls == []`).
- **Declared `weights` not a `MapIR`**: typed `ClusterRoutingError` "malformed weights … got <TypeName>" (the member-to-weight association contract is the mapping shape). Zero effects on rejection.

### LP-4 `cluster_executor.execute` — attribution
A valid MapIR weights declaration is rendered by the new `_value_ir_to_plain` (pure function of the IR: int stays int, float stays float — `test_g02_member_association_verbatim_exact_numeric_representation`) into a **sorted declared-key dict** and added as `arbitration_metadata["declared_weights"]` **only when declared**; the key is ABSENT (never empty) otherwise (`test_undeclared_metadata_fabricates_nothing`). The projection is computed from the IR after the join — a pure function of the declaration, so **completion order can never change member→weight ownership** (C01/C02/C03). Metadata schema is otherwise byte-identical to the accepted W2-M2 five-key schema (`strategy, selected_persona, attempted_personas, successful_personas, failed_personas`); no votes/quorum/consensus/weighted keys exist (D06).

## 3. What was NOT changed

`first_non_empty` arbitration (`_arbitrate` — 0-line diff); coordinator join semantics and `ParallelCoordinator` (0-line diff); WS6-C governed agreement and WS6-D consensus decision authority (0-line diff); WS-7 error taxonomy, journal, accepted-output replay path (0-line diff); canonical Chord authored-identity carriage; persona carriage (`_route_personas`, `_payload_to_persona_config` — 0-line diff this milestone); assembly node/typed-error handling; x140/x141 frozen signatures; XM8/M7/parser pins; reserved-word pin 118; fixtures/manifests/golden corpora; grammar; CLE `CHORD-LANGUAGE-EXTENSIONS` (OPEN / DESIGNED / RATIFIED / NOT STARTED). Weights never influence selection (G06: weighted run vs undeclared run identical except the added `declared_weights` key — byte-equal logs and metadata otherwise).

## 4. D1 amendment note (dated, additive)

D1 §plan sanctioned the shared converters and the admission/attribution additions. One addition beyond the D1 planned helper set proved necessary and is hereby recorded: **`_value_ir_to_plain`** (module-level, `cluster_executor.py`) — the declared weights are stored as `ValueIR` in the IR but must be attributed in `arbitration_metadata` in their plain declared form (exact numeric representation preserved). Without it, attribution would require either fabricating a second representation or leaking IR nodes into metadata. This is the only sanctioned addition; no D1 loss-point scope changed.

— W2-M3-D2 END —
