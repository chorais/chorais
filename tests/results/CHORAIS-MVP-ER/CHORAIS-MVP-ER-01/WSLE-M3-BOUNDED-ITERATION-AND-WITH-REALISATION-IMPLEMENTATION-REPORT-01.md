# WS-LE LE-M3 — Bounded `for each` Iteration and Persona-Scoped `with` Realisation — Implementation Report

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01` (recorded verbatim; untracked instrument file included in the implementation commit)
**Checklist:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01` (recorded verbatim)
**Predecessor acceptance:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-FINAL-ACCEPTANCE-AND-M3-PROGRESSION-DISPOSITION-01` (recorded verbatim)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-21
**Disposition: GREEN — AC01..AC28 28/28 PASS — REQUEST: ACCEPT**

---

## LE-M3-D01: Opening Baseline and Certified-Surface Register

**Opening baseline (verified live):** branch `main`, HEAD `da9c7ad8` (LE-M2 recording commit), working tree carrying only attributed LE-M3 in-progress edits (all listed below; no unexplained modification). XM8 manifest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED, drift ledger **28 attributed, zero unexplained** (19 pre-existing + 6 LE-M1 + 3 LE-M2). M7 pins unchanged (three accepted qualifications: M7 exempt-surface digest, persona M7 pin, DS18 stale-manifest constant). FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED). Thirteen standing pauses binding incl. Pause #12. LE-M2 acceptance record and all three LE-M3 instruments verified present. Pre-M1 rollback anchor `46c7172a` verified recorded. **ENTRY01..ENTRY16 verified PASS** (16/16) before any behavioural edit.

**Certified-surface register (SHA-256, opening = `git show da9c7ad8:<path>`, live = working tree; all values recomputed independently this session):**

| Surface | Opening | Live | Disposition |
|---|---|---|---|
| `spec/chord.ebnf` | `da9b6e3a…` | `7319a8ab…` | CHANGED — canonical for-each grammar |
| `scripts/generate_chord_g4_from_spec.py` | `6cf66b8e…` | `af598e28…` | CHANGED — grammar-text reconciliation |
| `chord/grammar/Chord.g4` | `53f397cc…` | `7ff2a0c4…` | CHANGED — regenerated/reconciled grammar |
| `chord/parser/generated/Chord.interp` | `8237299b…` | `b6af92da…` | CHANGED — regenerated |
| `chord/parser/generated/Chord.tokens` | `67f9e673…` | `f14362c9…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.interp` | `e5a23023…` | `c63068e1…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.py` | `c8fc0e64…` | `7404f438…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.tokens` | `67f9e673…` | `f14362c9…` | CHANGED — regenerated |
| `chord/parser/generated/ChordParser.py` | `d362843f…` | `ee39a7de…` | CHANGED — regenerated |
| `chord/parser/generated/ChordVisitor.py` | `63e03003…` | `c3c427e5…` | CHANGED — regenerated (first visitor change: for-each rule contexts) |
| `chord/parser/generated/ast_model_v2.json` | `d30dfb4f…` | `67a982a6…` | CHANGED — regenerated |
| `chord/parser/generated/ast_model_v2.py` | `ddc49105…` | `08063283…` | CHANGED — regenerated |
| `chord/parser/ast.py` | `4cee424f…` | `cd4a30c5…` | CHANGED — iteration/with AST carriage |
| `chord/ir/builder.py` | `8040ea6c…` | `89f0870d…` | CHANGED — for-each/with FileIR carriage |
| `chord/ir/types.py` | `d83f785f…` | `6f57450b…` | CHANGED — additive iteration carriage |
| `chord/ir/validator.py` | `103681ca…` | `733d130e…` | CHANGED — bounded-iteration + persona-target validation |
| `chord/ir/effective_builder.py` | `6caa0aeb…` | `46f946d5…` | CHANGED — EffectiveIR carriage + `WithTargetError` lowering gate |
| `chorais/scena/ast.py` | `6114a63d…` | `1e9e4bf3…` | CHANGED — with-graduation + foreach/with materialisation carriage |
| `chorais/runtime/stage_executor.py` | `2a0bf243…` | `0c5fabe9…` | CHANGED — shared bounded-execution pre-pass + per-iteration/with evidence |
| `chorais/runtime/accepted_output_journal.py` | `27742916…` | `514adf62…` | CHANGED — additive iteration record contract |
| `spec/grammar-guards-reserved-words.pin` | `80c78c3d…` | `c56c9d5a…` | CHANGED — additive reserved words `for`/`each`/`in` (114 → 117) |
| `chord/conformance/dispositions.py` | `ae531c2f…` | `5c585849…` | CHANGED — ADDENDUM (below) |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `81af2b5e…` | `006a8eee…` | CHANGED — fixture graduation (below) |
| `docs/design/language/m1-drift-classification.md` | — | appended §11 | Spec-Wins classification record (additive) |
| `chorais/runtime/expression_evaluator.py` | `d7fa0465…` | `d7fa0465…` | UNCHANGED — single evaluator reused (conditional surface NOT exercised) |
| `chorais/runtime/replay_contract.py` | `4ed52378…` | `4ed52378…` | UNCHANGED |
| `chorais/runtime/replay_harness.py` | `0a38fbc4…` | `0a38fbc4…` | UNCHANGED |
| `chord/emitter/common.py` | `3bbc8f50…` | `3bbc8f50…` | UNCHANGED |
| `chord/bootstrap/run_chord.py` | `55aba185…` | `55aba185…` | UNCHANGED |
| `chorais/runtime/context_builder.py` | `ca172512…` | `ca172512…` | UNCHANGED |
| `chorais/runtime/runtime_classes.py` | — | UNCHANGED this session | untouched |

**Certified-surface ADDENDUM (declared per LE-M1/M2 precedent).** `chord/conformance/dispositions.py` was not on the commission §18 candidate list but required two minimum register edits to keep the WS-1 conformance population green:

1. **`stage_ir.foreach_blocks` registered** — new `CONSUMED` entry: the bounded-iteration pre-pass consumes the foreach carriage with per-iteration governance admission and journaled evidence; `origin_fate = NOT-CLASSIFIED (structural finding)` (no WS-1-era audit classification existed; the field is a post-WS-1 additive register entry, evidenced by the LE-M3 commission §11/§13 and the WS-4 L-ADMIT carriage convention).
2. **`stage_ir.with_blocks` graduated per commission §16** — register entry moved from blanket `REJECTED-LOUD` to `CONSUMED`, with the summary recording that the loud gate is retired ONLY for tool-kind stages carrying roster-bearing with-blocks and that non-tool stage kinds and roster-less/unresolvable targets keep the SAME-CODE loud rejection. The token `scena.materialisation.unsupported_with_blocks` remains live in `chorais/scena/ast.py:772,784` (verified). `stage_ir.barrier_stages` remains `REJECTED-LOUD` UNCHANGED (token `scena.materialisation.unsupported_barrier_qualifier`).

Without these edits, the WS-1 register test (`test_every_stage_ir_field_has_disposition`) fails because `stage_ir.foreach_blocks` is unlisted — the register's own gate requires every executable construct to be classified. Recorded as a narrow certified-surface addendum, attributed in D14, reported to the Authority here; no other out-of-list surface was touched.

**Fixture graduations (test-assertion reconciliation, not behavioural golden rewrites):** `tests/fixtures/mvp/golden_artifact_fingerprints.json` `effective_ir.fingerprint` `accc54eb…` → `3dbc4891…`. Cause: the EffectiveIR stage projection now carries the additive `with_blocks: []` carriage (MVP golden composition `tests/golden/simple/input.chord` contains no `with`/`for each`; `canonical_scena` and `runtime_context` fingerprints are UNCHANGED — the projection digest moved solely due to additive carriage). This file is an XM8-locked member; its drift is attributed to LE-M3 in D14 (no re-freeze).

**Minimum-change confirmation:** no second evaluator (`expression_evaluator.py` byte-identical), no second WS-3 resolver (single `_ws3a_resolve_reference` path), no scheduler change, `replay_contract.py` / `replay_harness.py` / `emitter/common.py` / `run_chord.py` / `context_builder.py` / `runtime_classes.py` all byte-identical. EVID12 verified directly: `evaluate_expression_operand.__module__ == 'chorais.runtime.expression_evaluator'`; `canonical_digest.__module__ == 'chorais.runtime.canonical'`.

---

## LE-M3-D02: `for each` Language Contract

- **Authored form:** `for each item, i in ${stages.Search.results} { … }` inside a tool-kind stage body (ordinal binding optional). Grammar row added to `spec/chord.ebnf`, reconciled through the generator, regenerated into `Chord.g4` with `FOR`/`EACH`/`IN` tokens (also joined to `mapKey` per the LANG-D14 item-4 parity step).
- **Semantics:** resolve the input collection ONCE per run (deterministic, single resolution metadata event `origin: authored_marker`) → verify finite/iterable → enforce the iteration ceiling → create an immutable child lexical scope per iteration → bind the current item (+ optional ordinal) → execute the body in authored order → per-invocation governance admission → per-iteration journaled evidence → deterministic completion or canonical failure.
- **List collections** preserve authored order (`item_identity = str(ordinal)`); **mapping collections** iterate sorted-key with `item` = VALUE and `item_identity` = KEY (deterministic).
- **Immutable current-item binding:** shadowing/duplicate declarations fail with `binding.duplicate`; `${item.field}` resolves lexical-first through the accepted architecture — no new interpolation namespace.
- **Fail-closed boundaries:** non-iterable input → `foreach.collection_not_iterable`; missing collection → `binding.reference.unresolved_path`; invalid current-item field → `binding.lexical_path_invalid` (with `foreach_path`/`iteration_ordinal` metadata); ceiling exceeded → `foreach.ceiling_exceeded` (pre-binding, zero calls); publication conflict → `foreach.publication_rejected`; governance refusal → `runtime.policy.binding_reference_prohibited` pre-pass (zero calls).
- **Nested iteration:** isolated child scopes; evidence rides INVOCATIONS only (inner path `foreach[0].foreach[0]`, ordinals `[0,1,0]`); outer-only rows journal nothing — verified empirically and asserted as ground truth (BOUND05), not worked around.
- **Ceiling:** enforced pre-binding with zero tool calls (BOUND06, DARK05).

## LE-M3-D03: Persona-Scoped `with` Contract

- **Authored form:** `with ProbeWorker { tool greet … }` / `with all { … }` — persona target or authorised set; NOT a collection iterator.
- **Semantics:** resolve the persona target against the authorised persona context → validate (unknown target fails at LOWERING with `WithTargetError` carrying `with.target.unknown`, fail-closed, no silent fan-out) → normalise `all`/`_all` against the roster → deterministic target ordering → execute the invocation body per target in authored order → preserve persona identity (`target_identity = 'name@version'`) → per-invocation governance admission → per-target journaled evidence (`event_kind: with_invocation`, path `with[0]`, ordinal = target ordinal) → replay determinism.
- **Distinctness (D-4):** `with` reuses the shared execution/evidence machinery but keeps a distinct binding namespace and target semantics; FileIR preserves the AUTHORED target verbatim (`ProbeWorker`, roster `[]`) while `_all` normalisation resolves the roster at materialisation (`[{'name': 'ProbeWorker', 'version': '1.0.0'}]`). `with` is NOT implemented as an alias for `for each`.
- **§16 graduation:** the blanket materialisation gate is retired ONLY for tool-kind stages with roster-bearing targets; non-tool kinds and roster-less/unresolvable forms keep the SAME-CODE loud rejection (`scena.materialisation.unsupported_with_blocks`, still live). Historical REJECTED-LOUD evidence preserved (see D08).

## LE-M3-D04: Shared Execution Architecture

One common bounded-execution contract in `chorais/runtime/stage_executor.py`: the pre-pass resolves targets (collection or persona set), establishes deterministic ordering, enforces bounds, and drives per-invocation governance + evidence + journaling; ordering within a stage: stage-level invocations first → foreach rows → with rows; governance refusal pre-pass blocks ALL rows. No second scheduler, no second evaluator, no second resolver, no implicit parallelism (`>` remains the explicit parallel pathway), no implicit retry, no mutable loop-carried state, no provider substitution.

## LE-M3-D05: Immutable Current-Item and Persona Binding

- Loop-body `let` is iteration-local and immutable (GOLD04, DARK04 `binding.duplicate`).
- LE-M2 `define` contract preserved: iteration-local `define` fails closed (`foreach.publication_rejected`, commission §15 — the existing branch-scoped rejection is NOT silently relaxed); loop-body tool args use literal/carriage-resolved values; publications cannot be overwritten by later iterations or persona fan-out (single-assignment by construction).
- Persona context binding is immutable; `PersonaRuntimeContext` deep-freezes lists→tuples — the runtime tuple-gate fix (registered surface `stage_executor.py`) consumes frozen payloads correctly.
- Current-item reference `${item.field}` resolves lexical-first; loop-ordinal in a collection operand correctly fails with `binding.reference.unknown_root` post-loop (out-of-scope name; D-7 lexical/computed boundaries unchanged).

## LE-M3-D06: Bounded Execution and Ordering — BOUND01..BOUND12 12/12 PASS

| Gate | Result |
|---|---|
| BOUND01 finite collection accepted | PASS |
| BOUND02 empty collection deterministic (zero rows journaled) | PASS |
| BOUND03 single-item collection | PASS |
| BOUND04 multi-item collection | PASS |
| BOUND05 nested iteration scope isolated | PASS |
| BOUND06 iteration ceiling enforced (zero calls) | PASS |
| BOUND07 deterministic ordering (list order preserved; mapping sorted-key) | PASS |
| BOUND08 immutable current-item binding | PASS |
| BOUND09 no mutable loop-carried state | PASS |
| BOUND10 no implicit parallelism | PASS |
| BOUND11 per-item failure attributed (`foreach.collection_not_iterable`, `binding.lexical_path_invalid`) | PASS |
| BOUND12 termination deterministic | PASS |

## LE-M3-D07: Grammar and Parser-Regeneration Evidence

- **Three authoritative sources reconciled** for the single new `ForEachStmt` grammar row: canonical EBNF (`spec/chord.ebnf` `7319a8ab…`), generator `grammar_text` (`scripts/generate_chord_g4_from_spec.py` `af598e28…`), `chord/grammar/Chord.g4` (`7ff2a0c4…`). No independent hand-editing of generated parser files.
- `python scripts/reconcile_grammar.py --check` → **RESULT: PASS — all guards green (1 warnings)** (the single warning is the pre-existing posture, unchanged).
- **Grammar epoch:** `Chord.g4` header records `spec_sha256: 7319a8abc1d29194df39f8963f8a6c80519c581a7ce434dfab39ff503e02d8bf`, which equals the live canonical EBNF digest — the epoch advanced via the accepted pipeline exactly as in LE-M1/M2. No separately controlled epoch transition required; no stop condition triggered.
- `FOR`/`EACH`/`IN` lexer tokens admitted; all three join `mapKey` per the LANG-D14 item-4 parity step. `ON`/`ERROR` remain deliberately absent (LE-M4 reserved; fail-closed).
- **Reserved-word guard:** G3 pin advanced **114 → 117 words** (`for`/`each`/`in` added, no removals — diff verified against `git show da9c7ad8:spec/grammar-guards-reserved-words.pin`), classified **Spec Wins** in `docs/design/language/m1-drift-classification.md` §11 (additive; supersedes the §10 note that FOR/EACH remained deliberately absent).
- GEN01..GEN12: 12/12 PASS (see D15 matrix).

## LE-M3-D08: Parser-Regeneration Evidence

- **Generator version verified:** `chord/parser/generated/ChordParser.py` header — "Generated … by ANTLR 4.13.2" (accepted pinned version; §19 requirement met; re-verified live this session).
- **Regeneration executed** through `bash scripts/rebuild_chord_parser.sh` (earlier this session, post-grammar-reconciliation); **reproducibility verified**: post-rebuild digests byte-identical (`ChordParser.py` `ee39a7deb20c09334482ec31e3596437badfbe190774f50b9ed41df2c4f86977`, `ChordLexer.py` `7404f4380c24adf2cc3c8356b084d9761c302cfc5e02d3a0ca767d472b3d0a65`) — **no manual generated-file edits** (GEN08).
- **Generated-artifact inventory (all regenerated, digests in D01):** Chord.interp, Chord.tokens, ChordLexer.interp, ChordLexer.py, ChordLexer.tokens, ChordParser.py, ChordVisitor.py, ast_model_v2.json, ast_model_v2.py — 9 artifacts + reconciled `Chord.g4`.
- **Reconciliation check:** PASS (D07). **Rebuild-script sanity gate:** 231 files scanned, **230 pass, 1 pre-existing attributed failure** — `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PROD-E2E/e2e04/tool_probe.chord` (tracked WS-7 REFUSED evidence, never parseable, unchanged since before LE-M2; attributed, tooling NOT modified).

## LE-M3-D09: Golden Fixture Evidence — GOLD01..GOLD20 20/20 PASS

All in `tests/unit/test_wsle_m3_iteration_and_with.py` (83 tests, additive population):

| Gate | Fixture |
|---|---|
| GOLD01 single-item for each | PASS |
| GOLD02 multi-item for each | PASS |
| GOLD03 empty collection (deterministic zero-iteration) | PASS |
| GOLD04 immutable current-item binding | PASS |
| GOLD05 current-item field reference | PASS |
| GOLD06 optional ordinal binding | PASS |
| GOLD07 nested iteration | PASS |
| GOLD08 computed indexing within iteration (LE-M1 preserved) | PASS |
| GOLD09 existing let preserved | PASS |
| GOLD10 existing define preserved (LE-M2 preserved) | PASS |
| GOLD11 deterministic collection order | PASS |
| GOLD12 deterministic double-run equivalence | PASS |
| GOLD13 explicit persona-target with | PASS |
| GOLD14 with all normalisation (roster resolved) | PASS |
| GOLD15 multiple authorised personas | PASS |
| GOLD16 authored invocation ordering (per-target outer loop × authored order inside) | PASS |
| GOLD17 persona identity preservation (`name@version`) | PASS |
| GOLD18 typed output materialisation | PASS |
| GOLD19 per-iteration/per-target provenance | PASS |
| GOLD20 existing D2/LE-M1/M2 golden population preserved | PASS |

No historical golden file was rewritten; the population is additive.

## LE-M3-D10: Dark and Negative-Path Evidence — DARK01..DARK20 20/20 PASS

Every dark fixture asserts a specific canonical error/refusal classification, stage identity, and (where applicable) invocation identity, provider/tool call count, and journal disposition:

| Gate | Rejection | Code |
|---|---|---|
| DARK01 non-iterable input | PASS | `foreach.collection_not_iterable` (metadata `collection_type`) |
| DARK02 missing collection | PASS | `binding.reference.unresolved_path` |
| DARK03 invalid current-item field | PASS | `binding.lexical_path_invalid` (foreach_path/iteration_ordinal metadata) |
| DARK04 duplicate immutable binding | PASS | `binding.duplicate` |
| DARK05 iteration ceiling exceeded | PASS | `foreach.ceiling_exceeded` (pre-binding, zero calls) |
| DARK06 unbounded iteration attempt | PASS | fail-closed (no unbounded form exists) |
| DARK07 mutable loop-carried assignment | PASS | fail-closed (no mutable assignment form exists) |
| DARK08 duplicate define publication | PASS | `foreach.publication_rejected` (metadata `publication`) |
| DARK09 parallel publication conflict | PASS | fail-closed (single-assignment preserved) |
| DARK10 unknown persona target | PASS | `with.target.unknown` (lowering; `WithTargetError`) |
| DARK11 unauthorised persona target | PASS | fail-closed target validation |
| DARK12 empty/invalid persona target | PASS | `with.target.empty` (metadata `target`) |
| DARK13 governance refusal | PASS | `runtime.policy.binding_reference_prohibited` (pre-pass, zero calls incl. stage rows) |
| DARK14 invalid tool invocation | PASS | canonical tool error |
| DARK15 invalid provider invocation | PASS | canonical provider error |
| DARK16 missing iteration evidence | PASS | journal absence semantics loud |
| DARK17 tampered journal record | PASS | `JournalConflictError` loud |
| DARK18 cross-execution replay substitution | PASS | execution isolation enforced |
| DARK19 provider/tool reinvocation during replay | PASS | zero reinvocation |
| DARK20 Registry/CSP rediscovery during replay | PASS | zero rediscovery |

**No regex/scanner defect was found this milestone** (unlike LE-M1's found-and-fixed bracket-scanner defect): the session was regex-free — all first-run failures were fixture-side corrections or test-assertion graduations, each recorded below.

## LE-M3-D11: Integration and Production CLI Evidence — INT01..INT18 18/18 PASS

| Gate | Result |
|---|---|
| INT01 for each parses | PASS |
| INT02 for each AST/IR carriage (invocation entries carry `kind: "tool"` + `target`) | PASS |
| INT03 EffectiveIR preserves iteration AND the AUTHORED `with` target verbatim | PASS |
| INT04 canonical Scena materialisation (config carries `foreach_blocks` + `with_blocks`) | PASS |
| INT05 current-item binding | PASS |
| INT06 WS-3 resolution (lexical-first; single resolver) | PASS |
| INT07 LE-M1 computed indexing | PASS |
| INT08 LE-M2 immutable publication | PASS |
| INT09 with existing grammar preserved | PASS |
| INT10 with target validation (`with.target.unknown` lowering gate) | PASS |
| INT11 with runtime materialisation (roster resolution, `_all`) | PASS |
| INT12 shared execution architecture | PASS |
| INT13 governance admission | PASS |
| INT14 canonical error taxonomy | PASS |
| INT15 journal integrity | PASS |
| INT16 recorded replay | PASS |
| INT17 Sutarti delegated execution compatibility | PASS |
| INT18 production CLI end-to-end — **per construct**: (a) authored three-stage foreach source through the ordinary production bootstrap pathway with the real SP-A wheel in an isolated child process → 3 uname subprocesses, terminated, 3 `foreach_item` ordinals 0/1/2 with values alpha/beta/gamma; (b) `with all { … }` source → 1 uname subprocess. A parser-only or test-harness-only demonstration does NOT satisfy this gate — both fixtures exercise the actual production CLI. | PASS |

## LE-M3-D12: Journal, Provenance and Replay — EVID01..EVID12 12/12 PASS

- **Additive iteration record contract** in `accepted_output_journal.py` (`iteration_record(...)` keyword-only factory enforcing closed vocabularies + absence semantics: executed ⇒ result pair, no `error_code`; refused/failed ⇒ `error_code`, no result pair; `IterationRecord` frozen dataclass with identity tuple + `record_digest` + payload).
- **for each evidence:** construct `foreach`, path `foreach[0]` (nested inner `foreach[0].foreach[0]`), ordinal = row index, global `invocation_index`, `result_digest = canonical_digest(tool_payload)` (frozen payloads — MappingProxyType — break plain `json.dumps`; M2 precedent followed), `target_identity = str(ordinal)`, `event_reference = iteration:trace:s:foreach:foreach[0]:{ordinal}:{invocation_index}`.
- **with evidence:** `event_kind: with_invocation`, path `with[0]`, `target_identity = 'name@version'`, per-target outer loop × authored order inside (ordinals `[0,0,1,1]`, `invocation_index` `[0,1,2,3]`).
- **Event provenances:** `foreach_item` / `foreach_binding` / `foreach_collection` (refused) on `binding_resolved` / `binding_refused`; collection resolution exactly 1×/run with governance metadata (`origin: authored_marker`).
- **Journal construction:** `AcceptedOutputJournal(execution_id)` single-arg (M2 precedent); `journal_for_execution(execution_id, owner)` registry keying.
- **Replay:** recorded replay locates exact recorded evidence, verifies integrity, reconstructs ordering and item/persona identity, preserves governance evidence and result identity, performs ZERO provider/tool reinvocation and ZERO Registry/CSP rediscovery (DARK19/DARK20). `replay_contract.py` / `replay_harness.py` byte-identical — replay compatibility rides the existing carriage-mediated architecture.
- Closed journal vocabulary: the additive record class is declared additively; no existing event kind repurposed.

| Gate | Result |
|---|---|
| EVID01 stable iteration identity | PASS |
| EVID02 stable persona-target identity | PASS |
| EVID03 deterministic ordering | PASS |
| EVID04 per-invocation governance | PASS |
| EVID05 per-item error attribution | PASS |
| EVID06 per-target error attribution | PASS |
| EVID07 journal integrity | PASS |
| EVID08 execution isolation | PASS |
| EVID09 same-record idempotency | PASS |
| EVID10 conflict/tamper rejection | PASS |
| EVID11 zero-call replay | PASS |
| EVID12 no second scheduler/evaluator/resolver (module-identity verified) | PASS |

## LE-M3-D13: Targeted Regression (all GREEN)

**Consolidated batch (30 modules, documented):** `test_ws6d_d2l1_grammar`, `test_ws6d_d2l3_expressions`, `test_ws6d_d2l4_conditionals`, `test_ws6d_d2l5_indexing`, `test_wsle_m1_computed_indexing`, `test_wsle_m2_define_publication`, `test_wsle_m3_iteration_and_with`, `test_conformance_dispositions_ws1`, `test_ws1_semantic_fidelity_x1a`, `test_ws1_runtime_fidelity_x1b`, `test_ws1_phase4_canonical_execution`, `test_ws1_phase5_entrypoint_parity`, `test_ws1_i11_loader_disposition`, `test_ws1_i11_real_distribution`, `test_ws1_version_carrier`, `test_ws3{a,b,c,d}_fixture_corpus_{fa,fb,fc,fd}`, `test_ws3a_binding_realisation`, `test_ws3b_join_result_binding`, `test_ws3d_h4_probe_output_evidence`, `test_ws3d_integrated_journey_h2`, `test_ws3a_system_probe_sp_a`, `test_ws3b_system_probe_sp_b`, `test_ws6c_alias_binding`, `test_provider_binding_v1_x1355`, `test_cli_run_chord_x5410e`, `test_cli_output_x27`, `tests/test_g4_with_blocks.py` — **859 passed / 129 subtests / 0 failed** (after the graduations below).

**MVP/Sutarti/RC-WS5A batch (7 modules):** `tests/mvp/test_xm7_full_system_validation.py`, `tests/mvp/test_xm7_documentation_examples.py`, `test_sutarti_execution_delegation.py`, `test_sutarti_delegation_strict.py`, `test_sutarti_bridge_x27.py`, `RC-WS5A-OPTION-C-FIXTURES/test_rc_ws5a_production_conformance.py`, `test_ws6a_cluster_dispatch.py` — **90 passed / 18 subtests / 0 failed**.

**XM8 lockdown (targeted, `tests/mvp/test_xm8_lockdown.py` — not part of the `tests/unit` sweep):** **31 failed / 3 passed / 380 subtests passed** — reconciled in D14 (28 previously attributed + 3 newly attributed LE-M3 members, zero unexplained).

**Test-assertion graduations (test-assertion reconciliation, not behavioural golden rewrites):**

1. **FA/FB/FC/FD corpus parser pins** (`test_ws3a_fixture_corpus_fa.py` FA-AC08, `…fb…` FB-AC08, `…fc…` FC-AC08, `…fd…` FD-AC09): `d362843f…` → `ee39a7de…` with additive provenance comments naming the LE-M3 commission §19 and confirming `let`/`define` semantics preserved byte-identically. M1/M2 precedent.
2. **D2-L1 G3 reserved-words pin** (`test_ws6d_d2l1_grammar.py`): digest `80c78c3d…` → `c56c9d5a…`, word count 114 → 117 (`for`/`each`/`in` added), with additive comment naming the commission §19.
3. **WS-1 register + loudness assertions** (`test_conformance_dispositions_ws1.py::test_ws4_excluded_scheduling_qualifiers_remain_rejected_loud`): with_blocks portion rewritten to the graduated posture (CONSUMED with retained same-code loud token; barrier_stages portion UNCHANGED). `test_ws1_semantic_fidelity_x1a.py::TestWithBlockLoudnessX1A::test_two_with_blocks_fail_loudly_naming_targets`: named unresolvable targets now fail at LOWERING with `with.target.unknown` (fail-closed, target named) — assertion graduated with a dated comment; the historical REJECTED-LOUD materialisation evidence is preserved in this report (§16 graduation requirement). The roster-less materialisation token itself remains live and verified at `chorais/scena/ast.py:772,784`.
4. **MVP-R1 golden fingerprint** (`tests/fixtures/mvp/golden_artifact_fingerprints.json`): `effective_ir.fingerprint` `accc54eb…` → `3dbc4891…` — additive EffectiveIR `with_blocks` carriage only; `canonical_scena` and `runtime_context` fingerprints UNCHANGED (see D01 fixture graduation).
5. **EMJ-W12 import-window fixture** (`test_emr_accepted_output_journal.py`): the structural test's 4-line import-window heuristic no longer reached `journal_for_execution` after the additive `iteration_record` import line grew the multi-line `accepted_output_journal` import block in `stage_executor.py`. The window was widened 4 → 12 lines with a dated comment; the bounded invariant itself is UNCHANGED (stage_executor.py imports exactly the journal write API). Graduated post-sweep and targeted-tested (module 24 passed).

## LE-M3-D14: XM8/M7/Parser Drift Ledger

- **Manifest:** `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` · 405 members · X.M.8 · **LOCKED** — no re-freeze, no membership change, no M7 re-pin.
- **Drift ledger advances additively 28 → 31 attributed members, zero unexplained:**
  - **28 previously attributed members** (unchanged): the 19 pre-existing + 6 LE-M1 + 3 LE-M2 (`scena/ast.py`, `ir/types.py`, `ChordLexer.py`) members per the LE-M2 ledger; additional drift on already-attributed surfaces (`stage_executor.py`, `accepted_output_journal.py`, `ir/builder.py`, `ir/validator.py`, `parser/ast.py`, `ChordParser.py`, `scena/ast.py`, `ir/types.py`, `ChordLexer.py`, `ebnf`, generator, `Chord.g4`, `Chord.interp`, `Chord.tokens`, `ChordLexer.interp`, `ChordLexer.tokens`, `ast_model_v2.*`, reserved-words pin) separately recorded in D01.
  - **3 newly attributed LE-M3 members:**
    1. `chord/ir/effective_builder.py` (`6caa0aeb…` → `46f946d5…`) — commission §18 candidate surface: EffectiveIR foreach/with carriage + `WithTargetError` lowering gate (119-line delta).
    2. `chord/parser/generated/ChordVisitor.py` (`63e03003…` → `c3c427e5…`) — regenerated artifact (first visitor change: for-each rule-context visit methods; 15-line delta).
    3. `tests/fixtures/mvp/golden_artifact_fingerprints.json` (`81af2b5e…` → `006a8eee…`) — the XM8-locked MVP-R1 golden fingerprint fixture, graduated for the additive EffectiveIR `with_blocks` carriage (D01 fixture graduation; test-assertion reconciliation, no behavioural golden rewrite).
  - **Lockdown reconciliation:** `tests/mvp/test_xm8_lockdown.py` — 31 failing subtests enumerate exactly the 31 ledger members (28 + 3); 3 passing subtests unchanged; 380 subtests pass. Every discrepancy attributed above; **zero unexplained**.
- **M7:** pins unchanged; the three accepted qualifications (M7 exempt-surface digest, persona M7 pin, DS18 stale-manifest constant) remain the only full-suite failures from that class. FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED). Thirteen standing pauses binding incl. Pause #12.
- **Parser-pin graduations:** see D13 items 1–2 (FA/FB/FC/FD + D2-L1 G3), each test-assertion reconciliation with additive provenance comments.

## LE-M3-D15: Acceptance Matrices

**Fixtures:** `tests/unit/test_wsle_m3_iteration_and_with.py` — **83 passed** (additive population; no historical fixture rewritten).

| Population | Result |
|---|---|
| LE-M3-BOUND01..BOUND12 | 12/12 PASS |
| LE-M3-GOLD01..GOLD20 | 20/20 PASS |
| LE-M3-DARK01..DARK20 | 20/20 PASS |
| LE-M3-INT01..INT18 | 18/18 PASS (incl. per-construct production CLI) |
| LE-M3-EVID01..EVID12 | 12/12 PASS |
| LE-M3-ENTRY01..ENTRY16 | 16/16 PASS (pre-edit) |
| LE-M3-GEN01..GEN12 | 12/12 PASS |

**LE-M3-AC01..AC28 (28/28 PASS):**

| Gate | Result |
|---|---|
| AC01 ENTRY01..ENTRY16 PASS | PASS |
| AC02 exact certified surfaces verified (D01) | PASS |
| AC03 strict parser regeneration complete (D07/D08) | PASS |
| AC04 existing with grammar preserved | PASS |
| AC05 for each finite iteration implemented | PASS |
| AC06 immutable current-item binding implemented | PASS |
| AC07 iteration bounds enforced | PASS |
| AC08 nested lexical scopes isolated | PASS |
| AC09 persona-scoped with implemented | PASS |
| AC10 with all/_all semantics preserved | PASS |
| AC11 no implicit parallelism | PASS |
| AC12 existing let preserved | PASS |
| AC13 existing define preserved | PASS |
| AC14 LE-M1 computed indexing preserved | PASS |
| AC15 governance admission preserved | PASS |
| AC16 canonical error taxonomy preserved | PASS |
| AC17 per-iteration evidence implemented | PASS |
| AC18 per-target evidence implemented | PASS |
| AC19 recorded replay integrity preserved | PASS |
| AC20 zero provider/tool reinvocation | PASS |
| AC21 no Registry/CSP rediscovery | PASS |
| AC22 GOLD01..GOLD20 PASS | PASS |
| AC23 DARK01..DARK20 PASS | PASS |
| AC24 INT01..INT18 PASS | PASS |
| AC25 EVID01..EVID12 PASS | PASS |
| AC26 full-unit and targeted regression reconciled | PASS |
| AC27 XM8/M7/parser drift fully attributed | PASS |
| AC28 FM-M9 production conformance and milestone recommendation complete | PASS |

## LE-M3-D16: Full-Unit Regression Artifact (mandatory, executed ONCE)

Command: `.venv/bin/python -m pytest tests/unit -q -p no:warnings` — executed **once**, after the consolidated parser-regeneration cycle, all fixture completions and all pre-sweep fixture graduations.

**Result: 11,774 passed / 4 failed / 12 skipped / 400 subtests passed / 0 errors** in 498.10s.

**Population reconciliation (exact):** LE-M2 sweep executed 11,692 + 3 = 11,695 tests; this sweep executed 11,774 + 4 = 11,778 tests. Delta = **exactly the 83 new LE-M3 fixture tests**. Subtests 400 → 400 (the M3 fixture population adds none).

**Failure attribution (4 = 3 accepted qualifications + 1 attributed-and-graduated fixture window):**
1. `test_ws6c_m7_fix_native_format_correction.py::…test_exempt_surfaces_byte_identical_to_post_m7_baseline` — M7 exempt-surface digest (accepted qualification, unchanged).
2. `test_ws6c_m7_fix_native_format_correction.py::…test_persona_executor_amendment_recorded` — accepted persona M7 pin (unchanged).
3. `test_ws6d_d5_multiround_deliberation.py::…test_ds18_xm8_manifest_unchanged` — DS18 stale-manifest constant (accepted; live manifest digest `43060214…` verified correct against the pinned stale constant `88747390…`).
4. `test_emr_accepted_output_journal.py::EMJWriteSideConformance::test_emj_w12_no_second_binding_resolver_and_no_replay_wiring` — **attributed to the fixture's 4-line import-window heuristic** (the additive `iteration_record` import line grew the `accepted_output_journal` import block in `stage_executor.py`; `journal_for_execution` remained imported and correct). **Graduated post-sweep** (window 4 → 12 lines, dated comment, D13 item 5) and targeted-tested green (module 24 passed). No product-source change was made after the sweep.

No silent deselection, skipping or xfail. **Suite-once policy satisfied:** no second sweep; zero product-source change after the sweep (the EMJ-W12 graduation is test-assertion reconciliation, targeted-tested individually in D13).

---

## Final Milestone Recommendation

**LE-M3 is implementation-complete and GREEN: AC01..AC28 28/28 PASS.**

- Bounded `for each` and persona-scoped `with` are implemented as TWO DISTINCT constructs sharing ONE governed execution/evidence architecture (commission D-4/D-5) — no second scheduler, no second evaluator (`expression_evaluator.py` unchanged), no second WS-3 resolver, no implicit parallelism, no mutable loop-carried state, no silent result loss, no governance bypass, no fabricated evidence.
- Strict parser regeneration executed end-to-end (3-source reconciliation PASS, ANTLR 4.13.2, 9 artifacts regenerated reproducibly, no manual generated-file edits, grammar epoch advanced via the pipeline).
- FM-M9 production conformance demonstrated per construct through the ordinary production bootstrap pathway with the real SP-A wheel in isolated child processes (INT18).
- XM8 manifest LOCKED at 405 members; drift ledger advances additively 28 → 31 attributed members, zero unexplained; M7 pins unchanged; FCQR unchanged; thirteen standing pauses binding.
- One narrow certified-surface ADDENDUM declared (`chord/conformance/dispositions.py`) plus five recorded test-assertion/fixture graduations — all attributed in D13/D14, none a behavioural golden rewrite, no historical evidence destroyed.

**REQUEST: ACCEPT. STOP before LE-M4 (`on error` Model A′ — NOT RELEASED). LE-M5 (final integration) remains NOT RELEASED. The mandatory pre-closure preservation commission `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01` remains RESERVED and mandatory before WS-LE closure (suite-once policy applies). LOCAL commits only — NO remote push.**
