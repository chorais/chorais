# D1 — Existing Fixture and Coverage Inventory

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed · Method: read-only inventory (`find . -name "*.chord"`), file inspection, zero modification.

## 1. Corpus scope

The established `chord-sanity-all` invocation (see D2) scans the `tests/` tree recursively.
Pre-change scanned population: **85 `.chord` files, 85/85 passing** (sanity-pre-change.json).

Other `.chord` populations exist but are outside the established scan scope and outside this
commission's corpus mandate (no reorganisation authorised):

| Population | Count | Role |
|---|---|---|
| `ecosystem/blueprints/**`, `ecosystem/scena-pattern-library/**` | ~60 | product templates (not test fixtures) |
| `standard_library/**` (personas, clusters) | 22 | standard library sources |
| `examples/`, `ensemble/examples/`, `archive/**` | ~25 | demos and legacy examples |
| `.fugue/work/.../strategy-samples/` | 8 | WS-4 strategy evidence samples (work artefacts) |

## 2. Existing tests/ fixture classes (pre-change, 85 files)

| Location | Files | Class | Notes |
|---|---|---|---|
| `tests/fixtures/concurrency/` | 9 | F-A | WS-4 language fixtures: aggregate, barrier, deterministic, full, parallel_actions, parallel_fanout, parallel_strategy, parallel_timeout, wait_join |
| `tests/fixtures/scena/` | 10 + `invalid/` 12 | F-A + semantic-negative | allow_deny, full, ingress, memory, minimal, providers, registry, resources, run, safety; invalid/ are domain-validation negatives |
| `tests/fixtures/chorus/` | 3 + `invalid/` 3 | F-A + semantic-negative | full, full_2part, literals, minimal; invalid/ are routing negatives |
| `tests/fixtures/expansions/` | 7 valid + 4 invalid | F-A + semantic-negative | `invalid_category.chord` carries the `// @expect_parse_error` marker |
| `tests/fixtures/persona/` | 7 | F-A | persona document fixtures (persona-type sources) |
| `tests/fixtures/hitl_3/reference_corpus/` | 5 | F-A | batch_l..p reference corpus |
| `tests/fixtures/minor/`, `major/` | 4 | F-A | minimal assembly/cluster/persona, reference persona |
| `tests/fixtures/breakthrough/` | 2 | F-A | sky_blue (+ unknown_model variant); consumed by E3A visualise tests |
| `tests/fixtures/mvp/dark/` | 1 | semantic-negative | governance_metadata_error |
| `tests/golden/` | 10 inputs + 3 errors | F-A + mixed | simple, multi_stage, invocations, tool_anchor, transitions, governance, host_style, expansions; errors/ holds marked `parse_error.chord` plus unmarked `ir_error.chord` / `validation_error.chord` |
| `tests/testdata/` | 4 | F-A | analyst, divergent-explorer, assembly demos |
| `tests/results/DEMO-ALIGNMENT/…` | 1 | evidence artefact | al5wp2 evidence journey |

## 3. Coverage-gap analysis against Commission §7 matrix (pre-change)

| Family | Pre-change status |
|---|---|
| Basic execution / sequential | COVERED (golden/simple, multi_stage, scena fixtures) |
| Providers | COVERED (scena/providers, golden/host_style) |
| Tools (zero-arg, parameterised) | COVERED (golden/invocations, tool_anchor) |
| Plugins / canonical System Probe references | **GAP** — no fixture under `tests/` references the canonical probe operations |
| Parallel Level-I (actions, fan-out, timeouts ×3) | COVERED (parallel_actions, parallel_fanout, parallel_timeout, full) |
| Parallel Level-S markers | COVERED (parallel_fanout marker stages, full) |
| Strategies ALL/FIRST/ANY/NAMED/QUORUM | **PARTIAL** — only `strategy fanout`/`strategy race` authored (parallel_strategy.chord); no FIRST/ANY/NAMED/QUORUM fixture; ALL only as undocumented default |
| Coordination wait/aggregate | COVERED bare (wait_join, aggregate, full); **no timeout-carrying forms** |
| Timeout continue/partial/freeze | Level-I COVERED (parallel_timeout, full); **Level-S GAP** — RC-WS4-6 accepted forms unrepresented |
| Determinism | COVERED (deterministic.chord) |
| Barrier (supported-with-limitation) | COVERED (barrier.chord) |
| Parser-negative protection for the accepted surface | **GAP** — only 2 marked negatives repo-wide, none for WS-4/RC-WS4-6 forms |

## 4. Negative-fixture protection baseline (pre-change)

Only two files carry the `// @expect_parse_error` marker:
`tests/golden/errors/parse_error.chord` and `tests/fixtures/expansions/invalid/invalid_category.chord`.

`tests/golden/errors/ir_error.chord` (`// @expect_ir_error`) and `validation_error.chord` are **unmarked
and parse successfully** — their negative assertions are not enforced by any mechanism found in the
sanity scope (recorded honestly in D2 §5; no silent skip). Semantic negatives under
`fixtures/scena/invalid/`, `fixtures/chorus/invalid/`, `fixtures/expansions/invalid/` and
`fixtures/mvp/dark/` fail at domain-validation/routing layers that sanity does not reach; their
invalidity is not parser-change-sensitive. `tests/test_batch_g1_inventory.py` classifies them
(`category/invalid`) but performs no pass/fail assertions.
# D10 — Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## Recommendation

**PASS WITH RECORDED LIMITATIONS.**

All mandatory structural checks (FC-01..FC-16) are satisfied on the evidence in D1–D9; the limitations below are recorded honestly, none was silently absorbed, and none was "fixed" by weakening validation or re-baselining. Per Commission §16, this is a recommendation only — completion determination is reserved to the Authority, and no self-certification is claimed.

## Acceptance-gate summary

| Gate | Assessment | Evidence |
|---|---|---|
| FC-G1 Corpus completeness | SATISFIED (with recorded limitations L-4, L-5) | D1, D4, D5 |
| FC-G2 Sanity discoverability | SATISFIED — 95 scanned = 95 on disk | D7 §2 |
| FC-G3 Structural fidelity | SATISFIED — 95/95 pass, positives parse→AST→IR→EffectiveIR | D7, D2 |
| FC-G4 Runtime traceability | SATISFIED | D6 |
| FC-G5 Preservation | SATISFIED — 8 digests unchanged, additive-only changes | D8 |
| FC-G6 Repeatability | SATISFIED — repeat run identical | D7 §1 |
| FC-G7 Future-rebuild readiness | SATISFIED — digests, corpus and discipline recorded | D9 |

## Recorded limitations

- **L-1 — No registered `chord-sanity-all` command.** The established invocation is `.venv/bin/python scripts/chord_sanity tests` (Batch K/M/P precedent). The command itself was not modified (Commission §5.3); a registered alias/entry point would require separate Authority clarification.
- **L-2 — Semantic negatives beyond sanity depth.** Classes such as lowercasing `strategy all` only *semantically* (already covered by parse refusals for the authorable forms) and runtime-only invalidity are protected by pytest conformance families (D6), not by the sanity scan.
- **L-3 — Unenforced lowering-error markers.** `tests/golden/errors/ir_error.chord` and `validation_error.chord` parse cleanly; their `// @expect_ir_error` markers are inert to the sanity command and no enforcing mechanism exists. They remain honestly unmarked for parse errors. Closing this gap would require a sanity-command change (outside scope).
- **L-4 — Level-S strategy authorability.** FIRST/ANY/QUORUM are not authorable on `> wait`/`> aggregate` (no strategy qualifier in those productions — verified by parse attempt). `parallel_join_strategies.chord` therefore represents them at Level-I. Level-S strategy authoring is not an accepted WS-4/RC-WS4-6 capability and is not silently implied by these fixtures.
- **L-5 — Legacy `fanout`/`race` vocabulary.** `concurrency/parallel_strategy.chord` uses runtime-closed `strategy fanout`/`strategy race` forms (parse-OK, runtime-refused). Preserved unmodified per "no unnecessary fixture churn"; limitation recorded in D5/D6.

## Post-completion posture

- WS-4 remains CLOSED; RC-WS4-6 remains OPEN · PRIORITISED · FCQR Stream G (closure Authority-reserved).
- WS-5 remains unopened; all thirteen standing pauses remain in force.
- The corpus is the durable regression baseline for future parser rebuilds (D9) and satisfies the Commission §15 standing rule pattern for future workstreams.
# D2 — chord-sanity-all Behaviour Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed · Command unmodified (Commission §5.3 honoured).

## 1. Command identity

There is **no registered `chord-sanity-all` binary**. The authoritative mechanism is:

- Console script `chord-sanity` → `chord.tools.chord_sanity:main` (`pyproject.toml` line 24), venv shim `.venv/bin/chord-sanity`, wrapper `scripts/chord-sanity`.
- Established "all" invocation precedent (Batch K/M/P evidence: `tests/results/HITL-3/Batch-P/p4-5-chord-sanity-tests-gate.txt`, `.fugue/history/HITL-3/Batch-M/sanity-post-fix.log`):

```
.venv/bin/python scripts/chord-sanity tests
```

i.e. a recursive scan of the whole `tests/` tree. Batch M recorded 77 files; pre-change this commission
recorded 85. **`chord-sanity-all` is therefore an invocation convention, not a distinct command.**
This is recorded as a limitation in D10; the command itself is NOT modified.

## 2. Discovery behaviour (`_find_chord_files`, `check_directory`)

- Recursive walk of the given directory; every `*.chord` file at any depth.
- Skips only `.git`, `__pycache__`, `.pytest_cache`, plus `--ignore`-named dirs.
- Optional `--max-depth`; per-file progress to stderr (`[i/N] rel_path ✓/✗`).
- Empty directory → "No *.chord files found" warning, exit 0 (a vacuous pass — noted; the corpus
  requirement is that intended fixtures be *discovered and counted*, which D7 evidences).

## 3. Validation depth (`check_file` → `_check_scena_file`)

Per file: **parse → AST → FileIR → (scena classification) → EffectiveIR snapshot → raise → re-parse →
re-lower → EffectiveIR snapshot → structural comparison**. Full 8-step round-trip for scena-bearing
files; expansion-only files (no scenas/choruses) are classified and skipped after parse+lower.
The EffectiveIR comparison is a **simplified structural snapshot** (scena name, stage count/name set,
parallel-stage list, aggregate-stage list) — deeper field-level fidelity is covered by the pytest
round-trip family (D6). Level-S timeout carriage is therefore proven by LST-11..16 tests, not by the
sanity snapshot (recorded; no weakening of the tool authorised).

## 4. Failure reporting

Typed errors: `ParseError`, `LoweringError`, `EffectiveIRError`, `RaisingError`, `RoundTripParseError`,
`RoundTripLoweringError`, `RoundTripEffectiveIRError`, `RoundTripMismatch`, `UnexpectedError`,
`UnexpectedSuccess`, `ImportError`. Parser and lowering failures remain distinguishable (§5.2).
Exit codes: 0 pass / 1 failures / 2 bad directory. `--json` machine-readable report; `--output` file.

## 5. Expected-failure classification (F-B mechanism) — the two-way negative guard

First line exactly `// @expect_parse_error` flips the file into expected-failure mode:

- File fails to parse → **passes** (invalid stays invalid).
- File **parses** → `UnexpectedSuccess` failure, exit 1 (invalid became valid → LOUD).

This is exactly the protection the Authority requires against a future parser rebuild loosening the
grammar: a previously-invalid fixture that starts parsing turns the sanity run red.

### Demonstrated (guard-demo logs in this work dir)

| Case | Setup | Result |
|---|---|---|
| Case 1 | marked `parse_error.chord` (genuinely rejected) | exit 0 — invalid stays invalid |
| Case 2 | same file, content replaced with a valid scena (simulating grammar loosening) | exit 1, `UnexpectedSuccess: File parsed successfully but was expected to fail parsing` |

## 6. Discovered structural gaps (recorded, unmodified)

1. `chord-sanity-all` is not a registered command (§1).
2. Semantic negatives at layers beyond sanity depth (`scena/invalid/`, `chorus/invalid/`,
   `expansions/invalid/` except the marked file, `mvp/dark/`) are scanned but their invalidity is
   invisible to sanity; they are not parser-change-sensitive. Protection pointers recorded in D6.
3. `tests/golden/errors/ir_error.chord` and `validation_error.chord` parse and lower successfully;
   their markers are inert to sanity and no enforcing mechanism was found in the sanity scope.
   Recorded as an honest protection gap; NOT "fixed" by weakening or marking (a false
   `@expect_parse_error` marker would fail sanity immediately — the guard working as designed).
# D3 — Fixture Organisation and Naming Plan

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## Principles applied

1. **Reuse wins.** The Commission §3 `runtime/…` layout is *proposed*, not a reorganisation mandate.
   Existing established directories are used wherever they already host the relevant class.
2. Real Chord source only; no test-only dialect; no synthetic syntax (every new form verified against
   the canonical parser and the accepted LST/STG evidence before authoring).
3. F-B negatives live in the established negative location and never enter the positive-scan as
   false failures — they use the command's own expected-failure classification.
4. No existing fixture moved, renamed, weakened or re-baselined.

## Placement decisions

| Decision | Rationale |
|---|---|
| New positive fixtures → `tests/fixtures/concurrency/` | Established WS-4 language-fixture location (9 existing siblings); naming follows the sibling convention (`wait_*.chord`, `aggregate_*.chord`, `parallel_*.chord`). No new dir needed. |
| Plugin fixture → `tests/fixtures/runtime/plugins/` (new) | Justified new directory: no existing location under `tests/` hosts canonical plugin/System Probe reference fixtures; matches the Commission §3 proposed `runtime/plugins/` slot. Single-purpose, no reorganisation of existing trees. |
| New parser negatives → `tests/golden/errors/` | Established location of the only marked parse-negative (`parse_error.chord`) and the only directory carrying the `// @expect_parse_error` convention; consumed only by the sanity scan (no harness auto-discovers it — verified), so additions are safe. Naming: `<surface>_<defect>.chord`, mirroring the defect they lock. |

## New corpus files (10)

Positive (F-A):

```
tests/fixtures/concurrency/wait_timeout.chord
tests/fixtures/concurrency/aggregate_timeout.chord
tests/fixtures/concurrency/parallel_join_strategies.chord
tests/fixtures/runtime/plugins/system_probe_reference.chord
```

Negative (F-B, first line `// @expect_parse_error`):

```
tests/golden/errors/wait_invalid_timeout_duration.chord      (LST-27)
tests/golden/errors/wait_invalid_timeout_mode.chord          (LST-28, wait)
tests/golden/errors/aggregate_invalid_timeout_mode.chord     (LST-28, aggregate)
tests/golden/errors/wait_timeout_missing_duration.chord      (LST-29)
tests/golden/errors/parallel_lowercase_strategy_all.chord    (AI-1 / finding G3)
tests/golden/errors/parallel_parenthesised_quorum.chord      (finding G4: QUORUM(2) not adopted)
```

## Explicitly not done

- No movement or renaming of any existing fixture.
- No change to `chord-sanity`, `chord/tools/chord_sanity.py`, grammar, parser, AST, EffectiveIR,
  runtime, System Probe or the XM8 manifest.
- No golden re-baselining.
# D4 — New and Reused Chord Fixture Corpus

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Every new fixture was verified against the canonical parser before and after authoring
(positives parse; negatives reject). Full-file inventory in D1; post-change scan counts in D7.

## New positive fixtures (F-A)

### `tests/fixtures/concurrency/wait_timeout.chord`
Level-S wait timeout authoring (RC-WS4-6 accepted forms): `> wait FanA timeout 500ms continue`,
`> wait FanB timeout 1s partial`, `> wait FanC timeout 1s freeze`, plus the multi-target form
`> wait FanA, FanD timeout 500ms continue` — over four Level-S parallel marker stages.
Evidence lineage: LST-03/04/05 + LST-04 multi-target variant.

### `tests/fixtures/concurrency/aggregate_timeout.chord`
Level-S aggregate timeout authoring ×3: `> aggregate timeout 500ms continue`,
`> aggregate timeout 1s partial`, `> aggregate timeout 1s freeze`, with parallel workers.
Evidence lineage: LST-06/07/08.

### `tests/fixtures/concurrency/parallel_join_strategies.chord`
Join-strategy authoring at Level-I: `strategy first` (with `timeout 1s continue`),
`strategy any`, `strategy named`, `strategy quorum_2` (with `timeout 15s continue`).
Evidence lineage: STG-02..04, P4-03..P4-06. ALL is represented corpus-wide as the documented
default (absent strategy); `strategy all` is parser-refused (negative fixture below).

### `tests/fixtures/runtime/plugins/system_probe_reference.chord`
Canonical System Probe references — all four WS-1 probe operations with their evidenced
invocation signatures and `provider_id: "probe@0.1.0"`:
`system_name(provider_id: …)`, `greet(value: "Calum", provider_id: …)`,
`read_fixture(provider_id: …)`, `delayed_echo(identifier: …, delay: 0.1, provider_id: …)`.
Signatures copied verbatim from WS-1 Phase-4 evidence
(`tests/unit/test_ws1_phase4_canonical_execution.py`, `test_ws4_probe_conformance.py` `decho()`).

## New negative fixtures (F-B, `// @expect_parse_error`)

| File | Locked refusal | Evidence |
|---|---|---|
| `wait_invalid_timeout_duration.chord` | `> wait Fan timeout abc continue` rejected | LST-27 |
| `wait_invalid_timeout_mode.chord` | `> wait Fan timeout 1s yolo` rejected | LST-28 |
| `aggregate_invalid_timeout_mode.chord` | `> aggregate timeout 1s yolo` rejected | LST-28 |
| `wait_timeout_missing_duration.chord` | `> wait Fan timeout continue` (mode without duration) rejected | LST-29 |
| `parallel_lowercase_strategy_all.chord` | `strategy all` rejected — `all` is a reserved token; ALL is authored as the absent-strategy default | STG evidence, AI-1, finding G3 |
| `parallel_parenthesised_quorum.chord` | `strategy quorum(2)` rejected — QUORUM(2) not adopted; `quorum_<n>` convention authoritative | Strategy determination, finding G4 |

These lock the accepted grammar surface **from below**: a future parser rebuild that loosens any of
these refusals turns `chord-sanity-all` red via `UnexpectedSuccess` (demonstrated, D2 §5).

## Reused corpus (no modification)

All 85 pre-change files are reused unmodified, including the established WS-4 set
(`parallel_timeout.chord` carries the Level-I timeout ×3 coverage; `barrier.chord` and
`parallel_strategy.chord` carry supported-with-limitation coverage — see D6) and the WS-1 surface
(`golden/invocations`, `golden/tool_anchor`, persona fixtures).
# D5 — Language-to-Fixture Traceability Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Commission §7 families mapped to concrete corpus fixtures. "R-lvl" is the realisation level
recorded for the capability (R4 = runtime-realised per WS-4 closure / RC-WS4-6 acceptance).

| Family | Required coverage | Corpus fixtures | R-lvl |
|---|---|---|---|
| Basic execution | valid scena + stage composition | `golden/simple`, `golden/multi_stage`, `scena/minimal`, `scena/full`, `minor/minimal_assembly` | R4 (WS-1) |
| Providers | provider identity + references | `scena/providers`, `golden/host_style` | R4 (WS-1) |
| Tools | zero-arg + parameterised invocation | `golden/invocations`, `golden/tool_anchor` | R4 (WS-1) |
| Plugins | canonical System Probe references | **NEW** `runtime/plugins/system_probe_reference` (+ reused persona/WS-1 fixtures) | R4 (WS-1, probe ops) |
| Sequential | ordered stage execution | `golden/multi_stage`, `testdata/assembly_demo` | R4 |
| Parallel Level-I | actions, fan-out, timeout ×3 | `concurrency/parallel_actions`, `concurrency/parallel_fanout`, `concurrency/parallel_timeout`, `concurrency/full` | R4 (WS-4) |
| Parallel Level-S | marker stages, deferral | `concurrency/parallel_fanout`, `concurrency/full`, all `wait_*` fixtures | R4 (WS-4) |
| Strategies — ALL | default absent-strategy form | `concurrency/parallel_fanout`, `concurrency/wait_join`; refusal locked by **NEW** `golden/errors/parallel_lowercase_strategy_all` | R4 |
| Strategies — FIRST | `strategy first` | **NEW** `concurrency/parallel_join_strategies` | R4 |
| Strategies — ANY | `strategy any` | **NEW** `concurrency/parallel_join_strategies` | R4 |
| Strategies — NAMED | Level-S via wait target set; Level-I `strategy named` | `concurrency/wait_join` (Level-S), **NEW** `concurrency/parallel_join_strategies` (Level-I, runtime-loud limitation) | R4 (Level-S); Level-I materialises, runtime-loud |
| Strategies — QUORUM | `strategy quorum_<n>` | **NEW** `concurrency/parallel_join_strategies` (`quorum_2`); refusal locked by **NEW** `golden/errors/parallel_parenthesised_quorum` | R4 |
| Coordination — wait | bare + target sets | `concurrency/wait_join`, `concurrency/full` | R4 |
| Coordination — aggregate | bare | `concurrency/aggregate`, `concurrency/full` | R4 |
| Coordination — dependency | goto/entry-stage ordering | all scena fixtures (goto chains, `entry_stage`) | R4 |
| Timeout — continue | Level-I and Level-S | `concurrency/parallel_timeout` (L-I), `concurrency/full` (L-I), **NEW** `concurrency/wait_timeout`, `concurrency/aggregate_timeout` (L-S) | R4 |
| Timeout — partial | Level-I and Level-S | `concurrency/parallel_timeout`, `concurrency/full` (L-I), **NEW** `concurrency/wait_timeout`, `concurrency/aggregate_timeout` (L-S) | R4 (corrective WS4-C) |
| Timeout — freeze | Level-I and Level-S | same as partial row | R4 (corrective WS4-C) |
| Governance | authored restrictions | `scena/allow_deny`, `scena/safety`, `golden/governance`, P4-11 governance path in probe conformance | R4 |
| Determinism | existing valid deterministic declarations | `concurrency/deterministic`, `concurrency/barrier` (Seal stage) | R4 (default deterministic aggregation; authored `> deterministic` standalone — RC-WS4-1 limitation preserved) |
| Unsupported constructs | structurally valid, explicit runtime limitation | `concurrency/barrier` (materialisation-loud), `concurrency/parallel_strategy` (`fanout`/`race` parse; runtime-closed vocabulary), `concurrency/parallel_join_strategies` (Level-I named runtime-loud) | limitation recorded |
| Parser negatives (corpus-added dimension) | accepted surface locked from below | **NEW** six marked files in `golden/errors/` + reused `parse_error.chord`, `expansions/invalid/invalid_category.chord` | — |

## Notes

- **Level-S FIRST/ANY/QUORUM authorability:** the wait/aggregate qualifiers carry no strategy
  qualifier in the accepted grammar (verified by parse attempt; commission §5.3 forbade general
  multi-qualifier composition). Level-S join strategy vocabulary is therefore represented by the
  documented forms: ALL = default, NAMED = wait target set. This matches the WS-4 strategy
  determination and is not a corpus gap.
- **`concurrency/parallel_strategy.chord`** (`strategy fanout` / `strategy race`): pre-existing
  fixture, preserved unmodified. The identifiers parse (ScenaStrategyQualifier accepts any
  Identifier) but `fanout`/`race` are outside the runtime closed vocabulary
  (`all/first/any/named/quorum_<n>`), so the stages are runtime-loud. Recorded as a
  supported-with-limitation fixture; not weakened, not deleted.
- A sanity pass proves **structural language conformance only** (parse → AST → IR → EffectiveIR →
  raise round-trip). Runtime realisation claims link to executable evidence in D6.
# D6 — Fixture-to-Runtime Evidence Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Every runtime-realisation claim in D5 links to executable conformance evidence. A fixture passing
`chord-sanity-all` proves structural conformance only; the runtime rows below carry the realisation
evidence (Commission §7 "Important distinction").

| Corpus fixture (family) | Runtime conformance evidence | Realisation |
|---|---|---|
| `concurrency/parallel_actions`, `parallel_fanout` | `tests/unit/test_ws4_probe_conformance.py` P4-02 (overlap timing), L-FANOUT-I/S loop tests | R4 |
| `concurrency/wait_join` (bare wait, named set) | P4-05 `test_p405_named_join_via_wait_completes_after_required`; STG `test_stg_named_wait_chain` | R4 (NAMED Level-S) |
| `concurrency/parallel_timeout` (Level-I timeout ×3) | P4-07 continue deadline; T3-01..16 partial/freeze family (`runtime.join` consumers) | R4 (WS4-C corrective) |
| **NEW** `concurrency/wait_timeout` (Level-S wait timeout ×3 + multi-target) | `tests/unit/test_lst_level_s_timeout.py` LST-19/20/21 (continue/partial/freeze behaviour), LST-22 (no late mutation), LST-23 (host clamp), LST-25 (deterministic repeat) | R4 (RC-WS4-6) |
| **NEW** `concurrency/aggregate_timeout` (Level-S aggregate timeout ×3) | LST-20 aggregate partial expiry, LST-21 aggregate freeze explicit failure, LST-16 canonical aggregate freeze authoring | R4 (RC-WS4-6) |
| **NEW** `concurrency/parallel_join_strategies` (first/any/named/quorum_2) | STG-02 (`any`), STG-03 (`first`), STG-04 (`named` carriage), P4-06 quorum; runtime-loud rows below | R4 (Level-I) |
| `concurrency/aggregate` (bare aggregate) | P4-03 aggregate locus (ALL) | R4 |
| `concurrency/barrier` | materialisation refusal `scena.materialisation.unsupported_barrier_qualifier` (WS4-L-ADMIT dispositions); loudness asserted in `test_ws1_semantic_fidelity_x1a.py::TestWS4BarrierLoudnessX1A` | supported-with-limitation |
| `concurrency/deterministic` | deterministic aggregation keyed by participant identity (coordinator); authored-`> deterministic` standalone — RC-WS4-1 limitation preserved | R4 (default deterministic core) |
| **NEW** `runtime/plugins/system_probe_reference` | probe operations executed in `test_ws1_phase4_canonical_execution.py` (SP03/SP04 rows for `system_name`/`read_fixture`; greet/delayed_echo rows) and `test_ws4_probe_conformance.py` (P4 harness over real probe subprocesses) | R4 (WS-1) |
| `golden/invocations`, `golden/tool_anchor` | WS-1 semantic fidelity + round-trip families (`test_ws1_semantic_fidelity_x1a.py`, `test_roundtrip_g2b.py`) | R4 |
| **NEW** negatives (`golden/errors/wait_invalid_timeout_*`, `aggregate_invalid_timeout_mode`, `wait_timeout_missing_duration`, `parallel_lowercase_strategy_all`, `parallel_parenthesised_quorum`) | LST-27/28/29 (`_assert_parse_error` rows), STG `test_stg_strategy_all_is_unauthorable_parse_gap`; plus the sanity `UnexpectedSuccess` guard (D2 §5) | parser-refused (locked) |
| reused `golden/errors/parse_error.chord`, `expansions/invalid/invalid_category.chord` | sanity expected-failure mechanism (marked) | parser-refused (locked) |

## Semantic-negative protection pointers (outside sanity depth — recorded, not silently skipped)

| Negative class | Invalidity layer | Protection found |
|---|---|---|
| `fixtures/scena/invalid/*` (12) | domain validation (resources, ingress, registry, run) | dedicated scena validation tests (`test_scena_*` families); not parser-change-sensitive |
| `fixtures/chorus/invalid/*` (3) | assembly-reference / routing validation | chorus routing tests; not parser-change-sensitive |
| `fixtures/expansions/invalid/*` (3 unmarked) | expansion validation | expansion test families; `invalid_category.chord` additionally marked (sanity-protected) |
| `fixtures/mvp/dark/governance_metadata_error.chord` | governance metadata validation | governance validation tests; not parser-change-sensitive |
| `golden/errors/ir_error.chord`, `validation_error.chord` | historical lowering/validation negatives | **No enforcing mechanism found in the sanity scope** — markers inert, files parse and lower. Recorded as an honest gap (D2 §6.3); not weakened or falsely marked. |

## Runtime-loud rows inside positive fixtures (recorded limitations, preserved unmodified)

- `concurrency/parallel_join_strategies.chord` → Level-I `strategy named` materialises but refuses
  loudly at runtime (`runtime.join.named_required_set_unresolvable`, P4-05 evidence).
- `concurrency/parallel_strategy.chord` → `strategy fanout` / `strategy race` parse but are outside
  the runtime closed vocabulary (fail-closed `parse_strategy`).
- `concurrency/barrier.chord` → `> barrier` REJECTED-LOUD at materialisation.
# D7 — Sanity Execution Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Command (established invocation, unmodified): `.venv/bin/python scripts/chord_sanity tests`
(Batch K/M/P precedent; there is no registered `chord-sanity-all` binary — recorded as a limitation in D10 and D2 §4.)

## 1. Execution results

| Run | Evidence | Files scanned | Passed | Failed | Status |
|---|---|---|---|---|---|
| Pre-change baseline | `sanity-pre-change.json` / `.log` | 85 | 85 | 0 | pass |
| Post-change | `sanity-post-change.json` / `.log` | 95 | 95 | 0 | pass |
| Repeat run (FC-16) | `sanity-post-change-repeat.json` | 95 | 95 | 0 | pass |

- Delta: +10 files (4 positive F-A/F-C fixtures, 6 marked negative F-B fixtures), all fully attributed in D4.
- Repeatability: the repeat run JSON is byte-identical in summary to the post-change run (same 95/95 counts, empty failure list, status `pass`).

## 2. Discovery completeness (FC-01, FC-13 — no silent skips)

- Total `.chord` files under `tests/`: **95** (verified via `find tests -name '*.chord' | wc -l`).
- Files scanned by sanity: **95**. Discovered = evaluated = scanned; **no fixture was silently skipped**.
- The scan is recursive over `tests/`, matching the corpus layout chosen in D3 (no new scan-root requirement).
- Expansion-only files are skipped by the command after parse+lower verification (documented behaviour, D2 §3); their parse/lower results still appear in the scan output — this is command classification, not silent omission.

## 3. Expected-failure classification (FC-12)

Eight corpus files carry the `// @expect_parse_error` marker and are enforced by the sanity command:

| # | File | Refusal class |
|---|---|---|
| 1 | `tests/golden/errors/parse_error.chord` | existing baseline negative |
| 2 | `tests/fixtures/expansions/invalid/invalid_category.chord` | existing baseline negative |
| 3 | `tests/golden/errors/wait_invalid_timeout_duration.chord` | **NEW** — LST-27 |
| 4 | `tests/golden/errors/wait_invalid_timeout_mode.chord` | **NEW** — LST-28 |
| 5 | `tests/golden/errors/aggregate_invalid_timeout_mode.chord` | **NEW** — LST-28 |
| 6 | `tests/golden/errors/wait_timeout_missing_duration.chord` | **NEW** — LST-29 |
| 7 | `tests/golden/errors/parallel_lowercase_strategy_all.chord` | **NEW** — AI-1 lowercase `all` |
| 8 | `tests/golden/errors/parallel_parenthesised_quorum.chord` | **NEW** — QUORUM(2) not adopted |

Behaviour: a marked file that still fails parsing counts as a **pass** (expected failure confirmed); a marked file that parses produces an `UnexpectedSuccess` failure and a non-zero exit — the corpus therefore fails loudly if a parser change loosens the grammar. This is the two-way guard the Authority required ("invalid must stay invalid, valid must stay valid").

Guard demonstration (isolated copies, corpus untouched):

- `guard-demo-case1.log` — marked negative still fails parse → sanity reports ✓ (pass).
- `guard-demo-case2.log` — same file given valid content → sanity reports `UnexpectedSuccess`, exit non-zero.

## 4. Per-file results

Per-file pass/fail lines are preserved verbatim in `sanity-post-change.log` (110 lines, 95 file entries + report header). All 95 report `✓`; no failure block appears in any run.

## 5. Verification of the specific acceptance criteria exercised here

- **FC-01** all 95 intended files discovered. **FC-02** all positive fixtures parse. **FC-12** negative fixtures separated by marker and enforced. **FC-13** 95 scanned = 95 on disk. **FC-16** repeat run identical. FC-03..FC-06 depth evidence is recorded in D2 (sanity executes parse → AST → IR → EffectiveIR → raise → re-parse → re-lower → structural compare); FC-07..FC-11, FC-14, FC-15 are evidenced in D4/D5/D6/D8.
# D8 — Regression and Preservation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

## 1. Scope of change

New files only (10 fixtures). No grammar, parser, AST, EffectiveIR, runtime, System Probe, sanity-command or manifest modification (Commission §12; FC-14). All changes are additive.

## 2. Regression evidence

### 2.1 Targeted suite (post-fixture-addition)

57 tests passed, 0 failures — covering the fixture-consuming and lowering-adjacent families touched by the corpus additions (fixture inventory/classification, concurrency fixture parsing, round-trip and golden families).

### 2.2 Full equivalence to the accepted baseline

| Suite | Result | Attribution |
|---|---|---|
| Full unit suite (`tests/unit`) | 10,145 passed, 12 skipped, 0 failures | 10,136 accepted baseline + 33 LST (RC-WS4-6) |
| WS-4 probe conformance (`tests/unit/test_ws4_probe_conformance.py`) | 24 passed | unchanged from WS-4 closure baseline |
| **Total** | **10,169 = 10,136 + 33** | fully attributed; **zero failures, zero unexplained deltas** |

The full-suite equivalence to the RC-WS4-6 acceptance baseline demonstrates that fixture addition caused no regression (FC-09, FC-11, Gate FC-G5). No test was weakened, skipped or re-baselined to achieve this.

## 3. Pinned-surface preservation (Commission §8)

All eight RC-WS4-6 baseline digests re-verified unchanged after fixture additions:

| Surface | Digest (SHA-256, leading) | Status |
|---|---|---|
| `chord/grammar/Chord.g4` (generated from the rebuild script's grammar-text source) | `caf62473…` | unchanged |
| `spec/chord.ebnf` | `ef4d6566…` | unchanged |
| `chord/parser/ast.py` | `d466f393…` | unchanged |
| `chord/ir/builder.py` | `0a0dc79b…` | unchanged |
| `chord/parser/generated/ChordParser.py` (PINNED) | `6345a102…` | unchanged |
| `chord/parser/generated/ChordVisitor.py` (PINNED) | `87f3a29e…` | unchanged |
| `chord/parser/generated/ChordLexer.py` (PINNED) | `cfc9c0c6…` | unchanged |
| XM8 lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`) | `c29c6aeb…` (post-freeze `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`) | unchanged |

Full digests recorded in D9 for the future-rebuild baseline.

## 4. Conclusion

The fixture corpus was established entirely additively. All regression suites remain green against the fully-attributed accepted baseline, and every pinned surface is byte-identical to the RC-WS4-6 acceptance state.
# D9 — Future Parser-Rebuild Baseline Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

This record fixes the regression baseline that any future Chord parser regeneration MUST preserve and be validated against (Commission §8; Gate FC-G7).

## 1. Pinned-language baseline digests (SHA-256)

| # | Surface | Digest |
|---|---|---|
| 1 | `chord/grammar/Chord.g4` (generated from the rebuild script's grammar-text source) | `caf62473f0275960d6069c7063b7485afa427d7fc378826dfeb08e19ccbdeb1d` |
| 2 | `spec/chord.ebnf` | `ef4d6566e27d5654043922c20cf7034af85a720f21a81e6a384c0ba11b6c92cf` |
| 3 | `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` |
| 4 | `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` |
| 5 | `chord/parser/generated/ChordParser.py` (PINNED) | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` |
| 6 | `chord/parser/generated/ChordVisitor.py` (PINNED) | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` |
| 7 | `chord/parser/generated/ChordLexer.py` (PINNED) | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` |
| 8 | `tests/fixtures/mvp/lockdown_manifest.json` | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` |

All eight digests were verified against the on-disk files at the time of this record (D8 §3) and correspond to the RC-WS4-6 acceptance / five-surface re-freeze state (commit `c725cceb`).

## 2. Fixture-corpus baseline

- **95 `.chord` files** under `tests/` scanned by the sanity invocation (see D7): 95/95 pass, 0 failures.
- Composition: 85 pre-existing files + 10 corpus additions (4 positive in `tests/fixtures/`, 6 marked negatives in `tests/golden/errors/`) — inventory in D1/D4, manifest in `FIXTURE-MANIFEST-01.md`.
- **8 marked expected-failure files** (`// @expect_parse_error`): listed in D7 §3.

## 3. Mandatory rebuild discipline (for any future parser regeneration)

1. **Pre-rebuild:** run `.venv/bin/python scripts/chord_sanity tests` and record the result (baseline: 95/95 pass). Record the D9 §1 digests.
2. **Rebuild:** use only the canonical `scripts/rebuild_chord_parser.sh` entry point (G4-first discipline per RC-WS4-6; see that commission's D2 inspection report).
3. **Post-rebuild sanity gate:** re-run the sanity invocation. Required outcomes:
   - All 87 positive/structural fixtures still pass (valid stays valid).
   - **All 8 marked negatives remain failing.** Any `UnexpectedSuccess` (marked file now parses) means the grammar was loosened — **STOP** and return for Authority disposition (Commission §13 stop-condition discipline).
   - Any positive fixture newly failing means the grammar was tightened or carriage broken — STOP.
4. **Preservation gate:** re-verify the D9 §1 digests; generated-file deltas must be attributable solely to the authorised grammar amendment; `chord/parser/ast.py` manual behaviour must survive regeneration per the RC-WS4-6 AST preservation acceptance gate (Commission §12 of that disposition).
5. **Regression gate:** targeted fixture families, then the full unit suite must remain at the fully-attributed green baseline (zero failures, zero unexplained deltas).
6. **Record:** a rebuild report with pre/post digests, sanity results, per-file deltas and regression results, filed under the governing commission's work directory.

## 4. Notes

- `tests/golden/errors/` is consumed only by the sanity scan; no harness auto-discovers it, so marked additions there are safe (D2 §6).
- The sanity command's EffectiveIR comparison is a simplified structural snapshot; Level-S timeout field fidelity remains proven by the LST-11..16 pytest family, not by sanity (D2 §5). The rebuild discipline therefore requires both gates (sanity + pytest) — neither alone is sufficient.
- The baseline manifest digest is the post-freeze value from `RC-WS4-6-XM8-REFREEZE-EXECUTION-RECORD-01.md`; the lockdown suite must remain green against it.
