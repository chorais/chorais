# WS3-B Consolidated Digest

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Authority: figurativelycthulhu
Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

This digest concatenates D1–D11 into a single report, per the WS-3 commission's
digest requirement. Individual deliverables live beside this file.

## 1. Objective and outcome

Chord-authored downstream stages can now consume the actual eligible results of
completed parallel joins through the ratified five-root binding contract.
`joins.<join_id>.winner`, `.selected`, `.participants.<pid>.<output_key>.<field>`
and governed `.evidence` resolve through the **existing WS3-A resolver**; failed,
refused, abandoned and late participants stay evidence-only. C-8b is
implemented; closure is recommended for Authority determination (never
self-closed).

## 2. What changed

- `chorais/runtime/stage_executor.py` (pinned, ledger Row 10 extension):
  reserved key `__ws3b_join_results__`; four ratified join categories;
  `stage_` prefix identity mapping (RC-WS3A-1); internal key
  `tool:<target>#<index>` → author-facing bare identity `<target>#<index>`;
  evidence-derived eligibility recording; `joins.` resolution in the existing
  locus; reserved-key protection held. A WS3-A `inputs` branch unintentionally
  removed by an earlier editing mishap was restored to accepted behaviour
  (disclosed).
- `chorais/runtime/context_builder.py` (pinned, ledger Row 13, new): additive
  completion of the tool-registry scan to include `parallel_invocations` rows —
  latent defect first exercised by SP-B (mixed parallel+sequential compositions
  spuriously refused their parallel targets; WS-4 parallel-only tests were
  vacuous). Full defect narrative in D2 §2.2.
- Additive tests: `test_ws3b_join_result_binding.py` (C8B + NB + governance +
  replay + stage identity), `test_ws3b_system_probe_sp_b.py` (SP-B1..5),
  `test_ws3b_fixture_corpus_fb.py` (FB-AC-01..10); fixtures
  `tests/fixtures/runtime/ws3b/fb01..fb04*.chord`.
- `test_ws3a_binding_realisation.py`: one test renamed and made more specific
  (`joins.` now operational; `memory.` still deferred) — no WS3-A requirement
  weakened (disclosed).

## 3. Evidence summary

| Population | Result |
|---|---|
| C8B-01..12 component matrix | 12/12 PASS (D4) |
| NB-01..10 negative paths | PASS (D6; NB-09 via preserved C-7a coverage) |
| SP-B1..B5 System Probe (independent subprocess) | 5/5 PASS (D5) |
| FB fixture conformance | 10 passed, 4 subtests (D7) |
| Full WS3-B gate batch | 85 passed, 12 subtests |
| Full canonical unit baseline | **10,351 passed, 12 skipped, 0 failed** |
| Chord sanity corpus | **118/118** (114 → 118; both canonical invocations agree) |
| XM8 lockdown | 13 failed / 3 passed / 390 subtests — all reconciled to Rows 1–13; **zero unexplained drift**; manifest digest unchanged `c29c6aeb…` |

## 4. Mandatory disclosures

(a) Restored WS3-A `inputs` branch in `stage_executor.py` (ledgered Row 10
surface; WS3-A suite re-verified).
(b) Renamed WS3-A test `test_vocabulary_only_roots_deferred_to_ws3d`.
(c) Ledger Row 13 `context_builder.py` defect + fix, digests
`90fc9974… → 9136411d… → ca172512…` (comment-only correction).
(d) SP-B composition correction to the ratified D5 §3 bare-identity model
(traversal `participants.<pid>.<output_key>.<field>`).
(e) Fixture corpus growth 114 → 118.

## 5. Residual concerns

- RC-WS3A-1: implementation portion resolved (authored↔plan mapping, loud
  unmapped failure, provenance); authored consumer-stage ergonomics remain a
  language-surface item for the future declared-binding phase.
- RC-WS3A-2: open, destination MVP-GOV1-01 (authoring contract for
  `binding_root_permissions`).
- MVP-GOV1-01: enforcement consumed per GOV-1 ruling; executable GOV1-style
  conformance now exists; concern remains open under governance ownership.
- `memory.` root: vocabulary-only until WS3-D. Interpolator runtime consumption:
  WS3-C, uncommissioned.

## 6. Completion recommendation

**PASS WITH RESIDUAL CONCERNS** — all mandatory gates WS3-B0..B8 satisfied
(D11). C-8b closure recommended; Authority act required. WS3-C, WS3-D and WS-5
remain unopened. No XM8 re-freeze executed; consolidated re-freeze remains
deferred to a separate Authority act.
