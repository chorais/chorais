# WS6-C Milestone M1 Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§8)
Date: 2026-12-17 · Executor: Zed · Model: FM-M7 Fugue-Fast
Repository HEAD: `6217047b1753cb224bf1e887cace9e41903f4dbe` (no commits made)

## 1. Scope completed

- **Authorised changes:** authored stage-member alias suffix `(AS IDENTIFIER)?` on `scenaInvocationStmt`; `InvocationAST.alias` and `InvocationIR.alias` additive carriage; builder propagation; stage-scoped alias validation (duplicate + alias/canonical collision, fail closed). No other grammar production touched. Chorus assembly restrictions unchanged. Uses-block aliases remain lookup sugar.
- **Files modified:** `scripts/generate_chord_g4_from_spec.py` (inline `grammar_text`, authoritative source), `spec/chord.ebnf`, `chord/grammar/Chord.g4` (regenerated), `chord/parser/generated/ast_model_v2.{py,json}` (regenerated), `chord/parser/generated/ChordParser.py` (regenerated), `chord/parser/ast.py`, `chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/validator.py`, plus new `tests/chord/syntax/test_ws6c_member_alias_language.py` and interim digest-pin moves in the four WS3 corpus tests (see ledger M1-12..15).
- **Certified-surface compliance:** all modifications confined to the §4.1 Group A schedule. Rebuild executed via the mandated `scripts/rebuild_chord_parser.sh` — reconcile guards G1–G7 PASS (1 informational warning, pre-existing); full chord-sanity 174/174 PASS. `ChordLexer.py` unchanged (`cfc9c0c6` — `AS` token already existed). Excluded surfaces verified byte-identical post-M1: consensus engine (`e0ce4ec9`, unwired), `parallel_coordinator.py` (`59cb23b7`), `persona_executor.py` (`ad752a54`), `assembly_lowering.py` (`26187b5d`), `chorais/scena/ast.py` (`3363393a`), `effective_builder.py` (`30c55efe`), all runtime/EMR surfaces (see ledger).

## 2. Acceptance

- **Gates passed:** all eight M1 checklist items.
  1. Existing Chord fixtures parse unchanged — chord-sanity 174/174; all `tests/fixtures/scena` fixtures validate with `alias is None` (subtested).
  2. Valid aliased member parses — `persona Reviewer(question: "q") as Rev`.
  3. Alias survives AST and IR — `to_dict()` carries `alias`; `InvocationIR.alias` populated.
  4. Duplicate alias rejected — `scena.stage.duplicate_alias` → `ScenaIRValidationError`.
  5. Alias/canonical collision rejected — `scena.stage.alias_canonical_collision`.
  6. Multiple instances with distinct aliases accepted (`RevOne`/`RevTwo` on same canonical persona); self-alias permitted (documented design decision); cross-stage alias reuse accepted.
  7. Chorus assembly restrictions unchanged — chorus invalid fixture still raises `ChorusIRValidationError`; uses-block alias remains dependency-row sugar, does not leak into member rows (tested).
  8. No unrelated grammar changes — reconcile G1–G7 keyword-surface equality PASS.
- **Targeted tests:** `tests/chord tests/scena + scena validator/integration`: **1218 passed, 38 subtests** (baseline 1205/28 + 13 new / 10 new). M1 suite: **13 passed, 10 subtests**.
- **Negative paths:** duplicate alias, alias/canonical collision, unknown-alias failure (M3 scope), tool-row alias carried inert (validated, no member semantics).
- **Compatibility:** unaliased rows produce no `alias` key in AST `to_dict()` (tested) and `alias is None` in IR; existing unaliased identity untouched.
- **Mandated full unit run (§4.1):** first run 10794 passed with 4 interim pinned-digest failures (WS3 corpus parser pins `dbaaa60f…` → regenerated `720f1177…`); pins moved with authorising-instrument citations (WS3-D baseline-move precedent); remediation targeted run 42 passed; second complete run **10798 passed, 12 skipped, 351 subtests — GREEN**. Full chord-sanity 174/174 PASS.

## 3. Preservation

- **XM8 authorised drift:** 15 ledger entries (M1-1..M1-15) in `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` — all within §4.1 Group A permissions; digests recorded pre- and post-change.
- **Unexplained drift:** none.
- **Frozen contracts:** manifest `7d4c4093…` / 399 members — ZERO manifest drift; no re-freeze performed (§16; deferred to implementation completion). Runtime, EMR, Registry, consensus surfaces byte-identical.

## 4. Concerns

- **New concerns:** none blocking. One implementation note: regenerated `ScenaInvocationStmtContext.IDENTIFIER()` now returns a list (two-token rule); visitor uses indexed access `IDENTIFIER(0/1)` — internal to `ast.py`, no public contract change.
- **Existing concerns affected:** none. Validator self-alias-permitted semantics recorded as the documented design decision from WS6C-SCOPED-DESIGN-EVIDENCE-01 (§7, N-A4 interpretation: self-alias is unambiguous).
- **Deviations:** none from commission scope. M2-12..15 interim test-pin moves are ledger-recorded drift, consistent with the WS3-D authorised precedent.
- **Authority decisions required:** none at this checkpoint.

## 5. Recommendation

- **Status: GREEN**
- **Ready for next milestone: YES** — M2 (Effective IR PPRST) awaits explicit Authority CONTINUE.
- **Requested Authority action: CONTINUE**

Evidence paths:
- Tests: `tests/chord/syntax/test_ws6c_member_alias_language.py`
- Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` (§M1)
- Rebuild evidence: reconcile G1–G7 PASS, chord-sanity 174/174 (stdout of `scripts/rebuild_chord_parser.sh`, 2026-12-17)
