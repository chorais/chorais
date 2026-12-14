# WS1-OPENING-VERIFICATION-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Executor: Zed
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Classification: Mandatory opening gate record (commission §5 A3-6)
Status: COMPLETE — opening determination issued
Date: 2026-12-12
Baseline: main@5ddbb88c (verified: `git HEAD = 5ddbb88cb30ca26385314b6429d2b501a561ce1f`; only `.fugue/` governance files and workspace strays dirty; zero source files touched by this gate)

---

## 1. Baseline verification

| Check | Result | Evidence |
|---|---|---|
| Repository baseline | PASS | HEAD `5ddbb88c` (matches the readiness-package baseline); source tree clean |
| Unit regression baseline | PASS | `python -m pytest tests/unit -q -p no:cacheprovider` → **9687 passed, 12 skipped, 236 subtests passed, 0 failed/errors** in 165.19s (Python 3.12.16, pytest 9.1.1) — matches the recorded baseline |
| XM8 lockdown integrity | **FAIL AT BASELINE** | `python -m pytest tests/mvp/test_xm8_lockdown.py` → **4 failed, 3 passed, 399 subtests passed**. See §2. |

## 2. XM8 lockdown pre-existing drift — AUTHORITY-FACING FINDING (REQUIRES AUTHORITY)

The lockdown test fails **at the baseline commit itself** — `git status` over `chorais/`, `chord/`, `tests/` is clean at `5ddbb88c`, and the four files were independently re-hashed (`shasum -a 256`) matching the values the test computed. The manifest `tests/fixtures/mvp/lockdown_manifest.json` (397 entries, structurally intact) carries **stale frozen hashes** for:

| File | On-disk SHA-256 (at baseline) | Manifest frozen hash |
|---|---|---|
| `chorais/execution/node_executor.py` | `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` | `f0a6ced9…` (stale) |
| `chord/emitter/common.py` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | `c548a48c…` (stale) |
| `chord/ir/builder.py` | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` | `55d51be5…` (stale) |
| `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | `ddcf2f1f…` (stale) |

**Disposition:** NOT repaired (commission §11: "No hash manifest may be silently updated merely to restore a passing test"). The pre-existing drift plus the commission's authorised pinned-surface modifications (§11: `admission.py`, `run_chord.py`, `scena/ast.py`, `stage_executor.py`, `ir/builder.py`, conditional `context_builder.py`) will be bundled into **one re-freeze request under the established Authority procedure** (`AUTHORITY-AD-XM8-REFREEZE-01` + execution record + `AD-XM8-REFREEZE-CLOSE-01`, `.fugue/future/fcqr/`), with before/after digests recorded per Addendum B §B.5. Note: `chord/ir/builder.py` is both a Class-B permitted surface AND a stale manifest entry — its "original pinned state" recorded at this gate is the on-disk digest above, not the manifest value; this divergence is disclosed, not concealed (ST-11 honoured).

## 3. A3-1 — Unbound-target behaviour

**Classification: PASS WITH RECORDED LIMITATION** (blocking defect found; its correction is explicitly authorised within Class B).

Dispatch path: `run_chord_source` (`chord/bootstrap/run_chord.py:612–798`) wires `DefaultStageExecutor` with `DefaultToolInvoker(DefaultProviderAdapter(ProviderBackedWorkspaceAdapter))` (`:716–723`, `:682–687`); tool stages dispatch via `_execute_tool_stage` (`chorais/runtime/stage_executor.py:256–340`) → `_invoke_tool` (`:1087–1141`) → `DefaultToolInvoker.invoke` (`chorais/runtime/tool_invoker.py:111–329`) → `DefaultProviderAdapter.bind_target`/`invoke` (`provider_adapter.py:194–253, 288–354`) → `ProviderBackedToolExecutor.execute` (`provider_backed_tools.py:90–188`).

| Case | Outcome | Evidence |
|---|---|---|
| (a) Unknown tool id | **EXPLICIT FAIL** — typed `runtime.tool.unsupported_capability`; loop terminates `unhandled_error` | `provider_backed_tools.py:100–112` (check `:107`); envelope conversion `provider_adapter.py:331–346`; invoker error result `tool_invoker.py:237–249`; stage error `stage_executor.py:336–338, 371`; router `terminate_error` `transition_router.py:97–104` |
| (b) Known id, capability/provider unresolvable | **EXPLICIT FAIL** — `runtime.tool.provider_not_found` / `provider_disabled` / `capability_mismatch` | `provider_backed_tools.py:119–140`; binding layer `provider_binding_v1.py:135–169, 185–199`; typed at `tool_invoker.py:199–222` |
| (c) Arguments fail to resolve | **EXPLICIT FAIL** — `runtime.tool.invalid_arguments` or canonical `__binding_error__` | memory-op binding errors `stage_executor.py:765, 796, 820` extracted `:1403–1417` → error `:315–318`; arg validation `provider_backed_tools.py:286–358` |
| (d) Custom stage carrying `config["invocations"]` | **SILENT SUCCESS — BLOCKING DEFECT** | `_execute_custom_stage` (`stage_executor.py:183–191`) unconditionally returns `StageResult(status="success")`; never reads `payload["invocations"]` (which IS carried intact — `scena/ast.py:304–321`); no events, no diagnostic; router continues normally. Trace shows `tool_invocations: 0` with success (`runtime_loop.py:374`) — recoverable only by diffing trace against plan |

**Blocking defect statement (per commission A3-1):** the silent-success defect in (d) is recorded. **ST-7 does not fire**: its correction — making `_execute_custom_stage` either dispatch or emit a loud typed diagnostic for invocation-bearing stages — is precisely the authorised Class-B surface B3 (`chorais/runtime/stage_executor.py`, "Prevent invocation-bearing custom stages from silently succeeding without execution"). Declarative-only custom stages (no invocations) must remain legitimately successful — the loud path must key on the presence of invocations, not `stage_kind` alone.

Recorded observations (not defects): capability-discovery fallback (`provider_adapter.py:95–102`) and `_unbound_target` (`:218–227`) degrade validation metadata but never substitute results — the vocabulary check at `provider_backed_tools.py:100–112` always fails explicitly. The schema gate (`tool_invoker.py:479–488`) validates against *authored* invocations (`context_builder.py:196–218`), not the frozen vocabulary — anti-forgery, not vocabulary enforcement; lower layers remain decisive. Missing binding paths resolve to `None` (`stage_executor.py:1392–1401`) and fail downstream as argument errors rather than binding errors — explicit, but mis-attributed.

## 4. A3-2 — Binding resolution (`_resolve_bindings`)

**Classification: PASS WITH RECORDED LIMITATION** (multiple carriage gaps confirmed; every gap's remedy lives in the authorised Class-B schedule; no excluded surface implicated).

Mechanism: `_resolve_bindings` (`stage_executor.py:554–574`), `_resolve_binding` (`:576–609`), `_lookup_path` (`:1392–1401`); per-stage binding configs at `:213–219` (prompt), `:306–314` (tool), `:488–498` (terminal), `:525–535` (error).

| Verification point | Verdict | Evidence |
|---|---|---|
| Authored argument preservation | **CONFIRMED DROPPED at runtime consumption** | Authored `arguments` survive chord IR → scena AST → expansion → canonicalisation → `ExecutableStage.payload` (wholesale dict copies: `scena/ast.py:235–250, 304–321`; expansion `context.py:46–56`, `determinism.py:112–122,147–155`, `metadata_resolution.py:218–226`, `overlay_application.py:86–96`; `stage_normalisation.py:107–133`; `executable_plan.py:221–228`) — but **no production code reads `inv.get("arguments")`**; the sole runtime reader of `invocations` (`context_builder.py:198–212, 230–251`) extracts only `kind` and `target`. The executor's live `input_bindings` channel is populated by nothing (sole producer sets `{}`: `assembly_lowering.py:205–210`) |
| Typed value carriage | PARTIAL | Chord side typed (`chord/ir/types.py:696–706`, provenance `:75–81`); type/provenance metadata erased at the scena boundary (`scena/ast.py:17–33` `_to_python_value`); no runtime type checking (`:576–609`) |
| Binding precedence | Mapped | No global ladder — per-binding `source` discriminator (`:585–609`); tool-local key wins over flat mapping (`:306–307`); no defaults, no required-input mechanism anywhere |
| Provider identity propagation | REACHED with caveats | `stage_executor.py:300–305` chain terminates in fabricated literal `"tool-provider"` (`:305`); scena defaults `provider_id` to `"default"` (`ast.py:318–319`); `_bind_providers` fail-closed (`runtime/context.py:966–982`); **no producer of `model_provider_id` exists in `chorais/chorais/**`** — chord-pipeline prompt stages hit typed `runtime.policy.provider_missing` (`stage_executor.py:201–210`) |
| Failure on unresolved required inputs | **SILENT DEFAULT** | Missing path → `None` argument (`:1392–1401`); unknown `source` → binding spec passed through verbatim (`:609`); only loud binding failures are memory-op errors (`:750–820`), missing `tool_ids` (`:263–274`), missing prompt provider (`:201–210`) |

All remedies map to authorised Class-B Areas 3 (argument carriage, `stage_executor.py`), 4 (provider validation, conditional `context_builder.py`), 5 (`ir/builder.py`), 1 (`scena/ast.py`).

## 5. A3-3 — Custom-stage diagnostic compatibility

**Classification: PASS WITH RECORDED LIMITATION** — blast radius **MATERIAL**; changes proceed only with explicit recorded fixture rewrites (B7 forbids silent rewrites).

Mechanism: unanchored stages default `stage_type="custom"` (`chord/ir/builder.py:1068–1076`); the silent path is exclusively the `custom` branch (`stage_executor.py:183–191`) — unknown non-custom kinds already fail loudly (`runtime.stage.unsupported_stage_type`, `:175–181`). **Every unanchored stage in every shipped chord source is a custom stage**, and all `tool` invocations in shipped sources are currently no-op'd.

Blast radius if invocation-bearing custom stages fail loudly (verified assertions):

- Tests: `tests/test_golden_runtime.py:70–86` · `tests/mvp/examples/test_examples_golden_x107.py:71–83` · `tests/mvp/test_xm7_full_system_validation.py:206–226` · `tests/mvp/onboarding/test_onboarding_golden_x108.py:81–89` · `tests/mvp/scena/test_scena_library_golden_x103.py:72–74` · `tests/ecos_hello/test_ecos_hello_consumer.py:505–533` (EH-06 pinned replay digest) · `tests/unit/test_query_propagation_x10.py` (4 runtime tests over `tests/fixtures/chorus/full.chord:54–74` — 3 unanchored invocation-bearing stages).
- **Accepted fixture families requiring explicit recorded rewrites (flagged, no silent rewrite):**
  1. `tests/golden/{simple,multi_stage,transitions,governance,expansions,invocations}/runtime_result.json` — goldens faithfully recording the ratified no-op contract (e.g. `simple/runtime_result.json`: `stage_type:"custom"`, `tool_invocations:0`, `status:"success"`).
  2. `ensemble/onboarding/examples/*/expected_canonical.json` (`runtime_result_digest` pins).
  3. `tests/ecos_hello/expected/replay_digest.txt` + `records/EH-06-replay-record.json`.
- Shipped examples relying on the silent no-op: `examples/chord/*.chord`, `ensemble/examples/**` (8 gallery), `ensemble/onboarding/**` (3).
- **Unaffected / must remain so:** declarative-only custom stages (e.g. `stage Complete {}`, `full.chord:71`) are legitimately successful and MUST stay successful — the loud diagnostic must key on invocation presence. Parse/IR-level tests, typed-stage-constructed tests, and visualise-plan goldens unaffected (enumerated in the investigation report).

## 6. A3-4 — Sutarti hub gate

**Classification: PASS WITH RECORDED LIMITATION.**

- Route: `POST /api/execute` (`sutarti/web/api.py:547–589`) → `SutartiRuntime.execute` (`sutarti/runtime/core.py:260–309`) → `_execute_via_chorais` (`:484–516`) → `run_chord_file` directly — **the hub is never used on the chord path; the gate is purely an availability precondition** (`core.py:289–295`: chord-file execution requires `self.chorais_runtime_hub` truthy, else `{"error": "No Chorais runtime available"}`).
- **Does it block otherwise-valid chord execution? CONDITIONAL YES** — any deployment where hub construction fails (`sutarti/cli/main.py:365–367` catches ALL exceptions → `None` with stderr warning only) or where the runtime is built programmatically without a hub. `sutarti start` in a healthy environment wires a real hub (`:577–588`) and does not block. The congregation path bypasses the gate entirely (`core.py:296–301`).
- **Parity liability (extends G-2):** the gate refusal is an unstructured return value — no `status` key (`core.py:295`) — after which `execute()` records `status="completed"` (`:305–309`) and the transport returns **HTTP 200 with `status:"completed"`** (`api.py:585–589`), the failure visible only via the bare `error` key. This breaches EBC-1F failure-typing at the transport attribution level and no test covers the branch. **Sutarti is NOT modified under this commission** (A3-4 constraint); the divergence is recorded, and SP-15 negative-path assertions against Sutarti must compare CAUSE (the `error` key), not encoding/status (per WS1-D: "presentation differences explicitly recorded").
- **SP-15 Sutarti leg is achievable without excluded-surface modification:** construct `SutartiRuntime` with a wired hub and serve via `create_sutarti_api(runtime)` (`sutarti/web/api.py:255–265`); real-hub construction instantiates `RuntimeRegistryHub` and `ProviderRegistry` via the existing helper (`sutarti/cli/main.py:344–367`) — excluded surfaces are *exercised, never modified*. **Authority clarification flagged:** whether test-time *instantiation* of `RuntimeRegistryHub` constitutes "hub.py contact" under the CS-P4-excluded posture is undefined in the ratification; the Executor's reading is that contact = modification (instantiation via existing public wiring is consumption), but this reading is submitted for Authority visibility and will be restated in the SP-15 evidence.
- Existing coverage: `tests/unit/test_al5wp2_corrections.py:215–217, 248–250` — the only unit tests of the chord path, which clear the gate with a bare `object()` (the gate is truthiness-only); no test pins the refusal branch (recorded gap).

## 7. A3-5 — Chord CLI pathway

**Classification: PASS.**

- `chord run` (`chord/cli.py:528–535`) → `run_test_runner_pipeline` (`chord/test_runner/cli.py:56`) → `runtime_adapter.execute_runtime` (`:120`) → `run_chord_source` (`chord/test_runner/runtime_adapter.py:31`) → `DefaultRuntimeLoop.run` (`chord/bootstrap/run_chord.py:725–792`).
- The "Mock fallback" (`chord/cli.py:536–549`) triggers **only** when `run_chord_file` is a `unittest.mock.Mock` — i.e. exclusively under in-process test patching (`tests/unit/test_cli_run_chord_x5410e.py:65,77`). It is a `unittest.mock` sentinel branch, **not** a Mock-provider execution path. In any real or subprocess invocation the production pipeline runs unconditionally; there is no flag/env/config diversion.
- G-4 clarified: the genuine divergence between branches is error handling (pipeline catches all → reporter error, exit 1, evidence persistence `chord/test_runner/cli.py:184–204`; fallback catches only `ChordIngestionError`), not the runtime — both branches reach the same canonical runtime.
- **Conformance-test invocation form:** subprocess `chord run <file.chord>` (full production surface, evidence persistence, truthful exit codes) or programmatic `run_chord_source(source)`; **never** in-process patching of `chord.cli.run_chord_file` (activates the legacy fallback and contaminates evidence). Note: patching with a plain function would be silently ignored by the pipeline branch — false-positive risk recorded.
- Convergence re-verified: `chorais run` default mode (`chorais/cli/main.py:1040`) and `chord test` (`chord/cli.py:552–561`) converge on `run_chord_source`. **Recorded counterexample (non-blocking):** `chorais run --mode replay` / `--envelope-in` / `--replay-golden-validate` (`chorais/cli/main.py:1017–1038`) routes to `run_runtime_pipeline` (`chorais/cli/runtime_cli.py:342–420`), not `run_chord_source` — outside SP-15 scope (which covers default mode) and recorded honestly.

## 8. Authority-envelope confirmation

All proposed behavioural changes remain within the issued authority:

- Class A: `chorais-probe` distribution (new, unpinned); minimal YAML manifest loader (new, unpinned); A-1 version carrier confined to `chorais/execution/admission.py` version-sourcing expressions (pinned, one re-freeze); additive SP tests.
- Class A2: new unpinned bridge module at the workspace-adapter seam + narrow `chord/bootstrap/run_chord.py` workspace-adapter construction/injection changes (`:672–687, 716–723` region) with authorised XM8 re-freeze. Frozen vocabulary and `provider_backed_tools.py` untouched (bridge stop condition §4.7).
- Class B: `scena/ast.py`, `stage_executor.py`, `ir/builder.py`, `canonicalisation/engine.py`, `drift_guard.py`, conditional `context_builder.py`, new `chord/conformance/dispositions.py`, tests/examples.
- Excluded surfaces: none requires modification on the evidence of A3-1..A3-5. The A3-1 silent-success remedy and the A3-2 carriage remedies both live inside Class-B files. Sutarti is not modified.

## 9. Opening determination

**PASS WITH CONDITIONS.**

Behavioural implementation MAY commence within the issued authority, subject to:

1. **C-O1:** The XM8 pre-existing drift (§2) is carried as an Authority-facing finding; the single re-freeze request under the established procedure covers the 4 stale entries plus all authorised pinned-surface modifications, with digests recorded per Addendum B §B.5. No manifest edit before that request.
2. **C-O2:** The A3-1 blocking defect (silent success of invocation-bearing custom stages) is corrected only within the authorised Class-B B3 surface; declarative-only custom stages remain legitimately successful; loudness keys on invocation presence.
3. **C-O3:** The three accepted golden/digest fixture families identified in A3-3 are updated only as explicit, recorded rewrites in the implementation report (D2/D9) — never silently.
4. **C-O4:** Sutarti is not modified; SP-15's Sutarti leg uses pre-wired `SutartiRuntime` construction; the CS-P4 "contact" instantiation reading (§6) is submitted for Authority visibility.
5. **C-O5:** Conformance tests invoke execution via subprocess `chord run` or direct `run_chord_source`; no in-process patching of `chord.cli.run_chord_file`.

No item classified BLOCKED. No ST-1..ST-12 condition met at opening. Phase 1 may begin.

End of WS1-OPENING-VERIFICATION-01.
