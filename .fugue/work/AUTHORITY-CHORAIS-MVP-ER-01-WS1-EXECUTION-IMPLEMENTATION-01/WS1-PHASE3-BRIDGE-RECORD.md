# WS1-PHASE3-BRIDGE-RECORD

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §4 (A-2 Option 1), Phase 3
Continuation authority: AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01 §7 (D-8)
Authority: figurativelycthulhu
Executor: Zed
Date: 12 December 2026
Status: PHASE 3 COMPLETE — AWAITING AUTHORITY ACCEPTANCE BEFORE PHASE 4

## 1. Bridge implementation and boundary report — COMPLETE

### 1.1 New unpinned module (Class A2)

`chorais/runtime/plugin_invocation_bridge.py` — new file, not XM8-pinned, not added to the frozen `chorais.runtime.__all__`.

- `PluginProviderRegistration`: captures an admitted plugin's hub adapter, A-1 exact-match `version` (from `hub.providers.get_entry(name).version`, loud failure if empty) and declared `operations` (from the adapter's own canonical `capabilities().metadata["operations"]`; anything invalid leaves `()` → fail-closed resolution). The hub capabilities plane was NOT used (its metadata is empty — verified Phase-2 evidence).
- `PluginInvocationBridge`: implements the `ProviderWorkspaceProtocol` shape consumed by `DefaultProviderAdapter` (`chorais/runtime/provider_adapter.py:44–56`, excluded surface consumed unchanged). Plugin identities route to the admitted adapter; every other provider id delegates to the inner adapter unchanged.
- `discover_provider` (plugin): `supported_tools` = declared operations, `supported_models` = `[]`, streaming/structured = `False`, metadata carries `provider_name`, `provider_version`, `enabled`, `capabilities` plus the adapter's canonical capabilities metadata carried through unmodified (SP-10 provenance carriage; no fabrication).
- `execute_tool` (plugin): fail-closed contract checks BEFORE adapter invocation — arguments must be a Mapping; an authored `operation` key is ambiguous carriage and fails loudly (tool id is the sole operation carrier); `tool_id ∉ declared operations` fails loudly citing SP-09 (no fallback, no synthetic success); result is validated for `provider_name` (non-empty str) and `output_text` (str) — anything else fails loudly instead of wrapping as success. On success the bridge returns a Mapping WITHOUT `execution_status` (per recorded design: `DefaultProviderAdapter.invoke` normalises a Mapping as a success envelope; error envelopes are reserved for raised failures — the bridge raises `PluginInvocationBridgeError` rather than emitting an `execution_status=="error"` mapping).
- Invocation carriage: `ProviderRequest(provider_name=plugin_id, model_name=None, signal=ProviderSignal(text=canonical-json(operation+arguments, sort_keys), source="user"), parameters={"operation": tool_id, "arguments": dict(arguments)}, metadata={"invocation_id": <sha256 of provider_id ␟ tool_id ␟ canonical-args>, "bridge": "chorais.runtime.plugin_invocation_bridge"})`. `source="user"` verified valid against `_ALLOWED_SOURCES` (`chorais/providers/models.py:35–37`). `invocation_id` is deterministic and replay-stable (same inputs → identical id; verified in tests).
- `create_plugin_invocation_bridge(*, inner, policy=None)`: lazy import of `chorais.execution.admission` (no import-order coupling); policy = explicit argument or `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS` env var (JSON mapping; absent/empty → None; malformed JSON or non-mapping → loud `ValueError`; record-field validation remains with the admission normaliser, which is loud). Builds the canonical hub via `RuntimeRegistryHubBuilder().ingest(local_development_plugins=effective_policy).build()` — the ONLY registration source (no second registry). No admitted providers → returns `inner` unchanged (bootstrap byte-identical to pre-bridge pathway). Admitted providers → bridge wrapping inner, with `hub.boundary_diagnostics` attached for evidence carriage.

### 1.2 Narrow I-4 injection (`chord/bootstrap/run_chord.py`)

Git diff confined exactly to the workspace-adapter construction region (`:672–687` original numbering):

- Function-local import of `PluginInvocationBridge` + `create_plugin_invocation_bridge` (run_chord.py has no other function-local imports; the import sits inside the construction region so the whole I-4 diff stays in the authorised area).
- Type union extended: `ProviderBackedWorkspaceAdapter | OllamaWorkspaceBridge | PluginInvocationBridge`.
- Ollama branch: `create_plugin_invocation_bridge(inner=OllamaWorkspaceBridge(inner=ProviderBackedWorkspaceAdapter(), endpoint=endpoint))` — composition preserved: bridge outermost → ollama bridge middle → provider-backed adapter innermost.
- Default branch: `create_plugin_invocation_bridge(inner=ProviderBackedWorkspaceAdapter())`.
- The `DefaultProviderAdapter(workspace_adapter=workspace_adapter)` injection at `:716–723` required NO change (verified: the bridge is the workspace_adapter).

### 1.3 Governance-boundary verification

- No invocation authority added: `DefaultProviderAdapter` calls `DefaultToolGovernanceEnforcer.validate_request` BEFORE `bind_target` → `invoke` → `workspace_adapter.execute_tool` (verified `chorais/runtime/provider_adapter.py`). The bridge is reached only after governance authorisation. Refusal semantics (SP-08) are inherited, not reimplemented.
- No second registry/admission/governance mechanism: registrations come exclusively from the canonical hub; the bridge creates none.
- Stages not collapsed: discovery → admission → resolution → governance → execution each remain distinct; the bridge only implements the existing workspace-adapter seam.
- Frozen intrinsic vocabulary untouched: `capability_for_tool_id` KeyError on plugin tool ids routes through the existing `_unbound_target` path, which requires the tool id in the bridge's `discover_provider` `supported_tools` — exactly the ratified mechanism. `_TOOL_CAPABILITY_IDS`, `provider_backed_tools.py`, `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `admission_security_gate.py`, `chorais/execution/hub.py`, `providers/registry.py`, core `pyproject.toml`, `chorais.runtime.__all__`: zero modifications.
- Stop-condition scan (disposition §10): none triggered. No excluded-surface modification, no bypass, no competing runtime, no silent resolution, no capability collision in the authorised System Probe path (RC-I11-1: `probe@0.1.0` is the sole admitted identity in the conformance path).

## 2. I-4 freeze-digest record — COMPLETE

Recorded in `WS1-FREEZE-DIGEST-LEDGER.md` §I-4:

- Original digest (pre-modification, manifest-verified): `2feeb1559aff37c4a3fd8184dc9ed6161d0bcbcb070dd6e200223c49ae19de48` (819 lines).
- Resulting digest (post-modification, post-validation): `862e99cda61a087fbe04232cf774b15e04f99b7b430f2e7dc222549bb5ea5a5b`.
- Lockdown manifest UNTOUCHED; I-4 joins the pending consolidated re-freeze (I-3 + I-4 + I-11 + I-13) under the established Authority procedure.
- I-4 is separately attributable from I-3 and I-11.

## 3. Canonical plugin registration-to-invocation trace — DEMONSTRATED (test B-1)

Real-wheel subprocess trace (RD-1 pattern: `uv build` of `distributions/chorais-probe` → isolated `--target` install → subprocess with `PYTHONPATH=<target>` only):

1. `create_plugin_invocation_bridge(inner=..., policy={"probe@0.1.0": {...}})` → canonical hub ingest admits the installed wheel under the I-11 authorised LOCAL-DEVELOPER posture → bridge active, `registered_plugin_identities == ["probe@0.1.0"]`.
2. `bridge.discover_provider("probe@0.1.0")` → `supported_tools == ["system_name", "greet", "read_fixture", "delayed_echo"]`, `provider_version == "0.1.0"` (provider identity + version provenance).
3. `bridge.execute_tool(tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Calum"})` → admitted `ProbeProviderAdapter.invoke(ProviderRequest)` → independent shell subprocess → result: `output_text == "Hello Calum"` (exact argument fidelity), `raw_output = {operation: greet, plugin_identity: probe@0.1.0, exit_status: 0, invocation_id: <echoed>}`, `metadata.execution_model == "independent-shell-subprocess"`, `probe_provenance` present (SP-10 carriage), deterministic `invocation_id` echoed into both `raw_output` and `metadata`.
4. Inner adapter never reached for plugin ids (`inner_calls == []`); unknown capability `does_not_exist` fails loudly via `PluginInvocationBridgeError` (SP-09 posture at bridge layer).
5. Test B-2: same real wheel, no policy → strict loader refusal → factory returns inner unchanged (I11-22 posture carried into the bridge layer).

## 4. Provider identity and argument-carriage evidence — DEMONSTRATED

- Provider identity: `ProviderRequest.provider_name == "probe@0.1.0"` (unit test asserts exact carriage); result `provider_name` preserved; discovery metadata carries `provider_version == "0.1.0"` from the hub entry.
- Argument carriage: unit test asserts `parameters == {"operation": "greet", "arguments": {"value": "Calum"}}` exactly, `signal.text` is the canonical sorted-key JSON of `{operation, arguments}`, and no extra parameter keys are introduced (the probe adapter fails loudly on unexpected keys — EBC-1A holds end-to-end).
- Ambiguous carriage: authored `operation` key inside `arguments` fails loudly (dedicated test).

## 5. Explicit failure-path evidence — DEMONSTRATED

Failure tests (all loud, no silent success, no inner fallback):

| Failure case | Behaviour |
|---|---|
| Unknown capability (`tool_id ∉ operations`) | `PluginInvocationBridgeError` citing SP-09 |
| Authored `operation` key in arguments | `PluginInvocationBridgeError` (ambiguous carriage) |
| Non-mapping arguments | `PluginInvocationBridgeError` (EBC-1A) |
| Result without `output_text` / empty `provider_name` | `PluginInvocationBridgeError` (no silent success) |
| Adapter declares no operations | fail-closed resolution → unknown-capability failure |
| Malformed env policy (bad JSON / non-mapping / missing record fields) | loud `ValueError` |
| No policy / empty env / policy naming uninstalled plugin | factory returns inner unchanged (strict posture) |

Note: at the real runtime, an unknown plugin tool id fails EARLIER (in `bind_target`'s unbound-target check) than the bridge's own defense-in-depth check; both are explicit failures.

## 6. Regression results — COMPLETE

- New additive suite: `tests/unit/test_ws1_a2_plugin_invocation_bridge.py` — 20 tests PASS (construction contracts ×2, discovery ×3, execution ×7, factory posture ×6, real-distribution trace ×2).
- Full unit suite: **9965 passed, 12 skipped, 254 subtests passed, 0 failed** (~2m44s). Recorded Phase-2/I-11 baseline: 9945 passed / 12 skipped / 0 failed. Delta: **+20**, exactly the new bridge suite — fully accounted, no regression.
- Targeted suites (bootstrap governance, CLI run-chord, chord-to-scena, I-11 loader, I-11 real-distribution, version carrier, probe adapter, probe manifest admission, plugin manifest loader): 120 tests PASS (the single error in the combined run was `tests/integration/test_chord_execution_x27.py` failing to import `pytest` — pre-existing environmental, unrelated to this change).
- Environment note for the record: the workspace `.venv` was recreated mid-session by `uv` (29 base packages); `pytest` and `pytest-asyncio` were absent, which transiently produced 74 unrelated failures in `web/live` / `web/security` / `stress` suites (all `pytest.mark.asyncio`-dependent). After restoring those dev tools, the suite is green at the recorded delta. This is environment drift, not a code regression, and is recorded here for transparency.

## 7. Residual-concern register reference — CURRENT

- **RC-I11-1** (admitted-identity collision): remains OPEN, routed to ECOS-J / separate commission. `probe@0.1.0` is collision-free in the authorised System Probe path; no collision observed. Stop-and-refer rule remains armed.
- **RC-I11-2** (invocation refusal evidence, I11-15/I11-23): remains OPEN, mandatory Phase-4 acceptance gate. The bridge inherits governance refusal (governance validation precedes `execute_tool`), but SP-08 refusal-before-subprocess-start must still be demonstrated through the complete canonical Chord execution pathway in Phase 4. Both-facts statement (refusal-before-subprocess ≠ import-prevention) remains binding.
- Both concerns recorded in `WS1-RESIDUAL-CONCERNS-REGISTER.md`; no status changed by this phase.

## 8. Standing pauses and R-17-6 — PRESERVED

All thirteen standing pauses remain in force; none lifted. The sixteen-concern ledger (CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2, DP-1..6) is incorporated by reference, unchanged. R-17-4 serial commissioning preserved: no other workstream activated. XM8 integrity: manifest untouched; consolidated re-freeze pending.

## 9. Phase-3 completion posture

Phase 3 is complete within the issued authority. It does NOT establish R5 end-user realisation, System Probe completion, or WS-1 closure — those remain subject to Phase 4 (SP operations through the canonical runtime, SP-08 evidence closing RC-I11-2), Phase 5 (SP-15 parity, regression) and the Authority's acceptance gates.

Recommended next step (pending Authority confirmation or standing continuation): **Phase 4 — System Probe operations through the complete canonical Chord execution pathway**, including the SP-01..SP-06 and SP-08..SP-12 conformance runs and the RC-I11-2 closing evidence.

Executor: Zed — no self-acceptance claimed; Authority acceptance reserved.
