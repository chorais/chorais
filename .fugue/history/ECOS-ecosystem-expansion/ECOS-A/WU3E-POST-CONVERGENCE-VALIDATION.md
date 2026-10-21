# WU-3E — Post-Convergence Validation & Disposition Assessment

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-3E (authority-commissioned; Validation Work Unit; ASSESSMENT ONLY — no code changes, no fixes, no optimisation, no manifest changes, no ADR changes, no authority decisions) |
| Date | 2026-10-16 |
| Consumed input | Authority full-suite run `tests/results/ECOS/ECOS-A/WU-3D-full-testrun.json` (18,696 passed · 2 failed · 3 timeout files · 0 errors · 274.04s) |
| Deliverables | This document + session-log entry. Nothing else written |
| Method | Evidence-only: direct test re-runs (read-only), git archaeology, import/consumer censuses, governance-record reconciliation. Every claim cited path:line or commit hash |

---

## 1. Executive Summary

WU-3D's convergence outcome is **verified intact**, and every finding in the authority's full-suite run is classified as a **governance artefact or test debt — none is a convergence defect**.

1. **XM8 (6 failing subtests): Expected Freeze Event, both classes.** Five subtests are WU-3D-modified runtime files (manifest predates WU-3D); one (`chord/ir/builder.py`) is **pre-existing committed drift** introduced by `994901bf` "Post HITL" (2026-10-15 13:27) — a one-line docstring path correction — before WU-3D began. XM8 was green at HITL-3 closure analysis (2026-10-13: 3 passed + 409 subtests). **Authority ruling received during WU-3E (2026-10-16): XM8 hash remediation is deferred to be a programme-closure concern** (verbatim recorded §3.5). No refreeze performed.
2. **CLI Mode B (primary success condition): the failure exposes an obsolete test assumption, not real architectural debt.** `handle_cognition_trace` is a **Legitimate Surface** — Batch-P-authorised (P-R6 D3 + Additional Constraint), implemented with real retrieval logic, wired into CLI dispatch, consumed by a dedicated passing Batch-P suite, and evidenced at installed reachability (P4). The failing assertion is a **stale Batch-M S7 freeze pin** that has already required one dated supersession during HITL-3 (Batch-O collision). Classification: Legitimate Surface + Test Defect. Exact remediation candidate recorded, not implemented (§4.8).
3. **Timeouts (3 files): not convergence-related.** The two Batch-M M5S4A materialisation files are the **already-ratified R2 recorded drift** (owner: Batch-M legacy deferred items; carried in the ECOS debt register §B1/§A5). `test_full_pipeline_regression_suite_x4914.py` is a **cap-limited aggregate workload** — the chord test runner's default 30s per-file cap is structurally insufficient for a single-entry battery that aggregates many full-pipeline scenarios whose constituent suites all passed in the same run.
4. **Single-pipeline verification: PASS.** One execution entry point (`run_chord_source`), one lowering authority, zero `RuntimeLoopV2` production callers, zero prohibited compatibility patterns, no hidden v2 path.
5. **Authority reconciliation: no WU-3A/WU-3B/WU-3C conclusion is overturned by WU-3D.** Execution authority unchanged (v1); canonicality ambiguity reduced; duplication reduced.

**Recommendation to authority: WU-3 is ready for final disposition** (§10). SC1–SC8 stop conditions were not triggered by any post-WU-3D finding; the single SC6 signal occurred and was resolved during WU-3D itself (WU3D §record).

---

## 2. WU-3D Outcome Validation

### 2.1 Change-set census (working tree vs HEAD, 2026-10-16)

24 files, matching the WU-3D record exactly:

| Class | Files |
|---|---|
| New (4) | `chorais/runtime/canonical.py`, `chorais/runtime/error_registry.py`, `chorais/runtime/state_transition.py`, `tests/unit/test_state_transition_digest.py` |
| Modified (18) | `chorais/runtime/`: `admissibility.py`, `errors_v2.py`, `invocation_executor_v2.py`, `recovery_v2.py`, `routing_v2.py`, `runtime_classes.py`, `runtime_loop.py`, `runtime_loop_v2.py`, `stage_executor.py`, `state_transition_v2.py`, `transition_router.py` · `chord/pipeline_v2/`: `errors.py`, `handoff.py`, `lowering.py`, `projection.py`, `semantic_enforcement.py`, `semantic_projection.py` · `tests/unit/test_compiler_pipeline_v2_b24.py` |
| Deleted (2) | `chord/pipeline_v2/ordering.py`, `chord/pipeline_v2/scena_merge.py` (empty) |

**Constraint-surface verification (git census):** `chorais/runtime/__init__.py`, `chorais/runtime/sealing_v2.py`, `chorais/runtime/distributed_hooks_v2.py`, `sutarti/`, `chord/ir/types.py`, `replay_contract.py`, `tests/mvp/test_xm8_lockdown.py`, `tests/fixtures/mvp/lockdown_manifest.json`, `docs/adr/` (except the pre-existing `README.md` index row) — **all unmodified**. No distributed-scope surface was touched (SC5 clean).

### 2.2 Assimilation integrity

Six concept families are now single-sourced in authoritative implementations (verified by import census):

| Concept | Authoritative home | Former duplicates retired |
|---|---|---|
| Compact canonical JSON / digest | `chorais/runtime/canonical.py` (module docstring records the WU-3D mandate and the assimilated semantics) | `errors_v2`, `invocation_executor_v2`, `runtime_loop_v2`, `state_transition_v2`, `chord/pipeline_v2/ordering.py` |
| Spine payload/error canonicalisation | `chorais/runtime/runtime_classes.py` (`canonical_payload` / `canonical_error`) | per-site inline variants |
| Error-family registry + recoverability | `chorais/runtime/error_registry.py` | `errors_v2` classifier, chord registry dict |
| Recovery ladder vocabulary | `chorais/runtime/admissibility.py` (`RECOVERY_ACTION_*` + `RECOVERY_ACTION_LADDER`) | 9 scattered literals |
| Lossless digest-chain state transitions | `chorais/runtime/state_transition.py` (predicate kind/expression/raw + priority + topology; **unwired by design**, Zone B discipline) | `pipeline_v2` transition-vector erasure |
| v2-module shared helpers | v2 modules now import the authoritative family (e.g. `chord/pipeline_v2/errors.py:3` imports `chorais.runtime.error_registry.ERROR_CODE_FAMILY`; `handoff.py:3` imports `chorais.runtime.canonical`) | local copies |

The two deletions were **not** replaced by shims: `ordering.py` consumers were retargeted (6 sites); `scena_merge.py` was empty (0 statements — WU-3A §3 already classified it Dead).

### 2.3 Test-state at validation time

| Wave | Result |
|---|---|
| WU-3D targeted waves (recorded) | 216 passed + 116 passed (+53 subtests), incl. x140/x141 freeze gates, replay goldens (x599), golden runtime, x27 envelope sealing, end-to-end x27 |
| Authority full run (consumed) | 18,701 executed: **18,696 passed · 2 failed (XM8 hash + S7 pin — both classified below) · 3 timeout files · 0 errors**; pass rate 100.0% of executed |
| WU-3E re-run of `tests/mvp/test_xm8_lockdown.py` (read-only, 2026-10-16) | 3 tests: 3.70s — **6 subtest failures** (the manifest-hash test only), **403 manifest-membership subtests pass**, both determinism tests pass |

No previously passing authoritative suite regressed with an unknown cause; the only failures are the two classified test surfaces.

---

## 3. XM8 Assessment (Investigation Area 1)

### 3.1 Inputs examined

`tests/mvp/test_xm8_lockdown.py` (unmodified), `tests/fixtures/mvp/lockdown_manifest.json` (unmodified), the three named runtime files, and the full WU-3D change set.

### 3.2 Failure census (direct pytest re-run, 2026-10-16)

All 6 failing subtests of `test_manifest_matches_frozen_hashes_and_versions` (unittest `subTest` semantics — the runner stdout block "collected 3 items" is not the failure count):

| # | Locked path | WU-3D-modified? | Manifest expected | Current (working tree = HEAD) |
|---|---|---|---|---|
| 1 | `chorais/runtime/admissibility.py` | **Yes** | `d50878ce…` | `ed242a13…` |
| 2 | `chorais/runtime/runtime_classes.py` | **Yes** | `6e817d40…` | `9891005a…` |
| 3 | `chorais/runtime/runtime_loop.py` | **Yes** | `1a10b5e0…` | `0b90ccb0…` |
| 4 | `chorais/runtime/stage_executor.py` | **Yes** | `0fdf292d…` | `0d92e08e…` |
| 5 | `chorais/runtime/transition_router.py` | **Yes** | `6d6b2bff…` | `dbb6bda9…` |
| 6 | `chord/ir/builder.py` | **No** | `0dcbd198…` | `55d51be5…` |

(Full digests in the run transcript; truncated here for legibility. All six are hash mismatches only — no behavioural assertion fails anywhere in the suite.)

### 3.3 The sixth file is not WU-3D's — archaeology

- `chord/ir/builder.py` is **unmodified in the working tree** (`git diff HEAD` empty) and its current content hash equals **HEAD**.
- `git show bfe0ff37:chord/ir/builder.py | shasum` = `0dcbd198…` — exactly the manifest-expected hash (bfe0ff37, 2026-09-24, persona lowering/raising).
- `994901bf` "Post HITL" (2026-10-15 13:27:05 +0100) changed the file to `55d51be5…`: a **one-line docstring correction** — contract-location pointer `conversation_history/2026-03-27-ir-builder-normalisation-contract.md` → `.fugue/history/2026-03-27-ir-builder-normalisation-contract.md`. Zero behavioural content.
- XM8 was **green at the HITL-3 closure analysis** on the then-current tree (2026-10-13: "3 passed + 409 subtests passed" — determination, Method and Evidence Base). The drift therefore landed in the 2026-10-15 commit, before WU-3D implementation (2026-10-16 run artefact).

### 3.4 Behaviour-preservation check

Both non-manifest XM8 tests — deterministic documentation examples and deterministic pipeline artefacts — **pass**. The 403 membership subtests pass. There is no evidence that any WU-3D modification changed runtime behaviour; the failures are exclusively manifest-vs-tree staleness.

### 3.5 Disposition — Expected Freeze Event (both classes), authority ruling recorded

- Classes 1–5 (WU-3D files): **authorised change under approved WU-3D scope**; the freeze manifest predates the work. Class 6 (`builder.py`): **pre-existing post-HITL-3 commit drift**, not WU-3D-induced, not ECOS-A work.
- **No refreeze, no hash update, no manifest modification performed** (constraint honoured).
- **Authority ruling received during WU-3E (2026-10-16, figurativelycthulhu, verbatim):** *"xm8 hashes will likely cause friction throughout the ECOS programme - xm8 hash remediation is authorised to be deferred to be a programme closure concern."*
- **Route:** ECOS programme-level closure / re-freeze activity — mirroring the ratified Batch-P precedent, where manifest review, correction, and re-freeze were scheduled as a late-stage provenance activity immediately prior to reconciliation (P7 Provenance Freeze; frozen digest `72586f2b…8c6`). The re-freeze scope at programme closure should include **all six** current mismatched files (the five WU-3D files + `builder.py`) plus whatever later ECOS tranches legitimately accumulate.
- This work unit explicitly treats XM8 reconciliation as a **programme closure concern, not an ECOS-A implementation concern** — now double-anchored by the commissioning constraint and the ruling above.

---

## 4. CLI Mode B Assessment (Investigation Area 2 — primary unresolved finding)

### 4.1 The failure

`tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py::TestFabricatedSurfacesRemoved::test_cognition_integration_has_no_fabricated_handlers` (:493–500) asserts the **absence** of four symbols on `chorais.cli.cognition_integration`: `handle_cognition_explain`, `handle_cognition_trace`, `handle_cognition_replay`, `_get_cognition_engine`. Only the `handle_cognition_trace` assertion fails — the symbol exists. 24/25 tests in the file pass.

### 4.2 Producer and functionality — a real, wired surface

- **Definition:** `chorais/cli/cognition_integration.py:714–796`. The handler performs **real functionality**: trace-hash-driven evidence retrieval via `retrieve_run_trace_artefact(...)`, re-verification of **both** recorded chains (envelope + engine) from stored content before emission, JSON/text/YAML output formatting, loud failure through the standard CLI error surface (`format_cli_error_output`, stage `cli.cognition.trace`). No stub, no placeholder.
- **Dispatch wiring:** `handle_cognition_command` routes `args.cognition_command == "trace"` → `handle_cognition_trace` (`:807–808`).
- **Docstring provenance:** *"Batch P P3 (P-R6 D3 + Additional Constraint): the flag is the retrieval mechanism, the artefact is the evidence object…"* (`:717–722`).

### 4.3 Consumers

`tests/test_hitl_3_batch_p_p3_cli_trace_persistence.py` imports the handler (:61) and calls it 10+ times (:267–552) — an entire Batch-P P3 suite is built on it. That suite **passed in the authority's full run**: the runner reports exactly 2 failed tests repo-wide (XM8 hash, S7 pin) and 0 errors; any failure in this suite would have appeared in the FAILURES section.

### 4.4 Call graph, origin, and WU-3D relationship

- **Origin:** introduced with the HITL-3 Batch-M cognition-engine bridge (`a66477b5`, Batch M Phases 0–4), matured through Batch O/P commits (`b40c4439`, `0d20ecba` "Batch P items" → current HEAD).
- **WU-3D relationship: none.** Both `chorais/cli/cognition_integration.py` and the S7 test file are **unmodified in the working tree** (`git diff HEAD` empty on both). The failure is **pre-existing at HEAD** — it is not WU-3D-induced; it surfaced now only because the authority's full run is the first ECOS-A full-suite execution.

### 4.5 The asserted-absent siblings are genuinely absent

Repo-wide corrected-pattern grep confirms `handle_cognition_explain`, `handle_cognition_replay`, and `_get_cognition_engine` exist **nowhere** in `chorais/cli/` — the S7 pin is correct for three of its four symbols. The sibling commands-module test (`test_cognition_commands_has_no_stale_pipeline_surface`, which additionally lists `handle_cognition_trace`) **passes** — only the integration module carries the real surface.

### 4.6 Historical origin of the pin — and its precedent for being wrong

- The S7 "fabricated surfaces removed" freeze dates from **Batch M**, when `explain/trace/replay` were stale 8B.9 pipeline names with no implementation (test docstring :6–8: "the fabricated surfaces (explain/trace/replay, `--cluster`) are gone, not preserved") — **true at Batch-M time**.
- Batch P later **authorised the real trace surface**: P-R6 design ruling D3 + Additional Constraint commissioned trace-hash-driven `cognition trace` retrieval re-verifying both chains (Batch-P session log §9.2); accepted under P-R7 with the `outputs/traces/` default; P4 evidenced **installed** `chorais cognition trace` retrieval from a non-repository cwd; P-R9 accepted the P4 record.
- **Precedent:** the Batch-M S7 pin already contradicted Batch-O authority once during HITL-3 and "had to be superseded with a dated note" (determination, Part 5, M/O incident record). This is the same class of collision, recurring.

### 4.7 Classification (disposition-ready)

| Candidate | Verdict | Basis |
|---|---|---|
| **Legitimate Surface** — `handle_cognition_trace` | **YES** | Batch-P-authorised (P-R6 D3), implemented, wired (`:807–808`), consumed by a passing dedicated suite, installed-reachability evidenced (P4), HEAD-committed |
| Dormant / Compatibility / Fabricated Surface | No | No evidence for any of these: real logic, real dispatch, real consumers |
| **Test Defect** — the S7 assertion | **YES** | Stale Batch-M freeze assumption, directly contradicted by ratified Batch-P authority; third recurrence of the S7-pin-vs-later-authority pattern |
| Real architectural debt | **No** | **Primary success condition answered: the CLI Mode B failure exposes an obsolete test assumption, not architectural debt.** Nothing about the handler's existence, wiring, or consumption is defective |

### 4.8 Exact remediation candidate (NOT implemented)

Single-file test amendment, `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py`:

1. In `test_cognition_integration_has_no_fabricated_handlers` (:493–500): remove `"handle_cognition_trace"` from the asserted-absent tuple; retain the other three (they are genuinely absent and should stay pinned).
2. Update the file docstring (:6–8) to drop `trace` from the fabricated list and record the supersession.
3. Attach a **dated supersession note** at the test (mirroring the Batch-O precedent): "handle_cognition_trace superseded as a fabricated-surface pin on 2026-10-16 — the surface was authorised and accepted by Batch P (P-R6 D3 + Additional Constraint; accepted P-R7; installed reachability evidenced P4, P-R9); the remaining three symbols remain pinned absent."

**Routing options for authority (recommendation: option (a)):**
- **(a) Route to ECOS-D** alongside register §A1 (CLI Mode B), where the test debt travels with the surface work it describes; the failing test remains a known-red, owner-recorded item until then.
- **(b) Immediate minimal authority grant** to apply the three-line amendment under ECOS-A now, restoring the S7 suite to green ahead of WU-3 disposition.

Either way this is an explicit authority act; nothing is silently absorbed.

---

## 5. Timeout Assessment (Investigation Area 3)

### 5.1 The instrument

`chorais/chord/tools/chord_test_runner.py`: `TEST_TIMEOUT_SEC = 15` (:102–104), default per-file cap = `TEST_TIMEOUT_SEC * 2` = **30s** (timeout branch :240–247, message "Test file exceeded 30s timeout"). A `HEAVY_FILE_TIMEOUT_SEC` mechanism exists (K-R3 3b) granting ≥90s floors to enumerated heavy files "whose full-suite duration is legitimate under parallel load". All three observed timeouts carry the **30s default-cap message** — none is in the heavy list.

### 5.2 Classification

| File | Identity | Classification | Evidence |
|---|---|---|---|
| `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` | Batch-M M.5.4.A baseline corpus (Q1–Q5) prompt materialisation — capture-only by recorded design (no provider execution) | **R2 ratified recorded drift — non-material, inherited** | ECOS debt register §B1: "R2 residual class — two Batch-M legacy test timeouts (M5S4A ×2), owner: Batch-M legacy deferred items"; §A5 carries the concern without ownership; ratified P-R12 → P-R13 → P-R14 → closure (Batch-P records); duration 30.01s = cap-limited |
| `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` | M.5.4.A extension corpus (Q6–Q10), same harness family | **R2 ratified recorded drift — non-material, inherited** | Same records; duration 30.01s |
| `tests/full_pipeline/test_full_pipeline_regression_suite_x4914.py` | X.4.9.14 "canonical single-entry regression battery" aggregating many full-pipeline scenarios (deterministic replay x499, error storm x4912, long-pipeline stress x4910, governor block x494, memory failure x496, custom stage x498, …) | **Cap-limited aggregate workload — non-material, not convergence-related** | Battery-by-construction docstring (:1–5) and imports (:13–50); each constituent scenario also exists as its own suite file and **all passed in the same run** (none in FAILURES/TIMEOUTS); no assertion failure recorded — cap kill only; 30s < battery duration by construction |

### 5.3 Constraints honoured and residual uncertainty

No optimisation, no modification, no fix attempted. WU-3E did **not** execute the files uncapped (per the assessment-only discipline); the x4914 classification rests on cap mechanics + workload construction + green constituent suites rather than a direct uncapped run — flagged as the one residual uncertainty, resolvable only by the owning authority. Note: x4914 is **not** part of the recorded R2 pair (R2 = M5S4A ×2 specifically) and is not R3 (fastlane CLI); it is a new observation under the chord-runner cap. Its only actionable remediation is a runner-config matter (candidate `HEAVY_FILE_TIMEOUT_SEC` entry) owned by the **verification-suite owning authority** (the recorded R3 owner, debt register §B2) — outside ECOS-A scope.

---

## 6. Authority Reconciliation (Investigation Area 4 — WU-3A/3B/3C re-assertion)

| Finding | WU-3A/3B/3C record | Post-WU-3D status (verified 2026-10-16) | Verdict |
|---|---|---|---|
| Executed spine is v1 end-to-end | WU-3A F1 | `run_chord_source` (`chord/bootstrap/run_chord.py:583`) remains the sole bootstrap entry; all production consumers route through it: `chord_executor.py:198–204`, `chord_runner.py:242–252`, `debug_cli.py:250–259`, `test_runner/runtime_adapter.py:27–31`, ensemble onboarding, fastlane helpers, goldens | **Unchanged** |
| `RuntimeLoopV2` has no production callers | WU-3A F2/F3; WU-3B C3 | Instantiation census: **tests only** (`test_runtime_loop_v2_b12.py`, `test_runtime_errors_v2_b13.py`, `test_end_to_end_pipeline_x27.py`); `runtime/__init__.py` re-export lines untouched | **Unchanged** |
| pipeline_v2 consumer topology | WU-3A §4/§6 | Same four surfaces: `chord_runner._parse_ir` (display), `debug_cli._from_chord_source` (D-6 unmask — v2 compile still raises on canonical scena by design; `_fallback_*` still retained-but-uncalled, pre-existing), persona optional enrichment (`capability_resolution.py`, `semantic_enforcement.py`), `assembly_lowering` live | **Unchanged** |
| Canonicality ambiguity | WU-3B F3 (three unreconciled senses) | **Reduced**: digest/canonical family single-sourced (`canonical.py` docstring records the mandate); error-family authority single-sourced (`error_registry.py`); two duplicate modules deleted; v2 modules now import authoritative helpers | **Improved** |
| Duplication | WU-3C retirement inventory | **Reduced** per WU-3D record (−2 modules, −11 helper definitions); census confirms no reintroduction | **Improved** |
| Execution-path count | WU-3A §6 participation map | 1 executed path; no new entry points in the WU-3D change set (4 new files are internal modules + 1 test; `runtime/__init__.py` untouched) | **Unchanged (1)** |
| Authority chain | G2 / ADR-0094 / `chord/ir/types.py` | Unmodified; `canonical.py` is an implementation of digest mechanics, not a semantic-authority claim | **Unchanged** |

No WU-3A, WU-3B, or WU-3C conclusion is overturned. The one recorded refinement — the WU-3A F9 erratum (`distributed_hooks_v2` dormant, not wired) — was already incorporated in WU-3C/WU-3D records and stands.

---

## 7. Single-Pipeline Verification (Investigation Area 5)

Direct verification against WU-3D acceptance criteria AC2/AC3/AC9:

| Criterion | Verification | Result |
|---|---|---|
| One execution entry point | `run_chord_source` census (§6); no new entry points in the 24-file change set; `runtime/__init__.py` untouched | **PASS** |
| One lowering authority | `chord/` lowering + runtime hydration; pipeline_v2 lowering remains dormant/broken-at-input (unchanged, unhidden) | **PASS** |
| No compatibility architecture | Prohibited-pattern grep (`v2_wrapper|v2_adapter|v2_bridge|legacy_forwarder|temporary_alias`) across all `.py`: **zero hits**; deletions not shimmed; new modules are direct authoritative implementations, not forwarders | **PASS** |
| No hidden v2 execution path | `RuntimeLoopV2` instantiation tests-only; no feature flags, no conditional v1/v2 switches introduced | **PASS** |
| Dormant surfaces remain catalogued, not hidden | runtime v2 spine (tests-only), `distributed_hooks_v2`/`sealing_v2` (cross-tier suite consumers; ECOS-A out-of-scope per commissioning), pipeline_v2 dormant compile chain, `debug_cli._fallback_*` (retained-but-uncalled, pre-existing) — all recorded in `POST-CONVERGENCE-PIPELINE-MAP.md` and WU3D §9 retirement inventory | **PASS** |

A future reader can identify the single authoritative execution path from the code itself (bootstrap docstring `run_chord.py:1–11`: "source → canonical scena → runtime context → executable plan → runtime loop"), without governance history — AC9 satisfied.

---

## 8. Updated Risk Register

| ID | Risk | Change since WU-3C | Disposition / owner |
|---|---|---|---|
| R-1 | XM8 manifest drift (6 files) causes recurring friction in every ECOS full-suite run until re-freeze | **Materialised and acknowledged** — authority ruling 2026-10-16 defers remediation to programme closure | ECOS programme closure / re-freeze activity (P7 precedent: late-stage provenance event). Surface, never silent |
| R-2 | S7 stale pin leaves one known-red unit test (suite-green concern §A5) | New (surfaced by the full run; pre-existing at HEAD) | Disposition-ready (§4.8); recommended route ECOS-D with §A1, or immediate grant |
| R-3 | x4914 recurs as a timeout under `chord-test-all` until runner cap configuration changes | New observation (cap-limited aggregate workload) | Verification-suite owning authority (recorded R3 owner, §B2) — optional heavy-cap entry |
| R-4 | R2/R3 inherited drift | Unchanged — the M5S4A timeouts observed here **are** the R2 class, stable since the Batch-P entry baseline | Owners unchanged (Batch-M legacy deferred items; verification-suite owning authority); ECOS carries the concern, not ownership (§A5) |
| R-5 | Commit hygiene at tranche-close: all WU-3D changes + ECOS-A governance artefacts are uncommitted; the working tree also carries numerous pre-existing untracked strays (e.g. `_diag_golden.py`, scratch/txt files at repo root) | Standing (commit deferred to tranche-close by design) | Tranche-close commit must separate intended artefacts from pre-existing strays |
| R-6 | `debug_cli` v2 envelope path remains broken-by-design (D-6 unmask) until ADR-0078 ratification + X.11 blueprint correction | Unchanged | §A1/ECOS-D adjacent; WU-2/G1–G2 sequencing owns it |

---

## 9. Disposition Recommendations

| # | Finding | Recommendation (disposition-ready; nothing enacted) |
|---|---|---|
| 1 | XM8 ×6 hash mismatches | **Expected Freeze Event.** No ECOS-A action. Programme-closure re-freeze owns reconciliation; scope should list all six files (5 × WU-3D-authorised + `builder.py` × `994901bf`) plus later-tranche accumulation. Authority ruling of 2026-10-16 recorded |
| 2 | CLI Mode B / S7 pin | **Legitimate Surface + Test Defect.** Apply the §4.8 three-part amendment via option (a) ECOS-D routing (recommended) or option (b) immediate grant; dated supersession note mandatory per the Batch-O precedent |
| 3 | M5S4A timeouts ×2 | **Non-material — R2 ratified recorded drift.** No action in ECOS-A; remains surfaced under its recorded owner |
| 4 | x4914 timeout | **Non-material — cap-limited aggregate workload.** Optional runner-config item for the verification-suite owning authority |
| 5 | WU-3 | **Ready for final authority disposition** — no finding contradicts ADR-0094, the ADR-0078 package (WU-3), or WU-2 contract assumptions (SC7 not triggered) |

---

## 10. Authority Implications

1. **Every full-run finding is a governance artefact or test debt.** Zero convergence defects, zero behavioural regressions, zero semantic-erosion signals, zero distributed-scope impacts (SC1–SC5, SC7, SC8 clean; SC6 occurred and was resolved inside WU-3D).
2. **The implementation hold's recorded exit condition** (ADR-0094 FILED ✓ · ADR-0078 package prepared ✓ · ADR-0078 reviewed/dispositioned — pending) is unchanged by WU-3E; WU-3E adds that the full-run findings need not gate it.
3. **Decisions now available to authority:** (i) WU-3 final disposition; (ii) S7 remediation routing (§4.8 options); (iii) optional x4914 runner-config direction to the verification-suite owning authority; (iv) awareness that the XM8 re-freeze scope at programme closure must include the six currently drifted files.
4. **The programme-closure concern is now explicit and sized:** XM8 friction was anticipated by the authority and is recorded here as a standing, owned, surfaced item — the ratified-drift pattern of HITL-3 (R2/R3) applied to freeze maintenance.

---

## 11. Findings

- **F1.** All 6 XM8 failures are hash mismatches only; 403 membership subtests and both determinism tests pass. No behavioural defect signal exists anywhere in the lockdown suite.
- **F2.** XM8 decomposes cleanly: 5 subtests = WU-3D-authorised files; 1 subtest (`chord/ir/builder.py`) = pre-existing `994901bf` drift (one-line docstring path correction, committed 2026-10-15 13:27, one day after the last recorded green XM8 state).
- **F3.** `handle_cognition_trace` is real, wired, consumed, and Batch-P-authorised; the S7 pin is stale. The three sibling symbols are genuinely absent — the pin is 3/4 correct and needs a one-symbol supersession, not a redesign.
- **F4.** The S7-pin collision is a **recurrence** of a recorded HITL-3 pattern (Batch-O supersession), strengthening the Test-Defect classification.
- **F5.** The two M5S4A timeouts are the R2 class verbatim — the full run **re-surfaced inherited ratified drift**, it did not create new drift.
- **F6.** x4914 is structurally incapable of fitting a 30s per-file cap (aggregate battery); its constituent scenario suites all passed in the same run.
- **F7.** Post-WU-3D, every WU-3A/3B/3C architectural conclusion holds; canonicality ambiguity and duplication are measurably reduced; execution authority is unchanged.
- **F8.** Single-pipeline acceptance criteria (one entry point, no compatibility architecture, no hidden v2 path) verify clean against the working tree.
- **F9.** The full run's only 2 failures are both **test-assertion-level** (freeze pin, stale pin) — no suite exercises a failing behaviour of the converged runtime.
- **F10.** The WU-3E P3-suite direct re-run was stopped by the authority at 16 passing dots and is **not relied upon** as evidence; the full-run JSON plus code citations carry the P3-passing claim.

---

## 12. Questions Remaining

1. **S7 remediation route** — option (a) ECOS-D with §A1, or option (b) immediate minimal grant under ECOS-A? (Authority.)
2. **x4914 heavy-cap entry** — whether the verification-suite owning authority adds the battery to `HEAVY_FILE_TIMEOUT_SEC` (or raises the default). Optional; no ECOS-A action recommended.
3. **XM8 re-freeze staging** — single consolidated re-freeze at ECOS programme closure (recommended, per P7 precedent) vs staged per-tranche events. (Programme-closure authority.)
4. **Uncapped evidence runs** — whether the R2 owner (Batch-M legacy deferred items) or the verification-suite owner ever wants uncapped executions of the M5S4A pair / x4914 recorded. Owners' call; ECOS carries the concern only (§A5).
5. **`builder.py` drift bookkeeping** — recommended: record the `994901bf` doc-path correction in the programme-closure re-freeze scope list alongside the WU-3D five so the re-freeze scope is complete on day one. (No separate authority act required given the ruling.)

---

## Acceptance Criteria Closure

| AC | Requirement | Verdict | Evidence |
|---|---|---|---|
| AC1 | XM8 failures classified | **MET** — Expected Freeze Event, two provenance classes; ruling recorded | §3; §3.5 |
| AC2 | CLI Mode B failure fully explained | **MET** — producer, consumers, call graph, origin, usage, classification, exact remediation candidate | §4 |
| AC3 | Timeouts classified material/non-material | **MET** — all three non-material, not convergence-related (two = inherited R2; one = cap-limited aggregate) | §5 |
| AC4 | Single-pipeline architecture verified | **MET** | §7 |
| AC5 | Single authority chain verified | **MET** — ADR-0094 + `chord/ir/types.py` + single digest implementation; no competing canonicality introduced | §6; §7 |
| AC6 | No hidden compatibility architecture introduced by WU-3D | **MET** — prohibited-pattern grep zero; census clean; deletions unshimmed | §7; §2.2 |
| AC7 | Remaining findings disposition-ready | **MET** — four dispositions + one recommendation, each with owner/route | §9 |
| AC8 | Authority can determine WU-3 readiness | **MET** — recommendation: WU-3 ready for final disposition | §10 |

---

## Appendix — Evidence Index

| Evidence | Source |
|---|---|
| Authority full-suite run (consumed, primary) | `tests/results/ECOS/ECOS-A/WU-3D-full-testrun.json` |
| XM8 census re-run (read-only) | `python -m pytest tests/mvp/test_xm8_lockdown.py` — 2026-10-16, 3.70s, 6 subtest failures enumerated, 403 subtests + 3 tests green |
| WU-3D change set | `git status --porcelain` / `git diff HEAD --name-status` (2026-10-16) |
| `builder.py` archaeology | `git log -- chord/ir/builder.py`; `git show {bfe0ff37,994901bf}:chord/ir/builder.py \| shasum -a 256`; `git diff bfe0ff37 994901bf` (1 line, docstring path) |
| XM8 green at HITL-3 closure analysis | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md`, Method and Evidence Base (2026-10-13: 3 passed + 409 subtests) |
| R2 pair identity + ratification trail | ECOS `programme-debt-register.md` §B1/§A5; Batch-P `reconciliation-report.md` B2; `SUCCESSOR_INPUTS.md` §2 row 4; determination Part 6/Part 7 |
| S7 pin text + sibling absence | `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py:480–500`; corrected-pattern grep over `chorais/cli/` |
| Handler reality + wiring | `chorais/cli/cognition_integration.py:714–796` (body), `:807–808` (dispatch) |
| P3 consumer suite | `tests/test_hitl_3_batch_p_p3_cli_trace_persistence.py:61, 267–552`; full-run FAILURES section (absent ⇒ passed) |
| Batch-P authority for trace surface | Batch-P session log §9.2 (P-R6 D3), §12.1 (P-R9), P4 installed-reachability record |
| S7 supersession precedent | determination Part 5 (M/O incident record) |
| Runner cap mechanics | `chorais/chord/tools/chord_test_runner.py:102–104` (`TEST_TIMEOUT_SEC = 15`), `:240–247` (30s message), K-R3 3b heavy-file mechanism |
| x4914 battery construction | `tests/full_pipeline/test_full_pipeline_regression_suite_x4914.py:1–50` |
| Consumer/producer censuses | Import greps: `run_chord_source`, `RuntimeLoopV2(`, `compile_scena_ir_v2`, `pipeline_v2` across `chorais/**/*.py` |
| Prohibited-pattern check | Grep `v2_wrapper|v2_adapter|v2_bridge|legacy_forwarder|temporary_alias` across `**/*.py` — zero hits |
| XM8 authority ruling (received 2026-10-16) | Verbatim in §3.5 |

*WU-3E performed no code, test, manifest, ADR, or specification changes. Commit deferred to tranche-close.*