# XM8-D1 — Consolidated Change Inventory

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§6 XM8-D1).
Date: 2026-12-15. Executor: Zed. Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
(digest `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`, **397 members, UNMODIFIED**).
Baseline: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (sole preservation file), including the
2026-12-15 consolidation-reconciliation note appended by this commission.

Classification: preservation preparation only. **No manifest modification performed or authorised by this deliverable.**

## 1. Authorised modification phases consumed (commission §1)

| # | Phase | Implementation instrument(s) | Pinned drift contribution | Unpinned contribution |
|---|---|---|---|---|
| 1 | Aggregate-strategy realisation (RC-FCP-1A) | AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01; six-entry preservation act §2 populations A1–A4 (act SUSPENDED) | Rows 1–4 era values (runtime_loop, ir/builder, parser/ast, ChordParser) | — |
| 2 | C-7a correction | C-7a corrective commission (D-REQ-1); C-7a closure disposition §7 | Row 1 superseding digest (runtime_loop) | — |
| 3 | Golden-fixture corrections / WS3-TRANSITION Option C split | AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 (§3 C1–C4); fixture-corpus corrective commission (D-REQ-1 populations B1/B2); blocker-evidence commission | Rows 5–9 (fingerprints, 4 golden-error files); NEW fixture `scena_validation_error.chord` (unpinned; membership 397→398 proposal) | `test_xm7_full_system_validation.py` repoint; `test_golden_errors.py` alignment; ledger rows 6–9 companion re-baselines |
| 4 | WS3-A binding implementation | AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01 (commit `20526feb`) | Rows 10–12 (stage_executor, runtime_classes, run_chord) | hydration.py, assembly_lowering.py, runtime_trace_schema.json ×2, C8A/GOV1/SP-A test modules, ws3a fixture corpus fa01–fa08 |
| 5 | WS3-B join-result implementation | WS3-B commission and acceptance dispositions (tranche record) | (via WS3-C-era pinned set; no separate pinned file beyond Rows 10–14 population) | join-result test modules and fixtures |
| 6 | WS3-C interpolator implementation | WS3-C commission and acceptance dispositions | Pinned-set era values for runtime_loop/ir/builder/parser/ast/ChordParser/stage_executor/run_chord/context_builder/scena-ast; Row 14 (scena/ast) | interpolation test modules, fixture corpus |
| 7 | WS3-D memory + output implementation (incl. D5 Option B) | AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01; AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 + ADDENDUM WS3-D-OUTPUT-01; commit `12e9ceee` | stage_executor (G1→G3), run_chord (D3/D5), scena/ast (EBC-1A), chord_to_scena (D5), chord/cli (D5), NEW members ir/types.py + ChordVisitor.py (D5-attributed), ChordParser regen (`dbaaa60f…`), parser/ast + ir/builder (D5; resulting digests recorded via the 2026-12-15 ledger reconciliation note) | scena_output_lowering.py (new), scena_merge.py, chord/test_runner/cli.py, chorais/cli/main.py (first pass), EBNF/grammar/ast_model regen corpus, fd01–fd14 fixtures, MEM/ABS/OUT/OUT-B/OB/FD test modules, docs matrices, .fugue hardening corpus |
| 8 | H4 CLI alignment (Q1–Q7) | AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01 §4 + ADDENDUM WS3-D-H4 (commit `e25528ad` era) | chord/cli.py (Q5 help-text only: `7398fc7c…` → `38352650…`) | chorais/cli/main.py (`ff8b1685…`), chorais/cli/runtime_cli.py (`55d79fe0…`), chorais/observability/_core.py (`7a293a86…`), chord/test_runner/reporter.py (`f09d722c…`), cli_lsp_schema_snapshot.json (`adcfb8dc…`), CP parity + SP-H4 test modules, docs designator updates |

## 2. Final pinned drift population (18 paths, all ledger-attributed)

| # | Path | Era-attributing phase(s) | Final current digest (recomputed 2026-12-15) |
|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | Aggregate + C-7a | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` |
| 2 | `chord/ir/builder.py` | Aggregate + WS3-D D5 | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` |
| 3 | `chord/parser/ast.py` | Aggregate + WS3-D D5 | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` |
| 4 | `chord/parser/generated/ChordParser.py` | Aggregate + WS3-D G3 regen | `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419` |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | Golden corrections (3-value re-pin) | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` |
| 6 | `tests/golden/errors/ir_error.chord` | Golden corrections B1 | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` |
| 7 | `tests/golden/errors/ir_error.json` | WS3-TRANSITION C1 | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` |
| 8 | `tests/golden/errors/validation_error.chord` | Golden corrections B2 | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` |
| 9 | `tests/golden/errors/validation_error.json` | WS3-TRANSITION C2 | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` |
| 10 | `chorais/runtime/stage_executor.py` | WS3-A + WS3-C + WS3-D (G1, G3) | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` |
| 11 | `chorais/runtime/runtime_classes.py` | WS3-A | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` |
| 12 | `chord/bootstrap/run_chord.py` | WS3-A + WS3-D (D3/D5) | `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` |
| 13 | `chorais/runtime/context_builder.py` | WS3-C era | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` |
| 14 | `chorais/scena/ast.py` | WS3-C + WS3-D EBC-1A | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` |
| 15 | `chord/bootstrap/chord_to_scena.py` | WS3-D D5 | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` |
| 16 | `chord/cli.py` | WS3-D D5 + H4 Q5 | `383526505816a49b9761782763117faf7f8432a0da95c9e8148dd3ecec63af39` |
| 17 | `chord/ir/types.py` | WS3-D D5 (new drift member) | `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9` |
| 18 | `chord/parser/generated/ChordVisitor.py` | WS3-D D5 (new drift member) | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` |

ChordLexer note: `chord/parser/generated/ChordLexer.py` was an authorised WS3-D regeneration surface with
**expected digest-identical** outcome (`cfc9c0c6…`); live recomputation confirms the manifest value — it is NOT
part of the drift population and requires no manifest change.

## 3. Unpinned ledger-tracked surfaces (recorded; NO manifest action proposed)

H4 close-out five-file set (`ff8b1685…`, `55d79fe0…`, `7a293a86…`, `f09d722c…`, `adcfb8dc…` — all verified live
2026-12-15 against the H4 close-out record, zero drift) plus the unpinned WS3-A/B/C/D surfaces enumerated in the
interim ledger (hydration, assembly_lowering, runtime_trace_schema mirrors, scena_output_lowering, scena_merge,
EBNF/grammar/ast_model regen corpus, test modules, docs matrices, fixture corpora). These remain unpinned and
outside the proposed re-freeze diff.

## 4. Consolidated re-freeze request provenance

An earlier RC-FCP-1A-era XM8 re-freeze request was prepared (commit `c6d2b17b`) and **NOT executed**; the
six-entry preservation act remains SUSPENDED. This commission supersedes it with the full WS-3 population above.
