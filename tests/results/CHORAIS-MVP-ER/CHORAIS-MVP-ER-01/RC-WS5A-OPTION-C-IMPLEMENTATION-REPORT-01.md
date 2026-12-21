# RC-WS5A-OPTION-C-IMPLEMENTATION-REPORT-01

**Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-IMPLEMENTATION-COMMISSION-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Methodology:** FM-M9 · **Date:** 2026-12-21
**Concern:** RC-WS5A-TOOL-BINDING-01 · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Disposition:** GREEN — ACCEPT requested; STOPPED before W7-M7; no remote push.

---

## RC-IMP-D01 — Opening Baseline and Certified-Surface Register

| Surface | Commission SHA-256 | Verified pre-edit | Post-edit SHA-256 | Modified |
|---|---|---|---|---|
| `chord/bootstrap/run_chord.py` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | YES (recomputed) | `55aba185eb4630dcddd0c76891309728cd953e9ffffdbab605e317cf6c3cbbc7` | YES — sole behavioural surface |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` | YES | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` (unchanged) | **NO — conditional companion surface not needed** |

- Both surfaces verified XM8 members pre-edit; XM8 manifest live: `43060214…` / X.M.8 / 405 members / LOCKED / untouched.
- Working tree at entry: `55b42d02` tracked tree clean; instruments recorded verbatim in `55b42d02`.
- No excluded/restricted surface touched: grammar/parser, transports, `provider_adapter.py`, `provider_backed_tools.py`, `provider_binding_v1.py`, Registry stewardship, retry/recovery, CCE — all unmodified.

## RC-IMP-D02 — Provider Identity Namespace Join

Entire change inside `_to_persona_runtime_context` (`chord/bootstrap/run_chord.py`, +52/−2):

1. `declared_provider_ids` initialised from the existing providers-block registry keys (`provider_names`) — key semantics preserved as the base population.
2. Inner `provider_id` values declared inside providers-block registry entries are added (string, non-empty).
3. Authored stage/invocation-level `provider_id` values are added from `stage_config["invocations"]` and `stage_config["parallel_invocations"]` (string, non-empty, **excluding the synthetic `"default"`**).
4. `provider_identities = sorted(declared_provider_ids)` — deterministic order.
5. `capability_profile.providers = tuple(provider_identities)`; `governance_metadata["provider_allowlist"] = provider_identities`.
6. `provider_bindings.setdefault(identity, identity)` appended **after** the existing key bindings and the `"default"→first-key` mapping, so existing key semantics win and no prior behaviour is overwritten.

Collection semantics mirror EBC-1B acceptance (`chorais/runtime/context_builder.py`): with a providers block present, EBC-1B has already rejected unresolvable authored values upstream of this seam; with no block, the authored values are themselves the declarations. The join widens eligibility **only** by authored, EBC-1B-accepted declarations. No global built-in registration. No implicit substitution or fallback: undeclared identities remain outside the profile and keep failing membership/binding exactly as before (N01/N05/N06/N07/N08).

## RC-IMP-D03 — EBC-1B Compatibility

- EBC-1B validation reused, not duplicated: `context_builder.py` unmodified; the join consumes the same accepted value semantics.
- F02: providers-block example with declared `provider.default` → EBC-1B accept, exit 0.
- N01: block + undeclared `provider.nonexistent` → EBC-1B `ChordIRError` ("missing provider: provider.nonexistent … not declared in the provider registry"), exit 1 — upstream rejection unchanged.
- Key-based lookups and the synthetic `"default"→first-key` persona-stage binding unchanged (F03/F04 evidence).

## RC-IMP-D04 — Production CLI Conformance (FM-M9 ordinary-CLI gate)

Ordinary documented CLI, no plugin posture, PYTHONPATH popped:
`.venv/bin/python -m chorais.cli.main run <chord> --output json`

| Example | Exit | Envelope | Result |
|---|---|---|---|
| `example1_basic` (onboarding) | 0 | `runtime.success` | `llm_generate` execution success; `provider_binding` capability `llm.generate`, provider "Provider Default" |
| provider-selection workflow | 0 | `runtime.success` | F06/F14 evidence |
| Ensemble + onboarding representative corrected examples (Phase C estate, 10 examples) | 0 | `runtime.success` | `tests/results/.../RC-WS5A-OPTION-C-FIXTURES/test_rc_ws5a_production_conformance.py` 10 passed |
| Governance refusal probe (N04) | 1 | error envelope | `runtime.policy.tool_disallowed` |
| Negative admission probes (N01/N02/N03/N05/N07) | 1 | error envelope | distinct typed codes, zero executions |

A plugin-only success does NOT satisfy this gate; all evidence above is ordinary-CLI.

**Observed counter semantics (recorded qualification, not a defect):** `observability_report.total_tool_invocations` counts invocation **attempts** — `stage_executor._invoke_tool` increments `state.tool_invocation_counter` before governance admission inside the invoker — so a refused attempt yields 1 with zero executions. This is attempt-counting evidence carriage in a restricted surface; unchanged by this commission; F10/N04 assert zero *executions* (no `execution_status == "success"` anywhere in the document, empty stage payload, refusal error evidence present) rather than a zero attempt counter.

## RC-IMP-D05 — Sutarti Delegation Compatibility

- Topology verified: `sutarti/runtime/core.py` imports `from chord.bootstrap.run_chord import run_chord_file` → same canonical bootstrap boundary; no web-specific provider-binding path exists.
- F15: in-process `run_chord_file(example1_basic)` → status `terminated` / `normal_no_transitions` through the corrected bootstrap path (deterministic delegated-execution fixture; no live web server or real provider required, per commission qualification).

## RC-IMP-D06 — Governance and Negative Paths (RC-IMP-N01..N10 — 10/10 PASS)

| Gate | Result |
|---|---|
| N01 undeclared provider rejected | PASS — EBC-1B `ChordIRError` (block) / `runtime.binding.provider_not_found` (no block) |
| N02 disabled provider rejected | PASS — `runtime.binding.provider_disabled` |
| N03 capability-incompatible provider rejected | PASS — `runtime.binding.capability_mismatch` |
| N04 governance refusal → zero execution calls | PASS — `runtime.policy.tool_disallowed`; no `execution_status: "success"` anywhere; empty stage payload; `__last_error__` present; attempt counter = 1 (attempt semantics, see D04) |
| N05 missing provider fails explicitly | PASS — `runtime.binding.provider_not_found`, hint exactly `default` |
| N06 synthetic "default" not silently substituted | PASS — hint remains `"default"`; `provider.default` absent from failure envelope |
| N07 unknown provider remains rejected (both block states) | PASS |
| N08 no unauthorised provider fallback | PASS — all five negative probes end as explicit failures, zero success envelopes |
| N09 no model-level authorisation claim | PASS — provider-level admission only; no authorisation-claim keys introduced |
| N10 replay does not re-resolve provider configuration | PASS — replay consumes the recorded envelope; provider identity from journal |

## RC-IMP-D07 — Provenance and Replay Preservation

- F16: `--envelope-out` capture (EM01..EM16) → `--mode replay --envelope-in`; replay exit 0; normalised accumulated-outputs digest run == replay (normalisation: `{invocation_id, invocation_timestamp}` — live run v4 UUID + real timestamp vs deterministic replay v5 UUID + epoch timestamp, a legitimate recording-vs-replay difference); `provider_binding` equality run == replay.
- W7-M5 model-attribution evidence and MVP-R1 recorded replay untouched (W7-M5 R-29 runner 16/16; MVP-R1 runner 41/41; W7-M6 runner 44/44).

## RC-IMP-D08 — RC-IMP-F01..F16 (16/16 PASS)

Executed by `RC-WS5A-OPTION-C-FIXTURES/rc-imp-fixture-runner-01.py`; evidence in `rc-imp-evidence/` + manifest `rc-imp-fixture-manifest.json`. Final runner return: **26/26 gates PASS** (F01..F16 + N01..N10).

F01 parse · F02 EBC-1B accept · F03 bootstrap carriage · F04 capability profile (sorted, deduped, deterministic) · F05 discovery record · F06 binding selects intended provider · F07 `llm_generate` bound execution · F08 typed result · F09 governance admission · F10 governance refusal · F11 disabled rejected · F12 capability mismatch · F13 shipped basic example plain-CLI · F14 provider-selection workflow plain-CLI · F15 Sutarti delegation · F16 recorded replay identity preservation — all PASS.

## RC-IMP-D09 — RC-IMP-N01..N10 evidence

See D06; per-gate evidence files (`N01..N10.json/.err`) in `RC-WS5A-OPTION-C-FIXTURES/rc-imp-evidence/`.

## RC-IMP-D10 — RC-IMP-AC01..AC14 Matrix (14/14 PASS)

| Gate | Requirement | Result |
|---|---|---|
| AC01 | Baseline and certified surfaces verified | PASS — D01 (both SHAs recomputed pre-edit) |
| AC02 | Only authorised identity-join surfaces modified | PASS — `run_chord.py` only; `context_builder.py` companion NOT needed (SHA unchanged; EBC-1B collection for blockless examples sourced from `runtime_context.stage_graph`) |
| AC03 | EBC-1B semantics reused | PASS — D03 |
| AC04 | Declared provider identities discoverable | PASS — F04/F05 |
| AC05 | Existing key-based semantics preserved | PASS — keys base the join population; `"default"→first-key` mapping intact (F03) |
| AC06 | No implicit fallback introduced | PASS — N06/N08 |
| AC07 | Governance admission preserved | PASS — F09/F10/N04 |
| AC08 | Capability restrictions preserved | PASS — F12/N03 |
| AC09 | Plain CLI bound-tool execution demonstrated | PASS — F13/F14 + Phase C 10/10 |
| AC10 | Sutarti delegation compatibility demonstrated | PASS — F15 |
| AC11 | W7-M5 provenance preserved | PASS — R-29 runner 16/16 |
| AC12 | W7-M6 replay preserved | PASS — W7-M6 runner 44/44 |
| AC13 | Fixtures + negative paths PASS | PASS — 26/26 |
| AC14 | XM8/M7 drift fully attributed | PASS — D11 |

## RC-IMP-D11 — Targeted Regression and XM8/M7 Drift

**Milestone runners (all green):**

| Population | Result |
|---|---|
| MVP-R1 replay runner | 41/41 PASS |
| MVP-R2 fixture runner | 16/16 PASS (after Option C graduation, below) |
| W7-M5 R-29 attribution runner | 16/16 PASS |
| W7-M6 replay runner | 44/44 PASS |
| Phase C conformance estate | 10/10 PASS |

**pytest populations (all green):** bootstrap/CLI/EBC (`test_run_chord_x5410c`, `test_cli_run_chord_x5410e`, `test_bootstrap_governance_x881`, `test_provider_binding_v1_x1355`, x142 `test_provider_scena_x142`) 42 passed · WS7 M1–M4 + WS5-A/B/C + WS-3 358 passed + 4 subtests · governance/EMR/replay/provider-adapter 174 passed · CLI production (`test_cli_chord_runner_x27`, `test_cli_output_parity_h3`, `test_ciet_2_9_7_cli_validation_x2907`) passed.

**XM8 lockdown:** 52 passed, **19 digest subfailures = 18 previously attributed members (14 pre-attributed WS-7 + 2 W7-M5: `persona_executor.py`, `institutional_provenance.py` + 2 W7-M6: `replay_contract.py`, `replay_harness.py`) + 1 NEW attributed member: `chord/bootstrap/run_chord.py` → `55aba185…`, the Authority-authorised certified surface.** Drift ledger now 19 attributed members, additive; **zero unexplained drift; NO re-freeze**. `context_builder.py` SHA verified unchanged.

**M7 preservation:** `test_ws6c_m7_fix_native_format_correction.py` — exactly the 2 known never-fix failures (M7 exempt-surface digest, persona M7 pin); DS18 stale-manifest constant (`test_ws6d_d5_multiround_deliberation.py::test_ds18_xm8_manifest_unchanged`) known never-fix, unchanged. All three attributed pre-existing; no re-pin.

**MVP-R2 runner Option C graduation (F13/F15):** the runner's F13 encoded the pre-Option C recorded limitation (shipped example exit 1 `runtime.binding.provider_not_found`) as expected behaviour, explicitly marked "successor-owned, RC-WS5A-TOOL-BINDING-01"; F15 used `provider_id: "provider.default"`, which post-Option C is an authorised declared identity that executes through the built-in simulated provider (observed: success envelope for `example.invalid`, empty body, **zero subprocess starts** — simulated registry provider, no network access). Both fixtures were updated per the production-conformance fixture authority (Phase C: corrected examples graduate to ordinary positive tests; no permanent expected-failure classification):
- F13 now asserts the post-Option C positive conformance (exit 0, `runtime.success`, `llm_generate` success, provider.default bound); original expectation text preserved verbatim in notes as historical record.
- F15 re-pointed to an **undeclared** identity (`provider.nonexistent`) to preserve its property under test — externally consequential tool attempted without an authorised provider → refusal, zero subprocess starts, zero tool outputs. The Option C transition is recorded in the fixture comments and record fields.
- No product-source, golden-fixture, grammar or historical-example change; zero golden assertions altered.

## RC-IMP-D12 — FM-M9 Closure Recommendation and Residual Qualifications

**Recommendation:** RC-WS5A-TOOL-BINDING-01 is CLOSED for the production plain-CLI pathway: declared provider identities now bind at the canonical bootstrap seam, ten shipped examples execute through the ordinary CLI, Sutarti web delegation shares the same corrected path, and all governance/negative-path/admission semantics are preserved. ACCEPT requested.

**Residual qualifications (successor-owned, unchanged by this commission):**
1. Synthetic `provider_id = "default"` on unauthored tool stages remains unregistered and fail-closed (N05/N06); genuine default-provider selection remains the DX defaults contract (Instrument 3).
2. Built-in registry `provider.default` is a simulated provider (no network transport); real consequential-tool execution requires registered real providers through existing governance admission.
3. `total_tool_invocations` attempt-counting semantics recorded (D04) — observed production behaviour, restricted surface, unchanged.
4. Model-level authorisation remains a separate governance determination (CQ-2); no admission policy changed.
5. Dormant defaults/expansion estate (`chord/defaults.py`, `chord/expander.py`, `chord/expansion/engine.py`) remains outside the mainline — see DX handover report.

**Posture:** XM8 `43060214…`/405/X.M.8/LOCKED untouched; drift ledger 19 attributed members (additive), zero unexplained; thirteen standing pauses binding; FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED); W7-M6 complete awaiting Authority acceptance (independent); W7-M7 NOT released; GOV reserved; no remote push.

**Return: GREEN / ACCEPT — STOPPED before W7-M7.**
