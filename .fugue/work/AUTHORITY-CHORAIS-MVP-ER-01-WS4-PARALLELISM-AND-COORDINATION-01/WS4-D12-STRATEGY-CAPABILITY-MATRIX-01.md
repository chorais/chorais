# WS4-D12-STRATEGY-CAPABILITY-MATRIX-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§9)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Evidence basis:** `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json` (actual parser-chain execution, 8 samples, `strategy_parse_probe.py`); sample sources in `strategy-samples/` (§11 permanent record)
**Status:** COMPLETE (investigation matrix; recommends; no parser/grammar/AST/EffectiveIR change made)

---

## 1. Method (Determination §5: no inference)

Every row below is grounded in **actual parser behaviour**, executed 2026-12-13 via `strategy_parse_probe.py` against the frozen chain: `parse_chord_text` → AST → `IRBuilder.build_file_ir` → `EffectiveIRBuilder.build_scena_effective_ir` → `ScenaAST.from_effective_ir` (the Locus B materialisation gate). Sample sources are minimal complete Chord files in `strategy-samples/` and form the permanent §11 evidence record.

## 2. D12 Matrix

| Strategy | Example Chord Source | Parses | AST | EffectiveIR | Runtime Consumer Exists | Runtime Realisable | Grammar Change Required |
|---|---|---|---|---|---|---|---|
| **ALL** (uppercase) | `stage J > parallel strategy ALL { tool ProbeGreet }` | **PASS** | **PASS** (`qualifier.strategy = "ALL"`) | **PASS** (`StageIR.parallel_strategy = "ALL"`, `str`) | ✗ — Locus B loud refusal (`scena.materialisation.unsupported_scheduling_qualifier`, names `parallel, parallel-actions, parallel-strategy`) | **YES** — runtime-only: implement strategy registry + coordinator join behaviour; admit at Locus B | **NO** |
| **ALL** (lowercase) | `stage J > parallel strategy all { … }` | **FAIL** — `mismatched input near 'all' expected '>', IDENTIFIER` (lowercase `all` lexes as the reserved `ALL` token, `Chord.g4:1150`) | n/a | n/a | ✗ | Only via uppercase form | Only if lowercase surface form is required — **not required if uppercase accepted** (see §4 asymmetry note) |
| **FIRST** | `stage L > parallel strategy first { … }` | **PASS** | **PASS** (`"first"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only | **NO** |
| **ANY** | `stage A > parallel strategy any { … }` | **PASS** | **PASS** (`"any"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only | **NO** |
| **NAMED** | `stage N > parallel strategy named { … }` | **PASS** | **PASS** (`"named"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only (D3 must define how named participants are declared — complement to `> wait`, see §5) | **NO** |
| **QUORUM** (bare) | `stage Q > parallel strategy quorum { … }` | **PASS** | **PASS** (`"quorum"`) | **PASS** | ✗ — Locus B refusal | **YES**, but bare form carries no N value | **NO** |
| **QUORUM(2)** (parenthesised) | `stage Q > parallel strategy QUORUM(2) { … }` | **FAIL** — `mismatched input '(' expected '{', '}'` | n/a — never parses | n/a | ✗ | Not via this surface form | **YES — only for this surface form** (grammar has no strategy-argument production; §4 of this matrix) |
| **QUORUM(2)** (encoded) | `stage Q > parallel strategy quorum_2 { … }` | **PASS** | **PASS** (`"quorum_2"`) | **PASS** (`parallel_strategy = "quorum_2"`, `str`) | ✗ — Locus B refusal | **YES** — runtime metadata carries the value: `StageIR.parallel_strategy: str \| None` (`types.py:788`); runtime parses the convention | **NO** |

**Additional strategies discovered:** the grammar surface is an **open identifier namespace** — `STRATEGY IDENTIFIER` accepts any identifier (`Chord.g4:486–489`). No strategy vocabulary is enforced anywhere in the chain. Consequence for D3: the runtime coordinator **must fail loudly on unrecognised strategy names** (fail-closed posture) or unknown strategies would be silently accepted-then-ignored — the exact anti-pattern EBC-1 prohibits.

## 3. Determination §5 QUORUM(2) answers (evidence-based)

| §5 question | Answer | Evidence |
|---|---|---|
| Parenthesised strategy arguments authorable today? | **NO** | `strategy_quorum_paren.chord` → `ChordParseError: mismatched input '(' expected '{', '}' at line 18:46` |
| Such forms parse successfully? | **NO** | Same |
| Survive AST construction? | **N/A** — never parses | Same |
| Survive EffectiveIR? | **N/A** — never parses | Same |
| Strategy name alone encodes the semantics? | **YES** | `strategy quorum_2` parses, survives AST (`"quorum_2"`) and EffectiveIR (`parallel_strategy = "quorum_2"`, type `str`) |
| Runtime metadata can carry the quorum value? | **YES** | `StageIR.parallel_strategy: str \| None` (`chorais/chord/ir/types.py:788`); the convention-encoded identifier carries the value through the existing chain with zero schema change |
| Is a parser change genuinely required? | **NO** for the strategy-name-encoded form. **YES only if** the Authority requires the literal `QUORUM(2)` surface form — the grammar (`STRATEGY IDENTIFIER`, `Chord.g4:486–489`; `chord.ebnf:473–474`) has no argument production, so parenthesised arguments cannot be authored without a grammar change. Per WS4-PC-6, that would require a dedicated Authority decision input with the alternatives below recorded | Probe results |

## 4. Findings and honest caveats

1. **The determination's strategy-first hypothesis is CONFIRMED for the realisation core.** ALL (uppercase), FIRST, ANY, NAMED, and QUORUM-as-encoded-identifier all parse and survive to EffectiveIR today. Runtime-only realisation (strategy registry + coordinator join semantics + Locus B admission) is sufficient — **zero parser, grammar, AST, or EffectiveIR changes** for the preferred outcome (Determination §14).
2. **Reserved-word asymmetry (unanticipated).** Lowercase `all` is a reserved lexer token (`ALL : 'all'`, `Chord.g4:1150`) and **cannot** follow `strategy`, while uppercase `ALL` is a plain identifier and parses. The authoring convention for the ALL strategy is therefore `strategy ALL` (or a case-insensitive runtime normalisation decision in D3). This is an authoring-surface asymmetry, not a functional gap; no grammar change is recommended for WS-4. Flagged for Authority visibility.
3. **Open-vocabulary risk.** Because any identifier is accepted as a strategy name, the runtime design (D3) MUST define a closed, loud strategy vocabulary: recognised names (all/first/any/named/quorum-encoded) get semantics; unrecognised names fail loudly at materialisation or dispatch. Otherwise unknown strategies silently degrade to default behaviour — prohibited.
4. **No argument carriage exists.** There is no surface form for strategy parameters (`QUORUM(2)` fails decisively). The two viable representational options for parameterised strategies, both already demonstrated: (a) **convention-encoded identifier** (`quorum_2`) — zero grammar change, value carried in `parallel_strategy` string; (b) **numeric suffix parsing convention** at runtime over the same field. Option (c) — grammar extension for parenthesised arguments — is available only via a separate WS4-PC-6 Authority decision input and is **not recommended** given (a) suffices.
5. **Materialisation gate posture unchanged.** All passing samples currently fail loudly at Locus B naming `parallel, parallel-actions, parallel-strategy` — the recorded WS-1 REJECTED-LOUD posture. Realisation order (Determination §7): implement runtime consumption FIRST, then (and only in the same authorised change) convert the specific qualifier refusals to admissions.

## 5. NAMED strategy and `> wait` relationship (D3 input)

Two authored mechanisms overlap for NAMED join semantics:

- `> wait ResearcherA, ResearcherB, ResearcherC` — stage-level dependency edges (`DependencyEdgeIR`, ORD-13; fixture `wait_join.chord`): *which* participants the join waits on.
- `> parallel strategy named` — completion policy over the fan-out participants: *how* completion is decided.

D3 shall define their compositional contract (e.g. `> wait` names the participants; the coordinator's join policy governs completion). Both forms are already language-expressible; no grammar change is implicated.

## 6. STG-01..STG-07 status (Determination §10 family)

| Test | ALL(upper) | ALL(lower) | FIRST | ANY | NAMED | QUORUM bare | QUORUM(2) paren | QUORUM(2) encoded |
|---|---|---|---|---|---|---|---|---|
| STG-01 Parse | PASS | **FAIL** | PASS | PASS | PASS | PASS | **FAIL** | PASS |
| STG-02 AST | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS |
| STG-03 EffectiveIR | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS |
| STG-04 Materialisation | REJECTED-LOUD (current, expected) | n/a | REJECTED-LOUD | REJECTED-LOUD | REJECTED-LOUD | REJECTED-LOUD | n/a | REJECTED-LOUD |
| STG-05 Runtime consumption | pending realisation | — | pending | pending | pending | pending | — | pending |
| STG-06 Replay | pending | — | pending | pending | pending | pending | — | pending |
| STG-07 User evidence | pending | — | pending | pending | pending | pending | — | pending |

No strategy may be classified REALISED until STG-01..STG-07 all pass (Determination §10). Current classification for every strategy row: **CONTRACT-REALISED (parse → EffectiveIR complete), RUNTIME-UNREALISED (materialisation refuses loudly, no runtime consumer)**.

---

## Addendum (2026-12-13, post-implementation): STG-01..07 execution results

The original §6 table is preserved above; statuses below are dated updates, not rewrites. Admission was realised by L-ADMIT + EBC-1B (`chorais/scena/ast.py`, ledger §3-F4/F4b); runtime consumption by the strategy registry (`chorais/runtime/parallel_coordinator.py`) with Level-I dispatch (`stage_executor.py`, F2) and Level-S join-locus flush (`runtime_loop.py`, F3). Evidence: `tests/unit/test_ws4_probe_conformance.py` (D7), plus the WS-4 unit families.

| Test | ALL(upper) | ALL(lower) | FIRST | ANY | NAMED | QUORUM bare | QUORUM(2) paren | QUORUM(2) encoded | timeout continue |
|---|---|---|---|---|---|---|---|---|---|
| STG-01 Parse | PASS | **FAIL (gap)** | PASS | PASS | PASS | PASS | **FAIL (gap)** | PASS | PASS |
| STG-02 AST | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS | PASS |
| STG-03 EffectiveIR | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS | PASS |
| STG-04 Materialisation | **PASS** (was REJECTED-LOUD — L-ADMIT admission) | n/a | **PASS** | **PASS** | **PASS** | PASS carriage; loud at runtime admission (no n carrier, `scena.materialisation.malformed_parallel_strategy`) | n/a | **PASS** | **PASS** |
| STG-05 Runtime consumption | **PASS** (P4-03, P4-08) | n/a | **PASS** (executor `test_first_strategy_wins_on_fast_success`; coordinator `test_join_first_completes_on_first_terminal_and_abandons_rest`) | **PASS** (P4-04) | **Level-S PASS** (P4-05); Level-I loud refusal (`runtime.join.named_required_set_unresolvable`, P4-05) | n/a | n/a | **PASS** (P4-06, P4-09 loud guard) | **PASS** (P4-07) |
| STG-06 Replay | **PASS** (P4-10) | n/a | PASS (coordinator pure-decision tests) | **PASS** (P4-10 class) | PASS (P4-05 flush decision evidence) | n/a | n/a | **PASS** (P4-10 class) | **PASS** (P4-07 drain records) |
| STG-07 User evidence | **PASS** (P4-03/P4-12 merged outputs) | n/a | PASS (executor merged-output test) | **PASS** (P4-12 outputs) | **PASS** (P4-05 join-locus evidence) | n/a | n/a | **PASS** (P4-06 participant rows) | **PASS** (P4-07) |

**Classification update:** ALL (uppercase, and the absent-strategy default), FIRST, ANY, NAMED (Level-S), QUORUM (encoded `quorum_<n>`), and timeout-continue are **RUNTIME-REALISED** for STG-01..07. ALL lowercase and parenthesised `QUORUM(2)` remain recorded parse gaps (loud, no grammar change made — AI-1 / D3 §3.2). Level-I NAMED is DEFERRED-EXPLICIT. Case normalisation at runtime is total over the identifier space (coordinator parametrised test incl. `"ALL"`, `"Named"`, `" quorum_3 "`).

**Determination §14 preferred outcome achieved:** zero parser, grammar, AST and EffectiveIR changes; runtime-only realisation; existing four probe operations sufficed (Outcome A, WS4-L).

## 7. Recommendations to D2/D3

1. Adopt strategy-based realisation per Determination §3: a runtime strategy registry interpreting `StageIR.parallel_strategy` over a common parallel fan-out/fan-in coordinator.
2. Strategy vocabulary (proposed, D3 to formalise): `ALL`, `FIRST`, `ANY`, `NAMED`, `QUORUM<n>` (convention-encoded, e.g. `quorum_2`); case handling decision required for `ALL` vs `all` (recommend: runtime normalises case-insensitively OR documents uppercase-only convention — Authority to confirm preference).
3. Unknown strategy names → loud failure (fail-closed), naming the authored strategy and the stage.
4. No grammar, parser, AST, or EffectiveIR change is requested. The parenthesised-argument form is recorded as available-via-WS4-PC-6 only if the Authority later requires it.

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01. All parse results are actual executed behaviour (probe + samples preserved in this work dir). No parser, grammar, AST or EffectiveIR modification made. XM8-pinned surfaces untouched.*

---

## Addendum (2026-12-13): corrective-phase validation — strategy rows re-verified (Addenda WS4-B/C/D)

All §2 matrix rows re-validated after the corrective phase (RC-WS4-2 wait-semantics correction, RC-WS4-3 partial/freeze timeout consumption, coordinator drain-evidence fix). No row above is rewritten.

- **Zero grammar/parser/AST/EffectiveIR change occurred** during the corrective phase — the §2 "Grammar Change Required" column remains accurate; the parenthesised `QUORUM(2)` form remains rejected (Determination §3 adopted the `quorum_<n>` convention; AI-recorded).
- **Strategy-family regression:** T3-16 (no-regression) green; the complete strategy surface (ALL/first/any/named/quorum_<n>) exercised across the combined 130-test WS-4 run and the 10,136-test full unit suite with zero failures.
- **STG family extension:** STG-05 (runtime consumption) and STG-06/07 (replay + user-visible evidence) are now evidenced for the strategy vocabulary through the coordinator decision tests and the T3 child-process canonical-chain evidence (T3-15, `test_ws4_timeout_modes_t3.py`), complementing the STG-01..04 carriage tests recorded at acceptance.
- **New grammar-gap finding (Level-S):** the Level-S timeout authoring gap recorded in D11 Addendum 3 also bounds this matrix — strategies on Level-S join stages cannot be combined with an authored `TimeoutClause` in Chord. This is a language surface limitation only; runtime consumption of strategy+timeout is fully realised (T3-14a/b/c). Routed to the language-evolution destination (RC-WS4-1 lineage); no WS4-PC-6 request made.

*Corrective addendum under parent commission Addenda WS4-B/C/D. Executor recommends; Authority determines.*
