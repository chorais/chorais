# WS-LE LE-M4 — Authored ERROR-Stage Reachability and ON_ERROR Integration (Model A′) — Implementation Report

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01` (recorded verbatim at HEAD `5cfd7f6e`)
**Normative addendum:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01` (recorded verbatim; NORM01..NORM16 and NF01..NF12 incorporated into acceptance)
**Predecessor acceptance:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01` (recorded verbatim)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-21
**Disposition: GREEN — AC01..AC26 26/26 PASS — NORM01..NORM16 16/16 PASS — NF01..NF12 12/12 PASS — REQUEST: ACCEPT**

---

## LE-M4-D01: Opening Baseline and Certified-Surface Register

**Opening baseline (verified live):** branch `main`, HEAD `5cfd7f6e` (LE-M3 + pre-M4 documentation acceptance recording commit), working tree carrying only attributed LE-M4 in-progress edits (all listed below; no unexplained modification). XM8 manifest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED, drift ledger **31 attributed, zero unexplained** (28 pre-existing + 3 LE-M3) at ENTRY07. M7 pins unchanged (three accepted qualifications: M7 exempt-surface digest, persona M7 pin, DS18 stale-manifest constant). FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED) plus **R-31 registered this session (OPEN/DEFERRED, catalogue-only, pending Authority ratification — see D14 qualifications)**. Thirteen standing pauses binding incl. Pause #12. LE-M3 acceptance recording and both LE-M4 instruments verified present. Entry-verification report `WSLE-M4-ENTRY-VERIFICATION-REPORT-01.md` recorded **ENTRY01..ENTRY16 PASS (16/16)** before any behavioural edit.

**Certified-surface register (SHA-256, opening = `git show 5cfd7f6e:<path>`, live = working tree; all values recomputed independently this session):**

| Surface | Opening | Live | Disposition |
|---|---|---|---|
| `spec/chord.ebnf` | `7319a8ab…` | `6361000f…` | CHANGED — canonical ERROR-stage anchor grammar (`scenaStageTypeAnchor` admits ERROR at stage decls) |
| `scripts/generate_chord_g4_from_spec.py` | `af598e28…` | `a34c6955…` | CHANGED — grammar-text reconciliation (stage-anchor rule generation) |
| `chord/grammar/Chord.g4` | `7ff2a0c4…` | `d40513e5…` | CHANGED — regenerated/reconciled grammar |
| `chord/parser/generated/Chord.interp` | `b6af92da…` | `ceb44ef5…` | CHANGED — regenerated |
| `chord/parser/generated/Chord.tokens` | `f14362c9…` | `5083be7f…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.interp` | `c63068e1…` | `5a4cbf45…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.tokens` | `f14362c9…` | `5083be7f…` | CHANGED — regenerated |
| `chord/parser/generated/ChordLexer.py` | `7404f438…` | `ab94d675…` | CHANGED — regenerated (ERROR token) |
| `chord/parser/generated/ChordParser.py` | `ee39a7de…` | `8602cb31…` | CHANGED — regenerated (`scenaStageTypeAnchor` rule) |
| `chord/parser/generated/ChordVisitor.py` | `c3c427e5…` | `f1bf628f…` | CHANGED — regenerated (new rule-context visit method) |
| `chord/parser/generated/ast_model_v2.json` | `67a982a6…` | `5cee52c4…` | CHANGED — regenerated |
| `chord/parser/generated/ast_model_v2.py` | `08063283…` | `0946fd2c…` | CHANGED — regenerated |
| `chord/parser/ast.py` | `cd4a30c5…` | `7fdad0ee…` | CHANGED — ERROR anchor carriage (`visitScenaStageTypeAnchor`) |
| `chord/ir/builder.py` | `89f0870d…` | `2903687c…` | CHANGED — FileIR ERROR stage + fail-closed body gate |
| `chord/ir/validator.py` | `733d130e…` | `ceff9445…` | CHANGED — belt-and-braces error-stage structure validation |
| `chorais/runtime/stage_executor.py` | `0c5fabe9…` | `4bc5e5d6…` | CHANGED — existing `_execute_error_stage` compatibility (closed recovery vocabulary + authored-channel fallback) |
| `chorais/scena/validation/passes/stage_validation.py` | `a69f4125…` | `5fd17819…` | CHANGED — **ADDENDUM** (below) |
| `spec/grammar-guards-reserved-words.pin` | `c56c9d5a…` | `7b54775c…` | CHANGED — additive reserved word `error` (117 → 118) |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `006a8eee…` | `006a8eee…` | UNCHANGED — **no fixture graduation required** (EffectiveIR untouched) |
| `chord/ir/types.py` | `6f57450b…` | `6f57450b…` | UNCHANGED — pass-through verified (stage_type carriage sufficient; no typed addition needed) |
| `chord/ir/effective_builder.py` | `46f946d5…` | `46f946d5…` | UNCHANGED — pass-through verified (EffectiveIR preserves stage type without edit) |
| `chorais/scena/ast.py` | `1e9e4bf3…` | `1e9e4bf3…` | UNCHANGED — pass-through verified (canonical materialisation flows through existing stage-kind carriage) |
| `chorais/runtime/transition_router.py` | — | UNCHANGED | ASSESSMENT ONLY per §20 — not modified |
| `chorais/runtime/accepted_output_journal.py` | — | UNCHANGED | ASSESSMENT ONLY per §20 — not modified |
| `tests/unit/test_ws3a..ws3d_fixture_corpus_fa..fd.py`, `tests/unit/test_ws6d_d2l1_grammar.py` | — | graduated | Parser-pin reconciliation (below) |

**Certified-surface ADDENDUM (declared per LE-M1/M2/M3 precedent).** `chorais/scena/validation/passes/stage_validation.py` was on the commission §20 candidate list but required a **narrow additive edit** beyond pure assessment: `_ALLOWED_STAGE_CATEGORIES` gains `"error"` (one set member) with a provenance comment. Without it, an authored error stage materialising with stage kind `error` would fail canonical stage-category validation (`SCENA_STAGE_UNKNOWN_TYPE`), making the commissioned Model A′ path unreachable. No other validation behaviour in the pass is relaxed: unknown categories/types remain REJECTED-LOUD, and the standing `scena.materialisation.unsupported_with_blocks` / `unsupported_barrier_qualifier` gates are untouched. This is the **32nd attributed XM8 member** (new to the ledger); reported to the Authority here and attributed in D14. No other out-of-list surface was touched; `transition_router.py` and `accepted_output_journal.py` remained strictly assessment-only, and the three §19 half-wired surfaces (`route_to_error_stage` `error_stage_id` consumer, handled-error router bypass, dormant bootstrap `on_error` attribute read) were assessed and left unrepaired per §19.

**Parser-pin graduations (test-assertion reconciliation, not behavioural golden rewrites):** the FA/FB/FC/FD fixture-corpus pinned-parser digest assertions and the D2-L1 grammar-pin assertions moved from the LE-M3 generation digest (`ee39a7de…`) to the LE-M4 generation digest (`8602cb31…`), each with an additive provenance comment citing the LE-M4 commission §21. Reserved-word pin advanced 117 → 118 (additive `error` entry, sorted). No historical behavioural assertion was rewritten.

## LE-M4-D02: Authored ERROR-Stage Contract

The commissioned Model A′ surface is the explicit stage anchor `stage <Name>: error { … }`. Implementation path:

1. **Grammar:** the existing shared `scenaTypeAnchor` rule is UNCHANGED (as-block and invocation anchors keep rejecting `error` at parse time — DARK07 family); a new narrow `scenaStageTypeAnchor` rule delegates to the shared rule and additionally admits the reserved `ERROR` token **only in stage-declaration position**. `on_error` was already a reserved token (`ON_ERROR : 'on_error'`, Chord.g4) with authored `on_error <Target>` transitions parsing and lowering through the existing `TransitionAST kind='on_error'` carriage (ast.py) — no transition grammar change was required (existing tests `test_runtime_loop_x546a.py`, `test_stage_executor_x542a.py` preserved untouched).
2. **AST:** `visitScenaStageDecl` reads the new rule; `visitScenaStageTypeAnchor` returns `'error'`, flowing through the existing `stage_type` carriage. No new stage-type machinery.
3. **FileIR:** `chord/ir/builder.py` constructs the ERROR stage through the existing stage construction path. **Fail-closed body gate (DARK04):** an error stage anchored via Model A′ is a governed error-disposition boundary, not an execution body — invocation rows (bare, prefixed, as-block, `>` parallel), conditional statements, for-each statements and with-blocks in an error-stage body raise `scena.stage.error_stage_body_disallowed` **before** any executable statement is constructed (preventing silent result loss, since the runtime error executor has no invocation loop). Immutable `let` bindings (the error.* handler-visible diagnostic surface), error-stage configuration and transitions remain the authorised body content. `chord/ir/validator.py` adds a belt-and-braces `_validate_stage_error_stage_structure` pass emitting the SAME-CODE issue for hand-constructed ScenaIR surfaces.
4. **EffectiveIR / canonical Scena:** both preserved the ERROR stage **without modification** (pass-through verified by GOLD03/GOLD04/INT04/INT05); `stage_validation.py` admits the `error` category per the D01 addendum.

## LE-M4-D03: Grammar/Parser Regeneration Evidence

Strict three-source reconciliation executed in the mandatory §21 sequence: canonical EBNF updated → generator grammar text reconciled → `Chord.g4` regenerated → `python scripts/reconcile_grammar.py --check` **PASS (all guards green)** → parser regenerated with pinned ANTLR 4.13.2 via `bash scripts/rebuild_chord_parser.sh` → generated-artifact inventory verified (nine artifacts in D01, all machine-regenerated, **no manual generated-file edits**) → parser-pin graduations applied (D01) → grammar fixtures (FA/FB/FC/FD corpora, G-series) executed GREEN within the full-unit sweep → mandatory full-unit suite executed ONCE (D16). No locked grammar-epoch change was required; no silent parser-version change occurred.

## LE-M4-D04: AST/FileIR/EffectiveIR Carriage

INT01..INT05 cover the carriage chain: authored source parses (INT01); AST carries the ERROR anchor and authored `on_error` transitions (INT02); FileIR resolves transition targets to slugs (`handlefailure__1`) through the existing slug machinery (INT03); EffectiveIR preserves the stage type and iteration carriage untouched (INT04 — effective_builder UNCHANGED); canonical Scena materialises the ERROR stage (INT05). Existing WS-7 transition evidence (`try` transitions single-tuple `("on_error", "<slug>")`, handler with no transitions) preserved exactly.

## LE-M4-D05: Canonical Scena Materialisation and Runtime Dispatch

Canonical Scena materialises the authored ERROR stage through the existing canonicalisation pipeline with **zero product change** to `chorais/scena/ast.py` (the stage-kind carriage suffices). Runtime dispatch is the EXISTING `_execute_error_stage` executor (EH01: verified by identity/behaviour — no second error executor exists; the 51-line `stage_executor.py` delta is confined to that executor's accepted configuration surface, below). `chorais/runtime/executable_plan.py` required no edit (existing stage-type compatibility verified).

## LE-M4-D06: ERROR Executor and ON_ERROR Compatibility

The `stage_executor.py` delta is confined to the existing `_execute_error_stage` body, two minimum additions:

1. **Closed recovery vocabulary (DARK10/11/12, EH11, Pause #12):** a `recovery_strategy` outside the accepted `terminate`/`fallback` vocabulary now fails closed with `runtime.stage.recovery_strategy_unsupported` — an unknown strategy can never become handler-eligible. Previously unrecognised values fell through silently; the vocabulary is now enforced. No error_classified record is written for this configuration failure (fabricating an error-termination classification would fabricate evidence).
2. **Authored-channel fallback (Model A′ §14/§16):** a Chord-authored error stage carries no `recovery_strategy`/`fallback_output_bindings` authored vocabulary; when the pre-dispatch binding evaluator has resolved authored `let` declarations into the immutable lexical channel and no explicit strategy was authored, the resolved channel becomes the fallback outputs (deterministically sorted), enabling handled-and-continued (through authored transitions) or handled-and-terminated behaviour. With no authored bindings the existing default terminate strategy applies unchanged (graceful failed-but-complete). Returned status remains `handled_error` either way; no recovery machinery, no evidence fabrication.

Existing ON_ERROR routing, transition selection (authored-order precedence; ambiguity fails explicitly with `terminate_error` kind + explicit reason, DARK15), governance-refusal precedence (refusals are uninterceptable — DARK01/02/EH03/NORM03), and `error.*` binding are all consumed unchanged. The pre-existing missing-error-context typed behaviour (`handled_error` / `runtime.stage.missing_error_context`, DARK05) is asserted, not repaired.

## LE-M4-D07: Error Binding and Diagnostic Visibility

The existing `error.*` root remains the handler-visible diagnostic interface (error.code / error.message / error.stage and applicable metadata; let-value references are BARE — `let code = error.code`, not `${error.code}`). EH07 verifies visibility is bounded: handler-visible metadata excludes secrets, credentials and governance detail. DARK14 verifies incoming error evidence is never mutated by handling (original diagnostic identity preserved — GOLD07/EH06/NORM10). `_ws7_record_error_termination` and `error_termination_record` retain their existing `runtime.*`-code admission (DARK06 — non-runtime canonical codes are rejected, not fabricated).

## LE-M4-D08: Governance and Refusal

Governance refusal precedence is preserved end-to-end: refusals reach the executor and are uninterceptable by any authored handler (DARK01 governance refusal not interceptable; DARK02 critical policy error refused at executor; INT09 precedence; EH03; NORM03; NF04 bypass rejected). §19 half-wired surfaces left unrepaired; none was required for the commissioned path.

## LE-M4-D09: Termination and Failed-Complete Evidence

Three outcome classes verified (GOLD08/09/10, EH08/09/10, NF05/06/07, NORM05/06/07):

| Outcome | Runtime status | Canonical errors | Journal records |
|---|---|---|---|
| Handled and continued | `terminated` (never "success") | ×2 | `error_raised`, `transition_selected`, `error_classified` |
| Handled and terminated | `terminated` | ×2 | `error_raised`, `transition_selected`, `error_classified` |
| Unhandled terminal failure | terminal FAILED | ×1 | `error_raised`, `transition_selected` (no fabricated classification) |

NORM08 maps the conceptual COMPLETED_FAILED classification onto the EXISTING evidence surface: runtime result status + plan-level `canonical_errors` list + classified error-termination record + CLI outcome + replay contract — **no new runtime enum or state machine**. NORM09 verifies a successful ERROR-stage execution does NOT silently imply successful overall execution (handled paths remain `terminated`, not `success`). INT12/NF08 demonstrate failed-but-complete CLI outcomes.

## LE-M4-D10: Journal and Replay

Journal integrity preserved (INT13); recorded replay reconstructs error disposition (INT14, GOLD15, NF10, NORM13) with ZERO provider/tool reinvocation (DARK19/INT15) and ZERO Registry/CSP rediscovery (DARK20/INT16); cross-execution replay substitution rejected (DARK18); missing recorded evidence fails typed (DARK16); tampered/conflicting records rejected (DARK17). `accepted_output_journal.py` UNCHANGED — the existing record classes carried the required evidence; no new event kind was introduced.

## LE-M4-D11: Golden/Dark/Integration Fixtures

**Fixture module:** `tests/unit/test_wsle_m4_error_stage.py` — **94 passed** (additive population; no historical fixture rewritten).

| Population | Result |
|---|---|
| LE-M4-GOLD01..GOLD16 | 16/16 PASS |
| LE-M4-DARK01..DARK20 | 20/20 PASS |
| LE-M4-INT01..INT18 | 18/18 PASS |
| LE-M4-EH01..EH12 | 12/12 PASS |
| LE-M4-NORM01..NORM16 | 16/16 PASS |
| LE-M4-NF01..NF12 | 12/12 PASS |

## LE-M4-D12: EH01..EH12 and AC01..AC26 Matrices

**EH01..EH12 (12/12 PASS):**

| Gate | Result |
|---|---|
| EH01 existing ERROR executor reused | PASS |
| EH02 existing ON_ERROR semantics preserved | PASS |
| EH03 governance refusal uninterceptable | PASS |
| EH04 handler eligibility preserved | PASS |
| EH05 canonical error identity preserved | PASS |
| EH06 original diagnostic identity preserved | PASS |
| EH07 error.* visibility bounded | PASS |
| EH08 handled-and-continued behaviour preserved | PASS |
| EH09 handled-and-terminated behaviour preserved | PASS |
| EH10 failed-but-complete outcome supported | PASS |
| EH11 no automatic restart/recovery | PASS |
| EH12 journal/replay evidence deterministic | PASS |

**AC01..AC26 (26/26 PASS):**

| Gate | Result |
|---|---|
| AC01 ENTRY01..ENTRY16 PASS | PASS (16/16 pre-edit) |
| AC02 certified surfaces verified (D01) | PASS |
| AC03 strict parser regeneration complete (D03) | PASS |
| AC04 ERROR stage author-reachable | PASS |
| AC05 existing ERROR executor reused | PASS |
| AC06 ON_ERROR transition preserved | PASS |
| AC07 error.* binding preserved | PASS |
| AC08 governance refusal preserved | PASS |
| AC09 canonical error taxonomy preserved | PASS |
| AC10 original diagnostic identity preserved | PASS |
| AC11 handler eligibility preserved | PASS |
| AC12 handled-and-continued path preserved | PASS |
| AC13 handled-and-terminated path preserved | PASS |
| AC14 failed-but-complete termination demonstrated | PASS |
| AC15 no automatic restart/recovery | PASS |
| AC16 Pause #12 compliance verified | PASS |
| AC17 journal integrity preserved | PASS |
| AC18 recorded replay preserved | PASS |
| AC19 GOLD01..GOLD16 PASS | PASS |
| AC20 DARK01..DARK20 PASS | PASS |
| AC21 INT01..INT18 PASS | PASS |
| AC22 EH01..EH12 PASS | PASS |
| AC23 full-unit and targeted regression reconciled (D13/D16) | PASS |
| AC24 XM8/M7/parser drift fully attributed (D14) | PASS |
| AC25 FM-M9 production conformance demonstrated (INT18/NF08) | PASS |
| AC26 final milestone recommendation returned | PASS (GREEN) |

**NORM01..NORM16 (16/16 PASS):**

| Gate | Result |
|---|---|
| NORM01 on_error final-disposition role documented | PASS |
| NORM02 existing stage-transition semantics preserved | PASS |
| NORM03 governance refusal remains non-interceptable | PASS |
| NORM04 existing ERROR-stage execution reused | PASS |
| NORM05 handled-and-continued outcome correctly classified | PASS |
| NORM06 handled-and-terminated outcome correctly classified | PASS |
| NORM07 unhandled terminal failure correctly classified | PASS |
| NORM08 failed-but-complete mapping evidenced | PASS |
| NORM09 successful ERROR-stage execution does not silently imply successful overall execution | PASS |
| NORM10 canonical and original error identities preserved | PASS |
| NORM11 termination and governance evidence preserved | PASS |
| NORM12 no implicit restart, recovery or snapshot | PASS |
| NORM13 recorded replay preserves failed outcome | PASS |
| NORM14 existing on_error Chord files remain executable without rewriting | PASS |
| NORM15 future local-handler coexistence contract recorded | PASS |
| NORM16 DX/RC structured-exception successor reservation recorded | PASS |

**NF01..NF12 (12/12 PASS):**

| Fixture | Result |
|---|---|
| NF01 existing on_error source parses unchanged | PASS (executable) |
| NF02 existing on_error transition selection unchanged | PASS (executable) |
| NF03 authored ERROR stage handles eligible failure | PASS (executable) |
| NF04 governance refusal bypass rejected | PASS (executable) |
| NF05 handled-and-continued path | PASS (executable) |
| NF06 handled-and-terminated failed path | PASS (executable) |
| NF07 unhandled terminal failure | PASS (executable) |
| NF08 failed-but-complete CLI outcome | PASS (executable) |
| NF09 original error identity preserved after handling | PASS (executable) |
| NF10 journal/replay preserves terminal failure | PASS (executable) |
| NF11 no implicit restart/recovery | PASS (executable) |
| NF12 no-local-handler compatibility contract recorded for future DX/RC | PASS (contract + exact quoted-entry pin inventory — per addendum §14 classification, future try/catch/finally is not implemented) |

## LE-M4-D13: Targeted Regression (all GREEN)

Commission §27 mandatory targeted populations — three batches, all GREEN:

| Batch | Modules | Result |
|---|---|---|
| A — WS-7 M2 taxonomy / M3 propagation / M4 routing / M6 error-termination replay; EMR journal; WS6-D D2 L1/L3/L4/L5; LE-M1/M2/M3 | 12 modules | **577 passed / 37 subtests / 0 failed** |
| B — WS-1 fidelity ×5; WS-3 binding/corpora/probes ×7; CLI integration ×2; `tests/test_g4_with_blocks.py` | 15 modules | **344 passed / 92 subtests / 0 failed** |
| C — Sutarti delegation ×3; RC-WS5A provider-binding conformance; M7 ×2 | 6 modules | **63 passed / 18 subtests / 0 failed** |

Additional targeted: `tests/mvp/test_xm8_lockdown.py` (D14). MVP-R1/R2 conformance carried by the WS-7 M6/CLI populations in batches A/B; XM8 lockdown by D14.

## LE-M4-D14: XM8/M7/Parser Drift Ledger

- **XM8:** manifest `43060214…` / 405 members / X.M.8 / **LOCKED UNTOUCHED**. Lockdown `tests/mvp/test_xm8_lockdown.py`: **32 failed / 3 passed / 379 subtests** (subtest total 411, identical to the LE-M3 close-out total — exactly one previously-passing member subtest flipped):
  - **31 previously attributed members** (unchanged ledger membership): the 28 pre-existing + 3 LE-M3 (`ir/effective_builder.py`, `ChordVisitor.py`, `golden_artifact_fingerprints.json`) members per the accepted LE-M3 ledger. Additional drift on already-attributed surfaces (`stage_executor.py`, `ir/builder.py`, `ir/validator.py`, `parser/ast.py`, `ChordLexer.py`, `ChordParser.py`, `ChordVisitor.py`) is separately recorded in D01 with per-file pre-edit and live digests.
  - **1 newly attributed LE-M4 member:**
    1. `chorais/scena/validation/passes/stage_validation.py` (`a69f4125…` → `5fd17819…`) — narrow certified-surface ADDENDUM: `_ALLOWED_STAGE_CATEGORIES` gains `"error"` (one set member + provenance comment); the commissioned Model A′ path is otherwise unreachable through canonical validation (D01).
  - **Correction to the entry-report expectation:** the entry verification anticipated up to nine new members (generated trio, `parser/ast.py`, `ir/builder.py`, `stage_executor.py` et al.); live reconciliation shows **all of those were already ledger members** — the sole ledger addition is `stage_validation.py`. `chord/ir/types.py`, `chord/ir/effective_builder.py`, `chorais/scena/ast.py` and `golden_artifact_fingerprints.json` are byte-unchanged (pass-through verified).
  - **Lockdown reconciliation:** every one of the 32 failing subtests enumerates exactly the 32 ledger members (31 + 1); 3 passing subtests unchanged; 379 subtests pass. Every discrepancy attributed above; **zero unexplained**. No re-freeze.
- **M7:** pins unchanged; the three accepted qualifications remain the only full-suite failures from that class (the exempt-surface digest and persona-pin failures now additionally reflect the attributed LE-M4 `stage_executor.py` drift and pre-existing attributed `persona_executor.py` drift respectively — same standing qualifications, no new M7 surface). No re-pin.
- **Parser-pin graduations:** D01 items (FA/FB/FC/FD + D2-L1 pinned-parser digest → `8602cb31…`; reserved-word pin 117 → 118), each test-assertion reconciliation with additive provenance comments.
- **FCQR:** R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED unchanged. **R-31 registered this session** (OPEN/DEFERRED, catalogue-only, recorded in `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` addendum + `fcqr/INDEX.md` Stream G + `FCQR-CURRENT-STATE.md` dated addendum, pending Authority ratification): goto/when/on_error exclusion from if/else branch bodies (LANG-D07 fail-closed grammar) flagged as a future language concern. Recorded as a qualification on this milestone; no FCQR mutation beyond the registered entry.

## LE-M4-D15: Targeted/Production Evidence Detail (FM-M9)

**INT18 — production CLI end-to-end error-handling execution:** a real authored three-stage Chord (`Try` tool stage with `on_error HandleFailure` → authored `stage HandleFailure: error` with error.* let bindings → continuation) executes through the **ordinary production bootstrap pathway** (real SP-A probe wheel, isolated child process, `chord/bootstrap/run_chord.py`). CLI child `binding_events` are verified: `error_raised` / `transition_selected` events metadata-filtered to `stage_Try`, handler `let` binding evidence on `stage_HandleFailure`, failed-but-complete CLI outcome (NF08). FM-M9 production classifications: the authored ERROR stage is production-executable through the CLI bootstrap; internal test-only scaffolding is confined to fixtures; no unsupported language form is documented as production-executable.

**Sutarti delegated execution compatibility (INT17):** GREEN within the LE-M4 population (delegated execution path consumes the same stage carriage; no provider transport modification).

## LE-M4-D16: Full-Unit Regression Artifact (mandatory, executed ONCE)

**Command:** `.venv/bin/python -m pytest tests/unit -q -p no:warnings` — executed exactly once after the consolidated parser-regeneration cycle, this session.

**Result: 11,869 passed / 3 failed / 12 skipped / 400 subtests passed (0 errors)** in 516.11s.

Reconciliation against the accepted LE-M3 baseline (11,774 passed / 4 attributed failures / 12 skipped / 400 subtests):

| Delta | Attribution |
|---|---|
| +95 passed | +94 new LE-M4 module (`test_wsle_m4_error_stage.py`) + 1 EMJ-W12 graduation |
| −1 failure | the EMJ-W12 import-window assertion, graduated and targeted-tested per the accepted LE-M3 acceptance |
| 3 failures | exactly the three standing historical preservation qualifications: (1) M7 exempt-surface digest (now reflects attributed LE-M4 `stage_executor.py` drift), (2) persona M7 pin (standing attributed `persona_executor.py` drift), (3) DS18 stale-manifest constant |
| New failures | **ZERO** — no builder-gate graduation was forced elsewhere in the suite; the D2-L4/D2-L5/LE-M1/M2/M3 populations carried error-stage bodies in no existing fixture |

Every failure individually attributed; zero unexplained. The 12 skipped are the standing skips.

## Final Milestone Recommendation

**Disposition: GREEN — REQUEST: ACCEPT.**

- LE-M4 is implementation-complete within the commissioned Model A′ scope: authored `stage X: error` anchoring is production-reachable through the ordinary bootstrap pathway; the EXISTING ERROR executor, ON_ERROR transitions, error.* binding, canonical taxonomy, governance-refusal precedence and termination semantics are reused unchanged; failed-but-complete termination is demonstrated; journal and replay integrity hold with zero reinvocation and zero rediscovery.
- **NORM01..NORM16 16/16 PASS** and **NF01..NF12 12/12 PASS** (addendum §13/§14): on_error is recorded as Chord's final governed error-disposition boundary; COMPLETED_FAILED is mapped onto the existing evidence surface with no new state machine; existing `on_error` Chord files remain executable without rewriting (NORM14/NF01/NF02); the future DX/RC structured-exception reservation is recorded (NORM15/NORM16/NF12). try/catch/finally remains NOT implemented — DARK07/08/09 confirm rejection.
- Pause #12 binding throughout (no snapshot/checkpoint/restart/recovery/retry machinery; the recovery_strategy vocabulary is now fail-closed, not extended). No second error executor, no exception engine, no new routing architecture, no journal schema mutation, no provider transport modification.
- Qualifications reported: one narrow certified-surface ADDENDUM (`chorais/scena/validation/passes/stage_validation.py`, D01/D14 — the sole new XM8 member); parser-pin fixture graduations (test-assertion reconciliation); FCQR **R-31** registered OPEN/DEFERRED pending Authority ratification (branch-body goto concern, catalogue-only).
- XM8 LOCKED (43060214… / 405), drift ledger **32 attributed, zero unexplained**; M7 pins unchanged; thirteen standing pauses binding; pre-M1 rollback anchor `46c7172a` and the RESERVED pre-closure preservation commission unaffected.
- **STOP before LE-M5.** No remote push.
