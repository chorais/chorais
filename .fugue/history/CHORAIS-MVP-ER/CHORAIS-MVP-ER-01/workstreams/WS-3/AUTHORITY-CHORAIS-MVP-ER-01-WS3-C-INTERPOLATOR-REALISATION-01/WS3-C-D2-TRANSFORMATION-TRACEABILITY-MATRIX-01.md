# WS3-C D2 — Chord-to-Runtime Transformation Traceability Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Companion to the opening record (D1: `WS3-C-OPENING-AND-SCOPE-RECORD-01.md`), which established
the inventory and realisation classification. This matrix traces every traced interpolation
construct from Chord source to runtime consumption **after** implementation.

## 1. Full-chain trace (per construct)

| Construct | Chord declaration | AST | IR | EffectiveIR | Runtime consumer | Input type | Output type | Failure behaviour | Governance | Provenance | Realisation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pipe-form marker, no filters | `${inputs.query}` | accepted marker grammar (pinned parser, digest unchanged — FC-AC-08) | `InterpolationIR(reference, format=None, filters=[])` | carried verbatim | WS3-A resolver locus (`_ws3a_resolve_reference`) | per root contract | resolved value | canonical `binding.*` failures (WS3-A, unchanged) | root governance, unchanged | `reference` metadata only (no chain ⇒ no WS3-C provenance block; event shape byte-identical — INT-07 negative) | R4 (WS3-A, unchanged) |
| Pipe-form marker with chain | `${inputs.query \| upper}` / `${... \| trim \| upper}` | accepted marker grammar (unchanged) | `InterpolationIR(reference, format, filters=[FilterCallIR...])` (`.pipes` alias) | carried; compile-time chain pre-applied for static refs (existing effective-builder behaviour, unchanged) | **WS3-C block** in `stage_executor.py`: `_ws3c_parse_marker_content` → `_ws3c_resolve_marker` → `_ws3c_apply_chain` | resolved value (str/int/bool/list/tuple/dict primitive gate) | last filter's output, type recorded | explicit `binding.interpolation.*` (§3.6 opening record); no silent fallback | root governance **before** resolution; refusal precedes chain | `authored_marker` + `transformation` block (`filters`, `input_type`, `output_type`) on `binding_resolved` — chain present only | **R4 RUNTIME-REALISED (this commission)** |
| Legacy colon form | `${ref:fmt}` | accepted marker grammar (unchanged) | `InterpolationIR(reference, format=fmt, filters=[])` | carried | same WS3-C locus; format consumed as a one-link filter chain (`_ws3c_parse_marker_content`, opening record §3.3) | resolved value | formatted value | `binding.interpolation.*` as above | unchanged | chain-provenance emitted (chain present) | **R4 RUNTIME-REALISED (this commission)** |
| Whole-marker absence | `${inputs.absent_value \| upper}` | unchanged | `InterpolationIR` | carried | WS3-C locus: typed-absence handling → `binding.interpolation.absent_value` | absent (typed) | — | explicit absent-value refusal | unchanged | `reference` in error metadata | **R4 (this commission, opening record §3.5)** |
| Embedded marker with chain | `Hello ${inputs.user.name \| upper}!` | unchanged | `InterpolatedStringIR(parts)` | carried | per-part resolution in the same locus; partial failure aborts the whole value | per part | assembled string | first failing part aborts (`INT-06` partial-failure test) | per part | per-part metadata | **R4 (this commission)** |
| Literal marker-shaped text | `"x {not-a-marker} y"` / unmarked text | unchanged | literal `str` part | carried | never enters WS3-C locus | — | literal unchanged | n/a | n/a | none (no binding events) | R4 (WS3-A, unchanged; INT-11) |
| Compile-time chains (static refs) | `${literal \| upper}` | unchanged | `FilterCallIR` carriage | effective builder pre-applies (pre-existing, unchanged) | effective value — no runtime marker | static | static | existing compile-time diagnostics | existing | existing | R4 (pre-existing, unchanged) |
| `default` / `exists` filters | not authorable at runtime | — | — | — | **deferred (RC-WS3C-1)** — unknown-name path refuses | — | — | `filter_not_found` | — | — | R1 DESIGN-REALISED only — deferred, per opening record §3.4 |
| Disconnected evaluator `chord/ir/filter_evaluator.py` | n/a | n/a | n/a | n/a | NOT adopted (dead code — flagged to Authority, D11) | — | — | — | — | — | COMPONENT-ONLY / DISCONNECTED |
| `chord/ir/interpolation_validator.py` namespaces (`input/prev/execution/config/env`) | n/a | n/a | n/a | n/a | NOT adopted — contradicts ratified AD-1 five-root vocabulary (Authority flag, D11) | — | — | — | — | — | DISCONNECTED |
| `chorais/pipes/` governed PipeRegistry | n/a | n/a | n/a | n/a | unchanged — bridging requires separate Authority sanction | — | — | — | — | — | separate runtime surface (unchanged) |

## 2. No declared transformation silently disappears

- Every construct parsed into IR reaches a runtime consumer or a recorded disposition
  (deferred / disconnected / unchanged), per the opening-record inventory §2.3.
- The only gap identified at opening — runtime application of dynamic-reference chains —
  is closed by this commission at R4.
- Grammar, parser, Chord AST and EffectiveIR schema: **unchanged** (parser digest pinned and
  asserted by FC-AC-08; XM8 Rows 3–4 unchanged in population).

## 3. Compatibility scope

The same transformation model applies to `inputs.`, `stages.` and `joins.` roots (INT-01,
INT-12, INT-13; fixtures fc01, fc04, fc05). `memory.` remains WS3-D (not activated);
`error.` remains subject to its accepted execution context (not activated).
