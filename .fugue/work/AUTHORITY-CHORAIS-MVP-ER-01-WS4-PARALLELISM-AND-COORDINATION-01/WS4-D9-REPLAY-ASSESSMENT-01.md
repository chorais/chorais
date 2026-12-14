# WS4-D9-REPLAY-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D9; Gates WS4-F)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§8 traceability chain terminates in replay evidence)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D3-JOIN-SEMANTICS-CONTRACT-01 §9; `tests/unit/test_ws4_probe_conformance.py` (P4-10, P4-12); `tests/unit/test_ws4_stage_executor_parallel.py::test_deterministic_join_evidence_stable_across_runs`; `tests/unit/test_ws4_parallel_coordinator.py` (deterministic decision tests).
**Status:** COMPLETE — deterministic join semantics demonstrated at the join-evidence level under the D3 §9 contract.

---

## 1. Contract under test (D3 §9)

May vary between runs (recorded, non-authoritative): completion order, wall-clock timing, straggler post-join timing, latency measurements, environmental values (e.g. OS-dependent `system_name` results).
May **not** vary: strategy decision (given the same participant terminal statuses), winner selection, merge order, selected result content, refusal attribution, participant keys, join-evidence structure.

## 2. Evidence

### 2.1 Join-evidence stability (P4-10)

`test_p410_replay_join_evidence_stable` executes an equivalent ALL composition **twice** in separate child processes and compares canonicalised join evidence:

- The canonicalisation (`_canonical_evidence`) strips environmental values: `completion_order_observed`, drain timing, participant `completion_order`, latency/invocation-id environmental fields.
- After stripping, the deterministic core is **identical across runs**: strategy, decision (`kind`, `stage_status`), `merge_order`, participant keys, terminal statuses, attribution codes.
- In-process mirror: `test_deterministic_join_evidence_stable_across_runs` fingerprints join evidence over repeated executions (deterministic-flagged stage).

### 2.2 Winner and selection stability (P4-12)

- `test_p412_repeated_any_winner_stability`: repeated ANY composition selects the same winner (`tool:delayed_echo#1`) in both runs — completion order does not influence selection because the composition's timing separation makes the winner deterministic, and the coordinator records the winner explicitly rather than re-deriving it from observed order.
- `test_p412_repeated_any_winner_stability_outputs`: the **merged user-visible output** is identical across runs (row keys + `output_text` compared; latency-bearing fields excluded).

### 2.3 Merge-order determinism (coordinator unit level)

`test_ws4_parallel_coordinator.py` proves the decision functions are pure over terminal-status sets: `first` resolves by authored-order tie-break; `any` completes only on first success; quorum counts successes deterministically. Merge order is authored source order everywhere (D3 §8); completion order is recorded as evidence only and is never decision-bearing.

### 2.4 Failure and refusal replay

- Refused participants remain attributable in join evidence (P4-11: denied row recorded `refused` with attribution codes and zero subprocess starts).
- Failed participants remain attributable (P4-08: explicit failure typing per participant).
- Abandoned (drained) participants remain attributable post-join (P4-04/P4-06/P4-07 drain records).
- Replay does **not** bypass current governance: replay reconstructs the join semantics from evidence; it is not an execution bypass (D3 §9).

## 3. Scope limitation (honest recording)

Join-level replay is demonstrated at the **join-evidence and merged-output level** through the canonical entry path. WS-1's invocation-level replay contract is unchanged. A dedicated replay-digest surface for concurrent compositions (e.g. golden replay digest files for parallel compositions) was **not** created — replay evidence is currently extracted from live trace evidence in tests. Any golden replay-digest extension for parallel compositions is an Authority decision (candidate residual follow-up, D10).

## 4. Verdict

WS4-F satisfied within Phase scope: deterministic join identity, decision, merge order, selection and attribution are stable under repeated execution; environmental variation is cleanly separated; failures and refusals remain replay-attributable.

---

*All cited executions 2026-12-13. Environmental-value stripping applied identically to both runs (P4-10).*
