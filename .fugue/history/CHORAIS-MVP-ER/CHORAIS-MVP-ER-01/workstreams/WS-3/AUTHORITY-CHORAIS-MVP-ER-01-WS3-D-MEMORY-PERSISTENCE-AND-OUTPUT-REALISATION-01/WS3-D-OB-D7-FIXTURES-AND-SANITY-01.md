# WS3-D OB-D7 — Chord Fixture and Sanity Report (Addendum §11, §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Output-block fixture coverage (addendum §11 required list)

| Required coverage | Fixture(s) | Corpus enforcement |
|---|---|---|
| Single output | fd01_scena_output_literal.chord | FD-AC-01/02/03/05 |
| Multiple outputs | fd02_scena_output_multiple.chord | FD-AC-01/02/03/05 |
| Structured output | fd03_scena_output_structured.chord | FD-AC-01/02/03/05; `test_out_b12` |
| Join-selected output | fd04_scena_output_join_selected.chord | FD-AC-01/02/03/05; `test_out_b07` |
| Memory output | fd06 (slot-paired write), fd07 (read + transform) | FD-AC-01/02/03/05; `test_memory_scopes_normalised_through_full_pipeline` |
| Missing output reference | fd10_missing_output_reference.chord | runtime-negative executable test (FD-AC-06) |
| Governance-refused output | **no dedicated authored fixture** — refusal evidence is executor-level because no authored governance syntax exists (RC-WS3A-2); covered by executable tests `test_governance_refusal_never_becomes_output` and `test_text_block_failure_marker_with_code_no_disclosure`; DOC-EX-049 records the fixture reference as deliberately UNRECORDED | disclosed limitation, not a silent gap |

Lowering negatives fd11–fd14 (nested marker, terminal collision, metadata clobber,
cyclic no-sink) guard the output-declaration pathway fail-loud at the
`chord_to_scena`/bootstrap layer (FD-AC-08).

## 2. Sanity

`scripts/chord-sanity-all` re-verified live 2026-12-15: **138/138** (corpus 124 → 138
under WS3-D; fd11–fd14 are sanity-positive round-trips by design, enforced by FD-AC-08
executable tests). All intended fixtures discovered (FD-AC-04); no silent skips; the
pre-existing corpus remains green.

## 3. Authoring integrity

No fixture introduces unsupported syntax for readability (commission §9 of the parent
documentation authority; addendum §11). fd07–fd09 declare no outputs — memory read
fixtures do not imply output publication.
