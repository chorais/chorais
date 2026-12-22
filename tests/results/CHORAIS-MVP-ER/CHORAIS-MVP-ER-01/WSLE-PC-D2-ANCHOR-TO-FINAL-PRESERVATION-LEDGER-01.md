# WSLE-PC-D2 — Anchor-to-Final Preservation and Certified-Surface Ledger (P-01 / PC-D2)

**Scope:** every changed protected/product path in `46c7172a…` → `ebbde6d9` (HEAD), each attributed to its authorising milestone and Authority acceptance.

## 1. Product-source ledger (25 changed paths, 100% attributed)

| Path | Change | Authoring commit | Milestone | Accepting instrument | Intentional? |
|---|---|---|---|---|---|
| `spec/chord.ebnf` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance (`450836fa`) | Yes |
| `scripts/generate_chord_g4_from_spec.py` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chord/grammar/Chord.g4` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chord/parser/generated/*` (9 artifacts incl. parser/lexer/visitor trio, interp/tokens, ast_model_v2) | M | `b9b27bf3` | LE-M1 (sole regeneration) | LE-M1 acceptance | Yes |
| `chord/parser/ast.py` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chord/ir/builder.py` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chord/ir/validator.py` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chord/ir/types.py` | M | `b9b27bf3` (last) + `82bf7e3f` | LE-M1/LE-M2 | respective acceptances | Yes |
| `chord/emitter/common.py` | M | `b9b27bf3` | LE-M1 | LE-M1 acceptance | Yes |
| `chorais/runtime/expression_evaluator.py` | M | `b9b27bf3` (last) | LE-M1 | LE-M1 acceptance | Yes |
| `chorais/runtime/stage_executor.py` | M | `b9b27bf3` (last) | LE-M1 | LE-M1 acceptance | Yes |
| `chorais/runtime/accepted_output_journal.py` | M | `82bf7e3f` | LE-M2 | LE-M2 acceptance (`450836fa` chain) | Yes |
| `chorais/scena/ast.py` | M | `82bf7e3f` | LE-M2 | LE-M2 acceptance | Yes |
| `chord/ir/effective_builder.py` | M | `98595d68` (last) | LE-M3 | LE-M3 acceptance (`5cfd7f6e`) | Yes |
| `chord/conformance/dispositions.py` | M | `98595d68` | LE-M3 | LE-M3 acceptance | Yes |
| `chorais/scena/validation/passes/stage_validation.py` | M | `6ca145a5` | LE-M4 | LE-M4 acceptance (`3b0873f3` chain) | Yes |
| `spec/grammar-guards-reserved-words.pin` | M | LE-M1..M4 (progressive) | LE-M1..M4 | see §2 below | Yes — attributed evolution |

**Zero unattributed product changes. Zero non-LE product changes. No second evaluator, resolver or scheduler introduced.**

## 2. Reserved-words pin evolution (special reconciliation)

The pin file changed across the anchor→final window. This is **not drift**: the LE-M2 `define`, LE-M3 `for`/`each`/`in` and LE-M4 `error` keyword authorships progressively extended the G3 reserved-word guard, each documented in the pin-guarding test:

- `tests/unit/test_ws6d_d2l1_grammar.py:452` (`test_g3_reserved_words_pin_digest`) asserts:
  - digest `7b54775cde5f7543090f2622d17af786feedaa8d574388a98bc57a8e1dec546a` — **matches live HEAD file SHA-256 (verified independently this commission)**
  - `pin["words"] == 118` — the standing "reserved-word pin 118"
  - comments record 117 → 118 progression and that no existing word was removed.

The anchor-state pin (pre-LE-M1, earlier digest `16fb7decb9b66915…`) was superseded through **accepted** milestone grammar reconciliations; the current pin value `7b54775c…`/118 is exactly the value the standing Authority instruments preserve. **No unauthorised pin change.**

## 3. Anchor → LE-M1..M4 → final comparison contract (pre-M1 §9)

| Dimension | Pre-M1 anchor | Pre-closure (verified) |
|---|---|---|
| Source HEAD | `46c7172a` recorded | `ebbde6d9` rever­ified |
| Grammar epoch | recorded | reconciled — `reconcile_grammar.py --check` **PASS, all guards green** |
| Parser artifacts | hashed | regeneration verified — trio pins `8602cb31`/`ab94d675`/`f1bf628f` match exactly |
| XM8 manifest | LOCKED | LOCKED, digest verified, 405 members (PC-D3) |
| XM8 drift | 19 attributed (at anchor) | all attributed — standing ledger incl. DS18 stale-constant qualification; zero unexplained |
| M7 pins | preserved | pin values unchanged; two attributed carried failures reproduce (PC-D3) |
| WS-7 contracts | accepted | regression-verified via unchanged unit population + corpus (PC-D4/PC-D5) |
| FCQR | recorded | R-31 linked-not-closed, R-32 registered — as standing, zero mutation |
| Standing pauses | 13 binding | posture as standing; zero mutation |

No XM8 re-freeze is implied or performed. No re-pin performed.

**PC-D2 disposition: GREEN.**
