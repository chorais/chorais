# D12: RC-WS4-6 Closure Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring — FCQR Stream G, PRIORITISED)
Executor: Zed
Date: 2026-12-14
Control: Commission §18 — the Executor SHALL NOT independently close RC-WS4-6. Recommendation only.

---

## 1. Concern Definition (as recorded)

RC-WS4-6: *Chord cannot author a timeout directly on `> wait` or `> aggregate`, although the Level-S runtime coordinator already consumes the corresponding timeout configuration (R4, WS-4-accepted).* A language-carriage gap between runtime capability and language expressiveness.

## 2. Acceptance Requirements vs Delivery

| Original acceptance requirement (FCQR Stream G record) | Delivered | Evidence |
|---|---|---|
| Level-S timeout authorable on `> wait` and `> aggregate` | YES — optional existing `timeoutClause` on both qualifiers | D3; LST-03..LST-08 |
| Full chain carriage: parse → AST → EffectiveIR → materialisation → runtime | YES — no chain stage drops the authored timeout | D8 matrix; LST-11..LST-16 |
| Runtime consumption of all three modes through the existing coordinator | YES — continue/partial/freeze behave per the accepted WS-4 D3 contract | LST-19..LST-21 |
| No new EffectiveIR schema | YES — existing `StageIR` fields only | D6 §4 |
| No runtime redesign / second scheduler | YES — runtime digests unchanged | D11 §1.4 |
| Grammar/parser changes bounded to the minimum | YES — two productions, no new tokens | D3 §2–4 |
| G4/EBNF/tree-sitter equivalence | YES | D4; D7 |
| Existing behaviour preserved (Level-I timeout, wait semantics, strategies) | YES | LST-09/26/30/31/32/33; D10 |
| Preservation evidence prepared | YES | D11 (re-freeze REQUEST, manifest untouched) |

## 3. Realisation Determination (recommendation)

The commissioned scope was **language carriage** exposing an already-R4-realised runtime capability. With authoring now demonstrated end-to-end (source → parse → AST → IR → materialisation → coordinator → behaviour → replay → user-visible evidence), the recommended classification is:

**R4 RUNTIME-REALISED (Level-S timeout, authorable surface) — with the same R5 reservation as the WS-4 concurrency substrate**: end-user parity through the accepted entry points remains governed by RC-WS4-4 and is not claimed here.

## 4. Closure Recommendation

**RC-WS4-6: RESOLVED, CLOSURE RECOMMENDED.**

Conditions the Authority may attach at its discretion:
- Separate XM8 re-freeze act (D11 §3) — preservation must complete before the closure is treated as effective, consistent with the WS-4 precedent.
- FCQR Stream G record update: mark resolved-by-commission with traceability to this package, per the "no silent absorption" rule — the record's disposition is an Authority act, not an Executor act.

## 5. Residual Items (explicitly out of scope, preserved)

| Item | Destination | Status |
|---|---|---|
| RC-WS4-1 deterministic+parallel authoring | Chorais language evolution | OPEN, DEFERRED (untouched) |
| RC-WS4-4 concurrency entry-point parity (now also covers Level-S timeout forms) | CHORAIS-MVP-ER R5 validation successor | OPEN |
| RC-WS4-5 concurrent replay goldens | Replay/conformance successor | OPEN |
| Lowercase `all` (AI-1), `QUORUM(2)` (D-4), Level-I NAMED (AI-3) | Existing dispositions | UNCHANGED |
| FCQR Stream G record update | Authority act on acceptance | PENDING |

No concern was reopened, reassigned or silently absorbed.

## 6. Gate Determinations (Commission §17)

| Gate | Status |
|---|---|
| G1 Language Fidelity | **SATISFIED** (D3/D4, LST positives) |
| G2 Parser Integrity | **SATISFIED** (D5 — canonical script, AST preserved) |
| G3 Contract Equivalence | **SATISFIED** (D4 + D7) |
| G4 Runtime Consumption | **SATISFIED** (LST-19..25, D8) |
| G5 Regression | **SATISFIED** (D10) |
| G6 Preservation | **SATISFIED** (D11 — request prepared; execution reserved to Authority) |
| G7 Evidence | **SATISFIED** (D8/D9) |
| G8 Future Concern | **SATISFIED** (this document; closure recommended, not executed) |
