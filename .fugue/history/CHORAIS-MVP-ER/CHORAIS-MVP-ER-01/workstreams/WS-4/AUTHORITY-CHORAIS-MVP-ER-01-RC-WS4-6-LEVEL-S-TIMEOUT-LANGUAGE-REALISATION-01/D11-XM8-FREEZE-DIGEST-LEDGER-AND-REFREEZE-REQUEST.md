# D11: XM8 Freeze-Digest Ledger and Re-freeze Request

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Control: Commission §13 — the Executor SHALL NOT modify the XM8 lockdown manifest; a separate Authority re-freeze act remains mandatory.

---

## 1. Affected Pinned Surfaces — Digest Chain

### 1.1 Surfaces whose digests changed (authorised)

| Surface | Original (baseline `a3ca5fc0`) | Final on-disk (current) | Authorising change | Associated tests |
|---|---|---|---|---|
| `chord/parser/ast.py` (PINNED) | `3a77b2f6df4fc3a2f9da63b5e6b090509fb613934b54ae6bfcf6eec34de1707a` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | Carriage commit `1a3376f2` (§8.1 AST fields + visitors) | LST family; syntax/ergonomics/IR suites |
| `chord/ir/builder.py` (PINNED) | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | Carriage commit `1a3376f2` (§8.2/§8.3 extraction) | IR suites; WS-4 conformance; LST |
| `chord/parser/generated/ChordParser.py` (PINNED) | `a56b79ae3c89f31c791ce815b818e7b35cc84d1d06b4468218b76eb574fe47a0` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | Grammar commit `4d27f641` (canonical rebuild) | Syntax suite; LST |
| `chord/parser/generated/ChordVisitor.py` (PINNED) | `c6aad822a88ffe30082ca5be560b236e50de1f4f489d119c6209e8d4e90a2993` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | Grammar commit `4d27f641` (canonical rebuild) | Syntax suite; LST |
| `chord/parser/generated/ChordLexer.py` (PINNED) | `90c6a0114d781f248241c6948d0e0e621c75a35ad1833adffad26dc350ce6279` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | Grammar commit `4d27f641` (canonical rebuild; **header-path variance only** — D5 §2.2, non-semantic) | Syntax suite (token behaviour unchanged) |

### 1.2 Surfaces assessed, unchanged (no re-freeze needed)

| Surface | Baseline digest | Current digest | Status |
|---|---|---|---|
| `chord/ir/effective_builder.py` (PINNED) | `54cf3c6999a05187…` | unchanged | **No drift** — no modification was necessary (§8.2 satisfied via existing StageIR fields) |
| `chorais/scena/ast.py` (PINNED, F4/F4b) | `e18a93a4a960f8be…` | unchanged | **No drift** — existing materialisation already carries StageIR timeout (§8.4 consumer pre-existing) |
| `chord/ir/raising.py` (not pinned) | `1643640b436df65e…` | `b5935e1a300afd41…` | Modified under commission authority; not a manifest surface |

### 1.3 Non-pinned language surfaces (locked-surfaces metadata, not manifest digests)

| Surface | Original | Final | Note |
|---|---|---|---|
| `chord/grammar/Chord.g4` | `e61c737d7d55…` | `caf62473f027…` | Governed via `locked_surfaces` metadata (grammar_version HITL-3-BATCH-M); version bump belongs to the Authority's re-freeze act |
| `spec/chord.ebnf` | `c7645798655e…` | `ef4d6566e27d…` | Same governance class |
| `chord/parser/generated/ast_model_v2.{py,json}` | `761c4c28…` / `89a925fd…` | `11a23069…` / `4f6e9987…` | Generated from aligned EBNF; not pinned |
| `scripts/generate_chord_g4_from_spec.py` | `c9cda842…` | `fdd08541…` | Authoritative G4 source amendment; not pinned |

### 1.4 Untouched runtime surfaces (WS-4 attribution intact)

`chorais/runtime/stage_executor.py` (F2), `chorais/runtime/runtime_loop.py` (F3/F3c), `chorais/runtime/parallel_coordinator.py` (`59cb23b7…` — outside any re-freeze per WS-4 closure §7.2): **all digests unchanged**. No WS-4 frozen surface was modified by this commission.

## 2. Current Lockdown State (evidence)

`tests/mvp/test_xm8_lockdown.py`: **5 failed, 3 passed, 398 subtests passed**. The 5 failures are exactly the drifted pinned surfaces in §1.1 — the manifest correctly reports the authorised drift. This red state is the **expected posture** pending the Authority's re-freeze act; no manifest modification was performed by the Executor.

## 3. Re-freeze REQUEST (for separate Authority act)

The Executor requests that the Authority issue a narrow re-freeze act covering **only**:

1. `chord/parser/ast.py` → `d466f393…`
2. `chord/ir/builder.py` → `0a0dc79b…`
3. `chord/parser/generated/ChordParser.py` → `6345a102…`
4. `chord/parser/generated/ChordVisitor.py` → `87f3a29e…`
5. `chord/parser/generated/ChordLexer.py` → `cfc9c0c6…`

Proposed manifest change: update the five digest entries only; **no membership change**; no `parallel_coordinator.py` addition (WS-4 closure §7.2 preserved); grammar/EBNF `locked_surfaces` metadata version bump may be considered in the same act at the Authority's discretion.

Supporting evidence: D3–D10 of this package; commit chain `a3ca5fc0` → `4d27f641` → `1a3376f2`; regression matrix in D10.

**No manifest modification is authorised by or has been performed under this commission.**
