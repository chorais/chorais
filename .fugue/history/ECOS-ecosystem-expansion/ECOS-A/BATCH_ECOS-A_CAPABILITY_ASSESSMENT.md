# BATCH Capability Assessment — ECOS-A (Post-Reconciliation, Pre-Closure)

| Field | Value |
|---|---|
| Artefact class | Tranche Record — `BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` (batch assessment; **explicitly NOT a numbered work unit**) |
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification (DECOR-ECOS.1) |
| Commissioned by | Authority directive, twenty-second checkpoint, 2026-10-19 (`session-log.md` L733–741): assessment is **the final evidence input to the tranche-close decision**; all closure/ratification acts held pending completion |
| Scope source | `reconciliation-report.md` §13 (five capability areas · strategic objectives · unresolved capability questions) |
| Executed | 2026-10-19 — read-only verification plus evidence citations, under governance-core discipline |
| Status | COMPLETE — evidence posture recorded below; **no closure, certification, or ratification act is taken or recorded here**; ECOS-A remains ACTIVE; closure/ratification remain held for authority |

---

## 1. Executive Summary

The commissioned capability assessment is complete. Fresh evidence was obtained on 2026-10-19 (repeatable static sweeps, a full-suite run, a CLI presence check, an archive census) and combined with recorded tranche evidence at specific locators.

Assessment outcome per commissioned area:

| # | Capability area | Posture |
|---|---|---|
| 1 | Executed-path determinism & CDC | **Evidenced** — lossless digest chain wired into the executed advance (WU-6); provenance excluded from canonical identity (WU-8); zero wall-clock leakage into hashed identity surfaces (WU-9 O5); fresh suite corroboration |
| 2 | Single-pipeline / single-authority property post-retirement | **Evidenced (fresh-verified)** — zero prohibited patterns, zero live v2 imports, one entry point, one lowering authority, one execution authority, re-verified 2026-10-19 |
| 3 | Suite-green posture under the known-red baseline | **Evidenced (fresh-verified)** — 18,454/18,456 passed, 0 timeouts, 0 errors; failures are the exact, fully-attributed known-red pair; baseline matches RET-1 exactly |
| 4 | Converged scena semantics behavioural surface | **Evidenced** — WU-5 obligations landed and accepted (AD-9); behaviour-preservation evidence (WU-8); all scena/golden suites green in the fresh run |
| 5 | Retirement boundary integrity | **Evidenced (fresh-verified)** — archive estate 51 .py files intact and excluded from collection and execution; XM8 manifest-drop files absent as recorded; Q8 discharge packages on record |

Strategic objectives: O1's tranche-level evidence posture is present; formal O1 satisfaction is claimable at ECOS-A closure per the completion model's AC1 pattern and remains an authority act. ECOS-B (O2) is NOT OPENED; the baseline inputs it would inherit are enumerated. Unresolved capability questions (XM8 at programme close; restored CLI commands; dormant-estate honesty) each carry a recorded owner and none evidences an executed-path capability gap.

**Verdict (§13): the tranche's capability story is coherent with its recorded work-unit story. No capability gap was found that evidence ties to the executed path.** This assessment supplies the final evidence input to the tranche-close decision; the decision itself remains the authority's. Confidence 93 — HIGH (arithmetic §12; decoupling rule stated).

---

## 2. Commissioning Basis and Scope

- **Commissioning record:** twenty-second checkpoint, 2026-10-19 (`session-log.md` L733–741): no further ECOS-A work units; `BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` commissioned as a batch assessment artefact (not a numbered work unit); treated as the final evidence input to the tranche-close decision; closure/ratification held pending completion.
- **Scope definition:** `reconciliation-report.md` §13 (L354–375), which recommended this assessment covering:
  1. *Capability areas* — (a) executed-path determinism & CDC posture; (b) single-pipeline/single-authority property post-retirement; (c) suite-green posture under the known-red baseline; (d) converged scena semantics behavioural surface; (e) retirement boundary integrity.
  2. *Strategic objectives* — ECOS-A outcome locus against `programme-completion-model.md` §2 (O1); readiness of successor ECOS-B to consume the converged baseline.
  3. *Unresolved capability questions* — XM8 reconciliation execution at programme close; operational status of restored CLI commands (`validate`, `governance analyze`) post-retirement; dormant-estate honesty at capability level.
- **Discipline:** per reconciliation §13, no capability conclusions were generated *by the reconciliation*; this assessment generates them, restricted to assessment evidence, with every claim cited to a path + locator, Facts and Inferences separated, and no closure status recorded anywhere.

---

## 3. Method and Fresh Evidence Obtained (2026-10-19)

All fresh evidence below was obtained on 2026-10-19 by read-only, repeatable commands. No code, test, manifest, ADR, or archive file was modified.

| # | Evidence | Command / locator | Result |
|---|---|---|---|
| E1 | Prohibited-pattern sweep | `grep -rEn "v2_wrapper\|v2_adapter\|v2_bridge\|legacy_forwarder\|temporary_alias" chord/ chorais/ tests/` | **0 matches** |
| E2a | Live v2 import census | `grep -rnE "^\s*(from\|import)\s+.*(pipeline_v2\|runtime_loop_v2\|sealing_v2\|distributed_hooks_v2\|recovery_v2)" chord/ chorais/ tests/ --include="*.py"` | **0 matches** — zero live imports |
| E2b | v2 string census (broader) | `grep -rn "pipeline_v2\|runtime_loop_v2\|sealing_v2\|distributed_hooks_v2\|recovery_v2" chord/ chorais/ --include="*.py"` | 7 hits, **all docstring/history references**, none imports: `chord/ir/types.py:127–128`, `chorais/runtime/canonical.py:5`, `chorais/runtime/error_registry.py:5`, `chorais/cli/debug_cli.py:236`, `chorais/cli/chord_runner.py:171`, `chorais/persona/ir_surface.py:3` |
| E3 | Authority locators | `grep -n "def run_chord_source" chord/bootstrap/run_chord.py`; `ls chord/lowering/`; `grep -rn "class DefaultRuntimeLoop" chorais/` | `run_chord_source` at `chord/bootstrap/run_chord.py:584` (sole entry; recorded locator 583 drifted by one line, see F-2) · `chord/lowering/` = `inheritance_inspector.py`, `inheritance_sanity.py`, `scena_merge.py`, `scena_provenance.py` · `DefaultRuntimeLoop` at `chorais/runtime/runtime_loop.py:164` |
| E4 | Full-suite run | `chord-test-all --json --only-failures --output tests/results/ECOS/ECOS-A/BATCH-capability-assessment-testrun.json` (238.1 s) | 1,239 files discovered · **18,456 executed · 18,454 passed · 2 failed · 0 timeouts · 17 skipped · 0 errors · 100.0% pass rate** — failures are the exact known-red pair (XM8 77-ledger; S7 stale pin), see §6 |
| E5 | Archive census | `find archive/retired -name "*.py" …` + per-directory breakdown; `grep -n "norecursedirs" pyproject.toml` | 51 .py files: **21 production** (`archive/retired/chorais/runtime/` 10 = runtime v2 spine; `archive/retired/chorais/scena/` 1 = `compiled.py`; `archive/retired/chord/pipeline_v2/` 10 = the v2 package) + **30 test files**; `pyproject.toml:38` `norecursedirs` includes `archive` |
| E6 | XM8 manifest-drop absence | `ls chorais/scena/expanded.py chorais/scena/compiled.py` | Both **absent** from the working tree — consistent with the recorded programme-close-owned manifest reconciliation (E3 / RET-1 row) |
| E7 | CLI presence check (help-level) | `chorais --help`; `chorais validate --help`; `chorais governance analyze --help` | `validate` and `governance analyze` subcommands **present and argparse-parsing** in the installed CLI; both appear in the `chorais` usage line |
| E8 | Dormant-estate fresh line counts | `wc -l chorais/runtime/orchestration_surface.py`; `wc -l chorais/orchestrator/*.py chorais/execution/orchestrator/*.py` | L9 monolith `chorais/runtime/orchestration_surface.py` = **27,276 ln** · X.4.8 orchestrator pipeline estate = **3,118 ln** (see §10 Q3, F-3) |

Recorded evidence cited below is verified present at the cited locators in `session-log.md` (ECOS-A tranche log) and the referenced deliverables.

---

## 4. Capability Area 1 — Executed-Path Determinism & CDC Posture

**Facts (recorded):**

- The canonical digest-chain state transition family is `chorais/runtime/state_transition.py` — lossless (predicate kind/expression/raw + priority + topology), assimilated by WU-3D and bound onto the converged baseline by WU-4 (`session-log.md` L240, L328).
- WU-6 wired the lossless digest chain into the executed state advance: entry-state snapshot + lossless transition records; mutable accumulation adapter-internal and never hashed; **D2** — predicate kind/expression/raw + priority present in every executed-path transition vector, with verified envelope `transition_graph_hash`; **D3** — executed ordering digests hash authored-order derivation, verified conformant (`session-log.md` L391–392; deliverable `WU6-RUNTIME-CONTRACT-WIRING.md` with the D2/D3 digest-surface evidence table).
- ADR-0078 ratified conditioned on C1–C5 with digest posture **option (b)** — erasure-free carriers, then digest-over-v2; dual L1 digests not adopted (`session-log.md` L313).
- WU-8: provenance is evidence carriage, **not canonical form** — excluded from `to_dict()`/`serialise()`/`structure_hash()`/`compute_hash()`; canonical hash and all canonical goldens byte-identical (x5004, golden_ingestion, golden_runtime green); provenance digests deterministic (x8c1 suite) (`session-log.md` L487–491).
- WU-9 O5 determinism evidence: clock inventory across three stacks (RuntimeClock logical-tick = live authority; orchestrator SystemClock/FixedClock dormant-pipeline; governor wall-timestamps metadata-only); hash-input audit found **zero time material** in scena_hash/registry_hash/_graph_id/chorus-canonical/MetadataCanonical payloads; monolith's sole `datetime` token is the `_IMPURE_GATING_TOKENS` purity gate; **no wall-clock leak found; CDC CI-2 upheld** (`session-log.md` L644).

**Facts (fresh, 2026-10-19):**

- The full-suite run (E4) is green across the golden/determinism/digest surfaces — 0 errors and no failures beyond the known-red pair, which are both attributed to freeze-manifest and CLI-test concerns, not digest behaviour (§6).

**Assessment:** the executed path's determinism posture is evidenced: hashed identity surfaces draw time material only from the logical tick, the lossless digest chain is wired into the executed advance with predicate/priority material present, provenance is excluded from canonical identity, and ADR-0078's digest conditions are implemented and evidenced on the executed path. No fresh contradiction was found. *(The O5 audit itself is recorded evidence from the WU-9 run; the fresh suite corroborates that the surfaces it covers remain green.)*

---

## 5. Capability Area 2 — Single-Pipeline / Single-Authority Property Post-Retirement

**Facts (fresh-verified, 2026-10-19):**

- **Zero prohibited compatibility patterns** anywhere under `chord/`, `chorais/`, `tests/` (E1).
- **Zero live imports** of `pipeline_v2`, `runtime_loop_v2`, `sealing_v2`, `distributed_hooks_v2`, `recovery_v2` (E2a). The broader string census returns only 7 docstring/history references (E2b) — documentation of retired machinery, not executable dependency.
- **One entry point:** `run_chord_source` (`chord/bootstrap/run_chord.py:584`).
- **One lowering authority:** `chord/lowering/` (four modules: `inheritance_inspector.py`, `inheritance_sanity.py`, `scena_merge.py`, `scena_provenance.py` — the last added by WU-8 as the AO-2 lowering-authority builder for provenance carriage).
- **One execution authority:** `DefaultRuntimeLoop` (`chorais/runtime/runtime_loop.py:164`), reached through the single entry point — the AO-3 chain.
- The archived estate is outside collection entirely (`pyproject.toml:38` `norecursedirs` includes `archive`; today's discovery count is 1,239 files vs 1,253 at WU-3D — the retired suites are gone, see F-4).

**Facts (recorded):**

- RET-1 single-path verification: one entry point, one lowering authority (`chord/lowering/`), one semantic authority (`chord/ir/types.py`), one execution authority (`run_chord_source → DefaultRuntimeLoop`); zero shim/adapter/bridge/alias patterns; remaining `*_v2.py` = NATOS family + generated parser AST, both out of scope; "WU-3E AC9 now literally true of the tree" (`session-log.md` L583).
- WU-10 confirmed the same property post-WU-9 (`session-log.md` L681); the five WU-3 success-condition conclusions (one semantic/lowering/execution authority; no hidden compatibility architecture; convergence succeeded) were recorded at WU-4 (`session-log.md` L274) and nothing since has contradicted them.

**Assessment:** the single-pipeline / single-authority property holds as freshly verified on 2026-10-19, not merely as a recorded historical claim. No second entry point, second lowering path, or second execution spine exists in the tree; no compatibility architecture was detected by the E1/E2 sweeps.

---

## 6. Capability Area 3 — Suite-Green Posture Under the Known-Red Baseline

**Facts (fresh, 2026-10-19, E4):**

| Metric | Value |
|---|---|
| Discovered files | 1,239 |
| Executed | 18,456 |
| Passed | 18,454 |
| Failed | **2** (both known-red, fully attributed) |
| Timed out | **0** |
| Skipped | 17 |
| Errors | 0 |
| Pass rate | 100.0% |
| Duration | 238.1 s |

- **Failure 1 — XM8 lockdown** (`tests/mvp/test_xm8_lockdown.py`, 77 assertions): the Expected Freeze Event ledger at its recorded value of 77. Classified Expected Freeze Event throughout (WU-9: 61 → 77 with full attribution, `session-log.md` L646); re-freeze and manifest reconciliation are **programme-close owned** (E3 / authority reaffirmations AD-11, AD-22, AD-31). The manifest-drop files (`chorais/scena/expanded.py`, `chorais/scena/compiled.py`) are verified absent (E6).
- **Failure 2 — S7 stale pin** (`tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py`, 1 assertion): the `handle_cognition_trace` classification finding, dispositioned as Legitimate Surface + Test Defect and routed **E1 → ECOS-D** (reconciliation report §7; WU-3E record).
- The WU-3E-classified timeout set (`x4914`, 2 × m5s4a) **did not recur** — 0 timeouts today — consistent with the standing non-material / environment-sensitive classification.
- **Baseline stability across the programme** (passed / failed / timeouts, all runs 17 skipped, 0 errors): WU-3D 18,696/2/3 (text-format report) · WU-5 18,851/2/0 · WU-6 18,860/2/0 · WU-7 18,908/2/0 · WU-8 18,752/2/2 · RET-1 18,454/2/0 · WU-9 18,278/2/2 · **today 18,454/2/0** — today's run **exactly matches the RET-1 posture**, and the two failures are identical in identity and attribution across every recorded run.

**Assessment:** the suite executes at a stable, fully-attributed known-red baseline. The capability floor is: the full suite runs green at 100.0% pass rate modulo two failures whose owners, classifications, and destinations are recorded (programme-close and ECOS-D respectively). No new failure, error, or timeout appeared. *(Executed-test counts vary between runs with the retirement of v2-lane suites and flake behaviour of HITL-3 materialisation tests; the red-pair invariant is the stable signal.)*

---

## 7. Capability Area 4 — Converged Scena Semantics Behavioural Surface

**Facts (recorded):**

- WU-5 landed all five scena-surface obligations in the authoritative lowering path with no compatibility layers and no new entry points: **S8/X6** authored-intent ordering; **S10** canonical `entry_stage`; **A2** transition-kind mapping `{goto: always, when: conditional, on_error: error, default: default, never: never}` per ADR-0094 §4.1; **A3/R5** edge-kind legality; **S5/R2** `ExpandedScena` deletion with `from_expanded` → `canonicalise()` delegation (`session-log.md` L358). Accepted by AD-9, which further records ExpandedScena duplication, the S5 fork, the R2 fork, and the x5003 dependency as materially resolved.
- WU-6 consumed the runtime contract into the executed path (all 8 AD-13 items, `session-log.md` L391), including `entry_stage_id` consumption and `state_transition.py` wiring.
- WU-8 behaviour-preservation evidence: executed path byte-identical — 3/3 onboarding `runtime_result_digest` unchanged; chord-side IR dump digests unchanged; canonical form byte-identical; 128 merge/inheritance baselines + 1,189 tests/scena + 212 golden/bridge green; x140/x141 export gates green and untouched (`session-log.md` L491).
- WU-9 S4 enacted the ADR-0094 stage-vocabulary requirement (`OrchestratorPhase`), with the recorded consequence that `scena_hash`/`graph_id` values shift deterministically with the renamed serialised surface — dormant-pipeline evidence only; no authoritative golden affected (`session-log.md` L644, W9-C row). AD-52 records S4 SATISFIED/CLOSED.

**Facts (fresh, 2026-10-19):**

- Every scena, golden, bridge, fastlane, and lowering suite in the fresh run is green (E4 — the only red pair is XM8 freeze-manifest and S7 stale-pin, §6).

**Assessment:** the converged scena semantics surface is evidenced: authored-intent ordering, canonical entry stage, goto→always convergence, and edge-kind legality are implemented in the authoritative lowering path, accepted, and green in the fresh run. The behavioural surface survived WU-6/7/8 consumption and RET-1 demolition without regression evidence.

---

## 8. Capability Area 5 — Retirement Boundary Integrity

**Facts (fresh-verified, 2026-10-19):**

- **Archive estate census (E5):** 51 .py files preserved under `archive/retired/` with directory structure intact — `chorais/runtime/` 10 files (the runtime v2 spine: `runtime_loop_v2`, `errors_v2`, `persona_gate_v2`, `routing_v2`, `invocation_planner_v2`, `invocation_executor_v2`, `state_transition_v2`, `sealing_v2`, `distributed_hooks_v2`, `recovery_v2`), `chorais/scena/` 1 file (`compiled.py`), `chord/pipeline_v2/` 10 files (the v2 package incl. `types.py`, `lowering.py`, `semantic_enforcement.py`) — plus 30 test files. The AR-1 discipline (copy-move, not delete) is visible in the preserved structure.
- **Collection boundary:** `pyproject.toml:38` `norecursedirs` includes `archive`; RET-1 verified 0 archived files collected (`session-log.md` L581); today's discovery of 1,239 files (E4) is consistent.
- **XM8 manifest-drop obligation:** the dropped files are absent from the working tree (E6) and the manifest reconciliation itself remains programme-close owned — no tranche-level action taken, per E3.
- **ADR-0078 discharge packages:** RET-1 recorded Q8-format discharge for candidates A/B/C/D/E/F/G/I/J/K/L1 — obligation satisfied *through removal*, with executed-path C1–C5 evidence standing from WU-8 (`session-log.md` L583). AD-30/AD-31 record the executed-path obligations materially complete and the dormant v2 questions moot after retirement.

**Facts (recorded):**

- RET-1 validation: full suite green at the known-red baseline; phase gates recorded (R1 1,195 ✓ · persona 31 ✓ · CLI 78/79 ✓ · debugger 68 ✓ · x27 138 ✓ · unit/scena/fastlane 11,031 ✓ · dark/golden/integration 885 ✓) (`session-log.md` L580); freeze-neutral claims verified (L581).

**Assessment:** the retirement boundary is intact: the dormant estate is preserved for inspection under `archive/retired/`, excluded from both test collection and the import graph, and the retirement-by-discharge evidence for ADR-0078 is on record. *(Finding F-1 below records a census-basis wording discrepancy in the RET-1 deliverables row; the archive contents themselves are verified intact.)*

---

## 9. Strategic Objectives

### 9.1 O1 Locus Assessment

**Recorded basis:** `programme-completion-model.md` §2 — **O1: "One semantic model — single authoritative stage/action semantics across scena, chord, runtime"**, tranche frame locus **ECOS-A**. Programme AC1 requires each outcome evidenced through its tranche's own ratified closure criteria — no outcome claimed satisfied on analysis alone.

**Evidence posture (facts):**

- Semantic authority: ADR-0094 filed and ratified (`docs/adr/ADR-0094-unified-stage-action-semantic-contract.md`); semantic authority `chord/ir/types.py` under G2 (AO-1; `session-log.md` L274, L328).
- Scena-side semantics converged and enacted (WU-5, §7 above; AD-9).
- Runtime contract consumed into the executed path (WU-6, §4 above; post-WU-6 checkpoint D1–D6).
- Chord-side lowering unified under `chord/lowering/` (§5 above; AO-2).
- Tranche evidence complete and every declared item dispositioned (reconciliation §15: 44 RECORDED / 15 DEFERRED / 0 unresolved; DECOR exit expectations satisfied on their recorded terms).

**Assessment:** the tranche-level evidence required for an O1 claim is present in the record, and this assessment adds fresh 2026-10-19 verification of the authority-chain properties that O1 rests on (§5). The formal O1 satisfaction claim attaches to ECOS-A closure per the completion model's AC1 pattern (tranche closure + ratification records mapped to O1–O9); **that claim act is the authority's and is not performed here.**

### 9.2 ECOS-B Readiness (Successor Consumption)

**Recorded basis:** `tranche-map.md` L28 — **ECOS-B "Lowering Pipeline Unification" NOT OPENED**. Completion model §2 O2: "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved."

**Baseline inputs ECOS-B would inherit (facts, each cited above):**

- Single lowering authority `chord/lowering/` — now including `scena_provenance.py` (WU-8), i.e. the per-surface-provenance pattern O2 requires already has an authoritative precedent inside the lowering authority.
- Single semantic authority `chord/ir/types.py` (AO-1) and single execution spine (AO-3), fresh-verified 2026-10-19 (§5).
- Ratified digest posture option (b) and executed-path C1–C5 evidence (§4; §8).
- Stable known-red suite baseline with fully-attributed failures (§6) and an intact retirement boundary (§8).
- Deferred/routed items owned by recorded destinations (reconciliation §7) — none routes into ECOS-A implementation, and none was found to block ECOS-B charter evaluation at capability level.

**Assessment (inference-flagged):** no ECOS-B-blocking residue is visible at capability level. This is a forward-looking readiness observation, not a verified claim: ECOS-B has no charter yet, its charter evaluation belongs to authority, and no readiness determination is recorded here.

---

## 10. Unresolved Capability Questions

### Q1 — XM8 reconciliation execution at programme close

- **Facts:** ledger confirmed at **77** in the fresh run (E4); trajectory 6 → 33 → 44 → 54 → 55 → 61 → 77 across the programme, fully attributed per run and classified Expected Freeze Events within authorised convergence scope; the manifest-drop files are verified absent (E6); authority has repeatedly reaffirmed: no refreeze, no tranche-level action, programme-close owns reconciliation and the manifest drop (AD-11, AD-22, AD-31, E3; reconciliation report §7 routing).
- **Assessment:** at capability level, XM8 red is a freeze-manifest test family, not executed-path behaviour — every suite other than the XM8 family and the S7 pin is green (§6). The question is a **programme-close sequencing matter** with a recorded owner; this assessment records no remediation and identifies no executed-path exposure.

### Q2 — Operational status of restored CLI commands (`validate`, `governance analyze`)

- **Facts:** RET-1's live CLI matrix (2026-10-16, `session-log.md` L581): `validate` ✓ **restored** (was always-fail through v2); `governance analyze` ✓ **restored** (was always failure); `debug` JSON payload ✓; `validate-chord` ✓ unchanged; `registry dependencies` retired with clean argparse rejection — the restorations being removals of v2-induced breakage, recorded in the E-discharge statement. Fresh presence check 2026-10-19 (E7): both subcommands present and argparse-parsing in the installed CLI.
- **Assessment:** the restored commands were functionally verified post-retirement by RET-1's live matrix and remain present today. Functional re-execution was **not** performed in this assessment (it requires real `.chord` inputs); mitigating context: no intervening change is indicated — today's suite baseline is identical to RET-1's, and the CLI suites within it are green. Residual freshness gap recorded as F-5-weighted, not blocking.

### Q3 — Dormant-estate honesty at capability level

- **Facts (fresh counts, E8):** X.4.8 dormant orchestrator pipeline = **3,118 ln** across `chorais/orchestrator/` (models 579 + `__init__` 35 recorded) and `chorais/execution/orchestrator/` (runtime 1,471 + stage_coordinator 502 + finalization_runtime 271 + error_handler 203 + clock 35 + `__init__` 17 recorded); L9 monolith `chorais/runtime/orchestration_surface.py` = **27,276 ln**. Planner/scheduler shells (WU-10 D1/D2): P1 382 ln, P2 393 ln, S1 333 ln, S2 336 ln — all dormant, zero executed-path reachability, zero shared consumers with the executed chain.
- **Facts (recorded):** dormancy is documented, not hidden: X.4.8 recorded production-dormant with dormancy established and neither activation nor retirement commissioned (AD-55); the L9 monolith carries an ownership docstring (identity_governance = sole home of identity-profile surfaces; chorus*/principal/security-class machinery monolith-resident; migration incomplete; four resolution paths preserved — removal prohibited by Q3); latent dormant-estate defects (S1/S2 fabricated success paths, P1 always-GOVERNED planner) are **recorded and left unremediated per commission** (reconciliation report R4; WU-10 risks row).
- **Assessment:** the dormant estate is honestly bounded: every large dormant surface has a recorded classification, an owner, and a recorded defect inventory where defects exist. The honest posture survives the fresh census (minor line-count drift explained in F-3). This is the recorded documented-and-dormant capability posture, unchanged by the assessment.

---

## 11. Findings

| # | Finding | Class | Impact |
|---|---|---|---|
| F-1 | RET-1 deliverables row records the archive as "11 production modules + 30 test files"; fresh census is **21 production files** + 30 test files. Reconciled: 11 = `chord/pipeline_v2` package (10) + `scena/compiled.py` (1); the 10-file runtime v2 spine retired under Phase R3 is additional. Census-basis wording in the recorded row; archive contents verified intact and complete (E5). | Observation | None — contents verified; wording-level discrepancy in a recorded tally |
| F-2 | Recorded entry-point locator `run_chord.py:583` (WU-3A/WU-4 rows) is now `:584` (E3) — one-line drift, consistent with recorded WU-6 pinned edits to `run_chord.py` (L393). | Observation | None — locator refresh recorded here |
| F-3 | Fresh dormant-estate counts exceed recorded census figures by small amounts: X.4.8 3,118 vs ~3,113 (+5); L9 monolith 27,276 vs 27,253 (+23). Both estates are pinned files edited under recorded WU-9 acts (W9-C replacements; W9-D ownership docstring). The monolith delta is consistent with the added ownership-record header (inference); the X.4.8 +5 is not individually attributed (recorded note). | Observation (part inference) | None — no material divergence; honesty posture unaffected |
| F-4 | Discovery count 1,239 (today) vs 1,253 (WU-3D): reflects authorised retirement of v2-lane suites (RET-1 J) and archive exclusion. Consistent with the recorded retirement of 5 v2 suites + 10 whole-file suites + 14 mixed-file splits. | Expected | None |
| F-5 | CLI functional evidence is aged (RET-1 live matrix, 2026-10-16); this assessment adds presence-level freshness only (E7). Mitigation: identical suite baseline to RET-1 with CLI suites green. | Residual (bounded) | Recorded for honesty; not blocking |
| F-6 | WU-10's residual risk — static-analysis basis for dormancy claims (dynamic mounting not fully excludable, assessed very low) — carries forward unchanged; no new mounting evidence emerged. | Residual (recorded) | None |

---

## 12. Confidence Assessment

| Element | Weight | Score | Basis |
|---|---|---|---|
| Area 1 — determinism & CDC | 15 | 14 | Recorded evidence chain (WU-3D/4/6/8/9) + fresh suite corroboration; O5 audit itself not re-executed |
| Area 2 — single-pipeline/single-authority | 15 | 15 | Fresh-verified 2026-10-19 by repeatable commands (E1–E3) |
| Area 3 — suite-green known-red posture | 15 | 15 | Fresh full-suite run reproducing the recorded baseline exactly (E4) |
| Area 4 — converged scena semantics | 15 | 14 | Recorded acceptance (AD-9) + preservation evidence (WU-8) + fresh green suites; behavioural claims rest on recorded golden evidence |
| Area 5 — retirement boundary integrity | 15 | 15 | Fresh archive census + collection guard + manifest-drop verification (E5, E6) |
| Strategic objectives (O1 locus + ECOS-B readiness) | 10 | 8 | O1 evidence posture present and fresh-verified; ECOS-B readiness is forward-looking inference |
| Unresolved capability questions | 15 | 12 | XM8 fresh-verified with recorded owner; CLI functional freshness bounded (F-5); dormant-estate honesty partly inference (F-3) |
| **Total** | **100** | **93** | |

**Confidence: 93 — HIGH.** Decoupling rule: this confidence attaches to the *evidence posture recorded in this assessment*; it does not pre-decide the tranche-close decision (which is the authority's act) and does not transfer to any successor tranche's own evidence obligations.

---

## 13. Verdict — Evidence Posture for the Tranche-Close Decision

```text
Capability area 1  determinism/CDC ............ EVIDENCED
Capability area 2  single-pipeline property ... EVIDENCED (fresh-verified 2026-10-19)
Capability area 3  suite-green posture ........ EVIDENCED (fresh-verified 2026-10-19)
Capability area 4  converged scena semantics .. EVIDENCED
Capability area 5  retirement boundary ........ EVIDENCED (fresh-verified 2026-10-19)
O1 locus .................. evidence posture PRESENT; satisfaction claim reserved to ECOS-A closure
ECOS-B readiness .......... no blocking residue visible; forward-looking observation only
Unresolved questions ...... XM8 → programme-close (owner recorded)
                            CLI restored commands → functionally verified 2026-10-16, present 2026-10-19
                            dormant estate → documented-and-dormant, defect inventory recorded
Confidence ................ 93 HIGH (arithmetic §12; decoupling rule stated)
```

**The tranche's capability story is coherent with its recorded work-unit story.** The executed pipeline is deterministic (logical-tick-only hashed time; lossless digest chain wired into the executed advance; provenance excluded from canonical identity), single-path (one entry, one lowering authority, one execution spine — re-verified fresh), and semantically converged (WU-5/6 obligations landed and accepted); the suite executes at a stable, fully-attributed known-red baseline; the dormant estate is retired to an intact, collection-excluded archive or documented-honest in place; ADR-0078's executed-path obligations are implemented and evidenced. **No capability gap was found that evidence ties to the executed path.**

This assessment is the final evidence input to the tranche-close decision, per the twenty-second checkpoint. It records no closure, certification, or ratification status; ECOS-A remains ACTIVE; standing pauses remain in force; deferred items remain owned by their recorded destinations. **The closure/ratification hold now awaits the authority's decision**, informed by this evidence, the reconciliation report (§15), and programme-close XM8 sequencing.

---

## 14. Constraints Honoured

- Read-only verification plus evidence citations only — zero code, test, manifest, ADR, archive, or other-tranche record modifications.
- No closure, ratification, certification, or tranche-close status line recorded anywhere.
- No successor implementation work commissioned (no WU-11); the work-unit stream remains closed per the twenty-second checkpoint.
- No git operations performed.
- Fresh evidence commands are repeatable and recorded (§3); the full-suite results artefact is written to `tests/results/ECOS/ECOS-A/BATCH-capability-assessment-testrun.json`.

---

## 15. Evidence Index

**Fresh evidence (2026-10-19):** E1–E8 as tabled in §3, with commands; full-suite results file `tests/results/ECOS/ECOS-A/BATCH-capability-assessment-testrun.json` (18,456/18,454/2F/0T/17 skipped/0 errors).

**Recorded evidence:**

- `session-log.md` — WU-3D L238–240; WU-4 L274, L313, L328; WU-5 L358; WU-6 L391–393; WU-8 L483–494; RET-1 L575–585; WU-9 L640–650 (O5 at L644); WU-10 L679–692; reconciliation entry + twenty-second checkpoint L722–741.
- `reconciliation-report.md` — §7 routing table; §12 confidence; §13 scope (L354–375); §15 verdict (L393–416).
- `programme-completion-model.md` — §2 outcomes O1–O9; §3 AC1–AC7.
- `tranche-map.md` — L28 (ECOS-B NOT OPENED).
- `pyproject.toml` — L38 (`norecursedirs` incl. `archive`).
- Authority decisions — AD-9, AD-11, AD-13, AD-21/22, AD-26–AD-32, AD-55, D1–D6 (post-WU-6), AR-1–AR-9, AD-51–AD-64 (as recorded in `session-log.md` and the referenced authority directives).
- Deliverables cited — `WU6-RUNTIME-CONTRACT-WIRING.md`, `RET1-RETIREMENT-IMPLEMENTATION.md` (§8 Q8 packages), `RET1-POST-RETIREMENT-MAP.md`, `WU10-PLANNER-SCHEDULER-AUTHORITY-ASSESSMENT.md`.
- Test-run series — `tests/results/ECOS/ECOS-A/` (WU-3D … RET-1, WU-9, and this assessment's JSON).

---

*Assessment executed 2026-10-19 as a batch governance artefact under the twenty-second-checkpoint commission. No closure act taken; ECOS-A remains ACTIVE.*