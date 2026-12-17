# WS6D-XM8-INTERIM-DRIFT-LEDGER-01

WS6-D Certified Implementation — Interim XM8 Drift Ledger (IMP-D18)
Authorising instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§13)
Starting baseline: `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399, X.M.8 LOCKED
Status: OPEN — interim ledger only; NO manifest modification is authorised by the commission; consolidated re-freeze proposal returned separately at D7 completion (§13)
Ledger convention: each entry records file, before digest, after digest, milestone, authorising surface (commission §8 Tier), test evidence, and drift classification.

## Starting protected-surface digests (pre-D1, recorded at implementation entry)

All values independently recomputed and cross-checked against the WS6D readiness/D0 pinned values — exact match, zero pre-existing drift.

| Surface | Pre-change SHA-256 | Commission §8 tier |
|---|---|---|
| `chorais/runtime/stage_executor.py` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | Tier A (core authorised) |
| `chord/ir/effective_builder.py` | `65b7096ed064a3fe18070f74bacb1a1289cf4fbc48bbb14dd200e64b915f4c81` | Tier A (core authorised) |
| `chorais/runtime/accepted_output_journal.py` | `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` | Tier A (core authorised) |
| `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | Tier A (core authorised) |
| `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | Tier A (core authorised) |
| `chord/grammar/Chord.g4` | `8d3d3ea36c15df7c81c065066ad256edb2859b4c3cc516bf51cf3dd12d39fee7` | Tier B (conditional) |
| `spec/chord.ebnf` | `233d42202826f890f1d3cb1c536991bf16728613fc91bc642df202c0d43e42a3` | Tier B (conditional) |
| `chord/parser/ast.py` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | Tier B (conditional) |
| `chord/ir/builder.py` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | Tier B (conditional) |
| `chord/ir/types.py` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | Tier B (conditional) |
| `chord/ir/validator.py` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | Tier B (conditional) |
| `cognition/consensus/engine.py` | `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f` | Tier C (adapter-only; FROZEN) |
| `chorais/runtime/persona_executor.py` | `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` | Excluded (stop condition if modified) |
| `chorais/runtime/chorus_executor.py` | `3867767d98a6a946450084c45ec1a62606a02907606b65e3600e1fe9bb68d483` | Excluded (stop condition if modified) |

## Milestone entries

*(entries appended per milestone; format: file / before digest / after digest / milestone / authorising surface / test evidence / drift classification)*

## D1 — Authored Institutional Identity

| # | File | Before digest | After digest | Milestone | Authorising surface | Test evidence | Drift classification |
|---|---|---|---|---|---|---|---|
| D1-1 | `chorais/runtime/stage_executor.py` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | `7567ff5b96b091c685095d5c24d08c786eaad7f1c159b3e1be7c028390c62d0a` | D1 | Commission §8 Tier A (core authorised) | `tests/unit/test_ws6d_d1_institutional_identity.py` (41 passed) + 7-suite baseline regression (189 passed) | Authorised, additive: WS6-D constants block; four `_ws6d_*` validation/gate methods; D1 pre-dispatch validation wire-in inside `_execute_cluster_stage` (alias counting gated on collective-decision presence; legacy path computes nothing) |
| D1-2 | `tests/unit/test_ws6d_d1_institutional_identity.py` | — (new) | `*(new file)*` | D1 | Commission §11 D1 test evidence | 41 tests: legacy compatibility (absent/empty → byte-identical `first_non_empty`), structural validation, mode-specific sub-block contracts, Equal-Voice procedure vocabulary (D0 D04), conflict-resolution contracts, authority-alias resolution (D-7), interim gate with zero dispatches | New conformance suite (additive; not yet an XM8 member — recorded for the consolidated D7 re-freeze proposal) |
