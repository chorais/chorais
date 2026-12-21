# WS-LE LE-M2 — Immutable `define` Publication Implementation Report

- **Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01` (recorded verbatim in this directory).
- **Authority:** figurativelycthulhu · **Executor:** Zed (FM-M7 Fugue-Fast)
- **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-LE, Language Evolution · **Milestone:** LE-M2
- **Status:** IMPLEMENTATION COMPLETE — GREEN / REQUEST: ACCEPT · STOP before LE-M3.
- **Recording HEAD at opening:** `450836fa` (branch `main`), tracked tree clean at opening; all LE-M2 work in this working tree, committed after this report (two local commits; no remote push).

---

## LE-M2-D01: Opening Baseline and Certified-Surface Register

**Opening baseline (verified live):** branch `main`, HEAD `450836fa` (WS-LE LE-M1 final-acceptance recording commit), tracked tree clean, XM8 manifest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED, drift ledger **25 attributed, zero unexplained** (19 pre-existing + 6 LE-M1), M7 pins unchanged, FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED), thirteen standing pauses binding. LE-M1 acceptance record and LE-M2 commission both verified present at HEAD. Pre-M1 rollback anchor `46c7172a` verified recorded.

**Certified-surface register (SHA-256, opening = `git show 450836fa:<path>`, live = working tree; all values recomputed independently this session):**

| Surface | Opening | Live | Disposition |
|---|---|---|---|
| `spec/chord.ebnf` | `7d8fee67…` | `da9b6e3a…` | CHANGED — canonical define grammar |
| `scripts/generate_chord_g4_from_spec.py` | `7551f399…` | `6cf66b8e…` | CHANGED — grammar-text reconciliation |
| `chord/grammar/Chord.g4` | `7873746c…` | `53f397cc…` | CHANGED — regenerated/reconciled grammar |
| `chord/parser/generated/Chord.interp` | `0687ed61…` | `8237299b…` | CHANGED — regenerated |
| `chord/parser/generated/Chord.tokens` | `8a9f3e17…` | `67f9e673…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.interp` | `d03af908…` | `e5a23023…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.py` | `0d43493a…` | `c8fc0e64…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.tokens` | `8a9f3e17…` | `67f9e673…` | CHANGED — regenerated |
| `chord/parser/generated/ChordParser.py` | `fc2221cf…` | `d362843f…` | CHANGED — regenerated |
| `chord/parser/generated/ast_model_v2.json` | `2f9a18d3…` | `d30dfb4f…` | CHANGED — regenerated |
| `chord/parser/generated/ast_model_v2.py` | `ec5c0cb5…` | `ddc49105…` | CHANGED — regenerated |
| `chord/parser/ast.py` | `281cab53…` | `4cee424f…` | CHANGED — kind carriage |
| `chord/ir/builder.py` | `682b0b69…` | `8040ea6c…` | CHANGED — define IR + root mirror + branch rejection |
| `chord/ir/types.py` | `21d153da…` | `d83f785f…` | CHANGED — additive `kind` field (carriage only) |
| `chorais/runtime/stage_executor.py` | `3212c061…` | `2a0bf243…` | CHANGED — publication seam + `definitions` root |
| `chorais/runtime/accepted_output_journal.py` | `0f26bf15…` | `27742916…` | CHANGED — additive publication record contract |
| `chorais/scena/ast.py` | `47fe7b6c…` | `6114a63d…` | CHANGED — materialisation carriage (addendum, below) |
| `spec/grammar-guards-reserved-words.pin` | `16fb7dec…` | `80c78c3d…` | CHANGED — additive reserved word `define` |
| `chord/ir/validator.py` | `103681ca…` | `103681ca…` | UNCHANGED |
| `chord/ir/effective_builder.py` | `6caa0aeb…` | `6caa0aeb…` | UNCHANGED |
| `chorais/runtime/expression_evaluator.py` | `d7fa0465…` | `d7fa0465…` | UNCHANGED — single evaluator reused |
| `chorais/runtime/replay_contract.py` | `4ed52378…` | `4ed52378…` | UNCHANGED |
| `chorais/runtime/replay_harness.py` | `0a38fbc4…` | `0a38fbc4…` | UNCHANGED |
| `chord/emitter/common.py` | `3bbc8f50…` | `3bbc8f50…` | UNCHANGED |
| `chord/bootstrap/run_chord.py` | `55aba185…` | `55aba185…` | UNCHANGED |
| `chorais/runtime/context_builder.py` | `ca172512…` | `ca172512…` | UNCHANGED |

**Certified-surface ADDENDUM (declared per LE-M1 precedent).** `chorais/scena/ast.py` was not on the commission §8 candidate list but required the minimum additive materialisation carriage: a new `_scena_binding_decl_payload` helper (27-line delta) that materialises a stage binding declaration add-only — `let` payloads stay **byte-identical** to the accepted D2-L3 contract (`{type, name, value, source_order}`); a `define` declaration (`BindingDeclIR.kind == 'define'`) additionally carries `kind: "define"` so the runtime publication seam can distinguish the authored construct. Without this carriage, materialisation would **silently degrade every define to a let** (an EBC-1-class failure the fixtures were designed to catch — INT02/INT05 exercise the carriage at AST and scena-config level). Recorded as a narrow certified-surface addendum, attributed in D14, reported to the Authority here; no other out-of-list surface was touched. `REJECTED-LOUD` `scena.materialisation.unsupported_with_blocks` remains intact in the same file (verified — LE-M3 gate untouched).

**Minimum-change confirmation:** no second evaluator (`expression_evaluator.py` unchanged), no second WS-3 resolver (single `_ws3a_resolve_reference` path), no scheduler change, `ir/validator.py` / `ir/effective_builder.py` / `replay_contract.py` / `replay_harness.py` / `emitter/common.py` all byte-identical.

**Certification discipline applied:** exact SHA-256 values recomputed (table above), XM8 membership verified via the lockdown population (D14), M7 pin status verified unchanged, all thirteen standing pauses preserved, no FCQR mutation, no scratch file included (untracked `tests/results/.../WSLE-M2-FIXTURES/work/` and fixture-run scratch remain excluded).

---

## LE-M2-D02: `define` Language and Publication Contract

**Authored form (implemented exactly as commissioned §2.1):**

```chord
stage Prepare {
    define answer = ${stages.Generate.output.response}
}
```

- `define name = <expression>` is authored at stage-body level, riding the existing `ScenaBindingStmt` grammar row extended to `("let" | "define")`.
- **`let` semantics byte-identical:** stage/branch-local lexical scope, immutable, accepted D2-L3 contract untouched (GOLD14, INT09).
- **`define` semantics:** evaluate the value operand through the **same single typed evaluator** (`evaluate_expression_operand`), resolve references through the **same single WS-3 resolver**, publish the typed result ONCE into the execution-scoped immutable publication namespace, journal publication evidence, expose downstream.
- **Publication namespace:** runtime key `__definitions__` (reserved, unpublishable); consumed downstream via the `definitions` WS-3 root (`${definitions.answer}`), which joins the operational AD-1 root vocabulary as a read-only consumption root (`WS3A_BINDING_ROOTS` runtime + `WS3_BINDING_ROOT_NAMES` IR mirror, kept aligned by the existing D2-L3 reconciliation assertion).
- **Single assignment:** a second `define` of the same execution-scoped name fails closed with `definition.duplicate_publication` — no last-write-wins (DARK01/02, PUB03/04).
- **Reserved names:** publication names starting with `__` or equal to any WS-3 binding root fail with `definition.reserved_name_rejected` (PUB gate; the namespace root cannot be shadowed).
- **Ordering:** evaluate → validate → publish → journal → expose; publication is atomic at the publication boundary — a failed evaluation commits NOTHING (no partially published value; INT07, DARK10).
- **Not a memory write:** the recording memory adapter fails the fixture on ANY access — publications never flow through governed memory (harness-proven; PUB09).
- **No cross-execution leakage:** publications live in the originating execution's accumulated outputs only (DARK06).
- **Forward references prohibited:** consumption before publication fails explicitly (DARK05).
- **Parallel publication fails closed:** `definition.parallel_publication_rejected` — no nondeterministic winner (DARK08, PUB10).
- **Branch-scoped define rejected:** `define` inside a conditional branch fails at IR construction with `definition.branch_publication_rejected` — publication is stage-level in the commissioned minimum (deterministic publication identity); branch/lexical publication recorded as successor dependency, not silently degraded to let.
- **No mutable globals, no state mutation, no hidden accumulator:** commission §7 LE-M3 compatibility constraints hold by construction (iteration-local `let` stays local; publications cannot be overwritten by later iterations or persona fan-out because any second publication of the same name fails closed).
- **Identity tuple:** `(execution_id, stage_id, name, source_order)` + typed value classification + value digest + provenance reference (D10).

---

## LE-M2-D03: Grammar and EBNF Reconciliation

- Three authoritative sources reconciled for the single grammar row `ScenaBindingStmt ::= ("let" | "define") _ Identifier _ "=" _ Expression ;`: canonical EBNF (`spec/chord.ebnf`, `da9b6e3a…`), generator `grammar_text` (`scripts/generate_chord_g4_from_spec.py`, `6cf66b8e…`), and `chord/grammar/Chord.g4` (`53f397cc…`). No independent hand-editing of generated parser files.
- `python scripts/reconcile_grammar.py --check` → **RESULT: PASS — all guards green (1 warnings)**; guard inventory includes heredoc-parity (G7) and the keyword-surface checks. The single warning is pre-existing posture, unchanged.
- **Grammar epoch:** the `Chord.g4` header records `spec_sha256: da9b6e3a95a6abcb…f04`, which equals the live canonical EBNF digest — the epoch advanced via the accepted pipeline exactly as in LE-M1. **No separately controlled epoch transition was required; no stop condition triggered.**
- `DEFINE : 'define' ;` lexer token admitted additively; `DEFINE` also joins `mapKey` per the LANG-D14 item-4 parity step so keyword-surface authoring does not regress. `FOR`/`EACH`/`ON`/`ERROR` remain deliberately absent (fail-closed posture; LE-M3/LE-M4 reserved).
- Reserved-word guard: G3 pin advanced **113 → 114 words** (`define` added; live counts verified before and after), classified **Spec Wins** in `docs/design/language/m1-drift-classification.md` §10 (an Authority-authorised spec extension moving EBNF keyword list, generator grammar text, and G4 token set together through the single pipeline).

## LE-M2-D04: Parser-Regeneration Evidence

- **Generator version verified:** `chord/parser/generated/ChordParser.py` header — "Generated … by ANTLR 4.13.2" (accepted pinned version; §9 requirement met).
- **Regeneration executed** through `bash scripts/rebuild_chord_parser.sh`; **reproducibility re-verified this session** by a second rebuild run: post-rebuild digests byte-identical (`ChordParser.py` `d362843f15717c82884f69aef60b34e119bf8e5bf37e5dbab39901882b3d5ed5`, `ChordLexer.py` `c8fc0e6488327a1364ab4c8cc3531acb131bf5068ad07c46cbd3b005b4ee6617`) — **no manual generated-file edits** (GEN08).
- **Generated-artifact inventory (all regenerated, digests in D01):** Chord.interp, Chord.tokens, ChordLexer.interp, ChordLexer.py, ChordLexer.tokens, ChordParser.py, ast_model_v2.json, ast_model_v2.py — 8 artifacts + reconciled `Chord.g4`.
- **Reconciliation check:** PASS (D03).
- **Rebuild-script sanity gate:** 231 files scanned, **230 pass, 1 pre-existing attributed failure** — `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PROD-E2E/e2e04/tool_probe.chord` (tracked WS-7 REFUSED evidence, never parseable, unchanged since before LE-M2; attributed, tooling NOT modified). This is the same attributed posture recorded pre-LE-M2.
- **Existing literal/let grammar preserved:** the `LET` branch of the grammar row is byte-identical; D2-L1 grammar suite green post-regeneration (D12).

---

## LE-M2-D05: AST / FileIR / EffectiveIR Carriage

- **AST (`chord/parser/ast.py`)**: the binding-decl visitor distinguishes the constructs from the parse-tree keyword token (`kind = 'define' if ctx.getChild(0).getText() == 'define' else 'let'`). Add-only carriage: `let` declarations keep their historical dict shape **without** a `kind` key; `define` declarations carry `kind: "define"` (else-branch precedent from the existing carriage). Typed value operands ride the existing expression visitation unchanged.
- **FileIR (`chord/ir/builder.py`)**: `BindingDeclIR` gains the additive `kind: str = "let"` field (carriage only; publication semantics enforced at the runtime seam). Serialised dict carries `kind` only when `'define'`. Unknown kinds fail closed at construction (typed `ValueError` naming both admitted kinds) so a future construct cannot silently degrade to a publication or a lexical binding. **Root-vocabulary mirror:** `WS3_BINDING_ROOT_NAMES` extended with `definitions` (runtime `WS3A_BINDING_ROOTS` remains authoritative; the existing D2-L3 reconciliation assertion keeps the mirror aligned). **Branch rejection:** `define` inside a conditional branch raises `definition.branch_publication_rejected` at IR construction.
- **EffectiveIR (`chord/ir/effective_builder.py`)**: **unchanged** (`6caa0aeb…`); the operand dict passes through existing carriage (INT04).
- **Scena materialisation (`chorais/scena/ast.py`)**: certified-surface addendum (D01) — add-only `kind` carriage through `_scena_binding_decl_payload`; `let` payloads byte-identical (INT02/INT05).
- **Validation (`chord/ir/validator.py`)**: **unchanged** (`103681ca…`) — no admissibility surface needed modification.

## LE-M2-D06: Typed Evaluation and Atomic Publication

- **Single evaluator:** `define` value operands evaluate through the existing `evaluate_expression_operand` with the same `resolve_reference` seam — no second evaluator, no new namespace, no coercion, no lazy/speculative evaluation (`expression_evaluator.py` byte-identical).
- **Publication seam (`chorais/runtime/stage_executor.py`)**: in the stage binding-declaration loop, `kind == "define"` declarations evaluate directly (no lexical bind — the publication namespace, not the stage scope, is the consumption surface), then `_validate_definition_publication` (reserved-name + duplicate checks, fail-closed) and `_commit_definition_publication` commit the fully-assembled namespace entry atomically. A failed evaluation raises before any commit — **no partially published value** (INT07).
- **Namespace entry:** `{value, type, stage_id, source_order, execution_id, provenance, digest}` under reserved key `__definitions__` in the execution's accumulated outputs; execution-scoped, never persisted across executions.
- **Downstream consumption:** `${definitions.name}` rides the **unchanged single WS-3 resolver** (`_ws3a_resolve_reference`) with the same governance preflight as every other root; resolution metadata records `root: "definitions"`, `origin: "authored_marker"`, governance outcome `allowed` (INT08).
- **Journal evidence:** additive publication record contract in `accepted_output_journal.py` (D11).
- **Replay:** `replay_contract.py` / `replay_harness.py` **byte-identical** — recorded replay reconstructs publications through the existing machinery with zero reinvocation (INT14/INT15).

---

## LE-M2-D07: Golden Fixture Evidence (GOLD01..GOLD14 — 14/14 PASS)

Fixture file: `tests/unit/test_wsle_m2_define_publication.py` (60 tests, 13 subtests — live-verified green: **60 passed, 13 subtests passed**).

| Gate | Evidence |
|---|---|
| GOLD01 | Simple scalar publication: `define answer = "hello"` publishes; namespace entry complete (`_ENTRY_KEYS` exactly) |
| GOLD02 | String publication typed |
| GOLD03 | Boolean publication typed |
| GOLD04 | Integer publication typed |
| GOLD05 | Float publication typed |
| GOLD06 | Nil publication typed (explicit `value: None` literal shape) |
| GOLD07 | Typed collection publication |
| GOLD08 | Publication from existing `let` (lexical source) |
| GOLD09 | Publication from WS-3 stage output (`stages.src.*` reference) |
| GOLD10 | Publication from LE-M1 computed-index result (`stages.src.items[i]` computed operand) |
| GOLD11 | Downstream stage consumption via `${definitions.answer}` |
| GOLD12 | Deterministic double-run equivalence (identical evidence across two executions) |
| GOLD13 | Publication provenance preserved (stage_id, source_order, execution_id, digest) |
| GOLD14 | Existing D2/LE-M1 golden behaviour unchanged (`let` shape byte-identical; computed indexing compatible — INT09/INT10) |

Golden preservation rule honoured: **no existing golden file rewritten**; all new fixtures additive in the new test module. Historical golden changes: none (the corpus graduations in D14 are parser-pin graduations to the regenerated artifact digest, not behavioural golden rewrites — same class the Authority accepted at LE-M1).

## LE-M2-D08: Dark and Negative-Path Evidence (DARK01..DARK18 — 18/18 PASS)

| Gate | Failure exercised | Canonical code |
|---|---|---|
| DARK01 | Duplicate publication (same name, second stage) | `definition.duplicate_publication` |
| DARK02 | Publication overwrite attempt (same stage, later source_order) | `definition.duplicate_publication` |
| DARK03 | Missing source binding | `binding.reference.unresolved_path` |
| DARK04 | Invalid expression operand | typed evaluation error |
| DARK05 | Forward reference before publication | typed unresolved binding |
| DARK06 | Cross-execution publication access | typed unresolved root |
| DARK07 | Publication name collision with stage binding | fail-closed |
| DARK08 | Parallel conflicting publication | `definition.parallel_publication_rejected` |
| DARK09 | Invalid publication type | typed |
| DARK10 | Partial publication after evaluation failure — namespace remains `{}` | no partial commit |
| DARK11 | Governance refusal before publication — zero tool requests | refusal rides existing gate |
| DARK12 | Publication after terminal error | fail-closed |
| DARK13 | Tampered publication journal record | `JournalConflictError` (loud) |
| DARK14 | Conflicting replay record | loud conflict |
| DARK15 | Missing replay record | typed |
| DARK16 | Provider reinvocation during replay — `_requested_tools` zero | zero reinvocation |
| DARK17 | Registry rediscovery during replay — zero | zero rediscovery |
| DARK18 | Unsupported mutable assignment syntax | parse/IR fail-closed |

Every dark fixture records the exact canonical error code, stage identity, publication identity where applicable, expected vs actual disposition, provider/tool call count, journal result, PASS/FAIL. **No silent skip, deselection or xfail anywhere in the module.**

## LE-M2-D09: Integration and Production CLI Evidence (INT01..INT16 — 16/16 PASS)

| Gate | Evidence |
|---|---|
| INT01 | Authored define scena parses through the regenerated grammar |
| INT02 | AST preserves the publication declaration (`kind: "define"`, typed operand); let shape byte-identical |
| INT03 | FileIR preserves the publication declaration (`BindingDeclIR.kind == "define"`) |
| INT04 | EffectiveIR preserves the publication declaration (unchanged builder, pass-through carriage) |
| INT05 | Canonical Scena materialisation succeeds (scena-config tuples verified) |
| INT06 | Runtime evaluates the typed expression through the single evaluator |
| INT07 | Publication commits atomically; failed evaluation commits nothing |
| INT08 | Downstream WS-3 binding resolves `definitions.answer` — `root: "definitions"`, governance `allowed`, `origin: "authored_marker"` |
| INT09 | Existing lexical `let` unchanged (byte-identical shape and behaviour) |
| INT10 | LE-M1 computed indexing compatible with define (computed operand → publication) |
| INT11 | Governance admission preserved |
| INT12 | Canonical error taxonomy preserved (`severity`-carrying canonical errors) |
| INT13 | Journal integrity verified (write-time digests) |
| INT14 | Recorded replay reconstructs the publication (fresh-state consuming-stage replay) |
| INT15 | Zero provider/tool reinvocation and zero Registry rediscovery during replay |
| INT16 | **Production CLI end-to-end** (below) |

**INT16 — FM-M9 production conformance (SP-A precedent: real probe wheel, isolated child process, Popen-boundary observer).** An authored three-stage Chord executes through the ordinary production bootstrap pathway (`run_chord_source` child, real SP-A probe wheel, authorised policy):

```chord
stage Note : tool { tool system_name(provider_id: "probe@0.1.0"); goto Publish }
stage Publish { define answer = stages.stage_Note.system_name.output_text; goto Consume }
stage Consume : tool { tool greet(value: "say ${definitions.answer}", provider_id: "probe@0.1.0"); goto End }
stage End {}
```

Verified: status `terminated`; exactly two subprocess starts (`["uname", "-s"]` then `["printf", "Hello %s", "say <system_name>]"]` — the greet argv embeds the **PUBLISHED** value, not an unresolved interpolation token); greet output `Hello say <system_name>`; both the source stage reference and `definitions.answer` appear among `binding_resolved` provenance events with `root: "definitions"`. A parser-only or test-harness-only result would NOT satisfy INT16; this is actual production-pathway execution.

---

## LE-M2-D10: Publication Identity and Provenance (PUB01..PUB12 — 12/12 PASS)

| Gate | Evidence |
|---|---|
| PUB01 | Execution-scoped namespace established (`__definitions__` reserved key; reserved-name rejection proven by attempting to publish `__definitions__` itself) |
| PUB02 | Publication identity deterministic (`execution_id, stage_id, name, source_order`) |
| PUB03 | Single-assignment enforced |
| PUB04 | Duplicate publication rejected (`definition.duplicate_publication`) |
| PUB05 | Typed values preserved (all six scalar types + collections; explicit null shape) |
| PUB06 | Source provenance preserved |
| PUB07 | No partial publication (failed evaluation → namespace `{}`) |
| PUB08 | No cross-execution leakage |
| PUB09 | No mutable global state (memory adapter fails on ANY access) |
| PUB10 | Parallel conflicts fail closed (`definition.parallel_publication_rejected`) |
| PUB11 | Journal and replay integrity preserved |
| PUB12 | LE-M3 compatibility contract documented (commission §7 constraints hold by construction: iteration-local `let` local; publications non-overwritable by iterations/fan-out; no implicit parallel publication; no hidden accumulator) |

## LE-M2-D11: Journal and Replay Evidence

- **Additive schema, closed vocabulary:** one new record namespace `wsle-publication:1.0` with the single event kind `definition_published` and the single disposition `published` — explicitly documented per commission §6 ("closed journal event-kind vocabulary; extension explicitly documented as additive; no existing event kind silently repurposed"). Refused/duplicate attempts are NOT publication records; they ride the existing `binding_refused` trace kind with their canonical code in metadata.
- **Record contract:** mirrors the accepted W7-M3 error-termination record contract exactly — identity tuple `(execution_id, stage_id, name, source_order)`, write-time integrity digest verification, idempotent identical duplicates, **loud** `JournalConflictError` on digest conflict, deep-copy isolation. Typed field validation (`_require_publication_string`) — never fabricate.
- **Replay:** `replay_contract.py` and `replay_harness.py` **byte-identical** (`4ed52378…`, `0a38fbc4…`). Recorded replay locates the accepted publication record, verifies integrity, verifies execution isolation, reconstructs the published value, preserves original provenance, rejects conflicting/tampered records (DARK13/14), performs **zero** provider/tool reinvocation and **zero** Registry rediscovery (DARK16/17, INT15).

---

## LE-M2-D12: Targeted Regression (all GREEN)

| Population | Result |
|---|---|
| WS6-D D2-L1 grammar tests (incl. G3 pin graduation, D14) | PASS |
| D2-L3 typed-expression tests | PASS |
| D2-L4 conditional tests | PASS |
| D2-L5 literal-indexing tests | PASS |
| LE-M1 computed-indexing tests | PASS |
| WS-3 reference binding (`binding_realisation` + corpora FA/FB/FC/FD, post-graduation) | PASS |
| WS-3 SP-A system probe | PASS |
| WS-1 golden fidelity | PASS |
| WS-7 governance/error taxonomy/replay (M1–M4) | PASS |
| RC-WS5A provider binding + WS5A dispatch + cluster dispatch | PASS |
| Sutarti delegated execution + bootstrap compatibility | PASS |
| MVP-R1/R2 (`test_xm7_full_system_validation.py`, `test_xm7_documentation_examples.py`) | PASS |
| CLI integration (`test_cli_run_chord_x5410e`, `test_cli_chord_runner_x27`) | PASS |
| Consolidated targeted batch (24 modules incl. new M2 population) | **783 passed, 85 subtests** |
| MVP/Sutarti batch (5 modules) | **59 passed, 18 subtests** |
| New LE-M2 fixture population | **60 passed, 13 subtests** |

XM8 lockdown (targeted evidence, `tests/mvp/test_xm8_lockdown.py` — not part of the `tests/unit` sweep): **28 failed / 3 passed / 383 subtests passed** — reconciled in D14 (25 previously attributed + 3 newly attributed LE-M2 members, zero unexplained).

## LE-M2-D13: Full-Unit Regression Artifact (mandatory, executed ONCE)

Command: `.venv/bin/python -m pytest tests/unit -q -p no:warnings` — executed **once**, after the consolidated parser-regeneration cycle and fixture completion.

**Result: 11,692 passed / 3 failed / 12 skipped / 400 subtests passed / 0 errors** in 498.46s.

**Population reconciliation (exact):** LE-M1 sweep executed 11,629 + 6 = 11,635 tests; this sweep executed 11,692 + 3 = 11,695 tests. Delta = **exactly the 60 new LE-M2 fixture tests**. Passed delta = 63 = 60 new + the 3 corpus parser-pin failures from the LE-M1 sweep, which now pass post-graduation. Subtests 387 → 400 = the 13 new M2 subtests.

**Failure attribution (3 = the three accepted preservation qualifications, unchanged):**
1. `test_ws6c_m7_fix_native_format_correction.py::…test_exempt_surfaces_byte_identical_to_post_m7_baseline` — M7 exempt-surface digest (accepted).
2. `test_ws6c_m7_fix_native_format_correction.py::…test_persona_executor_amendment_recorded` — accepted persona M7 pin (unchanged).
3. `test_ws6d_d5_multiround_deliberation.py::…test_ds18_xm8_manifest_unchanged` — DS18 stale-manifest constant (accepted; live manifest digest `43060214…` verified correct against the pinned stale constant `88747390…`).

No new failure. No silent deselection, skipping or xfail. **Suite-once policy satisfied:** no second sweep; zero product-source change after the sweep except the fixture-pin graduations (which are test-assertion reconciliation, targeted-tested individually in D12).

## LE-M2-D14: XM8/M7/Parser Drift Ledger

- **Manifest:** `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` · 405 members · X.M.8 · **LOCKED** — no re-freeze, no membership change, no M7 re-pin.
- **Drift ledger advances additively 25 → 28 attributed members, zero unexplained:**
  - **19 pre-existing attributed members** (unchanged): `admissibility.py`, `errors.py`, `persona_executor.py`, `policy_violation_handler.py`, `provider_adapter.py`, `replay_contract.py`, `replay_harness.py`, `runtime_classes.py`, `stage_executor.py`, `tool_invoker.py`, `trace_governance.py`, `transition_router.py`, `scena/canonical.py`, `scena/canonicalisation/passes/error_normalisation.py`, `scena/canonicalisation/serialisation.py`, `scena/errors.py`, `chord/bootstrap/run_chord.py`, `accepted_output_journal.py`, `institutional_provenance.py`.
  - **6 LE-M1 attributed members** (unchanged): `expression_evaluator.py`, `emitter/common.py`, `ir/builder.py`, `ir/validator.py`, `parser/ast.py`, `ChordParser.py`.
  - **3 newly attributed LE-M2 members:** `chorais/scena/ast.py` (materialisation carriage — the certified-surface addendum, D01), `chord/ir/types.py` (additive `kind` field), `chord/parser/generated/ChordLexer.py` (regenerated artifact).
  - **Additional LE-M2 drift on already-attributed surfaces (separately attributed, no new ledger entries):** `stage_executor.py`, `accepted_output_journal.py`, `ir/builder.py`, `parser/ast.py`, `ChordParser.py`.
- **Lockdown reconciliation:** `tests/mvp/test_xm8_lockdown.py` — 28 failing subtests enumerate exactly the 28 ledger members (25 + 3); 3 passing subtests unchanged; 383 subtests pass. Every discrepancy attributed above; **zero unexplained**.
- **Parser-pin graduations (test-assertion reconciliation, not behavioural golden rewrites):**
  - FA-AC08 (`test_ws3a_fixture_corpus_fa.py`), FB-AC08 (`…fb…`), FC-AC08 (`…fc…`), FD-AC09 (`…fd…`): pinned generated-parser digest `fc2221cf…` → `d362843f…` with additive provenance comments naming the LE-M2 commission and confirming `let` semantics preserved byte-identically.
  - D2-L1 G3 reserved-words pin: `16fb7dec…` → `80c78c3d…`, word count 113 → 114 (`define` added), with additive comment naming the commission.
  - Classification doc `docs/design/language/m1-drift-classification.md` §10 appended (Spec Wins classification, verified counts).
- **Grammar sources** (`spec/chord.ebnf`, `scripts/generate_chord_g4_from_spec.py`, `chord/grammar/Chord.g4`) and the new fixture file are not XM8 manifest members; their digests are recorded in D01. M7 pins unchanged; FCQR unchanged; thirteen standing pauses binding incl. Pause #12.

## LE-M2-D15: Acceptance Matrices

**PUB01..PUB12 — 12/12 PASS** (per-gate evidence in D10).

**LE-M2-AC01..AC26 — 26/26 PASS:**

| Gate | Result | Evidence |
|---|---|---|
| AC01 | Opening baseline and certified surfaces verified | D01 (HEAD `450836fa`, clean tree, digests recomputed) |
| AC02 | WS-7 inherited gates preserved | D01/D06/D11 (LE-GOV01/ERR01/ERR02/ROUTE01/PROV01/EMR01) |
| AC03 | D2 and LE-M1 contracts preserved | D07 GOLD14, D05 (let byte-identical), D12 (LE-M1 suite green) |
| AC04 | `define` grammar implemented | D02/D03 |
| AC05 | Strict parser regeneration completed | D04 (ANTLR 4.13.2, reproducible, no manual edits) |
| AC06 | Golden tests 14/14 PASS | D07 |
| AC07 | Dark tests 18/18 PASS | D08 |
| AC08 | Integration tests 16/16 PASS | D09 |
| AC09 | Publication gates 12/12 PASS | D10 |
| AC10 | Execution-scoped namespace implemented | D06 (`__definitions__`, reserved) |
| AC11 | Single-assignment enforced | D10 PUB03 |
| AC12 | Duplicate publication fails closed | D08 DARK01/02, D10 PUB04 |
| AC13 | Typed values preserved | D10 PUB05 |
| AC14 | Source provenance preserved | D10 PUB06, D11 |
| AC15 | Downstream binding works | D09 INT08, D06 |
| AC16 | Forward references fail explicitly | D08 DARK05 |
| AC17 | Governance admission preserved | D09 INT11, D08 DARK11 |
| AC18 | Canonical errors preserved | D09 INT12 |
| AC19 | Journal integrity preserved | D09 INT13, D11 |
| AC20 | Replay reconstructs publication | D09 INT14, D11 |
| AC21 | Zero provider/tool reinvocation | D08 DARK16, D09 INT15 |
| AC22 | No Registry/CSP rediscovery | D08 DARK17, D09 INT15 |
| AC23 | Production CLI conformance demonstrated | D09 INT16 |
| AC24 | Full-unit and targeted regression reconciled | D12/D13 (population math exact) |
| AC25 | XM8/M7/parser drift fully attributed | D14 (28 attributed, zero unexplained) |
| AC26 | Final milestone recommendation returned | D16 |

## LE-M2-D16: Final Milestone Recommendation

**GREEN / REQUEST: ACCEPT — STOP before LE-M3.**

LE-M2 delivered the commissioned immutable `define` publication capability through the existing Chord execution architecture: strict three-source grammar reconciliation and pinned-ANTLR regeneration; additive kind carriage through AST → FileIR → EffectiveIR → Scena materialisation; publication through the **single** typed evaluator and the **single** WS-3 resolver into an execution-scoped, single-assignment, provenance-carrying, journalled, replay-safe namespace; duplicate, parallel, reserved-name, cross-execution and partial-publication paths all fail closed with canonical typed errors; FM-M9 production CLI conformance demonstrated end-to-end.

**Certified-surface addendum declared:** `chorais/scena/ast.py` (minimum add-only materialisation carriage; prevents silent define→let degradation). **Attributed, reported, and enclosed in D01/D14** — the Authority is asked to accept it as a narrow addendum limited to the exact recorded change and digest.

**Parser-pin graduations declared:** FA/FB/FC/FD corpus parser digests and the D2-L1 G3 reserved-words pin — test-assertion reconciliation against the regenerated parser (`d362843f…`) and the additively grown reserved-word pin (113 → 114), not behavioural golden rewrites.

**No second evaluator, resolver or scheduler. No mutable global state. No hidden memory write. No XM8 re-freeze, M7 re-pin or FCQR mutation. All thirteen standing pauses binding. Zero unexplained drift. Full-unit population math reconciles exactly (delta = the 60 new fixtures).**

LE-M3 (`for each` + persona-scoped `with`) remains **NOT RELEASED** — it requires its own certified-surface, fixture, regression and acceptance commission. LE-M4 (Model A′) remains reserved. The mandatory pre-WS-LE-closure preservation commission remains reserved and required before any workstream closure recommendation.

Requested disposition: **ACCEPT / HOLD / RETURN / STOP**.
