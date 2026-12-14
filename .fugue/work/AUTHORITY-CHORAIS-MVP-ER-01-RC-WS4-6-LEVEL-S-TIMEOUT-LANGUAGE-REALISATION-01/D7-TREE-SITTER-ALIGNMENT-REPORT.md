# D7: Tree-Sitter Alignment Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Scope: Commission §10

---

## 1. Repository and Baseline

| Item | Value |
|---|---|
| Repository | `/Users/calum.shaw-mackay/dev/tree-sitter-chord` (separate repo, as mandated) |
| Branch at baseline | `main` @ `1ac2930` (== `origin/main`) |
| Working tree at baseline | Clean |
| `grammar.js` SHA-256 (baseline) | `e674d8a2965c…` |
| `src/parser.c` SHA-256 (baseline) | `d7c3cace6552…` |
| `src/grammar.json` SHA-256 (baseline) | `57fc1bd4edd7…` |
| `src/node-types.json` SHA-256 (baseline) | `8cf13f52c099…` |
| Build process used | `tree-sitter generate` + `tree-sitter test` (tree-sitter CLI 0.27.2; the repo's authoritative process) |

## 2. Amendment (mirrors the accepted G4 change)

`grammar.js`, minimal edit — the existing `timeout_clause` production reused; no new tokens:

```js
// RC-WS4-6: Level-S timeout authoring — the existing timeout_clause is now
// optional on wait and aggregate qualifiers, mirroring the amended Chord.g4.
scena_wait_qualifier: $ => seq(
  '>', 'wait', $.identifier, repeat(seq(',', $.identifier)),
  optional($.timeout_clause),
),

scena_aggregate_qualifier: $ => seq(
  '>', 'aggregate',
  optional($.timeout_clause),
),
```

## 3. Changed-File Attribution

| File | Change | Attribution |
|---|---|---|
| `grammar.js` | The two-production amendment above | Direct edit (authored) |
| `src/grammar.json` | Regenerated from grammar.js | `tree-sitter generate` |
| `src/node-types.json` | Regenerated (wait/aggregate nodes now carry optional `timeout_clause` child) | `tree-sitter generate` |
| `src/parser.c` | Regenerated parser tables | `tree-sitter generate` |
| `test/corpus/scena.txt` | New corpus test: "Scena: Level-S timeout authoring on wait and aggregate qualifiers" | Direct edit (authored) |

No unrelated files changed. Post-change digests: `grammar.js 2bf4db63…`, `src/parser.c e9a29e8c…`, `src/grammar.json 42da981b…`, `src/node-types.json 3e967df1…`, `test/corpus/scena.txt 7e6d6bce…`.

Commit: `0f5cd6a` (local, NOT pushed).

## 4. Accepted-Form Evidence

`tree-sitter parse` on an authored fixture (multi-target wait with timeout, aggregate with timeout, timeout-free wait) produces **zero ERROR nodes** with exactly the mirrored structure:

- `scena_wait_qualifier` → identifiers + `(timeout_clause (duration) (timeout_mode))`
- `scena_aggregate_qualifier` → `(timeout_clause (duration) (timeout_mode))`
- timeout-free `scena_wait_qualifier` → unchanged shape (no timeout clause)

These trees are pinned by the new corpus test.

## 5. Rejected-Form Evidence

| Form | Result |
|---|---|
| `> wait alpha timeout 1s yolo` (invalid mode) | 2 ERROR nodes — parse fails loudly |
| `> wait alpha strategy quorum(2)` (parenthesised QUORUM) | 3 ERROR nodes — parse fails loudly |

## 6. Regression

| Suite | Result |
|---|---|
| Full corpus (`tree-sitter test`) — pre-amendment | 7/7 passed (no drift from the amendment alone) |
| Full corpus (`tree-sitter test`) — post-amendment, post-corpus-addition | **8/8 passed, 0 failed** (one test run was 7/8 during expected-tree authoring; the final state is 8/8) |

## 7. Compatibility Contract (Commission §10)

| Requirement | Status |
|---|---|
| Equivalent accepted forms | SATISFIED (§4; corpus-pinned) |
| Equivalent rejected forms where applicable | SATISFIED (§5) |
| Tree-sitter parse success | SATISFIED (§4) |
| No unrelated grammar drift | SATISFIED (7/7 pre-existing corpus tests green; changed-file set fully attributed) |
| Existing Chord/tree-sitter compatibility contract preserved | SATISFIED (production vocabulary unchanged; only optional-child cardinality relaxed on two nodes) |
| Separate repository baseline and change attribution | SATISFIED (§1, §3) |
| Existing authoritative build process followed | SATISFIED (`tree-sitter generate` / `tree-sitter test`) |

## 8. Gate Contribution

**Gate G3 (Contract Equivalence): tree-sitter leg SATISFIED.** G4, EBNF and tree-sitter now express the same accepted Level-S timeout language.
