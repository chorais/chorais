# WS3-B D5 — SP-B1..SP-B5 End-to-End Evidence

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Suite: `tests/unit/test_ws3b_system_probe_sp_b.py` — **5/5 PASS**
Gate WS3-B2. No System Probe modification; the existing four-operation probe
(`greet`, `system_name`, `delayed_echo` via `probe@0.1.0`) only.

Participants (three `delayed_echo` rows in one `> parallel` block, provider
`probe@0.1.0`): A = 0.6 s (`#0`), B = 0.2 s (`#1`), C = 0.4 s (`#2`). Each child
runs real Chord source through `run_chord` in an independent subprocess with the
probe plugin authorised via `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`.

| ID | Scenario | Pass condition | Observed evidence | Result |
|---|---|---|---|---|
| SP-B1 | ALL join | All eligible results available | `join_strategy=all`; `merge_order` = all three internal keys; consuming greet subprocess argv `[printf, Hello %s, B's actual output_text]`; `binding_resolved` metadata: root `joins`, join_id `Fan`, participant `delayed_echo#1`, selection_status `eligible` | PASS |
| SP-B2 | ANY join | Selected successful result available | `join_strategy=any`; `decision.winner=tool:delayed_echo#1`; `merge_order=[tool:delayed_echo#1]`; greet subprocess received B's actual output | PASS |
| SP-B3 | QUORUM(2) | Two eligible results available | `join_strategy=quorum`; `merge_order` = `#1`,`#2` (A excluded as post-join straggler); greet subprocess received C's actual output | PASS |
| SP-B4 | Late-result exclusion | Late participant cannot modify completed binding population | status `error`, code `binding.reference.unknown_participant`, metadata participant `delayed_echo#0` / join_id `Fan`; **no greet subprocess started** (zero `printf Hello %s` starts); all three `sleep` dispatches observed (A ran but stays evidence-only) | PASS |
| SP-B5 | Join-to-tool hand-off | Subprocess receives actual selected identifier | greet argv exactly `[printf, Hello %s, delayed_echo#1]` — the D5 §3 bare identity; `binding_resolved` metadata: root `joins`, category `winner`, participant `delayed_echo#1`, selection_status `winner` | PASS |

## Provenance of the discovery that shaped the suite

1. **Ledger Row 13 defect** (context_builder tool-registry incompleteness for
   mixed parallel+sequential compositions) was first exercised by SP-B1's mixed
   composition; fixed per D2 §2.2.
2. **Composition correction** (D3 §2): initial SP-B sources used the wrong
   participant-identity assumption; corrected to the ratified D5 §3 bare
   identity model with traversal `participants.<pid>.<output_key>.<field>`.

These corrections are recorded in the interim XM8 ledger (Row 13 + §6.3 gate
record) and in D2 disclosures (c) and (d).
