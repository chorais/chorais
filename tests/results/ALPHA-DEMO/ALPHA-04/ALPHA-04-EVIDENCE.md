# ALPHA-DEMO:4 — Assembly-to-Execution Demonstration Enablement — Evidence Record

**Programme:** ALPHA-DEMO (closed; tranche commissioned under recorded authority act)
**Commission:** ALPHA-DEMO:4 — Chord Assembly Graph Runtime Execution Enablement
**Executor:** Zed
**Method:** FM-M7 Fast-Fugue · AP-1 Truthful Demonstration · AP-6 baseline discipline
**Status:** Evidence complete; returned to Programme Authority for determination (no closure act performed by executor)

---

## 1. Commission outcome summary

`chorais run tests/fixtures/breakthrough/sky_blue.chord` now executes a hand-authored
Chord assembly graph end-to-end through the governed runtime with a real ratified
provider invocation:

```text
Parse Chord → Lower Assembly Graph → Governance Validation
  → stage_Start → stage_ask_ollama → Ollama Invocation (gemma4:12b)
  → sky_answer Write → stage_End → Trace Receipt → Replay Digest
```

Live verified: exit 0, `envelope_type: runtime.success`, `total_tool_invocations: 1`,
`sky_answer` populated from a real gemma4:12b response, replay digest stable across
independent runs (`94cfc51d…`).

## 2. Acceptance criteria evidence

| AC | Criterion | Result | Evidence file |
|----|-----------|--------|---------------|
| AC-1 | Assembly graph lowering produces canonical stages | **SATISFIED** | `AC1_AC2_lowering_evidence.json` — `stage_Start → stage_ask_ollama → stage_End` with provenance origins |
| AC-2 | Provenance preserved (node → stage mapping) | **SATISFIED** | `assembly_lowering.node_stage_map`: `ask_ollama → {assembly: SkyAnswer@1.0, provider: ollama, model: gemma4:12b, stage_id: stage_ask_ollama}` |
| AC-3 | `chorais run` executes through governed runtime | **SATISFIED** | `AC3_execution_trace.json` — stage sequence `Start → ask_ollama → End`, `runtime.success` |
| AC-4 | Real provider invocation, `total_tool_invocations == 1` | **SATISFIED** | `AC4_tool_invocation.json` — one `tool_invocation` + one `tool_result` trace event; provider `ollama`, model `gemma4:12b` |
| AC-5 | `sky_answer` populated in memory | **SATISFIED** | `AC5_memory_outputs.json` — session write acknowledged, real provider text |
| AC-6 | Governance continuity (no bypass) | **SATISFIED** | `AC6_governance_events.json` — memory preflight (allowed=true) / postflight present; zero policy violations; one finding recorded (§4 F-1) |
| AC-7 | Trace id + hash + receipt | **SATISFIED** | `AC7_trace_receipt.json` — trace_id, execution_id, canonical replay digest |
| AC-8 | Independent replay reconstruction | **SATISFIED** | `AC8_replay_evidence.json` — identical digests across independent runs, golden match; one finding recorded (§4 F-2) |

## 3. Failure acceptance tests

| FAT | Scenario | Result | Evidence |
|-----|----------|--------|----------|
| FAT-1 | Unknown model (`made_up_model`) | **SATISFIED** | exit 1, `envelope_type: runtime.error`, `runtime.tool.invocation_failed`, **no model substitution, no provider fallback**, terminal bindings did **not** execute, no null write — `FAT1_unknown_model_refusal.json` |
| FAT-2 | Missing `CHORAIS_OLLAMA_ENDPOINT` | **SATISFIED** | exit 1, loud explicit provider-unavailable error — `FAT2_missing_endpoint.json` |
| FAT-3 | Missing tool binding | **SATISFIED** | `runtime.stage.tool_ids_missing` emitted, error status, zero synthetic executions — `FAT3_tool_ids_missing_probe.json` |

## 4. Findings for Authority disposition

### F-1 — Tool-level governance events absent from stage trace (AP-1 presentation finding)

`DefaultToolInvoker` emits `tool_invocation_governance_preflight/postflight` and
provider-binding events into `ToolInvocationResult.events`, but
`DefaultStageExecutor._invoke_tool` never merges `result.events` into the stage
trace, so tool-level governance evidence is not visible in run traces. Memory-level
governance events **are** visible. No change made (pinned surfaces;
`stage_executor.py`/`tool_invoker.py` are XM8-pinned). Recorded honestly in
`AC6_governance_events.json`.

### F-2 — `chorais run --mode replay` cannot re-execute ollama through the ECOS runtime

`--mode replay --envelope-in` rehydrates the ECOS runtime, which has no `ollama`
provider registration (`ProviderNotFoundError`). Wiring ollama into ECOS replay
hydration is ECOS-reactivation work — explicitly out of scope. AC-8 is satisfied
via the ratified golden-replay instrument (`chord test`), which reconstructs
compilation path, execution path, provider selection and output assignment from
recorded evidence with identical digests across independent runs.

### F-3 — Observability metric correction (truthfulness correction, no counter change)

The ratified per-attempt ordinal counter (HITL-3 Batch M S4/S6) increments at both
the stage-executor and tool-invoker layers, so the counter-delta derived
`total_tool_invocations` over-reported a single invocation as 2. The correction is
a **new unpinned observer wrapper** (`chord/bootstrap/observability.py`) injected
only on the chord run path; it derives the metric from actual `tool_invocation`
trace events and records the correction transparently in diagnostics
(`counter_derived: 2, value: 1, source: trace_events:tool_invocation`). The
ratified counter itself is untouched; the pinned `DefaultRuntimeLoopObserver` is
untouched (currently XM8-clean — no new drift added there). Per-stage
`stage_metrics` diagnostics retain counter-derived semantics.

### F-4 — Truthfulness corrections applied (demonstration-necessary, minimal)

1. **Provider hydration backend alias** (`chorais/runtime/hydration.py`, unpinned):
   ECOS replay hydration required a `provider` key; chord-authored sources use
   `backend` (see sky_blue.chord). Both spellings now name the backend; absence of
   both remains fail-closed. Aligns hydration with ratified Batch M R-C intent and
   with the chord grammar's authored form.
2. **Run-mode failure posture** (`chord/bootstrap/run_chord.py` — already-drifted
   pinned file; `chord/test_runner/cli.py` and `chorais/cli/main.py` — unpinned):
   (a) the governed bootstrap router mirrored the pinned `DefaultTransitionRouter`
   error semantics — an error stage result with no error-class outgoing transition
   now terminates `unhandled_error` instead of silently progressing (which had
   allowed terminal output bindings to execute and write `sky_answer: null`);
   (b) `chorais run` now returns exit 1 and labels the envelope `runtime.error`
   for failed runtime results (previously exit 0 under a `runtime.success`
   envelope — an AP-1 mislabelling); (c) `chord`-pipeline run mode returns exit 1
   on error status.

### F-5 — XM8 pinned-file drift delta (authority-owned re-freeze pending)

The lockdown manifest audit shows 87 pinned files already drifted at clean HEAD
(pre-existing, committed, ratified as deferred closure debt per programme-inputs
§D4/E3). This tranche's demo plumbing added drift to 4 pinned files
(`chorais/runtime/stage_executor.py`, `chord/bootstrap/chord_to_scena.py`,
`chord/bootstrap/run_chord.py`, `chorais/cli/main.py`). `chord/test_runner/cli.py`
and `chorais/runtime/hydration.py` are unpinned. `tests/mvp/test_xm8_lockdown.py`
fails identically (89 subfailures) at clean HEAD — verified via temporary HEAD
worktree. The XM8 re-freeze remains an authority-owned event; no re-freeze was
performed by the executor.

### F-6 — DP-7-A configuration note

Fixture models updated to ratified `gemma4:12b` (all three declaration sites);
endpoint verified live. FAT-1 fixture (`sky_blue_unknown_model.chord`) captures
the fail-closed model-selection demonstration separately, per DP-7-A.

## 5. Regression validation

| Suite | Result |
|-------|--------|
| `tests/golden` + 5 metric-related unit/validation files + `test_cli_run_chord_x5410e` | 376 passed |
| bootstrap/governance/determinism/scena-generation units + `tests/runtime_validation` | 188 passed |
| mvp examples/docs/cli goldens + fastlane | 183 passed |
| `tests/mvp/test_xm8_lockdown.py` | 89 subfailures — **pre-existing at clean HEAD**, ratified drift debt (§F-5) |

## 6. Changed files

**New (unpinned):** `chord/bootstrap/assembly_lowering.py`, `chord/bootstrap/observability.py`, `chorais/runtime/ollama_workspace_bridge.py`, `tests/fixtures/breakthrough/sky_blue_unknown_model.chord`, `tests/fixtures/breakthrough/sky_blue.chord.golden.json`, this evidence directory.

**Modified:** `chord/bootstrap/chord_to_scena.py` (pinned, drifted), `chorais/runtime/stage_executor.py` (pinned, drifted), `chord/bootstrap/run_chord.py` (pinned, drifted), `chorais/cli/main.py` (pinned, drifted), `chord/test_runner/cli.py`, `chorais/runtime/hydration.py`, `tests/fixtures/breakthrough/sky_blue.chord` (DP-7-A model update).

Nothing committed; no closure act performed.
