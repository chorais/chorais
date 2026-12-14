# WS3-C D3 — Interpolator Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Summary

WS3-C established runtime consumption of authored interpolation chains: a Chord-authored
reference resolves through the **unchanged WS3-A contract**, the authored filter chain applies
left-to-right using the **existing FilterRegistry builtins**, and the transformed value and
type reach the consuming tool. No second resolver, no new interpolation syntax, no
grammar/parser/AST/EffectiveIR change, no System Probe change, no join-strategy change.

## 2. Modified surfaces

### 2.1 `chorais/runtime/stage_executor.py` (XM8-pinned — ledger Row 10 extension)

Additive WS3-C block:

1. `_WS3C_FILTER_REGISTRY` — module-level `FilterRegistry()` singleton (the accepted contract;
   names normalise strip+lower).
2. `_ws3c_parse_marker_content(content)` — parse-before-resolve: splits the marker content into
   reference path + ordered filter chain, mirroring `chord/ir/builder.py::_parse_interpolation_content`.
   Malformed chain expressions refuse with `binding.interpolation.invalid_filter_expression`
   **before any resolution**. Legacy colon form (§3.3 opening record) is consumed as a one-link
   chain; the WS3-A colon guard is superseded (see §4 below).
3. `_ws3c_resolve_marker(...)` — resolution via the unchanged WS3-A machinery
   (`_ws3a_resolve_reference`; five-root vocabulary, reserved-key protection, root governance,
   refusal ordering), then ordered chain application. Typed-absence handling per opening
   record §3.5 (`binding.interpolation.absent_value`).
4. `_ws3c_apply_chain(...)` — left-to-right FilterRegistry application with canonical error
   mapping (opening record §3.6): `FilterRegexGroupError` → `invalid_regex_group`;
   `FilterRegexError` → `invalid_regex`; `FilterTypeError` → `invalid_input_type`;
   `FilterNotFoundError` → `filter_not_found`; raw `TypeError`/`ValueError` → `failed`.
   No silent fallback.
5. Provenance: `binding_resolved` event `extra` gains `authored_marker` + `transformation`
   block (`filters` with name/args, `input_type`, `output_type`) **only when a chain is
   present**. Chain-free events are byte-identical to the WS3-A/B shape (INT-07 negative,
   replay-digest preservation).

### 2.2 `chorais/scena/ast.py` and `chorais/runtime/hydration.py` (renderers)

`_render_interpolation_part` extended to render authored filters in canonical pipe form
(`${path | name(args) | ...}`; `:format` suffix preserved). Byte-mirror contract (AD-2):
**OUTPUT equality only** — both renderers produce identical output; docstrings may differ.
XM8 ledger: Row 14 (`ast.py`, previously manifest-clean) + unpinned `hydration.py` row;
pre-edit and resulting digests recorded in the ledger gate record.

### 2.3 Unpinned test/fixture/doc surfaces

- `tests/unit/test_ws3c_interpolator_realisation.py` (new) — INT-01..16 + SP-C1..C5 (36 tests).
- `tests/unit/test_ws3c_fixture_corpus_fc.py` (new) — FC-AC-01..08 + fixture-linked runtime tests.
- `tests/fixtures/runtime/ws3c/*.chord` (new, six fixtures) — sanity corpus 118 → 124.
- `docs/{examples,walkthrough,tutorials}-matrix.md` (additive) — D9.

## 3. Contract conformance

- **Resolution before transformation (§5.1):** enforced — unresolved references never reach a
  filter as literal text (INT-05; error precedes chain).
- **Ordered transformations (§5.2):** authored order honoured (INT-03, SP-C4); no reordering.
- **Type preservation (§5.3):** `transformation.output_type` recorded; type changes only where
  the filter contract permits (`length` → int, `split`/`regex_findall` → list, `json`
  serialisation); structured values preserved where required (INT-02).
- **Failure behaviour (§5.4):** unknown filters, invalid input types, missing references,
  invalid arguments and prohibited access all fail explicitly with attributable diagnostics
  (INT-04..06, INT-09, INT-10, INT-14; SP-C5; fc06).

## 4. Disclosures

1. **Test supersession:** WS3-A's `test_filter_suffix_deferred_to_ws3_c`
   (`tests/unit/test_ws3a_binding_realisation.py`) is superseded by
   `test_filter_suffix_consumed_by_ws3_c` — the formerly-deferred behaviour is now implemented
   and asserted consumed. One-for-one replacement; no WS3-A assertion weakened (suite 56 green).
2. **Quoted filter arguments are not authorable in Chord source string literals** (observed
   end-to-end): an embedded `"` terminates the Chord string literal, so the marker never forms.
   The renderers' quoted-argument output is provenance-correct but not round-trippable through
   authored source. Bare filters and numeric args (`indent(2)`) are authorable. Recorded as
   **RC-WS3C-2** (D11) — a language-authoring limitation, not a runtime defect; fixtures use
   bare/numeric forms only (fc06 header documents this).
3. **Executor canonicalisation note (pre-existing):** dict → `mappingproxy`, list → `tuple`
   canonicalisation means `invalid_input_type` metadata reports `mappingproxy` for dict inputs
   (INT-04) and `tuple` for list inputs (INT-02). Pre-existing behaviour, unchanged by WS3-C;
   recorded here for diagnostic fidelity.
4. **Superseded guard:** the WS3-A `binding.reference.filter_deferred` refusal is replaced by
   consumption (see §4.1); the refusal no longer exists.

## 5. Realisation determination

WS3-C interpolator consumption: **R4 RUNTIME-REALISED** within authorised scope — demonstrated
by INT-01..16 executor conformance, SP-C1..C5 independent-subprocess end-to-end consumption,
and the fc fixture corpus. No R5 end-user parity determination is made by this commission.
