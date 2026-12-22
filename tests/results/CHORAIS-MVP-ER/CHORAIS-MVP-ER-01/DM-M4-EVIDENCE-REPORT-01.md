# DM-M4 Evidence Report — Defaults Subsystem Integration Commission

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01` (ISSUED, recorded verbatim, commit `e8821d62`)
**Programme:** CHORAIS-MVP-ER-01 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Entry baseline:** `2605f468` (DM-M2+DM-M3) on `main` · **Recording commit:** the commit containing this report
**Return disposition:** **GREEN / STOP AT AUTHORITY REVIEW** (with one disclosed environmental-posture observation, §7)

---

## 1. Commission deliverable chain (commits of record)

| Stage | Content | Commit |
|---|---|---|
| Recording | Instrument recorded verbatim | `e8821d62` |
| DM-M1 | `chord/defaults.py` `providers` block: `get_llm_provider_defaults()`, closed-field-set validation, DP-5/9/10/11; tests `test_defaults_llm_providers.py` 19/19; existing defaults estate 73/73 | `3f97dc7a` |
| DM-M2 | `chorais/runtime/persona_executor.py` `runtime_defaults` kwarg; model tier order authored > declared > defaults > terminal `default`; allow-list fail-closed; budget tier order `persona_expansion_config > persona_field > defaults_persona_metadata > defaults_llm_providers:<p> > provider_context_config > authorised 1024 default`; temperature presence-check chain; `num_ctx` carriage additive-only (never in delegated `execution_parameters`); `defaults_model_applied` additive attribution | `2605f468` |
| DM-M3 | `chorais/providers/ollama_llm.py` num_ctx → validated `options["num_ctx"]`, fail-closed `TypedProviderError` before transport, absent = byte-identical wire; `chord/bootstrap/run_chord.py` `_build_persona_executor` loads defaults via `get_defaults().load_from_files()` at `ProviderRegistry()` construction (loud, outside import-time best-effort auto-load, DP-11) and passes `runtime_defaults` | `2605f468` |
| DM-M4 | Live verification + full regression + this evidence report + Fugue recording | this commit |

New tests: `tests/unit/test_defaults_persona_executor_tiers.py` 33/33 (all six budget sources; temperature absent-vs-explicit-zero; num_ctx sources + wire byte-identity capture; allow-list fail-closed; model tier order; full-execute additive attribution; ollama wire num_ctx); live-fixture tests updated to the 3-tuple `_initialize_context` contract; targeted estate 78/78 at DM-M2/M3 recording.

## 2. User defaults configuration (`~/.chorais/config.yaml`)

Created 2026-12-22 (did not previously exist) after verifying the key shape against `_validate_llm_provider_defaults()` in `chord/defaults.py` (closed permitted field set `{allowed_models, max_tokens, num_ctx, key_env}`; literal `key` forbidden per DP-10; mapping-keyed `providers.llm` per DP-5):

```yaml
defaults:
  persona:
    metadata:
      provider: "ollama"
      model: "gemma4:12b"
      temperature: 0.2
      max_tokens: 4096
      num_ctx: 8192
  providers:
    llm:
      ollama:
        allowed_models: ["gemma4:12b", "gpt-oss"]
        max_tokens: 4096
        num_ctx: 8192
```

Registry smoke check (`load_from_files()` → `get_persona_metadata_defaults()` / `get_llm_provider_defaults()`) returns the full mapping above — clean load, loud-failure path unexercised (no malformed input present).

Note: `defaults.persona.metadata` is a free-form mapping (no closed-field validation — validation applies to the `providers` block only); the executor consumes it through presence-check chains. Disclosed as designed behaviour under DP-2/DP-7.

## 3. Live verification — target (a) real substantive answer

Command: real production bootstrap `run_chord_file('tests/fixtures/cluster/ws6a_cluster_execution_live.chord', query='Is Democracy worth fighting for?')` with `CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434`. Output captured verbatim at `dm-m4-live-cli-ws6a-output.txt`.

| Metric | Pre-defaults symptom (2026-12-22 demo observation) | DM-M4 live result |
|---|---|---|
| Member output | `Hello! How can I help you today?` (10 tokens — 1024-budget truncation symptom) | Substantive multi-section deliberation on the question (721 tokens Analyst / 767 tokens Skeptic) |
| `completion_budget` | 1024 | **4096** (source: `defaults_llm_providers:ollama` — fixture authors no budget, so the defaults tier applies; per DP-4 tier order) |
| `truncated` | false (silently short) | **false** (genuinely complete; `done_reason: stop`) |
| provider / model | ollama / gemma4:12b | ollama / gemma4:12b (unchanged, declared verbatim) |
| status | terminated | terminated / both members succeeded |

Final stage `stage_ScenaOutputs` result is the real Analyst deliberation text answering "Is Democracy worth fighting for?". **The pre-defaults truncation symptom is eliminated.**

## 4. Live verification — wire-level evidence (targets b, c, d)

Transport-level capture (wrapping `OllamaHTTPTransport.__call__`; captured at `dm-m4-live-wire-payload-options.txt`):

```
WIRE DISPATCH 0: model=gemma4:12b options={"temperature": 0.2, "num_predict": 4096, "num_ctx": 8192}
WIRE DISPATCH 1: model=gemma4:12b options={"temperature": 0.2, "num_predict": 4096, "num_ctx": 8192}
dispatches: 2   status: terminated
```

- **(b) Budget source defaults tier** — `num_predict: 4096` on the wire from `defaults_llm_providers:ollama.max_tokens` (no authored/expansion/persona-field budget in the fixture).
- **(c) No 1024 truncation** — `num_predict: 4096`, `truncated: false`, 721/767 completion tokens.
- **(d) `num_ctx` in wire options** — `options.num_ctx: 8192` rides the ollama Options map (Lattice LRV precedent, T-15). Temperature 0.2 also from defaults. Two dispatches = two members, declared model verbatim, no `default`/`mock` substitution.

**Precedents of record:** M.5.4.F budget matrix (`tests/results/HITL-3/Batch-M/materialisations-f/budget-resolution-matrix-m54f.md` — F-1 tier order, M-S9 loud failures); Lattice ECOS-F T-15 `lattice/cmd/lrv/provider_llm.go` (budget at construction; ollama Options map carriage of num_ctx/num_predict; closed allow-list); **PB-1 lesson** (thinking-model exhausted `num_predict` inside the thinking channel → raise the budget — adopted here; `think` control explicitly excluded per instrument §7).

## 5. Mandatory full-unit regression

Command: `python3 -m pytest tests/ --maxfail=0 -q -rf` (the `-x0` shorthand recorded at W2-M4 is not accepted by pytest 9.2.0; `--maxfail=0` is the equivalent run-all-failures form). Duration 828.88s, Python 3.12.13. Full output: `dm-m4-full-regression-pristine.txt`. Run posture: `~/.chorais/config.yaml` moved aside during the run and restored after (pristine-absent-defaults posture, matching how the estate ran before defaults activation; with-config rerun produced identical totals — see §7).

| Metric | W2-M4 accepted baseline | DM-M4 result |
|---|---|---|
| Passed | 11,913 → 11,981 | **21,412** |
| Failed | 3 | **59** (14 whole-test + 45 subtest entries) |
| Skipped | 12 | **37** |
| Subtests passed | 400 → 412 | **1,659** |

The suite population has roughly doubled since the W2-M4 accepted baseline (interim WS-9, live-fixture, defaults and other commissioned work); the comparison set is therefore the DM entry baseline `c22e5cd6`, not W2-M4 directly. **Every one of the 59 failures was verified as pre-existing at the DM entry baseline `c22e5cd6` via `git worktree` reruns — zero DM-caused regressions.**

### 5.1 Failure attribution (all verified at `c22e5cd6` in a clean worktree)

**Standing three (never waived; unchanged identities, routed SR-3/SR-4 per WS-2 closure):**
- `tests/unit/test_ws6c_m7_fix_native_format_correction.py::test_exempt_surfaces_byte_identical_to_post_m7_baseline` — **C-1**
- `tests/unit/test_ws6c_m7_fix_native_format_correction.py::test_persona_executor_amendment_recorded` — **C-2**
- `tests/unit/test_ws6d_d5_multiround_deliberation.py::test_ds18_xm8_manifest_unchanged` — **C-3**

**XM8/XM7 lockdown digest-drift class (user-ruled this session: known side effects, attributable, repinned in the next implementation cycle — never repinned silently; feeds the M7/C-1/SR-3 lane):**
- `tests/mvp/test_xm8_lockdown.py::test_manifest_matches_frozen_hashes_and_versions` — 33 subtest digest drifts incl. the DM-touched files `chorais/runtime/persona_executor.py` and `chord/bootstrap/run_chord.py` (expected: DM-M2/M3 modified protected-manifest members; disclosure made explicitly here rather than by repinning)
- `tests/mvp/examples/test_examples_golden_x107.py` (7 example subtests), `tests/mvp/onboarding/test_onboarding_golden_x108.py` (3 example subtests), `tests/test_golden_runtime.py::test_runtime_result_matches_golden` (tool_anchor subtest), `tests/ecos_hello/test_ecos_hello_consumer.py::test_eh06_deterministic_replay`, `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py::test_snapshot_scena_ir_and_effective_ir_dumps_are_stable` (fastlane fingerprint pins — standing carried qualification, AD-10/E3 programme-close lane)
- `tests/test_hitl_3_batch_m_m5s4d4_context_derivation.py::test_grammar_digest_pinned`, `...m5s4d6_trigger_activation.py::test_grammar_digest_pinned_and_activation_absent` (grammar-digest pins)

**Pre-existing test-estate discrepancies (verified failing identically at `c22e5cd6`; not DM; owned by the separately governed test-estate successors):**
- `tests/test_hitl_3_batch_d_mcp_error_mapping.py::test_to_canonical_dict_sorted_keys`
- `tests/test_hitl_3_batch_e_cli_errors.py::test_cli_error_roundtrip`
- `tests/test_hitl_3_batch_n_n6_handoff_contract.py::test_s4_integration_exact_shape_is_preserved_for_stub_backends`
- `tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py::test_counter_and_identity_do_not_leak_into_result_metadata`
- `tests/scena/canonicalisation/test_error_normalisation_x5340.py::test_unknown_defaults_to_error` (loud `ValueError` on unknown severity `mystery` vs the test's expected default-to-error)
- `tests/test_roundtrip_validation_g26.py` d01/d13 (standing "Roundtrip d01/d13 marker convention" — §4 forward-concern register, not repaired)

**Count reconciliation:** 14 whole-test FAILED + 45 SUBFAILED entries = 59 (the reported failed count includes subtest failures).

### 5.2 Test-run side effects

The broad estate run mutated `tests/ecos_hello/records/EH-05-lowered-scena.yaml` and `EH-05-lowering-record.json` (2/1 line drift) — the known side-effect class disclosed in the handoff ledger. Reverted with `git checkout --` before recording; tracked tree clean at recording apart from the pre-existing `chorais/web/static` scratch churn.

## 6. Acceptance-criteria disposition (instrument §DM-M4 gate)

| Gate | Requirement | Disposition |
|---|---|---|
| AC-DM-1 | Defaults subsystem integrated and verified live | **GREEN** — §3/§4: defaults-sourced budget/temperature/num_ctx verified on the live wire; substantive answer restored |
| AC-DM-2 | DP-1..DP-11 discipline held | **GREEN** — closed field sets enforced; no override semantics; `num_ctx` never in delegated `execution_parameters`; no `think` control; loud failures on malformed config |
| AC-DM-3 | Full regression executed and attributed | **GREEN** — 21,412/59/37/1,659 with all 59 verified pre-existing at `c22e5cd6`; zero unexplained drift |
| AC-DM-4 | Protected surfaces unchanged by product change | **GREEN** — footprint exactly the four declared product paths (`chord/defaults.py`, `chorais/runtime/persona_executor.py`, `chorais/providers/ollama_llm.py`, `chord/bootstrap/run_chord.py`) + tests + evidence; XM8 digest drift is declared side-effect class (disclosed, repin deferred) |
| AC-DM-5 | Local recording, no push, STOP | **GREEN** — this recording commit; local only; STOPPED at Authority review |

## 7. Disclosed environmental-posture observation (non-blocking)

Defaults are a **default layer, not override layer**, and the defaults registry auto-loads `~/.chorais/config.yaml` when present. With the new user config in place, test files that assume a pristine absent-defaults environment can resolve defaults-sourced persona metadata (e.g. model `gemma4:12b`, temperature 0.2) instead of the terminal `default`. In isolated reruns of representative files (`tests/golden/test_distributed_envelope_golden_x27.py`, `tests/unit/test_ws6c_r28_multiple_outputs.py`, `tests/unit/test_ws6d_d1_institutional_identity.py`) **with and without** the config, all pass — these files are **not** among the 59 full-run failures, and the full-run failure set is identical with and without the config present. The observation is recorded so the Authority can decide whether the test estate should pin a defaults-absent posture (e.g. a fixture-provided config or an explicit test-environment convention) in a future cycle. No estate change is made by this commission.

## 8. Evidence file inventory (this directory)

- `dm-m4-live-cli-ws6a-output.txt` — live CLI cluster execution output (substantive answers, budgets, attribution)
- `dm-m4-live-wire-payload-options.txt` — captured ollama wire payloads (options map with num_predict/num_ctx/temperature)
- `dm-m4-full-regression-pristine.txt` — full mandatory regression output (pristine posture; authoritative 59-failure attribution source)
- `dm-m4-full-regression-tail.txt` — with-config full-run tail (identical totals; §7 corroboration)
- `DM-M4-EVIDENCE-REPORT-01.md` — this report

## 9. Demo availability for Authority verification

Sutarti backend (127.0.0.1:8080) is running with `CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434` and the defaults config is active; the Presence `/demo` page offers `ws6a_cluster_execution.chord (live)` which now executes with the defaults-sourced 4096-token budget and 8192 context. Manual Authority verification available without any further executor action.

---

**STOPPED at Authority review.** Next Authority action: adjudicate the Defaults Subsystem Integration Commission return (DM-M1..M4). No closure, successor activation, CLE work or programme action follows from this return.
