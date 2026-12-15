# D4: G4/EBNF Equivalence Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Gate: LST-1 / Commission §6

---

## 1. Correspondence Matrix (Commission §6.2 required rows)

| G4 production | EBNF production | Semantic equivalence | Test evidence |
|---|---|---|---|
| `scenaWaitQualifier : GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?` | `ScenaWaitQualifier ::= ">" _ "wait" _ Identifier { _ "," _ Identifier } _ (TimeoutClause)?` | **EQUIVALENT** — one-or-more target list; optional timeout suffix | LST-01, LST-02 (timeout-free parses unchanged); LST-03..LST-05 (timeout forms parse); LST-18 structural assertion |
| `scenaAggregateQualifier : GT AGGREGATE (timeoutClause)?` | `ScenaAggregateQualifier ::= ">" _ "aggregate" _ (TimeoutClause)?` | **EQUIVALENT** — optional timeout suffix | LST-02 (unchanged); LST-06..LST-08 (parse); LST-18 |
| `timeoutClause : TIMEOUT DURATION_LITERAL timeoutMode` | `TimeoutClause ::= "timeout" _ DurationLiteral _ TimeoutMode` | **EQUIVALENT** — mode is mandatory after duration in both | LST-29 (`timeout 1s` without mode → `ChordParseError` in both readings); LST-18 |
| `timeoutMode : CONTINUE \| PARTIAL \| FREEZE` | `TimeoutMode ::= "continue" \| "partial" \| "freeze"` | **EQUIVALENT** — exactly three modes | LST-28 (`yolo` mode → parse failure); LST-18 |
| `scenaParallelQualifier : GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?` | `ScenaParallelQualifier ::= ">" _ "parallel" _ (TimeoutClause)? (StrategyQualifier)?` | **UNCHANGED** (existing Level-I timeout authoring) | LST-09, LST-26 |
| Duration syntax (`DURATION_LITERAL` fused int+unit token; ms/s/m/h) | `DurationLiteral` (same vocabulary) | **EQUIVALENT** | LST-27 (`timeout abc` → failure); LST-18 |
| Optional timeout placement | `(TimeoutClause)?` in both, always trailing the qualifier | **EQUIVALENT** | LST-01..LST-08 |
| All other scena qualifier productions | Corresponding productions | **UNCHANGED** | Full-diff inspection (D3 §4); LST-10 |

## 2. EBNF Amendment (verbatim diff, `a3ca5fc0` → `4d27f641`)

```diff
+/* RC-WS4-6: Level-S timeout authoring — TimeoutClause is now optional on
+   wait and aggregate qualifiers (aligned to the amended G4; no new tokens). */
 ScenaWaitQualifier
-                 ::= ">" _ "wait" _ Identifier { _ "," _ Identifier } ;
+                 ::= ">" _ "wait" _ Identifier { _ "," _ Identifier } _ (TimeoutClause)? ;

 ScenaAggregateQualifier
-                 ::= ">" _ "aggregate" ;
+                 ::= ">" _ "aggregate" _ (TimeoutClause)? ;
```

The EBNF amendment was authored **after** the G4 amendment, per the mandated ordering.

## 3. Equivalence Requirements Checklist (Commission §6.1)

| Requirement | Status |
|---|---|
| Every newly accepted G4 form has an equivalent EBNF production | SATISFIED (§1, rows 1–2) |
| Existing accepted forms remain represented | SATISFIED (§1, rows 3–6; full-diff confirms no removals) |
| Optional timeout placement is equivalent | SATISFIED (`(timeoutClause)?` / `(TimeoutClause)?`, trailing, both) |
| Duration syntax is equivalent | SATISFIED (fused `DURATION_LITERAL` / `DurationLiteral`, ms/s/m/h) |
| Timeout modes are equivalent | SATISFIED (exactly continue/partial/freeze in both) |
| No additional unintended language form is introduced | SATISFIED (only the two productions amended; negatives LST-27..LST-33 green) |
| No previously accepted form is removed | SATISFIED (all 240 syntax/ergonomics/IR tests green post-rebuild) |

## 4. Structural Equivalence Test Evidence (LST-18)

`tests/unit/test_lst_level_s_timeout.py::TestLst14to18RaisingAndEquivalence::test_lst_18_g4_ebnf_equivalence` asserts, against the authoritative sources:

- `Chord.g4` contains `scenaWaitQualifier` production with `(timeoutClause)?`.
- `Chord.g4` contains `scenaAggregateQualifier : GT AGGREGATE (timeoutClause)?`.
- `spec/chord.ebnf` contains `ScenaWaitQualifier` with `(TimeoutClause)?`.
- `spec/chord.ebnf` contains `ScenaAggregateQualifier` with `(TimeoutClause)?`.
- `TimeoutClause` production is Duration + TimeoutMode in both sources.
- `TimeoutMode` admits exactly `continue | partial | freeze` (no other alternates such as `reasoning`).
- Parallel-qualifier timeout carriage is present in both (Level-I preservation).

**Status: PASSING (part of the 33/33 green LST family).**

## 5. Gate Determination

**Gate LST-1: SATISFIED.** G4 and EBNF were reconciled before parser regeneration; no regeneration began until equivalence was verified.
