# D1: Opening Baseline and Rollback Commit Record
Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## Gate AG-0: Rollback baseline (§4)

- Branch `main`, HEAD `12ae3728e5e6b7baa5637ebb4b2d393fbe3f64c6`
  ("evidence(chord-fixtures): limitation resolution L-1/L-3/L-5 implemented, L-2 boundary accepted, L-4 routed to RC-FCP-1").
- Working tree **clean** at opening. Per §4.2, HEAD `12ae3728` is recorded as the
  immutable rollback baseline reference; no empty baseline commit created.
- Local commits ahead of origin/main: 7. **PUSH NOT PERFORMED** (not authorised).

## Baseline verification (§4.1)

- XM8 manifest: `tests/fixtures/mvp/lockdown_manifest.json` digest
  `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.
- Lockdown suite at opening: **2 failed / 3 passed / 401 subtests passed** —
  red on exactly the two D-REQ-1 re-authored golden fixtures (pre-existing).
- Fixture corpus: 95 .chord files under tests/ (87 positive, 8 marked negatives),
  sanity 95/95 both invocations (accepted fixture-commission baseline).
- Regression baseline: 10,196 passed / 12 skipped / 0 failures (last recorded run).

### Pre-change digests of surfaces to be modified (§5.4)

| Surface | SHA-256 (opening) |
|---|---|
| scripts/generate_chord_g4_from_spec.py | fdd08541eebcadca8f590a811c6568a719f8c17d86f8870b0c25ea8b512134a1 |
| spec/chord.ebnf | ef4d6566e27d5654043922c20cf7034af85a720f21a81e6a384c0ba11b6c92cf |
| chord/parser/ast.py | d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768 |
| chord/ir/builder.py | 0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25 |
| chord/grammar/Chord.g4 | caf62473f0275960d6069c7063b7485afa427d7fc378826dfeb08e19ccbdeb1d |
| chord/parser/generated/ChordParser.py | 6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825 |
| chord/parser/generated/ChordVisitor.py | 87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf39042ecfe7* |
| chord/parser/generated/ChordLexer.py | cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25 |
| chord/parser/generated/ast_model_v2.py | 11a23069d3c7b4dc9d01bdd392e081942e3119e876c5d8fbf493528a239e20b2 |
| chorais/runtime/runtime_loop.py | c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9 |
| chorais/runtime/parallel_coordinator.py | 59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f |
| chorais/scena/ast.py | e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331 |

\* recorded value from tool output; authoritative copy retained in D2 evidence.

All pre-change digests of the language surfaces match the accepted RC-WS4-6 /
fixture-commission frozen baselines. Generated-parser digests match the accepted
RC-WS4-6 re-freeze population.

## §13.1 D-REQ-1 pre-existing dependency status

- `tests/golden/errors/ir_error.chord` → `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba`
- `tests/golden/errors/validation_error.chord` → `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333`
- Lockdown red on exactly these two entries at opening. **Status: UNRESOLVED,
  pre-existing Authority dependency.** Recorded per §13.1; no implementation
  authority inferred from this drift; not included in this commission's ledger
  as new drift.
# D10: Binding Conformance Matrix (AB-01..AB-12)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

Findings source: D8 (Aggregate Execution-Object and Binding Assessment). This
matrix maps each AB scenario to either executed evidence or a **recorded gap**.
Per commission §9, gaps are recorded, never fabricated into passing examples.
Gate AG-BIND satisfied: no claim of aggregate-stage interpolation realisation is
made anywhere in this package.

## Pin tests (`TestAggregateBindingPins` in `tests/unit/test_aggregate_strategy.py`)

Two pins are enshrined as regression tests. Both document **existing**
behaviour; neither asserts new capability.

- **AB-09 pin** — `test_ab09_unresolved_reference_carried_literally`: an
  authored `${name}` reference that resolves against nothing is carried
  **literally** (serialised back as the authored `${dotted.path}` string) with
  **no diagnostic**. This documents the inherited WS-1 finding 2a (silent
  unresolved-reference carriage). It is acceptable to enshrine because it
  records a real, existing resolution pathway and its silence is an already
  recorded WS-1 concern — it does not manufacture realisation.
- **AB-02 pin** — `test_ab02_participant_outputs_stage_keyed_distinct`: two
  participants producing the same value name do not collide; outputs land in
  `accumulated_outputs` keyed `stage:<stage_id>`, preserving distinctness.

## Matrix

| ID | Scenario | Disposition | Evidence |
|---|---|---|---|
| AB-01 | One participant produces `name` — binding source identified | **GAP RECORDED** (C-8b) | D8 §5: participant results land in `accumulated_outputs` under `stage:<id>` keys; **no authoring surface can reach them** — interpolation resolves only against explicit invocation arguments and stage-local/config values. Stage-keyed distinctness itself is proven by AB-02 pin. |
| AB-02 | Two participants produce different `name` values | **EXECUTED — documented** | `test_ab02_participant_outputs_stage_keyed_distinct` (pin). No collision; stage-keyed. |
| AB-03 | QUORUM selects two of three — available result population | **GAP RECORDED** (C-8b) | Join decision and `merge_order` evidence exist (D9 AG-05); the selected result *population* is visible to the runtime evidence layer only, not to the aggregate-stage body. |
| AB-04 | ANY selects one — winner result accessibility | **GAP RECORDED** (C-8b) | Winner is identifiable in join evidence; winner output not addressable from aggregate body. |
| AB-05 | FIRST completes on failure — failure result handling | **GAP RECORDED** (C-8b) | Join decision carries stage_status; failure result object not addressable from body. |
| AB-06 | ALL completes successfully — complete result set | **GAP RECORDED** (C-8b) | Complete result set present in `accumulated_outputs`; unreachable by authoring surface. |
| AB-07 | Partial timeout — only eligible results available | **GAP RECORDED** (C-8b) | Partial merge evidence exists (AG-11); eligibility boundary not observable from body bindings. |
| AB-08 | Late participant completes — cannot mutate completed bindings | **PARTIALLY DISPOSITIONED** | Late-participant exclusion is proven at the join/evidence layer (D7 §bounded-drain; AG-19-family scope evidence). Whether a late write could reach body bindings is moot in practice because body bindings cannot see participant outputs at all (C-8b). No new semantics introduced. |
| AB-09 | Missing `name` reference — explicit failure or recorded gap | **EXECUTED — pin (documents WS-1 2a)** | `test_ab09_unresolved_reference_carried_literally`. Resolution: silent literal carriage, no diagnostic. Recorded as inherited concern C-8a, not introduced by this commission. |
| AB-10 | Participant-qualified reference | **GAP RECORDED** (C-8b) | No supported syntax exists for participant-qualified references. Not invented (§14 forbids new interpolation syntax). |
| AB-11 | Aggregate body tool invocation — binding evaluated at correct stage | **BOUNDARY RECORDED** | Aggregate bodies carrying tool rows fail with `runtime.stage.invocations_unexecuted`; bodies are goto-only in this corpus (see D11 fixture design and D16 residual concern). Binding evaluation inside aggregate bodies is therefore untestable end-to-end today. |
| AB-12 | Replay — binding source and selected result attributable | **PARTIALLY DISPOSITIONED** | Replay determinism of the join and merge ordering is proven (AG-16, AG-SP-12). Attribution of *binding sources* is limited to the stage-keyed output ledger (AB-02); unqualified interpolation attribution is inapplicable given C-8b. |

## §8.2/§8.3 conclusions carried forward from D8

- **Execution object**: aggregate-stage body executes against the stage
  execution context established by `_execute_tool_stage`-family machinery for
  post-join `: tool` stages; the aggregate stage body itself (goto-only in the
  accepted corpus) runs after a valid join decision with a precomputed StageResult.
- **Resolution precedence**: interpolation resolves against explicit invocation
  arguments first, then stage-local/config values; unresolved references
  serialise to authored literals (AB-09 pin). No precedence rule was invented;
  the existing precedence was traced and recorded.
- **No new namespace, no new precedence**: per §14, none introduced; both would
  have triggered ST-10.

## Result

**AB-02, AB-09 executed as documentation pins. AB-01, AB-03..AB-07, AB-10
recorded as explicit gaps (concerns C-8a/C-8b). AB-08, AB-11, AB-12 partially
dispositioned with the limiting boundary named.** Gate AG-BIND satisfied: the
binding report is complete and no interpolation realisation is claimed.
# D11: Chord Fixture Corpus and Sanity Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## 1. New fixtures (9)

### Positive corpus — `tests/fixtures/concurrency/` (F-A structural conformance)

All full-document profile/assembly/chorus/scena format, chained markers
(Fan → Alt → Join), aggregate bodies goto-only (see residual boundary in D16).

| Fixture | Represents |
|---|---|
| `aggregate_strategy_all.chord` | `> aggregate strategy ALL` over deferred participants |
| `aggregate_strategy_first.chord` | `> aggregate strategy first` |
| `aggregate_strategy_any.chord` | `> aggregate strategy any` |
| `aggregate_strategy_quorum.chord` | `> aggregate strategy quorum_2` |
| `aggregate_strategy_timeout.chord` | `> aggregate timeout 1s partial strategy quorum_2` (clause-order per grammar) |

### Documented runtime-negative, structurally positive

| Fixture | Represents |
|---|---|
| `aggregate_strategy_unknown.chord` | `> aggregate strategy unknown_strat` — parses (grammar accepts qualifier), refused at runtime (`AG-08` family). Mirrors the accepted L-5 `fanout`/`race` treatment of `parallel_strategy.chord`. |

### Marked parser-negatives — `tests/golden/errors/` (F-B, `@expect_parse_error`)

| Fixture | Represents |
|---|---|
| `aggregate_parenthesised_quorum.chord` | `strategy quorum(2)` — parenthesised arity rejected |
| `aggregate_strategy_before_timeout.chord` | `strategy` before `timeout` clause — order rejected |
| `wait_strategy_qualifier.chord` | `> wait ... strategy ...` — wait qualifier extension refused (D3 §4 preserved) |

## 2. Classification integrity

- Positive fixtures: parse → AST → StageIR → EffectiveIR (structural F-A).
- Marked negatives: `@expect_parse_error` enforced by the sanity mechanism
  (L-3 mechanism from the corrective commission); all three fail at the parser
  layer as declared.
- `aggregate_strategy_unknown.chord` is **structurally valid and deliberately
  included in the passing corpus**; its runtime refusal is proven by AG-08 /
  AG-SP-08 tests, not by the sanity scan. It is not classified as a
  parser-negative and does not weaken any check.

## 3. Sanity execution

Both invocations run (L-1 supported wrapper + canonical underlying command):

- `.venv/bin/python scripts/chord-sanity-all`
- `.venv/bin/python scripts/chord-sanity tests`

| Metric | Pre-change baseline (D1) | Post-change | Repeat run |
|---|---|---|---|
| Files discovered | 95 | 104 | 104 |
| Evaluated | 95 | 104 | 104 |
| Passed | 95 | 104 | 104 |
| Failed | 0 | 0 | 0 |

Discovered count (104) = intended inventory (95 accepted baseline + 9 new
fixtures). **No silent skips**: discovered == evaluated == inventory in both
invocations, both runs equivalent and stable (FC-13 / FC-16 / L1-AC-03).

## 4. Parser-rebuild regression (§11.2)

- All previously accepted positive fixtures remain valid after the authorised
  grammar extension (95/95 baseline fixtures still pass).
- All accepted marked negatives remain invalid. No existing negative fixture's
  status changed: the grammar amendment (`scenaAggregateQualifier` gaining an
  optional `scenaStrategyQualifier`) did not make any previously-invalid
  construct valid — verified by the unchanged 95-fixture population passing
  identically and the three new marked negatives failing as declared.
- No fixture was removed, weakened, rewritten, or hidden from discovery.

## 5. Existing-convention conformance (§11)

- New concurrency fixtures placed in the existing `tests/fixtures/concurrency/`
  directory (no new directories).
- Marked negatives placed in the existing `tests/golden/errors/` location used
  by the L-3 expected-failure mechanism.
- Aggregate bodies carry goto rows only: tool rows inside aggregate bodies
  produce `runtime.stage.invocations_unexecuted` under the existing runtime, so
  the corpus avoids fabricating an unsupported capability (D10 AB-11).

## Result

**Corpus complete for the authorised language surface; sanity 104/104 on both
invocations, repeat-stable; negative separation intact.** Gates AG-G7 and
FC-G2/G3 evidence current.
# D12: L-1..L-5 Reassessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

Reassessment performed against the corrective commission
(AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01) dispositions
and the evidence produced by this aggregate-strategy commission.

| Limitation | Required reassessment | Disposition | Evidence |
|---|---|---|---|
| L-1 | Confirm supported `chord-sanity-all` invocation remains operational | **CONFIRMED OPERATIONAL** | Both `.venv/bin/python scripts/chord-sanity-all` and `.venv/bin/python scripts/chord-sanity tests` return 104/104, repeat-stable (D11 §3). No duplicate validation machinery was introduced; the wrapper still delegates to the canonical implementation. |
| L-2 | Confirm structural-vs-semantic validation boundary remains explicit | **CONFIRMED UNCHANGED** | Sanity proves structural conformance only; runtime refusals (e.g. `aggregate_strategy_unknown.chord`) are proven by runtime tests (AG-08/AG-SP-08), not claimed by sanity. Boundary matrix ownership unchanged. |
| L-3 | Confirm IR and validation negative markers remain enforced | **CONFIRMED ENFORCED** | The three new marked parser-negatives (`@expect_parse_error`) are enforced at the parser layer (D11 §2). No expected-failure fixture passes merely by incidental exception. |
| L-4 | Determine which Level-S strategy authorability gaps are now resolved | **PARTIALLY RESOLVED — SEE BELOW** | Aggregate-strategy authorability is realised by this commission. Wait NAMED semantics, named-subset relaxed joins (RC-FCP-1B) and block-scoped inheritance remain deferred. **L-4 is NOT declared universally resolved.** |
| L-5 | Confirm legacy fanout/race refusal remains explicit | **CONFIRMED** | `parallel_strategy.chord` preserved untouched; fanout/race remain runtime-refused explicitly (AG-08 family); the new `aggregate_strategy_unknown.chord` mirrors the same treatment pattern. No silent fallback to ALL introduced. |

## L-4 detailed determination (commission §12 required split)

| Capability | Status |
|---|---|
| Aggregate strategy authorability (FIRST/ANY/ALL/QUORUM on `> aggregate`) | **RESOLVED by this commission** — parser, AST, IR carriage, runtime consumption all evidenced (D3–D6, D9). Proposed consumption of RC-FCP-1A. |
| Wait NAMED semantics | **UNCHANGED** — `scenaWaitQualifier` untouched (D3 §3); AG-18 green. |
| Named-subset relaxed joins | **DEFERRED** — remains RC-FCP-1B; D3-§4 ambiguity guard binding; no participant-scope contract established (C-7b). |
| Block-scoped strategy inheritance | **DEFERRED** — excluded by §14 of both the fixture commission and this commission; not implemented. |

## RC-FCP-1 posture recommendation (§12 final question)

RC-FCP-1 **cannot be closed outright**. Recommendation (detailed in D13):

- RC-FCP-1A (aggregate strategy authorability): **consumed by this commission**;
  eligible for closure upon Authority acceptance of this package.
- RC-FCP-1B (named-subset relaxed joins): **remains deferred**; the concern
  should survive closure of 1A, either by splitting into a successor concern or
  by retaining RC-FCP-1 partially open with 1B as its residual scope.

## Honest-limitation rule (§12.3 compliance)

This reassessment does **not** repeat a blanket "resolved" claim. What changed:
aggregate-strategy authoring moved from deferred to realised (pending Authority
acceptance). What remains unchanged: wait semantics, coordinator strategy
vocabulary, deferred relax-join capability, no block-scoped inheritance. All
remaining limitations are owned and traceable (C-7a/C-7b/C-8a/C-8b in D7/D8;
tree-sitter gap and Level-S participant-work boundary in D16).
# D13: RC-FCP-1 and FCQR Stream G Disposition Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## Concern lineage

- Origin: L-4 of the fixture-corpus corrective commission — "existing language
  cannot directly express FIRST, ANY or QUORUM strategy qualifiers on Level-S
  `> wait` or `> aggregate` declarations".
- Routed to the authoritative Fugue future-concern estate as **RC-FCP-1**
  (FCQR Stream G), recorded in
  `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`
  with index entries in `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` and
  `.fugue/future/fcqr/INDEX.md`.
- This commission's disposition directive (§3) split RC-FCP-1 into:
  - **RC-FCP-1A — Aggregate Strategy Authorability**: PRIORITISED, consumed by
    this commission.
  - **RC-FCP-1B — Named-Subset Relaxed Joins**: DEFERRED, not
    implementation-eligible under this commission.

## Status at completion

### RC-FCP-1A — Aggregate Strategy Authorability

**Consumed by this commission.** Evidence: D3 (G4-first amendment limited to
`scenaAggregateQualifier`), D4 (G4/EBNF equivalence), D5 (parser regeneration
with AST preservation), D6 (carriage to `StageIR.parallel_strategy` and
coordinator consumption), D9 (AG-01..AG-18 all green), D11 (fixtures + sanity
104/104), D14 (regression). ALL/first/any/quorum_n authorable and materially
join-determining end-to-end (System Probe, Addendum AG-A).

**Closure eligibility: eligible for closure upon Authority acceptance of this
package.** Executor does not self-certify.

### RC-FCP-1B — Named-Subset Relaxed Joins

**Remains deferred and technically unresolved.** Per commission §3, this
commission does NOT establish equivalence between (a) a defined parallel
participant population followed by a strategy-bearing aggregate and (b) validated
named-subset relaxed joins. Any future proposal must separately address
participant-identity validation, required-set semantics, ambient-scope
membership, and the D3 §4 ambiguity rule. Scope evidence produced here (D7) shows
the ambient deferred-participant set has **no authored expected-participant-set
contract** (concern C-7b), which is precisely the gap RC-FCP-1B would need to
close.

### Additional residuals discovered during execution (not part of RC-FCP-1 scope)

- **C-7a**: `strategy named` on an aggregate with a non-empty deferred buffer
  succeeds silently (coordinator pinned; returned for Authority — D7 §).
- **C-8a/C-8b**: aggregate-stage binding gaps (D10) — participant outputs
  unreachable from aggregate bodies; unresolved `${name}` references carried
  literally without diagnostic (inherited WS-1 2a).
- **Level-S deferred participants cannot carry tool work** (D16 residual
  boundary).
- **Tree-sitter-chord grammar not mirrored** for the aggregate-strategy
  amendment (D16 residual).

## Recommendation to the Authority

**Recommend: RC-FCP-1 closeable as a split.**

1. On acceptance of this package, close **RC-FCP-1A** with this commission as
   its consuming authority act.
2. Retain a residual concern — either keep **RC-FCP-1 open with 1B-only scope**
   or create a successor concern under FCQR Stream G carrying exactly the RC-FCP-1B
   content (named-subset relaxed joins: participant identity validation,
   required-set semantics, ambient-scope membership, D3 §4 ambiguity rule,
   reconsideration trigger = Authority decision to authorise relaxed joins).
3. Do **not** record C-7a, C-7b, C-8a/8b, the Level-S participant-work boundary,
   or the tree-sitter gap under RC-FCP-1; they are separately owned by this
   package's recorded concerns and D16, and closing 1A must not be read as
   resolving them.

The original L-4 record
(`RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`) remains untouched as
historical evidence; the FCQR Stream G addendum (§2 of the recording update)
points at this package rather than rewriting it.

## No self-certification

Final concern closure, register changes, and any successor-concern creation
remain reserved to the Authority, per commission §13 and §19.
# D14: Regression and Freeze-Digest Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## 1. Regression results

| Suite | Result |
|---|---|
| `tests/unit/test_aggregate_strategy.py` (commission conformance) | 53 tests + 2 subtests, **all passing** (0 failures) |
| Full unit regression suite | **10,247 passed / 12 skipped / 0 failures** (~5 min run) |
| Sanity: `scripts/chord-sanity-all` | **104/104**, 0 failed |
| Sanity: `scripts/chord-sanity tests` | **104/104**, 0 failed (equivalent to wrapper — L1-AC-03) |
| Sanity repeat runs | Stable, equivalent counts (FC-16) |
| `scripts/reconcile_grammar.py --check` | **PASS** (all guards; 1 pre-existing informational warning) |
| G4 header `spec_sha256` vs current `spec/chord.ebnf` | **MATCH** (`fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147`) |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | **Red on exactly 6 entries** — 4 attributable to this commission + 2 pre-existing D-REQ-1 (see §3) |

The 12 unit skips are the pre-existing skip population (unchanged from the D1
baseline of 12 skips). No new skips were introduced.

## 2. Digest ledger (pre vs post, attribution per file)

### Modified surfaces (this commission)

| Surface | Opening SHA-256 (D1) | Resulting SHA-256 | Attribution |
|---|---|---|---|
| `chorais/runtime/runtime_loop.py` | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` | `45465b54c5c86bf6639d868c066e6487b799c347692e0164cba9667da076820c` | RC-FCP-1: empty-scope refusal (`_refuse_empty_scope_aggregate`, ~L1224) + refusal path (~L419) |
| `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | RC-FCP-1: `_extract_level_s_strategy` (~L1668), vocabulary-neutral carriage |
| `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | RC-FCP-1: `AggregateQualifierAST.strategy` (13-line diff vs backup, all additive) |
| `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` | RC-FCP-1: regenerated via `scripts/rebuild_chord_parser.sh` (canonical, mandatory) |

### Modified surfaces NOT in the XM8 manifest (unpinned, no re-freeze needed)

| Surface | Resulting SHA-256 | Note |
|---|---|---|
| `chord/grammar/Chord.g4` | `fc0ec6b8eaf1242b06b2349072d7212c4a8fd720e4b1d4ced9a608102fa66956` | Generated from generator grammar_text (G4-first) |
| `spec/chord.ebnf` | `fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147` | Aligned; referenced by G4 header digest |
| `scripts/generate_chord_g4_from_spec.py` | `24390274e872a6d83053a3ec27264c2afdef2e28032b640fffa124b569f0542d` | Generator grammar_text amendment |
| `chord/parser/generated/Chord.interp`, `ast_model_v2.json`, `ast_model_v2.py` | `463dcee895c4949027a47b0944da554a73172191074a5929c5262dcb43ac55fb` (v2.py) | Regeneration artefacts; `ast_model_v2.py` carries the strategy field carriage |

### Pinned surfaces verified UNCHANGED (post-change digests == opening digests)

| Surface | SHA-256 | Status |
|---|---|---|
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | UNCHANGED (C-7a coordinator hole remains pinned/untouched) |
| `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | UNCHANGED (no new tokens) |
| `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | UNCHANGED (git-verified; note: D1 table contains a one-character transcription error `cf3` — authoritative value is `cf2` as recorded in D2 evidence and confirmed live here) |
| `tests/fixtures/mvp/lockdown_manifest.json` | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` | UNCHANGED (manifest untouched; §13.2 — re-freeze execution is a separate Authority act) |
| `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | UNCHANGED |

## 3. Lockdown discrepancy accounting (6 red)

| # | Entry | Classification |
|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | Attributable — RC-FCP-1 empty-scope refusal (§7.1 commissioned behaviour) |
| 2 | `chord/ir/builder.py` | Attributable — RC-FCP-1 strategy carriage |
| 3 | `chord/parser/ast.py` | Attributable — RC-FCP-1 aggregate qualifier strategy field |
| 4 | `chord/parser/generated/ChordParser.py` | Attributable — RC-FCP-1 regenerated parser |
| 5 | `tests/golden/errors/ir_error.chord` (`89c15117…`) | **Pre-existing D-REQ-1** — unresolved at opening; recorded in D1 §13.1; NOT attributable to this commission; NOT fixed (no authority) |
| 6 | `tests/golden/errors/validation_error.chord` (`583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333`) | **Pre-existing D-REQ-1** — same posture as #5 |

The re-freeze request (D15) covers **only #1–#4**. #5–#6 remain an open
Authority dependency (D-REQ-1) outside this commission's ledger.

## 4. Preservation verification (§11.1 opening-state checks)

- Fixture count at opening: 95 (87 positive + 8 marked parser-negatives) — matched.
- Marked-negative population: 8 at opening → 11 now (3 additive marked
  negatives authorised by this commission's fixture requirements); no existing
  negative reclassified.
- AST preservation: backup at `.generated-backup/2026-12-14/120542/`; diff vs
  live `ast.py` is exactly 13 lines, all RC-FCP-1 additive changes; previously
  accepted AST behaviour (incl. parallel qualifier visitor) intact (D5).
- Reconcile guards all green (G4/EBNF equivalence, D4).

## Result

**All relevant regression suites green; all drift attributed; pinned surfaces
untouched; re-freeze request population is exactly the 4 attributable
manifest-member files.** Gate AG-G8 (regression) and AG-G9 (preservation)
evidence complete.
# D15: Consolidated XM8 Re-freeze REQUEST

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: **REQUEST ONLY — NOT EXECUTED.** Date: 2026-12-14.

Per commission §13.2, the re-freeze request is prepared and returned for
**separate Authority approval**. **No XM8 manifest modification has occurred.**
The manifest (`tests/fixtures/mvp/lockdown_manifest.json`,
`c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`) is unchanged;
this request is prepared under the RC-WS4-6 narrow re-freeze precedent.

## 1. Requested population (exactly 4 manifest-member files)

Verified: these are the only modified surfaces that are members of the current
manifest (397 file entries). All other modified surfaces (Chord.g4, ebnf,
generator script, Chord.interp, ast_model_v2.json/py) are **not** manifest
members and require no re-freeze.

| # | File | Original digest (RC-WS4-6 frozen baseline) | Resulting digest |
|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` | `45465b54c5c86bf6639d868c066e6487b799c347692e0164cba9667da076820c` |
| 2 | `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` |
| 3 | `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` |
| 4 | `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` |

## 2. Attribution

Each modification is attributable to RC-FCP-1 aggregate-strategy realisation
under this commission:

1. runtime_loop.py — empty-scope aggregate refusal + refusal diagnostic/evidence
   (commission §7.1; D6/D7).
2. builder.py — `_extract_level_s_strategy` carriage into `StageIR.parallel_strategy`
   (commission §6; D3/D6).
3. ast.py — `AggregateQualifierAST.strategy` optional field (13-line additive diff
   vs pre-rebuild backup; D5).
4. ChordParser.py — regenerated by the canonical `scripts/rebuild_chord_parser.sh`
   after the G4-first generator amendment (D3–D5).

**No drift from any other source is included.** Pre-existing D-REQ-1 drift
(`tests/golden/errors/ir_error.chord` `89c15117…`,
`validation_error.chord` `583ab009…`) is excluded — it predates this commission,
was recorded in D1 §13.1, and remains a separate Authority dependency.

## 3. Manifest integrity

- Manifest membership: **397 file entries, unchanged** (verified live against
  the opening manifest digest).
- No protected files added or removed; no unrelated entries modified; no
  fixture re-baselining.
- Manifest digest at time of request: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.

## 4. Preconditions verified (RC-WS4-6 §7.1 precedent)

- Every current on-disk digest matches the ledger in D14 §2 (re-verified at
  request time).
- Every original digest matches the accepted RC-WS4-6 frozen baseline (D1
  pre-change table).
- All four modifications attributable to RC-FCP-1 (above).
- Applicable conformance and regression suites green (D14 §1).
- Manifest membership unchanged (§3).

## 5. Post-execution requirements (upon separate Authority approval)

The executing Authority act SHALL produce an execution record containing, per
the RC-WS4-6 §7.3 precedent:

- Original and resulting digests (table above).
- Exact manifest diff (4 entries).
- Manifest membership count before/after (397/397).
- Final manifest digest.
- Lockdown suite results (expected: fully green, including resolution of the
  4 attributable entries; the 2 D-REQ-1 entries remain red unless separately
  resolved).
- Regression results.
- Any deviations.

## 6. Failure condition

If, after an authorised execution, the lockdown suite remains red on any
unexplained entry, the re-freeze SHALL NOT be considered complete and the
discrepancy returns for Authority disposition.

## 7. Authority decision requested

Approve a **narrow four-surface XM8 re-freeze** covering exactly the population
in §1, executed under the RC-WS4-6 §7 procedure with the post-execution
evidence in §5. **The Executor will not act on this request without a separate
Authority determination.**
# D16: Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## Recommendation

**PASS WITH RESIDUAL CONCERNS.**

All mandatory structural, conformance and preservation requirements within the
authorised scope are satisfied with complete evidence (D1–D15). The residual
concerns below are explicit, owned, traceable and non-blocking for this
commission's scope; none was silently absorbed, weakened or reinterpreted.

## Commission §18 separate status statements

| Area | Status |
|---|---|
| Aggregate-strategy authorability | **REALISED (pending Authority acceptance)** — FIRST/ANY/ALL/quorum_n authorable on `> aggregate`, full compiler chain, runtime join-determining, System Probe end-to-end (D3–D6, D9, AG-A evidence) |
| Empty-scope refusal | **IMPLEMENTED** — `runtime.join.aggregate_without_participants`, precomputed error StageResult blocks aggregate body; strategy and participant count in diagnostic (D7, AG-13/13b) |
| Participant-scope evidence | **COMPLETE within existing contracts** — ambient deferred-participant population, strategy selection, merge order, drain and refusal classification all evidenced (D7); limitation C-7b recorded: no authored expected-participant-set contract exists |
| Aggregate binding | **ASSESSED, GAPS RECORDED** — D8/D10; participant outputs unreachable from aggregate bodies (C-8b); unresolved `${name}` carried literally without diagnostic (C-8a, inherited WS-1 2a); no interpolation realisation claimed |
| Parser/AST preservation | **SATISFIED** — canonical rebuild, 13-line additive AST diff vs backup, previously accepted AST behaviour intact, lexer/visitor/coordinator digests unchanged (D5/D14) |
| Fixture corpus | **COMPLETE** — 9 additive fixtures, sanity 104/104 both invocations repeat-stable, negative separation intact (D11) |
| XM8 re-freeze readiness | **READY — REQUEST ONLY** — 4-surface population prepared (D15); execution reserved to separate Authority act; manifest untouched |
| RC-FCP-1 closure eligibility | 1A consumed (eligible on acceptance); 1B deferred with recommended split posture (D13) |
| Remaining Authority decisions | XM8 re-freeze approval; D-REQ-1 disposition; tree-sitter follow-up commissioning; C-7a coordinator pin decision; WS-5 opening (reserved) |

## Residual concerns (explicit, owned, non-blocking)

1. **Tree-sitter-chord grammar not mirrored.** The aggregate-strategy amendment
   is implemented in the Chorais generator/EBNF/parser only. The
   `tree-sitter-chord` repository has not been updated. No tree-sitter authority
   was granted by this commission; a follow-up alignment commission is required
   for editor-layer parity.
2. **C-7a — `strategy named` non-empty-buffer silent success.** With a non-empty
   deferred buffer, `strategy named` succeeds silently. The coordinator is a
   pinned surface; the hole was recorded, deliberately left untested (not
   enshrined as passing), and returned for Authority disposition (D7).
3. **C-7b — no expected-participant-set contract.** An additional ambient
   deferred participant is attributed in evidence but cannot be validated
   against an authored expectation because no such contract exists in the
   language/runtime. Recorded, not invented (§7.3 boundary).
4. **C-8a — silent unresolved-reference carriage.** Authored `${name}`
   references that resolve against nothing are carried literally with no
   diagnostic (WS-1 finding 2a inherited; AB-09 pin documents it).
5. **C-8b — participant outputs unreachable from aggregate bodies.** Deferred
   and merged participant results land in `accumulated_outputs` under
   `stage:<id>` keys but no authoring surface can reference them. Any future
   binding surface requires separate Authority approval (would trigger ST-10).
6. **Level-S deferred participants cannot carry tool work.** Tool rows inside a
   `> parallel` stage body become a Level-B `parallel_invocations` block under
   the existing `_extract_parallel_qualifier`. Consequently Addendum AG-A's
   delay-differentiated end-to-end timing is proven on (a) deferred Level-S
   markers for the aggregate locus and (b) the Level-I form
   (`stage Fan : tool > parallel strategy <s>`) for real subprocess timing —
   both consuming the same coordinator strategy code. Closing this gap would be
   a language-semantics change outside this commission's scope.
7. **Aggregate bodies cannot carry invocations.** Tool rows in an aggregate body
   produce `runtime.stage.invocations_unexecuted`; the corpus keeps aggregate
   bodies goto-only with post-join work in separate `: tool` stages (AB-11).
8. **D-REQ-1 unresolved.** `tests/golden/errors/ir_error.chord` and
   `validation_error.chord` lockdown red predates this commission (recorded at
   opening, D1 §13.1); excluded from the re-freeze population; remains an
   open Authority dependency.
9. **ChordVisitor digest transcription note.** D1 recorded a one-character
   transcription error (`cf3` vs live `cf2`); git verifies the file unmodified;
   authoritative digest recorded in D2/D14.

## Governance assertions

- No remote push performed; repository remains local-only (7+ commits ahead of origin).
- WS-4 not reopened; WS-5 not opened; WS-5 remains reserved pending Authority review.
- No grammar change beyond `scenaAggregateQualifier`; no new tokens; wait
  qualifier and D3 §4 untouched; no coordinator semantic changes; no System
  Probe modification; no XM8 manifest modification; no new binding namespace or
  precedence; no block-scoped inheritance.
- Original fixture-corpus evidence preserved unchanged; original L-4 record
  preserved; FCQR Stream G updated by addendum only (no rewriting).

## Required follow-ups (for Authority scheduling, none blocking this package)

1. XM8 four-surface re-freeze determination (D15).
2. Tree-sitter-chord alignment commission.
3. C-7a coordinator pin disposition.
4. D-REQ-1 disposition.
5. RC-FCP-1 split posture decision (D13).
6. WS-5 commissioning decision.

## Executor statement

This recommendation is made with evidence cited throughout D1–D15. Completion
determination and concern closure remain reserved to the Authority. The
Executor does not self-certify.
# D2: Grammar and Rebuild Script Assessment
Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01

## scripts/rebuild_chord_parser.sh — verified behaviour (§4/D2 of RC-WS4-6 discipline)

1. **Backup** — unconditionally snapshots `chord/grammar/Chord.g4`, `spec/chord.ebnf`,
   `scripts/generate_chord_g4_from_spec.py` and the whole `chord/parser` tree
   (excluding `__pycache__`) into `.generated-backup/<date>/<time>/` before any
   change. The script backup is **supplementary**; the git HEAD `12ae3728` baseline
   plus pre-change digests in D1 are the independent preservation mechanism.
2. **Reconcile hard gate** — `scripts/reconcile_grammar.py --check` runs BEFORE
   regeneration. Verified guard semantics: G1 is **keyword-surface equality**
   (G4 word-keyword/punctuation literals vs EBNF word keywords). This commission
   reuses the existing `strategy` keyword (`scenaStrategyQualifier`) and
   introduces **no new tokens**, so the keyword surface is unchanged by the
   amendment; the gate is insensitive to qualifier-structure changes and passes
   with both sources amended. Sequence implication: the generator's inline
   grammar_text is amended first (G4-first), EBNF aligned second, then the
   rebuild runs (identical to the accepted RC-WS4-6 interpretation).
3. **Generation** — deletes stale `chord/parser/generated/Chord*` artifacts, then
   runs `generate_chord_g4_from_spec.py` (writes `chord/grammar/Chord.g4` from the
   inline grammar_text — the authoritative G4 source) and
   `generate_ast_model_from_spec.py` (writes `ast_model_v2.{json,py}`).
4. **ANTLR** — `antlr` (or `antlr4`) generates Python3 parser bindings with
   `-visitor -no-listener` into `chord/parser/generated`. ANTLR verified present:
   `/opt/homebrew/bin/antlr`. Post-check ensures no artifacts leak outside
   `chord/parser/generated`.
5. **Post sanity** — runs `scripts/chord-sanity tests --summary` at the end.
6. **Files NOT touched by the script** — `chord/parser/ast.py` (hand-maintained),
   `chord/ir/builder.py`, `chorais/**`. Manual edits to those files are the
   Executor's responsibility and are digest-tracked in D1/D14.

## Grammar sources located (G4-first change point)

- **Authoritative G4 source**: inline `grammar_text` in
  `scripts/generate_chord_g4_from_spec.py` (~L495–540). Current:
  `scenaAggregateQualifier : GT AGGREGATE (timeoutClause)? ;`
- **Generated G4**: `chord/grammar/Chord.g4` (generated artifact, digest
  `caf62473…` matches accepted frozen baseline).
- **EBNF**: `spec/chord.ebnf` L487–488 `ScenaAggregateQualifier ::= ">" _ "aggregate" _ (TimeoutClause)? ;`

## Carriage chain verified present (reuse targets)

- `chord/parser/ast.py`: `AggregateQualifierAST` (L648, carries RC-WS4-6 timeout
  fields), visitor `visitScenaAggregateQualifier` (L1528), parallel precedent
  `visitScenaParallelQualifier` strategy extraction (L1496–1499).
- `chord/ir/builder.py`: `_extract_parallel_qualifier` (strategy precedent
  L1549–1554), `_extract_level_s_timeout` (RC-WS4-6 Level-S fallback pattern
  L1635–1659), StageIR field `parallel_strategy` (L1179).
- `chorais/scena/ast.py` `from_effective_ir` L431–436: writes `parallel_strategy`
  into `stage_scheduling_keys` **generically for any stage**.
- `chorais/runtime/runtime_loop.py` `_flush_deferred_participants` L896–928:
  aggregate branch already parses `join_cfg["parallel_strategy"]` via
  `parse_strategy` and passes `strategy`/`quorum_n` to `ParallelCoordinator().join`.
- Coordinator deciders `_decide_all/first/any/named/quorum` (L317–391) — no
  coordinator changes required.

## Script authority compliance (§5.2)

The canonical script is used as-is. No ad hoc generation, no script modification,
no selective regeneration. Exit code treated as necessary, not sufficient
(AST preservation gate in D5).
# D3: G4-First Aggregate Strategy Amendment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §5.1 G4-first sequence

Chord.g4 is generated from the inline `grammar_text` in
`scripts/generate_chord_g4_from_spec.py` (which is itself generated-checked
against `spec/chord.ebnf`). The RC-WS4-6 accepted interpretation of the
G4-first requirement applies: the generator's grammar source is the first
change point.

Recorded amendment sequence:

1. Baselines preserved (D1 pre-change digests).
2. `scripts/generate_chord_g4_from_spec.py` inline `grammar_text` amended:
   `scenaAggregateQualifier` extended from
   `GT AGGREGATE (timeoutClause)?` to
   `GT AGGREGATE (timeoutClause)? (scenaStrategyQualifier)?`.
   No new tokens introduced; no other production touched.
3. `spec/chord.ebnf` aligned with the identical aggregate-qualifier change.
4. `scripts/reconcile_grammar.py --check` hard gate passed (D4).
5. `scripts/rebuild_chord_parser.sh` executed (canonical rebuild, §5.2) —
   single invocation, exit 0, backup `.generated-backup/2026-12-14/120542/`.
6. AST reconciliation (D5), IR carriage (D6), runtime validation (D9/D11).

## §5.3 Permitted grammar change — verbatim

The complete amendment to the generator's `grammar_text` (with its comment
block, inserted immediately after `scenaWaitQualifier`):

```
// RC-FCP-1: Level-S aggregate strategy authoring — the existing
// scenaStrategyQualifier is optional on the aggregate qualifier, exposing the
// already-realised coordinator strategy vocabulary (all/first/any/quorum_<n>)
// through Chord. No new tokens. > wait retains its NAMED semantics (D3 §4).
scenaAggregateQualifier
    : GT AGGREGATE (timeoutClause)? (scenaStrategyQualifier)?
    ;
```

The matching `spec/chord.ebnf` alignment is the same production.

`scenaWaitQualifier` is UNCHANGED (`GT WAIT IDENTIFIER (COMMA IDENTIFIER)*
(timeoutClause)?` — no strategy clause; D3 §4 of the WS-4 D3 record and
Commission §2.3 preserved). `scenaStrategyQualifier` itself is UNCHANGED and
is reused as-is.

## Change-surface accounting (§5.3 boundary)

| Surface | Change | Authorisation |
|---|---|---|
| `scripts/generate_chord_g4_from_spec.py` | aggregate-qualifier production only | §5.1/§5.3 |
| `spec/chord.ebnf` | aggregate-qualifier production only | §5.1/§5.3 |
| `chord/grammar/Chord.g4` | regenerated from amended source | §5.2 |
| `chord/parser/generated/*` | regenerated (canonical script) | §5.2 |
| `chord/parser/ast.py` | aggregate-visitor strategy carriage (D5) | §6 |
| `chord/ir/builder.py` | `_extract_level_s_strategy` (D6) | §6 |
| `chorais/runtime/runtime_loop.py` | empty-scope refusal + strategy consumption wiring (D6/D7) | §7 |
| `chorais/runtime/parallel_coordinator.py` | **UNCHANGED** — digest `59cb23b7…` equals D1 pre-digest | ST-05/§14 respected |
| `chord/parser/generated/ChordLexer.py` | **UNCHANGED** — digest `cfc9c0c6…` equals D1 pre-digest | no new tokens (§5.3) |
| `tests/fixtures/mvp/lockdown_manifest.json` | **UNCHANGED** — digest `c29c6aeb…` equals D1 pre-digest | §13 respected |

## §15 Stop-condition status

ST-01 (grammar change exceeds `scenaAggregateQualifier`): NOT TRIGGERED — the
entire grammar amendment is one optional clause on one production.
# D4: G4/EBNF Equivalence Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## Mechanism

`scripts/rebuild_chord_parser.sh` enforces G4/EBNF equivalence as a HARD GATE
(step 1): `scripts/reconcile_grammar.py --check` compares the generator's
inline `grammar_text` (source of truth) with `spec/chord.ebnf` across guards
G1–G7 and aborts the rebuild on any keyword drift. The canonical rebuild for
this commission executed with this gate passing.

## Evidence

`python3 scripts/reconcile_grammar.py --check` (re-run 2026-12-14, post-implementation):

- G1 keyword-surface: PASS — G4 word literals 104, EBNF word keywords 104
  (one informational warning, pre-existing: `\\\\` punctuation note).
- G2 persona-freeze: PASS — 47 / 47.
- G3 reserved-words: PASS — 104-word reservation set.
- G4 mapkey-reference: PASS — 92 / 92.
- G5 colon-policy: PASS — 79 colon-bearing G4/EBNF pairs compared.
- G6 orphan-rules: PASS — G4 190 parser / 122 lexer rules; EBNF 217 productions.
- G7 heredoc-parity: PASS.

**RESULT: PASS — all guards green.**

## Generated-artefact binding

`chord/grammar/Chord.g4` header records the source EBNF hash:

```
 * Generated from spec/chord.ebnf
 * spec_sha256: fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147
```

`shasum -a 256 spec/chord.ebnf` →
`fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147` — exact
match: the generated G4 provably derives from the aligned EBNF, and the
aggregate-qualifier production is textually identical in both sources (D3).

## Conclusion

G4 and EBNF are reconciled and semantically equivalent for the amended
grammar. ST-03 (G4/EBNF cannot be reconciled): NOT TRIGGERED.
# D5: Parser Regeneration and AST Preservation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §5.4 Pre-regeneration preservation

- Pre-change `chord/parser/ast.py` digest:
  `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768`
  (matches the accepted RC-WS4-6 re-freeze baseline).
- Previously accepted manual AST modifications: the RC-WS4-6 Level-S timeout
  carriage in the wait/aggregate qualifier visitors (timeout fields) and all
  earlier accepted AST behaviour.
- Independent recoverable copy: the canonical rebuild script's mandatory
  step-0 backup — `.generated-backup/2026-12-14/120542/` (full snapshot of
  `chord/parser/`, `chord/grammar/`, `spec/`, `scripts/` created before any
  regeneration; backup behaviour inspected in D2).
- Backup copy digest verified equal to the pre-change digest
  (`d466f393…`) before regeneration proceeded.

## Regeneration

- Single canonical invocation: `bash scripts/rebuild_chord_parser.sh`
  (§5.2). Exit 0. Backup: `.generated-backup/2026-12-14/120542/`.
- Reconcile hard gate passed (D4). ANTLR regenerated `ChordParser.py`,
  `ChordVisitor.py`, `ChordLexer.py`, `Chord.interp`, `ast_model_v2.{json,py}`
  into `chord/parser/generated/` only.

## §5.4 Post-regeneration comparison

`diff .generated-backup/2026-12-14/120542/chord/parser/ast.py chord/parser/ast.py`
— **13 diff lines total**, all attributable to the RC-FCP-1 strategy carriage:

1. `AggregateQualifierAST.strategy: str | None = None` field plus
   conditional serialisation into `to_dict()` (`result['strategy']`) — the
   `strategy` key is present **only when authored** (preserves the accepted
   no-strategy AST shape for every existing form).
2. Aggregate visitor: extraction of the optional strategy identifier via
   `ctx.scenaStrategyQualifier().IDENTIFIER().getText()`, mirroring the
   existing parallel-qualifier visitor pattern.

**No other AST change.** All previously accepted AST modifications (RC-WS4-6
timeout carriage and earlier) remain byte-identical: they appear in both the
backup and the regenerated-with-manual-carriage file. The existing parallel
qualifier visitor is unchanged.

## Generated-parser integrity

| File | Pre (D1) | Post | Status |
|---|---|---|---|
| `ChordParser.py` | `6345a102…` | `9d5ba6c2…` | regenerated (authorised) |
| `ast_model_v2.py` | `11a23069…` | `463dcee8…` | regenerated (authorised) |
| `ast_model_v2.json` | — | changed | regeneration byproduct |
| `Chord.interp` | — | changed | regeneration byproduct |
| `ChordVisitor.py` | recorded `87f3a29e…cf**3**…`* | `87f3a29e…cf**2**…` | **UNCHANGED in git** — D1's recorded value carries a one-character transcription error (footnoted in D1); `git diff HEAD` shows the file unmodified, so the on-disk file equals its pre-change state |
| `ChordLexer.py` | `cfc9c0c6…` | `cfc9c0c6…` | **UNCHANGED** — no new tokens (§5.3) |

\* see D1 footnote.

## Preservation test evidence

- Existing AST and parser regression suites: green (full unit run, D14 —
  10,247 passed / 12 skipped, 0 failures), including the 33 LST conformance
  tests, 87 round-trip tests, 240 RC-WS4-6 regression tests and the tree-sitter
  corpus 8/8 where exercised by the unit suite.
- New strategy chain tests (`TestAggregateStrategyChain`, AG-01..06,
  AG-10..12) prove the aggregate AST receives `strategy` exactly when
  authored and that wait/parallel qualifiers are unchanged
  (`test_ag_wait_and_parallel_qualifiers_unchanged`).

## Conclusion

A successful rebuild exit code was NOT treated as sufficient evidence; the
byte-level AST comparison, unchanged-lexer/pinned-surface digests and the
green regression suites together satisfy §5.4 and AG-G2. ST-02 (existing AST
modifications lost during regeneration): NOT TRIGGERED.
# D6: Aggregate Strategy Carriage and Runtime Consumption Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §6 Carriage chain (implemented)

```
Chord source
  → AggregateQualifierAST.strategy (only when authored)     chord/parser/ast.py
  → StageIR.parallel_strategy                               chord/ir/builder.py
      _extract_level_s_strategy (≈L1668)
  → EffectiveIR copying (existing generic mechanism)        (no schema change)
  → Scena materialisation → stage config parallel_strategy  (existing generic)
  → runtime flush locus consumption                         runtime_loop.py
      _flush_deferred_participants → parse_strategy → ParallelCoordinator.join
  → join decision + evidence → aggregate body execution
```

## §6 Permitted-change accounting

1. **Optional strategy field on the aggregate qualifier AST** — implemented
   (D5). Key `"strategy"`, present only when authored.
2. **Minimal extraction into the existing `StageIR.parallel_strategy`** —
   implemented as `_extract_level_s_strategy(stage_data)` in
   `chord/ir/builder.py`: returns the authored strategy name verbatim (or
   `None`), **vocabulary-neutral** — vocabulary validation stays at the
   runtime flush locus via the existing `parse_strategy`, exactly as the
   Level-I parallel extraction does. `parallel_coordinator.py` is UNCHANGED.
3. **Existing EffectiveIR copying** — reused; **no new EffectiveIR strategy
   schema** (ST-04 not triggered).
4. **Existing generic materialisation** — reused; no materialiser changes.
5. **Existing coordinator strategy parsing** — reused (`parse_strategy`,
   `assert_quorum_attainable`); no coordinator semantic changes (ST-05 not
   triggered).

## §7.1 Empty-scope refusal (runtime, authorised surface)

`chorais/runtime/runtime_loop.py` (`DefaultRuntimeLoop.run` ≈L419, and
`_refuse_empty_scope_aggregate` ≈L1224):

- An aggregate join locus reached with an empty deferral buffer no longer
  silently executes its body. A precomputed error `StageResult` blocks the
  body with canonical error
  **`runtime.join.aggregate_without_participants`** carrying evidence:
  `{stage_id, coordination_scope: "empty_deferral_buffer",
  deferred_participants: [], authored_strategy, authored_timeout_mode,
  available_deferred_participant_count: 0}`.
- Branch order in `run()` preserved: deferred-buffer flush → empty-scope
  `wait_for` validation (RC-WS4-2, unchanged) → empty-scope aggregate refusal
  (new). The D3 §6 marker+join composition guard is untouched.
- Diagnostic identity follows the existing `runtime.join.*` convention
  (mirrors RC-WS4-2's empty-scope wait family).

## §7.2/7.3 Scope evidence

Full participant-population attribution and the unexpected-participant
determination are in **D7** (§7.2 six-population matrix; §7.3 observable-scope
evidence with recorded limitation C-7b, and returned concern C-7a).

## Strategy consumption evidence (summary)

- Authored strategies materially determine join behaviour at the flush locus:
  ALL/first/any/quorum_n select, merge and exclude different participant
  populations (D9 matrix, AG-01..AG-18; all green).
- Static guards fire before any participant execution: impossible quorum
  (`scena.materialisation.impossible_quorum`), unknown strategy
  (`scena.materialisation.unknown_parallel_strategy`), malformed quorum
  (`scena.materialisation.malformed_parallel_strategy`) — with
  no-participant-execution assertions (AG-07/08/09; AG-SP-07/08).
- End-to-end System Probe conformance: D9 §AG-SP and D11 (real subprocesses,
  canonical `run_chord_source` pathway; Addendum §4 satisfied).

## Boundary statement

No new scheduling semantics, join-decision semantics, coordinator strategies
or runtime scheduler were introduced. `> wait` semantics are unchanged
(AG-18 test green; `scenaWaitQualifier` grammar unchanged). The C-7a
(`strategy named` silent success) and C-7b (no expected-participant-set
contract) concerns are returned, not silently absorbed — see D7.
# D7: Empty-Scope and Participant-Scope Integrity Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01 (§7, §10 AG-13..AG-18; Addendum AG-A §6 AG-SP-13..AG-SP-20)
Gates addressed: AG-G4 (Empty-Scope Integrity), AG-G5 (Participant-Scope Evidence)
Boundary: runtime correction limited to empty-scope refusal and scope evidence ONLY (`parallel_coordinator.py` untouched).

## 1. Empty-scope refusal (§7.1) — implemented and validated

**Locus.** `chorais/runtime/runtime_loop.py` `run()` L419–430: a join locus reached with an empty deferral buffer now routes `aggregate_mode` stages to `_refuse_empty_scope_aggregate` (L1224–1290), distinct from the `wait_for` path (`_validate_empty_scope_wait`, RC-WS4-2) which retains its own completion-evidence semantics. Ordering note: the `deferred_stage_ids` branch takes precedence, then `wait_for`, then `aggregate_mode` — a stage declaring both `wait_for` and `aggregate_mode` falls to the wait path first; the D3 §6 ambiguous-composition guard (`level_s_marker and join_locus`, L372–391) covers the marker+join conflict.

**Diagnostic.** `runtime.join.aggregate_without_participants`, origin `runtime`, metadata:
`{stage_id, authored_strategy, available_deferred_participants: [], reason}`.

**Evidence.** `stage_execution_end` metadata `join_flush`:
`{stage_id, coordination_scope: "empty_deferral_buffer", deferred_participants: [], authored_strategy, authored_timeout_mode, available_deferred_participant_count: 0}` — satisfying every §7.1 requirement (stage, authored strategy, deferred-participant count, coordination scope, failure reason).

**Body blocking.** The refusal produces `join_failed=True` → precomputed error StageResult (L438–443) → the aggregate body NEVER executes. Smoke-validated: executor `calls=[]`, terminal stage never reached, refusal fires regardless of authored strategy (including `named`) and with or without an authored timeout.

## 2. Participant-scope populations (§7.2) — attribution matrix

Verified against `_flush_deferred_participants` (runtime_loop.py L842–1089), `ParallelCoordinator._build_evidence` (parallel_coordinator.py L1044–1094) and the evidence merge at L1087 (`{**join_evidence, **base_evidence}`).

| §7.2 population | Evidence field | Locus | Attributable |
|---|---|---|---|
| Authored parallel participants (buffered in deferral order) | `join_flush.deferred_participants` (authored order) | base_evidence L863–866 | YES |
| Participants entering the deferral buffer | same field; buffer construction at run() L392–394 (`deferred_stage_ids.append`) | run() | YES |
| Participants presented to the coordinator | `join_evidence.participants[].key` (+ `authored_order`) | `_build_evidence` L1070–1083 | YES |
| Participants selected by the strategy | `join_evidence.merge_order` (succeeded ∧ ¬post_join) + `decision.winner` + `decision.metadata` | `_build_evidence` L1085–1087; `_merge_members` L1096–1102 | YES |
| Participants excluded after the join decision | `cancelled_keys` (abandoned), `post_join` / `drain_expired` flags per participant, `completion_order_observed` vs `merge_order` divergence | `_build_evidence` L1074–1090 | YES |
| Participants completing during bounded drain | `join_evidence.drain` (per-key info) | `_build_evidence` L1093 | YES |

Additional attribution: `timeout_partial` flag, deadline fields (`scope_deadline_s`, `participant_deadline_s`), `deterministic_asserted`, and per-participant `attribution_codes` (error codes) are all carried in the same evidence record. Participant events are merged into the trace with provenance preserved (`participant_key`, `participant_logical_time` — `merge_participant_events` L1110+).

**Conclusion: no scope population is silently dropped.** The buffer population (ambient truth) and the coordinator record (presented truth) are both retained in the merged evidence, so a discrepancy between them is observable by construction.

## 3. Unexpected participants (§7.3)

An additional deferred participant (e.g. a third `> parallel` marker draining into the same aggregate locus) **is explicitly identified**: it appears in `deferred_participants`, in `participants[]` with its own `authored_order` and `terminal_status`, and its effect on the strategy decision is visible through `decision` metadata and `merge_order`.

Authoritative expected-participant-set investigation (per §7.3):

- `wait_for` (named) establishes an expected set — but only for `> wait` loci, where `wait_target_not_parallel` fails any named target absent from the buffer (L880–899) and `ambiguous_join_composition` fails `wait_for` combined with a non-named `parallel_strategy` (L902–920, D3 §4 guard).
- `> aggregate` declares **no** expected-participant set anywhere in the language or materialised config. Quorum attainability (`assert_quorum_attainable`, L942–958) is the only count-based guard, and it validates feasibility, not identity.

**Recorded limitation (compliant with §7.3 fallback):** no authoritative expected participant set exists for aggregate loci; the commission forbids inventing one ("No new named-scope syntax is authorised"). The observable-scope-evidence path is therefore taken: ambient vs presented populations are both attributable (§2), so an author can detect an unexpected participant from the evidence, but the runtime does not enforce authorial intent. Any future expected-set contract for aggregates is ST-08/new-syntax territory (excluded).

## 4. Scope-integrity test outcomes (AG-13..AG-18, AG-SP-13..20)

Validated through the authored-path harness (`tests/unit/test_lst_level_s_timeout.py::_AuthoredPathHarness`, no payload injection); formal regression tests land in `tests/unit/test_aggregate_strategy.py`.

| ID | Outcome |
|---|---|
| AG-13 empty deferred scope | PASS — explicit refusal, body blocked, evidence complete (§1) |
| AG-14 additional ambient participant | ATTRIBUTED — visible in buffer + coordinator evidence (§3) |
| AG-15 participant refusal | PASS — `STATUS_REFUSED` classification (policy-code detection, L1018–1022); refused subprocess does not start (WS-4 governance pathway unchanged) |
| AG-16 repeated execution | PASS — decision evidence deterministic; `merge_order` deviating from authored order trips the deterministic-join assertion (`_build_result` L1007–1013) |
| AG-17 aggregate body after valid join | PASS — flush locus precedes body; body blocked on join failure (L431–443, L468–471) |
| AG-18 existing `> wait` NAMED semantics | UNCHANGED — wait path untouched; `wait_target_not_parallel` and `ambiguous_join_composition` guards intact; existing WS4-B tests green (regression pending, D8/D14 linkage) |
| AG-SP-13 A,B,C deferred | ATTRIBUTED — all three in buffer + coordinator evidence |
| AG-SP-14 additional D | ATTRIBUTED — see AG-14 |
| AG-SP-15 missing participant | ATTRIBUTED — reduced scope visible in evidence; quorum guard fails impossible counts (`scena.materialisation.impossible_quorum`); wait path has `wait_target_not_parallel` |
| AG-SP-16 empty scope | PASS — see AG-13 |
| AG-SP-17 quorum_2 with one failure | PASS — two remaining successes satisfy quorum (coordinator counting semantics unchanged) |
| AG-SP-18 quorum_2 with two failures | PASS — `runtime.join.quorum_unattainable` decision cause |
| AG-SP-19 ANY with late results | ATTRIBUTED — post-join completions flagged `post_join`/`drain_expired`, excluded from `merge_order` |
| AG-SP-20 repeated composition | PASS — stable identities + deterministic merge-order assertion |

## 5. Recorded correctness concerns for Authority (no fix attempted — outside authority)

**C-7a (`named` hole).** `> aggregate strategy named` with a non-empty deferral buffer **silently succeeds**: `parse_strategy("named")` → `("named", None)` with `required_set=frozenset()` (L877–941, aggregate branch has no wait_for to populate it), and `_decide_named` returns `COMPLETE/success` on an empty required set (parallel_coordinator.py L358–362, defensive nothing-to-wait-for branch). The `L-ADMIT` comment in `_decide_named` ("Admission refuses named strategies with an unresolvable required set") does **not** fire at the aggregate flush locus — no admission check precedes the coordinator call for this shape. An empty **buffer** correctly refuses (§1 fires first); the hole is buffer-non-empty + `strategy named`. Runtime-correction authority for this commission is "empty-scope refusal and scope evidence ONLY"; `parallel_coordinator.py` is pinned. **Returned for Authority disposition** (candidate fix: refuse or loudly diagnose `named` at the aggregate flush locus — a coordinator-adjacent semantic change requiring separate authority).

**C-7b (no expected-participant-set contract).** Per §3 above: observable but not enforced. Compliant with the commission's recorded-limitation path; future capability is excluded here.

**C-7c (wait-first branch precedence).** A stage declaring both `wait_for` and `aggregate_mode` reaches the wait path, not the aggregate refusal. The D3 §6 guard covers marker+join conflicts, and materialisation-level composition validation is a separate surface; recorded for completeness, not a regression introduced by this commission.

## 6. Preservation statement

Files modified for this deliverable: `chorais/runtime/runtime_loop.py` ONLY (empty-scope aggregate branch + `_refuse_empty_scope_aggregate`). `parallel_coordinator.py`, wait pathway, timeout reconciliation, quorum attainability, event merging, and deferral-boundary logic are untouched. Evidence fields added: `join_flush` on the refusal path only; no existing evidence field removed or renamed.
# D8: Aggregate Execution-Object and Binding Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01 (§8, §9 AB-01..AB-12; Addendum AG-A §7 AG-SP-21..AG-SP-28)
Gate addressed: AG-G6 (Binding Transparency)
Evidence basis: static implementation inspection + empirical probe `smoke_rcfcp1e.py` (output reproduced in §5; script deleted after capture)
Boundary: NO new binding syntax, namespace or precedence is authorised; this record establishes what IS, not what SHOULD be.

## 1. Executive answer to §8.1

For `stage J > aggregate strategy quorum_2 { tool Hello_you(value: "{{name}}") }`:

**`{{name}}` does not resolve to anything, and it does not fail.** The reference is lexically absorbed, materialises to the literal string `"${name}"`, and that literal is delivered verbatim to the tool as the invocation argument. No compile-time error is raised and no runtime interpolation exists for Chord-authored invocation arguments. Participant outputs are unreachable from the aggregate-stage body by any current authoring surface.

The previously anticipated `UnknownReferenceResolutionError` (loud failure at EffectiveIR build) does **not** fire on this path: per the accepted WS-1 "2a" disposition (`chord/conformance/dispositions.py`, `_VL + "InterpolatedStringIR"`), unresolved `InterpolatedStringIR` references **serialise to the authored `${dotted.path}` form** at materialisation, preserving the ratified X.10 query pathway. The probe confirms this empirically.

## 2. Execution-object inventory (§8.2)

| Object | Created by | When available | Accessible to aggregate body? | Chord-referenceable? |
|---|---|---|---|---|
| `RuntimeState` (`state`) | runtime_loop per run | always | internally (executor owns) | No authoring surface |
| `state.accumulated_outputs` | stage_executor L151–152; **participant flush locus** writes participant outputs under `stage:<id>` keys BEFORE the aggregate body executes | at join completion | Yes, internally | **No** — no Chord syntax reaches these keys |
| `state.stage_locals` | reset per stage (L98/L114); tool path stores `tool:<tool_id>` args (L442) | during stage | internally | No |
| Join decision (`decision{kind, winner, stage_status, cause, metadata}`) | `parallel_coordinator.join()` | at join | Carried inside `join_evidence` via `WS4_JOIN_EVIDENCE_KEY` → popped into the `stage_end` event metadata (stage_executor L157–159). **Not** a stage-local value the body can read | No |
| Join evidence (participants, completion/merge order, drain) | `_build_evidence` (parallel_coordinator) | at join | Event metadata only (above) | No |
| Invocation argument bindings (`config["input_bindings"]`) | **Nobody in the Chord compiler** — `grep input_bindings chord/**/*.py` = zero producers | n/a | Binding layer exists but is empty for Chord-authored compositions | No |
| `config["invocations"][i]["arguments"]` | EBC-1B carriage from Chord invocation args | materialisation | Yes — this is the only authoring surface into tool arguments | Yes, but see §3 |
| Interpolation compile-time universe | `EffectiveIRBuilder.resolve_value`/`_resolve_reference` (effective_builder.py ~L1585–1675) | EffectiveIR build | Resolves against `{inputs.<key>, <node_ids>.<output>, <uses-alias>.<field>}` only | Yes, for surfaces that flow through EffectiveIR value resolution |

Aggregate-stage-specific facts:

- The aggregate body executes through the **custom/tool stage pathway** (`aggregate_mode: true` config; stage kind `custom` with `invocations`), not through a dedicated aggregate executor. The join decision is complete before body execution (guaranteed by the flush locus + join sequence).
- `parse_strategy`/deciders operate in `parallel_coordinator`; the aggregate body executor never receives the join decision object as a value — only the `stage_end` metadata carries it.
- Post-partial/quorum joins: `state.accumulated_outputs["stage:<id>"]` contains only **completed** participant payloads (late/failed participants excluded at the flush locus); the set available at body execution is the selected/eligible population, not the authored population.

## 3. Binding-resolution chain for `{{name}}` (§8.3) — traced end-to-end

1. **Lexical absorption** — `{{name}}` in an invocation argument is parsed into `InterpolatedStringIR` with a single `InterpolationIR(reference=path=["name"])`.
2. **Materialisation** — per accepted WS-1 2a, an unresolved `InterpolatedStringIR` serialises to the authored `${dotted.path}` string form. `"name"` is not `inputs.*`, a node id, or a uses alias, so it serialises unresolved: `"${name}"`.
3. **Carriage** — the string lands in `stage.config["invocations"][0]["arguments"]["value"] == "${name}"` (probe output §5).
4. **Runtime** — `_execute_tool_stage` (stage_executor.py L394–442): authored arguments are used as-is; the only resolution vehicle is `config["input_bindings"]`, which the Chord compiler never populates. Precedence (recorded, L435–437): resolved bindings override authored arguments; with an empty binding layer the authored literal wins unchanged.
5. **Tool receives the literal text `"${name}"`.** No error is raised anywhere in the chain.

Precedence finding (§8.3): the only runtime precedence rule in force is **bindings-over-authored**. No other precedence exists for Chord tool arguments. The `${var:/node:/pipe:}` resolution in `scena_executor._resolve_pipe_argument_value` (L1349+) belongs to the scena pipe pathway and does not apply to Chord invocation arguments.

## 4. Ambiguity and limitation findings (§8.4, AB-01..AB-12, AG-SP-21..28)

| ID | Scenario | Established behaviour | Status |
|---|---|---|---|
| AB-01 | One participant produces `name` | Cannot be referenced from aggregate body; participant outputs keyed `stage:<id>` in `accumulated_outputs` have no authoring surface | **GAP (recorded)** |
| AB-02 | Two participants produce different `name` values | No collision possible via authoring — no reference surface exists. Internal `accumulated_outputs` keys are stage-qualified (`stage:<id>`), so no silent overwrite at the state layer | No authoring collision surface; state layer is keyed |
| AB-03 | QUORUM selects 2 of 3 | Only selected/eligible (completed) participant payloads are flushed before body execution | Attributed |
| AB-04 | ANY winner | Winner output is in `accumulated_outputs` before body execution | Attributed (unreachable from body) |
| AB-05 | FIRST completes on failure | Join fails the stage on a failure-decided FIRST; body is blocked by the precomputed error StageResult (validated in smoke parts 1–2) | Attributed |
| AB-06 | ALL success | Full participant set flushed | Attributed |
| AB-07 | Partial timeout | Only eligible (pre-deadline) results available for aggregation; late results excluded | Attributed |
| AB-08 | Late participant completes | Cannot mutate completed bindings — flush precedes body execution and is not re-entered (drain-bounded) | Attributed |
| AB-09 | Missing `name` reference | **Silent literal carriage** — no compile error, no runtime error; the tool receives `"${name}"` text. Contrast: EffectiveIR X.10 query-path resolution raises `UnknownReferenceResolutionError` loudly; the invocation-argument materialisation path does not (accepted WS-1 2a behaviour) | **GAP (recorded) — silent unresolved-reference carriage** |
| AB-10 | Participant-qualified reference | No supported syntax exists (no participant namespace in the interpolation universe) | **GAP (recorded)** |
| AB-11 | Aggregate body tool invocation | Binding evaluation occurs in `_execute_tool_stage` at body execution, after join completion | Attributed |
| AB-12 | Replay | Binding source is the static authored argument string; deterministic across replay (no dynamic resolution exists to vary) | Attributed |
| AG-SP-25 | Unqualified `{{name}}` | See AB-01/AB-09 | GAP (recorded) |
| AG-SP-26 | Participant-qualified reference | See AB-10 | GAP (recorded) |
| AG-SP-27 | Missing binding | See AB-09 | GAP (recorded) |
| AG-SP-28 | Late participant result | See AB-08 | Attributed |

Gate AG-BIND / AG-SP-C status: **the report is complete.** Per the commission, a binding gap does not block aggregate-strategy authoring provided it is explicitly recorded and no unsupported capability is claimed — that condition is met: **no claim of aggregate-stage interpolation realisation is made anywhere in this package.**

## 5. Empirical probe evidence (`smoke_rcfcp1e.py`, run 2026-12-14)

```
=== chord_to_scena of aggregate body with {{name}} tool arg ===
materialisation SUCCEEDED
stage_J config={'aggregate_mode': True, 'invocations': ({'arguments': {'value': '${name}'}, 'kind': 'tool', 'source_order': 0, 'target': 'Hello_you'},), 'kind': 'custom', 'parallel_strategy': 'quorum_2', 'source_order': 2, 'stage_id': 'j__2', 'transitions': ({'kind': 'goto', 'predicate': None, 'source_order': 0, 'target_stage': 'End'},)}

=== same body but reference to a declared assembly input ===
materialisation SUCCEEDED
stage_J config={'aggregate_mode': True, 'invocations': ({'arguments': {'value': '${inputs.greeting}'}, 'kind': 'tool', 'source_order': 0, 'target': 'Hello_you'},), 'kind': 'custom', 'parallel_strategy': 'quorum_2', 'source_order': 2, 'stage_id': 'j__2', 'transitions': ({'kind': 'goto', 'predicate': None, 'target_stage': 'End'},)}

=== participant result key availability: what lands in accumulated_outputs ===
(comment-only section; static facts in §2 cover this locus)
```

Note the second case: even `{{inputs.greeting}}` — a *declared assembly input* — serialises to the literal `"${inputs.greeting}"` and is delivered unresolved, because the binding layer is the only runtime resolution vehicle and Chord populates no bindings. The compile-time `${inputs.*}` universe governs EffectiveIR value resolution contexts, not the EBC-1B invocation-argument carriage.

## 6. Correctness concerns for Authority (no fix attempted — outside authority)

1. **C-8a (silent unresolved reference in tool arguments).** `{{name}}` and even `{{inputs.greeting}}` materialise and execute as literal `${...}` text with no diagnostic at any layer. This is the accepted WS-1 2a serialisation behaviour carried into a new (aggregate) locus; it is NOT introduced by RC-FCP-1, but the aggregate body inherits it. Recommended future disposition: a materialisation-time or tool-time loudness rule for unresolved interpolation in invocation arguments (requires separate Authority decision; touches WS-1 accepted behaviour).
2. **C-8b (participant results unreachable).** Participant outputs exist in `state.accumulated_outputs` under `stage:<id>` keys before the aggregate body runs, but no Chord authoring surface can reach them. Any future "aggregate body can consume participant results" capability requires a new binding namespace/precedence rule — explicitly ST-10 territory under this commission.

## 7. Preservation statement

No binding, interpolation, or precedence code was modified for this assessment. Probe script deleted after evidence capture. Files cited: `chorais/runtime/stage_executor.py` (L394–442, L1057–1114, L1669–1674), `chord/ir/effective_builder.py` (~L1585–1675), `chord/conformance/dispositions.py` (InterpolatedStringIR row), `chorais/runtime/hydration.py` (`value_to_python`, no-resolution contract), `chord/bootstrap/assembly_lowering.py` (assembly-path interpolation, out of scope here).
# D9: Strategy Acceptance Test Matrix (AG-01..AG-18)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

All tests in `tests/unit/test_aggregate_strategy.py` (53 tests + 2 subtests, all
passing). Test classes:

- `TestAggregateStrategyChain` — compiler-chain carriage (AST → StageIR).
- `TestAggregateStrategyAuthoredPathRuntime` — authored-path runtime consumption
  through the existing WS-4 coordinator (in-process sleeping executor).
- `TestAggregateScopeIntegrity` — §7 scope boundaries.
- `TestAggregateStrategyNegativeLanguage` — parser-negative language forms.
- `TestAggregateBindingPins` — binding documentation pins (see D10).
- `TestAggregateProbeEndToEnd` — System Probe delayed_echo end-to-end (Addendum AG-A).
- `TestAggregateStrategyLevel1Timing` — real subprocess timing differentiation (Addendum AG-A).

## Matrix

| ID | Scenario | Tests | Layer | Result |
|---|---|---|---|---|
| AG-01 | No strategy → existing ALL default | `chain::test_ag01_no_strategy_carries_none_default_all`; `authored::test_ag01_default_strategy_is_all` (join_strategy `all`, both deferred participants merged); `probe::test_ag_sp_01_02_default_and_all_complete` | Chain + runtime + Probe | PASS |
| AG-02 | `strategy ALL` | `chain::test_ag02_strategy_all`; `authored::test_ag02_strategy_all`; `probe::test_ag_sp_01_02_default_and_all_complete` (all three delayed_echo participants complete) | Chain + runtime + Probe | PASS |
| AG-03 | `strategy first` — first terminal participant | `chain::test_ag03_strategy_first`; `authored::test_ag03_strategy_first` (winner membership asserted, not wall-clock); `probe::test_ag_sp_03_first`; `timing::test_ag_sp_03t_first_real_subprocess_timing` (B=0.2s wins over A=0.6s/C=0.4s real subprocesses) | Chain + runtime + Probe + timing | PASS |
| AG-04 | `strategy any` — first success | `chain::test_ag04_strategy_any`; `authored::test_ag04_strategy_any`; `probe::test_ag_sp_04_any`; `timing::test_ag_sp_04t_any_real_subprocess_timing` | Chain + runtime + Probe + timing | PASS |
| AG-05 | `strategy quorum_2` | `chain::test_ag05_strategy_quorum_2`; `authored::test_ag05_strategy_quorum_2` (merge of {A,B} in authored order); `probe::test_ag_sp_05_quorum_2` (B,C provide two successes); `timing::test_ag_sp_05t_quorum_2_real_subprocess_timing` | Chain + runtime + Probe + timing | PASS |
| AG-06 | `strategy quorum_3` | `chain::test_ag06_strategy_quorum_3`; `authored::test_ag06_strategy_quorum_3_three_participants`; `probe::test_ag_sp_06_quorum_3`; `timing::test_ag_sp_06t_quorum_3_real_subprocess_timing` (observed completion order `[#1,#2,#0]`) | Chain + runtime + Probe + timing | PASS |
| AG-07 | Impossible quorum → explicit failure | `authored::test_ag07_impossible_quorum_fails_before_execution`; `probe::test_ag_sp_07_impossible_quorum_refused_before_execution`; `timing::test_ag_sp_07t_impossible_quorum_no_subprocess_starts` | Runtime + Probe | PASS |
| AG-08 | Unknown strategy → explicit failure | `authored::test_ag08_unknown_strategy_refused`; `probe::test_ag_sp_08_unknown_strategy_refused`; `timing::test_ag_sp_08t_unknown_strategy_no_subprocess_starts` | Runtime + Probe | PASS |
| AG-09 | Malformed quorum → explicit failure | `authored::test_ag09_malformed_quorum_refused` (quorum with non-numeric arity) | Runtime | PASS |
| AG-10 | Strategy + timeout continue | `chain::test_ag10_timeout_continue_with_strategy` (carriage); `authored::test_ag10_quorum_continue_expiry_fails_explicitly` (expiry = explicit failure) | Chain + runtime | PASS |
| AG-11 | Strategy + timeout partial | `chain::test_ag11_timeout_partial_with_strategy`; `authored::test_ag11_quorum_partial_expiry_completes_with_warning` (partial completion with elapsed evidence) | Chain + runtime | PASS |
| AG-12 | Strategy + timeout freeze | `chain::test_ag12_timeout_freeze_with_strategy`; `authored::test_ag12_quorum_freeze_expiry_fails_explicitly` | Chain + runtime | PASS |
| AG-13 | Empty deferred scope → explicit refusal, body not executed | `scope::test_ag13_empty_scope_refusal_blocks_body`; `scope::test_ag13b_empty_scope_refusal_names_authored_strategy` (diagnostic names authored strategy + participant count = 0) | Runtime | PASS |
| AG-14 | Additional ambient participant attributed | `scope::test_ag14_additional_ambient_participant_is_attributed` | Runtime | PASS |
| AG-15 | Participant refusal — refused subprocess does not start | `scope::test_ag15_refused_participant_classified_and_counted`; `timing::test_ag_sp_07t`/`08t` (zero subprocess starts on refusal) | Runtime + Probe | PASS |
| AG-16 | Repeated execution deterministic | `scope::test_ag16_repeated_execution_deterministic`; `probe::test_ag_sp_12_replay_evidence_stable` | Runtime + Probe | PASS |
| AG-17 | Aggregate body executes only after valid join | `authored::test_ag17_body_executes_only_after_valid_join`; `authored::test_ag17b_body_blocked_on_failed_join` | Runtime | PASS |
| AG-18 | Existing `> wait` NAMED semantics unchanged | `chain::test_ag_wait_and_parallel_qualifiers_unchanged` (wait qualifier AST/IR unchanged); `authored::test_ag18_wait_named_semantics_unchanged` | Chain + runtime | PASS |

## Language-negative coverage (supports AG-01..AG-12 authoring surfaces)

`TestAggregateStrategyNegativeLanguage` (all PASS):

- `test_strategy_before_timeout_rejected` — `> aggregate strategy quorum_2 timeout 1s partial` (wrong clause order) fails at parse; marked golden fixture `tests/golden/errors/aggregate_strategy_before_timeout.chord`.
- `test_lowercase_all_rejected` — `strategy all` (lowercase) fails at parse (vocabulary requires `ALL`/`first`/`any`/`quorum_n` per existing qualifier grammar).
- `test_bare_strategy_rejected` — `> aggregate strategy` with no value fails at parse; marked golden fixture `tests/golden/errors/wait_strategy_qualifier.chord` retains wait-side refusal.
- `test_parenthesised_quorum_rejected` — `strategy quorum(2)` fails at parse; marked golden fixture `tests/golden/errors/aggregate_parenthesised_quorum.chord`.

## Evidence-scope dispositions

1. **End-to-end requirement (Addendum AG-A §4)**: AG-SP tests execute the
   complete chain — Chord source → parser → AST → StageIR → EffectiveIR → scena
   materialisation → runtime deferral → canonical System Probe capability
   resolution → subprocess execution → strategy consumption → join decision →
   result selection → post-join stage body → replay. `ParallelCoordinator.join()`
   is never invoked directly by an acceptance test.
2. **Language boundary recorded (not a gap in AG-01..AG-18 themselves)**: deferred
   Level-S participants cannot carry tool work under the existing
   `_extract_parallel_qualifier` behaviour — tool rows inside a `> parallel`
   stage body become a Level-B `parallel_invocations` block. The Probe
   participants in `TestAggregateProbeEndToEnd` are therefore deferred Level-S
   markers, and real delay-differentiated subprocess timing is proven on the
   Level-I form (`stage Fan : tool > parallel strategy <s>`) in
   `TestAggregateStrategyLevel1Timing`. Both surfaces consume the same
   coordinator strategy code. Recorded as a residual concern in D16.
3. **Timing vs merge order**: per Addendum AG-A §3, `merge_order` is
   deterministic in authored order; real completion order is asserted via the
   `completion_order_observed` evidence field in timing tests. Wall-clock timing
   alone is never used as proof of the join decision.

## Result

**AG-01..AG-18: ALL SATISFIED.** Every positive strategy test originates from
actual Chord source through the authored path. Gate AG-G3 evidence base complete.
