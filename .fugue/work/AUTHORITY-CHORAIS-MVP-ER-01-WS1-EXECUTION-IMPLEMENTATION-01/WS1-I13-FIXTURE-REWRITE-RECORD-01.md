# WS1-I13-FIXTURE-REWRITE-RECORD-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu
Recorded by: Zed (Executor)
Date: 2026-12-12
Authorisation: WS1-SCOPE-CONSISTENCY-RECORD-01 §4 item I-13; WS1-OPENING-VERIFICATION-01 §5 (A3-3)
Constraint: ST-11 (no silent reclassification) — every leaf delta attributed before overwrite

## Step (a): Golden `runtime_result.json` × 6 — COMPLETE

Staging: generated to `/tmp/ws1-golden-stage/` via
`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/gen_runtime_result_6.py`
(recipe identical to `tests/test_golden_runtime.py:86-94`, filename = relative
`tests/golden/<fixture>/input.chord`). Each staged file diffed against pinned
and every leaf delta attributed BEFORE in-place write.

### Delta classes observed (exhaustive)

1. **3b loudness (mandated, Class B, `chorais/runtime/stage_executor.py`):**
   `runtime.stage.invocations_unexecuted` diagnostic in
   `accumulated_outputs.__last_error__` and `canonical_errors`. The runtime
   loop never saw an error `StageResult` from an invocation-bearing custom
   stage at baseline because of the silent-success defect this change
   eliminates.
2. **Stage status success → error:** direct consequence of the 3b
   `StageResult(status="error")` — stage_metrics, stage_status_counts,
   stage_executor/runtime_loop trace events.
3. **Downstream routing/termination differences:** pre-existing router
   semantics in `chord/bootstrap/run_chord.py` (UNMODIFIED — I-4 pending,
   A2 authority not yet exercised):
   - No outgoing transitions → `terminate_success`/`normal_no_transitions`
     (`run_chord.py:311-312`, evaluated before the error guard).
   - Outgoing transitions + error result → error guard →
     `terminate_error`/`unhandled_error` (`run_chord.py:319-335`,
     "Bootstrap routing refused to progress after error stage result").
   The guard never fired at baseline solely because the 3b-defect stages
   reported success.

No 3a/4a/5a/1b/2a/1d leaf deltas appear in any of the six files. This is
correct: at baseline every fixture's tool invocation was silently not
executed (`tool_invocations: 0` throughout), so no argument carriage,
provider extraction, binding, metadata, serialisation or entry_stage deltas
can appear in runtime results.

### Per-file attribution

| Fixture | Failing stage | Composition | Baseline behaviour | New behaviour | Attribution |
|---|---|---|---|---|---|
| simple | stage_Start | lone `tool bootstrap(mode: "safe")` | silent no-op success; run `terminated/normal_no_transitions` | stage error recorded loudly; run-level termination UNCHANGED (`normal_no_transitions`) | 3b only |
| multi_stage | stage_Init | `tool setup(env:"prod")` + `goto Process` | silent no-op → Process → `precedence_conflict` | `invocations_unexecuted` at Init → `unhandled_error`; Process never reached | 3b × pre-existing error guard; all deltas downstream |
| transitions | stage_A | `tool a()` + `goto B` | silent walk A→B→C → `normal_no_transitions` | error at A → `unhandled_error` | 3b × pre-existing error guard; downstream only |
| invocations | stage_Work | `tool call_api(...)` + `memory write(...)` + `goto End` (2 invocations) | silent no-op → End | error at Work (invocation_count 2) → `unhandled_error` | 3b × pre-existing error guard; downstream only |
| governance | stage_Guarded | lone `tool check()` under `@policy(strict)` | silent no-op success | stage error recorded loudly; run-level termination UNCHANGED | 3b only |
| expansions | stage_Source | `tool transform(mode:"expand")` + `goto Sink` | silent no-op → Sink | error at Source → `unhandled_error` | 3b × pre-existing error guard; downstream only |

### Recorded prediction correction

The opening attribution plan predicted 3a/4a/5a argument-carriage deltas for
`simple`. Actual materialisation keeps a bare `stage X { tool Y(...) }` as an
invocation-bearing **custom** stage per the authorised Phase-1 J.3 decision
(`chorais/scena/ast.py:374-382`: stage kind comes from the explicit
`stage_type` anchor only, never inferred from invocation kinds). Dispatchable
tool stages arise only from explicit anchors (`stage X: tool`), as exercised
by the additive `tool_anchor` fixture. The prediction was wrong; the behaviour
is the authorised 1b/J.3 rule. `simple`'s delta is 3b-only.

### Recorded limitation (fold into D2 evidence)

**Run-level status for single-stage no-transition compositions:** for
`simple` and `governance`, the run terminates `normal_no_transitions` with
top-level `status: "terminated"` even though the sole stage errored. This is
the pre-existing no-transitions router path (`run_chord.py:311-312`) ordering
ahead of the error guard. Loudness is preserved (the error is present in
`canonical_errors` and `__last_error__`, and stage status is `error`);
this is NOT a silent success. Correcting the ordering would require
modification of `chord/bootstrap/run_chord.py` beyond the A2
workspace-adapter injection scope (§4.3), so it is NOT done. Recorded as a
known behaviour limitation of the ratified architecture; referred for
subsequent workstream consideration if the Authority wishes run-level status
to reflect stage errors in no-transition compositions.

### Validation after write

`pytest tests/test_golden_runtime.py tests/test_golden_ingestion.py -q`
→ **6 passed, 48 subtests passed** (was 6 failed / 6 passed / 42 subtests).

## Step (b): ensemble/onboarding expected_canonical runtime_result_digest pins — COMPLETE

Targets: `ensemble/onboarding/examples/example{1,2,3}_*/expected_canonical.json`.
Only `runtime_result_digest` updated; `canonical_scena_digest` pins UNTOUCHED
(and their assertions pass, confirming scena-level output is unchanged —
ECOS-A WU-6 precedent).

Attribution method: baseline runtime results computed in a fresh worktree at
HEAD `5ddbb88c` (`/tmp/chorais-baseline-er01`, `sys.path`-directed) and diffed
against current-tree results for each example:

- **example1_basic:** 3b error at `stage_Start` (`tool` + `goto Done`) →
  pre-existing error guard → `unhandled_error`; all deltas downstream.
- **example2_provider_persona:** 3b error at `stage_ResolveProvider` →
  `unhandled_error`; `stage_ResolvePersona`/`stage_Execute` never reached at
  runtime (declarative custom stages — no persona dispatch, per standing
  exclusions).
- **example3_scena_library:** 3b error at `stage_Source` (`tool transform` +
  `goto Sink`) → `unhandled_error`; all deltas downstream.

Exhaustive code check: the ONLY diagnostic code present in all three new
runtime results is `runtime.stage.invocations_unexecuted` (6 occurrences).
No provider, binding, tool_ids or other diagnostic classes appear.

New digests cross-verified independently from the dumped runtime results
(sha256 of `json.dumps(payload, sort_keys=True, separators=(",", ":"))`)
and matched the test-reported values exactly:

- example1_basic: `0cb88ba8d71f3818865054303f6c62aba706fc85a1f9487bb8124e59cf2d94cc`
- example2_provider_persona: `f070a567aec407dd5f12ef2c15ccc473a031e72b367d51d6e30627c3fa5d7863`
- example3_scena_library: `747d3f231ef76667db1203bb4ae5e9db683072d624637c00ef2a8bfc19c69373`

Validation: `pytest tests/mvp/onboarding/test_onboarding_golden_x108.py -q`
→ **3 passed** (was 3 failed).

## Step (c): ecos_hello replay digest pins — COMPLETE

Consumer: `tests/ecos_hello/test_ecos_hello_consumer.py::test_eh06_deterministic_replay`
(1 failed, 6 passed). Target scena `tests/ecos_hello/scena/hello_world.scena`:
`stage Greet { tool hello-world(mode: "greet") / goto Done }` — composite
custom stage with 1 invocation.

Attribution: identical class to steps (a)/(b) — baseline silently no-op'd
Greet, walked to Done, terminated `normal_no_transitions`; the 3b change now
errors Greet and the pre-existing error guard (`chord/bootstrap/run_chord.py:319-335`,
UNMODIFIED) terminates `unhandled_error`. The replay hash covers the runtime
result, hence the drift.

Determinism verified: the test's internal two-run equality assertion
(`replay_hashes[0] == replay_hashes[1]`) PASSED before the pinned-digest
comparison failed; both runs produced
`4091787b17ec3de8badcee9cefb1fefd7da3e99ffdc7e5def491fc12cf96b6a3`.

Updated (digest only, no record semantics changed):
- `tests/ecos_hello/expected/replay_digest.txt`
- `tests/ecos_hello/records/EH-06-replay-record.json`
  (`expected_replay_digest` + both `pipeline_replay_hashes` entries)

`lowered_scena.yaml` pin untouched (its assertion passes — lowering output
unchanged).

Validation: `pytest tests/ecos_hello/test_ecos_hello_consumer.py -q` →
**7 passed**.

## Step (d): X.10 ×2 + x5410c expectation updates — COMPLETE

### D-1: `tests/unit/test_query_propagation_x10.py::test_run_chord_file_accepts_query_kwarg`

**Decision: accept mandated loud behaviour (no fixture re-authoring).**
Rationale: the test's purpose is query-kwarg acceptance through the stack,
not tool semantics. Re-authoring `full.chord`'s stages to tool anchors
(`stage X: tool`) would entangle query carriage with live intrinsic-tool
dispatch and ripple across all other `full.chord` consumers — out of batch
scope. Update: assert `status == 'error'`, `termination_reason ==
'unhandled_error'`, and that the canonical error codes are exactly
`{runtime.stage.invocations_unexecuted}` (proving the failure is mandated
stage loudness, not query rejection — original purpose preserved).

### D-2: `tests/unit/test_query_propagation_x10.py::test_full_fixture_execution_with_query`

**Decision: accept mandated loud behaviour (same rationale as D-1).**
Structural assertions (result/trace present) retained; status expectation
updated to the loud error with the same code-equality assertion.

### D-3: `tests/unit/test_run_chord_x5410c.py::test_run_chord_source_multi_stage`

**Decision: accept mandated loud behaviour (no source re-authoring).**
`_multi_stage_source()` mirrors the golden `multi_stage` composition (Init:
tool+goto, Process: tool+when); recorded attribution identical. Structural
coverage preserved (`total_stages_executed >= 1`). Related tests in the same
file still pass unchanged because their compositions have no outgoing
transitions (`_one_stage_source`, `_source_with_tool_and_memory`) — the
pre-existing no-transitions router path (`chord/bootstrap/run_chord.py:311-312`)
orders ahead of the error guard, so they terminate `normal_no_transitions`;
their stage-level errors remain loud via `canonical_errors`/`__last_error__`
(recorded limitation: run-level status for no-transition compositions — see
step (a)).

Validation: `pytest tests/unit/test_query_propagation_x10.py
tests/unit/test_run_chord_x5410c.py -q` → **29 passed**.

## Step (e): xm7 `test_golden_pipeline_variants_execute` — COMPLETE (I-13 amendment)

Discovered during mvp-suite validation: baseline worktree
(`/tmp/chorais-baseline-er01`, HEAD `5ddbb88c`) confirms this test PASSED at
baseline (the only baseline mvp failure in xm7 is
`test_mvp_golden_fingerprints_match` — pre-existing, out of scope, left
failing per recorded baseline). The batch-caused failure is the same 3b
loudness class:

- `expansions` subtest: status error ≠ recorded `terminated` — 3b stage
  error at Source × pre-existing error guard → `unhandled_error`.
- `multi_stage` subtest: status error ≠ recorded `precedence_conflict`.
  `precedence_conflict` is reachable only via the silent no-op at Init
  (stage progresses to Process where the conflict fires); with mandated 3b
  the Init stage errors first → `unhandled_error`, Process never reached.

Updated test: `simple`/`governance` assert `terminated` (no-transitions
router path, recorded limitation as in step (a)); `expansions` and
`multi_stage` assert `status == 'error'` / `termination_reason ==
'unhandled_error'` with rationale comments. No fixture content changed.

Validation: xm7 returns to exactly its **1 pre-existing failure**
(`test_mvp_golden_fingerprints_match`); all other xm7 tests pass.

## Step (f): x107 docs-gallery expectation updates — COMPLETE

Population: `tests/mvp/examples/test_examples_golden_x107.py`, 14 subfails
across two tests (7 of 8 gallery examples × 2 tests). Baseline worktree
confirms ZERO failures at HEAD `5ddbb88c` — the entire population is
batch-caused.

**Decision: accept mandated loudness in the tests; NO docs-example
re-authoring.** The gallery sources are user-facing documentation content;
docs semantics belong to docs governance, outside this batch's scope (same
rationale as D-1/D-2/D-3). The examples remain as-authored; the tests now
assert the mandated behaviour with explicit attribution.

### F-1..F-7 per-example attribution (3b class, exhaustive)

Each failing example contains tool+goto composite custom stages; under the
mandated 3b rule the invocation-bearing stage reports
`StageResult(status="error")` with `runtime.stage.invocations_unexecuted`.
Verified empirically per example (CLI probe): canonical error codes are
EXACTLY `{runtime.stage.invocations_unexecuted}` in every case, `stderr` is
empty, and payload determinism holds modulo the sanctioned identity fields
(`execution_id`, `namespace`, `trace_id`).

| ID | Example | Invocation-bearing stages (tool markers) | New CLI outcome | Attribution |
|---|---|---|---|---|
| F-1 | x107.language.basic_syntax | 2 | exit 1, envelope `runtime.error`, status error/unhandled_error | 3b × pre-existing error guard |
| F-2 | x107.language.governance_transitions | 4 | exit 1, `runtime.error` | 3b × error guard |
| F-3 | x107.providers.provider_selection_workflow | 3 | exit 1, `runtime.error` | 3b × error guard |
| F-4 | x107.personas.persona_compatibility_workflow | 3 | exit 1, `runtime.error` | 3b × error guard |
| F-5 | x107.scena_library.template_two_stage | 2 | exit 1, `runtime.error` | 3b × error guard |
| F-6 | x107.cli.cli_pipeline_walkthrough | 2 | exit 1, `runtime.error` | 3b × error guard |
| F-7 | x107.lsp.lsp_editor_workflow | 3 | exit 1, `runtime.error` | 3b × error guard |

**Passing 8th example — `x107.scena_library.macro_strict_guard` (F-8,
no test change needed):** exit 0, envelope `runtime.success`, status
`terminated`/`normal_no_transitions` — the no-transitions router path
(`chord/bootstrap/run_chord.py:311-312`, terminate_success evaluated before
the error guard). Its single invocation marker still records the mandated
`runtime.stage.invocations_unexecuted` diagnostic loudly in
`canonical_errors`/`__last_error__`, so loudness is preserved; run-level
status stays `terminated` — the same **recorded limitation** as golden
`simple`/`governance` and x5410c single-stage sources (step (a)). Not a
silent success: the diagnostic is present and attributable.

### Payload-shape finding (recorded)

The `chorais run` CLI emits a NATOS envelope, not the bare canonical dict:
top-level `envelope_type` (`runtime.success` / `runtime.error`),
`envelope_version`, `execution_id`, `namespace`, `trace_id`, `source_file`,
with the canonical runtime result nested under `runtime_result` (status,
termination_reason, canonical_errors, accumulated_outputs, trace, ...).
Error runs exit 1 with empty stderr. The CLI test now keys its assertions
on `envelope_type` and asserts loudness against the nested
`runtime_result.canonical_errors`.

### Test updates

- `test_all_example_sources_execute_deterministically`: explicit
  `EXPECTED_EXEC_STATUS` map (7 × error, macro_strict_guard × terminated,
  with rationale comment); error examples additionally assert canonical
  error codes EXACTLY `{runtime.stage.invocations_unexecuted}` (loudness
  attribution); digest determinism assertion unchanged and passing.
- `test_cli_run_is_deterministic_for_all_examples`: exit code 0 only for
  `runtime.success` envelopes, 1 for `runtime.error`; stderr must remain
  empty; error envelopes must carry status `error` and codes exactly
  `{runtime.stage.invocations_unexecuted}`; success envelopes must carry
  status `terminated`; determinism modulo identity fields preserved
  (verified empirically for all 8 examples before writing).

Validation: `pytest tests/mvp/examples/test_examples_golden_x107.py -q`
→ **7 passed, 24 subtests passed**.

## Batch finalisation — COMPLETE

All six batch steps (a)–(f) are complete. Summary:

- **Suite validation:** full unit suite 9858 passed, 12 skipped, 0 failed;
  golden 6/48 subtests; onboarding x108 3; ecos_hello 7; X.10+x5410c 29;
  xm7 back to exactly its 1 pre-existing failure
  (`test_mvp_golden_fingerprints_match`); `tests/mvp` residual population
  = **14 failed**: 13 XM8 lockdown subfails (3 authorised Phase-1 pinned +
  4 pre-existing at baseline + 6 batch golden rewrites — see
  WS1-FREEZE-DIGEST-LEDGER §I-13/§2) + 1 pre-existing xm7 fingerprints.
  No other mvp failure remains.
- **XM8 decomposition for the consolidated re-freeze request:** 3
  authorised pinned modifications (I-6/I-7/I-10) + 6 batch golden rewrites
  (I-13) + 4 pre-existing stale entries (repair, not modification).
  Manifest itself untouched.
- **Batch scope discipline held:** no fixture input re-authoring, no docs
  example re-authoring; every expectation update is a recorded item with
  per-leaf/per-example attribution BEFORE change (ST-11). All 14
  expectation updates trace to the single mandated 3b loudness class or
  its pre-existing router consequences.

### Recorded limitation 1b — scena `memory{}` shape vs `memory_scopes` (D2 evidence)

**Class-1b finding (recorded limitation, NOT normalised):** authored scena
`memory {}` declarations are slot-keyed in the scena AST materialisation,
while `chorais/runtime/context_builder.py` consumes scope-keyed memory
declarations via `scena_metadata["memory_scopes"]` and validates
`memory write(...)` invocations against declared scopes (auto-discovering
scopes from stage invocations at `context_builder.py:243`). The two shapes
are not reconciled by WS-1.

Evidence: grep-verified — NO golden fixture, ensemble example or docs
source authors a scena `memory {}` block (`memory {` absent from
`tests/golden/` and `ensemble/`); the only memory usage in the golden
population is `memory write(scope: "log", value: "done")`
(`tests/golden/invocations/input.chord:17`), which rides the
invocation-scope pathway and is unaffected. The 1b merge gating (I-6
amendment) means `memory_scopes` metadata only carries for inline-stage
compositions, and no accepted composition declares a scena `memory{}`
block, so no fixture or expectation is affected.

Disposition: **do NOT normalise** the two shapes in WS-1 — persistent
memory semantics are reserved for later workstreams (EBC-1 §5 deferred
list). Recorded here for consumption by D2 (Semantic Fidelity
Implementation Report); any reconciliation belongs to the persistent
memory workstream under separate authority.


