# WSLE-M1-ACCEPTANCE-RECORDING-01

LE-M1 Acceptance Recording Evidence — AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01

Executor: Zed (FM-M7 Fugue-Fast) · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-LE
Date: 2026-12-21 · HEAD at recording: 958433c7 (post b9b27bf3, 175cd4d7)

## R-1. Instruments Recorded Verbatim

1. AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01 recorded verbatim (§1–12 + Authority Sign-off + acceptance rationale, unchanged) at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01.md`.
2. AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 recorded verbatim (§1–19 + Authority Sign-off + drafting rationale, unchanged) at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01.md`.

Section headings, tables, gate lists, D-1..D-15 and sign-off blocks transcribed without amendment. The M2 commission recording does NOT release LE-M2 implementation in this act; LE-M2 work proceeds only after this recording commit under the M2 commission's own entry gates.

## R-2. Accepted Population Verified Against Recorded Implementation Report

| Accepted population (instrument §2) | Recorded evidence | Match |
|---|---|---|
| LE-M1-IDX01..IDX12 12/12 PASS | `WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-REPORT-01.md` D02/D15 | ✓ |
| LE-M1-GEN01..GEN12 12/12 PASS | same report D14 | ✓ |
| LE-M1-GOLD01..GOLD12 12/12 PASS | same report D07 | ✓ |
| LE-M1-DARK01..DARK16 16/16 PASS | same report D08 (exact codes, call counts, governance dispositions) | ✓ |
| LE-M1-INT01..INT14 14/14 PASS | same report D09 (INT14 = production CLI) | ✓ |
| LE-M1-AC01..AC24 24/24 PASS | same report D15 | ✓ |
| New fixture population 56 passed, 14 subtests | `tests/unit/test_wsle_m1_computed_indexing.py` at b9b27bf3 | ✓ |
| Full-unit regression 11,629P / 6 attributed F / 12S / 387 subtests / 0 errors | same report D12 (≈502s, population 11,647 exact) | ✓ |
| Unexplained XM8 drift Zero | D13: 19 pre-existing + 6 newly attributed = 25, zero unexplained | ✓ |

The single post-regeneration full-unit sweep is accepted as satisfying the commissioned execution policy (instrument D-4). The three additional corpus failures (FB-AC08/FC-AC08/FD-AC09) were attributed to parser-digest assertions and graduated to `fc2221cf…` without further product-source changes; FA-AC08 graduated pre-sweep.

Determination recorded: **LE-M1 ACCEPTED GREEN** (instrument D-1, D-2).

## R-3. Accepted Language Contract Recorded (instrument §3, D-3..D-9)

- Evaluated indices must be non-negative integers; `true` is NOT a valid index (bool-first typed gating, independently of Python's bool ⊂ int subtype); float, string, nil and negative indices fail explicitly (D-3: IDX04/IDX05/IDX06/IDX07/DARK05 evidence).
- Index expressions evaluate deterministically; canonical ordinal segments ride the existing WS-3 resolver; existing literal ordinal indexing `[0]` unchanged; immutable lexical binding binding; unsupported arithmetic fail-closed; governance/replay contracts preserved.
- Accepted scope: computed indexing in evaluated operand positions ONLY — binding values, conditional expressions, where predicates, supported runtime marker resolution. **Lexical computed indexing remains OUTSIDE the accepted scope (D-9)**; no general lexical-indexing expansion is authorised.
- Found-and-fixed regex defect disposition recorded (instrument §6, D-7): capturing-group truncation in the computed-marker bracket scanner could silently transform a negative index into a positive ordinal; corrected non-capturing form applied pre-fixture at `chorais/runtime/stage_executor.py:365`; DARK05/DARK11 verify explicit rejection.
- Certified-surface addendum recorded (instrument §5, D-6): `chord/emitter/common.py` five-line computed-index round-trip correction for where predicates — ACCEPTED AS A NARROW ADDENDUM, limited to the exact recorded change and digest; establishes no general authority over surfaces outside future commissions. Minimum-change confirmation accepted: `chord/ir/types.py` and `chord/ir/effective_builder.py` unchanged; no second evaluator; no second WS-3 resolver.

## R-4. Parser Regeneration and Graduations Accepted (instrument §4, D-3, D-5)

Strict regeneration process accepted: canonical EBNF reconciled, generator grammar text reconciled, `Chord.g4` regenerated, ANTLR 4.13.2 verified, generated artifacts regenerated through the accepted script, reconciliation checks passed, no manual generated-file edits, mandatory full-unit regression executed. Generated parser digest recorded as `fc2221cf…`.

FA/FB/FC/FD corpus parser-pin graduations accepted as test-assertion reconciliation against the newly regenerated parser — NOT behavioural golden rewrites (D-5). Historical parser evidence remains preserved in the LE-M1 report.

## R-5. FM-M9 Production Conformance Accepted (instrument §7, D-8)

INT14 exercised authored computed-index Chord through the ordinary production bootstrap pathway (`chord/bootstrap/run_chord.py`) using the real SP-A wheel in an isolated child process: actual production CLI invocation, computed-index resolution, typed argument materialisation, existing governance admission, existing execution pathway, no second resolver. LE-M1 computed indexing is accepted as production-conformant within its commissioned scope — this does NOT imply future lexical-indexing or collection-iteration forms are supported.

## R-6. Preservation Posture (instrument §8, D-14, D-15)

XM8 `43060214…`/405/X.M.8/LOCKED unchanged; drift ledger advanced additively to **25 attributed members (19 pre-existing + 6 LE-M1), zero unexplained**; no re-freeze. M7 pins preserved; the three accepted preservation qualifications remain (M7 exempt-surface digest, persona M7 pin, DS18 stale-manifest assertion). FCQR unchanged: R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED. All thirteen standing pauses binding incl. Pause #12.

Live certified-digest recomputation at recording HEAD, all matching accepted values:

| Surface | SHA-256 (prefix) |
|---|---|
| `chord/bootstrap/run_chord.py` | `55aba185eb4630dc` |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae78` |
| `chorais/runtime/replay_contract.py` | `4ed52378d0fad8ef` |
| `chorais/runtime/replay_harness.py` | `0a38fbc49a962fb5` |
| `chorais/scena/ast.py` | `47fe7b6c3845897a` (with REJECTED-LOUD at :637 intact for LE-M3) |
| `chord/emitter/common.py` | `3bbc8f508ae8a404` (accepted addendum state) |
| `chord/parser/generated/ChordParser.py` | `fc2221cf479032b2` (recorded regenerated digest) |

## R-7. LE-M2 Progression and Boundaries (instrument §9, D-10..D-13)

- Next scheduled milestone: LE-M2 Immutable define Publication. Its implementation commission has been recorded (R-1) and must establish its own certified surfaces, grammar-regeneration requirements, fixtures and acceptance gates before implementation. **LE-M2 was NOT RELEASED by the acceptance alone — it is released only by the separately recorded M2 commission.**
- M2 commission boundaries recorded as received: `let` remains local/immutable; `define` publishes once into an execution-scoped immutable namespace; duplicate publication fails closed; publication journalled and replayable; future `for each`/`with` execution cannot overwrite published values; no new evaluator, resolver or scheduler. LE-M3 (`for each` + persona-scoped `with`, D-11) and LE-M4 (Model A′, D-12) remain RESERVED, NOT RELEASED.
- Mandatory final WS-LE pre-closure preservation commission `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01` remains RESERVED, mandatory before WS-LE closure, comparing the pre-M1 rollback anchor `46c7172a` against the completed WS-LE state (D-13).

## R-8. Recording Acts Completed (instrument §11)

1. Acceptance instrument recorded verbatim (R-1.1). 2. LE-M1 marked ACCEPTED GREEN (R-2). 3. LE-M1 evidence package preserved (the report at b9b27bf3/958433c7; this recording attests it). 4. Certified-surface addendum recorded (R-3). 5. Parser-pin graduations recorded (R-4). 6. Regex-defect disposition recorded (R-3). 7. XM8 drift ledger updated additively to 25 attributed (R-6). 8. Session log appended additively; active tranche updated; tranche-map `:01-ws-le-m1-accepted` bullet appended. 9. This acceptance-recording evidence returned (R-1..R-8). 10. LE-M2 commission recorded verbatim and acknowledged (R-1.2, R-7).

## R-9. Boundary

LE-M1 implementation STOP boundary lifted by the recorded M2 commission; LE-M2 work proceeds under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 with its own opening-baseline and certified-surface gates. Zero product-source, parser, runtime, grammar, test or fixture modification in this recording act (the two instrument files and this recording are governance records). Records additive, no historical rewrite. Scratch excluded from commits. LOCAL commits only; **NO remote push** (D-15).

**RETURN: LE-M1 ACCEPTANCE RECORDED — GREEN. LE-M2 COMMISSIONED; IMPLEMENTATION TO PROCEED UNDER THE M2 COMMISSION'S ENTRY GATES.**
