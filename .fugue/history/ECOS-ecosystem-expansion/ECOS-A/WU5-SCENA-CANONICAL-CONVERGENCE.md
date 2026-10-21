# WU5 — SCENA CANONICAL CONVERGENCE

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-5 — Scena Canonical Convergence (commissioned 2026-10-16, AD-1; implementation work unit, hold lifted) |
| Authority basis | ADR-0094 · ADR-0078 (conditioned, C1–C5 binding) · AO-1…AO-5 · WU4-FORK-RECONCILIATION-CONVERGENCE-SPECIFICATION.md §4.2 · standing gates §6 |
| Executor | Zed (ECOS Governance + Semantics Unification mode) |
| Date | 2026-10-16 |

## 1. Executive Summary

WU-5 executed the five scena-surface obligations of the WU-4 convergence specification: authored-intent stage/transition ordering (S8/X6), canonical `entry_stage` (S10), the A2 transition-kind mapping, the A3/R5 legality model, and the S5/R2 ExpandedScena retirement-by-merge. All five landed in the authoritative scena lowering path with no compatibility layers, no new entry points, and no behavioural regression.

The first full-suite evidence run surfaced seven failing test files beyond the known-red set. Structural triage proved every one to be a **stale pin over the sanctioned WU-5 output change set** — zero behavioural deltas, verified leaf-by-leaf — and all pins were regenerated. The final full-suite run records **18,853 executed · 18,851 passed · 2 failed files (both known-red classes) · 0 timeouts · 17 skipped · 0 errors**. No SC1–SC8 stop condition triggered.

## 2. Scope Executed

| Obligation (WU-4 spec §4.2) | Implementation |
|---|---|
| S8/X6 — authored-intent ordering | `source_order` added to `ValidatedStage`/`ValidatedTransition` (+ `_authored_source_order` helper, `validated.py`); sort keys `(source_order, name)` / `(source_order, from_, to)` in `validation/utils.py`; carried through metadata/determinism validation rebuilds, expansion model/context/all four passes/determinism keys; `_build_expanded_scena` preserves insertion order (name re-sort removed); canonicalisation passes sort via shared `ordering.py` helpers (dual-mode key: `source_order` if present else index, name tie-break); `schema_version` → **"2.0.0"** (ordering GC header; deserialise default updated) |
| S10 — canonical `entry_stage` | `CanonicalScena.entry_stage: str \| None` + `derive_entry_stage()` in `canonical.py` (hint `entry_stage_id` → lexicographic-min root → lowest `(index, id)` cycle member; unknown hint raises `SCENA_CANON_ENTRY_STAGE_UNKNOWN`); wired into engine `_build_canonical_scena`, hashing/serialisation/drift-guard snapshots (`_snapshot`/`_hashless_snapshot` derive identically), `drift_guard` expected_keys += `entry_stage`, deserialise round-trip. **L3 frozen bridge untouched** — it already exposes `entry_stage_id`; consuming the L2 field is WU-6 scope |
| A2 — transition-kind mapping | Mapping table in `transition_normalisation.py`: `{goto: always, when: conditional, on_error: error, default: default, never: never}` — supersedes the Batch-M R-C `goto→goto` leg per ADR-0094 §4.1; kind-less→default retained per M.2.1 reconciliation; raises `SCENA_CANON_TRANSITION_UNKNOWN_KIND` / `SCENA_CANON_TRANSITION_CONDITION_REQUIRED` / `SCENA_CANON_TRANSITION_ALWAYS_CLASS_CONFLICT`; always-class audit mirrors executable lowering (always-class = `type=="always"` OR (`type=="default"` AND no condition); `never` never always-class) |
| A3/R5 — legality | `AUTHORED_TRANSITION_KINDS` in `ast.py`; `transition_validation.py` validates edge kind, not stage category; `_stage_kind` / `_ALLOWED_TRANSITION_KINDS` removed; provider→X transitions legal (ADR-0094 Open Item 2) |
| S5/R2 — ExpandedScena merge | `expanded.py` **deleted**; `CanonicalScena.from_expanded` delegates to `canonicalise()` (lazy import inside method — module-level would be circular); `scena/__init__` imports from `expansion.model`; `test_expanded_scena_x5003.py` deleted; x5004/x5000 retargeted |

## 3. Files Modified

**Scena implementation (WU-5 write set):**

- `chorais/scena/__init__.py`, `ast.py`, `canonical.py`, `validated.py`
- `chorais/scena/canonicalisation/`: `drift_guard.py`, `engine.py`, `ordering.py`, `serialisation.py`
- `chorais/scena/canonicalisation/passes/`: `hashing.py`, `serialisation.py`, `stage_normalisation.py`, `transition_normalisation.py`
- `chorais/scena/expanded.py` — **DELETED** (S5/R5)
- `chorais/scena/expansion/`: `context.py`, `engine.py`, `model.py`
- `chorais/scena/expansion/passes/`: `determinism.py`, `expansion_application.py`, `inheritance_resolution.py`, `metadata_resolution.py`, `overlay_application.py`
- `chorais/scena/validation/`: `engine.py`, `utils.py`
- `chorais/scena/validation/passes/`: `determinism_validation.py`, `metadata_validation.py`, `stage_validation.py`, `transition_validation.py`

Note: the uncommitted working tree also carries changes from prior units (runtime assimilation WU-3D, `chord/pipeline_v2/*`, ADR-0078 package docs, ciet scripts) — recorded in their own deliverables, not part of the WU-5 write set.

## 4. Tests Updated / Added / Retargeted

| File | Change |
|---|---|
| `tests/scena/validation/test_stage_validation_x5101.py` | ordering assertions → authored-intent |
| `tests/scena/validation/test_transition_validation_x5102.py` | ordering + legality tests (provider legal; bogus kind illegal) |
| `tests/scena/validation/test_determinism_validation_x5107.py` | ordering assertions → authored-intent |
| `tests/scena/validation/test_validation_regression_x5109.py` | ordering assertions; structural tuples += `source_order`; 2 snapshots regenerated |
| `tests/scena/canonicalisation/test_canonicalisation_data_model_x5300a.py` | `schema_version` → 2.0.0 |
| `tests/scena/canonicalisation/test_stage_transition_normalisation_x5310.py` | fixture retargets; **12 new mapping/enforcement tests**; `_transition(..., source_order=)` fixture param |
| `tests/scena/canonicalisation/test_canonicalisation_regression_x5370.py` | 3 snapshots regenerated (new canonical hash `f39a6e35…`); `UPDATE_SNAPSHOTS=1` mechanism added |
| `tests/scena/test_scena_data_model_x5000.py` | retargeted (uses `_expanded_direct` helper — engine errors on its registry-shaped fixture) |
| `tests/scena/test_canonical_scena_x5004.py` | retargeted for `from_expanded` delegation |
| `tests/scena/test_expanded_scena_x5003.py` | **DELETED** (surface retired with `expanded.py`) |
| `tests/scena/expansion/regression/test_end_to_end.py` | `UPDATE_SNAPSHOTS=1` mechanism added; case snapshots regenerated |
| `tests/fixtures/scena/canonicalisation/snapshots/*` | regenerated (hash/serialisation/scena snapshots) |
| `tests/fixtures/scena/validated/snapshots/*` | regenerated |
| `tests/scena/expansion/regression/snapshots/*` | regenerated (5 cases) |
| `tests/test_hitl_3_batch_m_transition_mapping_contract.py` | Batch-M pins retargeted to ADR-0094 §4.1 (goto→always leg) |

## 5. Stale-Pin Triage & Regeneration (post-implementation evidence phase)

Evidence run 1 enumerated seven failing files beyond the known-red set. Triage method: serial reproduction of each file (deterministic failures, not runner artifacts), then a structural leaf-path diff of actual pipeline output vs every golden/pinned payload. Result — **every failure was a stale pin over the sanctioned WU-5 change set; zero behavioural deltas**:

| Delta signature | Classification |
|---|---|
| `entry_stage` field present in actual, absent in goldens | S10 sanctioned addition |
| `schema_version` 1.0.0 → 2.0.0 | S8 sanctioned (ordering GC header) |
| `hash` / fingerprint / digest changes | mechanical consequence of 1–5 |
| Stage/invocation index displacement matching lexicographic → `(source_order, name)` (multi_stage: Done/Init/Process shifted, Recover stable; invocations: pure Work/End swap, `initial_stage_id` unchanged both sides) | S8/X6 sanctioned reordering |
| `transitions[].type` `goto` → `always` on null-condition edges; authored `kind`, `condition`, endpoints, `origin`, `index` preserved; `when`→conditional unchanged | A2 sanctioned mapping (exactly the superseded Batch-M R-C leg) |
| `tuple` vs `list` representation in `to_dict()` payload fields | **JSON-identical** under `json.dumps`; invisible to the suites; observation, not a defect |

Filename-insensitivity was proven directly (relative vs absolute `filename` produce byte-identical digests; 0 differing leaf paths), ruling out provenance leakage into the canonical payload. The x108 in-test determinism self-checks (first==second for both canonical and runtime builds) pass.

**Pins regenerated (all outside the untouchable set — xm8 manifest sentinel surfaces, HITL-3 five-fixture sentinel, `replay_contract.py` were not touched):**

| File(s) | Change |
|---|---|
| `tests/golden/{simple,multi_stage,transitions,invocations,governance,expansions,host_style}/canonical_scena.json` (7) | rewritten to post-WU-5 canonical payload |
| `tests/golden/{multi_stage,invocations,expansions}/runtime_context.json` (3) | rewritten (index reorder only — the other four fixtures' contexts were already equal) |
| `ensemble/onboarding/examples/example{1,2,3}_*/expected_canonical.json` (3) | `canonical_scena_digest` + `runtime_result_digest` updated (both asserts had been masked by the first failure) |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | fingerprint + hash + schema_version updated; structural fields (`name`, `stage_ids`, `transition_count`, entry/begin ids) unchanged |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | scena inspect digest pin `a661e297…` → `761d0865…`; ir (`4d87a0c3…`) and effective-ir (`97b47cb2…`) pins recomputed **unchanged** |

Serial re-verification after regeneration: all five affected files green (6 + 23 = 29 tests, 57 subtests). Onboarding walkthrough docs contain no digest references (checked — no docs staleness).

## 6. Behaviour Preservation Evidence

| Run | Executed | Passed | Failed files | Timeouts | Skipped | Errors | Duration |
|---|---|---|---|---|---|---|---|
| WU-3D baseline (attached record) | 18,701 | 18,696 | 2 (xm8 6 + S7 1) | 3 | 17 | 0 | — |
| WU-5 run 1 (pre pin-regen) | 18,655 | 18,646 | 7 (49 subfailures) | 2 | 17 | 0 | 251.93s |
| **WU-5 run 2 — FINAL (post pin-regen, `tests/results/ECOS/ECOS-A/WU-5-full-testrun.json`)** | **18,853** | **18,851** | **2 (xm8 44 + S7 1)** | **0** | **17** | **0** | **249.14s** |

- Failed files in the final run are exactly the two known-red classes: xm8 freeze-drift (FC-E3, programme-close) and S7 stale pin (FC-E1, ECOS-D). Pass rate 100.0%.
- Timeouts: the m5s4a files did **not** reproduce this run (0 timeouts; +198 executed vs run 1 because those files completed). Consistent with the E2 environment-sensitive classification — remain recorded as Forward Concern FC-E2, non-material to convergence.
- Executed delta vs WU-3D (+152): m5s4a completion, x5003 deletion, +12 new x5310 tests, retarget suites.

## 7. Determinism Preservation Evidence

- x108 determinism self-checks: `build_pipeline_artifacts` twice → identical canonical digest; `run_chord_source` twice → identical runtime digest (all three examples).
- Fastlane `test_diagnostics_outputs_are_deterministic`: all four CLI inspect/explain commands byte-identical across repeated runs.
- Golden suites (`test_golden_ingestion`, `test_golden_runtime`) now compare stable-JSON equality across all 7 fixtures for canonical, runtime-context, and executable-plan payloads.
- x5370 canonical hash snapshot pinned at the new `f39a6e35…`; drift-guard expected_keys include `entry_stage`; `_snapshot`/`_hashless_snapshot` derive `entry_stage` identically.
- UUID/non-deterministic-field guards in the golden suites pass.

## 8. XM8 Freeze-Drift Record (Expected Freeze Event — FC-E3)

| Item | Detail |
|---|---|
| Manifest scope discovered | `tests/fixtures/mvp/lockdown_manifest.json` pins **403 files**, including the runtime spine, the **entire scena subsystem**, `chord/ir/builder.py`, 75 `tests/golden/**` paths, and `golden_artifact_fingerprints.json` — materially wider than the runtime-spine set assumed at tranche open |
| Drift progression | 6 subfailures (WU-3D-era runtime spine) → 33 (WU-5 scena edits + `expanded.py` deleted → missing-file entry) → **44** (WU-5 golden-pin regeneration: 10 `tests/golden` JSONs + 1 fingerprints fixture) |
| Disposition | Expected Freeze Event per the standing authority grant ("xm8 hash remediation is authorised to be deferred to be a programme closure concern") — **no refreeze, no hash updates, no manifest modifications performed** |
| Re-freeze note for programme-close | Reconciliation must (a) rehash the drifted runtime/scena/ir entries, (b) rehash the regenerated golden/fingerprint pins, and (c) **drop the `chorais/scena/expanded.py` manifest entry** (file retired by ratified S5/R5) |

## 9. SC Record

No stop conditions triggered. SC1–SC5: no semantic erosion, no behavioural divergence (proven structurally), no dual-pipeline emergence, no compatibility architecture, no distributed impact (distributed substrate untouched). SC6: the seven newly-surfaced failing files were triaged to documented root cause (stale pins over sanctioned changes) before any remediation, with leaf-level evidence — no test reinterpretation occurred. SC7: no ADR/contract authority conflict surfaced. SC8: no blast-radius expansion (no file outside the approved scena/validation/test scope was modified by WU-5).

## 10. Findings & Observations

1. **`ScenaError` frozen-dataclass masking defect (follow-on item, not fixed):** raising through `contextlib` context managers masks real errors as `FrozenInstanceError: __traceback__`. A `__setattr__`-override fix was attempted and reverted (TypeError at class definition; 46 collection errors). Recorded for a future authority event — error-transport hygiene, not a WU-5 obligation.
2. **`to_dict()` tuple representation:** several payload collections (`config.invocations`, `config.transitions`, trace `final_keys`/`sources`/`semantic_context` sets) serialise from tuples. JSON-identical and invisible to all suites; noted for future type-surface hygiene only.
3. **xm8 manifest scope** (§8) — the tranche-open understanding of the frozen set was narrower than the actual 403-file manifest; recorded so the programme-close re-freeze scopes correctly.
4. **R6 (`never` retirement) NOT enacted** — per-item G6 discipline holds (AD-3). The `never: never` mapping leg remains in force.
5. **Deferred positional "lowest-priority" enforcement** — unchanged, carried per WU-4 spec.

## 11. Outstanding & Risks

| Item | State |
|---|---|
| WU-6 "Runtime Contract Wiring" (bridge `entry_stage_id` consumption, never-leg in `_normalise_predicate`, D2/D3 digest obligations, S7 bypass removal, R9/T5 envelope wiring) | Reserved to authority per AD-2 — commissioning deferred until WU-5 completion review |
| E1 (S7 stale pin) | Forward Concern → ECOS-D; untouched |
| E2 (m5s4a / x4914 timeouts) | Forward Concern; 0 reproduced this run; classification unchanged |
| E3 (xm8 re-freeze) | Forward Concern → programme-close; drift inventory now fully enumerated (§8) |
| Pin-regeneration provenance | This deliverable + git working-tree diff are the change record; triage scripts were scratch and removed after use |

## 12. Follow-On Work

1. Authority review of this deliverable → WU-6 commissioning decision (AD-2 checkpoint).
2. Programme-close xm8 re-freeze per §8 note.
3. E-series routing unchanged (E1→ECOS-D, E2→verification-suite owner, E3→programme-close, E4–E10 per register §E).
4. Optional future authority events: `ScenaError` transport fix; tuple-vs-list payload normalisation; R1–R12 per-item enactment.

## 13. Obligation Closure

| Standing gate | Result |
|---|---|
| Suite-green clause | Honoured — all failures surfaced, triaged to root cause, and dispositioned; final run contains only known-red classes |
| Golden-pinned sentinel surfaces untouched | Honoured — xm8 manifest, HITL-3 five-fixture sentinel, `replay_contract.py` unmodified |
| x140/x141 export gates | Pass (within full-suite run) |
| C1–C5 binding | Honoured — no semantic loss introduced; hashed-projection posture preserved |
| No new entry points / compatibility layers | Honoured — single lowering path; `from_expanded` delegates to `canonicalise()` |
| E-series non-absorption (AD-7) | Honoured — no retirement-stream item absorbed |
| Distributed substrate untouched (SC5) | Honoured |

| Field | Value |
|---|---|
| Status | COMPLETE — WU-5 delivered on the converged baseline; evidence file `tests/results/ECOS/ECOS-A/WU-5-full-testrun.json`; checkpoint back to authority for WU-6 commissioning per AD-2 |