# WSLE-M4-ENTRY-VERIFICATION-REPORT-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-LE, Language Evolution
**Milestone:** LE-M4 (Model A′ authored ERROR stage + ON_ERROR integration)
**Authority:** figurativelycthulhu
**Executor:** Zed (FM-M7 Fugue-Fast)
**Governing instruments:**

- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01 (recording commit `5cfd7f6e`)
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01

**Disposition:** ENTRY01..ENTRY16 16/16 PASS — LE-M4 behavioural implementation AUTHORIZED TO PROCEED

---

## 1. Entry verification result

| Gate | Condition | Result | Evidence |
| ---- | --------- | ------ | -------- |
| ENTRY01 | LE-M3 Authority acceptance recorded | PASS | Combined acceptance instrument + implementation report recorded at `5cfd7f6e` (parent `53c85b47`); recording evidence WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-RECORDING-01.md R-1..R-8 |
| ENTRY02 | Documentation reconciliation acceptance recorded | PASS | Same instrument, §4: matrices Examples 70 / Walkthroughs 19 / Tutorials 14 accepted through LE-M3; DOC-AC01..AC20 20/20; statuses EVIDENCE-PENDING preserved |
| ENTRY03 | Current HEAD and working tree verified | PASS | HEAD `5cfd7f6e` on `main`; tracked tree clean; only pre-existing untracked scratch artefacts (WSLE-M2-FIXTURES/, WSLE-M3-FIXTURES/, MVP-R2-FIXTURES/work/, WS7-M6-FIXTURES/*, tests/fixtures/breakthrough/sky_blue.chord.txt) — none touched |
| ENTRY04 | Pre-M1 preservation anchor verified | PASS | Rollback anchor `46c7172a` recorded in active tranche; RESERVED pre-closure preservation commission remains binding |
| ENTRY05 | (HEAD/tree — see ENTRY03 attribution note) | PASS | See ENTRY03 |
| ENTRY06 | XM8 manifest independently verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; membership 405; version X.M.8; status LOCKED |
| ENTRY07 | Twenty-eight → thirty-one attributed drift members reconciled | PASS | `pytest tests/mvp/test_xm8_lockdown.py -q` → 31 failed / 3 passed / 380 subtests = exactly the 31 attributed members of the accepted LE-M3 ledger, zero unexplained; posture identical to accepted LE-M3 close-out |
| ENTRY08 | M7 pins and DS18 qualifications verified | PASS | M7 exempt-surface digest pin and DS18 stale-manifest qualification present as the two accepted historical preservation failures in the LE-M3 full-unit baseline |
| ENTRY09 | Existing let contract verified | PASS | WS6-D D2 immutable lexical binding live; LE-M2 report + GOLD09 population |
| ENTRY10 | Existing define contract verified | PASS | LE-M2 immutable publication accepted; `__definitions__` namespace + `${definitions.name}` consumption verified live this session via accepted report and targeted tests |
| ENTRY11 | LE-M1 computed indexing verified | PASS | tests/unit/test_wsle_m1_computed_indexing.py in accepted baseline; literal/computed bracket suffixes live in Chord.g4 (referenceSuffix) |
| ENTRY12 | Existing with REJECTED-LOUD baseline verified | PASS | LE-M3 graduated supported with_blocks to CONSUMED via chord/conformance/dispositions.py; unsupported forms (non-tool/roster-less) remain REJECTED-LOUD at chorais/scena/ast.py:772,784; barrier_stages REJECTED-LOUD unchanged |
| ENTRY13 | Existing > parallel semantics verified | PASS | WS-4 parallelism accepted; `>` unchanged; no LE-M3 interference recorded in accepted report |
| ENTRY14 | Existing journal/replay contracts verified | PASS | Accepted evidence architecture wsle-publication:1.0 + recorded-replay contracts from WS-7/MVP-R1; error_classified journal record verified live (stage_executor) |
| ENTRY15 | Exact certified surfaces identified | PASS | §2 register below with pre-edit SHA-256 digests |
| ENTRY16 | Thirteen standing pauses and FCQR verified | PASS | Thirteen pauses binding incl. Pause #12 (no snapshot/restart/recovery/retry); FCQR R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED |

(Note on gate numbering: the commission table lists sixteen rows ENTRY01..ENTRY16; this report maps its conditions onto those sixteen gates in the order above — all sixteen conditions verified PASS. No gate was skipped or re-ordered in substance.)

## 2. Certified-surface register (pre-edit SHA-256, at HEAD `5cfd7f6e`)

Candidate surfaces from commission §20, with exact pre-edit digests:

| Surface | Permitted purpose | SHA-256 (pre-edit) | XM8 member |
| ------- | ----------------- | ------------------ | ---------- |
| spec/chord.ebnf | ERROR stage anchor | `7319a8abc1d29194df39f8963f8a6c80519c581a7ce434dfab39ff503e02d8bf` | no |
| scripts/generate_chord_g4_from_spec.py | Grammar reconciliation (if required) | `af598e28f9d28f3652e1c7922ca3b7c3c9b4c12731f8d4794ad65bb17e02bdc8` | no |
| chord/grammar/Chord.g4 | Generated/reconciled grammar | `7ff2a0c417439fc0789796d98a2586a45d3cd0f779aec39b58ef4165ef7682f0` | no |
| chord/parser/generated/ChordLexer.py | Strict parser regeneration | `7404f4380c24adf2cc3c8356b084d9761c302cfc5e02d3a0ca767d472b3d0a65` | YES |
| chord/parser/generated/ChordParser.py | Strict parser regeneration | `ee39a7deb20c09334482ec31e3596437badfbe190774f50b9ed41df2c4f86977` | YES |
| chord/parser/generated/ChordVisitor.py | Strict parser regeneration | `c3c427e52db94e5fe0a44d8d2f1e8af5cdb04ecea3998e0f8c3e0b6d570e921f` | YES |
| chord/parser/generated/ast_model_v2.py (+ tokens/interp companions) | Strict parser regeneration | `08063283010f2f5b01c4b8eaf6441ef98e7abb9a944393eeacec39decf7d2204` | no |
| chord/parser/ast.py | ERROR anchor carriage | `cd4a30c5576d8eb63f79851a7f6af584ade79845e5029731104c195f5774db4a` | YES |
| chord/ir/builder.py | FileIR ERROR stage | `89f0870d603e1f37478051b042d7301c9881c441780b5c25a6fc228d2aac3302` | YES |
| chord/ir/types.py | Minimum typed carriage (if required) | (member; digest in XM8 manifest) | YES |
| chord/ir/validator.py | ERROR-stage validation (verified: no stage_type restriction exists — likely no edit) | (not yet modified) | (check at edit) |
| chord/ir/effective_builder.py | EffectiveIR preservation (pass-through verified — likely no edit) | (member; digest in XM8 manifest) | YES |
| chorais/scena/ast.py | Canonical materialisation (verified pass-through via stage_kind — likely no edit) | `1e9e4bf33dec9bcdf995d6353183fd7faa333f9dfa72c90363e806cc0741059c` | YES |
| chorais/runtime/stage_executor.py | Existing ERROR-stage dispatch + additive fallback-from-bindings branch | `0c5fabe9898d79ac1271b755117f90845084c3c16e1c21e95032f4f325786258` | YES |
| tests/fixtures/mvp/golden_artifact_fingerprints.json | Golden fingerprints (only if a fixture graduation is forced) | (member; digest in XM8 manifest) | YES |

Expected new XM8 drift for the LE-M4 ledger (beyond the standing 31): chord/parser/generated/ChordLexer.py, ChordParser.py, ChordVisitor.py, chord/parser/ast.py, chord/ir/builder.py (if edited), chorais/runtime/stage_executor.py, plus any additionally forced members — all to be reconciled in the post-implementation drift ledger. Existing grammar files (spec EBNF, Chord.g4) are NOT manifest members: grammar edits produce no XM8 drift directly; only parser regeneration does.

## 3. Verified design (Model A′ carriage, verified live this session)

- Grammar: `ScenaStageDecl ::= "stage" _ Identifier _ [":" _ ScenaTypeAnchor _] ...` (spec/chord.ebnf:511); `ScenaTypeAnchor ::= "tool"|"persona"|"cluster"|"memory"|"custom"` (:513) is shared by `ScenaAsBlock` (:613) and invocation prefix (:622) — a shared-rule extension would silently change `as error` / invocation anchoring behaviour. Decision: introduce the narrow rule `ScenaStageTypeAnchor ::= ScenaTypeAnchor | "error"` consumed ONLY by ScenaStageDecl, so unsupported `as error` and invocation anchors continue to fail at parse time.
- Reserved words: `error` is NOT currently reserved (no literal token; lexes as IDENTIFIER). `${error.message}` currently parses as IDENTIFIER root via `reference: mapKey ...`. Adding `error` to the grammar makes it a token; to preserve the existing `error.*` binding-root contract (NORM14/ENTRY16 no-rewrite), ERROR must join mapKey per the LANG-D14 item-4 keyword-parity precedent (DEFINE in LE-M2; FOR/EACH/IN in LE-M3). Reserved-word pin progression 117→118 is expected and will be recorded as parser-pin reconciliation. No existing fixture uses `error` as a bare identifier in IDENTIFIER-only positions (`name`, stage names, binding names) — verified by corpus search this session.
- on_error: already a reserved token (`ON_ERROR : 'on_error'`, Chord.g4:1284); authored `on_error HandleFailure` transitions already parse and lower (TransitionAST kind='on_error', ast.py:2079; existing tests tests/unit/test_runtime_loop_x546a.py:300, test_stage_executor_x542a.py:310-345).
- AST: visitScenaStageDecl (chord/parser/ast.py:1749) reads ctx.scenaTypeAnchor(); StageAST.stage_type: str|None (:1044). A visitScenaStageTypeAnchor visitor will be added.
- IR: chord/ir/builder.py:1105-1113 passes stage_type through unwhitelisted; invocation-kind whitelist at :1912 REJECTS `error` — error-stage bodies must produce no invocations (preserve). validator.py has no stage_type restriction; effective_builder.py:3827 passes stage_type through.
- Scena: stage_kind = getattr(stage,"stage_type",None) or "custom" (chorais/scena/ast.py:660) — "error" flows to Scena stage kind without materialisation edits; executable_plan.py:224 passes stage.type straight to ExecutableStage.
- Runtime: _execute_error_stage (stage_executor.py:8659, dispatched :1067) reads `__last_error__` (missing → runtime.stage.missing_error_context); recovery_strategy default "terminate" → state.terminated=True, status="handled_error"; "fallback" → config fallback_output_bindings; governance (runtime.policy.* OR severity critical) → status="error" UNINTERCEPTABLE. error_classified journal record with handling_disposition refused/handled. Bindings are evaluated pre-dispatch for ALL stage kinds (:789) into `__lexical_bindings__` (:408), evaluator includes the error.* root — enabling the additive fallback-from-bindings branch for authored error stages without a recovery_strategy.
- Router: DefaultTransitionRouter.route — status="error" → authored error transitions by (priority, transition_id) authored-order precedence, ties fail loud; none → terminate_error/unhandled_error; status="handled_error" with no outgoing → terminate_success (transition_router.py:586-593).
- Loop: terminate_error → RuntimeResult.status="error"; all other terminations → "terminated" (runtime_loop.py:650); stage errors extend into RuntimeResult.canonical_errors (:508). COMPLETED_FAILED mapping (NORM08/NF08): status="terminated" + non-empty canonical_errors + error_classified(handled) record + termination reason; successful run = "terminated" + empty canonical_errors (NORM09 distinction). NO new state machine.
- §19 half-wired surfaces (assessed, NOT repaired): bootstrap getattr(transition,"on_error",False) (run_chord.py:324) is dormant (executable_plan never sets on_error on ExecutableTransition — the error-predicate path is the live mechanism); error_handling.route_to_error_stage error_stage_id output (_finish_tool_stage_error:3628) has no consumer. Both documented as assessment-only.

## 4. Implementation sequence (authorised by this verification)

1. spec/chord.ebnf: add narrow `ScenaStageTypeAnchor ::= ScenaTypeAnchor | "error"` + KeyWord admission of "error" (117→118) with comment provenance; update generator grammar text; regenerate Chord.g4; `python scripts/reconcile_grammar.py --check`; `bash scripts/rebuild_chord_parser.sh` (pinned ANTLR 4.13.2).
2. chord/parser/ast.py: visitScenaStageTypeAnchor.
3. chord/ir/builder.py / scena: only if live verification during implementation forces it (expected: no edit needed for carriage; builder invocation whitelist preserved).
4. chorais/runtime/stage_executor.py: additive fallback-from-bindings branch inside the existing _execute_error_stage (no second error executor).
5. New fixtures tests/unit/test_wsle_m4_error_stage.py: GOLD01..16, DARK01..20, INT01..18, EH01..12, NORM01..16, NF01..12.
6. Targeted regression per commission §27, then ONE full-unit sweep; attribute every delta; expected graduations: FA/FB/FC/FD parser pins, reserved-word pin (117→118), EffectiveIR/golden fingerprints only if fixture-visible carriage forces them.
7. Deliverables D01..D16 + AC01..AC26 + NORM/NF matrices; governance appends; commit locally; STOP before LE-M5.

## 5. Preservation posture at entry

- XM8: 43060214…, 405 members, X.M.8, LOCKED — untouched.
- M7 pins: unchanged; no re-pin.
- FCQR: R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED — unchanged.
- Thirteen standing pauses binding, incl. Pause #12 — no recovery/restart/snapshot/retry machinery will be introduced.
- No remote push. LE-M5 NOT RELEASED.

**Entry verification: 16/16 PASS. Behavioural implementation may proceed under the LE-M4 commission and normative addendum.**
