# W2-M3-D4 — Arbitration, Governance, Provenance and Replay Compatibility Evidence

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` (W2-M2 accepted; W2-M3 issued) · **Evidence base:** suite `tests/unit/test_ws2_w2m3_metadata.py` — **24 passed + 6 subtests**; diff 3 files **+107/−0** (D2 §1)

This deliverable establishes, gate by gate, that W2-M3 changed NO accepted decision semantics: runtime arbitration, governance precedence, attribution and replay contracts are all preserved. Every claim below is backed by an executed test in the recorded suite or a verified 0-line diff.

## 1. Runtime arbitration unchanged (AC-06, M3-F)

**Source evidence:** `_arbitrate` and the entire selection path are a **0-line diff** (`git diff` over the three touched files contains no change to any arbitration function; verified at D4 authoring time). No new strategy, tie-break, voting or consensus mechanism exists in the diff.

**G06 — weights do not change `first_non_empty` selection** (`test_g06_weights_do_not_change_first_non_empty_selection`, PASS):
- Weighted run (weights favouring the LATER member) vs undeclared run on identical fixtures: identical selected persona, identical output value, identical logs and arbitration metadata — the ONLY difference is the added `declared_weights` key. Stable fields byte-equal per the D3 allowlist.
- The declared weight is inert for selection: `first_non_empty` continues to select the first non-empty member in sorted key order, exactly as accepted.

**I02 — full real managed route** (`test_i02_real_route_arbitration_unchanged_under_declared_weights`, PASS): weights `100:1` favouring the later member still select and output the first sorted member (`from-analyst`) through the real `ScenaExecutor → ClusterExecutor → PersonaExecutor → Registry → provider` chain. No fake executor substitution.

**D06 — no implicit voting/consensus/weighted authority** (`test_no_implicit_voting_consensus_or_weighted_authority`, PASS): the post-join metadata projection contains exactly the accepted W2-M2 base five keys plus `declared_weights` when declared — no votes, quorum, consensus, weighted-majority or agreement keys appear. Weights 100:1 for the later member still select the first sorted member. Absence of declaration leaves the `declared_weights` key ABSENT (never an empty dict) and the schema byte-identical to the accepted W2-M2 five keys (D03: `test_undeclared_metadata_fabricates_nothing`, `test_no_declared_metadata_leaves_ir_key_free`).

**AC-01 concept discipline maintained:** declared strategy (unsupported → typed rejection, M3-B), declared member weight (inert verbatim metadata, M3-C), runtime arbitration (`first_non_empty`, 0-line diff), governed agreement (WS6-C, 0-line diff), consensus (WS6-D, 0-line diff) and attribution metadata (`declared_weights` projection) are implemented and evidenced as six distinct concerns. A declared weight never became voting authority (D06); a declared strategy never selected a different arbitration policy (D01 — ANY declared strategy, including the literal `first_non_empty` string, is rejected, not interpreted).

## 2. Governance refusal precedence preserved (AC-08, D05)

`test_governance_refusal_surfaces_with_declared_weights` (PASS): with a governance denial in force AND declared weights favouring the DENIED member:
- The refusal surfaces with precedence — it is neither overridden nor selection-changed by the weight metadata.
- The refusal remains attributable to the denied member; the denied provider is **never invoked** (asserted on the backend call log).
- The declared weights are still attributed verbatim in the projection — governance refusal and metadata carriage are independent channels; weights do not mask, re-route or soften the refusal.

`test_declared_strategy_rejection_precedes_all_member_execution` (PASS): the declared-strategy admission rejection occurs BEFORE any member execution — including members that would otherwise be allowed to run. Zero provider effects (`hub.backend.calls == []`). Metadata disposition is a pre-dispatch admission gate, not a post-execution annotation.

## 3. Provenance, identity and determinism (AC-04, AC-05, M3-E)

**G05 — version retention** (`test_g05_versioned_declaration_retains_provenance`, PASS): `WeightedCluster@2.0` resolves with version `2.0` and verbatim weights through the scena resolver AND the real executor route. The resolved version is the declared version — never invented, never normalised to `1.0.0`.

**Member-to-weight association is a pure function of the IR** — the attribution loop reads declared weights from the (immutable, pre-execution) `ClusterIR.cognition["weights"]` mapping by declared member key; it never consults completion order, thread identity, mutable shared state or wall-clock data. This is proven by:

- **C01** (`test_c01_completion_inversion_preserves_weight_association`, PASS): Critic completes before Analyst (inversion forced via gated backend); each member keeps its declared weight; projection remains in sorted declared order.
- **C02** (`test_c02_repeated_runs_identical_projection_under_permutations`, PASS): 3 ungated repeated runs + 2 gated completion-order inversions produce the byte-identical projection `{"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2}` — exact numeric types preserved (`int` stays `int`, `float` stays `float`), no coercion (D02-adjacent `test_declared_string_weight_carried_verbatim_not_coerced`: a declared string weight is carried as a string, verbatim). The C02 gated-order correction was a fixture-authoring defect only (D3 resolution note); the implementation behaved correctly throughout.
- **C03** (`test_c03_worker_isolation_preserves_metadata_ownership`, PASS): workers cannot cross-leak execution-context probes; merge-back lands both probes; both members retain their declared weights through concurrent execution.

Completion order cannot change metadata ownership because the ownership mapping is fixed before dispatch and read deterministically after the join (W2-M2's bounded `ParallelCoordinator` fan-out, reused unchanged).

## 4. Uncertain-effect alignment (W2-M2-Q4)

The carried Q4 qualification (concurrent-abort attribution) is honoured and NOT worsened by W2-M3:

- Every W2-M3 disposition path (unsupported strategy, malformed weights, ambiguous target, unresolvable target) is a **pre-dispatch admission rejection**: it occurs in `ClusterExecutor.execute` before `_initialize_context`, before routing, before any member dispatch. A pre-dispatch rejection by construction produces **zero external effects** — there are no in-flight provider invocations whose completion status could become uncertain. Evidence: D01/D02/D03/D04/D05-strategy all assert `hub.backend.calls == []` at rejection; I03 proves this through the FULL real managed Scena route (`result.status == "failed"`, node failed with the canonical typed payload, `hub.backend.calls == []`).
- W2-M3 therefore adds no new uncertain-outcome channel. The pre-existing W2-M2 Q4 concern (aborts surfaced during post-join arbitration after some members completed effects) is unchanged in scope and remains carried, documented, and reserved for separate remediation scope per the W2-M2 Authority acceptance — it does not enter W2-M3's implemented behaviour and no W2-M3 code path can represent a completed effect as unexecuted (W2-M3 raises before effects begin; after effects begin, attribution is unchanged W2-M2 behaviour).

## 5. Replay and journal compatibility (AC-09, I04 — PASS by SUBSTITUTION)

**0-line diff evidence:** the accepted-output journal and replay path (`accepted_output_journal.py`, WS-7 M6 replay machinery) appear nowhere in the W2-M3 diff; `declared_weights` is added to `arbitration_metadata` post-join, after any journal write input has been formed, and alters no journal write or replay read.

**Substitution justification (commission §6 — equivalent existing evidence):**
1. The WS-7 M1–M4 regression population — 178 passed (D5 row 7) — executes the journal, identity, attribution and zero-call replay contracts unchanged against the W2-M3-diffed runtime.
2. The managed-Scena regression population — 106 passed (D5 row 10) — confirms replay/governance/error paths through the touched executor.
3. Nothing in the +107/−0 diff can introduce a new external provider call during accepted replay: the change is declaration carriage (scena/assembly resolvers, pre-execution) and post-join metadata addition; replay reads recorded evidence rather than redispatching, and no recorded-evidence format changed (W2-M2 five-key schema preserved where metadata is undeclared).

No new external provider call occurs during accepted zero-call recorded replay. Substitution recorded per commission §6; the case is dispositioned PASS-by-substitution in D3.

## 6. WS6-C/D compatibility

WS6-C (governed agreement) and WS6-D (consensus) sources are **0-line diff**. Regression populations: WS6-A/B/C — 183 passed + 2 standing (C-1/C-2); WS6-D — 451 passed + 22 subtests + 1 standing (C-3) (D5 rows 5–6). No agreement or decision-authority semantics changed; `first_non_empty` remains distinct from and unaffected by governed agreement, as accepted.

## 7. Summary

| Concern | Change by W2-M3 | Evidence |
|---|---|---|
| Runtime arbitration (`first_non_empty`) | NONE — 0-line diff | G06, I02, D06, §1 diff check |
| Governance refusal precedence | NONE | D05 (both tests) |
| Attribution metadata | ADDITIVE ONLY — `declared_weights` when declared | G01–G03, D03, D06 |
| Version/provenance | NONE — verbatim retention | G05 |
| Determinism under concurrency | PROVEN — pure function of IR | C01, C02, C03 |
| Uncertain-effect surface | REDUCED to zero for W2-M3 dispositions (pre-dispatch rejection) | D01/D02/D04/I03, §4 |
| Journal/replay | NONE — 0-line diff | I04 substitution, §5 |
| WS6-C/D agreement/consensus | NONE — 0-line diff | §6 regression populations |

**Conclusion:** W2-M3 realised strategy/weight metadata preservation, propagation, validation and attribution with zero change to arbitration, governance, agreement, consensus or replay semantics — satisfying M3-F, AC-06, AC-08 and AC-09 as specified. No new decision semantics were introduced.

— W2-M3-D4 END —
