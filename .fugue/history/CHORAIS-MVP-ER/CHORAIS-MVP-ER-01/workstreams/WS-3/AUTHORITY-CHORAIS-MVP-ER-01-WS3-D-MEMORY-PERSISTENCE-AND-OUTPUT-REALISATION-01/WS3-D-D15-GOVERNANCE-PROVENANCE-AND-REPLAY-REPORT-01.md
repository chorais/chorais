# WS3-D D15 — Governance, Provenance and Replay Report (Gate WS3-D8)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D8: SATISFIED.** Memory retrieval, transformation and composition output
create no route around existing governance. A value refused at retrieval remains refused
at transformation and output; no output formatter restores or reveals a prohibited value.

## 2. Governance preservation

| Requirement | Evidence |
|---|---|
| Governance before consumption (root check → operation governance → resolution → chain) | D2 §3; unchanged WS3-A ordering; `test_mem_06_refusal_skips_adapter` |
| Refusal distinct from absence (structural: refusal raises before any absence outcome exists) | `test_abs_05_root_refusal_never_becomes_default`; `test_governance_refusal_never_becomes_output` |
| Refusal preserved through `default`/`exists` | ABS-05, ABS-08 (D10) |
| Prohibited values never disclosed through the CLI | `test_text_block_failure_marker_with_code_no_disclosure` (code only, no value) |
| Read/write admission, scope restrictions, canonical scopes only | `test_supports_canonical_scopes_only`; `test_unknown_scope_adapter_refusal`; `test_scope_isolation_same_key` |
| Postflight sanitisation shared with `memory_read` | `_memory_postflight_payload` consumed unchanged (D2 §5) |
| Reserved-key protection | `test_fallback_excludes_synthesized_memory_write_keys`; `test_resolved_values_and_memory_write_exclusion` |
| No governance bypass via output publication | `test_governance_refusal_never_becomes_output`; refused outputs render as attributable failure status only (OB-14) |

## 3. Provenance

- Binding-event provenance discipline (WS3-A/B/C contract, unchanged shape) extends to
  memory reference resolution and declared-output resolution: source, scope, key and
  operation attribution ride the existing `binding_*` evidence events.
- Memory records carry source attribution on write/read
  (`test_scalar_round_trip_value_mode_and_records`); transformation lineage remains
  WS3-C's (`authored_marker` + `transformation` blocks).
- Output values carry authored-name ordering provenance
  (`test_authored_order_from_parsed_source`); synthesized `_<name>_memory_write` keys are
  never presented (provenance of what is *not* output is equally explicit).

## 4. Replay

- `test_abs_12_replay_identical_event_ids` — absence decisions produce identical event
  ids across repeat runs.
- Output resolution is deterministic over authored declarations
  (`test_authored_order_from_parsed_source`; slot names sorted for determinism at lowering —
  `test_slot_names_sorted_for_determinism`).
- Scope note: replay evidence here establishes determinism of the WS3-D decision events
  within the existing replay contract; cross-process replay fidelity remains governed by
  the pre-existing replay machinery and was not re-baselined under WS3-D.

## 5. Failure typing

Missing ≠ null ≠ empty ≠ refused ≠ failed (D5 §2); operational failures never masquerade
as absence (ABS-09); failed/late participants are never exposed as selected outputs
(OUT-10); output failures are reported with attributable codes and never rendered as
successful values (OUT-18, OB-13/14).
