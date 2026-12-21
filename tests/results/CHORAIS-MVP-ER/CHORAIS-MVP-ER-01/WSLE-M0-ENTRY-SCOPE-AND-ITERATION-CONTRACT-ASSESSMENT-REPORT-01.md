# WSLE-M0 — ENTRY, SCOPE AND ITERATION-CONTRACT ASSESSMENT REPORT (INCORPORATING THE ERROR-HANDLING ADDENDUM) — 2026-12-21

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-01 + ADDENDUM …-ERROR-HANDLING-SCOPE-RECOVERY-AND-TERMINATION-ASSESSMENT-ADDENDUM-01, under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-WORKSTREAM-OPENING-AND-LE-M0-RELEASE-01 — all recorded verbatim at commit `23f399b1`.
**Executor:** Zed (FM-M7 Fugue-Fast) for Authority figurativelycthulhu.
**Entry:** `WSLE-M0-ENTRY-VERIFICATION-REPORT-01.md` — **12/12 PASS**. **Opening record:** `WSLE-WORKSTREAM-OPENING-RECORD-01.md`.
**Method:** Evidence-only; every determination from implementation evidence with file:line citations (read-only inspection, live targeted test runs, live XM8 lockdown). No grammar, AST, IR, runtime, EMR, XM8, M7, FCQR or pause modification. HEAD `23f399b1`, tracked tree clean, digests verified.
**Assessment principle (commission §3):** *"Every question SHALL be answered from implementation evidence, not inferred from the keyword's name."* — applied throughout; several keyword-name expectations were **contradicted** by the code (recorded below).

---

## LE-M0-D01 — Entry and Baseline Verification

12/12 ENTRY PASS (`WSLE-M0-ENTRY-VERIFICATION-REPORT-01.md`). Baselines: WS-7 CLOSED WITH ACCEPTED SUCCESSOR OBLIGATIONS (`60d28071`/`defcf06c`); WS6-D D2 accepted (typed expressions, `let` immutable lexical binding, scalar-only `if`, literal ordinal indexing; suites `test_ws6d_d2l1..l5`); XM8 405/X.M.8/LOCKED with 19 attributed drift members, live-verified; formal WS-LE designation exists in the tranche-map (`:01-ws-le-designation`, COMMISSION-02 §13 — scheduling only until this opening). Python 3.12.13 / pytest 9.2.0 / HEAD `23f399b1`.

## LE-M0-D02 — WS-7 Contract Inheritance Matrix

All ten inherited gates (LE-GOV01/ERR01/ERR02/ROUTE01/PROV01/EMR01/REG01/BIND01/CLI01/PROD01) + LE-LANG01..LANG06 recorded binding in `WSLE-WORKSTREAM-OPENING-RECORD-01.md` §2. Live-verified preservation status at LE-M0: governance refusal fail-closed (router terminates `runtime.policy.*` before error transitions, `transition_router.py:181-201`); canonical taxonomy stable (7 families, `error_registry.py:131-141`); journal closed-vocab integrity (`accepted_output_journal.py:152-184`); replay zero-call/zero-rediscovery (`replay_harness.py:802-803, 879, 1271-1280, 1357`); provider binding `55aba185…` certified; single evaluator confirmed (D03). WSLE-01..06 successor gates from WS7-D0 (`WS7-D0` instrument :441-476) additionally bind the error-handling scope (WSLE-03 ON_ERROR semantics; WSLE-04 handler scope/continuation; WSLE-05 governance/retry/recovery boundaries).

## LE-M0-D03 — Existing `with` Grammar/IR/Runtime Assessment (WITH01..WITH16)

**Headline determination:** `with` is **a compile-time syntactic placeholder for persona-scoped invocation fan-out that was explicitly deferred in WS-1 and never realised.** It parses, lowers, round-trips — and then **fails loudly at the materialisation boundary before any runtime can see it**. It is not iteration, not context binding, not parallel fork.

Structural trace: grammar `scenaWithBlock : WITH (IDENTIFIER | ALL) scenaWithBody`, body admits **only invocation statements** (`chord/grammar/Chord.g4:569-575`); AST `WithBlockAST(target, invocations, source_order)` (`chord/parser/ast.py:862-871, 1937-1960`); IR `WithBlockIR` — docstring *"aggregate with-blocks that scope invocations to specific personas; target: Persona name … or '_all' for all personas"* (`chord/ir/types.py:780-784`, `chord/ir/builder.py:1951-1996`, target `all`→`_all` at `:1972-1973`); carried through effective IR (`chord/ir/effective_builder.py:3708`) and round-trip re-synthesis (`chord/ir/raising.py:497-508`). **The target is an unvalidated persona-name token** — no declared-persona check exists (`chord/ir/validator.py`: zero `with_block` checks; test fixtures use undeclared names, `tests/test_g4_with_blocks.py:85`). Runtime: **zero with-handling anywhere in `chorais/runtime/`**; the sole runtime encounter is the fail-closed gate `ScenaAST.from_effective_ir` → `scena.materialisation.unsupported_with_blocks` — *"persona-scoped invocation execution is not realised in WS-1 and the block invocations would silently vanish at materialisation, so materialisation fails explicitly (EBC-1)"* (`chorais/scena/ast.py:617-643`), surfacing as `ChordIRError` through the bootstrap CLI (`chord/bootstrap/chord_to_scena.py:207-212, 700-719`).

| # | Behaviour | Classification | Evidence |
|---|---|---|---|
| WITH01 | Binds an execution context | **ABSENT** | Target is an unvalidated persona-name token binding nothing (`types.py:780-784`; `Chord.g4:570`) |
| WITH02 | Binds a returned value | **ABSENT** | No result/alias/binding field in AST/IR (`ast.py:862-871`; `types.py:780-785`) |
| WITH03 | Iterates over a returned collection | **ABSENT** | No collection operand anywhere in grammar/IR; no runtime iteration code (grep: zero) |
| WITH04 | Transforms multiple results | **ABSENT** (design-intent wording only) | Docstring frames persona-scoping, not transformation (`types.py:780-781`) |
| WITH05 | Supplies arguments to a stage | **ABSENT** | No argument position in the rule; enclosed invocations carry their own args (`Chord.g4:583-590`) |
| WITH06 | Establishes lexical scope | **ABSENT** | Body is invocations-only; `let`/`if` grammar-excluded from with bodies (`Chord.g4:538-544, 573-575`) |
| WITH07 | Exposes a current-item variable | **ABSENT** | No item variable in grammar/AST/IR/runtime |
| WITH08 | Exposes an index/ordinal | **ABSENT** | Only `source_order` bookkeeping (`types.py:785`) |
| WITH09 | Nested `with` | **ABSENT** (grammatically impossible) | Body admits only `scenaInvocationStmt*` (`Chord.g4:573-575`) |
| WITH10 | Preserves source ordering | **PARTIALLY IMPLEMENTED** (compiler tier only) | Invocation/block order preserved into IR (`builder.py:1640, 1992`); interleaving with stage-level invocations lost at serialisation (`ast.py:962-980`) and `WithBlockAST.source_order` never assigned by the stage-body loop (`ast.py:1798-1815`) |
| WITH11 | Parallel execution (parallel fork) | **DOCUMENTED ONLY — CONTRADICTED** | The "with/as (parallel fork)" label exists only in comments (`Chord.g4:540`; `spec/chord.ebnf:552`); the actual parallel fork is the `> parallel` qualifier (`types.py:831-832`; `chorais/runtime/parallel_coordinator.py:65-72, 405`); with-blocks are legal in ANY stage body and execute nothing (`chorais/scena/ast.py:623-625`) |
| WITH12 | Per-item evidence (journal/EMR) | **ABSENT** | Construct never executes; adjacent per-document `output_index=i` journaling exists for cluster member outputs only (`stage_executor.py:1461-1523`) |
| WITH13 | Per-item error propagation | **ABSENT** | No execution → no item error semantics |
| WITH14 | Replay support | **ABSENT** | No replay references; hydration drop list includes with-block fields (`docs/design/ir/semantic-ownership-map.md:173`); textual round-trip only (`raising.py:497-508`) |
| WITH15 | Production CLI reachability | **INCOMPATIBLE WITH CURRENT CONTRACT** | Any `.chord` containing a with-block **fails at load** with `scena.materialisation.unsupported_with_blocks` (`ast.py:627-644`; test-confirmed `tests/unit/test_ws1_semantic_fidelity_x1a.py:293-309`; conformance disposition REJECTED-LOUD `chord/conformance/dispositions.py:72, 355-365`) |
| WITH16 | Accepted regression fixtures | **PARTIALLY IMPLEMENTED** (compiler tier) | 13 tests: parse/lower/round-trip incl. `_all` normalisation (`tests/test_g4_with_blocks.py:81-320`) + loud materialisation refusal (`test_ws1_semantic_fidelity_x1a.py:293-309`); **zero `.chord` fixtures use `with`; no runtime fixture exists** |

**Sibling-construct contrast:** `as`-blocks ARE reachable (flattened into stage invocations, `chord/ir/builder.py:1085-1102`); `with` is the loud dead-end.

## LE-M0-D04 — Returned-Set and Current-Item Binding Assessment

**Existing returned-set representations (adjacent surfaces):** typed `ListIR(items: list[ValueIR])` (`chord/ir/types.py:107-110`); cluster-member multi-document outputs materialised as a list of documents and journalled **one accepted-output record per document with `output_index=i`** (`chorais/runtime/stage_executor.py:1461-1523`; single-mode aliased members `output_index=0`); stage outputs recorded at `state.accumulated_outputs[stage_id] = canonical_payload(result.outputs)` (`stage_executor.py:811`) with `__last_error__` at `:813`; join results at `:3842`.

**Ordering:** source order preserved into IR; `output_index` provides ordinal identity for multi-document outputs. **Iterability today:** elements are addressable ONLY by **literal** zero-based ordinal segments on WS-3 root paths (`_lookup_path`, `stage_executor.py:11287-11303`; sequence regex `^(0|[1-9][0-9]*)$` `:131`); out-of-range resolves to None and fails loudly at the WS-3 unresolved-path boundary. **Typed:** values are typed at the evaluator level (null/boolean/integer/number/string; `expression_evaluator.py:135-192`). **Empty/multiple behaviour (adjacent):** `multiple`-mode accepted output must be a list or fails loudly (`stage_executor.py:1487-1495`); IO-schema `min_outputs = 1` default (`:2316, 2450`). **Nested collections:** nested sequence traversal works on WS-3 roots (F-L5-06). **Collection mutation during iteration:** N/A today (no iteration exists); accepted-output records are append-only.

**Current-item binding determination (mandatory):** no item binding contract exists today. The coherent resolution contract, reusing accepted architecture only:

1. **Current item = an immutable, iteration-local binding in a child `LexicalScope`** (`scope.child(...)`, `expression_evaluator.py:125-126`) — exactly the accepted D2 branch-scope pattern (`stage_executor.py:8830-8832`, `binding_resolved` events with `"scope": "branch"`). NOT mutable global state; duplicates fail `binding.duplicate`; stage_locals never escape the stage (`:366-371`).
2. **An explicit iterator variable IS necessary** — no implicit item variable exists anywhere; the grammar would introduce it (`for each <name> in <reference>`).
3. **`${item.field}` is WS-3-compatible**: reference operands resolve lexical scope FIRST, then the WS-3 resolver callback (`_evaluate_reference`, `expression_evaluator.py:249-263`), and field access walks mappings on lexical bindings (`_walk_typed_value`, `:195-217`). The item binding therefore resolves through the **single existing resolver**, no new namespace required.
4. **Ordinal binding:** optional; same child-scope mechanism; literal-ordinal addressing of the source collection already works on WS-3 roots.
5. **Lexical index segments remain forbidden** (`binding.lexical_index_segment`, `chord/ir/builder.py:3958-3967`; `chord/ir/validator.py:2179, 2462-2480`) — `item[0]`-style sub-indexing of the item binding would need the computed-indexing decision (D06) to be taken first; do not bundle.
6. **Absent field fails explicitly** (`binding.lexical_path_invalid` / `binding.reference.unresolved_path`); **invalid item type fails with a canonical typed error** (typed-evaluator discipline, no truthiness/coercion).
7. **Provenance:** `binding_resolved` events carry typed value/order/provenance (`stage_executor.py:8606-8627`) — the item binding inherits this; iteration provenance additionally needs the per-iteration evidence class (D08).
8. **Publishing outside the iteration:** governed by the `define` contract (D07) — a loop-body `let` remains iteration/stage-local; wider publication requires `define`.
9. **Replay:** bindings re-evaluate deterministically per attempt; replay reconstructs recorded semantics without reinvocation (W7-M6 machinery) — per-iteration journal identity required for replay of iteration (D08).

## LE-M0-D05 — `with` Versus `for each` Alternatives (Option A/B/C/D)

| Option | Assessment | Evidence |
|---|---|---|
| A: existing iteration syntax under another name | **REJECTED** | `with` executes nothing; no iteration code exists (D03/WITH03) |
| B: distinct abstraction (`with` = context/result binding) | **REJECTED** | `with` binds neither context nor value (WITH01/WITH02) |
| C: lower-level machinery reusable via desugaring | **REJECTED** | `with` has no execution machinery to reuse; it never reaches the runtime |
| D: unrelated construct — separate bounded implementation | **SELECTED** | `with` has no meaningful iteration semantics (all 16 questions evidence-backed); `for each` requires its own bounded implementation |

**Selected determination: Option D, with two binding qualifications:**

1. **Reuse of accepted execution semantics is still mandatory** — not `with`'s machinery (there is none) but the accepted stage-invocation execution path, single evaluator/resolver/scheduler, child-scope binding, per-invocation journaling and W7-M4 routing. `for each` SHALL desugar into ordinary governed stage items in a deterministic source-order sequence — **no second scheduler, no parallelism** (`parallel_coordinator.py` is the ONLY parallel machinery and remains out of scope for `for each`; no implicit parallel execution authorised).
2. **`with`'s meaning SHALL NOT be silently changed.** `with` is a separately deferred persona-fan-out construct with a recorded loud-rejection contract (EBC-1, dispositions REJECTED-LOUD row). A future realisation of `with` (persona-scoped fan-out) is a **separate construct decision outside the scheduled WS-LE scope** — flagged, not commissioned. `for each` SHALL use its own keyword; aliasing it to `with` would silently change the meaning of existing (parseable, round-trippable, fail-closed) `with` constructs and is prohibited.

## LE-M0-D06 — Computed Indexing Contract

**Current state:** literal ordinal indexing only. Grammar `referenceSuffix : DOT mapKey | LBRACKET NUMBER_LITERAL RBRACKET` (`Chord.g4:1190-1193`); comment: "negative and computed indices are grammatically impossible" (`:1181-1184`; `spec/chord.ebnf:76`). Bracket suffixes normalise to dotted integer segments at AST construction — indexing "rides the single existing WS-3 resolver unchanged". Parse-time gate `_validate_literal_index_text` (`chord/parser/ast.py:388-404`); runtime walk `_lookup_path` (`stage_executor.py:11287-11303`). Error classifications existing: out-of-range/missing/empty → `binding.reference.unresolved_path` (F-L5-16); negative/fractional/empty-literal/computed → `ChordParseError` at parse (F-L5-11..15); leading-zero parses then fails closed (F-L5-13); index into scalar fails explicitly (F-L5-17). Lexical bindings reject index segments outright (`binding.lexical_index_segment`).

**Deferral is explicit and ratified:** F-L5-15 — *"`items[abc]` is a rejected computed index: only literal numeric indices are authorised (CHECKLIST-01 D-6; **computed indexing remains deferred to WS-LE**)"* (`test_ws6d_d2l5_indexing.py:670-680`), asserted for both binding-value and conditional positions.

**Contract questions answered (assessment, not implementation):**

| Question | Assessment |
|---|---|
| Integer-only admissibility | YES — evaluated index MUST resolve to a non-negative integer; reuse the typed-evaluator discipline (boolean-only-admissible precedent for conditions) |
| Boolean exclusion | YES — a boolean index fails with a typed machine-readable error (no implicit truthiness; scalar-caveat lineage from the scheduling note §4) |
| Negative indices | Remain grammatically rejected; an evaluated negative integer fails typed (no Python-style wraparound) |
| Out-of-range | Reuse the existing classification: resolves to None → `binding.reference.unresolved_path` at the WS-3 boundary (fail-closed, unchanged) |
| Missing collection | Same boundary (`unresolved_path` / `binding.reference.absent`) |
| Nested indexing | Works through the same path walk (F-L5-06 precedent) |
| Evaluation order | Index operand evaluates BEFORE path resolution, in source order, deterministically; per-attempt re-evaluation consistent with binding/conditional retry semantics (`stage_executor.py:706-733`) |
| Determinism | Preserved — single evaluator, typed oracles, no floats-implicit behaviour |
| WS-3 resolver reuse | MANDATORY and sufficient (LE-LANG01/02) |
| Interaction with current-item bindings | Independent; item bindings resolve through lexical scope first; item sub-indexing requires THIS decision plus lifting the lexical-index-segment prohibition as a separate step |

**Integration point (exact, for the LE-M1 commission):** (1) `Chord.g4` `referenceSuffix` (:1190-1193) + `spec/chord.ebnf` + the inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py` (reconcile-gated regeneration); (2) structured index segments emitted at `chord/parser/ast.py:_reference_segments` (:288-310), relaxing `_validate_literal_index_text` for expression indices only; (3) IR index-kind gates (`chord/ir/builder.py:3752, 3958, 4147, 4229`; `validator.py:2179, 2466`); (4) runtime evaluation best sited at `_resolve_binding_reference_operand` (`stage_executor.py:8973-9020`) — where segments are still structured — reusing `evaluate_expression_operand` (already imported at `:61-66`), requiring a typed non-negative integer before splicing into the dotted path; the string-only `_ws3a_resolve_reference`/`_lookup_path` remain untouched downstream. `chorais/runtime/expression_evaluator.py` is XM8-member-pinned (`abd9c23c…`) — any change is XM8-drift-consumed additively.

## LE-M0-D07 — Immutable `define` Publication Contract

**Absence confirmed:** `define` has NO token, rule, generated-parser occurrence, AST builder, IR builder or runtime surface; the deliberate exclusion is recorded fail-closed (`spec/chord.ebnf:38-41` — "define/for each/on-error statement forms remain outside the grammar (fail-closed posture, COMMISSION-02 6.2)"; `Chord.g4:1306` lexer-comment lists DEFINE among deliberately-omitted keywords).

**Mandatory questions (assessment):**

| Question | Assessment |
|---|---|
| Which scope receives a published binding | Scena/execution-scope (wider than stage); lexical `let` remains stage/branch-local (`stage_locals` cleared per stage, `stage_executor.py:366-371, 835`) |
| Single-assignment | YES — immutable; duplicate publication fails typed (`binding.duplicate` pattern, `expression_evaluator.py:73-91`); no overwrite |
| Publishable from inside a loop | Assessment: YES with per-publication identity; conflicts on re-publication fail typed; loop-carried overwrite prohibited (LANG-D05) |
| Parallel publication hazards | N/A for sequential `for each`; if `define` ever interacts with `> parallel` stages, ordering hazards must be prohibited (determinism, LANG-D07 lineage) — flag for LE-M2 |
| Journalling | Ride accepted precedents: `binding_resolved`/`binding_refused` trace events (`stage_executor.py:8606-8627, 8847-8896`) + accepted-output journal record pattern (`build_accepted_output_record`, `_emr_journal_accepted_output` `:1418+, 1496, 1523`); a new additive publication record class is preferred over overloading existing classes |
| Replay | Publication must be reconstructable from recorded semantics (W7-M6 zero-reinvocation replay); publication record must carry value identity + provenance |
| Conflicting publications | Fail closed — second publication of the same name = typed error, never silent overwrite |
| New IR carriage | YES — mirroring the `binding_decls`/`if_statements` precedent (`chord/ir/effective_builder.py:3725, 3731`): a declared-publication list + validator rules |
| Frozen binding contracts | The WS3A reserved-key vocabulary (`WS3A_RESERVED_KEYS`, `stage_executor.py:381-399`) and binding roots (`WS3A_BINDING_ROOTS` `:360`) are the affected frozen surfaces; a new resolver root (or `stages`-adjacent root) must be additive and governance-reviewed |

## LE-M0-D08 — Bounded `for each` and Evidence Contract

**Smallest viable bounded iteration contract (assessment):** finite input collection (a resolved WS-3 reference or typed list value); **deterministic source-order sequential iteration**; immutable iteration-local current-item child-scope binding (D04); explicit iteration identity (`stage_id` + iteration ordinal); optional ordinal/index binding; per-iteration lexical scope discarded at iteration end (child-scope pattern); **per-iteration governance admission** (each iteration's invocations pass ordinary admission — LE-GOV01; no batch admission shortcut); per-iteration error attribution (canonical taxonomy; a failing item fails the iteration explicitly — no implicit skip/continue/retry); per-iteration journal evidence; replay without reinvocation (W7-M6 recorded-replay machinery consuming per-iteration records); defined empty-collection behaviour (explicit, evidence-recorded; assessment recommends explicit zero-iteration completion record, not silence); defined termination behaviour (loop completes OR fails explicitly; bounded by collection length); **explicit maximum iteration bounds** (a hard ceiling consistent with `runtime_ceilings.*` vocabulary); no implicit retries; no implicit parallelism; no mutable loop-carried state (excluded constructs remain excluded).

**Evidence architecture:** existing record classes cover invocation-level evidence but NOT iteration identity. Assessment: **additive record classes preferred** (per commission §9) — an iteration-start/current-item/ordinal/result evidence record riding the accepted-output-journal precedent (`build_accepted_output_record`; `output_index` multi-document precedent `stage_executor.py:1461-1523`); journal event-kind vocabulary is CLOSED (`accepted_output_journal.py:152-157`) — extension of the vocabulary itself is an EMR-adjacent Authority decision to be taken at LE-M3 commissioning, not by LE-M0. Grammar-carriage precedent: `binding_decls`/`if_statements` effective-IR carriage (`effective_builder.py:3725, 3731`) extends to iteration declarations.

## LE-M0-D09 — `on error` / WS-7 Compatibility

**Existing ON_ERROR is NOT a handler — it is a transition.** Grammar: `scenaTransitionStmt : GOTO IDENTIFIER | WHEN value ARROW IDENTIFIER | ON_ERROR IDENTIFIER` (`Chord.g4:591-595`); parser `TransitionAST(kind="on_error", target_stage=…)` (`chord/parser/ast.py:1931-1935`); canonicalised to type `"error"` (`chorais/scena/canonicalisation/passes/transition_normalisation.py:43`); `ExecutableTransition` with `predicate_ir.kind="error"` and **priority = authored order** (`chorais/runtime/executable_plan.py:21-33, 273`); router fires it only on `status == "error"`, ordered `(priority, transition_id)`, tie → explicit ambiguous-error termination, selection journalled as `transition_selected` with `effective_priority`/`selection_reason`, no-candidate → `terminate_error "unhandled_error"` (`chorais/runtime/transition_router.py:203-404, 39-153`). **Governance refusal is NOT interceptable**: `_contains_policy_violation` terminates error BEFORE error-transition evaluation (`:181-201, 690-705`; refusal-prefix vocabulary `error_registry.py:537-542`).

**Three on_error surfaces exist — do not conflate:** (1) authored transition keyword (above); (2) runtime-internal stage policy `error_handling.on_error` ∈ {fail(default), continue, route_to_error_stage} producing `handled_error` StageResult + `error_classified` journal record (`stage_executor.py:3227-3229, 3350-3428`) — governance/orchestration-surface-authored (`orchestration_surface.py:2723-2763`), NOT chord-grammar-reachable, and a `continue` stage bypasses router error transitions entirely (authored ON_ERROR on such a stage is dead code — precedence hazard); (3) IR `on_error` route blocks (`chord/ir/builder.py:2755-2765, 2892-2906`; emitter `chord/emitter/common.py:654-659`) — representation only. Also found: `outputs["error_stage_id"]` written by `route_to_error_stage` has **no consumer** (`:3415-3421`; repo-grep zero) — a half-wired surface.

**Decisive finding — the runtime error stage EXISTS but is not author-reachable:** `ExecutableStageType` includes `"error"` (`runtime_classes.py:104-111`) and `_execute_error_stage` is fully implemented (`stage_executor.py:8451-8540`): consumes `__last_error__`, `recovery_strategy ∈ {fallback, terminate}`, `fallback_output_bindings`, `handled_error` continuation, governance gate refusing policy-coded/critical errors (`:8483`) — but `scenaTypeAnchor : TOOL|PERSONA|CLUSTER|MEMORY|CUSTOM` (`Chord.g4:451-455`) has **no ERROR**, so authors cannot declare one.

**Overlap determination:** authored `on error` as a *block-scoped lexical handler* would DUPLICATE the W7-M4 transition machinery and require grammar (LANG-D07 branch-exclusions currently block handler statements in branch bodies, `chord/ir/builder.py:1527-1535`), new AST/IR nodes, evaluator/runtime scope changes, and additive journal record classes — a genuine successor-gate item (WSLE-04). The smallest WS-7-compatible authored-handler model is **Model A′: authorise the existing error stage type** (add `ERROR` to `scenaTypeAnchor` + canonicalisation/lowering acceptance) so `on_error <error-stage>` + `error.*` bindings + `__last_error__` become a complete authored handler path with **zero new runtime semantics and zero new journal record classes**. Block-scoped handlers / try-catch: assessed under the addendum (EH-D02), successor-gated.

## LE-M0-D10 — Governance and Replay Preservation

Preservation evidence (live-verified): governance refusal fail-closed and handler-ineligible by refusal-prefix (`error_registry.py:537-542`; `stage_executor.py:8483`; `transition_router.py:181-201`); canonical error identity stable with additive-only original-identity carriage (`chorais/runtime/errors.py:33-69` — `attach_error_origin` never overwrites); non-fabrication: `ErrorTerminationRecord` mandates `original_code_absent_reason` semantics (`accepted_output_journal.py:413-470+`); transition selection deterministic (authored-order priority, tie = explicit termination); replay zero-call/zero-rediscovery (`replay_harness.py:802-803, 879, 1271-1280, 1357, 1674-1683`; `replay_contract.py:281-301`); historical/current governance separation preserved (W7-M6). **Any WS-LE construct inherits these unchanged; no construct may weaken refusal, fabricate evidence or re-invoke during replay.**

## LE-M0-D11 — Parser and Certified-Surface Assessment

Parser pipeline: `spec/chord.ebnf` + inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py` (reconcile gate `scripts/reconcile_grammar.py --check`) → `scripts/rebuild_chord_parser.sh` → ANTLR 4.13.2 → `chord/parser/generated/{ChordParser,ChordLexer,ChordVisitor}.py` + `.tokens`/`.interp` + `ast_model_v2.{json,py}`; hand-written `chord/parser/ast.py` imports the generated modules. The dynamic emitter is DEPRECATED (refuses without `CHORD_ALLOW_LEGACY_EMITTER=1`). **Certified-surface consumption of any grammar change:** XM8 drift on the 3 generated parser members + `chord/parser/ast.py` + the 6 `chord/ir/*` members (all pinned, currently MATCH); grammar epoch string `HITL-3-BATCH-M` in `locked_surfaces` requires an Authority epoch move; `run_chord.py` (`55aba185…`) re-certification if the bootstrap surface is touched; M7 exposure on the nine-pinned spine (inventory in `WSLE-WORKSTREAM-OPENING-RECORD-01.md`) — ledger-append + checkpoint-accepted is the established route for drift; a semantics change to pinned runtime surfaces needs a DEC-style re-pin (precedent DEC-3). Also: an EBC-1-relevant construct-fate change (e.g. ever realising `with`) requires retiring the `ast.py:627-643` gate AND the dispositions REJECTED-LOUD row (`chord/conformance/dispositions.py:355-365`) under separate Authority.

## LE-M0-D12 — FM-M9 Production-Conformance Requirements

Per LE-PROD01, each implemented construct must be reachable through its intended authorised interface with production evidence (consumer, interface, reachability, governance admission, provider/model identity where applicable, typed output, error behaviour, replay qualification, successor ownership). Current posture of the four deferred constructs: **all four are fail-closed absent** (parse-or-grammar rejection; `with` additionally REJECTED-LOUD at materialisation) — FM-M9 classifies each today as effectively TEST-ONLY/compiler-tier with the executable surface a **PRODUCTION GAP by recorded design deferral**, not an authorised-but-broken surface. FM-M9 SHALL NOT be read as demanding CLI/API exposure of every internal capability (governance/platform restrictions binding). Post-implementation, each LE-M milestone's "Production execution demonstrated" checklist row applies.

## LE-M0-D13 — Parent Analytical Fixtures F01..F20 (20/20)

| F | Requirement | Result | Evidence |
|---|---|---|---|
| F01 | Existing with grammar identified | PASS | `Chord.g4:569-575, 1129, 1274`; `spec/chord.ebnf:579-580` |
| F02 | with AST/IR representation | PASS | `WithBlockAST` `ast.py:862-871`; `WithBlockIR` `types.py:780-785, 837`; `builder.py:1951-1996`; `effective_builder.py:3708` |
| F03 | with runtime behaviour | PASS (demonstrates ABSENT) | Zero with-handling in `chorais/runtime/`; loud gate `chorais/scena/ast.py:617-643` |
| F04 | with production reachability | PASS (demonstrates INCOMPATIBLE) | Bootstrap pipeline `chord_to_scena.py:15-24, 207-212`; test `test_ws1_semantic_fidelity_x1a.py:293-309`; dispositions REJECTED-LOUD `dispositions.py:72, 355-365` |
| F05 | Returned-set representation identified | PASS | `ListIR` `types.py:107-110`; multi-document `output_index=i` `stage_executor.py:1461-1523`; `accumulated_outputs` `:811` |
| F06 | Current-item reference behaviour established | PASS (ABSENT; resolution contract proposed) | D04; lexical-first reference resolution `expression_evaluator.py:249-263`; field walk `:195-217` |
| F07 | Empty collection behaviour established | PASS (no with semantics; adjacent precedents recorded) | `stage_executor.py:1487-1495, 2316, 2450`; collective-empty `:1565-1573` |
| F08 | Multiple-item ordering established | PASS | Source order → IR; `output_index` ordinals |
| F09 | Nested-item scope assessed | PASS (grammatically impossible for with) | `Chord.g4:573-575` |
| F10 | Existing ordinal indexing verified | PASS | `referenceSuffix` `Chord.g4:1190-1193`; `_lookup_path` `stage_executor.py:11287-11303`; F-L5-11..17 classifications |
| F11 | Computed indexing gap established | PASS | F-L5-15 ratified deferral; integration chain D06 |
| F12 | Existing let scope verified | PASS | Stage + branch child scopes, immutable, stage-local; D04 |
| F13 | define publication gap established | PASS | Absent everywhere; fail-closed posture `spec/chord.ebnf:38-41`; D07 |
| F14 | Existing iteration evidence assessed | PASS (absent for with; per-document precedent) | `stage_executor.py:1461-1523`; journal vocabulary `accepted_output_journal.py:152-184` |
| F15 | Existing replay compatibility assessed | PASS (with never reaches replay; hydration drop) | `docs/design/ir/semantic-ownership-map.md:173`; `raising.py:497-508` |
| F16 | on error/ON_ERROR overlap established | PASS | Three-surface inventory D09 |
| F17 | WS-7 error taxonomy compatibility assessed | PASS | 7 families / ~179 codes; handler-eligibility vocabulary `error_registry.py:537-556, 163-178` |
| F18 | Governance-refusal precedence assessed | PASS | `transition_router.py:181-201, 690-705` — refusal terminates before error transitions |
| F19 | Parser/certified-surface impact assessed | PASS | D11 |
| F20 | Minimum implementation sequence recommended | PASS | D15/D16 |

## LE-M0-D14 — Parent Acceptance Criteria AC01..AC24 (24/24)

| AC | Assessment | Result |
|---|---|---|
| AC01 | WS-7 closure and successor authority verified | PASS (ENTRY01/02; `23f399b1` instruments) |
| AC02 | D2 implementation baseline reconciled | PASS (suite inventory + reports; evaluator/resolver trace) |
| AC03 | Existing with semantics established | PASS (D03: placeholder, never executes) |
| AC04 | with production reachability established | PASS (INCOMPATIBLE — fails at load) |
| AC05 | with vs for each overlap resolved | PASS (Option D selected, two qualifications) |
| AC06 | Current-item binding contract proposed | PASS (D04: immutable iteration-local child scope; explicit iterator var; WS-3-compatible field refs) |
| AC07 | Returned-set types and ordering established | PASS (D04) |
| AC08 | Empty/nested collection behaviour assessed | PASS (F07; nested traversal precedent) |
| AC09 | Existing lexical binding reused | PASS (child-scope reuse mandated; no new binding engine) |
| AC10 | Computed indexing scope established | PASS (D06 incl. exact integration chain) |
| AC11 | Immutable define scope established | PASS (D07) |
| AC12 | Bounded for each contract established | PASS (D08) |
| AC13 | Per-iteration identity/evidence specified | PASS (D08; additive record classes preferred) |
| AC14 | Governance admission preserved | PASS (per-iteration ordinary admission; LE-GOV01 binding) |
| AC15 | Canonical error taxonomy preserved | PASS (D10) |
| AC16 | on error/ON_ERROR compatibility assessed | PASS (D09) |
| AC17 | Pause #12 requirements identified | PASS (ENTRY10; EH-D10 — exception NOT granted) |
| AC18 | Journal/replay compatibility assessed | PASS (D08/D10) |
| AC19 | Grammar/parser impact identified | PASS (D11) |
| AC20 | XM8/M7 and standing-pause impact identified | PASS (D11 + opening record) |
| AC21 | FM-M9 production-surface requirements identified | PASS (D12) |
| AC22 | Deferred/excluded features preserved | PASS (mutable variables/unbounded loops excluded; arithmetic backlog; `with` realisation flagged as separate decision, NOT commissioned) |
| AC23 | Milestone boundaries and dependencies proposed | PASS (D15) |
| AC24 | Minimum implementation recommendation returned | PASS (D16) |

---

# ERROR-HANDLING ADDENDUM DELIVERABLES (EH-D01..D13)

## EH-D01 — Existing ON_ERROR Contract Inventory

See D09. Authored `on_error <stage>` = transition (kind `"error"`, authored-order priority, router-selected, journalled); runtime `error_handling.on_error` stage policy (fail/continue/route_to_error_stage; `handled_error` bypasses router error transitions — precedence hazard recorded); IR route blocks (representation); unauthor-reachable error stage type with recovery_strategy fallback/terminate; `error.*` binding root → `__last_error__` (`stage_executor.py:360, 10351-10357, 9068`). Journal coverage: `error_raised`, `error_classified` (dispositions handled/unhandled/refused/unavailable), `transition_selected`, `termination` (closed vocabulary `accepted_output_journal.py:152-184`); `GovernanceEvidenceRecord` `:329`; `ErrorTerminationRecord` `:367`.

## EH-D02 — Stage/Block/try-catch-finally Alternatives (Models A/B/C)

| Model | Assessment | Determination |
|---|---|---|
| A: stage/Scena-level `on error` | Reuses W7-M4 transitions + the EXISTING runtime error stage; minimal language expansion; preserves error ownership; **gap is purely author reachability** | **PREFERRED — smallest model supporting accepted use cases; zero new runtime semantics if realised via ERROR stage-type authorisation** |
| B: block-scoped `on error` | Needs grammar (LANG-D07 currently excludes), new AST/IR, scope machinery, additive record classes; risks competing routing semantics; lands in WSLE-04 deferred scope | SUCCESSOR-GATED — not recommended for the first handler milestone |
| C: try/catch/finally | Provides no capability beyond A(+B eventually) for MVP needs; `finally` is greenfield (see EH-D07); cleanup/finalisation must not override original dispositions | **DEFERRED — no MVP necessity established** |

## EH-D03 — Error Matching and Handler Precedence

Existing machinery matches errors by: stage result status (router trigger); canonical code classification (7 families; `handler_eligibility` per `TaxonomyEntry`, refusal-prefix handler-ineligibility `error_registry.py:537-556`); recoverability classes FAIL_STOP / RETRYABLE_DETERMINISTIC / RECOVERABLE_FALLBACK / COMPENSATING_ACTION_REQUIRED (`:17-28, 96-105` — classification only, no executor). Precedence today: governance refusal (terminal) > error-status transitions (authored order; tie = explicit ambiguous-error termination) > conditional/always transitions. **Exact-code > family matching is NOT implemented** anywhere — a future authored-matching contract would extend `handler_eligibility`; assessment: exact canonical code outranks family; nearest-lexical-handler precedence applies only to block-scoped handlers (Model B, successor-gated); a stage-level ON_ERROR vs block-handler precedence question is therefore deferred with Model B. Governance errors remain uninterceptable in all models (LE-GOV01 / EH-D08).

## EH-D04 — Call-Trace and Diagnostic Visibility Matrix

| Field | Runtime | Journal/EMR | CLI envelope | Authored Chord | Replay |
|---|---|---|---|---|---|
| Execution ID | ✅ (`admissibility.py:1382-1392`) | ✅ (journal header) | ✅ (`cli/main.py:1522-1530`) | ❌ | ✅ |
| Scena identity | ✅ (`runtime_classes.py:362-376`) | ✅ | ✅ (EM02/EM03) | implicitly (own source) | ✅ |
| Stage identity | ✅ | ✅ (every record) | ✅ (via `runtime_result.trace`) | partial (`error.*` payload; stage-id reachability unverified) | ✅ |
| Invocation identity | ✅ (`runtime_classes.py:103`) | ✅ | ✅ (via runtime_result) | ❌ | ✅ |
| Persona/member identity | ✅ (`run_chord.py:577-599`; `stage_executor.py:4315+`) | ✅ (`persona_provenance` → `persona_resolution_hash`) | ✅ (trace + EM keys) | ❌ | ✅ |
| Tool/provider identity | ✅ | ✅ (`provider_metadata` → EM04-07 hashes) | ✅ | ❌ (provider resolution opaque by design) | ✅ |
| Canonical error code | ✅ (`runtime_classes.py:163-168, 958-979`) | ✅ | ✅ (`canonical_errors` + `last_error`; `cli/main.py:53-76, 426`) | ✅ (`error.*` root) | ✅ (`replay_harness.py:1357`) |
| Original diagnostic code | ✅ (`errors.py:18-30`; `TaxonomyEntry.original_code`) | ✅ (ErrorTerminationRecord + `original_code_absent_reason`) | ✅ (metadata) | ✅ (via `error.metadata`) | ✅ (recorded semantics) |
| Causal-chain refs | ✅ (`transition_router.py:106-115`) | ✅ | ✅ (metadata) | ❌ (not bound) | ✅ |
| Transition-selection evidence | ✅ (`NextStep` route_kind/priority/reason) | ✅ (`transition_selected`) | ❌ **not surfaced** (zero journal-record references in `chorais/cli/*.py`) | ❌ | ✅ |
| Journal record reference | ✅ (`event_reference`) | ✅ | ❌ (journal not in envelope) | ❌ | ✅ |
| Source location / authored construct | ⚠️ (`ScenaError.ast_path/semantic_path` compile-tier; runtime canonical errors carry origin surface only, NO source line) | ❌ | ⚠️ (lint rows only, not run envelope) | implicitly | ✅ (authored-source digest EM keys, `cli/main.py:187-211`) |

Security/visibility restrictions found: memory-governance redaction (`memory_governance.py:54-118`); registry admission redacted to key-names-only (`providers/registry.py:367-413`; `memory/registry.py:341-387`); stack-trace normalisation (`natos/hardening.py:273-283`); refused values never disclosed (`cli/main.py:1533-1535`). **Flag (successor obligation): no blanket secret-redaction layer exists on canonical-error `metadata` reaching the CLI envelope** — any handler-visible trace design MUST bound this surface (no unrestricted stack-trace exposure is authorised).

## EH-D05 — Graceful Termination and Failed-Complete Contract

Existing outcome vocabulary: `StageResultStatus ∈ {success, error, handled_error}` (`runtime_classes.py:101`); `NextStepKind ∈ {next_stage, terminate_success, terminate_error}`; `RuntimeResult.status ∈ {success, error, terminated}` (`runtime_loop.py:142, 668` — terminal-stage success is `"terminated"`); execution-engine layer uses `success|failed` (`execution_engine.py:315, 443`). Termination evidence (ErrorTerminationRecord + `termination` record) is written BEFORE loop exit and BEFORE outcome assignment — **evidence finalisation is independent of outcome**. Analytical-state mapping (labels only, NOT authorised runtime states): COMPLETED_SUCCESS ≈ terminal-success path; **COMPLETED_FAILED ≈ `terminate_error` with finalised evidence — already representable today**; SUSPENDED_RECOVERABLE / SUSPENDED_BLOCKED — **ABSENT** (zero SUSPENDED/ABORTED/PAUSED/CHECKPOINT/RESUME tokens in `chorais/runtime/`); ABORTED — no equivalent. **No journal finalisation step exists** (journal is in-memory, execution-scoped, "not a recovery or checkpoint facility", `accepted_output_journal.py:16-25`; lifetime disposal = `release_execution` `:1526`). **No automatic freeze-on-error; no restart-eligibility concept exists.** `restart_from_stasis` (`admissibility.py:1376-1445`) is a governance-admission/audit surface for a NEW execution (identity re-validation, epoch-drift detection), NOT execution recovery — no state transfer. Handler outcomes: handled-and-continued = `handled_error` (exists at stage-policy level); handled-and-terminated = `recovery_strategy: terminate` on an error stage (exists, unauthor-reachable); unhandled = router `unhandled_error` termination (exists).

## EH-D06 — Restart, Recovery, Retry and Replay Separation

**Recorded replay:** zero provider/tool reinvocation, zero Registry/CSP rediscovery — machine-verified strings and flags (`replay_harness.py:802-803, 879, 1271-1280, 1357, 1674-1683`; `replay_contract.py:281-301`; `JOURNAL_REUSE_FAILURE` `:398-402`). **Restart:** ABSENT as execution resumption (`restart_from_stasis` is admission-only, see EH-D05). **Recovery:** ABSENT — only classification vocabulary (`admissibility.py:679-695` dormant ladder) + the error-stage `recovery_strategy` knob; retired code under `archive/retired/` excluded. **Retry EXISTS at two layers — recorded, not presumed absent:** (i) stage policy `StagePolicy.max_retries` with `error_handled` events carrying `retry_attempt` (`executable_plan.py:77-90`; `stage_executor.py:800-815`); (ii) provider-level deterministic retry/fallback (`execution/provider/retry_fallback_runtime.py:26-80`; wired `ProviderExecutionRuntime:33-38, 106-108`; authored per-invocation policies `scena_invocation.py:366-373`). **Distinctions SHALL hold:** replay ≠ restart ≠ recovery ≠ retry; no implicit retry (retries are explicitly authored/configured only); Pause #12 binds recovery machinery.

## EH-D07 — `finally` and Cleanup Feasibility

Evidence of absence: zero `finally` in grammar; zero `compensat|rollback|teardown|undo|finally` in `chorais/runtime/`; `COMPENSATING_ACTION_REQUIRED` is classification-only; `cleanup_actions: tuple()` placeholder (`orchestration_surface.py:6093`); implicit-fallback detection (`chord/ir/builder.py:1764-1770`) is a detection concept with no implementation. Assessment: a future finalisation construct would be greenfield; design principle per addendum §9 — must run under ordinary governance admission, must not silently override the original error/governance disposition, cleanup failure must not erase the original failure, no universal crash-guarantee. **Deferred; no MVP necessity established.**

## EH-D08 — Governance and Security Preservation

Refusal precedence fail-closed at every layer (`transition_router.py:181-201`; `stage_executor.py:8483`; refusal-prefix handler-ineligibility `error_registry.py:537-542`); non-fabrication binding (`original_code_absent_reason`); an authored handler SHALL NOT convert a governance refusal into authorised execution — observable refusal handling (e.g. recording disposition) is distinct from permission to resume the refused operation, and no resume pathway exists or is authorised. Secret-redaction flag from EH-D04 recorded as a successor security obligation for any handler-visible trace.

## EH-D09 — Journal/EMR and Evidence Implications

Closed event-kind vocabulary (`error_raised | error_classified | transition_selected | termination`, `accepted_output_journal.py:152-157`) + dispositions `:162-167` + termination kinds `:180-184` fully cover stage-level handling lifecycle. Handler-scope entry/exit, iteration identity and publication evidence are NOT distinguished today — additive record classes preferred (D07/D08); vocabulary extension itself is an EMR-adjacent Authority decision at milestone commissioning.

## EH-D10 — Pause #12 and Certified-Surface Assessment

Pause #12 (ADR-0137 snapshot/preservation pause): "Runtime implementation of preservation/snapshot/recovery surfaces" deferred absent separate authorisation; IN FORCE — conditional (ADR-0162 architecture ratified, IMPLEMENTATION PENDING; "no recovery implementation performed or authorised"). **Exact boundary identified:** LE-M4 work that implements handler *dispatch, error classification, transition selection or evidence journalling* is NOT per se a preservation/snapshot/recovery surface; LE-M4 work that implements recovery/restart/checkpoint/resume machinery (including any SUSPENDED_* lifecycle states) IS Pause #12-restricted and would require a specific Authority exception — **identified, NOT granted by LE-M0**. WS7-D0 successor gates WSLE-03/04/05 additionally bind ON_ERROR semantics, handler scope/continuation and governance/retry/recovery boundaries. Certified surfaces for any error-handling change: `transition_router.py`, `stage_executor.py`, `error_registry.py`, `accepted_output_journal.py`, `replay_contract.py`/`replay_harness.py` (XM8 members; four already in the 19-member attributed-drift state), plus M7 spine exposure.

## EH-D11 — EH-F01..F20 (20/20)

| F | Requirement | Result | Evidence anchor |
|---|---|---|---|
| F01 | Existing stage-level ON_ERROR semantics | PASS | D09 |
| F02 | Existing handler grammar | PASS (transition-only; no handler block) | `Chord.g4:591-595` |
| F03 | Existing block-scope capability | PASS (ABSENT; LANG-D07 exclusions) | `chord/ir/builder.py:1527-1535` |
| F04 | Nested handler feasibility | PASS (assessment: successor-gated, Model B) | EH-D02 |
| F05 | Exact-code error matching | PASS (ABSENT; assessment position recorded) | EH-D03 |
| F06 | Error-family matching | PASS (via handler-eligibility/refusal-prefix vocabulary) | `error_registry.py:537-556` |
| F07 | Handler precedence | PASS (authored-order; tie = explicit termination) | `transition_router.py:300-342` |
| F08 | Governance-refusal precedence | PASS (refusal terminal, pre-transition) | `:181-201` |
| F09 | Error trace availability | PASS (EH-D04 matrix) | — |
| F10 | Handler-visible diagnostic scope | PASS (bounded; redaction flag recorded) | EH-D04/EH-D08 |
| F11 | Handled-and-continued outcome | PASS (`handled_error` exists at stage-policy level) | `stage_executor.py:3350-3428` |
| F12 | Handled-and-terminated outcome | PASS (error-stage `recovery_strategy: terminate`; unauthor-reachable) | `:8451-8540` |
| F13 | Unhandled terminal failure | PASS (`terminate_error "unhandled_error"`) | `transition_router.py:385-404` |
| F14 | Failed-but-complete representation | PASS (COMPLETED_FAILED representable; evidence finalisation independent of outcome) | EH-D05 |
| F15 | Restart eligibility after failure | PASS (ABSENT — none; no automatic eligibility) | EH-D05 |
| F16 | Recorded replay of failed execution | PASS (W7-M6 error-termination replay, zero-reinvocation) | `replay_harness.py:1357` |
| F17 | Recovery vs replay distinction | PASS (EH-D06) | — |
| F18 | finally cleanup feasibility | PASS (greenfield; deferred) | EH-D07 |
| F19 | Cleanup failure precedence | PASS (assessment principle: cannot erase original failure) | EH-D07 |
| F20 | Minimum LE-M4 implementation recommendation | PASS | EH-D13/D15 |

## EH-D12 — EH-AC01..AC16 (16/16)

| AC | Determination | Result |
|---|---|---|
| AC01 | Existing ON_ERROR contract established | PASS |
| AC02 | Stage-only vs block-scoped compared | PASS (Model A′ preferred) |
| AC03 | try/catch/finally feasibility assessed | PASS (deferred; no MVP necessity) |
| AC04 | Nested-handler precedence proposed | PASS (deferred with Model B; exact>family position recorded) |
| AC05 | Error matching and classification defined | PASS (EH-D03) |
| AC06 | Governance refusal preserved | PASS (uninterceptable in all models) |
| AC07 | Call-trace availability inventoried | PASS (EH-D04) |
| AC08 | Handler-visible evidence boundary established | PASS (bounded; redaction successor obligation) |
| AC09 | Graceful termination semantics assessed | PASS (handled-continue/terminate/unhandled all evidenced) |
| AC10 | Failed-but-complete outcome assessed | PASS (representable today; analytical labels only) |
| AC11 | Restart eligibility distinguished from failure | PASS (none exists; explicit-only) |
| AC12 | Replay distinguished from restart/recovery | PASS (EH-D06; retry layers recorded) |
| AC13 | finally cleanup semantics assessed | PASS (EH-D07) |
| AC14 | Journal and evidence implications established | PASS (EH-D09) |
| AC15 | Pause #12 and certified-surface implications identified | PASS (EH-D10) |
| AC16 | Minimum LE-M4 implementation recommendation returned | PASS (EH-D13) |

## EH-D13 — Minimum LE-M4 Implementation Recommendation

1. **Model A′ (recommended):** authorise the ERROR stage type in `scenaTypeAnchor` + canonicalisation/lowering acceptance, making `on_error <error-stage>` + `error.*` bindings a complete authored handler path — new authored surface, **zero new runtime semantics, zero new journal record classes**; governance gate already refuses policy-coded/critical errors in the error stage.
2. Record the `error_handling.route_to_error_stage` half-wired surface (`outputs["error_stage_id"]` has no consumer) and the `handled_error`-bypasses-router precedence hazard as explicit LE-M4 design inputs — do not silently wire either.
3. Block-scoped handlers and try/catch/finally: remain successor-gated behind WSLE-04 + Pause #12; no exception granted by LE-M0.
4. The dormant `on_error` transition attribute read in the bootstrap router (`run_chord.py:324`; attribute does not exist on `ExecutableTransition`, AD-7 note `transition_router.py:707-714`) is recorded as a dormant-branch observation, not a defect.

---

## LE-M0-D15 — Final Milestone Allocation (provisional checklist ratification request)

The provisional LE-M1..M5 structure is **RETAINED with one refinement**, justified by evidence:

| Milestone | Provisional | Ratification request | Justification |
|---|---|---|---|
| LE-M1 Computed indexing | 1st | **CONFIRMED 1st — smallest** | Single integration seam (`_resolve_binding_reference_operand`), evaluator reuse already wired, ratified deferral F-L5-15, existing error classifications reusable |
| LE-M2 Immutable define | 2nd | **CONFIRMED 2nd** | New IR carriage + publication record class + resolver root — depends on LE-M1's evaluated-index/referencing groundwork; loop-publication conflicts need LE-M3's iteration semantics |
| LE-M3 Bounded for each | 3rd | **CONFIRMED 3rd — largest** | New iteration machinery + additive evidence record classes + per-iteration governance admission; depends on LE-M1 (item sub-references) and LE-M2 (publication from loops) |
| LE-M4 on error | 4th | **CONFIRMED 4th, SCOPE REFINED** | Recommended scope = Model A′ (ERROR stage-type authorisation) + handler-matching contract + LE-M4 checklist extension per addendum §13; block-scoped handlers/try-catch/finally remain successor-gated (WSLE-04 + Pause #12) — a possible LE-M4b if the Authority later commissions Model B |
| LE-M5 Final integration | 5th | **CONFIRMED 5th** | Unchanged |

Dependency note: LE-M4 is independent of LE-M1..M3 in machinery terms but sequenced last per the provisional checklist; the Authority may reorder LE-M4 earlier if Model A′ is commissioned first (it touches no iteration surfaces).

## LE-M0-D16 — Implementation Commission Recommendation

1. Issue the **LE-M1 computed-indexing implementation commission** first, scoped to: grammar/EBNF/grammar_text reconcile-gated change (`referenceSuffix` expression alternative), structured index-segment lowering, IR gate extension, runtime evaluation at `_resolve_binding_reference_operand` reusing `evaluate_expression_operand` with typed non-negative-integer admissibility (boolean/float/string/negative/nil rejected typed), unchanged `_lookup_path` classifications, parser regeneration per D11, full positive + typed-negative fixture set, XM8/M7 ledger consumption, FM-M9 production-conformance evidence, targeted regression, STOP at milestone boundary.
2. Design-rule carry-forwards (binding on LE-M1..M5): single evaluator/resolver/scheduler; immutable binding discipline; `with` meaning unchanged and realisation out of scope; no implicit parallelism/retry/recovery; governance refusal uninterceptable; replay zero-reinvocation; additive record classes preferred; vocabulary extension = Authority decision.
3. Successor obligations flagged by this assessment (recorded, not commissioned): handler-visible-trace secret redaction; transition-selection evidence/journal invisibility in the CLI envelope; runtime canonical errors carrying no authored source location; `RuntimeResult.status` vs execution-engine vocabulary divergence; `error_stage_id` half-wired consumer; dormant bootstrap `on_error` attribute read.

## ASSESSMENT TOTALS

**Parent:** WITH01..WITH16 16/16 evidenced · F01..F20 **20/20** · AC01..AC24 **24/24**. **Addendum:** EH-F01..F20 **20/20** · EH-AC01..AC16 **16/16**. Combined **40/40 fixtures + 40/40 acceptance assessments** — every question answered from implementation evidence; several keyword-name expectations contradicted and corrected (with is not parallel fork; ON_ERROR is not a handler; retry exists; failed-but-complete is representable). Per commission §12 of the AC rules: a PASS indicates the question is ANSWERED, not that any capability is implemented — all four deferred constructs remain fail-closed absent.

## DISPOSITION

**GREEN** — the LE-M0 evidence-only assessment is complete, grounded and unblocked; no entry intervention was required (12/12); no unexplained drift; no preservation violation; XM8/M7/FCQR/pauses untouched.

**REQUEST: IMPLEMENT** — Zed requests that the Authority (a) ratify this LE-M0 assessment and the D15 milestone allocation (LE-M1 first, LE-M4 scope refined to Model A′), and (b) issue the LE-M1 computed-indexing implementation commission per D16.

**STOPPED before LE-M1 and LE-M4 implementation.** No behavioural implementation performed; all records additive; scratch excluded; local commits only; no remote push.
