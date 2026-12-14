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
