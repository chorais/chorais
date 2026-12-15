# D13: Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14

---

## 1. Executive Summary

The commission is **COMPLETE within scope**. Chord can now author timeouts on `> wait` and `> aggregate`; the authored semantics survive the full chain and are consumed by the pre-existing WS-4 Level-S coordinator with zero runtime modification. All 33 LST conformance tests pass; all regression suites are green; the XM8 lockdown is red only on the five authorised drift surfaces, correctly reporting them pending the separate re-freeze act.

**Zero grammar-surface semantics changed beyond the two authorised productions. Zero runtime changes. Zero System Probe changes. Zero EffectiveIR schema changes. Zero manifest changes.**

## 2. Stop-Condition Review (Commission §15)

| ID | Condition | Triggered? |
|---|---|---|
| ST-01 | Rebuild script modification | NO (digest unchanged `6af3ca9d…`) |
| ST-02 | Accepted AST behaviour lost | NO (D5 §3) |
| ST-03 | Generated changes exceed amendment | NO (D5 §2.1 — all attributed) |
| ST-04 | G4/EBNF irreconcilable | NO (D4) |
| ST-05 | New EffectiveIR schema required | NO (existing StageIR fields) |
| ST-06 | Runtime changes outside Level-S timeout pathway | NO (no runtime changes at all) |
| ST-07 | Unrelated tree-sitter changes | NO (D7 §3) |
| ST-08 | Pinned surface unmodifiable under freeze authority | NO (changes were authorised; re-freeze requested, not executed) |
| ST-09 | Parser/AST regressions unresolvable | NO (D10) |
| ST-10 | Level-I timeout semantics changed | NO |
| ST-11 | Silent carriage without consumption | NO (D8) |
| ST-12 | Standing pause conflict | NO (thirteen pauses in force; none lifted) |

## 3. Interpretation Flag (for Authority awareness)

**G4-first ordering.** `chord/grammar/Chord.g4` is a generated artefact; its authoritative source is the inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py` (established in D1/D2, "Runtime Wins" directive). The mandated "G4 first, EBNF second" ordering was implemented as: amend `grammar_text` → align EBNF → canonical rebuild emits the amended G4. This honours the ordering's intent (G4 is the semantic authority) without modifying the rebuild script. If the Authority prefers `Chord.g4` to be treated as hand-editable first in future language commissions, the generation pipeline ownership should be clarified in a separate determination.

## 4. Commit Chain (local, NOT pushed)

| Commit | Content |
|---|---|
| `a3ca5fc0` | Pre-language rollback point (previously authorised) |
| `4d27f641` | Grammar phase: authoritative G4 amendment, EBNF alignment, canonical rebuild, D1+D2 |
| `1a3376f2` | Carriage phase: AST fields, StageIR extraction, raising round-trip |
| *(this commit)* | LST conformance family + deliverables D3–D13 |

Tree-sitter-chord (separate repo): `0f5cd6a` (local, NOT pushed).

## 5. Recommended Authority Actions (in order)

1. **Accept** the RC-WS4-6 implementation evidence (D1–D12).
2. **Issue** the narrow XM8 re-freeze act per D11 §3 (five digest entries; no membership change).
3. **Verify** fully green lockdown after re-freeze.
4. **Determine** RC-WS4-6 closure and update the FCQR Stream G record accordingly.
5. Consider, separately, whether RC-WS4-4's future R5 parity assessment should explicitly include the newly authorable Level-S timeout forms (recommended yes — they are now part of the authorable concurrency surface).

## 6. Negative Confirmation

- WS-4 remains CLOSED and unchanged (no WS-4 frozen surface touched).
- WS-5 remains NOT opened.
- No standing pause lifted; no concern reassigned; no manifest modified; no closure self-certified.

**Recommendation: RC-WS4-6 — RESOLVED, CLOSURE RECOMMENDED, subject to the separate XM8 re-freeze act and Authority acceptance.**
