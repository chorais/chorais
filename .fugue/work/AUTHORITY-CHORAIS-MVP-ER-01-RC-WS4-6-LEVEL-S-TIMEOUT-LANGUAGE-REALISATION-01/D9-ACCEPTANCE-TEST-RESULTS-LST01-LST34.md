# D9: Acceptance Test Results — LST-01..LST-34

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Instrument: `tests/unit/test_lst_level_s_timeout.py` — **33/33 passed** (final run this session, 15.14s), plus mapped WS-4 conformance families.

---

## 1. Positive Language Tests (Commission §11.1)

| ID | Scenario | Required result | Status | Evidence |
|---|---|---|---|---|
| LST-01 | Existing `> wait A, B` | Parses unchanged | **PASS** | `TestLst01to10AuthoredFormsChain` |
| LST-02 | Existing `> aggregate` | Parses unchanged | **PASS** | Same class |
| LST-03 | `> wait A, B timeout 500ms continue` | Parses | **PASS** | Same class (through StageIR + materialisation) |
| LST-04 | `> wait A timeout 1s partial` | Parses | **PASS** | Same class |
| LST-05 | `> wait A timeout 1s freeze` | Parses | **PASS** | Same class |
| LST-06 | `> aggregate timeout 500ms continue` | Parses | **PASS** | Same class |
| LST-07 | `> aggregate timeout 1s partial` | Parses | **PASS** | Same class |
| LST-08 | `> aggregate timeout 1s freeze` | Parses | **PASS** | Same class |
| LST-09 | Existing `> parallel timeout 1s continue` | Parses unchanged | **PASS** | Same class + T3-01/T3-13 |
| LST-10 | Existing strategy forms | Parse unchanged | **PASS** | Same class |

## 2. Structural Tests (Commission §11.2)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| LST-11 | Timeout survives parser AST | **PASS** | Chain class; D6 §3 |
| LST-12 | Timeout survives IR construction | **PASS** | `_extract_level_s_timeout` → `StageIR` |
| LST-13 | Timeout survives EffectiveIR | **PASS** | Existing StageIR fields carried |
| LST-14 | IR-to-Chord raising preserves timeout | **PASS** | `TestLst14to18RaisingAndEquivalence` |
| LST-15 | Raised source re-parses equivalently | **PASS** | Same class (`raise_chord_file` round-trip) |
| LST-16 | Materialisation carries timeout into Level-S stage configuration | **PASS** | Chain class materialisation assertions |
| LST-17 | Existing timeout-free forms remain unchanged | **PASS** | LST-01/02/10 + dict-shape stability (D6 §3) |
| LST-18 | G4 and EBNF equivalence demonstrated | **PASS** | Structural equivalence test (fixed and re-verified this session) |

## 3. Runtime Tests (Commission §11.3)

| ID | Scenario | Required behaviour | Status | Evidence |
|---|---|---|---|---|
| LST-19 | Level-S continue timeout | Existing participant deadline behaviour | **PASS** | `TestLst19to23AuthoredPathRuntime` — error + `runtime.join.participant_timeout`, `participant_deadline_s=0.5` |
| LST-20 | Level-S partial timeout | Successful subset returned | **PASS** | Same class — `runtime.join.timeout_partial`, decision `{timeout_partial: True}`, empty merge, abandoned participant, drain `succeeded` |
| LST-21 | Level-S freeze timeout | Explicit timeout failure | **PASS** | Same class — `runtime.join.timeout_freeze`, decision fail/cause `timeout_freeze` |
| LST-22 | Late participant completion | No post-join result mutation | **PASS** | Same class (late-result exclusion pinned) |
| LST-23 | Host timeout tighter than authored | Host limit wins | **PASS** | Same class — governance_resolver raw-dict host policy, effective scope 0.05s from authored 500ms |
| LST-24 | Governance refusal during Level-S execution | Refusal before subprocess start | **PASS (mapped)** | WS-4 T3-11 / P4-11 families (governance refusal-before-execution tests) |
| LST-25 | Repeated execution | Deterministic join evidence | **PASS** | Same class — identical semantic digest across repeats |
| LST-26 | Existing Level-I timeout | No behavioural regression | **PASS (mapped)** | T3-01/T3-13 + LST-09; `visitScenaParallelQualifier` untouched |

## 4. Negative Tests (Commission §11.4)

| ID | Scenario | Required behaviour | Status | Evidence |
|---|---|---|---|---|
| LST-27 | Invalid duration (`timeout abc`) | Explicit parse failure | **PASS** | `TestLst27to33NegativeLanguage` — `ChordParseError` |
| LST-28 | Invalid timeout mode (`timeout 1s yolo`) | Explicit failure | **PASS** | Same — `ChordParseError` |
| LST-29 | Timeout without required duration/mode (`timeout continue`, `timeout 1s`) | Explicit failure | **PASS** | Same — grammar requires both |
| LST-30 | Unknown wait target | Existing loud failure | **PASS (mapped)** | W2 family (RC-WS4-2 corrections) |
| LST-31 | Zero-deferral wait | Existing `runtime.join.wait_without_participants` failure | **PASS (mapped)** | W2 family |
| LST-32 | Unsupported qualifier combination | Existing refusal preserved | **PASS** | Negative class — wait + strategy → `ChordParseError` |
| LST-33 | Parenthesised `QUORUM(2)` | Remains unsupported | **PASS** | Negative class — `ChordParseError` |
| LST-34 | Previously accepted AST behaviour — all relevant tests green | **PASS (mapped)** | Combined regression matrix (D10) |

## 5. AST Preservation Gate (Commission §12)

| Gate | Status | Reference |
|---|---|---|
| LST-AST-1 Baseline | **SATISFIED** | D1 §5 |
| LST-AST-2 Rebuild | **SATISFIED** | D5 §1–2 |
| LST-AST-3 Reconciliation | **SATISFIED** | D5 §3 (no restoration needed) |
| LST-AST-4 Final verification | **SATISFIED** | D10 regression matrix |

## 6. Tree-Sitter Acceptance (Commission §10)

Recorded in D7: accepted forms parse with zero errors (corpus-pinned), rejected forms produce ERROR nodes, corpus 8/8 green.

## 7. Summary

**33/33 LST-family tests passing. All mapped families (T3, W2, P4, STG, governance, isolation, replay) green per D10. No commission acceptance test fails.**
