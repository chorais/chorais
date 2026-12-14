# WS3-C D5 — SP-C1..SP-C5 System Probe End-to-End Evidence (Gate WS3-C5)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3c_interpolator_realisation.py` SP-class — **5/5 PASS**.
Each scenario executes through independent System Probe shell subprocesses via the canonical
Chord execution pathway (WS3-B SP pattern preserved). The existing four-operation plugin is
unchanged (B0-9).

| ID | Scenario | Test | PASS criterion demonstrated |
|---|---|---|---|
| SP-C1 | Input transformation | `test_sp_c1_input_transformation_reaches_subprocess` | `${inputs.query \| upper}` resolved, transformed; the independent greet subprocess receives argv `["CALUM"]` (uppercased authored input) |
| SP-C2 | Stage output transformation | `test_sp_c2_stage_output_transformation_reaches_subprocess` | `delayed_echo` producer (authored `Echo` → plan `stage_Echo`) output transformed by `upper`; transformed result reaches the second subprocess |
| SP-C3 | Join-result transformation | `test_sp_c3_join_selected_result_transformation` | ANY-selected eligible `delayed_echo#1` result transformed and consumed by greet; assertion on the last subprocess start (`starts[-1]`) with greet argv equal to the lowercased winner output — actual eligible-population value, transformed |
| SP-C4 | Chained transformations | `test_sp_c4_chained_transformations_authored_order` | `${inputs.query \| trim \| length \| upper}` — authored order through three filters; subprocess receives the final string ("5") |
| SP-C5 | Invalid transformation | `test_sp_c5_invalid_transformation_prevents_subprocess` | Bare `join` on a string value → explicit failure (`binding.interpolation.failed`, filter "join") **before any dependent subprocess executes** (no greet start; refusal event recorded) |

## Probe notes (fidelity)

- Probe `greet` performs typed fail-closed STRING validation — chains that end in non-string
  values fail at invocation; SP-C4 therefore ends with `| upper` to demonstrate typed carriage
  end-to-end (the intermediate `length` int is observable in INT-02/INT-15 unit evidence).
- Probe `delayed_echo` spawns its own sleep+printf subprocesses; assertions filter by prefix
  and use `starts[-1]` (WS3-B pattern) rather than exact process counts.
- SP-C3 asserts the consumed value belongs to the eligible join-result population (winner
  output), satisfying commission §7 SP-C3 PASS ("the consumed value belongs to the eligible
  join-result population").

## Gate determination

WS3-C5 (SP-C1..C5 end-to-end execution): **SATISFIED**. Actual transformed values reached the
independent System Probe subprocesses through the canonical Chord execution pathway.
