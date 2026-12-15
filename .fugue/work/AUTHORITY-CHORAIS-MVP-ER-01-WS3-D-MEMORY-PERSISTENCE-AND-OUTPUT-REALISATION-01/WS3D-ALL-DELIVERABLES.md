# WS3-D D10 — ABS-01..ABS-12 Acceptance Matrix (Gate ABS-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` — **25 passed /
2 subtests** (re-verified live 2026-12-15). Semantic contract: D5.

| ID | Scenario | Test(s) | Result | Key evidence |
|---|---|---|---|---|
| ABS-01 | `default` on missing value | `test_abs_01_default_on_missing_returns_fallback` | PASS | accepted fallback returned |
| ABS-02 | `default` on present value | `test_abs_02_default_on_present_retains_original` | PASS | original retained |
| ABS-03 | `default` on null | `test_abs_03_default_on_null_is_explicit` | PASS | explicit contract behaviour (no silent substitution) |
| ABS-04 | `default` on empty | `test_abs_04_default_on_empty_retains_empty` | PASS | explicit contract behaviour (retains empty) |
| ABS-05 | `default` on refused value | `test_abs_05_default_on_governance_refusal_preserves_refusal`; `test_abs_05_root_refusal_never_becomes_default` | PASS | refusal preserved; never converted to fallback (commission §8.4 safety rule) |
| ABS-06 | `exists` on present value | `test_abs_06_exists_on_present_true` | PASS | true |
| ABS-07 | `exists` on missing value | `test_abs_07_exists_on_missing_false` | PASS | false |
| ABS-08 | `exists` on refused value | `test_abs_08_exists_on_refused_preserves_refusal` | PASS | refusal preserved; no prohibited-existence disclosure |
| ABS-09 | Operational retrieval failure ≠ absence | `test_abs_09_unknown_scope_is_failure_not_absence`; `test_abs_09_backend_failure_is_failure_not_absence` | PASS | unknown scope / backend failure stay explicit failures |
| ABS-10 | Filter chain | `test_abs_10_chain_order_after_default` | PASS | declared order preserved after `default` |
| ABS-11 | Typed fallback | `test_abs_11_typed_numeric_fallback` | PASS | type contract honoured |
| ABS-12 | Replay | `test_abs_12_replay_identical_event_ids` | PASS | absence decision attributable; identical event ids |

Additional absence conformance (beyond the ABS matrix): whole-marker typed absence
carriage (`test_missing_whole_marker_typed_none_carriage`), embedded-marker loud failure
(`test_missing_embedded_marker_fails_loudly`), unsupported filter on missing fails
(`test_unsupported_filter_on_missing_fails`), `default` arity failures
(`test_default_arity_failures`), stored-null ≠ missing
(`test_stored_null_reads_as_null_not_missing`).

## RC-WS3C-1 closure posture

Per the acceptance disposition §3, RC-WS3C-1 may be **recommended for closure** only when
both filters execute through the canonical WS3-C chain, absence semantics are accepted,
invalid inputs fail explicitly, governance refusal remains distinct from absence,
fixtures and System Probe end-to-end tests pass, and provenance/replay evidence is
retained. All conditions above are evidenced; the closure recommendation is recorded in
D17/D18 for **Authority determination** — the Executor does not self-certify closure.
# WS3-D D11 — OUT-01..OUT-18 and OUT-B01..OUT-B18 Acceptance Matrices (Gate OUT-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_scena_output_realisation.py` — **46 passed**
(re-verified live 2026-12-15). All results through the canonical runtime output path
(`authored_value` binding source delegating to the unchanged WS3-A/WS3-C contract; no
second resolver).

## 1. Commission matrix OUT-01..OUT-18

| ID | Scenario | Test(s) / evidence | Result |
|---|---|---|---|
| OUT-01 | Literal output | `test_literal_output_resolves_and_terminates`; fd01 | PASS |
| OUT-02 | `inputs.*` output | `test_out_b05_input_output_resolved` | PASS |
| OUT-03 | `stages.*` output | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-04 | `joins.*` output | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| OUT-05 | `memory.*` output | fd06/fd07 lowering + `test_run_level_retrieval_transformed_into_tool`; governance via `test_memory_scopes_normalised_through_full_pipeline` | PASS |
| OUT-06 | Transformed value | `test_out_b09_transformation_chain_honoured`; fd05 | PASS |
| OUT-07 | Structured value | `test_out_b12_structured_output_preserves_type`; fd03 | PASS |
| OUT-08 | Missing reference | `test_out_b10_missing_reference_fails_loud_no_output_stage`; fd10 | PASS |
| OUT-09 | Restricted reference | `test_governance_refusal_never_becomes_output` | PASS |
| OUT-10 | Failed/late participant not exposed | `test_out_b07_...eligible_population_only` (eligible population only) | PASS |
| OUT-11 | CLI execution | OUTPUTS block via `chord run --output text`; envelope `outputs` via `chorais run` (D8; probe `ws3d_ob_cli_probe.py`) | PASS |
| OUT-12 | Programmatic execution | same underlying resolved-output contract; `chorais run` JSON envelope fields | PASS |
| OUT-13 | Repeat execution | `test_abs_12_replay_identical_event_ids` (event-id replay discipline extends to output resolution) | PASS |
| OUT-14 | Output without memory write | `test_out_b15_out_14_memory_persisted_without_slot_no_persistence`; `test_json_additive_outputs_no_memory_write_key` | PASS |
| OUT-15 | Memory write without output | `test_output_without_slot_never_persists` (slot-pairing required for any write synthesis) | PASS |
| OUT-16 | Structured CLI mode | `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs`; `chord run --output json/yaml` | PASS |
| OUT-17 | Human-readable CLI mode | `test_text_block_authored_order_and_values`; `chord run --output text` | PASS |
| OUT-18 | Output failure ≠ false success | `test_failures_when_terminal_stage_missing`; `test_json_failures_reported_with_code`; `test_text_block_failure_marker_with_code_no_disclosure` | PASS |

## 2. Determination matrix OUT-B01..OUT-B18 (Option B ratification)

| ID | Requirement | Test(s) / evidence | Result |
|---|---|---|---|
| OUT-B01 | Scena-level output declaration parses | FD corpus parse/lower round-trips (`test_fd_ac_01_02_03_05_...`); fd01–fd05 | PASS |
| OUT-B02 | Output survives AST, IR and EffectiveIR | `test_out_b02_scena_outputs_metadata_carriage`; `test_out_b02_synthesized_terminal_stage_shape`; `test_out_b02_output_bindings_shapes` | PASS |
| OUT-B03 | Existing assembly output unchanged | `test_assembly_conflict_fails_loud`; `test_no_outputs_source_lowered_unchanged` | PASS |
| OUT-B04 | Literal output returned correctly | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-B05 | `inputs.*` output resolves | `test_out_b05_input_output_resolved` | PASS |
| OUT-B06 | `stages.*` output resolves | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-B07 | `joins.*` exposes only eligible results | `test_out_b07_join_selected_output_eligible_population_only` | PASS |
| OUT-B08 | `memory.*` output respects governance | `test_memory_scopes_normalised_through_full_pipeline` (EBC-1A scope-keyed normalisation); fd06/fd07 | PASS |
| OUT-B09 | WS3-C transformation chain honoured | `test_out_b09_transformation_chain_honoured` | PASS |
| OUT-B10 | Missing reference fails explicitly | `test_out_b10_missing_reference_fails_loud_no_output_stage` | PASS |
| OUT-B11 | Refused value not disclosed | `test_governance_refusal_never_becomes_output` | PASS |
| OUT-B12 | Structured output preserves type | `test_out_b12_structured_output_preserves_type` | PASS |
| OUT-B13 | Human-readable CLI output correct | `test_text_block_authored_order_and_values` (D8) | PASS |
| OUT-B14 | Full canonical envelope available | `test_ob_15_no_declared_outputs_byte_identical`; envelope shape unchanged (D8) | PASS |
| OUT-B15 | Output does not persist automatically | `test_out_b15_out_14_memory_persisted_without_slot_no_persistence` | PASS |
| OUT-B16 | Memory write does not publish automatically | `test_fallback_excludes_synthesized_memory_write_keys`; `test_resolved_values_and_memory_write_exclusion` | PASS |
| OUT-B17 | Provenance and replay attributable | D15 (binding-event provenance; `test_abs_12_replay_identical_event_ids`) | PASS |
| OUT-B18 | Existing sanity and regression suites pass | sanity 138/138 (re-verified 2026-12-15); regression 10,499/12/0 (D16) | PASS |

## Gate determination

Gate OUT-A: **SATISFIED** — the declared value is actually resolved, authorised and
returned through the canonical runtime. Lowering-level guards (nested markers, terminal
collision, metadata clobber, cyclic graph) are additionally enforced fail-loud
(`test_nested_marker_in_collection_fails_loud` etc.).
# WS3-D D12 — System Probe End-to-End Evidence (SP-D1..SP-D6, Gate WS3-D7)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D7: SATISFIED** within the accepted implementation scope. The existing System
Probe (four operations: `system_name`, `greet`, `read_fixture`, `delayed_echo`) remains
the conformance instrument; no probe modification was made (fixtures trace to the
unchanged `probe@0.1.0` provider — FD-AC-07).

## 2. Evidence instrument

- **Recorded probe scripts** (linked and existence-asserted by FD-AC-07 in
  `tests/unit/test_ws3d_fixture_corpus_fd.py`): `probes/ws3d_p1p2_probe.py` (P1: slot-paired
  declared output → governed `memory_write` → resolved value persisted to the SQLite KV
  store; P2: host-style entry-terminal scena with declared outputs consuming
  `inputs.query` at the synthesized output stage) and `probes/ws3d_ob_cli_probe.py`
  (CLI-level SP-OB evidence through real System Probe executions).
- **Runtime-pathway unit equivalents** (`tests/unit/test_sqlite_scope_backend_d3.py`,
  `test_ws3d_scena_output_realisation.py`) execute Chord-authored compositions through
  the canonical runtime and the plugin invocation bridge.

## 3. Scenario disposition

| ID | Scenario | Evidence | Result |
|---|---|---|---|
| SP-D1 | Store and retrieve; persist `greet` output; new execution retrieves and returns it as composition output | P1 probe (governed write of the resolved value to SQLite KV); `test_value_persists_across_backend_reopen` + `test_continuity_across_three_generations`; retrieval → declared output per fd06/fd07 forms | PASS |
| SP-D2 | Join results to output (A/B/C `delayed_echo`, `quorum_2`, eligible selected results published) | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| SP-D3 | Memory → tool (retrieved value + existing WS3-C filter → `greet`) | `test_run_level_retrieval_transformed_into_tool` (actual subprocess consumption) | PASS |
| SP-D4 | Governance refusal (prohibited retrieval; no restricted value reaches tool or output) | `test_mem_06_refusal_skips_adapter`; `test_abs_05_root_refusal_never_becomes_default`; `test_governance_refusal_never_becomes_output` | PASS |
| SP-D5 | Missing memory with `default` (fallback published as output) | `test_abs_01_default_on_missing_returns_fallback`; fd08; `test_run_level_missing_memory_key_fails_before_subprocess` (no-default negative: failure precedes the subprocess) | PASS |
| SP-D6 | Structured output (canonical runtime + CLI and programmatic representations) | `test_out_b12_structured_output_preserves_type`; `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs`; SP-OB probe | PASS |

## 4. Chord-authored provenance

Every scenario originates from Chord-authored compositions (fd01–fd14 fixtures plus the
probe scripts' embedded compositions). Direct memory-backend or Python-only tests are
used only as supplementary persistence-layer evidence (MEM-03/12 reopen semantics), not
as substitutes for the Chord-authored pathway.

## 5. Scope note

SP evidence was captured during the D3–D5 implementation sessions and recorded under
this work item; the probe scripts remain linked and existence-asserted by FD-AC-07 so
the evidence chain cannot silently decay. No claim of new probe operations is made.
# WS3-D D13 — Chord Fixture and Sanity Report (Gate WS3-D9)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D9: SATISFIED.** `scripts/chord-sanity-all` re-verified live 2026-12-15:
**138/138 files pass** (corpus grew 124 → 138 under WS3-D). All intended fixtures are
discovered (`test_fd_ac_04_sanity_checker_discovers_every_fixture`); no fixture is
silently omitted; no unexpected successes.

## 2. Fixture corpus (tests/fixtures/runtime/ws3d/)

| Fixture | Covers |
|---|---|
| fd01_scena_output_literal.chord | single literal declared output |
| fd02_scena_output_multiple.chord | multiple outputs, authored order |
| fd03_scena_output_structured.chord | structured output value |
| fd04_scena_output_join_selected.chord | join-selected output (eligible population) |
| fd05_scena_output_transformed.chord | WS3-C transformed output |
| fd06_memory_write_output_pairing.chord | slot-paired memory write + output (the only write-synthesising fixture) |
| fd07_memory_read_transformed.chord | `memory.session.note \| upper` read → transformation |
| fd08_memory_default_missing.chord | `default` on missing memory value |
| fd09_memory_exists_check.chord | `exists` check |
| fd10_missing_output_reference.chord | missing declared-output reference (negative) |
| fd11_negative_nested_marker_output.chord | nested marker in collection fails loud at lowering |
| fd12_negative_terminal_stage_collision.chord | terminal-stage id collision fails loud |
| fd13_negative_metadata_clobber.chord | metadata clobber fails loud |
| fd14_negative_cyclic_no_sink.chord | cyclic stage graph / no sink fails loud |

## 3. Corpus verification (FD-AC-01..09)

`tests/unit/test_ws3d_fixture_corpus_fd.py` — **7 passed / 21 subtests**
(re-verified live 2026-12-15):

- FD-AC-01/02/03/05: fixtures parse, lower, and preserve output names in authored order.
- FD-AC-04: the sanity checker discovers every fixture.
- FD-AC-06: runtime negatives have executable tests.
- FD-AC-07: System Probe evidence scripts remain linked; provider pin `probe@0.1.0` unchanged.
- FD-AC-08: lowering negatives (fd11–fd14) fail loud **at the `chord_to_scena`/bootstrap
  layer** — these are sanity-positive round-trips by design (sanity `@expect_ir_error`
  applies at the FileIR layer only), enforced by executable tests, not silent skips.
- FD-AC-09: **no unauthorised parser change** — owns the live parser pin
  (`dbaaa60f…` baseline move with Section 5 attribution recorded in the D5 commit).

fd07–fd09 declare no outputs; their scena `outputs` metadata is intentionally absent
(verified by the corpus test) — memory read fixtures must not imply output publication.

## 4. Existing corpus integrity

The pre-existing 124-fixture corpus remains green (contained in the 138 total). No
fixture was modified merely to pass; no unsupported syntax was introduced for readability.
# WS3-D D14 — Documentation Designator Matrix Updates (Gate WS3-D10)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D10: SATISFIED.** All three additive designator matrices updated; no
complete tutorial generation; the future docs-examples skill remains unimplemented;
ECOS-J remains the future documentation owner.

## 2. Updates (all additive)

### docs/examples-matrix.md — DOC-EX-041..049 (new WS3-D family section)

| Designator | Content | Fixture / evidence | Status |
|---|---|---|---|
| DOC-EX-041 | Memory write / slot-pairing (fd06) | fd06 | READY-FOR-GENERATION |
| DOC-EX-042 | Cross-execution retrieval (fd07 + `test_sqlite_scope_backend_d3.py`) | fd07 | READY-FOR-GENERATION |
| DOC-EX-043 | Missing-value negative (fd10 + fd08) | fd10, fd08 | READY-FOR-GENERATION |
| DOC-EX-044 | `default` on missing (fd08) | fd08 | READY-FOR-GENERATION |
| DOC-EX-045 | `exists` (fd09) | fd09 | READY-FOR-GENERATION |
| DOC-EX-046 | Declared output: literal / multiple / structured (fd01–fd03) | fd01–fd03 | READY-FOR-GENERATION |
| DOC-EX-047 | Transformed + join-selected output (fd04/fd05) | fd04, fd05 | READY-FOR-GENERATION |
| DOC-EX-048 | CLI OUTPUTS block (OB gates) | reporter + envelope surfaces | READY-FOR-GENERATION |
| DOC-EX-049 | Governance-refusal-at-output negative | **fixture reference explicitly UNRECORDED** — refusal evidence is executor-level; RC-WS3A-2 notes there is no authored governance syntax; flagged for generation time, not fabricated | EVIDENCE-PENDING |

Index rows, cross-reference rows (WS3-D family line; WT/TUT consumption lines) and the
Summary (48 READY-FOR-GENERATION / 1 EVIDENCE-PENDING / 49 total) and corpus-status line
(sanity 138/138, 2026-12-15 WS3-D gate; unit 10,499/12/0) updated.

### docs/walkthrough-matrix.md

- **DOC-WT-005 promoted** from EVIDENCE-PENDING placeholder to R4 READY-FOR-GENERATION
  (full record rewritten with realised evidence; retains the warning that
  `tests/fixtures/scena/memory.chord` predates WS3-D).
- **DOC-WT-008** added (publishing declared outputs) and **DOC-WT-009** added (memory
  persistence workflow) after WT-007.
- Index, cross-refs, Summary (7 READY-FOR-GENERATION / 1 EVIDENCE-PENDING / 9 total),
  corpus line updated.

### docs/tutorials-matrix.md

- **DOC-TUT-006 promoted** from EVIDENCE-PENDING to R4 READY-FOR-GENERATION (full record
  rewritten).
- **DOC-TUT-011** added (memory/persistence/output developer journey) after TUT-010.
- DM-D6 header note updated (WS3-D placeholders promoted additively; remaining
  EVIDENCE-PENDING: WS-5, WS-6/Lattice, MCP); cross-refs and Summary (9 READY-FOR-GENERATION
  / 2 EVIDENCE-PENDING / 11 total) updated.

## 3. Record reconciliation

Verified record counts: 49 EX / 9 WT / 11 TUT; index tables reconcile with body records
(EX 57 = 49 index + 8 cross-ref; WT 17; TUT 21). Existing designators were not renumbered;
all earlier WS3-C designators preserved.
# WS3-D D15 — Governance, Provenance and Replay Report (Gate WS3-D8)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D8: SATISFIED.** Memory retrieval, transformation and composition output
create no route around existing governance. A value refused at retrieval remains refused
at transformation and output; no output formatter restores or reveals a prohibited value.

## 2. Governance preservation

| Requirement | Evidence |
|---|---|
| Governance before consumption (root check → operation governance → resolution → chain) | D2 §3; unchanged WS3-A ordering; `test_mem_06_refusal_skips_adapter` |
| Refusal distinct from absence (structural: refusal raises before any absence outcome exists) | `test_abs_05_root_refusal_never_becomes_default`; `test_governance_refusal_never_becomes_output` |
| Refusal preserved through `default`/`exists` | ABS-05, ABS-08 (D10) |
| Prohibited values never disclosed through the CLI | `test_text_block_failure_marker_with_code_no_disclosure` (code only, no value) |
| Read/write admission, scope restrictions, canonical scopes only | `test_supports_canonical_scopes_only`; `test_unknown_scope_adapter_refusal`; `test_scope_isolation_same_key` |
| Postflight sanitisation shared with `memory_read` | `_memory_postflight_payload` consumed unchanged (D2 §5) |
| Reserved-key protection | `test_fallback_excludes_synthesized_memory_write_keys`; `test_resolved_values_and_memory_write_exclusion` |
| No governance bypass via output publication | `test_governance_refusal_never_becomes_output`; refused outputs render as attributable failure status only (OB-14) |

## 3. Provenance

- Binding-event provenance discipline (WS3-A/B/C contract, unchanged shape) extends to
  memory reference resolution and declared-output resolution: source, scope, key and
  operation attribution ride the existing `binding_*` evidence events.
- Memory records carry source attribution on write/read
  (`test_scalar_round_trip_value_mode_and_records`); transformation lineage remains
  WS3-C's (`authored_marker` + `transformation` blocks).
- Output values carry authored-name ordering provenance
  (`test_authored_order_from_parsed_source`); synthesized `_<name>_memory_write` keys are
  never presented (provenance of what is *not* output is equally explicit).

## 4. Replay

- `test_abs_12_replay_identical_event_ids` — absence decisions produce identical event
  ids across repeat runs.
- Output resolution is deterministic over authored declarations
  (`test_authored_order_from_parsed_source`; slot names sorted for determinism at lowering —
  `test_slot_names_sorted_for_determinism`).
- Scope note: replay evidence here establishes determinism of the WS3-D decision events
  within the existing replay contract; cross-process replay fidelity remains governed by
  the pre-existing replay machinery and was not re-baselined under WS3-D.

## 5. Failure typing

Missing ≠ null ≠ empty ≠ refused ≠ failed (D5 §2); operational failures never masquerade
as absence (ABS-09); failed/late participants are never exposed as selected outputs
(OUT-10); output failures are reported with attributable codes and never rendered as
successful values (OUT-18, OB-13/14).
# WS3-D D16 — Regression and Interim XM8 Ledger (Gate WS3-D11)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D11: SATISFIED.** Full regression green; interim XM8 ledger reconciled by
exact path and digest; zero unexplained drift; manifest unchanged; consolidated re-freeze
remains deferred.

## 2. Regression

| Suite | Result | Source |
|---|---|---|
| Full unit regression (D5 close) | **10,499 passed / 12 skipped / 0 failed** | `/tmp/ws3d-d5-regression-final.log` (recorded 2026-12-15, D5 session) |
| WS3-D focus suites (re-verified live 2026-12-15) | `test_ws3d_memory_absence_realisation.py` 25/2 subtests; `test_sqlite_scope_backend_d3.py` 23; `test_ws3d_scena_output_realisation.py` 46; `test_ws3d_fixture_corpus_fd.py` 7/21 subtests — **combined 101 passed / 23 subtests** | this session |
| Chord sanity | **138/138** (124 → 138 under WS3-D) | re-verified live 2026-12-15 |

Baseline movement: 10,398 (accepted WS3-C end-state) → 10,499, fully accounted for by
additive WS3-D suites; zero failures; the 12 skips are the pre-existing accepted set.
The RC-WS3C-3 legacy non-unit population remains **accepted drift** per the acceptance
disposition — triage destination, not addressed here.

## 3. Interim XM8 ledger

Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`.

| Gate record | Location | Content |
|---|---|---|
| WS3-D-G1 (D2+D4 executor realisation) | ~L500 (2026-12-14) | pre-edit digests for D2/D4 pinned surfaces; 14 discrepancies identical to the accepted WS3-C set |
| WS3-D-G2 (D3 persistence + run-level retrieval) | ~L530 (2026-12-14) | D3 baseline and reconciliation |
| WS3-D-G3 pre-implementation (D5) | ~L589 (2026-12-14) | pre-edit digests before D5 modifications |
| WS3-D-G3 close-out (D5) | EOF (2026-12-15) | resulting digests for the 4 modified pinned surfaces: `chord_to_scena` `fc3ec616…`, `chord/cli` `7398fc7c…`, `stage_executor` `86f6dd2a…`, `scena/ast` `3363393a…`; `ir/types.py` + `ChordVisitor.py` confirmed unchanged (`1bf01268…`, `d75fff33…`); parser close-out (`ChordParser.py` → `dbaaa60f…`, `ChordLexer` unchanged `cfc9c0c6…`, companions `chord.ebnf` `dfbcfd73…`, `Chord.g4` `bdd3f557…`, `ast_model_v2.json` `efcd4ed4…`, `ast_model_v2.py` `5494e67a…`) |

## 4. Lockdown reconciliation

Final lockdown run: **18 failed / 3 passed / 385 subtests** — all 18 discrepancies
individually attributed by exact path and digest:

- 14 carried WS3-C attributions (unchanged from the accepted set).
- 4 new D5 attributions: `ir/types.py`, `ChordVisitor.py`, `chord_to_scena.py`, `chord/cli`.
- Zero unexplained drift. Lockdown manifest digest **unchanged** (`c29c6aeb…`); no
  manifest modification; no re-freeze (deferred until WS-3 completion).

Unpinned but changed surfaces were recorded in the ledger's "changed but unpinned" table
(`scena_output_lowering` `bbb434d0…`; `test_runner/cli` `e7578527…`; `chorais/cli/main`
`d85f8f43…` pre `c060900c…`; `scena_merge` `ace1943b…` pre `fbc00153…`). All digests were
verified live via `shasum -a 256` before recording.
# WS3-D D17 — Residual Concerns and Successor Routing

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Per commission §22 (D17), this report records residual concerns and successor routing
for Authority disposition. **The Executor does not close, route or prioritise; it
records.** Existing authoritative identifiers are preserved; the MVP residual-concerns
register (`.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`) should be
updated additively once the Authority accepts these entries.

## RC-WS3C-1 — `default` / `exists` (realised by WS3-D; closure recommendation)

- **Status:** OPEN → **recommended for closure** by the Authority. Realised under this
  commission (D5): both filters execute through the canonical WS3-C chain with accepted
  absence semantics; invalid inputs fail explicitly; governance refusal remains distinct
  from absence; fixtures fd08/fd09 pass; System Probe end-to-end and provenance/replay
  evidence retained.
- **Closure evidence:** D5 + D10 (ABS-01..12), D9, D12.
- The binding-safety rule (refusal never becomes a default) is structurally enforced and
  test-verified.

## RC-WS3A-2 — binding-root permission authoring (unchanged)

- **Status:** OPEN. No authored governance syntax exists in Chord for declaring
  binding-root permissions; WS3-D governance-refusal evidence is therefore executor-level
  (prohibition configured outside Chord source). Also affects DOC-EX-049 (no dedicated
  authored refusal fixture — matrix deliberately marks the fixture reference UNRECORDED).
- **Owner/Destination:** MVP-GOV1-01 (unchanged per the acceptance disposition routing
  matrix); review dependency for any successor authoring-phase commission.

## RC-WS3C-3 — legacy non-unit test population (unchanged)

- **Status:** OPEN, separate triage. Accepted drift per the acceptance disposition;
  39 failures + 1 error outside the unit-regression scope. Triaged population and owners
  per that disposition §5. Not addressed under WS3-D.

## RC-WS3C-2 — quoted filter arguments (unchanged)

- **Status:** OPEN, deferred to Chord language evolution. No change under WS3-D.

## WS3-D-scoped residuals (new, for Authority disposition)

1. **DOC-EX-049 dedicated refusal fixture:** no authored governance syntax (RC-WS3A-2)
   means refusal-at-output evidence cannot be a Chord-authored fixture today; recorded
   UNRECORDED in the matrix, flagged for generation time.
2. **Legacy metadata-embedded memory values** (`{"session": "rw"}` → normalised slot
   shape, EBC-1A): accepted normalisation contract; consumers relying on the raw legacy
   shape should be reviewed at the next memory-surface touchpoint.
3. **AL3WP3 tolerant metadata read:** the pipeline may present scena-shaped stubs
   without `.metadata`; `chord/test_runner/cli.py` reads metadata tolerantly
   (`getattr(..., None)`). Recorded as an accepted robustness contract.
4. **Parser-pin baseline move:** fa/fb/fc ac_08 pins moved to the `dbaaa60f…` baseline
   with Section 5 attribution (ratified parser change); FD-AC-09 owns the live pin. The
   Row 4 manifest pin (`6345a102…`) remains separate and was never re-fixed.
5. **WS1 memory_scopes shape update:** the accepted normalised (scope-keyed slot) shape
   replaced the legacy shape; any downstream WS1 consumers should re-verify against the
   normalised contract.
6. **Two CLI presentation fixes** applied during D5 (both recorded in commit `12e9ceee`);
   no CLI contract change beyond the addendum's bounded presentation scope.

## Successor routing

- **WS3-D → WS-3 line closure:** with D2–D5 realised, the WS-3 data-flow line (A/B/C/D)
  has delivered its principal capabilities; the XM8 consolidated re-freeze is the
  remaining WS-3-closure obligation (deferred, per commission §19).
- **WS-5 (persona/cognition):** NOT OPENED; no dependencies created.
- **ECOS-J:** remains the future documentation owner; docs-examples skill unimplemented.
- **RC-WS3C-3 triage** and the **XM8 consolidated re-freeze** are the natural next
  maintenance commissions; neither is authorised by this workstream.
# WS3-D D18 — Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## Recommendation

**PASS WITH RESIDUAL CONCERNS.**

The Executor recommends the Authority accept WS3-D implementation as complete within its
authorised scope. **The Executor does not self-certify WS3-D closure** (commission §24);
closure requires an Authority disposition.

## Acceptance-gate determination

| Gate | Requirement | Determination | Evidence |
|---|---|---|---|
| WS3-D0 | Opening architecture and authority verified | PASS WITH CONDITIONS | D1 opening record; conditions discharged by the Option B determination |
| WS3-D1 | Memory governance | SATISFIED | D2 (MVP-GOV1-01 consumed; no competing admission) |
| WS3-D2 | `memory.` references | SATISFIED | D3 (`memory.<scope>.<key>[.field…]` via the WS3-A resolver; no second resolver) |
| WS3-D3 | Cross-execution persistence | SATISFIED | D4 (opt-in SQLite reopen/continuity evidence; commit `350b75be`) |
| WS3-D4 | `default`/`exists` | SATISFIED | D5 + D10 (ABS-01..12; RC-WS3C-1 realised) |
| WS3-D5 | Canonical composition output | SATISFIED | D7 + D11 (Option B; OUT-B01..18; no frozen-contract change) |
| WS3-D6 | CLI and programmatic presentation | SATISFIED | D8 (both CLI commands; OUTPUTS block; OB-15 byte-identity) |
| WS3-D7 | System Probe end-to-end evidence | SATISFIED | D12 (SP-D1..D6; probe scripts linked by FD-AC-07) |
| WS3-D8 | Provenance, replay and type integrity | SATISFIED | D15 |
| WS3-D9 | Chord fixture corpus | SATISFIED | D13 (fd01–fd14; sanity 138/138 re-verified live 2026-12-15) |
| WS3-D10 | Documentation matrices | SATISFIED | D14 (EX-041..049, WT-005 promotion, WT-008/009, TUT-006 promotion, TUT-011) |
| WS3-D11 | Regression and XM8 reconciliation | SATISFIED | D16 (10,499/12/0; 18/3/385 lockdown, all attributed; manifest unchanged) |

## Commission §24 required identifications

- **Memory realisation level:** **R4 RUNTIME-REALISED** (governed write/read through the
  canonical adapter + governance; MEM-01..14). No separate R5 end-user parity
  determination is made by the Executor.
- **Cross-execution persistence status:** realised via opt-in `SQLiteMemoryBackend`;
  `InMemoryBackend` remains the default; selection fail-closed (D4).
- **`default`/`exists` status:** realised with the accepted absence model; RC-WS3C-1
  recommended for closure (D17) — Authority determination required.
- **Composition-output status:** realised at **R4** via ratified Option B (scena-level
  declaration → lowering → terminal `output_bindings` → `authored_value` source).
- **CLI output status:** OUTPUTS block (`chord run --output text`) + additive envelope
  fields (`chorais run`); always visible, trace-independent (addendum gates OB-G1..G8).
- **Programmatic output status:** same canonical contract; JSON/YAML structured modes;
  frozen `RuntimeResult` shape unchanged.
- **System Probe evidence:** SP-D1..D6 from Chord-authored compositions; no probe
  modification (D12).
- **Governance and replay status:** MVP-GOV1-01 preserved; refusal never converted to
  fallback or disclosed; replay-stable decision events (D15).
- **Chord fixture status:** fd01–fd14; FD-AC-01..09; sanity 138/138 (D13).
- **Documentation-matrix status:** 49 EX / 9 WT / 11 TUT; 1 EX designator
  EVIDENCE-PENDING (EX-049, no authored refusal syntax — RC-WS3A-2) (D14).
- **Interim XM8 status:** 18 discrepancies, all attributed (14 WS3-C + 4 D5); zero
  unexplained; manifest unchanged; re-freeze deferred (D16).
- **Remaining Authority decisions:** RC-WS3C-1 closure; residual items in D17 §"WS3-D
  residuals"; XM8 consolidated re-freeze timing; RC-WS3C-3 triage commissioning.

## Deviations and session disclosures

All disclosed items are recorded in D17: AL3WP3 tolerant metadata read; WS1
memory_scopes normalised shape; parser-pin baseline move (ratified Option B parser
change, Section 5 attribution, FD-AC-09 live pin); replay-path determinism scope note
(D15 §4); two bounded CLI presentation fixes. No stop condition was triggered; no
excluded surface was modified; no remote push was performed.
# WS3-D D2 — Memory Governance and Admission Report (Gate WS3-D1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D1: SATISFIED.** Memory access is operational through the existing governed
contracts. No competing admission mechanism was introduced; no memory architecture
was created.

## 2. Architecture consumed (not replaced)

Per the opening record (D1) §2.1 opening decision, WS3-D binds the `memory.` root to the
**canonical runtime memory stack** — the already-governed, already-live path:

| Component | Surface | Status |
|---|---|---|
| Adapter | `DefaultMemoryAdapter` over `InMemoryBackend` / opt-in `SQLiteMemoryBackend` | consumed unchanged |
| Governance | `chorais/runtime/memory_governance.py` (scope allowlist/denylist, sensitive-pattern checks, redaction, rate limits, retention) | consumed unchanged (XM8-pinned; digest preserved this commission) |
| Execution pathway | `_memory_operation` / `_invoke_memory_adapter` (`stage_executor.py`), incl. postflight sanitisation and memory-counter increments | consumed unchanged |
| Hub/provider estate (`chorais/memory/`) | untouched; remains authoritative for its own consumers | no bridge created |

## 3. Governance-before-consumption ordering

For every `memory.` reference consumption (WS3-D2) and every slot-paired memory write
(WS3-D5 lowering), the MVP-GOV1-01 ordering is preserved:

1. WS3-A root governance check on the `memory.` reference (unchanged locus).
2. Governance evaluation of the memory operation (read or write) through
   `memory_governance.py` — refusal **skips the adapter entirely**
   (`test_mem_06_refusal_skips_adapter`).
3. Only post-governance does resolution/retrieval proceed, feeding the unchanged
   WS3-C transformation chain.

Evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed / 2 subtests,
re-verified 2026-12-15): `test_mem_06_refusal_skips_adapter`,
`test_abs_05_default_on_governance_refusal_preserves_refusal`,
`test_abs_05_root_refusal_never_becomes_default`, `test_abs_08_exists_on_refused_preserves_refusal`,
`test_unknown_scope_adapter_refusal`, `test_supports_canonical_scopes_only`.

## 4. Admission semantics established

- **Scope admission:** only canonical scopes are accepted
  (`test_supports_canonical_scopes_only`); unknown scopes fail loudly at the adapter
  (`test_unknown_scope_adapter_refusal`) and are **never** treated as absence (ABS-09).
- **Scope-keyed normalisation (EBC-1A):** slot-declared memory scopes are normalised to
  the accepted slot shape in `chorais/scena/ast.py` (a root-cause fix for memory write
  governance, committed in `12e9ceee`); legacy metadata-embedded memory values
  (e.g. `{"session": "rw"}`) normalise to the same slot shape — accepted contract
  (`test_memory_scopes_normalised_through_full_pipeline`, `test_null_scope_falls_back_to_session`,
  `test_defaults_session_scope_writable`, `test_explicit_scope`, `test_writable_false`).
- **Write admission:** memory writes are synthesised **only** for slot-paired declared
  outputs; an output without a paired slot never persists
  (`test_output_without_slot_never_persists`, `test_memory_write_binding_lowered_for_slot_paired_output`).
- **Retrieval without write:** read-only retrieval leaves no mutation
  (`test_mem_13_retrieval_without_write_does_not_mutate`,
  `test_retrieval_without_write_leaves_no_mutation`).

## 5. Prohibited-value protection

- A governance refusal raises **before** any absence outcome is produced, so refusal can
  never be converted into a `default` fallback value (commission §8.4 safety rule —
  structurally enforced, verified by ABS-05 tests).
- Memory postflight sanitisation (shared with `memory_read`) prevents restricted values
  from reaching tool arguments or declared outputs (D15).
- Reserved runtime keys (`__ws3b_join_results__`, `__last_error__`, synthesized
  `_<name>_memory_write` keys) are excluded from output presentation
  (`test_fallback_excludes_synthesized_memory_write_keys`,
  `test_resolved_values_and_memory_write_exclusion`).

## 6. Unauthorised-surface confirmation

`chorais/runtime/memory_governance.py` and `chorais/runtime/memory_adapter.py` are XM8-pinned
surfaces: digests recorded in the interim ledger (G1/G2/G3 gate records) and confirmed
unchanged at the G3 close-out. No new memory namespace doctrine was introduced.
# WS3-D D3 — `memory.` Reference Realisation Report (Gate WS3-D2)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D2: SATISFIED.** A Chord-authored `memory.` reference retrieves and consumes
the correct governed value through the accepted WS3-A resolver. No second reference
resolver exists.

## 2. Reference contract

- **Authoring form:** `memory.<scope>.<key>[.<field>...]` — scope, key, optional typed
  field path into the stored value.
- **Resolution locus:** `_ws3d_resolve_memory_reference` (`chorais/runtime/stage_executor.py:2751`),
  dispatched from the unchanged WS3-A resolver branch at `:2729`. The read executes
  through `_memory_operation` in **value mode** — the identical governance, adapter
  invocation, postflight sanitisation and memory-counter path as the live `memory_read`
  binding source.
- **Vocabulary gate lifted:** `memory.` removed from `WS3A_VOCABULARY_ONLY_ROOTS`
  (D1 §2.3); it was the only remaining vocabulary-only root (`error.` was already
  operational — D1 §6 correction 1).
- **Field path:** `test_field_path_hit_preserves_type` / `test_field_path_miss_fails`
  (typed hit preserves type; miss fails explicitly, never empty).
- **Short/ malformed references:** fail with the canonical `binding.reference.unresolved_path`
  diagnostic (`test_short_reference_unresolved_path`).
- **Stored null reads as null, not missing:** `test_stored_null_reads_as_null_not_missing`.

## 3. Absence as a typed outcome

Resolution produces a typed absence outcome (Present / Missing / Null / Empty / Refused /
Failed) instead of a silent `""` fallback (see D5 for the full semantic contract).
A whole-marker missing reference carries the typed absence into the WS3-C chain
(`test_missing_whole_marker_typed_none_carriage`); an embedded missing marker fails
loudly (`test_missing_embedded_marker_fails_loudly`).

## 4. WS3-A/B/C compatibility

- Root governance ordering unchanged: governance precedes resolution precedes
  transformation.
- The same resolved value feeds the unchanged WS3-C filter chain
  (`test_fd_memory_references_and_filters_survive_lowering`; fd07 fixture:
  `memory.session.note | upper`).
- Join-result and stage bindings are untouched (`WS3A_VOCABULARY_ONLY_ROOTS` now empty
  of `memory`; WS3-B population unchanged — full regression green, D16).

## 5. Evidence

`tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed / 2 subtests,
re-verified live 2026-12-15) covers the reference contract above; fixtures fd06–fd10
exercise the authored forms; run-level consumption through a real System Probe tool is
proven in `test_run_level_retrieval_transformed_into_tool` and
`test_run_level_missing_memory_key_fails_before_subprocess`
(`tests/unit/test_sqlite_scope_backend_d3.py`, 23 passed).
# WS3-D D4 — Cross-Execution Persistence Evidence (Gate WS3-D3)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D3: SATISFIED.** A value produced in one execution is demonstrably available
through authorised retrieval in a subsequent independent execution. Committed in
`350b75be` ("WS3-D D3: cross-execution memory persistence via opt-in SQLite backend with
fail-closed selection").

## 2. Persistence mechanism (no new backend authored)

- The **existing** `SQLiteMemoryBackend` (`chorais/memory/backends/sqlite_memory.py`,
  tables `memory_entries` + `memory_kv`) is wired as an **opt-in** durable backend.
- `InMemoryBackend` remains the **default** (commission §20; preserves existing
  execution behaviour): `test_default_path_remains_in_memory`.
- Selection is **fail-closed**: unknown backend name fails loudly
  (`test_unknown_backend_name_fails_loudly`); SQLite without a db path fails loudly
  (`test_sqlite_without_db_path_fails_loudly`); db path without backend fails loudly
  (`test_db_path_without_backend_fails_loudly`); db path with a non-SQLite backend fails
  loudly (`test_db_path_with_non_sqlite_backend_fails_loudly`);
  `test_run_chord_file_forwards_backend_kwargs` (wiring veracity).

## 3. Required demonstration (commission §7.1)

| Requirement | Evidence |
|---|---|
| Store a value produced through System Probe | slot-paired declared output lowers a governed `memory_write` binding; resolved (not literal) value persisted to the SQLite KV store (`ws3d_p1p2_probe.py` P1 probe; `test_fd_memory_references_and_filters_survive_lowering`; fd06 fixture) |
| Terminate the execution; start a separate execution | backend close/reopen cycle: `test_value_persists_across_backend_reopen` |
| Retrieve the stored value | `test_scalar_round_trip_value_mode_and_records`; `test_missing_read_maps_to_not_found` (absence preserved across reopen) |
| Verify value identity and provenance | `test_scalar_write_read_roundtrip_types` (type preserved), `test_mapping_value_structure_preserved` (structure preserved), records carry source attribution (`_memory_postflight_payload` sanitisation shared with `memory_read`) |
| Continuity across generations | `test_continuity_across_three_generations` (three sequential independent backend generations) |
| Durable storage / database file | `test_database_file_created_durable` |

A second stage within the same runtime process is **not** relied upon for persistence
claims: every cross-execution test exercises a backend reopen (MEM-03, MEM-12).

## 4. Persistence integrity (commission §7.2)

- Retrieval never mutates: `test_retrieval_without_write_leaves_no_mutation` (MEM-13).
- Scope isolation honoured: `test_scope_isolation_same_key`, `test_key_contains_search_sorted`.
- Absence semantics survive persistence: `test_missing_read_maps_to_not_found`,
  `test_backend_missing_read_raises_keyerror`, `test_empty_key_loud_failures`.
- Delete round-trip: `test_delete_roundtrip`.

## 5. Gate record

XM8 interim ledger gate record **WS3-D-G2** (ledger ~L530, 2026-12-14) records the D3
implementation baseline and drift reconciliation for this gate.
# WS3-D D5 — `default` / `exists` Semantic Contract and Tests (Gate WS3-D4)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

This deliverable realises **RC-WS3C-1** (routed to WS3-D by the acceptance disposition
AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01 §3).

## 1. Determination

**Gate WS3-D4: SATISFIED.** Both filters execute through the existing WS3-C transformation
chain with accepted absence semantics, governance and provenance.

## 2. Absence model (commission §8.1)

The resolver produces a typed absence outcome; the six conditions are **not conflated**:

| Condition | Meaning | Established by |
|---|---|---|
| Present | value exists and is accessible | normal resolution |
| Missing | no value exists at the requested reference | `test_missing_whole_marker_typed_none_carriage`, `test_stored_null_reads_as_null_not_missing` (null ≠ missing) |
| Null | value exists with explicit null value | `test_abs_03_default_on_null_is_explicit`, `test_stored_null_reads_as_null_not_missing` |
| Empty | value exists but is empty string/collection | `test_abs_04_default_on_empty_retains_empty` |
| Refused | governance prohibits access | `test_abs_05_default_on_governance_refusal_preserves_refusal` |
| Failed | retrieval/resolution failed operationally | `test_abs_09_unknown_scope_is_failure_not_absence`, `test_abs_09_backend_failure_is_failure_not_absence` |

Unknown scope and backend failure are **failures, not absence** (ABS-09): they never
reach `default` or `exists` as missing values.

## 3. `default` contract (commission §8.2)

Preferred rule adopted: **`default` applies to an eligible Missing value only.**

| Case | Behaviour | Test |
|---|---|---|
| Missing | accepted fallback returned | `test_abs_01_default_on_missing_returns_fallback` |
| Present | original value retained | `test_abs_02_default_on_present_retains_original` |
| Null | explicit contract behaviour (retains null; no silent substitution) | `test_abs_03_default_on_null_is_explicit` |
| Empty | explicit contract behaviour (retains empty; no substitution) | `test_abs_04_default_on_empty_retains_empty` |
| Refused | **refusal preserved — never becomes the fallback** | `test_abs_05_default_on_governance_refusal_preserves_refusal`, `test_abs_05_root_refusal_never_becomes_default` |
| Failed | failure preserved | ABS-09 pair above |

- **Arity/type validation:** `test_default_arity_failures` (invalid arguments fail explicitly, INT-10 class).
- **Typed fallback:** `test_abs_11_typed_numeric_fallback` (numeric fallback honours the type contract).
- **Chaining:** `test_abs_10_chain_order_after_default` (filters after `default` apply to the
  fallback value in authored order).

## 4. `exists` contract (commission §8.3)

| Case | Behaviour | Test |
|---|---|---|
| Present and authorised | `true` | `test_abs_06_exists_on_present_true` |
| Missing | `false` | `test_abs_07_exists_on_missing_false` |
| Refused | **refusal preserved** — the filter must not reveal prohibited information by indicating existence | `test_abs_08_exists_on_refused_preserves_refusal` |
| Operational failure | explicit failure (not `false`) | ABS-09 pair |

## 5. Mandatory safety rule (commission §8.4)

**A governance refusal SHALL NEVER become a successful default value** — enforced
structurally (refusal raises before any absence outcome is produced) and verified by
`test_abs_05_root_refusal_never_becomes_default` and, at composition-output level,
`test_governance_refusal_never_becomes_output`.

## 6. Provenance and replay

- `test_abs_12_replay_identical_event_ids` — absence decisions are attributable and
  replay-stable (identical event ids across repeat runs).
- Absence events carry the reference metadata; refusal events remain typed as refusals
  (never re-typed as absence) — see D15.

## 7. Executable evidence

`tests/unit/test_ws3d_memory_absence_realisation.py` — **25 passed / 2 subtests**
(re-verified live 2026-12-15). ABS-01..12 all covered; fixtures fd08 (`default` on
missing) and fd09 (`exists`) are parsed, lowered and round-tripped by the FD corpus
(FD-AC-01..09) and enforced at the runtime layer.
# WS3-D D6 — Composition Output Architecture Decision Input

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
**Per:** §3.3 opening gate, §9.4 output authority gate, §22 deliverable D6
**Authority:** figurativelycthulhu
**Executor:** Zed
**Date:** 2026-12-14
**Status:** DECISION INPUT — NO IMPLEMENTATION UNDER ASSUMED AUTHORITY

---

## 1. The decision required

The Authority must determine **how a Chord composition publishes a deliberately selected canonical output value** (OUT-01..OUT-18, Gate WS3-D5, CLI Gate WS3-D6). All three candidate architectures identified in commission §9.3 require either new Chord syntax or a change to a frozen contract. None may be implemented under assumed authority.

## 2. What already exists (constraints on the choice)

| Existing mechanism | Location | Status |
|---|---|---|
| Terminal-stage `output_bindings` resolution (`literal`, `initial_payload`, `accumulated_outputs`, `memory_*` sources) | `stage_executor.py:1344–1364, 1417–1470` | **LIVE** — the runtime resolution half of declarative output already exists |
| Assembly-scoped Chord `output`/`outputs` syntax, lowered to the above | `Chord.g4:814, 987–989`; `assembly_lowering.py:265–316` | LIVE, but assembly-scoped only; v1 restricted to `<node>.output.response` |
| Composition result object | `RuntimeResult` (`runtime_loop.py:129–143`, built `1482–1512`) | **FROZEN** (`api_freeze_manifest.json:56`); canonical form golden-pinned; evidence digests pin its shape |
| Intrinsic tool executor | `api_freeze_manifest.json:26` | **FROZEN** |
| CLI `run` presentation | `chorais/cli/main.py:1040–1075` | Prints the full canonical RuntimeResult as NatosEnvelope JSON; `text`/`yaml` degrade to the same JSON; curated-output filter point at `1054–1062` |

## 3. Options assessed

### Option A — Standard output tool (intrinsic tool capability publishes the result)

- Touches the **frozen `IntrinsicToolExecutor`** → freeze-governance path.
- The published value would land inside `accumulated_outputs` indistinguishable from execution state → **weakest conformance with principle D-7** (canonical output independent of state).
- Requires no language change; CLI could filter it without shape change.

### Option B — Declarative composition-level output (generalise the existing assembly output lowering)

- Reuses the **existing** `output`/`outputs` grammar tokens and the **existing** terminal `output_bindings` runtime path; the change is scoping (permit output declarations at composition/scena level, not only assemblies).
- Requires **new Chord grammar/AST/IR carriage** for the composition-level construct → trips §20 reservation ("New Chord output syntax"). Note the grammar tokens themselves already exist; the reserved surface is the new scena-level AST/IR node and lowering, not new token syntax.
- No result-shape change (frozen `RuntimeResult` untouched — the resolved value lands in the existing output-bindings channel; CLI curated presentation is a presentation-layer filter).
- **Smallest runtime delta; strongest D-7 conformance; fully consistent with the five-root binding model (D-1) and WS3-A/B/C contracts.**

### Option C — Extend frozen `RuntimeResult` with a canonical output field

- Directly modifies a **frozen contract** plus golden-pinned canonical forms plus evidence-digest corpus → heaviest governance impact.
- Conformance is good (true first-class output), but the cost exceeds B for no authoring benefit: authors still need a way to *declare* what to publish, which lands them back at Option A or B for the declaration mechanism.

## 4. Executor recommendation

**Option B**, on the Authority's own stated preference for "the smallest architecture-conformant approach" (§9.3):

1. It generalises an accepted, live mechanism rather than introducing a competing output architecture (D-8).
2. It keeps the value out of state-dump ambiguity (D-7).
3. It composes with everything WS3-D1–D4 deliver: output sources can be `literal`, `inputs.*`, `stages.*`, `joins.*`, `memory.*` and WS3-C-transformed values with zero additional runtime machinery (the `_resolve_bindings` path already supports these).
4. CLI presentation (human-readable + structured modes, OUT-11/16/17) then becomes a bounded presentation-layer integration at the already-identified filter point (`main.py:1054–1062`) — no envelope or result-shape change.

**Suggested decision scope for the Authority, if Option B is selected:**

- Composition-level `output`/`outputs` declaration permitted at scena level (grammar tokens reused; new scena-level AST/IR node + lowering — the exact reserved surface being authorised).
- Allowed output sources per OUT-01..OUT-06; WS3-C chains apply to output values as to any binding.
- D-2/D-3 preserved: output ≠ memory write; memory write ≠ output.
- CLI: bounded curated presentation of the declared output in addition to (not replacing) the full canonical envelope; structured mode preserves type/structure.
- XM8 ledger rows required for `stage_executor.py` (likely), `chord/parser/ast.py`, `chord/ir/builder.py`, `assembly_lowering.py`-adjacent surfaces, plus generated-parser regen if grammar AST fields change; sanity corpus expected to grow from 124.

## 5. If the Authority prefers no language change

A fallback within existing authority is: **no composition-level declaration**; instead document and evidence the assembly-scoped output mechanism as the MVP output contract (R4 for assemblies), and record composition-level declarative output as a residual concern deferred to declared-binding design phase (alongside RC-WS3A-1). This satisfies D-7/D-8 but leaves OUT-01..OUT-06 unachievable at composition level for the MVP and weakens SP-D1/SP-D2 output publication scenarios; it would likely yield **PASS WITH RESIDUAL CONCERNS** rather than full WS3-D acceptance.

## 6. Decision requested

| Determination | Executor request |
|---|---|
| Selected option | A / B / C (Executor recommends **B**) |
| Language surface | If B: authorise the composition-level output declaration (scena-level AST/IR + lowering, existing tokens reused) |
| CLI scope | Bounded curated presentation + structured mode per §4.4 above |
| Fallback | If no language change authorised: assembly-scoped output as MVP contract + residual concern per §5 |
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
# WS3-D D8 — CLI and Programmatic Output Evidence (Gate WS3-D6 + Addendum OB Gates)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Addendum authority: WS3-D-OUTPUT-01 (mandatory always-visible expanded OUTPUTS block).
Implementation: commit `12e9ceee`.

## 1. Determination

**Gate WS3-D6: SATISFIED.** Declared outputs are observable through both CLI commands
from the canonical resolved output contract; structured output is available
programmatically. The frozen `RuntimeResult` shape is unchanged; the canonical envelope
remains available.

## 2. CLI surfaces (existing presentation pathway, both commands reach one contract)

| Command | Surface | Behaviour |
|---|---|---|
| `chord run` | `chord/cli.py` run handler → `run_test_runner_pipeline(output_format=…)` → `chord/test_runner/reporter.py` | `--output text` renders the human-readable **OUTPUTS** block (`_print_outputs_text_block`, `OUTPUTS` / `=======` header, `_render_text_value` indented rendering); `--output json` / `yaml` render declared outputs structured; no declared outputs → canonical runtime JSON as before (`--output` was previously reserved; now consumed — OB-15 byte-identity preserved) |
| `chorais run` | `chorais/cli/main.py` → `_envelope_declared_outputs` (`:76–137`) | Envelope gains additive `outputs` (resolved, authored order) + `outputs_failures` (attributable codes) fields; `None` when no declared outputs (existing envelope unchanged, OB-15); synthesized `_<name>_memory_write` keys never presented; JSON per the existing `--output-format` contract |

Both commands consume the **canonical resolved output values** — neither CLI resolves
references independently (addendum §3; addendum §7 integration boundary).

## 3. Addendum behaviour conformance

| Addendum requirement | Status | Evidence |
|---|---|---|
| OUT-BLOCK-1 always visible, independent of trace/debug/verbosity | SATISFIED — declared outputs are part of the run result, not diagnostics; no trace setting participates in the presentation code path | `test_text_block_authored_order_and_values`, `test_json_additive_outputs_no_memory_write_key`; presentation is unconditional when outputs are declared |
| OUT-BLOCK-2 expanded by default | SATISFIED — block printed without interaction | reporter `_print_outputs_text_block` |
| OUT-BLOCK-4 no declared outputs → existing behaviour | SATISFIED | `test_ob_15_no_declared_outputs_byte_identical` (byte-identical output), `test_no_declared_outputs_returns_none` |
| OUT-BLOCK-5 failure integrity | SATISFIED — explicit failure indication, never an empty success | `test_json_failures_reported_with_code`, `test_failures_when_terminal_stage_missing`, `test_text_block_failure_marker_with_code_no_disclosure` |
| OUT-BLOCK-6 refusal integrity | SATISFIED — refused value not displayed; attributable refusal status only | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` at runtime |
| Authored ordering preserved | SATISFIED | `test_authored_order_from_parsed_source`, `test_text_block_authored_order_and_values` |
| Structured types preserved | SATISFIED | `test_out_b12_structured_output_preserves_type`, `test_yaml_output_parses_with_outputs` |

## 4. Programmatic access

The same underlying resolved-output contract feeds both presentation routes; the full
canonical envelope (including `outputs`/`outputs_failures` in the `chorais run` JSON)
remains available to programmatic consumers. `RuntimeResult`, `to_canonical_dict` and the
NatosEnvelope shape are unchanged (OB-17).

## 5. Executable evidence

- `tests/unit/test_ws3d_scena_output_realisation.py` (46 passed) — OB-15/16/17 classes
  and failure/refusal presentation.
- Probe script `probes/ws3d_ob_cli_probe.py` (work item) — recorded CLI-level end-to-end
  SP-OB evidence via real System Probe executions (D12 / OB-D4).
# WS3-D D9 — MEM-01..MEM-14 Acceptance Matrix (Gate MEM-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed /
2 subtests) and `tests/unit/test_sqlite_scope_backend_d3.py` (23 passed) — re-verified
live 2026-12-15. All results through the canonical governed pathway; no direct
backend-only claim is used where a runtime-pathway test exists.

| ID | Scenario | Test(s) | Result | Key evidence |
|---|---|---|---|---|
| MEM-01 | Authorised write | `test_mem_01_02_write_then_read_round_trip`; slot-paired lowering `test_memory_write_binding_lowered_for_slot_paired_output`; probe P1 | PASS | governed `memory_write` pathway; resolved (not literal) value persisted |
| MEM-02 | Same-execution retrieval | `test_mem_01_02_write_then_read_round_trip`; `test_scalar_round_trip_value_mode_and_records` | PASS | value-mode read through `_memory_operation` |
| MEM-03 | Independent-execution retrieval | `test_value_persists_across_backend_reopen`; `test_continuity_across_three_generations` | PASS | backend close/reopen; three sequential generations |
| MEM-04 | Typed value | `test_scalar_write_read_roundtrip_types`; `test_mapping_value_structure_preserved` | PASS | scalar types and mapping structure preserved |
| MEM-05 | Provenance | `_memory_postflight_payload` sanitisation + records (`test_scalar_round_trip_value_mode_and_records`) | PASS | source and retrieval attributable (D15) |
| MEM-06 | Unauthorised write | `test_mem_06_refusal_skips_adapter` | PASS | governance refusal skips the adapter entirely |
| MEM-07 | Missing memory | `test_missing_read_maps_to_not_found`; `test_backend_missing_read_raises_keyerror`; `test_empty_key_loud_failures` | PASS | explicit absence/failure; never empty string |
| MEM-08 | Replay | `test_abs_12_replay_identical_event_ids` | PASS | identical event ids across repeats |
| MEM-09 | Read refusal | `test_abs_05_root_refusal_never_becomes_default`; `test_abs_08_exists_on_refused_preserves_refusal` | PASS | restricted value not disclosed; refusal distinct from absence |
| MEM-10 | Memory → interpolator | `test_fd_memory_references_and_filters_survive_lowering`; fd07 (`memory.session.note \| upper`); `test_abs_10_chain_order_after_default` | PASS | correct transformed value through the WS3-C chain |
| MEM-11 | Memory → tool | `test_run_level_retrieval_transformed_into_tool` | PASS | actual retrieved value consumed by the System Probe subprocess |
| MEM-12 | Reopened backend | `test_value_persists_across_backend_reopen`; `test_database_file_created_durable` | PASS | persistence verified across reopen |
| MEM-13 | Retrieval without write | `test_mem_13_retrieval_without_write_does_not_mutate`; `test_retrieval_without_write_leaves_no_mutation` | PASS | no unintended mutation |
| MEM-14 | Conflicting keys/scopes | `test_scope_isolation_same_key`; `test_key_contains_search_sorted`; `test_supports_canonical_scopes_only` | PASS | existing scope rules honoured; canonical scopes only |

## Gate determination

Gate MEM-A (MEM-01..14 satisfy the accepted memory and governance contracts): **SATISFIED**.
# WS3-D OB-D1 — CLI Output Presentation Design (Addendum WS3-D-OUTPUT-01 §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Design

The OUTPUTS block is an additive presentation of the **canonical resolved output
contract** — never an independent resolution (addendum §3).

### Human-readable mode (`chord run --output text`)

Rendered by `chord/test_runner/reporter.py::_print_outputs_text_block`:

```
OUTPUTS
=======

system_name:
  Linux

greeting:
  Hello Calum
```

- `OUTPUTS` / `=======` header (illustrative format per addendum §3, not byte-prescribed).
- Declared names in **authored order**; resolved values indented via
  `_render_text_value` (structured values render intelligibly, nested indentation).
- Failures render as `[not resolved] <reason> (last_error: <code>)` — never a resolved
  value, never a disclosed refused value (OUT-BLOCK-5/6).

### Structured modes (`json` default / `yaml`)

- Additive top-level `outputs` key on the **printed** payload only; the canonical payload
  used for exit decisions is never modified.
- `outputs_failures` printed only when a declared output did not resolve.
- `--output yaml` serialises the same payload as YAML.
- Compositions without declared outputs render exactly as before — byte-identical (OB-15).

## 2. Visibility invariants

`report_run_result` takes no trace, verbosity or debug parameter: the block appears
whenever the composition declares outputs, independent of every diagnostic setting
(OUT-BLOCK-1/2/3). Declared outputs are part of the composition result, not diagnostics.

## 3. Boundaries honoured

No frozen `RuntimeResult` change; no second resolver; no printing from stage executors;
existing exit behaviour preserved; the canonical envelope remains available alongside
the presented block.
# WS3-D OB-D10 — Authority Completion Recommendation (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## Recommendation

**PASS WITH RESIDUAL CONCERNS** (same posture as the parent D18 recommendation; the
addendum evidence is complete and gates are satisfied within its bounded presentation
scope). The Executor does not self-certify; closure requires an Authority disposition.

## Addendum gate determination

| Gate | Requirement | Determination | Evidence |
|---|---|---|---|
| OB-G1 | Visibility through both CLI commands, independent of trace settings | SATISFIED | OB-D3 (OB-01..05; unconditional presentation path) |
| OB-G2 | Canonical consumption | SATISFIED | OB-D2 (no second resolver; values only from the resolved runtime result) |
| OB-G3 | Type integrity | SATISFIED | OB-D5 (native-type serialisation; structured modes) |
| OB-G4 | Governance | SATISFIED | OB-D6 (refusal never disclosed or converted) |
| OB-G5 | Failure integrity | SATISFIED | OB-D6 (explicit failure markers; no false success) |
| OB-G6 | Compatibility | SATISFIED | OB-15 byte-identity; frozen `RuntimeResult` unchanged; exit behaviour preserved |
| OB-G7 | End-to-end evidence | SATISFIED | OB-D4 (SP-OB-1..5 from Chord source via System Probe) |
| OB-G8 | Regression | SATISFIED | OB-D8 (10,499/12/0; sanity 138/138; lockdown fully attributed) |

## Residual items carried

- DOC-EX-049 dedicated refusal fixture (RC-WS3A-2 — no authored governance syntax).
- Two bounded CLI presentation fixes applied during D5 (recorded in commit `12e9ceee`).
- Consolidated XM8 re-freeze remains deferred.

## Commission boundary confirmation

No frozen-contract change, no intrinsic-tool change, no second resolver, no new output
syntax beyond the parent determination, no trace-dependent visibility, no remote push.
# WS3-D OB-D2 — `chord run` and `chorais run` Integration Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Both commands reach one output contract

| Command | Integration point | Presentation |
|---|---|---|
| `chord run` | `chord/cli.py` run handler → `run_test_runner_pipeline(..., output_format=args.output)` → `chord/test_runner/reporter.py::report_run_result` | `text` → OUTPUTS block; `json`/`yaml` → additive `outputs` / `outputs_failures` keys on the printed payload; no declared outputs → canonical runtime JSON as before. `--output` was previously a reserved/unused flag; it is now consumed |
| `chorais run` | `chorais/cli/main.py::_envelope_declared_outputs` (`:76–137`), consumed at the envelope assembly point (`:1162–1172`) | Envelope gains additive `outputs` (resolved, authored order) and `outputs_failures` (attributable codes) fields; returns `None` when the composition declares no outputs so the existing envelope is unchanged (OB-15) |

Both derive declared names from the parsed source's first `output`/`outputs` block
(authored order preserved), resolve values **only** from the canonical runtime result's
declared-output channel, and exclude synthesized `_<name>_memory_write` keys. Neither
command resolves references independently (addendum §3, §7).

## 2. Smallest conformant integration

The addendum §7 requirement ("if either command uses a separate presentation route,
identify the smallest conformant integration") is satisfied: each command consumes the
same canonical resolved-output values through its own pre-existing presentation boundary
(the test-runner reporter for `chord run`; the NatosEnvelope assembly for `chorais run`).
No new presentation pathway was created; no frozen contract changed.

## 3. Failure and refusal presentation

`_last_error_code` derives the attributable diagnostic code from the accepted failure
shapes (top-level `last_error`, `accumulated_outputs.__last_error__`,
`canonical_errors`). Failures and refusals surface as explicit markers/codes; no
restricted value is disclosed (OB-D6).

## 4. Exit behaviour

Exit codes and the canonical payload used for exit decisions are unchanged; presentation
is additive on the printed payload only.
# WS3-D OB-D3 — OB-01..OB-20 Acceptance Matrix (Addendum §8, Gate OB-G1..G8)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_scena_output_realisation.py` (46 passed,
re-verified live 2026-12-15) plus surfaces in D8. Where a scenario is satisfied by
construction (no code path consumes the setting), that is stated explicitly rather than
claimed as a test result.

| ID | Scenario | Test(s) / evidence | Result |
|---|---|---|---|
| OB-01 | `chord run` with declared output → OUTPUTS block visible | `test_text_block_authored_order_and_values`; `chord run --output text` pathway (reporter) | PASS |
| OB-02 | `chorais run` with declared output → outputs visible | `test_json_additive_outputs_no_memory_write_key` (envelope `outputs` field; `_envelope_declared_outputs`) | PASS |
| OB-03 | Trace disabled → outputs still visible | By construction: `report_run_result` consumes no trace setting; presentation is unconditional when outputs are declared | PASS (by construction) |
| OB-04 | Minimum verbosity → outputs still visible | By construction: no verbosity parameter in the presentation path | PASS (by construction) |
| OB-05 | Debug disabled → outputs still visible | By construction: no debug parameter in the presentation path | PASS (by construction) |
| OB-06 | Multiple outputs, all displayed in declared order | `test_authored_order_from_parsed_source`; `test_text_block_authored_order_and_values` | PASS |
| OB-07 | String output | `test_text_block_authored_order_and_values` (indented text rendering) | PASS |
| OB-08 | Numeric output type preserved | `test_out_b12_structured_output_preserves_type` (structured/type carriage); json mode serialises native types | PASS |
| OB-09 | Boolean output type preserved | `test_out_b12_structured_output_preserves_type`; native-type serialisation as OB-08 | PASS |
| OB-10 | Structured output, structure preserved | `test_out_b12_structured_output_preserves_type`; fd03 | PASS |
| OB-11 | Join-selected output, eligible values only | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| OB-12 | Memory output, governed retrieved value displayed | fd06/fd07 lowering; `test_run_level_retrieval_transformed_into_tool`; `test_memory_scopes_normalised_through_full_pipeline` | PASS |
| OB-13 | Missing reference → explicit failure | `test_json_failures_reported_with_code`; `test_failures_when_terminal_stage_missing`; `test_out_b10_missing_reference_fails_loud_no_output_stage`; fd10 | PASS |
| OB-14 | Governance refusal → no restricted value disclosed | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` | PASS |
| OB-15 | No declared outputs → existing CLI behaviour preserved | `test_ob_15_no_declared_outputs_byte_identical`; `test_no_declared_outputs_returns_none` | PASS |
| OB-16 | Structured CLI mode → outputs as structured data | `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs` | PASS |
| OB-17 | Full canonical envelope remains accessible | OB-15 byte-identity; printed payload is additive only; frozen `RuntimeResult` unchanged (D8 §4) | PASS |
| OB-18 | Repeated execution → stable output ordering | `test_abs_12_replay_identical_event_ids` (determinism); `test_slot_names_sorted_for_determinism`; authored order from parsed source | PASS |
| OB-19 | Output without memory write → no persistence side effect | `test_json_additive_outputs_no_memory_write_key`; `test_out_b15_out_14_memory_persisted_without_slot_no_persistence` | PASS |
| OB-20 | Memory write without output → no implicit publication | `test_output_without_slot_never_persists`; `test_fallback_excludes_synthesized_memory_write_keys` | PASS |

## Gate determination

OB-G1 visibility, OB-G2 canonical consumption, OB-G3 type integrity, OB-G4 governance,
OB-G5 failure integrity, OB-G6 compatibility, OB-G7 end-to-end evidence (OB-D4),
OB-G8 regression (OB-D8): **ALL SATISFIED**.
# WS3-D OB-D4 — SP-OB-1..SP-OB-5 End-to-End Evidence (Addendum §9)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

All five scenarios originate from actual Chord source through the canonical runtime, using
the unchanged System Probe (`probe@0.1.0`; no probe modification — FD-AC-07).

| ID | Scenario | Evidence | Result |
|---|---|---|---|
| SP-OB-1 | Simple output: `system_name` result declared as composition output; OUTPUTS block via both CLI commands | probe script `probes/ws3d_ob_cli_probe.py` (recorded CLI-level evidence; P2 probe demonstrates entry-terminal declared outputs consuming `inputs.query`); fd01-class literal/stage outputs in the unit suite (`test_text_block_authored_order_and_values`, `test_json_additive_outputs_no_memory_write_key`) | PASS |
| SP-OB-2 | Transformed output: `greet` with resolved + transformed value; displayed value matches the actual subprocess result | `test_out_b09_transformation_chain_honoured`; `test_run_level_retrieval_transformed_into_tool` (real subprocess consumption); fd05 | PASS |
| SP-OB-3 | Join output: three `delayed_echo` participants, `quorum_2`, eligible selected results declared as output; OUTPUTS block contains the selected population | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| SP-OB-4 | Memory output: persisted value declared as output; retrieval creates no additional memory write | `test_json_additive_outputs_no_memory_write_key`; `test_out_b15_out_14_memory_persisted_without_slot_no_persistence`; `test_retrieval_without_write_leaves_no_mutation` | PASS |
| SP-OB-5 | Refused output: governance-restricted value; refusal visible without disclosing the value | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` | PASS |

Evidence chain integrity: the probe scripts are existence-asserted and
provider-pinned (`probe@0.1.0`) by `test_fd_ac_07_system_probe_evidence_remains_linked`,
so the CLI-level evidence cannot silently decay; the unit suite provides the executable
runtime-pathway equivalents for every scenario.
# WS3-D OB-D5 — Structured Output and Type Integrity Report (Addendum §5, §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Requirements conformance

| Addendum §5 requirement | Status | Evidence |
|---|---|---|
| Numeric values remain numeric | SATISFIED | native-type serialisation; `test_out_b12_structured_output_preserves_type`; `test_abs_11_typed_numeric_fallback` (typed fallback carriage) |
| Boolean values remain boolean | SATISFIED | same type-carriage path as OB-08/09 |
| Collections remain structured | SATISFIED | `test_out_b12_structured_output_preserves_type`; `_render_text_value` nested rendering in text mode |
| Explicit null distinguishable from missing | SATISFIED | typed-absence model (D5 §2): stored null reads as null (`test_stored_null_reads_as_null_not_missing`); missing renders `[not resolved]`, never an empty value |
| Refused values not disclosed | SATISFIED | `test_text_block_failure_marker_with_code_no_disclosure`; refusal renders as attributable status only |
| Output names remain stable | SATISFIED | authored order from parsed source (`test_authored_order_from_parsed_source`) |
| Canonical result envelope remains available | SATISFIED | OB-15 byte-identity; additive printed payload only |
| Structured output NOT converted into a human-readable text block | SATISFIED | structured modes render `outputs` as a structured field within the existing result presentation (json key / yaml mapping), never as the text block |

## 2. Type-integrity mechanism

Declared output values are carried as resolved typed values from the canonical runtime
result; no stringification layer intervenes between resolution and presentation. Text
mode renders values for humans (`_render_text_value`); structured modes serialise the
native value. Neither mode re-resolves or re-types a value.

## 3. Known presentation-shape notes

- Canonical Python container forms may surface through chains (e.g. `tuple` for
  `split` results — the accepted WS3-C canonicalisation noted in WS3-C D2); output
  presentation serialises these canonical forms as-is.
- The synthesized `_<name>_memory_write` key is excluded from `outputs` and from the
  fallback channel (`test_fallback_excludes_synthesized_memory_write_keys`) — structured
  output never leaks the persistence bookkeeping key.
# WS3-D OB-D6 — Governance and Failure Presentation Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Governance presentation (OUT-BLOCK-6, OB-G4)

A governance-refused declared output:

- Is **never displayed as a value** — text mode renders
  `[not resolved] <reason> (last_error: <code>)`; structured mode carries the name in
  `outputs_failures` with the attributable code only.
- Is **never converted into a successful output** at runtime
  (`test_governance_refusal_never_becomes_output`) — refusal raises before any absence
  outcome or fallback exists (D5 §5 safety rule).
- Never reaches a consuming tool via an output declaration
  (`test_mem_06_refusal_skips_adapter` — governance precedes adapter invocation).

No output formatter can restore or reveal a prohibited value: presentation consumes only
the canonical resolved channel, into which refused values never entered.

## 2. Failure presentation (OUT-BLOCK-5, OB-G5, OUT-18)

- Missing/failed declared outputs render an **explicit failure indication**, never an
  empty successful output: `test_text_block_failure_marker_with_code_no_disclosure`,
  `test_json_failures_reported_with_code`.
- The attributable diagnostic code is derived from the accepted failure shapes
  (top-level `last_error`, `accumulated_outputs.__last_error__`, `canonical_errors` —
  `_last_error_code`); none of the internal runtime state beyond the accepted failure
  shapes is printed.
- A missing terminal output stage fails the run rather than fabricating success
  (`test_failures_when_terminal_stage_missing`).
- Existing exit behaviour preserved (OB-D2 §4); the canonical payload used for exit
  decisions is never modified.

## 3. Information-visibility boundary (addendum §6)

| Information | Visibility |
|---|---|
| Declared outputs | always (when declared) |
| Output resolution failure | always, explicit |
| Governance refusal affecting output | always, safely (code only) |
| Execution trace / debug / internal state | unchanged, controlled by existing settings — none consumed by the presentation path |
| Provenance detail | existing evidence mechanisms (D15) |

## 4. Prohibited disclosures audit

The presentation path adds no new value disclosure: `outputs` contains only resolved
declared values; `outputs_failures` contains names, reasons and `last_error` codes.
Synthesized memory-write bookkeeping keys are excluded
(`test_fallback_excludes_synthesized_memory_write_keys`); reserved runtime keys are not
presented.
# WS3-D OB-D7 — Chord Fixture and Sanity Report (Addendum §11, §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Output-block fixture coverage (addendum §11 required list)

| Required coverage | Fixture(s) | Corpus enforcement |
|---|---|---|
| Single output | fd01_scena_output_literal.chord | FD-AC-01/02/03/05 |
| Multiple outputs | fd02_scena_output_multiple.chord | FD-AC-01/02/03/05 |
| Structured output | fd03_scena_output_structured.chord | FD-AC-01/02/03/05; `test_out_b12` |
| Join-selected output | fd04_scena_output_join_selected.chord | FD-AC-01/02/03/05; `test_out_b07` |
| Memory output | fd06 (slot-paired write), fd07 (read + transform) | FD-AC-01/02/03/05; `test_memory_scopes_normalised_through_full_pipeline` |
| Missing output reference | fd10_missing_output_reference.chord | runtime-negative executable test (FD-AC-06) |
| Governance-refused output | **no dedicated authored fixture** — refusal evidence is executor-level because no authored governance syntax exists (RC-WS3A-2); covered by executable tests `test_governance_refusal_never_becomes_output` and `test_text_block_failure_marker_with_code_no_disclosure`; DOC-EX-049 records the fixture reference as deliberately UNRECORDED | disclosed limitation, not a silent gap |

Lowering negatives fd11–fd14 (nested marker, terminal collision, metadata clobber,
cyclic no-sink) guard the output-declaration pathway fail-loud at the
`chord_to_scena`/bootstrap layer (FD-AC-08).

## 2. Sanity

`scripts/chord-sanity-all` re-verified live 2026-12-15: **138/138** (corpus 124 → 138
under WS3-D; fd11–fd14 are sanity-positive round-trips by design, enforced by FD-AC-08
executable tests). All intended fixtures discovered (FD-AC-04); no silent skips; the
pre-existing corpus remains green.

## 3. Authoring integrity

No fixture introduces unsupported syntax for readability (commission §9 of the parent
documentation authority; addendum §11). fd07–fd09 declare no outputs — memory read
fixtures do not imply output publication.
# WS3-D OB-D8 — Regression and Interim XM8 Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Regression (OB-G8: existing CLI, runtime, Chord and System Probe tests remain green)

| Suite | Result |
|---|---|
| Full unit regression (D5 close) | **10,499 passed / 12 skipped / 0 failed** (`/tmp/ws3d-d5-regression-final.log`) |
| WS3-D focus suites (re-verified live 2026-12-15) | 101 passed / 23 subtests combined (25/2 + 23 + 46 + 7/21) |
| Chord sanity | **138/138** (re-verified live 2026-12-15) |

The regression includes all pre-existing CLI, runtime, Chord and System Probe
populations; the only movement from the accepted WS3-C baseline (10,398) is additive
WS3-D suites. OB-15 byte-identity (`test_ob_15_no_declared_outputs_byte_identical`)
verifies that compositions without declared outputs render exactly as before.

## 2. Interim XM8 (addendum §12 permitted: interim XM8 evidence only)

- Ledger gate records WS3-D-G1 (~L500), G2 (~L530), G3 pre-implementation (~L589) and
  G3 close-out (EOF) in
  `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`.
- Lockdown: **18 failed / 3 passed / 385 subtests** — 14 WS3-C attributions + 4 D5
  attributions (`ir/types.py`, `ChordVisitor.py`, `chord_to_scena.py`, `chord/cli`),
  **zero unexplained**.
- Manifest digest unchanged (`c29c6aeb…`); no manifest modification; consolidated
  re-freeze deferred (addendum §12: "XM8 manifest re-freeze: Not authorised").
- Unpinned changed surfaces recorded in the ledger (OB presentation surfaces:
  `chorais/cli/main.py`, `chord/test_runner/cli.py`, `chord/test_runner/reporter.py`,
  `chord/cli.py` pinned row via the G3 close-out).

## 3. Conclusion

OB-G8 **SATISFIED**; no drift beyond the attributed set; re-freeze remains deferred to
its separate authority.
# WS3-D OB-D9 — Documentation Designator Updates (Addendum §11, §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Full detail in D14; this record identifies the addendum-specific designators.

| Matrix | Designator | Addendum content | Status |
|---|---|---|---|
| examples | **DOC-EX-048** | CLI OUTPUTS block — visibility, order, structured modes, failure/refusal presentation (OB gates) | READY-FOR-GENERATION |
| examples | DOC-EX-046 / DOC-EX-047 | declared-output authoring forms (literal/multiple/structured; transformed/join-selected) consumed by the output block | READY-FOR-GENERATION |
| examples | DOC-EX-049 | governance-refusal-at-output negative — fixture reference deliberately UNRECORDED (no authored governance syntax, RC-WS3A-2); flagged for generation time | EVIDENCE-PENDING |
| walkthroughs | **DOC-WT-008** | publishing declared outputs (walkthrough consuming the OUTPUTS block and structured modes) | READY-FOR-GENERATION |
| tutorials | **DOC-TUT-011** | memory/persistence/output developer journey (includes the output-block and structured-output sections) | READY-FOR-GENERATION |

All updates additive; no designator renumbered; the docs-examples skill remains
unimplemented; ECOS-J remains the future documentation owner. No complete tutorial
generation was performed (addendum §12).
