# WS4-LADMIT-IMPLEMENTATION-RECORD-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — dated implementation record referenced by the WS-4 freeze-digest ledger (F4 row) and the active-tranche WS-4 sections.
**Authority basis:** Commission Addendum "WS-4 Runtime Boundaries" (Authorised Runtime Scope: execution coordinators, scheduling machinery, runtime dispatch, join/timeout/cancellation handling, aggregation coordination); Addendum WS4-A §2 (parser/grammar preservation, WS4-PC-1..4); Determination §2 (strategy-first), §6 (parser preservation), §14 (zero grammar/parser/AST/EffectiveIR changes).

---

## 1. Purpose

Record the complete, cumulative WS-4 runtime-realisation implementation delivered under the commission's authorised runtime scope, across the four realisation loci fixed by D2:

| Locus | Surface | File | Freeze row |
|---|---|---|---|
| **L-ADMIT** | Locus B gate admission of the realised scheduling-qualifier subset | `chorais/scena/ast.py` (`from_effective_ir`) | F4 |
| **L-FANOUT-I** | Invocation-level (Level-I) parallel block dispatch | `chorais/runtime/stage_executor.py` | F2 |
| **L-FANOUT-S** | Authored-explicit Level-S stage deferral, join flush, deadlines | `chorais/runtime/runtime_loop.py` | F3 |
| **L-JOIN** | Shared coordinator: strategies, joins, aggregation, merge | `chorais/runtime/parallel_coordinator.py` (new, unpinned) | — (untracked addition) |

No grammar, parser, AST (Chord-side `chord/ir/*`) or EffectiveIR change was made. Pinned chord-side compiler surfaces (`chord/ir/builder.py`, `chord/ir/effective_builder.py`) are untouched. Digest chains are held in `WS4-FREEZE-DIGEST-LEDGER-01.md`; this record carries the behavioural implementation detail the ledger references.

## 2. L-ADMIT — Locus B admission (`chorais/scena/ast.py`)

**Pre-state (WS-1 posture):** `from_effective_ir` refused every authored scheduling qualifier with the blanket loud token `scena.materialisation.unsupported_scheduling_qualifier`. Carriage existed end-to-end (grammar → AST → EffectiveIR) but materialisation was the loud wall — the D1/D11 "CONTRACT-REALISED, materialisation REJECTED-LOUD" posture.

**Implemented change (closed-vocabulary admission):**

1. The blanket refusal is **retired** for the realised subset. Admission is a closed vocabulary, not an open pass-through: any *other* qualifier population still fails loudly (the gate is fail-closed by construction — the admitted set is enumerated in code, everything else retains the refusal pathway).
2. `barrier_stages` **remains REJECTED-LOUD** under the new dedicated token `scena.materialisation.unsupported_barrier_qualifier`, naming the stage and the barrier population in the message. The old retired token is documented here and in the ledger; it is not silently erased (no historical rewrite — the WS-1 loud posture is recorded as superseded, per ledger §6).
3. `with_blocks` remains REJECTED-LOUD unchanged.
4. A `stage_scheduling_keys` map is built and merged into stage config **only when the corresponding qualifier was authored**. Qualifier-free stages receive their exact prior config shape — zero drift for the non-parallel corpus (this is why the full suite held green outside the deliberately updated fidelity/conformance tests).
5. Admitted carriage (D3 §4 vocabulary):
   - `parallel_mode` → `execution_parallel: True`
   - `parallel_actions` → `parallel_invocations` rows built from the EffectiveIR parallel-action population, **same row shape as `invocations`**, sorted by `(source_order, kind, target)` — the sort is the determinism anchor for fan-out identity assignment.
   - `parallel_strategy` / `timeout_ms` / `timeout_mode` / `wait_for` / `aggregate_mode` / `deterministic` → carried verbatim (`wait_for` as a list of names; `aggregate_mode` → `aggregate_mode: True`; `deterministic` → `deterministic: True`).
   - `dependency_edges` reaches the runtime **through the `wait_for` pathway only** (D2 dispositioned barrier edges loud; the loud barrier token above covers that population).

**Pass-through validation posture (binding design rule):** materialisation performs **no** strategy or timeout validation. `parallel_strategy` and `timeout_ms`/`timeout_mode` values are carried verbatim into stage config; the runtime is the single loud validator (`parse_strategy` for the closed strategy vocabulary, `resolve_join_deadlines` for deadline well-formedness). This avoids duplicated, potentially divergent validation between admission and execution and keeps one authority for fail-closed semantics. Correspondingly, admission cannot reject a strategy the runtime would reject — rejection is deferred, not weakened.

**Consequence for admission classification:** the D11/D12 STG-04 status for every admitted qualifier moves from REJECTED-LOUD to CARRIED; loud behaviour now lives solely at the runtime for strategy/timeout domains and solely at admission for the barrier/with-block domains.

## 3. Conformance disposition flips (`chord/conformance/dispositions.py`, unpinned register)

Updated under the same authority as L-ADMIT (the register is a WS-1-established unpinned surface):

| Construct | WS-1 fate | WS-4 fate | Evidence constant |
|---|---|---|---|
| `stage_ir.parallel_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.parallel_actions` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.wait_for` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.aggregate_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.timeout_ms` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.timeout_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.parallel_strategy` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.deterministic` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.dependency_edges` | REJECTED-LOUD | CONSUMED (wait_for pathway) | `_E_WS4_LADMIT` |
| `stage_ir.barrier_stages` | REJECTED-LOUD | **REJECTED-LOUD** (new token `…unsupported_barrier_qualifier`) | `_TOKEN_BARRIER` |
| `stage_ir.with_blocks` | REJECTED-LOUD | REJECTED-LOUD (unchanged) | — |

`_TOKEN_QUALIFIER` is retired. Test updates were made under dated WS-4 addenda recorded in-file: `tests/unit/test_ws1_semantic_fidelity_x1a.py` (7 `TestWS4AdmittedQualifierCarriageX1A` tests + `TestWS4BarrierLoudnessX1A` replacing the superseded `TestQualifierLoudnessX1A`; `_BARRIER_SOURCE` added alongside the retained `_QUALIFIER_SOURCES`) and `tests/unit/test_conformance_dispositions_ws1.py` (admitted-set-CONSUMED and barrier/with-blocks-REJECTED-LOUD assertions replacing the superseded all-qualifiers-loud test).

## 4. L-FANOUT-S — authored-explicit deferral (`chorais/runtime/runtime_loop.py`)

**Posture change.** The loop's WS-1 contract "no implicit parallelism" becomes "no **unauthored** parallelism": a stage whose authored config carries `execution_parallel` with no Level-I block population (`parallel_invocations` empty/absent) is a **Level-S marker** — its *body* is not executed inline; it is buffered as a deferred participant awaiting its join flush locus. Stage-level fan-out therefore only ever originates from an authored `> parallel` declaration (WS4-K traceability: runtime behaviour originates from authored language semantics).

**Mechanics (verified against source):**

1. **Deferral buffer.** `deferred_stage_ids` buffers Level-S markers between authoring and their join locus. A join locus is detected by the D3 J.2 rule: `bool(wait_for)` OR `bool(aggregate_mode)` (an empty list plus `aggregate_mode: True` is a valid aggregate join).
2. **Flush-before-ceremony trace ordering.** At a join stage, the buffer drains (`_flush_deferred_participants`) **before** the join stage's own body executes, so participant execution evidence precedes join-stage ceremony evidence in trace order — the observable ordering the D3 contract requires.
3. **Single-execution guarantee.** A Level-S marker's body executes exactly once — at its join flush locus — never at the deferral point. This is the subject of §5 (double-execution regression correction).
4. **Deferral-crossing guards.** Every loop termination pathway (policy termination, invalid transition, max-stage-limit, deferral boundary) first drains or loudly reports any still-buffered markers: `_deferral_boundary_result` emits `runtime.join.deferral_crossed_termination` naming the markers that never reached a join flush. Authored coordination semantics are never silently dropped at termination.
5. **Level-S stage-counter accounting.** Fan-out participants execute against forked `RuntimeState`s that **never advance the parent's `stage_counter`**; the parent advances its `tool_invocation_counter` once, past the whole deferred population, in authored order (fork `i` receives `base_counter + i`). This preserves the parent's accounting invariants (max-stage checks, X.9.x counter semantics) while participants run concurrently.
6. **Failed flush = no body.** A flush that fails (join decision: failure) substitutes a `precomputed_result` carrying the aggregated participant errors/outputs; the join stage's own body does not execute — the failure is the stage's outcome (D2 §3).
7. **Metadata, no new trace kinds.** Deferred markers report `"status": "deferred"` in stage-execution-end metadata; join flushes attach a `join_flush` evidence block to stage ceremony metadata. Zero new trace event kinds (standing exclusion respected).

## 5. Double-execution regression and the `precomputed_result` correction

Mid-implementation, the L-FANOUT-S dispatch initially executed a deferred marker's body **twice**: once at the posture-detection point (as part of the pre-existing execute pathway) and again at the join-flush ceremony. Detected during the WS-4 runtime-loop test family (`test_ws4_runtime_loop_parallel.py`) before any evidence recording.

**Correction:** the deferral point performs posture detection only — it produces no execution and instead substitutes `precomputed_result` for the ambiguous/deferred cases, and execution happens **exactly once at the ceremony locus** via the same `precomputed_result` mechanism (used both for failed-flush substitution per §4.6 and for deferred markers themselves). The corrected invariant — *one authored stage body → at most one execution* — is asserted by the WS-4 loop test family and is load-bearing for replay (P4-10) and determinism (P4-12).

This correction is recorded in the ledger F3 row as part of the authorised L-FANOUT-S change; it is a defect correction within the authorised surface, not a scope widening.

## 6. L-FANOUT-I — invocation-level dispatch (`chorais/runtime/stage_executor.py`)

1. **Block dispatch.** A stage whose config carries a non-empty `parallel_invocations` population fans out its block participants through the shared coordinator. Empty blocks are loud: `runtime.stage.parallel_block_empty` (an authored `> parallel {}` with nothing to run is a composition error, not a silent no-op).
2. **`(list, tuple)` interception.** Participant populations are intercepted as `(list, tuple)`. This is required because the scena `to_dict()` normalisation converts authored lists to tuples (ast.py `_to_python_value`); a list-only check would misroute tuple-normalised populations to the sequential pathway. Both shapes are accepted identically.
3. **Memory-op refusal in participants.** Participants may not perform memory operations (D2 §6 isolation contract): a participant attempting a memory op fails loudly rather than corrupting parent memory deltas. Parent `memory_deltas` are deep-copied per fork (`{key: list(value) for …}`).
4. **Context isolation.** Each participant receives a forked `RuntimeState` with `stage_locals={}`, its own `current_stage_id`, and a pre-assigned invocation index — no identity collisions, no shared mutable stage locals (D4 isolation contract).
5. **Named-set resolution.** Level-I NAMED joins whose required set cannot be resolved to actual participants fail loudly with `runtime.join.named_required_set_unresolvable`.

## 7. L-JOIN — shared coordinator (`chorais/runtime/parallel_coordinator.py`, new)

Serves both Level-S and Level-I fan-out (one coordinator implementation, per D2 §2 — no second scheduler).

1. **Closed strategy vocabulary (D3 §3):** `all` (default when `> parallel` authors no strategy), `first`, `any`, `named`, `quorum_<n>`. `parse_strategy` fails closed: unknown names → `scena.materialisation.unknown_parallel_strategy`; malformed names → `scena.materialisation.malformed_parallel_strategy`. The convention-encoded form `quorum_2` carries the quorum value with zero grammar change (Determination §5 evidence; parse probe `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`).
2. **Join decisions:** ALL — completes after all participants; participant failures aggregate without a join-level code (flush errors are the aggregated participant errors); ANY — completes on first success; all-failed → `runtime.join.all_participants_failed`; NAMED — required set = authored `wait_for` stage list; a required participant failing → `runtime.join.required_participant_failed`; QUORUM — completes at N successes; unattainable quorum detected up front → `runtime.join.quorum_unattainable` (P4-09).
3. **Deadline extraction — `resolve_join_deadlines`.** Extracted as a standalone function so both loci share one validation authority. `timeout_mode` semantics: `continue` bounds participants individually (the default when an authored timeout carries no mode); `partial`/`freeze` bound the join scope. Malformed values fail loudly (`runtime.join.invalid_timeout_ms` / `runtime.join.invalid_timeout_mode`). **Host clamp (D2 §7):** the host stage policy cannot be loosened by authoring — a tighter host limit clamps the authored deadline (under `continue` the clamp lands on the participant deadline; `stage_executor.py` reconciliation reads `StagePolicy.timeout_ms` and passes it as `host_timeout_ms`). This realises the previously inert `StagePolicy.timeout_ms` carriage (D1 finding) as real enforcement.
4. **Deferred cancellation (D5 model).** On scope-deadline modes, unfinished stragglers are excluded from aggregation and drained with a bounded grace (`_drain_grace_s`) — never force-terminated (forced termination is out of scope per commission §6). Statuses `abandoned`/`timeout` are recorded per participant.
5. **Deterministic aggregation.** Merge order is **authored source order, always**; completion order is recorded but never decision-bearing. Merge keys are `merged_participants` (participant identities `stage:<name>` / `tool:<target>#<index>`), not merged outputs — output keys can collide across participants; participant keys cannot. This is the J.2 determinism metadata becoming consumed.
6. **Event merge / renumbering — `merge_participant_events`.** Each aggregated participant's buffered events are renumbered into the parent logical-time continuum in authored order (`base_logical_time` = first merged event exactly; after merge `state.logical_time = next_logical_time − 1`, matching the merge convention). Event identities are rebuilt consistently: where metadata carries a stage id, `event_id` is reconstructed from (stage, renumbered logical time, kind). Local participant times survive in metadata. The first-merged-event convention and renumbering rule make traces deterministic across repeated runs (P4-12) while preserving attributable per-participant ordering.

## 8. Composition ambiguity — loud failure

Two loud tokens guard D3 §6 composition rules, both raised as `scena.materialisation.ambiguous_join_composition` (the runtime's message distinguishes the cases):

1. **Same-stage parallel + wait** (`runtime_loop.py` posture gate): a stage that is both a Level-S parallel participant and its own join locus is a contradiction — substituted loudly via `precomputed_result`, never executed.
2. **`wait_for` + non-named strategy** (`runtime_loop.py:866`): authoring a `wait_for` requirement together with a strategy other than `named` is ambiguous (D3 J-6: required-set semantics belong to NAMED alone). Loud failure; not silently reinterpreted.
3. Related loud token `scena.materialisation.wait_target_not_parallel` (`runtime_loop.py:846`): a `wait_for` naming a stage that never became a parallel participant fails loudly rather than waiting forever or silently ignoring the requirement.

## 9. New failure codes introduced (complete list)

| Code | Locus | Meaning |
|---|---|---|
| `scena.materialisation.unsupported_barrier_qualifier` | L-ADMIT | barrier qualifier remains loud; names stage + barriers |
| `scena.materialisation.unknown_parallel_strategy` | L-JOIN | strategy name outside the closed vocabulary |
| `scena.materialisation.malformed_parallel_strategy` | L-JOIN | strategy name fails the naming convention (e.g. `quorum_` without n) |
| `scena.materialisation.ambiguous_join_composition` | L-FANOUT-S | parallel+wait same stage; or wait_for + non-named strategy |
| `scena.materialisation.wait_target_not_parallel` | L-FANOUT-S | wait_for target is not a parallel participant |
| `runtime.stage.parallel_block_empty` | L-FANOUT-I | authored `> parallel` block with no participants |
| `runtime.join.named_required_set_unresolvable` | L-FANOUT-I | Level-I NAMED required set not resolvable to participants |
| `runtime.join.invalid_timeout_ms` | L-JOIN | malformed authored timeout value |
| `runtime.join.invalid_timeout_mode` | L-JOIN | malformed authored timeout mode |
| `runtime.join.quorum_unattainable` | L-JOIN | quorum N exceeds available participants |
| `runtime.join.all_participants_failed` | L-JOIN | ANY join with zero successes |
| `runtime.join.required_participant_failed` | L-JOIN | NAMED join with a failed required participant |
| `runtime.join.deferral_crossed_termination` | L-FANOUT-S | deferred markers never reached a join flush at loop termination |

No new trace event *kinds*; all new codes surface through existing canonical error/event machinery.

## 10. Regression and lockdown position (as of this record)

- Full unit suite post L-ADMIT: **10,082 passed, 12 skipped, zero failures** (216 s). Delta vs the pre-L-ADMIT baseline (10,083) fully attributed: −9 parametrised REJECTED-LOUD token items (8 qualifier flips + `dependency_edges` flip) + 8 new fidelity/conformance tests − 1 removed superseded loudness test = **net −1**.
- WS-4 regression set (coordinator, stage_executor, runtime_loop, x542a, x546a, lockdown): 111 passed, 3 lockdown subfailures — exactly the F2/F3/F4 drift rows recorded in the ledger; manifest row green (`6e132f69…7e63e` unchanged; `runtime_classes.py` F1 unchanged).
- 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition), untouched by WS-4 changes.

## 11. Standing controls respected

- Zero grammar, parser, Chord-AST or EffectiveIR changes (Determination §14; WS4-PC-1..4).
- `tests/fixtures/mvp/lockdown_manifest.json` untouched; re-pin remains a separate Authority act.
- WS-1 excluded surfaces untouched (`tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `provider_backed_tools.py`, `admission_security_gate.py`, `providers/registry.py`, provider backend surfaces, `cli/provider_transport.py`, `execution/hub.py`, frozen tool vocabulary, probe distribution sources).
- No second scheduler, governance, admission, provenance or replay pathway; no new trace event kinds.
- System Probe surface unchanged: `system_name`, `greet`, `read_fixture`, `delayed_echo` only (WS4-SP-1..3).
- RC-I11-1 and RC-P4-1 remain OPEN, visible, unaffected.

## 12. Evidence linkage

- Freeze digest chains: `WS4-FREEZE-DIGEST-LEDGER-01.md` (F2/F3/F4).
- Design grounding: `WS4-D2-PARALLEL-EXECUTION-DESIGN-01.md` (§2 loci, §3 deferral, §6 isolation, §7 deadlines), `WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md` (§3 vocabulary, §4 carriage, §6 composition, J.2).
- Strategy parse evidence: `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`, `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md`.
- Conformance families (P4-01..P4-12, STG-01..07): to be recorded in `WS4-D7` upon execution — this record predates probe-conformance evidence and does not claim it.
