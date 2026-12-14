# D6 — Fixture-to-Runtime Evidence Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Every runtime-realisation claim in D5 links to executable conformance evidence. A fixture passing
`chord-sanity-all` proves structural conformance only; the runtime rows below carry the realisation
evidence (Commission §7 "Important distinction").

| Corpus fixture (family) | Runtime conformance evidence | Realisation |
|---|---|---|
| `concurrency/parallel_actions`, `parallel_fanout` | `tests/unit/test_ws4_probe_conformance.py` P4-02 (overlap timing), L-FANOUT-I/S loop tests | R4 |
| `concurrency/wait_join` (bare wait, named set) | P4-05 `test_p405_named_join_via_wait_completes_after_required`; STG `test_stg_named_wait_chain` | R4 (NAMED Level-S) |
| `concurrency/parallel_timeout` (Level-I timeout ×3) | P4-07 continue deadline; T3-01..16 partial/freeze family (`runtime.join` consumers) | R4 (WS4-C corrective) |
| **NEW** `concurrency/wait_timeout` (Level-S wait timeout ×3 + multi-target) | `tests/unit/test_lst_level_s_timeout.py` LST-19/20/21 (continue/partial/freeze behaviour), LST-22 (no late mutation), LST-23 (host clamp), LST-25 (deterministic repeat) | R4 (RC-WS4-6) |
| **NEW** `concurrency/aggregate_timeout` (Level-S aggregate timeout ×3) | LST-20 aggregate partial expiry, LST-21 aggregate freeze explicit failure, LST-16 canonical aggregate freeze authoring | R4 (RC-WS4-6) |
| **NEW** `concurrency/parallel_join_strategies` (first/any/named/quorum_2) | STG-02 (`any`), STG-03 (`first`), STG-04 (`named` carriage), P4-06 quorum; runtime-loud rows below | R4 (Level-I) |
| `concurrency/aggregate` (bare aggregate) | P4-03 aggregate locus (ALL) | R4 |
| `concurrency/barrier` | materialisation refusal `scena.materialisation.unsupported_barrier_qualifier` (WS4-L-ADMIT dispositions); loudness asserted in `test_ws1_semantic_fidelity_x1a.py::TestWS4BarrierLoudnessX1A` | supported-with-limitation |
| `concurrency/deterministic` | deterministic aggregation keyed by participant identity (coordinator); authored-`> deterministic` standalone — RC-WS4-1 limitation preserved | R4 (default deterministic core) |
| **NEW** `runtime/plugins/system_probe_reference` | probe operations executed in `test_ws1_phase4_canonical_execution.py` (SP03/SP04 rows for `system_name`/`read_fixture`; greet/delayed_echo rows) and `test_ws4_probe_conformance.py` (P4 harness over real probe subprocesses) | R4 (WS-1) |
| `golden/invocations`, `golden/tool_anchor` | WS-1 semantic fidelity + round-trip families (`test_ws1_semantic_fidelity_x1a.py`, `test_roundtrip_g2b.py`) | R4 |
| **NEW** negatives (`golden/errors/wait_invalid_timeout_*`, `aggregate_invalid_timeout_mode`, `wait_timeout_missing_duration`, `parallel_lowercase_strategy_all`, `parallel_parenthesised_quorum`) | LST-27/28/29 (`_assert_parse_error` rows), STG `test_stg_strategy_all_is_unauthorable_parse_gap`; plus the sanity `UnexpectedSuccess` guard (D2 §5) | parser-refused (locked) |
| reused `golden/errors/parse_error.chord`, `expansions/invalid/invalid_category.chord` | sanity expected-failure mechanism (marked) | parser-refused (locked) |

## Semantic-negative protection pointers (outside sanity depth — recorded, not silently skipped)

| Negative class | Invalidity layer | Protection found |
|---|---|---|
| `fixtures/scena/invalid/*` (12) | domain validation (resources, ingress, registry, run) | dedicated scena validation tests (`test_scena_*` families); not parser-change-sensitive |
| `fixtures/chorus/invalid/*` (3) | assembly-reference / routing validation | chorus routing tests; not parser-change-sensitive |
| `fixtures/expansions/invalid/*` (3 unmarked) | expansion validation | expansion test families; `invalid_category.chord` additionally marked (sanity-protected) |
| `fixtures/mvp/dark/governance_metadata_error.chord` | governance metadata validation | governance validation tests; not parser-change-sensitive |
| `golden/errors/ir_error.chord`, `validation_error.chord` | historical lowering/validation negatives | **No enforcing mechanism found in the sanity scope** — markers inert, files parse and lower. Recorded as an honest gap (D2 §6.3); not weakened or falsely marked. |

## Runtime-loud rows inside positive fixtures (recorded limitations, preserved unmodified)

- `concurrency/parallel_join_strategies.chord` → Level-I `strategy named` materialises but refuses
  loudly at runtime (`runtime.join.named_required_set_unresolvable`, P4-05 evidence).
- `concurrency/parallel_strategy.chord` → `strategy fanout` / `strategy race` parse but are outside
  the runtime closed vocabulary (fail-closed `parse_strategy`).
- `concurrency/barrier.chord` → `> barrier` REJECTED-LOUD at materialisation.
