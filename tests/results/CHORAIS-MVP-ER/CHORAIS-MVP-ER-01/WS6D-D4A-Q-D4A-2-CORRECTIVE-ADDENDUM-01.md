# WS6-D D4a — Corrective Addendum: Q-D4A-2 Negative-Number Rationale

- **Addendum ID:** WS6D-D4A-Q-D4A-2-CORRECTIVE-ADDENDUM-01
- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Phase:** WS6-D
- **Milestone:** D4a (closed, GREEN/CONTINUE)
- **Governing instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01
- **Corrects:** §D4A-D11 qualification Q-D4A-2 of `WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-REPORT-01.md`
- **Executor:** Zed
- **Authority:** figurativelycthulhu
- **Date:** 2026-12-19
- **Class:** Additive corrective record — NO historical text rewritten, NO product-source change, NO XM8-manifest change.

---

## 1. Purpose and Determination

The D4a milestone report recorded Q-D4A-2 with the rationale that F11/F12 (negative and
non-finite weight rejection) were exercised at component level because "the authored
grammar admits no negative or non-finite numeric literals". Executor verification against
the live grammar and runtime shows the **negative half of that rationale is incorrect**;
the non-finite half stands. This addendum records the corrected position.

**Authority determination recorded by figurativelycthulhu:** negative integers and
floating-point numbers are usable, parsed and lowered correctly, and available wherever
they are grammatically applicable; any expansion of the applicable surfaces will arise
naturally as further programmes are implemented. No surface expansion is authorised or
required by this addendum.

## 2. Corrected Rationale

| Element | Recorded (Q-D4A-2) | Corrected (verified) |
| --- | --- | --- |
| Negative literals | "grammar admits no negative numeric literals" | **INCORRECT.** `WIDE_NUMBER : ('+' \| '-')? INT ('.' INT)? ([eE] [+-]? INT)?` (Chord.g4, ratified M.1/C-3 superset) admits signed literals; `primitiveValue` admits `WIDE_NUMBER`. Negative literals parse in every `primitiveValue` position, including the D4a weighting map. |
| Non-finite literals | "no non-finite literals in grammar" | **STANDS.** No `nan`/`inf` token forms exist; `1e400` raises an explicit `ChordParseError` at AST construction (D2 IMP-09/LANG-AP40 finite guard). F12 remains genuinely component-route. |
| F11 route | component-only (forced) | **Route was a choice, not a necessity.** Negative-weight rejection is expressible authored end-to-end (§4 below). The fixture evidence at component level is behaviourally identical; nothing changes in the acceptance population. |

## 3. Verified Numeric-Literal Behaviour (live evidence, 2026-12-19)

**Token lowering** (`chord/parser/ast.py::_parse_number`, with the D2 finite guard):

| Authored form | Lowered value | Python type |
| --- | --- | --- |
| `-3` | `-3` | `int` |
| `+2` | `2` | `int` |
| `-0.4` | `-0.4` | `float` |
| `-5e-1` | `-0.5` | `float` |
| `5.0e3` | `5000.0` | `float` |
| `1e400` | `ChordParseError` — "numeric literal '1e400' is not a finite number: Chord rejects NaN, infinity and out-of-range numeric literals" | — |

**Authored end-to-end placement** (scena-level `metadata { a: -3, b: +2, c: -0.4 }`):
parse → `CanonicalScena` → `build_runtime_context` → full mirror runtime all succeed;
`RuntimeContext.scena_metadata` reads back `a: -3 (int)`, `b: 2 (int)`, `c: -0.4 (float)`
with exact types preserved (`CanonicalScena.metadata.values` and
`RuntimeContext.scena_metadata` are the two verified read surfaces; nested maps preserve
float types, e.g. `nesting.inner: -1.5 (float)`).

**Applicable-surface boundary (grammatical, not numeric):** a bare `metadata { … }` block
is accepted at scena level (`scenaMetadataBlock`), chorus level (`chorusMetadataBlock`)
and in assembly/profile/posture field lists (`metadataField`); `persona > cognition` and
`persona > config` bodies accept only `metadata_requirements`/`metadata_propagation`;
stage bodies accept no `metadata` field. These are placement rules of the accepted
grammar, independent of numeric sign.

**Bracket-index exception (unchanged, by design):** only unsigned `NUMBER_LITERAL` is
admitted inside `[n]` reference segments (D2-L5 contract); negative and fractional indices
remain grammatically impossible.

## 4. Authored Negative-Weight Rejection Reaches the D4a Validator (F11 complement)

Executed end-to-end through the D4a fixture harness
(`_source("NegW", _TWO_MEMBER_BODY, _weighted_config(("Analyst: -1", "Skeptic: 1")))`):

- Parse: **succeeds** — `Analyst: -1` is grammatically admissible in the
  `consensus_behaviour { collective_decision { equal_voice { weighting { members { … } } } } }`
  authored position.
- Runtime: reaches the D4a pre-dispatch validator and fails closed with the typed error
  `runtime.stage.collective_decision_weighting_invalid`, `result.status == "error"`.
- Conclusion: the negative-weight prohibition (Instrument 2 §3 — negative weights fail)
  is enforced on an authored path, not only at component level. The validator contract is
  unchanged and remains correct; the component-route evidence (F11) is complemented, not
  contradicted, by this authored-path evidence.

## 5. Impact Assessment

- **No acceptance result changes.** All D4A-IMP01..12, AC01..20 and F01..F24 results stand
  as recorded. Q-D4A-2's *behavioural* content (invalid weights fail closed before
  dispatch, zero provider calls) is unchanged; only its stated *rationale* is corrected.
- **No product-source change** is made by this addendum. The grammar, lowering, validator
  and runtime already behave as determined in §1.
- **No XM8 change.** Manifest `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`,
  membership 399, LOCKED, untouched; zero new drift entries (this addendum is records-only).
- **Surface expansion deferred.** Per the Authority determination, widening the set of
  surfaces that accept signed numeric literals (e.g. persona-level metadata carriage) is
  NOT actioned here and will arise through future programme implementations where a
  consuming behaviour requires it.

## 6. Recording

This addendum is recorded additively alongside the D4a report; the original Q-D4A-2 text
in `WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-REPORT-01.md` is
preserved verbatim and is superseded on this point by this addendum. Session log and
Working State carry additive pointers. Local commit only; no push.
