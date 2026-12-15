# D3: G4-First Grammar Amendment Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Concern: RC-WS4-6 (Level-S timeout authoring)
Executor: Zed
Date: 2026-12-14
Gates: LST-1 (G4/EBNF equivalence precondition), Commission §5

---

## 1. Authoritative G4 Source — Interpretation (carried from D1)

The Authority mandates "G4-first". Investigation during the D1/D2 phase established that `chord/grammar/Chord.g4` is a **generated artefact** whose authoritative source is the inline `grammar_text` block in `scripts/generate_chord_g4_from_spec.py` ("Runtime Wins" directive, per `scripts/reconcile_grammar.py`). Hand-editing `Chord.g4` directly would be discarded by the next reconcile/regeneration cycle.

"G4-first" is therefore implemented as:

1. Amend the inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py` (the authoritative G4 source) — **first**.
2. Align `spec/chord.ebnf` to the amended G4 — **second**.
3. Run the canonical rebuild (`scripts/rebuild_chord_parser.sh`), which reconciles and emits the amended `Chord.g4` with an updated `spec_sha256` provenance header.

This preserves the mandated ordering and its intent (G4 is the semantic authority; EBNF is aligned to the accepted G4; the artefact G4 file is emitted from the authoritative source). This interpretation was flagged for Authority awareness and does **not** constitute a rebuild-script modification (ST-01 not triggered — script digest unchanged, see D5 §1).

## 2. Permitted Scope (Commission §5.1) — Compliance

The Authority authorised a narrowly scoped amendment to the Level-S join qualifiers:

| G4 production | Permitted change | Implemented |
|---|---|---|
| `scenaWaitQualifier` | Optional existing `timeoutClause` | YES |
| `scenaAggregateQualifier` | Optional existing `timeoutClause` | YES |
| `timeoutClause` | Reused verbatim — no new timeout vocabulary | YES (untouched) |
| `timeoutMode` | Reused verbatim — continue/partial/freeze only | YES (untouched) |
| All other productions | Unchanged | YES (verified by full-diff inspection, §4) |

## 3. The Amendment (authoritative form)

### 3.1 Inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py`

Post-amendment productions (committed `4d27f641`):

```antlr
scenaWaitQualifier
    : GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?
    ;

scenaAggregateQualifier
    : GT AGGREGATE (timeoutClause)?
    ;
```

With an attribution comment marking the RC-WS4-6 provenance and the reuse of the existing Level-I `timeoutClause` (no new tokens).

### 3.2 Emitted `chord/grammar/Chord.g4` (verbatim diff, `a3ca5fc0` → `4d27f641`)

```diff
+// RC-WS4-6: Level-S timeout authoring — the existing Level-I timeoutClause is
+// now optional on wait and aggregate qualifiers, exposing the already-realised
+// Level-S coordinator timeout configuration through Chord. No new tokens.
 scenaWaitQualifier
-    : GT WAIT IDENTIFIER (COMMA IDENTIFIER)*
+    : GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?
     ;

 scenaAggregateQualifier
-    : GT AGGREGATE
+    : GT AGGREGATE (timeoutClause)?
     ;
```

Provenance header chain:

| Header value | Meaning |
|---|---|
| `spec_sha256: c7645798…` (pre) | EBNF before alignment |
| `spec_sha256: ef4d6566…` (post) | EBNF after alignment — the emitted G4 records the aligned EBNF digest |

### 3.3 Digest chain (SHA-256)

| File | Pre (baseline `a3ca5fc0`) | Post (commit `4d27f641` / current) |
|---|---|---|
| `scripts/generate_chord_g4_from_spec.py` | `c9cda8422025…` | `fdd08541eebc…` (amendment authored here — first change point) |
| `spec/chord.ebnf` | `c7645798655e…` | `ef4d6566e27d…` (aligned second) |
| `chord/grammar/Chord.g4` (emitted) | `e61c737d7d55…` | `caf62473f027…` (emitted by rebuild) |

## 4. Preservation Verification (Commission §5.2)

Full-diff inspection of `Chord.g4` (`a3ca5fc0` → `4d27f641`) confirms the **only** changed productions are the two listed in §3.2 plus the provenance header. Specifically preserved:

| Requirement | Status |
|---|---|
| Existing wait-target syntax (`GT WAIT IDENTIFIER (COMMA IDENTIFIER)*`) | PRESERVED — prefix intact, timeout strictly optional suffix |
| Existing aggregate syntax (`GT AGGREGATE`) | PRESERVED — timeout strictly optional suffix |
| Existing parallel timeout syntax (`scenaParallelQualifier : GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?`) | PRESERVED — untouched |
| Existing strategy syntax | PRESERVED — untouched |
| Existing stage qualifier behaviour | PRESERVED — untouched |
| Existing error behaviour for malformed declarations | PRESERVED — verified empirically by LST-27..LST-33 negatives (all `ChordParseError`) |

## 5. Negative Scope (Commission §5.3) — Compliance

| Excluded item | Status |
|---|---|
| `> deterministic` + `> parallel` composition | NOT implemented (RC-WS4-1 deferred) |
| Lowercase `all` changes | NOT implemented (AI-1 disposition stands) |
| Parenthesised `QUORUM(2)` | NOT implemented (D-4 stands; remains a parse error — LST-33) |
| Level-I NAMED redesign | NOT implemented (AI-3 stands) |
| Barrier semantics changes | NOT implemented |
| New scheduling strategies | NOT implemented |

## 6. No General Multi-Qualifier Composition (Commission §5.2 prohibition)

The amendment adds **no** production permitting two qualifiers on one stage; a wait qualifier with an appended strategy qualifier remains a parse failure (LST negative family, empirically green).

## 7. Gate Determination

| Gate | Requirement | Status |
|---|---|---|
| §5.1 | Amendment limited to `scenaWaitQualifier` / `scenaAggregateQualifier`, reusing existing timeout vocabulary | **SATISFIED** |
| §5.2 | All existing forms preserved | **SATISFIED** (§4) |
| §5.3 | Negative scope respected | **SATISFIED** (§5) |
| LST-1 | G4/EBNF equivalence verified before regeneration | **SATISFIED** (see D4) |

**G4 amendment: COMPLETE AND WITHIN COMMISSION SCOPE.**
