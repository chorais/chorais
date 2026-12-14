# D8: Chord-to-Runtime Timeout Traceability Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Requirement: Commission §16 D8 / §17 Gate G7 — full source-to-runtime traceability for every accepted form

---

## 1. The Chain (WS-4 traceability discipline, applied to RC-WS4-6)

```
Chord Source → Parse → AST → EffectiveIR (StageIR) → Materialisation → Runtime Consumer → Runtime Behaviour → Replay Evidence → User-Visible Evidence
```

Every accepted Level-S timeout form is traced below. Test IDs reference `tests/unit/test_lst_level_s_timeout.py` (LST family, 33/33 green).

## 2. Traceability Matrix

| Chain stage | `> wait A, B timeout 500ms partial` | `> aggregate timeout 1s freeze` | `> wait A timeout 1s continue` | Evidence |
|---|---|---|---|---|
| **Chord source** | Authored fixture (LST family `_mode_fixture` templates) | Authored fixture | Authored fixture | Test fixtures in LST family |
| **Parse** | `ChordParser.scenaWaitQualifier` accepts optional `timeoutClause` | `ChordParser.scenaAggregateQualifier` accepts optional `timeoutClause` | Same as wait column | LST-03/04/05/06/07/08 parse assertions |
| **AST** | `WaitQualifierAST(stages, timeout_ms=500, timeout_mode="partial")` via shared `_timeout_fields_from_clause` | `AggregateQualifierAST(timeout_ms=1000, timeout_mode="freeze")` | `WaitQualifierAST(..., "continue")` | LST-01..LST-10 chain class; LST-11 |
| **EffectiveIR (StageIR)** | Existing `StageIR.timeout_ms=500, timeout_mode="partial"` populated by `_extract_level_s_timeout` (fallback-only guard) | Existing `StageIR` fields, freeze mode | Existing fields, continue mode | LST-12/LST-13; D6 §4 |
| **Materialisation** | IR→Scena raising re-emits `timeout 500ms partial` (existing `chorais/scena/ast.py` materialisation already carries StageIR timeout into Level-S stage config — no change needed) | Re-emits `timeout 1s freeze` | Re-emits `timeout 1s continue` | LST-14/15/16 (raising round-trip; re-parse equivalent) |
| **Runtime consumer** | Existing WS-4 `parallel_coordinator` + `runtime_loop` Level-S scope; no runtime change | Same coordinator | Same coordinator | LST-19..LST-23; `chorais/runtime/*` digests unchanged |
| **Runtime behaviour** | Deadline expiry → join terminates, `runtime.join.timeout_partial` warning, decision `{timeout_partial: True}`, empty merge, abandoned participant, drain `succeeded` | Deadline expiry → explicit error, `runtime.join.timeout_freeze`, decision fail/cause `timeout_freeze`; late participant cannot alter | Deadline expiry → `runtime.join.required_participant_failed` + `runtime.join.participant_timeout` recorded with `participant_deadline_s` | LST-19/20/21/22 (empirically pinned behaviours, authored-path harness) |
| **Host-limit precedence** | Authored timeout tightened by host ceiling (authored 500ms + host 50ms → effective scope 0.05s) | Same precedence rule | Same | LST-23 (host clamp test) |
| **Replay evidence** | Repeated execution produces identical semantic decision digest | Same | Same | LST-25 (determinism) |
| **User-visible evidence** | Canonical child execution through real probe wheel: join evidence visible at loop locus with timeout attribution | Same | Same | `TestLstCanonicalChild` (`run_chord_source`, `_loop_flushes`) |

## 3. Negative Traceability (loud refusal forms)

| Authored form | Trace fate | Evidence |
|---|---|---|
| `timeout abc` (invalid duration) | Parse failure — `ChordParseError` before any AST exists | LST-27 |
| `timeout 1s yolo` (invalid mode) | Parse failure | LST-28 |
| `timeout 1s` (mode omitted) | Parse failure — grammar requires mode | LST-29 |
| Unknown wait target | Existing loud failure preserved (RC-WS4-2 correction) | LST-30 → W2 family |
| Zero-deferral wait | Existing explicit `runtime.join.wait_without_participants` failure preserved | LST-31 → W2 family |
| Unsupported qualifier composition (wait + strategy) | Parse failure | LST-32 |
| `strategy quorum(2)` | Parse failure (D-4 stands) | LST-33 |

## 4. Coverage of the Three Timeout Modes (Commission §2 objective)

| Mode | Level-S authorable? | Runtime consumer | Chain complete? |
|---|---|---|---|
| `continue` | YES (new: `> wait`/`> aggregate`) | Pre-existing (R4, WS-4) | **COMPLETE** |
| `partial` | YES (new) | Pre-existing (R4, WS-4; RC-WS4-3 corrected) | **COMPLETE** |
| `freeze` | YES (new) | Pre-existing (R4, WS-4; RC-WS4-3 corrected) | **COMPLETE** |

Level-I `> parallel timeout ...` authoring and semantics: unchanged end-to-end (LST-09/LST-26 → T3-01/T3-13; `visitScenaParallelQualifier` untouched).

## 5. Gate Determination

**Gate G7 (Evidence): SATISFIED.** Every accepted timeout form has complete source-to-runtime traceability; every rejected form fails loudly at the earliest possible chain stage.
