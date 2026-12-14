# WS4-GRAMMAR-BLAST-RADIUS-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Authority request:** "provide an additional report that details the changes that must be implemented in the grammar, so I know what the chord blast radius is"
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-14
**Classification:** Informational Executor report — decision input for future Chord language commissions
**Status:** COMPLETE — **no implementation performed, no grammar/parser/AST/EffectiveIR change made, no authority conferred**

---

## 0. Positioning

WS-4 closed with **zero grammar, parser, Chord-AST and EffectiveIR modification** (closure disposition §6; determination D-4). This report is therefore **retrospective and prospective, not executed work**: it maps, per known language gap, exactly what a future authorised grammar change would touch — the blast radius — so the Authority can size any future language commission (RC-WS4-6 is PRIORITISED in FCQR Stream G; RC-WS4-1 is open) before issuing it.

Every gap below is grounded in executed parse evidence (`WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`) and in the D11/D12 matrices of this work dir. Nothing here is inferred parser behaviour.

---

## 1. The parser chain — what ANY grammar change touches

A change to Chord grammar is never a one-file change. The canonical chain, with its XM8/preservation status:

| # | Surface | File | Role | Preservation status |
|---|---|---|---|---|
| A | Canonical grammar | `chord/grammar/Chord.g4` | ANTLR 4 grammar — source of truth | Excluded/pinned surface; membership or digest change = separate Authority act |
| B | EBNF mirror | `spec/chord.ebnf` | Specification mirror; kept aligned with A (`scripts/analysis/compare_grammars.py`) | Must be updated in the same change |
| C | Generated parser | `chord/parser/generated/Chord{Lexer,Parser,Visitor}.py` (+ `.interp`/`.tokens`) | ANTLR-generated Python (`antlr4-python3-runtime==4.13.2`, `pyproject.toml:12`) | Checked in; must be regenerated in the same change |
| D | Hand-written AST | `chord/parser/ast.py` | Qualifier AST nodes (`ParallelQualifierAST:581`, `StrategyQualifierAST:601`, `BarrierQualifierAST:612`, `DeterministicQualifierAST:623`, `WaitQualifierAST:629`, `AggregateQualifierAST:640`) + visitor build (~L1431) | Authorable surface |
| E | EffectiveIR | `chord/ir/types.py` (`StageIR.timeout_ms/timeout_mode:781–782`, `parallel_strategy:788`), `chord/ir/builder.py` | IR carriage | `chord/ir/*` excluded surface — separate Authority |
| F | Materialisation gate (Locus B) | `chorais/scena/ast.py` | Admission/refusal (`scena.materialisation.*`) | **XM8-pinned F4** (`e18a93a4…`) — any edit = new digest-chain entry + authorised re-freeze |
| G | Runtime consumers | `chorais/runtime/parallel_coordinator.py` (outside manifest membership, closure disposition §7.2), `runtime_loop.py` (F3, `c8af6cd1…`), `stage_executor.py` (F2, `ad3d9aee…`) | Scheduling consumption | Pinned F2/F3 — edits = digest-chain entries |
| H | Editor grammar | `/Users/calum.shaw-mackay/dev/tree-sitter-chord/grammar.js` (separate repo) | Highlighting mirror; already mirrors `scena_parallel_qualifier` with optional `timeout_clause`/`scena_strategy_qualifier` (L378–405) and mirrors the reserved-keyword list (L32, L61–62) | Separate-repo sync obligation |
| I | Evidence & tests | `tests/unit/test_ws4_*`, conformance fixtures, golden/lockdown suites | Regression + traceability | Full WS-4 matrix (P4/W2/T3/STG) re-run required |

**Invariant of every grammar change:** A + B + C(regen) + H must move together or the mirrors diverge; D + E must carry whatever the grammar now parses; F must explicitly admit or loudly refuse it (EBC-1 — no silent disappearance); G must consume it or REJECTED-LOUD it; I must re-verify. Preservation acts on F4/F2/F3 surfaces follow the WS-4 freeze-ledger discipline, with the manifest itself modified only under a separately issued Authority act.

---

## 2. Per-gap blast radius

### G1 — Level-S timeout authoring (RC-WS4-6, OPEN, PRIORITISED)

**Gap:** `scenaParallelQualifier` carries an optional `timeoutClause` (`Chord.g4:472–475`), but `scenaWaitQualifier` (`:498–501`) and `scenaAggregateQualifier` (`:502–505`) do not. A Level-S join stage (`> wait X, Y` / `> aggregate`) cannot author a timeout in Chord. Runtime consumption is **already fully realised** — Level-S deadline behaviour was proven via payload injection (T3-14a/b/c; `resolve_join_deadlines` clamps to the host ceiling).

**Required changes (smallest of all gaps):**

| Surface | Change |
|---|---|
| A `Chord.g4:498–505` | `scenaWaitQualifier : GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?` and the same addition to `scenaAggregateQualifier` |
| B `spec/chord.ebnf` (~473–474 region) | Mirror the two productions |
| C generated parser | Regenerate |
| D `parser/ast.py` | `WaitQualifierAST` / `AggregateQualifierAST` gain `timeout_ms`/`timeout_mode` fields (mirroring `ParallelQualifierAST:582–583`); visitor build (~L1431 region) populates them |
| E `chord/ir/*` | `StageIR.timeout_ms/timeout_mode` already exist (types.py:781–782, currently commented "only for parallel stages") — builder must populate them from wait/aggregate qualifiers; likely **zero schema change**, carriage only |
| F `scena/ast.py` (pinned F4) | Locus B admission for the newly authorable form — new digest-chain entry, authorised re-freeze |
| G runtime | **ZERO change** — consumption already realised and regression-tested |
| H `grammar.js:394–405` | Mirror the two productions |

**Blast radius verdict:** small; runtime side already paid for. This is why RC-WS4-6 is the strongest language-evolution candidate — it closes an authorability gap whose runtime semantics are already proven.

### G2 — `> deterministic` combined with `> parallel` on one stage (RC-WS4-1)

**Gap:** `scenaStageQualifier` is a choice of disjoint alternatives (`Chord.g4:464–470`); one qualifier per stage, so a stage cannot be both parallel and deterministic-asserted.

**Required changes:**

| Surface | Change |
|---|---|
| A `Chord.g4:464–475` | Restructure the one-qualifier-per-stage invariant — e.g. `scenaParallelQualifier : GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)? (deterministicFlag)?` or a combined qualifier alternative. **This is the riskiest grammar edit**: the alternative-list shape is a grammar invariant that fixtures, tooling and mirrors assume |
| B, C, H | Mirror + regenerate |
| D | `ParallelQualifierAST` gains a deterministic flag, or a combined AST node is introduced |
| E | `StageIR.deterministic` already exists — builder mapping only |
| F | Locus B admission (pinned F4) |
| G runtime | Deterministic aggregation is realised at join level (D5); scena-level determinism **enforcement** was DEFERRED (D11 row) — runtime enforcement validation required, not just admission |
| I | Fixture/grammar-invariant regression sweep wider than G1 |

**Blast radius verdict:** medium; grammar-shape change with invariant risk plus a runtime-enforcement question.

### G3 — Lowercase `strategy all` (AI-1 posture)

**Gap:** `ALL : 'all'` is a reserved lexer token (`Chord.g4:1150`) because it is consumed by the G.4 with-block production `scenaWithBody : WITH (IDENTIFIER | ALL) scenaWithBody` (`Chord.g4:527`). Lowercase `all` therefore cannot follow `strategy`; uppercase `ALL` parses as an ordinary identifier. Runtime normalises strategy case-insensitively, so the adopted authoring convention is simply `strategy ALL`.

**If the Authority ever requires the lowercase surface form:**

| Surface | Change |
|---|---|
| A `Chord.g4:486–489` | `scenaStrategyQualifier : STRATEGY (IDENTIFIER \| ALL)` — a two-token production addition; **the reserved token itself must NOT be removed** (it is load-bearing at :527) |
| B, C, H | Mirror + regenerate (note tree-sitter's own reserved-keyword list, `grammar.js:61–62`) |
| D/E/F/G | Trivial — token text flows through existing `str` carriage; runtime already case-normalises |
| I | STG-01 flip for `strategy_all.chord` (already a permanent sample) |

**Blast radius verdict:** small. But the current zero-change posture (document uppercase-only convention, AI-1) has **zero** blast radius and remains the adopted determination.

### G4 — Parenthesised strategy arguments `QUORUM(2)`

**Gap:** `scenaStrategyQualifier : STRATEGY IDENTIFIER` has no argument production; `QUORUM(2)` fails at `'('` with `expected_tokens=['{','}']` (probe evidence). **The Authority adopted the `quorum_<n>` convention instead** (D-3; determination §4: parenthesised form NOT adopted).

**If ever authorised (WS4-PC-6 decision input required):** new grammar production for strategy arguments; AST strategy node changes from bare `str` to name+parameters; `StageIR.parallel_strategy: str` schema change or a new metadata field in `chord/ir/types.py` (excluded surface); runtime strategy-registry argument parsing; Locus B admission. This is the **largest** blast radius of the five (IR schema touched) and delivers nothing the `quorum_<n>` convention does not already provide (RUNTIME-REALISED, P4-06/P4-09).

**Blast radius verdict:** large and unnecessary. Executor recommends never pursuing while the convention stands.

### G5 — Level-I NAMED required-set authoring (AI-3: explicitly DEFERRED)

**Gap:** `strategy named` on a Level-I parallel stage refuses loudly (`runtime.join.named_required_set_unresolvable`); NAMED is realised at Level-S via `> wait` + join policy. If Level-I NAMED authoring is later required, the surface question is how a Level-I stage declares its required set — and because of the same one-qualifier-per-stage invariant as G2, it is **coupled to G2's grammar restructure**. AI-3 records this as explicitly deferred; blast radius cannot be smaller than G2's.

---

## 3. Summary matrix

| Gap | Concern | Grammar change size | IR schema change | Pinned-surface edits | Runtime work remaining | Blast radius |
|---|---|---|---|---|---|---|
| G1 Level-S timeout authoring | RC-WS4-6 (PRIORITISED) | 2 productions | None (carriage only) | F4 only | **Zero** — already realised (T3-14a/b/c) | **Small** |
| G2 deterministic+parallel | RC-WS4-1 | Grammar-invariant restructure | None (field exists) | F4 | Enforcement validation | Medium |
| G3 lowercase `strategy all` | AI-1 convention (no concern required) | 1 production | None | F4 | Zero (case-normalised) | Small (or **zero** under current adopted posture) |
| G4 `QUORUM(2)` parenthesised | Not adopted (D-3) | New argument production | **Yes** (`chord/ir/*` excluded) | F4 | Argument parsing | Large — unnecessary |
| G5 Level-I NAMED | AI-3 DEFERRED | Coupled to G2 | TBD | F4 | Required-set resolution | ≥ Medium |

**Cross-cutting cost common to all:** regenerate C; synchronise B and H in the same change; Locus B admission under pinned F4 with a new digest-chain entry and authorised re-freeze; full WS-4 conformance (P4/W2/T3/STG) plus the 10k unit suite re-run; D11/D12 traceability updates; manifest touched only under a separately issued preservation act.

---

## 4. Executor recommendations (decision input only)

1. **If a narrow language commission is issued, G1 (RC-WS4-6) is the candidate with the smallest blast radius and the highest user value** — two production additions, no IR schema change, and a runtime that already consumes the semantics. This matches the Authority's strategic recommendation recorded at corrective review.
2. G3 is cheap but unnecessary while the `strategy ALL` convention stands (AI-1).
3. G2 carries genuine grammar-invariant risk and should be commissioned only with that risk acknowledged.
4. G4 should not be pursued while `quorum_<n>` is the adopted convention.
5. RC-WS4-4 (entry-point parity) is orthogonal to all of the above — grammar work does not advance or gate it.

---

## 5. Recording

- No file outside this work dir was modified by this report. Grammar, parser, AST, EffectiveIR, pinned surfaces and manifest untouched.
- This report is a decision input for future language commissions (FCQR Stream G consumers: RC-WS4-6, RC-WS4-1). It confers no implementation authority (governance §8 prohibition: future-concern records are not authorisations).
- Chain: `WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md` (Addendum 3 cross-reference), `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md`, `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`, `WS4-RESIDUAL-CONCERNS-REGISTER-01.md`, `AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01` §6.1.

*Executor recommends; Authority determines.*
