# WS3-D D7 — Canonical Composition Output Implementation Report (Gate WS3-D5)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Architecture authority: **Option B — declarative composition-level output**, ratified by
AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 (decision input:
D6). Implemented in commit `12e9ceee`.

## 1. Determination

**Gate WS3-D5: SATISFIED.** A Chord-authored composition returns the deliberately
selected value through the canonical runtime. No competing output mechanism, no second
resolver, no frozen-contract change.

## 2. Implementation chain (parser-preservation controls honoured)

Per determination §5, the mandated sequence was followed: local rollback baseline
verified → `scripts/rebuild_chord_parser.sh` inspected → current `chord/parser/ast.py`
preserved independently → **G4 amended first** → `spec/chord.ebnf` aligned → canonical
rebuild executed → generated-parser changes reconciled → prior AST modifications
verified present → minimal IR/lowering carriage → full fixture + regression corpus.

| Layer | Surface | Digest / status |
|---|---|---|
| Grammar | `chord/grammar/Chord.g4` — ratified scena-level output/outputs production (G4 first), inline grammar_text amended, EBNF aligned | `bdd3f557…`; `spec/chord.ebnf` `dfbcfd73…` |
| Generated parser | canonical rebuild; `ChordLexer` digest **unchanged** `cfc9c0c6…`; companions `ast_model_v2.json` `efcd4ed4…`, `ast_model_v2.py` `5494e67a…` | `ChordParser.py` → `dbaaa60f…` (new pin baseline; fa/fb/fc ac_08 pins moved with Section 5 attribution; **FD-AC-09** owns the live pin) |
| Chord AST | `ScenaDecl.outputs` (`chord/parser/ast.py`) | pinned; ledger-attributed |
| IR | `ScenaIR.outputs` (`chord/ir/types.py`), dispatch in `ir/builder.py`; `ChordVisitor.py` **unchanged** `d75fff33…`; `ir/types.py` digest preserved `1bf01268…` at G3 close-out | ledger-attributed |
| Lowering | `chord/bootstrap/scena_output_lowering.py` (new, unpinned `bbb434d0…`), wired additively into `chord_to_scena` (`fc3ec616…`); `scena_merge` outputs merge (`ace1943b…`, unpinned) | synthesises the terminal output stage with `output_bindings` |
| Runtime | `authored_value` binding source in `stage_executor.py` (`86f6dd2a…`) — **delegates to the unchanged WS3-A/WS3-C contract**; terminal-stage `output_bindings` resolved through the existing `_resolve_bindings` path | no second resolver |
| Scena AST | `chorais/scena/ast.py` (`3363393a…`) — outputs carriage + EBC-1A memory_scopes scope-keyed normalisation (memory write governance root-cause fix) | ledger-attributed |

## 3. Lowering guards (fail-loud, fd11–fd14)

| Guard | Fixture | Test |
|---|---|---|
| Nested marker in collection | fd11 | `test_nested_marker_in_collection_fails_loud` |
| Terminal-stage id collision | fd12 | `test_terminal_stage_id_collision_fails_loud` |
| Metadata clobber | fd13 | `test_metadata_clobber_fails_loud` |
| Cyclic stage graph / no sink | fd14 | `test_cyclic_stage_graph_fails_loud` |
| Assembly-output conflict | — | `test_assembly_conflict_fails_loud` |
| Transitions appended from sinks only | — | `test_transitions_appended_from_sinks_only` |
| No-outputs source lowered unchanged | — | `test_no_outputs_source_lowered_unchanged` |

All guards fail at the `chord_to_scena`/bootstrap layer (sanity-positive round-trips,
enforced by the FD corpus — pitfall 35 discipline).

## 4. Output semantics (determination §3)

- Resolves through the accepted WS3-A binding model; consumes WS3-B eligible join
  results; honours WS3-C transformation chains; supports governed `memory.` references.
- Allowed sources: literal (`authored_value`), `inputs.*`, `stages.*`, `joins.*`,
  `memory.*`, WS3-C-transformed values.
- Fails explicitly on unresolved (`test_out_b10_missing_reference_fails_loud_no_output_stage`)
  and prohibited references (`test_governance_refusal_never_becomes_output`).
- Type/structure preserved (`test_out_b12_structured_output_preserves_type`).
- **D-2 / D-3 preserved:** output does not persist (`test_out_b15_out_14_memory_persisted_without_slot_no_persistence`);
  memory write does not publish (`test_output_without_slot_never_persists`); the
  synthesized `_<name>_memory_write` binding key is excluded from output presentation
  (`test_fallback_excludes_synthesized_memory_write_keys`).
- Provenance and replay attributable (D15).
- Existing assembly-scoped output behaviour unchanged (`test_out_b03` class — lowering
  conflicts fail loud rather than silently diverging; `test_no_outputs_source_lowered_unchanged`).

## 5. Executable evidence

`tests/unit/test_ws3d_scena_output_realisation.py` — **46 passed** (re-verified live
2026-12-15), covering OUT-B01..18 plus the CLI presentation gates (D8/OB matrices).
Fixtures fd01–fd05 exercise the authoring forms end-to-end.
