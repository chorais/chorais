# RC-WS4-6-LANGUAGE-HANDOVER-REGISTER-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-GRAMMAR-BLAST-RADIUS-PRESERVATION-01 (deliverable D4)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-14
**Purpose:** Traceable handover from the preserved WS-4 grammar blast-radius evidence to the consuming language-realisation commission (AC-10).

---

## 1. Handover chain

| Stage | Instrument / artefact | Location | Status |
|---|---|---|---|
| Originating investigation | WS-4 (CLOSED) — D11/D12 matrices, strategy parse probe | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/` | COMPLETE (WS-4 closed by AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-CONFIRMATION-01) |
| Design input | `WS4-GRAMMAR-BLAST-RADIUS-REPORT-01.md` — SHA-256 `7faa693d64020c6da3ab134314834c7c53aba3b899f88554a3a8c64477619256` | Same directory | PRESERVED byte-for-byte (D1/D2) |
| Concern record | RC-WS4-6 — OPEN · PRIORITISED · FCQR Stream G | `.fugue/future/fcqr/INDEX.md` (row) + `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (by-reference source) | UNCHANGED |
| Consuming-activity record | Dated addendum, FCQR-CURRENT-STATE.md | `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` | RECORDED 2026-12-14 |
| Preservation commission | `AUTHORITY-CHORAIS-MVP-ER-01-WS4-GRAMMAR-BLAST-RADIUS-PRESERVATION-01` | Programme history (verbatim) | EXECUTED (this register + preservation record + completion assessment) |
| Consuming commission | `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01` | Programme history (verbatim) | ISSUED — implementation authority bounded, effective upon formal issue; Executor beginning pre-implementation baseline |
| Rollback point | Pre-language-work commit (commit, no push) — includes AST changes | Git history (HEAD `main`) | CREATED per the Authority's transmitted directive |

## 2. Commission-2 bounded scope (from the commission, for traceability)

- **G4-first amendment:** `scenaWaitQualifier` and `scenaAggregateQualifier` gain the existing `timeoutClause`; no new tokens; no multi-qualifier composition.
- **EBNF second:** `spec/chord.ebnf` aligned; equivalence matrix required (Gate LST-1 before regeneration).
- **Canonical rebuild:** `bash scripts/rebuild_chord_parser.sh` only, after mandatory script inspection; AST preservation gate LST-AST-1..4 mandatory.
- **Carriage:** minimum AST fields (`timeout_ms`/`timeout_mode` on wait/aggregate qualifiers); existing `StageIR` timeout fields reused; no EffectiveIR schema change; `chorais/scena/ast.py` only for Level-S carriage into the established runtime contract (pinned F4 — digest-chain entry; re-freeze is a separate Authority act).
- **Runtime:** zero redesign — the WS-4 coordinator (`resolve_join_deadlines`, partial/freeze/continue branches) remains authoritative.
- **Tree-sitter:** `grammar.js` aligned to the accepted syntax only, per that repository's own build process.
- **Exclusions/stop conditions:** per commission §14–§15; notably ST-01 (script needs modification → stop) and ST-02 (accepted AST behaviour lost → stop).
- **Closure:** Executor recommends only (`RC-WS4-6: RESOLVED, CLOSURE RECOMMENDED`); Authority determines acceptance, re-freeze and closure. WS-4 closure unchanged.

## 3. Rollback point (Authority directive receipt)

The Authority directed, with the two commissions: *"You are authorised and requested to commit BUT NOT PUSH the current state of the chorais repo including the ast changes, such that before you start the language changes you have a defined rollback point."*

Execution: all current working-tree state (WS-1 X710-era corrections, WS-4 runtime/AST changes, Fugue records, tests and golden updates) is committed to `main` prior to any Commission-2 language modification, and **not pushed**. The commit SHA is recorded in the Commission-2 baseline report (D1) and in `active-tranche.md`.

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-GRAMMAR-BLAST-RADIUS-PRESERVATION-01. This register confers no implementation authority beyond the bounded scope of the consuming commission.*
