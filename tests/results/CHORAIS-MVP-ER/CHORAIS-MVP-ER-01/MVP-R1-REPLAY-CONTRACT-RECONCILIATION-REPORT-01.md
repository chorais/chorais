# MVP-R1 Replay Contract Reconciliation Report — R1-CON01..CON12 Determinations and Pre-Edit Certified-Surface Records

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-CLI-RECORDED-REPLAY-CONTRACT-RECONCILIATION-AND-IMPLEMENTATION-COMMISSION-01
Deliverables: R1-D01 (Opening and Certified-Surface Compliance), R1-D02 (Authoritative Replay Metadata Schema Reconciliation)
Status: COMPLETE — behavioural edits authorised to commence on the certified surfaces below
Date: 2026-12-21

## 1. Opening Baseline (R1-AC01)

- HEAD at reconciliation open: `9cf1b6a4` (main), tree clean.
- XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json`: SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 files, `locked_surfaces: 8`, status LOCKED. Re-verified this session. The 14 attributed WS-7 discrepancies remain separately accounted for; no new drift observed.
- M7 exempt-surface pin test (`tests/unit/test_ws6c_m7_fix_native_format_correction.py::test_exempt_surfaces_byte_identical_to_post_m7_baseline`) pins `replay_contract.py`, `replay_harness.py`, `stage_executor.py`, `accepted_output_journal.py`, `structured_consumption.py`, `parallel_coordinator.py`, `ollama_llm.py`, `cognition/consensus/engine.py`. None is an MVP-R1 surface. The pre-existing 22/23 attributed failure is not touched by MVP-R1.
- FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED). All thirteen standing pauses binding.

## 2. Authoritative Replay Metadata Schema Reconciliation (R1-D02)

### CON01 — Production new-mode envelope writer — PASS

The new-mode `chorais run` pathway is `run_chord_file` (E-S: `chord/bootstrap/run_chord.py`) → `chorais/cli/main.py:1303-1304` (`to_canonical_dict(result)`); the envelope file is written at `main.py` in the `args.envelope_out` branch as `{execution_result: result_dict, metadata: {source, execution_mode: "run"}}` — currently carrying zero of the required replay metadata keys. `version_context.execution_id` and `trace_id` are available at the write site (`main.py:1245`). This write site is the envelope-writer surface.

### CON02 — Production replay entry point — PASS

`chorais run --mode replay --envelope-in <file>` (same command) → `build_runtime_cli_output` → `run_runtime_pipeline(mode="replay")` (`chorais/cli/runtime_cli.py:342-420`): `load_envelope_dict` → `replay_eligibility_check` → `_load_effective_ir_parts` (re-parses the same chord source) → `RuntimeHydrationLayer.hydrate` → `execution_envelope_from_dict` → `ExecutionEnvelopeHydrationLayer.hydrate_replay` → validation → diagnostics → `build_replay_contract`. Both legs share the documented production CLI command.

### CON03 — Existing replay eligibility contract preserved — PASS (with binding design consequence)

`replay_eligibility_check` (`runtime_cli.py:476-519`) and `execution_envelope_from_dict` (`runtime_cli.py:289-335`) read metadata keys FLAT at the top level of the envelope dict. Design consequence: the 16 metadata keys SHALL be written flat at the top level of the saved envelope alongside `execution_result`/`metadata`. Both validators then remain byte-unchanged; eligibility is neither weakened nor extended. Legacy hydration-pipeline envelopes (already flat) continue to pass; legacy 2-key E-S envelopes continue to fail eligibility honestly.

### CON04 — Authoritative metadata-key count: SIXTEEN, not seventeen — PASS (discrepancy resolved)

`_REQUIRED_ENVELOPE_KEYS` (`chorais/cli/runtime_cli.py:441`) enumerates exactly EM01..EM16: envelope_id, scena_name, scena_version, provider_resolution_hash, persona_resolution_hash, safety_resolution_hash, resource_resolution_hash, transition_graph_hash, envelope_construction_hash, envelope_determinism_hash, lineage_id, lineage_chain, origins, conflicts, inheritance_traces, governance_posture. `_NON_EMPTY_ENVELOPE_KEYS` (`:461`) additionally requires the first eleven to be non-empty; the final five require presence only. The audit's "seventeen required keys" is a miscount (its own explicit missing-key list names exactly these sixteen). Per commission §5, NO seventeenth key is invented. The separate `schema_version` check is optional and only fires when present with an unexpected value.

### CON05 — Metadata source and derivation evidenced — PASS (derivation map adopted)

Every field is derived from actual accepted execution evidence or authored IR of the executed source. No field is fabricated, defaulted, or invented.

| Field | Source (actual evidence) |
|---|---|
| envelope_id | `version_context.execution_id` (actual execution identity issued by the CLI) |
| run_id (additive) | same execution identity |
| scena_name / scena_version | first declared scena in the parsed source IR (`sc.name`, `sc.version`) via the read-only `IRBuilder`/`parse_chord_text` pattern already used by `_envelope_declared_outputs` (main.py:76-148) |
| provider_resolution_hash | `canonical_hash` of the sorted per-stage `accumulated_outputs.<stage>.provider_metadata` records (actual executed provider binding; probe confirmed E-S binds authored `openai-gpt4` alias to the honest `mock` backend identity — hashes MUST reflect executed evidence, not authored declarations) |
| persona_resolution_hash | `canonical_hash` of the sorted `trace` `persona_provenance` records (name/version/materialisation/source/status) |
| safety_resolution_hash | `canonical_hash` of `{policy_violations, stage_governance}` where `policy_violations` is `observability_report.policy_violations` and `stage_governance` is the sorted set of per-stage `persona_provenance.governance` classifications |
| resource_resolution_hash | `canonical_hash` of the sorted `memory_deltas` (weak but honest when empty — presence, not fabricated content) |
| transition_graph_hash | `canonical_hash` of `state_transition_snapshot.records` + `transition_digests` (actual executed transitions) |
| envelope_construction_hash | `canonical_hash` of the five resolution hashes (mirrors the hydration-layer construction convention) |
| envelope_determinism_hash | `canonical_hash` of `{result_digest, envelope_construction_hash}` where `result_digest` is SHA-256 of the serialised `execution_result` — real determinism evidence binding the recorded result |
| lineage_id | `canonical_hash` of `{source_digest, scena_name, scena_version}` — stable across executions of the same source |
| lineage_chain | authored `sc.extends` chain from the parsed IR; `[]` when the scena declares no inheritance (honest empty) |
| origins | `{source, source_digest, scena_name@version}` plus the IR's authored `sc.origins` fragment provenance |
| conflicts | authored `sc.conflicts` plus conflict-classified entries of `canonical_errors`; `[]` when none (present-and-empty is honest absence) |
| inheritance_traces | authored `sc.inheritance_traces`; `[]` when none |
| governance_posture | `{stage_governance: sorted distinct persona_provenance.governance classifications, policy_violations: [...]}` — actual executed governance evidence; the runtime's posture resolution stays inside `run_chord.py` (XM8-locked member, untouched) |

All hashes use `canonical_hash` (already imported by `runtime_cli.py` from `chorais.runtime.replay_contract`; imported additively in `main.py` for the write site). Failure derivation: if a mandatory field cannot be derived from available evidence for a given execution, the writer SHALL omit the key (producing an honest eligibility rejection at replay) rather than fabricate — and return the specific contract gap for Authority adjudication per commission §5.

### CON06 — Provider map-form hydration reconciled — PASS (design settled)

Root cause refined: the accepted canonical E-S representation for a providers map is REGISTRY-ENTRY semantics — `alias: {provider_id: "<backend>", ...residual}` — evidenced by `chorais/runtime/context_builder.py:272-277` (resolvable provider set = registry keys ∪ entry `provider_id` values), the ws6b production fixtures (`tests/fixtures/cluster/ws6b_cluster_*.chord`: `ollama: {provider_id: "ollama"}`), and `chord/bootstrap/assembly_lowering.py` (`providers.primary` → `model_provider_id`). The replay hydration layer `_hydrate_providers` (`chorais/runtime/hydration.py:913-996`) accepts only `provider`/`backend` naming keys and raises `ProviderHydrationError` at `:947` on the accepted `provider_id` form.

Reconciliation: extend the backend-naming key tuple in `_hydrate_providers` to also accept `provider_id`. This is ADDITIVE acceptance of the already-accepted canonical representation, not schema weakening: genuinely malformed declarations (non-map, non-string, no naming key) still fail-closed with unchanged classifications. Blast radius verified: `RuntimeHydrationLayer.hydrate` is called by the replay pipeline and unit tests only; no production new-mode caller exists, so no new-mode behaviour can shift. `hydration.py` is a certified surface (pre-edit record §3.3).

### CON07 — Provider block-form hydration reconciled — PASS (design settled)

Block-form `alias: {backend: "..."}` is already accepted by hydration (`sky_blue.chord` pathway). Failure mode 2 is hub registration, not hydration: `build_runtime_hub` (`runtime_cli.py:145-172`) registers only `openai-gpt4` and `google`, so `hub.get_provider("ollama")` raises → `ProviderHydrationError` at `hydration.py:974`.

Reconciliation: `build_runtime_hub` SHALL additionally register IDENTITY-ONLY replay stub backends for backend names referenced by the effective IR providers of the source under replay, derived from actual provider evidence before hydration (not a fixed global list). Stubs satisfy `assert_provider_backend_conformance` (ProviderBackend subclass); their `invoke()` raises unconditionally — they exist so hydration can bind identity for validation (`RuntimeValidationLayer` checks only `adapter is not None`) and can never execute a transport. No provider instantiation, model discovery, or transport invocation occurs. Live Ollama is NOT required for replay (F09).

### CON08 — Replay backend resolution aligned with accepted execution — PASS (zero-call verified structurally)

- `RuntimeValidationLayer.validate` (`chorais/runtime/validation.py:359-543`) inspects `provider.adapter is None` only — no invocation.
- `RuntimeDiagnosticsCollector.collect` (`chorais/runtime/diagnostics.py:114+`) contains no adapter/invoke path; replay collection branches to `_collect_replay` on envelope mode.
- `build_replay_contract` builds the provider chain from hydrated `embedded_runtime_scena.providers` metadata (no transport).
- Stub `invoke()` raising unconditionally makes a live call structurally impossible on the replay path.
F13-F16 spy fixtures will assert zero provider/tool/Registry/CSP calls empirically at fixture execution.

### CON09 — Governance revalidation preserved — PASS

Eligibility, hydration, validation and governance checks are unchanged (CON03). Envelope identity validation in `hydrate_replay` (`envelope.py:430-527`: lineage vs replay scena name/version) is preserved. Governance refusal fixtures (F21/F22) will re-verify historical/current separation. `governance_posture` evidence derives from executed provenance (CON05); the runtime's own posture resolution inside XM8-locked `run_chord.py` is NOT touched.

### CON10 — Execution identity and evidence integrity preserved — PASS

`envelope_id`/`run_id` carry the actual CLI execution identity; `lineage_id` is stable per source; `envelope_determinism_hash` binds the SHA-256 of the recorded `execution_result`, making tampered-result rejection (F17) and identity-mismatch rejection (F19/F20) evidence-based rather than structural. `hydrate_replay` reuses all 16 values verbatim (verified `envelope.py:477-518`) — replay never recomputes, so equivalence is parity of actual accepted evidence.

### CON11 — Legacy replay compatibility established — PASS (by construction, fixture-confirmed at F25)

Existing hydration-pipeline envelopes already carry the 16 flat keys and remain eligible unchanged. Existing E-S 2-key envelopes remain ineligible (honest). `execution_envelope_from_dict`/eligibility validators are byte-unchanged. Replay output gains only an additive `execution_result` carriage (see §2.1) — no existing output key is removed or reinterpreted.

### CON12 — No recovery or provider-dispatch expansion required — PASS

No durable restart, checkpoint recovery, mesh rebinding, retry, Registry/CSP rediscovery, replacement execution or persistence machinery is introduced. The envelope file remains a recorded replay input only (commission §2.2).

### 2.1 Replay result carriage (design record for F04)

Replay output SHALL additively include the recorded `execution_result` from the lineage envelope so F04 ("replayed typed results match accepted execution") is evidenced by digest equality between the original run's `execution_result` and the replay-carried result (the recorded digest is also bound by `envelope_determinism_hash`, CON10). Zero re-execution occurs — the result is carried evidence, not recomputed behaviour. This is additive to the existing replay output keys (`envelope`, `validation`, `diagnostics`, `drift`, `replay_contract`[, `replay_golden`]).

### 2.2 Error surfacing (design record for F31)

`main.py:1281` catches only `RuntimeCliError, ReplayEligibilityError`; typed hydration errors (`ProviderHydrationError`, `IdentityHydrationError`, …) escape as tracebacks on the replay pathway. The replay entry will catch typed hydration-family errors and emit clean JSON `{"error": ...}` to stderr with exit 1. No traceback leak; existing behaviour for other error classes unchanged.

## 3. Pre-Edit Certified-Surface Records (R1-D01)

Commission §7 candidate surfaces reconciled: `chord/bootstrap/run_chord.py` is XM8-locked (member digest `1280925b…`, one of the 14 attributed WS-7 drifts) and is NOT required — the envelope write site is `main.py` and the governance posture is not re-resolved on the CLI surface. It is therefore REMOVED from the MVP-R1 surface set; no XM8 member is modified. `chorais/runtime/envelope.py` is also NOT required: `hydrate_replay` already reuses all metadata verbatim. Final surface set:

### 3.1 `chorais/cli/main.py`

- Current SHA-256: `fd622ade953b1bc25943d072c27a0bf348ac26738c672c16d4e90f207664f6a3`
- XM8 membership: NOT a member (0 manifest hits). M7 pin: NOT pinned (0 hits in pin test). Frozen public schema: none affected — the saved envelope shape is extended additively; the `runtime_result`/CLI output shapes are unchanged.
- Proposed minimum diff: (a) envelope writer emits the 16 flat metadata keys + `run_id`, derived per CON05; (b) replay entry catches typed hydration-family errors → clean JSON error, exit 1.
- Governance implications: none — governance evidence is recorded from actual execution; no admission logic touched.
- Replay implications: makes `chorais run --envelope-out` produce replay-eligible envelopes; replay leg unchanged except additive result carriage.
- Required tests: R1-F01..F06, F17..F24, F31, F32; NEG03/NEG17 family.
- Authority basis: commission §7 row 3 + §5 mandatory fields; CON01/CON05.
- Pause #6 assessment: the write site constructs no provider transport, performs no provider instantiation, model discovery or transport invocation. NOT a provider-facing execution path. Pause #6 NOT triggered; no exception requested.

### 3.2 `chorais/cli/runtime_cli.py`

- Current SHA-256: `55d79fe0fa3d2c9632135307abbdd143cd97f2c386cc93c6e8f706f0225dc0c6`
- XM8 membership: NOT a member. M7 pin: NOT pinned. Frozen public schema: none affected.
- Proposed minimum diff: (a) `build_runtime_hub` registers identity-only replay stub backends for backend names referenced by the source's effective IR providers (derived from actual provider evidence; stubs' `invoke` raises — CON07/CON08); (b) replay output carries the recorded `execution_result` additively (§2.1).
- Governance implications: none — eligibility, validation and governance paths byte-unchanged.
- Replay implications: closes failure mode 2 (backend not registered) without any live pathway.
- Required tests: R1-F08/F09/F13..F16, F25; NEG06 family.
- Authority basis: commission §6.2 + §7 row 1; CON07/CON08/§2.1.
- Pause #6 assessment: stub registration is a runtime-CLI registry identity act only; no transport construction, no endpoint contact, no model discovery. Pause #6 NOT triggered; no exception requested.

### 3.3 `chorais/runtime/hydration.py`

- Current SHA-256: `2f887119b8e19a156680a461a81616e0e59764c383ed9ad56cedffa76081990a`
- XM8 membership: NOT a member. M7 pin: NOT pinned. Frozen public schema: `ProviderHydrationError` classifications preserved; acceptance extended additively (CON06) — fail-closed on all previously-failing genuinely-malformed forms is unchanged.
- Proposed minimum diff: backend-naming key tuple in `_hydrate_providers` extended to accept the accepted canonical `provider_id` spelling. Residual-key config carriage and logging unchanged.
- Governance implications: none.
- Replay implications: closes failure mode 1 (accepted canonical map form rejected at replay).
- Required tests: R1-F07, F10, F11, F12; NEG05 family.
- Authority basis: commission §6.1 + §7 row 2; CON06.
- Pause #6 assessment: hydration binds identity only; no adapter construction, no transport. Pause #6 NOT triggered; no exception requested.

## 4. Conditional restriction acknowledgement (commission §7)

If implementation requires new provider transport behaviour, a frozen public-schema change, a new journal identity system, durable persistence, a new replay engine, or any excluded surface, Zed SHALL stop and return. If any mandatory field proves non-derivable from actual evidence, the writer omits it (honest eligibility rejection) and the gap is returned for Authority adjudication — no placeholder values.

## 5. Determination summary

R1-CON01..CON12: 12/12 PASS. Behavioural edits authorised to commence on `chorais/cli/main.py`, `chorais/cli/runtime_cli.py`, `chorais/runtime/hydration.py` only, within the minimum diffs recorded in §3. R1-AC01 and R1-AC02 evidence established. All edits additive to accepted behaviour; eligibility contract byte-unchanged; zero XM8/M7 surface contact; no Pause #6 exception required.
