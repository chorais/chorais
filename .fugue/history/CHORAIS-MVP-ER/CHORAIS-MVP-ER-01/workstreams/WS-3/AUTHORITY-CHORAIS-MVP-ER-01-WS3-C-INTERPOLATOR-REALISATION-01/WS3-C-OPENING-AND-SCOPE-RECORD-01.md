# WS3-C-OPENING-AND-SCOPE-RECORD-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Authority: figurativelycthulhu. Executor: Zed.
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: WS3-C, Interpolator Consumption and Typed Transformation.
Date: 2026-12-14.
Status: OPENING GATE DETERMINATION — PASS.

This record satisfies commission §3 (Mandatory Opening Gate) and carries the
D1 content (Opening Baseline and Interpolator Inventory) plus the D2
traceability summary. No behavioural implementation preceded this record.

---

## 1. Opening-gate verification results (2026-12-14, this session)

| Check | Instrument | Result |
|---|---|---|
| WS3-A/B baseline | `pytest tests/unit/test_ws3a_binding_realisation.py tests/unit/test_ws3a_fixture_corpus_fa.py tests/unit/test_ws3a_system_probe_sp_a.py tests/unit/test_ws3b_join_result_binding.py tests/unit/test_ws3b_fixture_corpus_fb.py tests/unit/test_ws3b_system_probe_sp_b.py -q` | **89 passed, 0 failed** |
| Chord sanity corpus | `scripts/chord-sanity-all` (canonical path; note: bare `chord-sanity-all` is NOT on PATH and `.venv/bin/chord-sanity-all` does not exist) | **118/118 passed, 0 failed** |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` | **13 failed, 3 passed, 390 subtests**; all 13 failing subtests reconcile one-to-one, by exact path and digest, against Rows 1–13 of `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`. Zero unexplained drift. Manifest digest verified unchanged `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`; membership 397 unchanged. |
| Canonical unit regression | `pytest tests/unit -q` | **10,351 passed, 12 skipped, 0 failed** (exact accepted WS3-B population) |
| System Probe availability | SP-A/SP-B suites included in the 89-test baseline | 4 SP-A + 5 SP-B subprocess-proven; the four-operation plugin (greet / system_name / delayed_echo) is unchanged and available |
| Standing pauses | B0-8 analogue | All thirteen standing pauses remain in force; none implicated (§15 exclusions re-checked below) |
| Permitted surfaces | B0-7 analogue | Every proposed modification classified against the issued scope — see §4 |

## 2. Interpolator inventory (D1) — Chord interpolation and transformation surfaces

### 2.1 Accepted language contract (ratified, reused — no new contract)

- **Pipe form** `${reference | filter(args) | filter}` and **{{reference}}** plain form.
  Parsed by `chord/ir/builder.py::_parse_interpolation_content` (builder.py:3044–3065):
  top-level `|` split; first segment is the reference path; each later segment is a
  `FilterCallIR(name, args)` (`chord/ir/types.py:156–199`). Filter arguments parse as
  scalar literals: quoted string (`ast.literal_eval`), `true`/`false`/`null`, int/float,
  bare-word string fallback (builder.py:3084–3108). Pipe form never populates the
  `format` field.
- **Legacy colon form** `${reference:format}`: parses as `format` with NO `filters`
  (builder.py:3061–3063) and emits the deterministic `DEP-INTERP-001` deprecation
  diagnostic (builder.py:3016–3042, UserWarning).
- **Effective builder compile-time behaviour** (`chord/ir/effective_builder.py`):
  `_extract_interpolation_expression` (1723–1744) normalises all three carriage forms
  into `(reference_expr, filter_calls, fallback_format)` — pipe-form `FilterCallIR`
  lists pass through; a colon format is **parsed as a filter chain** (`upper` ≡ filter
  name, same registry); for statically resolvable (inputs.-declared-literal)
  references the chain is applied at compile time via `_apply_filter_chain`
  (1867–1875) through `FilterRegistry.execute`. `exists` short-circuits to `true`
  (1714–1715) and `default` is filtered out as a no-op on present values (1719).
  Dynamically referenced interpolations keep
  `InterpolationIR(reference, format=fallback_format, filters=FilterCallIR list)` and
  reach runtime unresolved — the WS3-C consumption gap.

### 2.2 Transformation vocabulary — FilterRegistry (`chord/ir/filter_registry.py`, unpinned)

13 builtins: `upper, lower, trim, replace, json, indent, split, join, regex_match,
regex_replace, regex_extract, regex_findall, length`. `execute(name, value, *args)`
validates primitive input/args/output (`_is_primitive`: None, scalars, recursive
list/tuple/dict). Structured error types: `FilterNotFoundError` (`pipe.not_found`),
`FilterTypeError` (`pipe.invalid_type`), `FilterRegexError` (`pipe.invalid_regex`),
`FilterRegexGroupError` (`pipe.invalid_regex_group`). Names normalise
strip+lower. `length` is type-changing (→ int); `json` serialises canonically;
`regex_extract` may return `None` (defined absence); `split`/`regex_findall` return
lists. Filter bodies raise raw `TypeError`/`ValueError` for argument-contract
violations (e.g. `replace` count, `length` non-container, `indent` width, `join`
non-list, empty `split` separator).

### 2.3 Realisation classification (R1–R5)

| Surface | Classification | Evidence locus |
|---|---|---|
| Pipe-form parse → `FilterCallIR`/`InterpolationIR` | R4 RUNTIME-REALISED (language carriage) | `test_ir_builder_filters.py` (4), builder.py:3044–3108 |
| Compile-time chain application (static refs) | R4 RUNTIME-REALISED (compile-time consumption) | `test_ir_effective_builder_filters.py` (5), effective_builder.py:1677–1721 |
| FilterRegistry execution contract | R4 RUNTIME-REALISED | `test_filter_registry.py` (10) |
| **Runtime consumption of dynamic-reference chains (this commission's gap)** | **R1 DESIGN-REALISED → target R4** | absent today: colon-form refused (`stage_executor.py:2099–2111`); pipe form unrecognised (marker content resolved as a whole path); filters silently dropped by both materialisation renderers |
| Legacy colon form at runtime | R1 → target R4 under the same contract (see §3.3) | `test_filter_suffix_deferred_to_ws3_c` asserts the pre-WS3-C refusal |
| `default` / `exists` absence filters at runtime | R1 DESIGN-REALISED ONLY — **deferred** (see §3.4) | present only in the disconnected `chord/ir/filter_evaluator.py` |
| Disconnected evaluator `chord/ir/filter_evaluator.py` | COMPONENT-ONLY / DISCONNECTED — not adopted, recorded as residual | its own HITL-2 tests exercise dead paths only |
| `chord/ir/interpolation_validator.py` namespaces (`input/prev/execution/config/env`) | DISCONNECTED and **contradicts ratified AD-1 five-root vocabulary** — not adopted; recorded as an Authority flag | HITL-2 artefacts |
| `chorais/pipes/` governed PipeRegistry (`pre_pipes`/`post_pipes`) | Separate runtime surface with disjoint namespaced filters — **bridging requires separate Authority sanction**; unchanged | `docs/design/chord/filters.md` records deliberate separation |
| `transformation_rules` grammar keyword | Cognition-declaration vocabulary, unrelated to interpolation chains — unchanged | grammar surfaces |

Inventory conclusion: no declared transformation is silently disappearing — the pipe
and colon forms are parsed and carried end-to-end in IR; the only gap is runtime
application for dynamic references. No new transformation vocabulary is proposed.

## 3. Implementation contract decisions (within the issued scope)

### 3.1 Runtime vocabulary = the accepted pipe-form contract

Runtime transformations reuse **FilterRegistry builtins only**, with the same names,
the same `filter(args)` argument convention, and authored left-to-right application
order — identical to the compile-time contract the effective builder already
consumes. This is reuse of the accepted contract, not a new language contract. No
second resolver is introduced: the WS3-A `_ws3a_resolve_reference` machinery resolves
the reference path unchanged (five-root vocabulary, reserved-key protection, root
governance, refusal ordering); filters apply **after** successful resolution.

### 3.2 Resolution before transformation (§5.1)

Marker content is parsed into (reference path, filter chain). The path resolves
through the WS3-A contract exactly as today. Missing references fail BEFORE any
filter executes (INT-05; no empty-string or literal-text fallback). Governance
evaluation (§13) precedes transformation because governance is enforced inside
reference resolution; a prohibited root fails before the chain runs (INT-14).

### 3.3 Legacy colon form at runtime

The runtime will treat the colon suffix with the same semantics the effective
builder already applies at compile time: the format segment(s) are parsed as a
filter chain and executed via FilterRegistry. Rationale: compile-time-static
`${ref:upper}` already consumes `upper` as a filter today; refusing the identical
authored form at runtime for dynamic references would leave an accepted (albeit
deprecated) language form with incoherent position-dependent behaviour, violating
"no declared transformation may silently disappear". The pre-WS3-C refusal test
`test_filter_suffix_deferred_to_ws3_c` is deliberately superseded and replaced by
positive consumption conformance; the supersession is recorded in D3. The
`DEP-INTERP-001` deprecation diagnostic at parse time is untouched.

### 3.4 `default` / `exists` runtime absence handling — DEFERRED

`default`/`exists` are NOT FilterRegistry builtins; they exist only in the
disconnected `chord/ir/filter_evaluator.py` with a different argument convention.
Adopting them as runtime absence-handling vocabulary would be a new language-contract
determination (competing evaluator semantics exist and the compile-time `exists`
short-circuit has no dynamic analogue). Per commission §3 stop-condition
("existing transformation contracts cannot express the required behaviour → return
for Authority determination"), WS3-C **does not implement** them: an authored
`| default("x")` at runtime fails loudly (`binding.interpolation.filter_not_found`).
This is recorded as residual concern RC-WS3C-1 (runtime absence-handling filter
vocabulary) for Authority determination; no silent fallback exists meanwhile.

### 3.5 Absence and typed carriage

- `regex_extract` returning `None` is the registry's defined absence output
  (`None` is a registry primitive). Whole-marker interpolation carries `None` as a
  typed value (typed absence, INT-02 family).
- Embedded markers substitute via `str(...)`; a `None` transformed value substituted
  into a larger string would leak the text `"None"` — that is a silent falsification,
  so embedded `None` fails loudly with `binding.interpolation.absent_value`.
- Type-changing filters (`length` → int; `split`/`regex_findall` → list) carry the
  registry's output type as-is (INT-15); no silent coercion.

### 3.6 Error codes (canonical, origin `stage_executor`)

| Condition | Code |
|---|---|
| Authored filter segment does not match `name` / `name(args)` | `binding.interpolation.invalid_filter_expression` |
| Unknown filter name | `binding.interpolation.filter_not_found` |
| Registry input/argument/output type violation | `binding.interpolation.invalid_input_type` |
| Invalid regex pattern/flags | `binding.interpolation.invalid_regex` |
| Invalid regex capture group | `binding.interpolation.invalid_regex_group` |
| Filter-body argument-contract failure (raw TypeError/ValueError) | `binding.interpolation.failed` |
| `None` transformed value in embedded substitution | `binding.interpolation.absent_value` |

All failures are loud, attributable (marker, filter name, stage, invocation index in
metadata), and occur before the dependent operation executes. Refusals emit the
existing `binding_refused` (+ `policy_violation` for policy-coded) evidence events —
no trace-vocabulary change.

### 3.7 Provenance (INT-07/INT-08)

The existing `binding_resolved` event gains additive metadata **only when a filter
chain is present** (no-filter events remain byte-identical, preserving WS3-A/WS3-B
replay digests): `authored_marker` and a `transformation` block
(`filters: [{name, args}]`, `input_type`, `output_type`). Deterministic content →
replay-compatible event ids (INT-08).

## 4. Proposed implementation surfaces (B0-7 classification)

| Surface | Pinned? | Disposition |
|---|---|---|
| `chorais/runtime/stage_executor.py` | YES (ledger Row 10) | Modified: replace the `filter_deferred` guard with marker-content parsing + chain application inside the `_ws3a_resolve_authored_value` window. **Interim ledger Row 10 extended BEFORE modification** (pre-edit digest `ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce`). |
| `chorais/scena/ast.py` | YES (manifest `e18a93a4…`, currently clean — pre-edit digest equals frozen baseline) | Modified: `_render_interpolation_part` renders the `filters` list as authored pipe form (format suffix preserved when present). **New interim ledger Row 14 appended BEFORE modification.** |
| `chorais/runtime/hydration.py` | No | Modified: byte-mirrored `_render_interpolation_part` change (WS3-A AD-2 mirror contract). Tracked in the ledger's unpinned-surfaces table (pre-edit `b0a5397f1e7df3e0ea439bd155e455325f48201bc5ddeb51fd97097310b6f661`). |
| `chord/ir/filter_registry.py` | No | **Not modified** — consumed via import (stdlib-only module; import from `chorais.runtime.stage_executor` verified non-circular this session). |
| `chord/ir/builder.py`, `chord/ir/types.py`, `chord/ir/effective_builder.py`, grammar, parser, AST, EffectiveIR schema | YES (Rows 2/3/4 + manifest) | **Not modified.** No grammar/parser/AST/EffectiveIR change. |
| `tests/unit/test_ws3c_interpolator_realisation.py`, `tests/unit/test_ws3c_fixture_corpus_fc.py`, `tests/fixtures/runtime/ws3c/*.chord` | No (new/additive) | INT-01..16 + SP-C1..5 + FC fixture conformance. |
| `tests/unit/test_ws3a_binding_realisation.py` | No | One test superseded deliberately: `test_filter_suffix_deferred_to_ws3_c` → replaced by WS3-C consumption conformance (§3.3). Recorded in D3. |
| `docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md` | No | Additive designator updates (D9): basic interpolation, chained, typed, stage-output, join-result, transformation failures. Existing designator identifiers preserved. |
| `tests/fixtures/mvp/lockdown_manifest.json` | Manifest itself | **Never modified** (digest `c29c6aeb…` unchanged). |
| System Probe plugin, join strategies, coordinator, grammar | — | **Not modified** (commission §15). |

## 5. Commission §16 stop-condition check

No stop condition is implicated at opening: no grammar/parser change is required; the
accepted pipe-form contract expresses the required behaviour; the canonical resolver
is reused; governance and type preservation are established by design (§3.2/§3.5);
join-result eligibility is untouched (chains apply to already-eligible values); the
System Probe plugin is unchanged; WS3-A/B baselines are green; no unexplained drift;
no standing pause prohibits this work.

## 6. Opening determination

**PASS.** No behavioural implementation may precede this record; it is recorded
before any surface modification, and the interim ledger rows (Row 10 extension, new
Row 14, hydration unpinned row) are appended before the corresponding edits.

Residual concerns opened by this record:
- RC-WS3C-1: runtime absence-handling filter vocabulary (`default`/`exists`) —
  requires Authority language-contract determination. Destination: Authority /
  Chord language evolution routing.
- Flag (recording only): `chord/ir/interpolation_validator.py` namespaces contradict
  ratified AD-1 roots; dead evaluator `chord/ir/filter_evaluator.py` remains
  disconnected. Both recorded as pre-existing residuals; no action taken under
  WS3-C.

Next: ledger rows → implementation → INT/SP/FC evidence → D2–D12 → regression and
XM8 reconciliation → completion recommendation (Executor does not self-certify).
