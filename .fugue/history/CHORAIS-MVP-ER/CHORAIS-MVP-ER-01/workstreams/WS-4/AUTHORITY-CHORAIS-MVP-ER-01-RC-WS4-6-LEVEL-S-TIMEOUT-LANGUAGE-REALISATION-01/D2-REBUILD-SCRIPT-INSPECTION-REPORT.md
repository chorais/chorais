# D2: Rebuild Script Inspection Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Gate: Commission §4 (rebuild script verification — required before execution)

Subject: `scripts/rebuild_chord_parser.sh` (SHA-256 `6af3ca9d829eee28c4a16b5a0ff7ae34c624ad64b6a16b030cc7b9dbc55c3448`, 111 lines)

---

## 1. Script Structure

Five ordered phases, `set -euo pipefail` (any failure aborts the rebuild):

| Phase | Action | Detail |
|---|---|---|
| 0 | Rollback backup | Copies current `Chord.g4`, `spec/chord.ebnf`, generator scripts, and the **entire `chord/parser` tree** (pruning `__pycache__`) into `.generated-backup/<date>/<time>/` |
| 1 | Reconcile (HARD GATE) | `python3 scripts/reconcile_grammar.py --check` — inline `grammar_text` vs `spec/chord.ebnf`. **Drift aborts the rebuild before any file is regenerated.** |
| 2 | Regenerate | Deletes `chord/parser/generated/Chord*.py/.tokens/.interp`, then runs `generate_chord_g4_from_spec.py` (emits `Chord.g4`) and `generate_ast_model_from_spec.py` (emits `ast_model_v2.{json,py}`) |
| 3 | ANTLR | `antlr -Dlanguage=Python3 -visitor -no-listener -o chord/parser/generated chord/grammar/Chord.g4`; then verifies no parser artefacts exist outside `chord/parser/generated` (hard check) |
| 4 | Sanity | `scripts/chord-sanity tests --summary` — round-trip gate over `tests/` |

## 2. Required Inspection Findings (Commission §4.1)

### 2.1 Inputs consumed
- `spec/chord.ebnf` — the EBNF spec.
- Inline `grammar_text` inside `scripts/generate_chord_g4_from_spec.py` — **this is the authoritative G4 source** (the "Runtime Wins" directive: the inline grammar is the source of truth, reconciled against the EBNF by the hard gate; the on-disk `Chord.g4` is a generated artefact stamped with the spec hash).
- ANTLR binary on PATH (`antlr` or `antlr4`, overridable via `ANTLR_BIN`).
- `tests/` corpus (sanity round-trip).

### 2.2 Files overwritten / deleted
| File | Action |
|---|---|
| `chord/grammar/Chord.g4` | Overwritten (generated from inline grammar_text) |
| `chord/parser/generated/Chord*.py`, `.tokens`, `.interp` | **Deleted then regenerated** by ANTLR (incl. `ChordParser.py`, `ChordLexer.py`, `ChordVisitor.py`) |
| `chord/parser/generated/ast_model_v2.json` / `ast_model_v2.py` | Overwritten (generated from EBNF) |

### 2.3 Files NOT touched by the script
- `chord/parser/ast.py` — verified: no write path reaches it. **100% hand-maintained; regeneration cannot overwrite it.**
- `chord/ir/builder.py`, `chord/ir/effective_builder.py` — untouched.
- `chorais/scena/ast.py`, `chorais/runtime/*` — untouched.
- The XM8 lockdown manifest — untouched (separate Authority re-freeze act mandatory).

### 2.4 Backup behaviour
- Always-on (unconditional phase 0), before any regeneration.
- Location: `.generated-backup/<date>/<time>/` with layout `{chord/grammar, spec, scripts, chord/parser}`.
- **Includes `chord/parser/ast.py`** (whole-tree snapshot) — a stronger backup than the Authority's minimum assumption. Still treated as secondary; the independent baseline copy (D1 §5) is the primary preservation mechanism.
- Excludes `__pycache__`.

### 2.5 Cleanup behaviour
- Phase 2 pre-deletes only `chord/parser/generated/Chord*` artefacts (not `ast_model_v2.*` — those are overwritten in place).
- Phase 3 sweeps stray `Chord*.py/.tokens/.interp` out of `chord/grammar` and `chord/parser` roots and hard-fails if any parser artefact exists outside `chord/parser/generated`.

### 2.6 Environment dependencies
- `python3` (system), the `antlr`/`antlr4` CLI, and the `scripts/chord-sanity` tool. No venv activation is performed by the script; the generator scripts run under the system `python3`.

### 2.7 Does the script modify `ast.py` or preserve manually maintained code?
- It does not modify `ast.py` at all; the full `chord/parser` snapshot in the backup preserves the pre-rebuild state of every manually maintained file as a secondary safety net.

### 2.8 Idempotence
- Deterministic for fixed inputs: same spec + same generator → same G4 (spec-hash stamped) → same AST model → same ANTLR output, modulo the ANTLR-generated timestamp-free output. Phase 2's delete-then-regenerate and phase 3's leftover checks make repeated runs converge to identical output. A second-run no-diff demonstration will be recorded during execution (Gate LST-2 §7.3) since the amended grammar is a new input.

## 3. Authority Assessment (Commission §4.2)

| Requirement | Finding |
|---|---|
| Use the existing canonical rebuild script | **Compliant** — mandated mechanism is fit for purpose |
| Do not replace with ad hoc generation | Compliant — no ad hoc generation will be used |
| Do not manually regenerate selected files | Compliant |
| Do not silently modify the rebuild script | Compliant — script digest `6af3ca9d…` recorded pre-execution; any change triggers ST-01 |
| Do not delete previous AST customisations | Compliant — script cannot reach `ast.py` |
| Successful exit ≠ correctness | Acknowledged — exit is necessary but not sufficient; Gates LST-1/LST-2/LST-AST-2..4 provide the sufficiency evidence |

## 4. G4-First Interpretation (recorded for the Authority)

Because the on-disk `Chord.g4` is generated from the inline `grammar_text` in `generate_chord_g4_from_spec.py`, the mandated "G4 first, EBNF second" order is implemented as:

1. **G4-first:** author the `(timeoutClause)?` amendment in the inline `grammar_text` of `scripts/generate_chord_g4_from_spec.py` — this is the canonical G4 authoring point (the emitted G4 then matches by construction).
2. **EBNF-second:** align `spec/chord.ebnf` to the same accepted forms.
3. Run `bash scripts/rebuild_chord_parser.sh` once: the reconcile hard gate proves G4/EBNF equivalence (guards G1–G7), then the amended G4 is emitted, the AST model regenerated, ANTLR bindings rebuilt, and the sanity round-trip executed.

This does **not** constitute modifying the rebuild script (ST-01 not triggered): the script itself is unchanged; only its input (the generator's grammar_text) changes, which is the intended authoring surface. This interpretation is flagged to the Authority in the completion report (D13) for confirmation.

## 5. Script-Modification Determination

**No script modification required. The script is fit for purpose. ST-01 not triggered.**

Backup sufficiency: the script's phase-0 backup includes the full `chord/parser` tree (including `ast.py`), satisfying §4.3's comparison requirement — but per Commission §3.3 the independent baseline copy remains the mandatory primary preservation mechanism (already established in D1 §5).

## 6. Execution Readiness

| Check | Status |
|---|---|
| Script inspected | Yes |
| Inputs/outputs/overwrites documented | Yes |
| Backup verified stronger than assumed | Yes |
| Independent baseline in place | Yes (D1 §5) |
| ANTLR available | To verify at execution time (`command -v antlr antlr4`) |
| Idempotence demonstration planned | Yes (Gate LST-2) |

**D2 COMPLETE. The canonical rebuild script is authorised for execution after Gate LST-1 (G4/EBNF equivalence) is satisfied.**
