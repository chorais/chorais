# WS6-D Milestone D1 Implementation Report — Authored Institutional Identity

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§11, Milestone D1)
Baseline: HEAD `6217047b` (uncommitted working tree; no commit/push authority), XM8 `88747390…` SHA-256 verified, membership 399, X.M.8 LOCKED
Report format: commission §15. Status: **D1 COMPLETE — stop at D1 Authority checkpoint.**

## 1. Scope completed

**Modified files (authorised Tier A only):**

- `chorais/runtime/stage_executor.py` (ledger entry D1-1, `765b3518…` → `7567ff5b…`):
  - WS6-D constants block (closed three-mode vocabulary, closed `collective_decision` / `conflict_resolution` / `cce` / `decision_projection` key sets, closed strategy and Equal-Voice procedure vocabularies, `typed_exact` projection comparison).
  - Four additive `_ws6d_*` methods: `_ws6d_collective_decision_error`, `_ws6d_collective_decision_source` (programmatic `config["collective_decision"]` direct route wins; authored `consensus_behaviour.collective_decision` route; never merged; non-mapping `consensus_behaviour` → `authored_cluster_carriage_invalid`; absent/empty → legacy), `_ws6d_validate_collective_decision` (full D1 contract: mandatory closed-vocabulary `mode`; optional `chairman` alias; mode-required/forbidden `equal_voice`/`cce`/`decision_projection` sub-blocks with `equal_voice` validated through the REUSED WS6-C M6 agreement validator and `first_non_empty` excluded per D0 D04; optional `conflict_resolution` with fail_explicit default, arbiter/strategy and max_rounds mutual constraints; fail-closed authority-alias resolution — exactly one declared member alias per appointment, never persona name, D-7), and `_ws6d_collective_decision_not_active` (interim gate).
  - D1 wire-in inside `_execute_cluster_stage`, positioned after the WS6-C M6 agreement gate and before the WS6-B R-28 multiplicity gate: source lookup → alias-count computation (ONLY when a collective-decision source exists; the legacy path computes nothing) → validation → interim gate. Runs BEFORE any member dispatch.
- New `tests/unit/test_ws6d_d1_institutional_identity.py` (ledger entry D1-2).

**Not touched:** all Tier B surfaces, `engine.py` (frozen digest re-verified `e0ce4ec9…`), `persona_executor.py`, `chorus_executor.py`, Registry, journal, replay, grammar, XM8 manifest.

**D1 behavioural scope respected:** no `collective_outcome` emission, no CCE invocation, no mode dispatch (all deferred to D4b). "Missing/refused authority handled explicitly" at D1 = pre-dispatch alias validation failure (approval-record determination #2).

## 2. Acceptance

- D1 conformance suite: **41 passed** (`test_ws6d_d1_institutional_identity.py`).
- Tight blast-radius regression (7 baseline suites per IMP-D11): **189 passed** (`test_ws6a_cluster_dispatch`, `test_ws6b_collective_results`, `test_ws6c_governed_agreement`, `test_ws6c_alias_binding`, `test_ws6c_member_resolution_table`, `test_ws6c_r28_multiple_outputs`, `test_ws6c_emr_collective_replay`).
- D1 checklist: authored appointment contract validated ✔ (closed vocabularies, mode-required sub-blocks); Arbiter identified by member alias ✔ (appointment contract validated; behavioural adjudication deferred); Chairman procedural role carried in contract ✔; no implicit authority ✔ (persona-name test; no default Arbiter); missing/refused authority explicit ✔; PPRST identity preserved ✔ (no carriage changes); legacy clusters unchanged ✔; targeted tests green ✔; XM8 drift attributed ✔ (§5).
- Interim-gate tests verify ZERO member dispatches for all three validated modes (`captured == []`), plus correct gate metadata (`stage_id`, `decision_mode`, `chairman`, `arbiter`).

## 3. Negative paths (fail-closed, zero dispatches)

Unknown top-level key; missing mode; unsupported mode (`…_mode_unsupported` with accepted_modes); non-string chairman; `equal_voice` required-missing (equal_voice/both) and forbidden-inert (cce_only); `cce`/`decision_projection` forbidden-inert (equal_voice) and required-missing (both); empty/absent `ranking_policy`; implicit and explicit `comparison` (must be `typed_exact`); `first_non_empty` excluded from Equal-Voice — explicit no-auxiliaries form hits the D04 rejection (`collective_decision_invalid`, procedure metadata); implicit-default and explicit-with-auxiliaries forms propagate the reused M6 validator's `authored_agreement_invalid`; unknown `conflict_resolution` key; unsupported strategy (`…_strategy_unsupported` with accepted_strategies); appointed_arbiter without arbiter; arbiter with non-appointed strategy; bounded_deliberation without/zero/bool/negative max_rounds; unresolvable (0) and ambiguous (>1) chairman/arbiter aliases with role/alias metadata; canonical persona name never substitutes for an authored alias.

## 4. Compatibility

- Absent and empty `collective_decision` configuration → accepted WS6-C pathway byte-identical: `first_non_empty` arbitration with `deterministic_minimal_arbitration` classification, no `collective_decision` output key, full member dispatch. Legacy path performs no WS6-D computation.
- Existing WS6-C agreement validation, alias binding, member resolution, R-28 and EMR replay suites: 189/189 green.

## 5. Preservation (XM8 interim ledger)

- Ledger updated: `.fugue/state/CHORAIS-MVP-ER/WS6D-XM8-INTERIM-DRIFT-LEDGER-01.md` entries D1-1 (`stage_executor.py` `765b3518…` → `7567ff5b96b091c685095d5c24d08c786eaad7f1c159b3e1be7c028390c62d0a`, Tier A authorised, additive) and D1-2 (new test file, recorded for the consolidated D7 re-freeze proposal).
- All 13 other protected-surface digests recomputed post-D1: exact match to pinned values. **Zero unexplained drift.** No manifest modification.

## 6. Concerns (deviations and Authority decisions required)

1. **Determination #1 (interim gate) — for Authority confirmation.** A validated WS6-D contract currently fails closed behind `runtime.stage.collective_decision_not_active` with zero dispatches. Rationale (approval record): the legacy pathway would misrepresent a legitimate 50/50 deadlock as a `first_non_empty` arbitration success or an `agreement_not_reached` failure. Replaced by three-mode dispatch at D4b.
2. **`strategy` reserved-keyword finding — Authority decision required (affects D2/D4b/D5 authoring).** `STRATEGY : 'strategy'` is a reserved Chord lexer keyword and is NOT among the closed `mapKey` alternatives, so `conflict_resolution { strategy: … }` **cannot be expressed in authored Chord text today** (parse error: `mismatched input near 'strategy' expected '[', '}'`). D1 exercised those validation paths through the component evidence class over the programmatic direct route's contract shape (hand-built mappings), which the source contract explicitly reserves for programmatic/reserved carriage plans. Options for the Authority: (a) rely on the programmatic route only; (b) authorise a narrow Tier B grammar change (mapKey alternative for `STRATEGY` or a renamed authored key) at a later milestone with the full parser-regeneration cycle; (c) rename the authored key in the WS6-D configuration contract. No grammar change was made at D1.
3. Minor evidence-class note: the conflict-resolution and Arbiter-alias classes are component-route (weaker class) for exactly the surfaces blocked by concern #2; every authorable surface is mirror-covered. Consistent with the WS6B evidence-class doctrine (a weaker class never satisfies a stronger requirement — the stronger mirror evidence exists wherever the language permits authoring).

## 7. Recommendation

**GREEN** — D1 implemented within authorised Tier A scope, all targeted and baseline tests green, zero unexplained XM8 drift, frozen contracts intact.

## 8. Requested action

**CONTINUE** — awaiting the D1-end Authority checkpoint direction (CONTINUE / HOLD / RETURN / STOP) before D2 (Predicate-Filtered uses).
