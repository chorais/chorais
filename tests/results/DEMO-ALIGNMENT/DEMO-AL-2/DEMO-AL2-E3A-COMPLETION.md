# DEMO-AL2 E-3A Completion Record

**Work Item:** E-3A (Chord Visualise Truthfulness)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-COMPOSITE-01-A1 (E-3A execution authority; FM-M7 completion delegation)
**Date:** 2026-11-24

---

## 1. Purpose

Record the execution of E3A-W1 through E3A-W4, the AC-E3A-1 through
AC-E3A-5 acceptance assessment, and the FM-M7 delegated completion
determination for the chord visualiser truthfulness correction.

## 2. Defect Reproduced (Before-Evidence)

`chord visualise tests/fixtures/breakthrough/sky_blue.chord` produced:

```text
graph LR
    %% Scena Visualization
```

with **exit 0** — a successful render containing zero nodes. The fixture's
stage graph is an assembly graph lowered at runtime by
`lower_assembly_stages` (`chord/bootstrap/assembly_lowering.py:396`); the
visualiser rendered effective-IR stages only, which are empty for
assembly-shaped scenas. Show-without-prove on the headline developer-journey
surface, exactly as found by the authority.

## 3. Work Item Execution

### E3A-W1 — Canonical execution-plan rendering

New default `.chord` view: `generate_execution_plan_mermaid`
(`chord/cli_helpers/visualiser.py`), rendered through the CLI dispatch in
`chord/cli.py::_handle_visualise`.

Single-sourcing (P1/AC-E3A-5) — the visualiser contains **no lowering logic
of its own**:

- the plan is the output of `chord_to_scena` (`chord/bootstrap/chord_to_scena.py:275`) — the same frozen parse → IR → validate → expand → canonicalise → `lower_assembly_stages` chain `run_chord_source` consumes (`chord/bootstrap/run_chord.py:625`);
- the identical host-style no-stages condition applies, using the execution pathway's own `_synthesize_default_stages` imported from `chord.bootstrap.run_chord` (run_chord.py:558, condition at :663) — not reimplemented;
- an AST-level import guard test (`test_no_local_lowering_imports`) permanently prevents `lower_assembly_stages` from entering the visualiser module.

The diagram is labelled `Execution Plan (canonical, via chord_to_scena
lowering) — plan only, not an execution record` (DA-P1: no execution-success
claim).

### E3A-W2 — Meaningful `--type` behaviour

| `--type` | `.chord` input | `.json` input |
|---|---|---|
| `plan` (new default) | canonical execution plan | loud `[error]` exit 1 |
| `auto` | canonical execution plan | auto-detected artifact view |
| `scena` | structural effective-IR view, header relabelled `Scena View (effective IR, structural — not the execution plan)`; zero-stage scenas fail loudly | scena artifact view |
| `ir` | loud `[error]` exit 1 ("applies to exported JSON artifacts only") | IR artifact view |
| `runtime` | loud `[error]` exit 1 (same message) | runtime artifact view |

Silent equivalence is eliminated: no two reachable views render the same
bytes, and unsupported combinations fail loudly rather than falling through.

### E3A-W3 — Zero-node render protection

- `ensure_render_has_nodes` guard applied to every render path (plan view, scena view, JSON artifact views);
- the scena view raises `ChordVisualiseError` for zero-stage scenas — the original defect path now fails `[error]` exit 1;
- `chord/cli.py` normalises all render failures to `[error]` + exit 1 (P3).

### E3A-W4 — Pinned breakthrough-fixture goldens

`tests/fixtures/breakthrough/sky_blue.visualise-plan.golden.mmd` pins the
exact canonical plan render for `sky_blue.chord`. The golden test fails with
regeneration instructions if the lowering pathway evolves — intended
divergence detection (XM8 discipline): visualisation drift becomes a loud
pin break, never a silent lie.

## 4. P4 Provenance Labelling

Stage provenance is rendered explicitly and styled distinctly:

| Origin | Label | Style |
|---|---|---|
| assembly lowering scaffold (`source_name == "assembly_lowering"`) | `[synthesised scaffold]` | dashed grey |
| host-style default synthesis (`source_type == "bootstrap_default"`) | `[synthesised default]` | dashed grey |
| lowered authored node (`source_type == "expansion"`) | `[lowered]` | green |
| authored stage (`source_type == "ast"`) | `[authored]` | blue |
| other origins | `[origin: <type>]` | blue |

## 5. Acceptance Criteria Assessment

| Criterion | Status | Evidence |
|---|---|---|
| AC-E3A-1 — breakthrough fixture renders the lowered execution graph | **PASS** | plan renders `stage_Start → stage_ask_ollama → stage_End` with `[lowered]` label; `TestACE3A1BreakthroughRendersLoweredGraph` (6 tests) |
| AC-E3A-2 — every supported mode distinct or fails loudly | **PASS** | `TestACE3A2DistinctOrLoudViews` (5 tests): plan ≠ scena; `ir`/`runtime` on `.chord` exit 1; `plan` on `.json` exit 1; assembly-shaped scena view raises |
| AC-E3A-3 — successful zero-node output impossible | **PASS** | `TestACE3A3ZeroNodeImpossible` (3 tests) + guard applied to all render paths |
| AC-E3A-4 — golden suites protect against drift | **PASS** | `TestACE3A4GoldenPinned` (2 tests): byte-exact golden match for both breakthrough fixtures |
| AC-E3A-5 — visualiser and execution pathways single-sourced | **PASS** | `TestACE3A5SingleSourced` (2 tests): canonical-mutation spy proves the render derives from `chord_to_scena` output; AST import guard forbids local lowering |

## 6. Test Evidence

Targeted runs (2026-11-24, venv):

```text
tests/unit/test_chord_visualise_execution_plan_e3a.py   18 passed
tests/unit/test_hitl_1_batch_a.py                       30 passed  (existing visualiser/generator pins intact)
tests/unit/test_cli_hydration_x5b.py + observability/golden visualiser suites   50 passed
tests/unit/test_cli_output_x27.py, test_cli_output_wrapper_x55f_p2.py,
  test_cli_run_chord_x5410e.py, test_cli_chord_runner_x27.py,
  test_phase8b_cli_versioning.py                        100 passed
```

Total: 198 passed, 0 failed.

## 7. Known Side Effects (measured, accepted)

Full-repo scan (211 `.chord` files excluding `build/`, `archive/`, `.venv`):

- 89 render successfully under the new default plan view;
- 122 fail loudly — the default view is now exactly as strict as `chord run`'s ingestion gate (verified: the refusal for `standard_library/personas/core/analyst/1.0.0/analyst.chord` is substance-identical to `chord run`'s). Of the 122, the population is deliberately-invalid fixtures, error-corpus files, template fragments, and standalone library definitions that `chord run` also refuses. This is truthful behaviour, not a regression.

**Behaviour-change delta (rendered before, refuse now): exactly 10 files.**
Six are deliberately-invalid fixtures (`typo_stage.chord`,
`chorus/invalid/*`, `scena/invalid/*` ×3, `golden/errors/validation_error.chord`);
four are validation-gated fixtures (`scena/full.chord`, `scena/registry.chord`,
`persona_hydration_scena.chord`, `test_inheritance.chord`). Two of the ten
retain the `--type scena` authoring aid; the remaining eight fail loudly in
both views. None are demonstration or operator-facing sources. The headline
breakthrough fixture renders truthfully.

## 8. Truthfulness Assessment

- The plan view renders the graph that **would** execute; it claims no execution occurred ("not an execution record" is stated in the diagram header).
- Zero-node success is structurally impossible (guard + generator-level checks).
- Ingestion failures are `[error]` + exit 1, never diagrams (AP-1 discipline preserved).
- `sky_blue_unknown_model.chord` renders the identical plan to `sky_blue.chord`: the model-refusal is an execution-time concern (FAT-2 fail-closed), not a plan-shape concern — rendering the same plan is truthful.

## 9. Exception Triggers Review

- No new capability introduced (representation only).
- No new route introduced.
- No truthfulness conflict remains.
- No AL:4 scope change.
- No new lowering implementation introduced (AST-guarded).

FM-M7 delegated completion applies.

## 10. Completion Determination

Under FM-M7 delegated completion authority
(AD-DEMO-AL2-COMPOSITE-01-A1 §8):

```text
E-3A = COMPLETE
```

All acceptance criteria AC-E3A-1 through AC-E3A-5 recorded PASS; binding
principles P1–P4 implemented and tested; no truthfulness regressions
observed (198 targeted tests green).
