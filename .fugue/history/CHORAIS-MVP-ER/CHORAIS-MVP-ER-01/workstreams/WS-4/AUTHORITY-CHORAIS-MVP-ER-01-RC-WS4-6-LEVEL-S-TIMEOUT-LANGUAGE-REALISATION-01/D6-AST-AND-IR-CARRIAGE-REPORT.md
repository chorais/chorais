# D6: AST and EffectiveIR Carriage Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Scope: Commission §8 (minimum-change carriage)
Commit: `1a3376f2` — "implement(RC-WS4-6): Level-S timeout carriage (AST fields, StageIR extraction, round-trip raising)"

---

## 1. Carriage Principle

The Level-S runtime coordinator already consumes `StageIR.timeout_ms` / `StageIR.timeout_mode` (WS-4 realisation, R4-accepted). RC-WS4-6's gap was purely **language carriage**: Chord could not author a timeout on `> wait` / `> aggregate`. The carriage therefore:

- adds timeout fields to the two qualifier AST nodes,
- extracts them into the **existing** `StageIR` timeout fields (no new EffectiveIR schema — §8.2),
- re-emits them on round-trip raising so the authored form survives the full chain,
- and leaves the runtime untouched.

## 2. Change Inventory (all changes, commit `1a3376f2`)

Four files changed (+263/−8, including a 157-line smoke script):

| File | Change | Commission authority |
|---|---|---|
| `chord/parser/ast.py` | Timeout fields + shared extraction helper + two visitor wirings | §8.1 (AST extension) |
| `chord/ir/builder.py` | `_extract_level_s_timeout` + fallback population of existing `StageIR` fields | §8.2/§8.3 (IR carriage) |
| `chord/ir/raising.py` | Wait/aggregate raise emits `timeout <dur> <mode>` | §8.1 (round-trip fidelity) |
| `smoke_carriage.py` (work-dir artefact) | 27-check carriage smoke harness | Evidence support |

**Not changed:** `chorais/scena/ast.py` (digest `e18a93a4…` — identical to baseline, F4/F4b untouched), `chord/ir/effective_builder.py` (digest unchanged), `chorais/runtime/*` (parallel_coordinator `59cb23b7…` unchanged — outside any re-freeze per WS-4 closure §7.2), grammar artefacts (closed in commit `4d27f641`), System Probe, lockdown manifest.

## 3. AST Carriage (Commission §8.1)

`chord/parser/ast.py`:

- `WaitQualifierAST`: new `timeout_ms: int | None`, `timeout_mode: str | None` (default `None` — all existing constructors compatible; §8.1 compatibility rule satisfied).
- `AggregateQualifierAST`: same two fields.
- `to_dict()` on both: fields emitted **only when authored** — timeout-free forms produce byte-identical dicts to the pre-change shape (LST-17).
- New `_timeout_fields_from_clause(timeout_ctx)`: shared helper mirroring the parallel-qualifier extraction contract; returns `(None, None)` when no clause; normalises fused `DURATION_LITERAL` via the existing `_duration_literal_to_ms`; maps mode keywords `continue`/`partial`/`freeze`.
- `visitScenaWaitQualifier` / `visitScenaAggregateQualifier`: consume `ctx.timeoutClause()` through the helper.
- `visitScenaParallelQualifier`: **untouched** (ST-10 — Level-I timeout semantics preserved; verified by LST-09/LST-26 and the untouched diff).

## 4. EffectiveIR Carriage (Commission §8.2/§8.3)

`chord/ir/builder.py`:

- New `_extract_level_s_timeout(stage_data)`: validates `qualifier.type ∈ {wait, aggregate}`, `timeout_ms` as int > 0, and mode membership; returns `(None, None)` on any violation (malformed carriage never silently admitted).
- In stage construction: the Level-S extraction runs **only when the parallel extraction yielded no timeout** (`if timeout_ms is None:`) — the Level-I pathway remains authoritative for parallel stages, and the Level-S pathway never competes with it.
- Population target: the **existing** `StageIR.timeout_ms` / `StageIR.timeout_mode` fields. No new EffectiveIR schema, no new field, no builder-schema change (ST-05 not triggered).

Materialisation: `chorais/scena/ast.py` required **no modification** — the existing IR→Scena materialisation already carries `StageIR` timeout fields into the Level-S stage configuration (WS-4-established contract). The commission's §8.4 permission was available but unnecessary; the "no carriage without consumer" rule is satisfied because the consumer pre-exists and was accepted at R4 in WS-4.

## 5. Round-Trip Raising Fidelity (LST-14/LST-15)

`chord/ir/raising.py`: the wait and aggregate raise branches now append `timeout {_format_duration_ms(ms)} {mode}` when both fields are present, producing e.g. `> wait A, B timeout 500ms partial`. Round-trip evidence: raised source re-parses and re-raises equivalently (LST-14/LST-15, green).

## 6. Carriage Evidence

| Evidence | Result |
|---|---|
| `smoke_carriage.py` — 27 checks across parse → AST → StageIR → materialisation → raising → negatives | **ALL PASS** |
| LST-11..LST-18 structural chain (authoring forms through parse→AST→StageIR→materialisation→raising→equivalence) | GREEN (33/33 family) |
| LST-19..LST-25 authored-path runtime (real `chord_to_scena` materialisation → `ExecutablePlanBuilder` → coordinator: partial expiry, freeze expiry, continue expiry, host clamp, determinism) | GREEN |
| LST-27..LST-33 negative language | GREEN — all malformed/unauthorised forms fail loudly |
| Canonical Chord child execution (real probe wheel, `run_chord_source`, loop-locus join evidence) | GREEN |

## 7. Scope and Stop-Condition Compliance

| Control | Status |
|---|---|
| §8.1 constructor compatibility | SATISFIED (optional fields, defaults `None`) |
| §8.2 no new EffectiveIR schema | SATISFIED (existing `StageIR` fields only) |
| §8.3 changes confined to Level-S wait/aggregate pathways | SATISFIED (fallback guard; parallel pathway untouched) |
| §8.4 no carriage without consumer | SATISFIED (consumer pre-existing and R4-accepted; no `chorais/scena/ast.py` change needed) |
| ST-05 (new EffectiveIR schema required) | NOT TRIGGERED |
| ST-10 (Level-I timeout semantics changed) | NOT TRIGGERED (`visitScenaParallelQualifier` untouched; LST-09/LST-26 green) |
| ST-11 (silent carriage without consumption) | NOT TRIGGERED (runtime consumption demonstrated at LST-19..LST-25) |

**Carriage: COMPLETE WITHIN COMMISSION SCOPE.**
