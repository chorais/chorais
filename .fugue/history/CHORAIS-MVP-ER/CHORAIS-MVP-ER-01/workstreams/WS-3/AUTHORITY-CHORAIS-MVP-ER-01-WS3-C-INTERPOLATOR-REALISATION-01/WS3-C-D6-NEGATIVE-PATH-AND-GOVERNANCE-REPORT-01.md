# WS3-C D6 — Negative-Path and Governance Report (Gates WS3-C2, WS3-C4)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Negative-path integrity (Gate WS3-C2)

Commission §9 requirements and their executable evidence:

| Requirement | Evidence | Result |
|---|---|---|
| Unknown transformations fail explicitly | INT-09 (`test_int_09_unknown_interpolator` → `binding.interpolation.filter_not_found`) | PASS |
| Missing references do not become empty strings | INT-05 (explicit failure before chain); INT-11 (literals unchanged) | PASS |
| Invalid types are not silently coerced | INT-04 (`invalid_input_type` for mappingproxy); INT-06 (bare `join` on str → `failed`) | PASS |
| Failed transformations do not return synthetic success | INT-06; SP-C5 (no subprocess, refusal event); fc06 (no dependent invocation) | PASS |
| Prohibited values are not exposed | INT-14 (governance refusal precedes transformation); WS3-A reserved-key protection unchanged through chains | PASS |
| Failed or late participants not reintroduced through transformation | INT-13 negative (`binding.reference.unknown_participant` pre-chain); eligibility decided by join evidence before filters | PASS |
| Existing tool governance remains authoritative | WS3-A root governance unchanged; INT-14 | PASS |

Canonical error vocabulary (origin `stage_executor`, opening record §3.6):
`binding.interpolation.invalid_filter_expression` · `filter_not_found` · `invalid_input_type` ·
`invalid_regex` · `invalid_regex_group` · `failed` · `absent_value`.
Error-mapping order: `FilterRegexGroupError` → `FilterRegexError` → `FilterTypeError` →
`FilterNotFoundError` → (`TypeError`, `ValueError`) → `failed`.

**WS3-C2: SATISFIED** — no unresolved or prohibited value reaches a consuming provider through
an interpolator.

## 2. Governance and replay (Gate WS3-C4)

| Requirement | Evidence |
|---|---|
| Governance evaluation before restricted value consumption | INT-14; root governance inside the unchanged WS3-A resolution ordering (opening record §3.1–3.2) |
| No unauthorised access through transformation chains | Reserved-key protection (B-G-1, WS3-A) applies before chain application; chains never widen the resolvable vocabulary |
| Binding-source attribution | `reference` metadata unchanged; `authored_marker` added (chain present only) |
| Transformation identity | `transformation.filters` (name + rendered args, authored order), `input_type`, `output_type` |
| Input/output type evidence | INT-02/INT-04/INT-15 metadata assertions |
| Consuming-stage attribution | unchanged WS3-A invocation-event attribution |
| Replay-compatible transformation ordering | INT-08 (identical event ids with chain present); chain-free events byte-identical (INT-07 negative) — WS3-A/B replay digests preserved |

**WS3-C4: SATISFIED** — governance and provenance consistent with WS3-A and WS3-B; the existing
MVP-GOV1-01 boundary is consumed, not extended (RC-WS3A-2 untouched).
