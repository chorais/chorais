# D5: Parser Regeneration and AST Reconciliation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Gates: LST-2 (Commission §7), LST-AST-2 / LST-AST-3 (Commission §12)

---

## 1. Rebuild Script Integrity

| Item | Value |
|---|---|
| Mandated mechanism | `bash scripts/rebuild_chord_parser.sh` |
| Script SHA-256 (baseline, D1 §2.2) | `6af3ca9d829eee28c4a16b5a0ff7ae34c624ad64b6a16b030cc7b9dbc55c3448` |
| Script SHA-256 (current, post-implementation) | `6af3ca9d829eee28c4a16b5a0ff7ae34c624ad64b6a16b030cc7b9dbc55c3448` — **UNCHANGED** |
| Script modification | **NONE** — ST-01 not triggered |
| Ad hoc regeneration commands used | **NONE** — every regeneration ran through the canonical script |
| Script backup snapshot | `.generated-backup/2026-12-14/` created by the script (secondary convenience only; the D1 `baseline/` copy is the authoritative preservation) |

## 2. Regeneration Execution

The rebuild was executed twice during the language phase (once for the grammar-phase reconciliation, once to demonstrate idempotence from identical inputs).

### 2.1 Generated-file inventory and digest chain

| File | Baseline (`a3ca5fc0`) | Post-rebuild (current) | Attribution |
|---|---|---|---|
| `chord/grammar/Chord.g4` | `e61c737d7d55…` | `caf62473f027…` | Expected — emitted from amended `grammar_text` (D3 §3.2, the only content delta) |
| `chord/parser/generated/ChordParser.py` | `a56b79ae3c89…` | `6345a1020332…` | Expected — new optional `timeoutClause` in wait/aggregate rule contexts |
| `chord/parser/generated/ChordVisitor.py` | `c6aad822a88f…` | `87f3a29ef08d…` | Expected — visitor signatures carry the amended rule contexts |
| `chord/parser/generated/ChordLexer.py` | `90c6a0114d78…` | `cfc9c0c6e87c…` | **Attributed non-semantic** — see §2.2 |
| `chord/parser/generated/ast_model_v2.py` | `761c4c28eb86…` | `11a23069d3c7…` | Expected — regenerated from the aligned EBNF |
| `chord/parser/generated/ast_model_v2.json` | `89a925fd1f2b…` | `4f6e99870961…` | Expected — regenerated from the aligned EBNF |
| `spec/chord.ebnf` | `c7645798655e…` | `ef4d6566e27d…` | Expected — direct alignment edit (D4 §2) |

Every changed file is attributable to either the G4 amendment or the EBNF alignment. **No unexpected changes.** In particular the token set did not change (no new timeout tokens — reuse of existing `TIMEOUT`/`DURATION_LITERAL`/mode keywords).

### 2.2 `ChordLexer.py` digest drift attribution

The lexer digest differs from baseline even for a no-op-relevant change. Comparison shows the sole delta is the generated header comment carrying the project root path (absolute path vs `$PROJECT_ROOT` form between runs). This is a non-semantic, attributed generation-environment artefact; the token vocabulary is identical. No grammar behaviour change is attributable to the lexer.

### 2.3 Idempotence (Commission §7.3)

A second rebuild from identical inputs produced no output differences beyond the known `ChordLexer.py` header-path artefact (§2.2). Determined: **effectively idempotent**; the header-path variance is documented and attributed, not silently accepted as semantic drift.

## 3. AST Reconciliation (Gate LST-AST-2 / LST-AST-3)

### 3.1 Pre/post `chord/parser/ast.py` comparison

| Digest | Value |
|---|---|
| Pre-rebuild (baseline `a3ca5fc0`) | `3a77b2f6df4f…` (recorded in D1 §2.3) |
| Script backup copy | Inspected — byte-identical to baseline (`ast.py` is never written by the script; D1 §4.1) |
| Post-implementation (commit `1a3376f2`) | `d466f393ad5f…` |

### 3.2 Previously accepted AST behaviour — preservation audit

D1 §4 established that `chord/parser/ast.py` is 100% hand-maintained and that its last historical modification was HITL-3 Batch M (`f57c8ed3`), with no WS-4-era modifications. The reconciliation audit confirms:

| Previously accepted region | Post-rebuild state |
|---|---|
| `ParallelQualifierAST` (timeout/strategy fields) | PRESENT — untouched |
| `visitScenaParallelQualifier` extraction pattern | PRESENT — **untouched** (explicit ST-10 control: Level-I timeout semantics unchanged) |
| `_duration_literal_to_ms` validating converter | PRESENT — reused as-is by the new shared helper |
| All Batch-M qualifier/visitor behaviour | PRESENT — 240 syntax/ergonomics/IR tests green post-rebuild |
| All constructor/visitor behaviour outside wait/aggregate | PRESENT — diff confined to `WaitQualifierAST`, `AggregateQualifierAST`, new `_timeout_fields_from_clause`, and the two wait/aggregate visitors (see D6 §2) |

**No previously accepted AST behaviour was removed, overwritten or disabled.** No restoration was required (the authorised carriage change is additive; the post-implementation digest `d466f393…` is the accepted final state).

### 3.3 New AST representation correctly reconciled

The regenerated parser contexts expose `timeoutClause()` on both the wait and aggregate qualifier contexts; the hand-maintained visitors consume it via the shared `_timeout_fields_from_clause` helper. Verified empirically by LST-11..LST-17 (structural chain) — all green.

## 4. Test Evidence

| Suite | Result |
|---|---|
| Targeted parser/AST/IR/WS-4 conformance (D1 §3 set) | 148 passed + 21 subtests, post-rebuild |
| LST conformance family (`tests/unit/test_lst_level_s_timeout.py`) | **33/33 passed** (final re-run this session) |
| Carriage-phase regression (syntax, ergonomics, scena IR, effective IR, end-to-end, round-trip ×2, chorus IR, 6 WS-4 files, G5 timeout semantics) | 240 passed + 21 subtests; round-trip pair 87 passed |
| Round-trip/raising gate embedded in rebuild script (chord-sanity) | Passed on each rebuild invocation |

## 5. Gate Determination

| Gate | Requirement | Status |
|---|---|---|
| LST-2 / LST-AST-2 | Canonical rebuild script used; script backup inspected; generated inventory recorded; no unexpected changes | **SATISFIED** |
| LST-AST-3 | Previously accepted AST modifications remain present; AST tests pass; new fields correctly represented; no unrelated constructor/visitor change | **SATISFIED** (no restoration needed) |
| §7.3 | Idempotence demonstrated; lexer variance attributed | **SATISFIED** |
| §7 gate conditions | Generated files attributable; AST behaviour preserved; no unexplained changes; parser tests pass | **SATISFIED** |

**Parser regeneration: ACCEPTED under Gate LST-2.**
