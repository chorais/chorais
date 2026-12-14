# RC-WS4-6 XM8 Re-freeze Execution Record

Record ID: RC-WS4-6-XM8-REFREEZE-EXECUTION-RECORD-01
Authorising instrument: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01 (§7 — narrow five-surface re-freeze)
Executed by: Zed
Date: 2026-12-14
Pre-freeze manifest digest: `924b3c3f5c65d108c623950183cf2034d9ad3ca141dd12e7ad68d3dfa347224c`
Post-freeze manifest digest: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`

---

## 1. Preconditions Verification (Disposition §7.1)

| Precondition | Result |
|---|---|
| Every current on-disk digest matches D11 | VERIFIED — all five matched exactly before execution |
| Every original digest matches the accepted baseline | VERIFIED — all five manifest entries held exactly D11's original values |
| Five modifications attributable to RC-WS4-6 | VERIFIED — commits `4d27f641`, `1a3376f2`, `c2d8aa14` |
| No additional drift included | VERIFIED — see §2 (exactly 10 diff lines) |
| Conformance and regression green pre-execution | VERIFIED — D10 matrix + 33/33 LST |
| Manifest membership unchanged | VERIFIED — 397 entries before and after |

## 2. Re-pinned Entries (original → resulting)

| Surface | Original | Resulting |
|---|---|---|
| `chord/parser/ast.py` | `3a77b2f6df4f…` | `d466f393ad5f…` |
| `chord/ir/builder.py` | `a1c2cbcbabac…` | `0a0dc79b8de3…` |
| `chord/parser/generated/ChordParser.py` | `a56b79ae3c89…` | `6345a1020332…` |
| `chord/parser/generated/ChordVisitor.py` | `c6aad822a88f…` | `87f3a29ef08d…` |
| `chord/parser/generated/ChordLexer.py` | `90c6a0114d78…` | `cfc9c0c6e87c…` |

(Full 64-hex digests in D11 §1.1 and in the manifest diff below.)

## 3. Exact Manifest Diff

The on-disk diff of `tests/fixtures/mvp/lockdown_manifest.json` is exactly ten lines — five removals and five additions, each a single `files` entry. No other byte of the manifest changed:

```diff
-    "chord/ir/builder.py": "a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879",
+    "chord/ir/builder.py": "0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25",
-    "chord/parser/ast.py": "3a77b2f6df4fc3a2f9da63b5e6b090509fb613934b54ae6bfcf6eec34de1707a",
-    "chord/parser/generated/ChordLexer.py": "90c6a0114d781f248241c6948d0e0e621c75a35ad1833adffad26dc350ce6279",
-    "chord/parser/generated/ChordParser.py": "a56b79ae3c89f31c791ce815b818e7b35cc84d1d06b4468218b76eb574fe47a0",
-    "chord/parser/generated/ChordVisitor.py": "c6aad822a88ffe30082ca5be560b236e50de1f4f489d119c6209e8d4e90a2993",
+    "chord/parser/ast.py": "d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768",
+    "chord/parser/generated/ChordLexer.py": "cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25",
+    "chord/parser/generated/ChordParser.py": "6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825",
+    "chord/parser/generated/ChordVisitor.py": "87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7",
```

Execution note: the edit was performed as a line-targeted raw-text replacement of the five entry lines (not JSON re-serialisation) after an initial re-serialisation attempt was rejected because it would have altered unrelated note-field bytes (unicode escapes). The historical ledger citations inside the manifest that quote the old `ast.py` digest (superseded-by-citation records) were deliberately left untouched.

## 4. Manifest Membership

**397 entries before; 397 after. No entry added, removed or renamed.** `chorais/runtime/parallel_coordinator.py` remains outside membership per WS-4 closure §7.2. Version X.M.8, status locked, `locked_surfaces` and epochs unchanged.

## 5. Post-execution Verification

| Check | Result |
|---|---|
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | **3 passed, 403 subtests passed — fully green** |
| Regression matrix (syntax, ergonomics, scena IR ×2, effective IR ×3, chorus IR, WS-4 ×6, G5 timeout, round-trip ×2, LST ×33) | **360 passed, 21 subtests passed, 0 failures** |
| Manifest JSON validity + membership | Verified programmatically post-edit |

## 6. Deviations

None. The only intermediate event was the rejected re-serialisation approach described in §3, which was reverted (manifest restored byte-for-byte to `924b3c3f…`) and replaced with the surgical line-targeted edit. No unexplained drift remains.

## 7. Preservation Effect

XM8 preservation condition of the RC-WS4-6 implementation acceptance is **SATISFIED**. Per the disposition §8, RC-WS4-6 is now eligible for closure upon the Authority's determination; this record is preservation evidence, not a closure act.
