# WS4-FREEZE-DIGEST-LEDGER-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** LIVE LEDGER — updated as WS-4 implementation touches XM8-pinned surfaces. Re-freeze execution remains a separate Authority act (no manifest edit by the Executor).

---

## 1. Purpose

Record every XM8-pinned file modified by authorised WS-4 implementation, with digest chains (manifest baseline → WS-4 result), the authorising instrument for each change, and the required preservation action. This ledger is the WS-4 input to any future consolidated re-freeze request. It extends the WS-1 freeze-digest ledger discipline (`WS1-FREEZE-DIGEST-LEDGER.md`).

**Manifest integrity:** `tests/fixtures/mvp/lockdown_manifest.json` has NOT been modified by the Executor. Manifest digest remains `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e` (unchanged from the D2/D3 record).

## 2. Pinned-file digest state (as of 2026-12-13, post L-ADMIT)

| # | File | Manifest digest (baseline) | On-disk digest (2026-12-13) | State | Authorising instrument |
|---|------|---------------------------|------------------------------|-------|------------------------|
| F1 | `chorais/runtime/runtime_classes.py` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | **UNCHANGED** — no WS-4 drift | — |
| F2 | `chorais/runtime/stage_executor.py` | `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` | `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` | **DRIFTED — WS-4** | L-FANOUT-I (Commission Addendum "Runtime Boundaries": execution coordinators / dispatch) |
| F3 | `chorais/runtime/runtime_loop.py` | `ce81f2a15e8cb68b01a39e4bc916c2ec4eecf26aa4e17587260ba6e59c9e3b01` | `cff69e82c6d85dcfb50a0e90f48dcdd5cbda5cc08ac52afd1ab5a9d1e8cd40e3` | **DRIFTED — WS-4** | L-FANOUT-S (Commission Addendum "Runtime Boundaries": scheduling machinery / execution orchestration) |
| F4 | `chorais/scena/ast.py` | `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | **DRIFTED — WS-4** (two authorised chains: L-ADMIT then EBC-1B — see §3-F4) | L-ADMIT (`WS4-LADMIT-IMPLEMENTATION-RECORD-01.md`) + EBC-1B (see §3-F4b) |

Pinned chord-side compiler surfaces (`chord/ir/builder.py`, `chord/ir/effective_builder.py`) are **untouched**: zero grammar, parser, AST or EffectiveIR changes (determination §14).

## 3. Per-file change chains

### F2 — `chorais/runtime/stage_executor.py` (L-FANOUT-I)

- **Baseline (manifest):** `7168be3c…605b87`
- **Result:** `ad3d9aee…b84174`
- **Authorised change:** invocation-level (Level-I) parallel block dispatch — parallel-invocation fan-out through the shared coordinator; memory-op refusal in participants; participant context isolation.
- **Associated tests:** `tests/unit/test_ws4_stage_executor_parallel.py`, `tests/unit/test_stage_executor_x542a.py`, `tests/unit/test_stage_executor_memory_x542a_d2.py`.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F3 — `chorais/runtime/runtime_loop.py` (L-FANOUT-S)

- **Baseline (manifest):** `ce81f2a1…9c9e3b01`
- **Result:** `cff69e82…cd40e3`
- **Authorised change:** authored-explicit deferral of `> parallel` stages (Level-S fan-out posture detection); deadline extraction (`resolve_join_deadlines`); join-locus flush mechanics; termination guards; merge-path logical-time continuity; Level-S stage-counter accounting. Includes the correction of a double-execution regression introduced mid-implementation (posture-block execute vs ceremony execute) — execution now occurs exactly once at the ceremony locus via the `precomputed_result` mechanism.
- **Associated tests:** `tests/unit/test_ws4_runtime_loop_parallel.py` (14 tests), `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_runtime_loop_x546a.py`.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F4 — `chorais/scena/ast.py` (L-ADMIT)

- **Baseline (manifest):** `503ff170…2ffbc5`
- **Result:** `13eea9e0…39f0807`
- **Authorised change:** closed-vocabulary admission of the realised scheduling-qualifier subset at the Locus B materialisation gate (`from_effective_ir`): the WS-1-era blanket `scena.materialisation.unsupported_scheduling_qualifier` refusal is retired for the admitted set (`parallel_mode`, `parallel_actions`, `wait_for`, `aggregate_mode`, `timeout_ms`, `timeout_mode`, `parallel_strategy`, `deterministic`, and `dependency_edges` via the `wait_for` pathway); qualifier keys are carried into stage config only when authored (qualifier-free stages keep their exact prior config shape). `barrier_stages` remains REJECTED-LOUD under the new token `scena.materialisation.unsupported_barrier_qualifier`. Strategy/timeout values pass through unvalidated at materialisation — the runtime remains the single loud validator (`parse_strategy`, `resolve_join_deadlines`).
- **Associated tests:** `tests/unit/test_ws1_semantic_fidelity_x1a.py` (dated WS-4 admission classes), `tests/unit/test_conformance_dispositions_ws1.py` (dated disposition-flip assertions), plus the full WS-4 conformance families.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F4b — `chorais/scena/ast.py` (EBC-1B parallel provider carriage correction; dated addendum, no history rewritten)

- **Chain:** L-ADMIT result `13eea9e0…39f0807` → **current on-disk `e18a93a4…ffa0b331`** (recomputed 2026-12-13, post-conformance).
- **Authorised change:** EBC-1B parallel provider-carriage fix — the Level-I parallel-row materialisation previously dropped the authored `provider_id` on `parallel_invocations` rows, so parallel participants could not bind the probe provider. `from_effective_ir` now preserves `provider_id` on `parallel_invocations` entries (same locus B admission surface as L-ADMIT; no grammar/AST/EffectiveIR change).
- **Evidence:** prior to the fix, Level-I probe compositions failed provider resolution; after it, all 24 `tests/unit/test_ws4_probe_conformance.py` cases execute through the canonical bridge with `plugin_identity: probe@0.1.0` provenance preserved on every participant row.
- **Associated tests:** `tests/unit/test_ws4_probe_conformance.py` (P4-01..P4-12, STG chains), `tests/unit/test_ws4_stage_executor_parallel.py`, full unit suite (§4).
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act), recorded as a separate attributable chain from L-ADMIT.

## 4. Regression baseline

- Full unit suite post L-ADMIT (2026-12-13): **10,082 passed, 12 skipped, zero failures** (216s). Count delta vs the pre-L-ADMIT baseline (10,083) is fully attributed: −9 parametrised REJECTED-LOUD token items (8 qualifier flips + `dependency_edges` flip) + 8 new fidelity/conformance tests − 1 removed superseded loudness test = net −1.
- Full unit suite post conformance-evidence phase (2026-12-13, dated addendum): **10,106 passed, 12 skipped, zero failures** (238s). Delta vs the post-L-ADMIT figure above (10,082) = **+24**, fully attributed to `tests/unit/test_ws4_probe_conformance.py` (8 in-process STG-01..04 strategy-carriage tests + 16 child-process P4-matrix tests). No other test file changed count; no fixture rewritten; no test weakened or removed. See WS4-D8-REGRESSION-ASSESSMENT-01.
- XM8 lockdown: 3 subfailures, all accounted — F2, F3, F4 drift. Manifest digest row green.
- 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition); not affected by WS-4 changes to date.

## 5. Dispositions updated (conformance register)

`chord/conformance/dispositions.py` (unpinned, WS-1-established register) updated under the same authority as F4:

| Construct | WS-1 fate | WS-4 fate |
|---|---|---|
| `stage_ir.parallel_mode` | REJECTED-LOUD | CONSUMED (`execution_parallel` carriage) |
| `stage_ir.parallel_actions` | REJECTED-LOUD | CONSUMED (`parallel_invocations` carriage) |
| `stage_ir.wait_for` | REJECTED-LOUD | CONSUMED (join-locus / NAMED carriage) |
| `stage_ir.aggregate_mode` | REJECTED-LOUD | CONSUMED (aggregate join carriage) |
| `stage_ir.timeout_ms` | REJECTED-LOUD | CONSUMED (pass-through; runtime validates) |
| `stage_ir.timeout_mode` | REJECTED-LOUD | CONSUMED (pass-through; runtime validates) |
| `stage_ir.parallel_strategy` | REJECTED-LOUD | CONSUMED (pass-through; `parse_strategy` validates) |
| `stage_ir.deterministic` | REJECTED-LOUD | CONSUMED (deterministic join evidence) |
| `stage_ir.dependency_edges` | REJECTED-LOUD | CONSUMED (wait_for pathway; barrier edges remain loud) |
| `stage_ir.barrier_stages` | REJECTED-LOUD | **REJECTED-LOUD** (token `scena.materialisation.unsupported_barrier_qualifier`) |
| `stage_ir.with_blocks` | REJECTED-LOUD | **REJECTED-LOUD** (unchanged) |

## 6. Standing controls

- The Executor SHALL NOT edit `tests/fixtures/mvp/lockdown_manifest.json`; re-pinning is a separate Authority act.
- No historical evidence rewritten: the WS-1-era loud refusal is recorded as superseded by this ledger and the L-ADMIT record, not erased (retired token documented above).
- RC-I11-1 and RC-P4-1 remain OPEN, visible, and unaffected.

---

## 7. Dated addendum (2026-12-13): corrective phase (Addenda WS4-B/C/D) digest reconciliation

All §2 digests recomputed post-corrective-work; manifest digest re-verified **unchanged** (`6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e`). No §2 row is rewritten; the corrective chains are recorded here as separate attributable entries per Addendum WS4-D §4.

### 7.1 Pinned-surface state post-corrective-work

| # | File | §2 recorded value | Post-corrective digest (recomputed) | Corrective drift? |
|---|------|-------------------|-------------------------------------|-------------------|
| F1 | `chorais/runtime/runtime_classes.py` | `9891005a…1643bc` | `9891005a…1643bc` | None |
| F2 | `chorais/runtime/stage_executor.py` | `ad3d9aee…b84174` | `ad3d9aee…b84174` | **None** — W2/T3 corrective work did not touch F2 |
| F3 | `chorais/runtime/runtime_loop.py` | `cff69e82…cd40e3` | **`c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9`** | **YES — corrective chain F3c** (see §7.2) |
| F4/F4b | `chorais/scena/ast.py` | `e18a93a4…ffa0b331` | `e18a93a4…ffa0b331` | None |

### 7.2 F3c — `chorais/runtime/runtime_loop.py` corrective chain (Addenda WS4-B/WS4-C)

- **Chain:** manifest baseline `ce81f2a1…9c9e3b01` → L-FANOUT-S result `cff69e82…cd40e3` → **corrective result `c8af6cd1…e49b9`** (recomputed 2026-12-13, post-corrective).
- **Authorising instrument:** Addenda WS4-B (RC-WS4-2 wait-semantics correction) and WS4-C (RC-WS4-3 timeout-mode consumption), both scoped to `runtime_loop.py` by name.
- **Corrective changes:**
  1. **Flush-locus completion contract (WS4-C):** the four `_flush_deferred_participants` StrategyError handlers returned incomplete tuples, so a strategy/timeout error raised at the loop flush locus crashed with `AttributeError` (StrategyError stores its message in `ValueError.args`, not a `.message` attribute) instead of failing loudly. All four handlers corrected to `message=str(exc)`.
  2. **Flush-locus partial-outcome carriage (WS4-C):** join-locus flush returns extended to carry the coordinator's partial/freeze join outcome (including the `runtime.join.timeout_partial` warning riding in `canonical_errors` per D3 §7) so a coordinator-success partial stage stays successful while remaining attributable.
  3. **Wait-target validation (WS4-B):** `> wait` declarations are evaluated against the actual coordination scope — valid pending / valid already-completed (via authorised completion evidence: stage outputs or execution trace) / invalid-unavailable (loud `runtime.join.wait_without_participants`, runtime_loop.py:1189) / empty coordination scope (loud) — per Addendum WS4-B §3. No synthetic participant completion is fabricated.
- **Evidence:** `tests/unit/test_ws4_wait_semantics_w2.py` (W2-01..W2-12, 13 tests), `tests/unit/test_ws4_timeout_modes_t3.py` (T3-01..T3-16, 17 tests incl. T3-14a/b/c Level-S coverage), full unit suite §7.4.
- **Required freeze action:** re-pin row in the consolidated XM8 re-freeze request, recorded as a separate identifiable digest-chain entry from L-FANOUT-S (Addendum WS4-D §4).

### 7.3 Unpinned new WS-4 file state (for re-freeze population completeness)

| File | Status | Digest (2026-12-13, post-corrective) |
|---|---|---|
| `chorais/runtime/parallel_coordinator.py` | NEW (WS-4 implementation; not in the lockdown manifest — no manifest row exists to pin) | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` |

Corrective change recorded: `ParallelCoordinator._drain_stragglers` no longer skips stragglers whose future completed between the join decision and the drain pass. The prior `if future.done(): continue` shortcut silently dropped the drain record and post-join attribution for exactly those participants (found by T3-04). Decided-terminal participants remain excluded by the existing status check; statuses stay undecided for post-join completers, so late results are still never aggregated (D3 §7) while remaining attributable in drain evidence.

### 7.4 Regression baseline post-corrective-work

- WS-4 conformance families combined run (T3 + W2 + probe-conformance + runtime-loop + coordinator + stage-executor): **130 passed, zero failures**.
- Full unit suite (2026-12-13, post-corrective): **10,136 passed, 12 skipped, zero failures** (270s). Delta vs the acceptance baseline (10,106) = **+30**, fully attributed to the new corrective families: `test_ws4_wait_semantics_w2.py` (13) + `test_ws4_timeout_modes_t3.py` (17). No existing test removed, weakened or rewritten; no fixture modified; manifest untouched.
- XM8 lockdown: 3 attributed drift entries unchanged in kind (F2, F3, F4/F4b chains above); manifest digest row green.

### 7.5 Re-freeze gating note (per disposition §9 and Addendum WS4-D §4)

The consolidated XM8 re-freeze population remains F2, F3 and F4/F4b, now with F3 carrying a three-link chain (baseline → L-FANOUT-S → corrective). No further WS-4-corrective modifications to these surfaces are anticipated; re-freeze preparation is recorded in `WS4-D7-XM8-REFREEZE-PREPARATION-01.md` (CD7). No manifest modification has been made or is authorised by the Executor.

---

## 8. Dated addendum (2026-12-13): re-freeze EXECUTED — preservation reconciled

The consolidated WS-4 XM8 re-freeze act `AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01` (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/`) has been executed under the direction of `AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01` (§7 XM8 Preservation — the mandatory closure condition; §11 Recording Direction). Execution evidence: `WS4-XM8-REFREEZE-EXECUTION-RECORD-01.md` (work dir) and `tests/results/CHORAIS-MVP-ER/WS4-XM8-REFREEZE-EXECUTION-01/` (before-copy, re-pin script, summary JSON, post-freeze pytest capture).

### 8.1 Chains closed

| # | File | Manifest (pre-freeze) | On-disk | Post-freeze manifest | State |
|---|------|----------------------|---------|---------------------|-------|
| F1 | `chorais/runtime/runtime_classes.py` | `9891005a…1643bc` | `9891005a…1643bc` | `9891005a…1643bc` | UNCHANGED throughout |
| F2 | `chorais/runtime/stage_executor.py` | `7168be3c…605b87` | `ad3d9aee…b84174` | **`ad3d9aee…b84174`** | RECONCILED |
| F3/F3c | `chorais/runtime/runtime_loop.py` | `ce81f2a1…9c9e3b01` | `c8af6cd1…e49b9` | **`c8af6cd1…e49b9`** | RECONCILED (three-link chain: baseline → L-FANOUT-S `cff69e82…` → F3c corrective) |
| F4/F4b | `chorais/scena/ast.py` | `503ff170…2ffbc5` | `e18a93a4…ffa0b331` | **`e18a93a4…ffa0b331`** | RECONCILED (two-link chain: L-ADMIT `13eea9e0…` → EBC-1B) |

### 8.2 Manifest state

- Pre-freeze digest: `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e` (the §1/§7 value — preserved in the manifest `rebaseline.ws4_xm8_consolidated_refreeze_01` ledger entry).
- Post-freeze digest: **`924b3c3f5c65d108c623950183cf2034d9ad3ca141dd12e7ad68d3dfa347224c`**.
- Membership: 397 → 397 — never expanded, no prunes, no additions. `chorais/runtime/parallel_coordinator.py` remains OUTSIDE manifest membership per closure disposition §7.2 (`59cb23b7…`, tracked through §7.3 only).
- `version` (X.M.8), `status` (locked) and `locked_surfaces` unchanged; no epoch advancement.
- The manifest was updated, not replaced; the correction is LOUD (before-copy + script + summary + pytest capture preserved).

### 8.3 Post-freeze validation (captured)

- XM8 lockdown: **3 passed, 403 subtests passed, zero failures, zero drift** (was 3 attributed subfailures).
- WS-4 conformance combined run: **130 passed** post-freeze.
- Full unit suite baseline remains 10,136 passed / 12 skipped / 0 failed (corrective phase; no code changed during re-freeze — manifest-only update).
- 61 pre-existing batch/integration failures remain under M-1 attribution; untouched.

### 8.4 Ledger disposition

The WS-4 preservation population is RECONCILED. All §2/§7 chains close with manifest agreement. This ledger's preservation obligations are discharged; closure-disposition §7.1 confirmations are recorded in `WS4-PRESERVATION-COMPLETION-EVIDENCE-01.md`, returned to the Authority for final closure confirmation.
