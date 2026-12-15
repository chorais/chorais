# WS3-D OB-D5 — Structured Output and Type Integrity Report (Addendum §5, §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Requirements conformance

| Addendum §5 requirement | Status | Evidence |
|---|---|---|
| Numeric values remain numeric | SATISFIED | native-type serialisation; `test_out_b12_structured_output_preserves_type`; `test_abs_11_typed_numeric_fallback` (typed fallback carriage) |
| Boolean values remain boolean | SATISFIED | same type-carriage path as OB-08/09 |
| Collections remain structured | SATISFIED | `test_out_b12_structured_output_preserves_type`; `_render_text_value` nested rendering in text mode |
| Explicit null distinguishable from missing | SATISFIED | typed-absence model (D5 §2): stored null reads as null (`test_stored_null_reads_as_null_not_missing`); missing renders `[not resolved]`, never an empty value |
| Refused values not disclosed | SATISFIED | `test_text_block_failure_marker_with_code_no_disclosure`; refusal renders as attributable status only |
| Output names remain stable | SATISFIED | authored order from parsed source (`test_authored_order_from_parsed_source`) |
| Canonical result envelope remains available | SATISFIED | OB-15 byte-identity; additive printed payload only |
| Structured output NOT converted into a human-readable text block | SATISFIED | structured modes render `outputs` as a structured field within the existing result presentation (json key / yaml mapping), never as the text block |

## 2. Type-integrity mechanism

Declared output values are carried as resolved typed values from the canonical runtime
result; no stringification layer intervenes between resolution and presentation. Text
mode renders values for humans (`_render_text_value`); structured modes serialise the
native value. Neither mode re-resolves or re-types a value.

## 3. Known presentation-shape notes

- Canonical Python container forms may surface through chains (e.g. `tuple` for
  `split` results — the accepted WS3-C canonicalisation noted in WS3-C D2); output
  presentation serialises these canonical forms as-is.
- The synthesized `_<name>_memory_write` key is excluded from `outputs` and from the
  fallback channel (`test_fallback_excludes_synthesized_memory_write_keys`) — structured
  output never leaks the persistence bookkeeping key.
