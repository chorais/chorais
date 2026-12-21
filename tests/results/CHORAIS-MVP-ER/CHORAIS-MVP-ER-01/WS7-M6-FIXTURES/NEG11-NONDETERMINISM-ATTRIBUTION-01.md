# R1-NEG11 Nondeterminism Attribution Record

**Context:** W7-M6 targeted regression re-executed the MVP-R1 fixture runner (`MVP-R1-FIXTURE-RUNNER-01.py`) as a §12 compatibility population.

**Runs:**

| Run | Tree | Result | R1-NEG11 |
|---|---|---|---|
| 1 | main (W7-M6 edits present) | 40/41 | **FAIL** — replay succeeded (exit 0, `drift_detected=false`); integrity rejection did not fire |
| 2 | main (identical code) | 41/41 | PASS — integrity rejection fired |
| 3 | throwaway worktree at pristine HEAD `acdef99a` (W7-M6 edits absent), same venv | 41/41 | PASS — integrity rejection fired |

**Attribution:** KNOWN PRE-EXISTING ENVIRONMENTAL/NONDETERMINISTIC FIXTURE DEPENDENCY — NOT a W7-M6 behavioural regression.

Root cause: `provider_metadata.invocation_count` (sourced from provider-adapter response metadata) is a shared ordinal across concurrently dispatched cluster members, so its per-member assignment varies run-to-run (observed rotations: run1 {Alpha:2, Mid:3, Zeta:1} vs run2 identical in main run 1 — substitution structurally indistinguishable; worktree run1 {Alpha:3, Zeta:1, Mid:2} vs run2 {Alpha:1, Zeta:2, Mid:3} — evidence differs, rejection fires). When two deterministic CLI runs coincidentally produce identical ordinals, the cross-execution substitution in the `cross_execution.json` fixture is byte-identical to the original execution_result and replay legitimately succeeds — exactly the contingency F20 itself records ("deterministic identical executions produce identical evidence — substitution structurally indistinguishable, not a gap"; F20 was `qualification-recorded` in run 1 and run 2 alike, construction hashes identical `6c253783d1321f80…` in both trees).

Conclusive attribution: NEG11 flipped FAIL→PASS with ZERO code change between runs 1 and 2, and passed 41/41 on a pristine-HEAD worktree; W7-M6 modified only the error-termination replay dispatch (`replay_contract.py`, `replay_harness.py`) and no accepted-output replay surface. The variance class was already recorded by MVP-R2 F14 ("observed per-run invocation_count concurrency variance normalised").

**Action taken:** none — no product-source change, no MVP-R1 fixture change, no re-pin. Recorded for successor assessment. Run-2 and worktree evidence stand as the accepted negative-path demonstration that the integrity control fires whenever the substituted evidence genuinely differs.

Run logs: `reg-mvpr1-runner.txt` (run 1), `reg-mvpr1-runner2.txt` (run 2) in this directory.
