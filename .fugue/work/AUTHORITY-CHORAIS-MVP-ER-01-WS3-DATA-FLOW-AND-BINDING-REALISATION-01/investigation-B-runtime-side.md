# Investigation B — RUNTIME-SIDE: Current Binding and Data-Flow Architecture Audit

- **Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01`
- **Deliverable:** D1 "Current Binding and Data-Flow Architecture Audit" — RUNTIME-SIDE half
- **Scope:** Everything the Chorais runtime stores, resolves, merges or exposes as values during execution (areas 1–9 of the commission). Chord-side authoring surfaces are covered by Investigation A.
- **Mode:** READ-ONLY investigation. No production code, tests or other files modified; nothing committed.
- **Date:** 2026-12-14
- **Method:** Direct source verification with `file:line` evidence against the working tree. Line numbers are current as of this session; drift vs commission-quoted figures is recorded in §(c).

---

## Area 1 — `RuntimeState` structure

### Verified facts

- `RuntimeState` is a `slots=True` dataclass at `chorais/runtime/runtime_classes.py:465-486`. Fields:
  - `current_stage_id` (L467), `logical_time` (L468), `stage_counter` (L469), `tool_invocation_counter` (L470) — counters, not values.
  - `accumulated_outputs: dict[str, Any]` — **L471**. The primary cross-stage value store.
  - `memory_deltas: dict[str, list[dict]]` — **L472**. Per-stage memory operation records.
  - `stage_locals: dict[str, Any]` — **L473**. Intra-stage scratch space.
  - `terminated: bool` — **L474**.
- **There is no `input_bindings` field on `RuntimeState`.** Bindings live in stage configs (`config["input_bindings"]`, `config["output_bindings"]`) and are resolved on demand by `DefaultStageExecutor._resolve_bindings` (`chorais/runtime/stage_executor.py:1059-1079`).
- Key formats observed in `accumulated_outputs`:
  - `stage:<id>` keys are written as bare `stage_id` (e.g. `stage_1`), not the literal prefix `stage:` — `stage_executor.py:151-152` (`state.accumulated_outputs[stage_id] = canonical_payload(result.outputs)`). The literal `stage:<id>` prefix appears for **Level-S deferred participant outputs**: `runtime_loop.py:1069` writes `f"stage:{deferred_stage_id}"` as the merged-output key and `:1078` uses `stage:<id>` as the participant key. So the store carries **two key dialects**: bare `stage_<id>` for normally-executed stages and `stage:<id>` for join-flushed participants.
  - Reserved keys: `"__last_error__"` (`stage_executor.py:153-154`), `"_policy_state"` (`stage_executor.py:1772-1775`).
- Writers of `accumulated_outputs`: stage executor `execute` (L151-152, L153-154), Level-S flush (`runtime_loop.py:1124-1125`), circuit-breaker recorder (`stage_executor.py:1772-1780`). Readers: binding resolution `accumulated_outputs` source (`stage_executor.py:1098-1099`), error stage (`stage_executor.py:1016-1017`), empty-scope wait validation (`runtime_loop.py:1206-1216`), circuit-breaker validation (`stage_executor.py:1743-1748`), terminal `output_bindings` via the same binding source.
- `stage_locals` writers: reset to `{"__tool_call_count__": 0}` at `stage_executor.py:98` and `:114` (each retry attempt), cleared to `{}` at L170; per-stage content: `inputs`, `rendered_prompt` (L281, L284), `tool:<tool_id>` (L442, and fork-local L831), `decision` (L907), `incoming_error` (L1026), `__memory_ops__` (L1584-1589), `__ws4_join_evidence__` (L780, popped at L157-159 into `stage_end` metadata).
- `memory_deltas` writers: `_append_memory_delta` (`stage_executor.py:1884-1895`) — shape `{"kind": operation, "scope": …, "request": …, "result": …}` canonicalised (L1335-1340). Readers: surfaced on `RuntimeResult` (`runtime_loop.py:129-144`) as part of the final result; no in-runtime binding source reads `memory_deltas` (memory reads go through the adapter, not the delta log).
- Supporting value classes in `runtime_classes.py`: `ToolInvocationRequest` (L489-515, arguments frozen via `_freeze_mapping`), `ToolInvocationResult` (L518-563, `.output` returns payload only on success), `StageResult` (L566-576), `ProviderResponse` (L599-609), `MemoryReadResult`/`MemoryWriteResult`/`MemorySearchResult` (L612-642), `PersonaRuntimeContext` (L200-282 — carries `initial_payload`, `provider_bindings`, `governanceMetadata`, `default_governanceMetadata`).

### Interpretation

- The runtime's value model is: **one mutable accumulator dict (`accumulated_outputs`) + per-stage ephemeral locals (`stage_locals`) + a memory-delta journal**. All cross-stage value flow passes through `accumulated_outputs` under stage-id keys; all intra-stage scratch passes through `stage_locals`, which is destroyed at stage end (L170) — its contents are never promoted to `accumulated_outputs` automatically.
- The two key dialects (bare `stage_<id>` vs `stage:<id>`) mean Chord-visible addressing is not uniform: a downstream stage binding `accumulated_outputs` with path `stage_X.…` reaches normal stage outputs, while join-flushed participant outputs sit under `stage:<id>` keys that no authoring surface currently emits bindings for (see Area 6 and gap table).

---

## Area 2 — Stage execution data flow (`chorais/runtime/stage_executor.py`)

### Verified facts

- `execute` (L66-171): per-stage ceremony — circuit-breaker pre-check (L94-96), `stage_locals` reset (L98, L114), body dispatch with retry loop (L110-147), circuit-breaker outcome recording (L149), **output recording `state.accumulated_outputs[stage_id] = canonical_payload(result.outputs)` at L151-152** and `__last_error__` at L153-154, WS-4 join-evidence pop (L157-159), `stage_locals` teardown (L170).
- **How a stage receives inputs.** Prompt stages: `_execute_prompt_stage` (L251-312) resolves `config["input_bindings"]` via `_resolve_bindings` (L271-277), stores them in `state.stage_locals["inputs"]` (L281), renders `prompt_template` with them (L282-284), and issues a `call_kind="model"` `ToolInvocationRequest` whose arguments are `{prompt, structured_output_schema}` (L288-301). The commission's "inputs around lines 620–715" has drifted: the sequential tool-stage input/binding block now sits at **L399-463**, prompt-stage binding at **L270-284**, and the parallel fork/work machinery at **L653-876**.
- `_execute_tool_stage` (L314-463):
  - EBC-1A refusal: non-tool invocation rows fail loudly with `runtime.stage.invocations_unexecuted` **before any execution** (L322-360).
  - Execution rows built from authored `invocations` — `(target, arguments, provider_id)` triples (L399-412); fallback synthetic empty-argument rows from `tool_ids` when no authored invocations exist (L411-412).
  - Per-row provider resolution precedence: authored `provider_id` → config `provider_id` → `context.provider_bindings[tool_id]` → `context.provider_bindings["default"]` → `"tool-provider"` (L419-425).
  - Bindings: `raw_bindings.get(tool_id, raw_bindings)` — per-tool bindings when the config keys bindings by tool id, else a shared binding set (L426-427), resolved through `_resolve_bindings` (L428-434).
  - **Recorded precedence: resolved bindings override authored arguments — `arguments = {**authored_arguments, **arguments}` at L435-437.** Resolved values win; authored values are the fallback layer.
  - `state.stage_locals[f"tool:{tool_id}"] = arguments` (L442) — the invoked arguments are visible intra-stage under `tool:<id>`.
  - Outputs: `outputs[tool_id] = dict(tool_result.payload)` (L456-458) — keyed by tool target.
  - Error handling: `fail` / `continue` / `route_to_error_stage` via `_finish_tool_stage_error` (L391-392, L465-494).
- **How tool results become available:** `_invoke_tool` (L1592-1646) increments `tool_invocation_counter`, emits `tool_invocation`/`tool_result` events, and projects the invoker's error into a canonical error with `recoverability_class` metadata (L1622-1645). Successful payloads flow: `ToolInvocationResult.payload` → stage `outputs[tool_id]` (L458) → `canonical_payload` → `accumulated_outputs[stage_id]` (L151-152).
- **Binding sources** (`_resolve_binding`, L1081-1114): `literal`, `initial_payload` (path lookup into `context.initial_payload`, L1096-1097), `accumulated_outputs` (L1098-1099), `stage_locals` (L1100-1101), `context` (`context.to_canonical_dict()`, L1102-1103), `current_error` (`accumulated_outputs["__last_error__"]`, L1104-1105), and the four memory operations (L1106-1113). **An unknown `source` returns the binding spec verbatim (L1114) — a silent no-op**, and `_lookup_path` failures similarly yield nothing without a diagnostic.
- **How memory operations execute** (`_memory_operation`, L1223-1349): emit `memory_operation_start` (L1235-1242) → governance preflight via `memory_governance.validate_request` (L1244-1252, decision event L1379-1390) → adapter call (`memory_adapter_call` event L1275-1282, `_invoke_memory_adapter` L1393-1472 with legacy-signature compatibility) → postflight sanitize (L1303-1312) → binding payload normalisation `_memory_binding_payload` (L1328-1333, L1547-1582) → per-scope counter `stage_locals["__memory_ops__"]` (L1334, L1584-1589) → memory delta append (L1335-1340) → `memory_operation_end` (L1341-1348). Failures at any phase return `{"__binding_error__": error}` (L1270, L1301, L1325), extracted by `_extract_binding_error` (L1908-1922) and turned into a stage error.
- Nested binding resolution inside memory-write values: ALPHA-DEMO WP3 — a value that is itself a binding spec is resolved before the write (L1172-1188).
- Prompt rendering: `_render_prompt` (L1671-1674) uses `str.format_map` with `bindings.get(name, "")` — **missing template fields render as empty strings with no diagnostic** (C-8a runtime-side evidence).
- Other stage kinds: decision (L878-917, output `{output_key: canonical_payload(result)}`, default key `"decision"`, predicate result stored in `stage_locals["decision"]` L907); composite (L919-984, outputs keyed by `sub_stage_id`, recursion ceiling from governance metadata L927-930); terminal (L986-1006, resolves `output_bindings` as its outputs, sets `terminated`); error stage (L1008-1057, reads `accumulated_outputs[input_error_key or "__last_error__"]`, stores `incoming_error` in `stage_locals`, strategies `fallback`/`terminate`, governance-error propagation rule L1045-1047).

### Interpretation

- Input flow is **binding-driven, not expression-driven**: a stage receives values only through declarative binding specs resolved against a fixed source vocabulary. There is no interpolation of `${…}` references at runtime — interpolation exists only in prompt templates via `format_map` (with silent-empty failure) and in the Chord-side lowering (Investigation A).
- The precedence rule at L435-437 (bindings override authored arguments) is explicit and commented as recorded; it is the canonical runtime statement of authored-argument vs binding-layer authority.
- Silent resolution failures (unknown source verbatim at L1114, missing path → empty, missing template field → empty string) are the runtime half of C-8a: the runtime never diagnoses an unresolvable value reference.

---

## Area 3 — Context builder (`chorais/runtime/context_builder.py`)

### Verified facts

- `RuntimeContext` (L40-105): scena identity, `stage_graph`, `transition_graph`, `initial_stage_id`, `governance`, `provider_registry`, `tool_registry`, `memory_registry`, `scena_metadata`, `execution_state` (empty frozen mapping, L88). Frozen mappings via `MappingProxyType` (L369-373).
- Registries (commission "lines 198–251" — current locations):
  - Provider registry from `metadata["providers"]` at **L194-198**.
  - **Tool registry at L200-218**: scans every stage invocation with `kind == "tool"`; first declaration per target wins (L211); stores `{"stage_id": stage.id, "args_schema": dict(raw_args) if isinstance(raw_args, Mapping) else {}}` at **L213-218**. The commission's "223-226" figure remains accurate for the memory side: explicit `metadata["memory_scopes"]` consult is at **L223-226**, with validation L228-241 and auto-discovery from memory invocations as fallback L242-251.
  - **The known finding is confirmed: `tool_registry[target]["args_schema"]` captures authored arguments but nothing consumes them at runtime.** A repo-wide grep for `args_schema` returns exactly one production hit — the write site `context_builder.py:215-218`. All other `tool_registry` consumers (`executable_plan.py:153-163, 364-381` — `ExecutablePlanBuilder` uses the registry only for tool-policy construction: allow/deny, rate limit, sensitivity labels; `orchestration/persona.py:199-215`; `orchestration_surface.py:545-562, 17218-17228`) use it for existence/admission, never for argument carriage.
- Provider validation (EBC-1B) at L256-323; entry-stage resolution at L325-355 (`metadata["entry_stage_id"]` → topological root → lowest canonical index); `_shadow_validate_registry_boundaries` L378+.

### Interpretation

- The context builder is the point where **authored invocation arguments enter the runtime's static view** (`args_schema`) and then die: the runtime's actual argument path is the invocation rows in stage configs (Area 2, L399-412), and the registry copy is dead weight. This is a design input for WS-3 D2/D6: the "binding environment" a Chord author can reason about does not include the registry's argument snapshot.
- Memory scopes come from **metadata-sourced declarations** (`metadata["memory_scopes"]`, L223-226) with invocation-based auto-discovery only when no declaration exists (L242-251). Scope admission at runtime is governed per-operation by memory governance (Area 8), not by the registry.

---

## Area 4 — Tool invoker (`chorais/runtime/tool_invoker.py`)

### Verified facts

- `DefaultToolInvoker.invoke` (L111-329): schema validation only for registered intrinsic tools (`_SCHEMA_BY_TOOL` L62-71: `file_read`, `llm_generate`) plus `capability_profile.tools` (L479, validation L478-544); governance preflight `validate_request` (L167-179) whose `decision.normalized_arguments` feed the provider call (L232-236); provider output normalisation `_normalize_output` at **L395-398 — non-mapping provider outputs are wrapped as `{"value": raw}`** (the type-flattening point); sanitize via `sanitize_response` (L273-284); `_inject_metadata` merges provider metadata into `output_metadata` (L569-575); `_ensure_replay_metadata` (L577-616) injects `replay_metadata`, `replay_sealing_contract` and `provider_raw` (tool_input, tool_output, tool_error, provider name/version) into the result payload; `_build_invocation_metadata` (L546-567) builds a deterministic uuid5 id and synthetic epoch timestamp. The final payload returned is `with_replay` (L322-329).
- Result shape consumed downstream: `tool_result.payload` (a mapping) — stage executors key it by tool id (Area 2 L458) or use it as prompt-stage outputs with `rendered_prompt` setdefault (L307-311).
- `_validate_provider_output` (L658-680) requires `execution_status` on non-intrinsic provider outputs when a capability is bound.

### Interpretation

- **Type preservation is lossy at two points:** (1) `_normalize_output` wraps scalars/lists as `{"value": …}`; (2) `canonical_payload` (`runtime_classes.py:782-792`) canonicalises mappings via `to_canonical_dict` and wraps non-mapping stage outputs as `{"value": …}`. Between these, a value authored as a scalar can surface nested under a `value` key depending on the layer — the binding contract must pin where wrapping happens and what the Chord-visible shape is (the assembly lowering's ratified path `stage_<node>.output_payload.text` at `chord/bootstrap/assembly_lowering.py:258-262` is the only currently-stable deep path shape).
- Replay/provenance metadata (`provider_raw`) is attached to tool results, not to bindings — value-origin evidence exists per tool call (Area 9) but not per consumed binding.

---

## Area 5 — Parallel coordination results (WS-4 heritage)

### Verified facts (`chorais/runtime/parallel_coordinator.py`, 1156 lines)

- Vocabulary (L52-77): statuses `pending/running/succeeded/failed/timeout/refused/abandoned`; `FAILURE_STATUSES` L61; strategies ALL/FIRST/ANY/NAMED/QUORUM L65-72; timeout modes `continue/partial/freeze` L74-77. Canonical error codes L82-96. `parse_strategy` L112-152 (case-insensitive, `quorum_<n>` regex); `assert_quorum_attainable` L155-163; `resolve_join_deadlines` L170-227 (host clamp L222-226).
- Data shapes: `ParticipantOutcome` L235-257 (status, outputs, errors, events, `native_result`, metadata); `ParticipantRecord` L272-283 (post_join, drain_expired flags); `JoinResult` L297-310 (status, merged_outputs, errors, records, join_evidence).
- **Deciders (L317-410):** ALL — success iff every participant succeeded; FIRST — first terminal participant is the winner; ANY — first success wins, all-failed → fail; NAMED — required-set failures → fail, all required succeeded → success, **empty required set → silent success (L361-364)**; QUORUM — successes ≥ n, unattainable → fail.
- `join` (L458-627): per-join `ThreadPoolExecutor` (L503-505); barrier decisions; batch completions processed in authored order (L540-557); timeout expiry (L560-585); partial/freeze scope deadline (L587-604); bounded post-join drain (L609-611) via `_drain_stragglers` (L733-779) — **late results are recorded on their `ParticipantRecord` (`post_join=True`) and never aggregated into `merged_outputs`**; they remain attributable through `join_evidence`.
- **What gets merged** — `_aggregated_keys` (L805-828): FIRST/ANY → the winner only; NAMED/QUORUM → decided-terminal successes only; ALL → all pre-decision successes. `_build_result` (L830-1037): merged_outputs assembled in authored order (L884-890); failure attribution (L891-921) — all pre-decision failures aggregate with attribution codes, timeouts get synthetic `runtime.join.participant_timeout` errors; decision-failure synthetic errors (L925-981); `timeout_partial` warning (L982-994); determinism merge-order assertion (L996-1010). `join_evidence` (L1039-1094): per-participant key/status/completion_order/post_join/attribution_codes, completion_order_observed, merge_order, cancelled_keys, drain info. `merge_participant_events` (L1110-1156): authored-order renumbering, preserves `participant_key`/`participant_logical_time` in event metadata.
- **What happens to failed/refused/late participants' outputs:** their **outputs are excluded from `merged_outputs`** (only `_aggregated_keys` successes contribute); they are **not stored as values anywhere** — what survives is (a) their canonical errors (in `result.errors`), (b) their trace events (merged for every participant that produced an outcome, including refused/failed/post-join — `stage_executor.py:750-763` comment and `merge_participant_events` call), and (c) their join-evidence attribution entries. Refused status is assigned at `stage_executor.py:855-859` for errors with code prefix `runtime.policy.*`.
- **C-7a refusal pathway — the model for attributable runtime diagnostics** (`chorais/runtime/runtime_loop.py`): `_refuse_empty_scope_aggregate` (**L1266-1332**) emits `runtime.join.aggregate_without_participants` at **L1311-1328** with metadata `{stage_id, authored_strategy, available_deferred_participants: [], reason}`; the aggregate body never executes on silent success (routing at L419-430, refusal-as-precomputed-result at L431-443). Its sibling `runtime.join.aggregate_named_strategy_unsupported` fires at L942-983 (C-7a correction, `_flush_deferred_participants`), and `_deferral_boundary_result` (L780-840) refuses buffered participants crossing policy/termination/max-stage boundaries (`runtime.join.deferral_crossed_termination`, call sites L539, L618, L668, L731).
- **Where Level-S deferred participant outputs land:** `_flush_deferred_participants` (L842-1131) — `wait_for` maps to NAMED with required keys `stage:<name>` (L872-920; missing target → `scena.materialisation.wait_target_not_parallel` L883-899); aggregate strategies (L922-983); quorum attainability (L984-1000); deadlines (L1002-1030); fan-out forks (L1033-1049); participant work produces outputs keyed **`{f"stage:{deferred_stage_id}": canonical_payload(result.outputs)}`** (L1069) with participant key `stage:<id>` (L1078); join (L1086-1095); event merge (L1112-1119); **merged outputs written directly to `state.accumulated_outputs[key]` for each key (L1124-1125)** — so `stage:<id>` keys accumulate in the store; evidence returned as `{join_result.join_evidence, base_evidence}` (L1129); `join_failed = status != "success"` (L1130). Empty-buffer wait validation `_validate_empty_scope_wait` (L1133-1264) consults `accumulated_outputs[name]` (bare key), `accumulated_outputs[f"stage:{name}"]` (flush key), or a successful `stage_execution_end` trace (L1206-1216), refusing otherwise with `runtime.join.wait_without_participants` (L1241-1258).

### Interpretation

- The join produces a **rich, attributable coordination record** (join_evidence) that rides in `stage_end` metadata (Level-I: `stage_executor.py:780` → popped at L157-159; Level-S: `stage_execution_end` metadata `join_flush`, `runtime_loop.py:499-502`) — but the **values** of non-merging participants are dropped: there is no `refused_outputs` store. C-8b's "failed/refused treatment" acceptance items (C8B-05) will need either a value store for non-merged outcomes or a binding contract over join evidence.
- Merged outputs are keyed by participant key (`tool:<target>#<index>` / `stage:<id>`), preserving identity and merge order — good raw material for a participant-qualified binding contract.

---

## Area 6 — Aggregate/wait body execution boundary

### Verified facts

- **EBC-1A: non-tool rows inside executable bodies are refused, never silently skipped.** Three sites: tool stage (`stage_executor.py:322-360`), parallel block participants (`:515-551`), custom stage (`:217-249`) — all emit `runtime.stage.invocations_unexecuted` with counts and kinds before any execution.
- **Level-I**: a stage whose config carries non-empty `parallel_invocations` is intercepted before kind dispatch and executed entirely by `_execute_parallel_block_stage` (`:186-191`, `:496-787`). The stage's "body" **is** the participant block; there is no separate post-join body execution — the stage result is the merged join output (L765-787). Post-join work therefore cannot happen inside the same stage; it happens in separate `: tool` stages (the AB-11 pattern).
- **Level-S**: posture detection in `runtime_loop.run` (L352-364): `execution_parallel` marker without a `parallel_invocations` block buffers the stage as a deferred participant (L392-394); `wait_for`/`aggregate_mode` marks a join locus (L364). A join locus flushes the buffer **before its own body executes** (L396-443); a failed flush substitutes a precomputed error result and **the body never executes** (L431-443); a successful flush merges outputs ahead of the body's outputs (`stage_result.outputs = {**flush_outputs, **stage_result.outputs}`, L479-480) and warning markers ride in canonical_errors (L481-489). The body then executes exactly once via `stage_executor.execute` (L473-478).
- **What data an aggregate body currently has access to** (at the join locus, Level-S): after a successful flush, `accumulated_outputs` contains the `stage:<id>` participant entries written at L1124-1125, plus all previously accumulated stage outputs; binding resolution against `accumulated_outputs` (path `stage:<id>`), `stage_locals` (reset to `{"__tool_call_count__": 0}`, `stage_executor.py:114`), `initial_payload`, `context`, `current_error` and memory ops is available in principle. However, **no authoring or lowering surface produces `input_bindings`/`output_bindings` referencing `stage:<id>` keys**, and there is no participant-qualified accessor contract (winner selection under ANY/FIRST, eligible-set under QUORUM, failure treatment). This is exactly the recorded C-8b position: "deferred and merged participant results land in `RuntimeState.accumulated_outputs` under `stage:<id>` keys (attributed, merge-ordered) but no Chord authoring surface can reference them from an aggregate body" (FCQR INDEX, `chorais/.fugue/future/fcqr/INDEX.md:139-140`).
- On a **failed** join, the flush outputs (which include whatever `merged_outputs` were produced) still reach `accumulated_outputs[<join stage id>]` via the precomputed error result's outputs (L438-443 → `stage_executor.py:151-152`) — join outputs are stored even when the join decision fails, while the body is suppressed.

### Interpretation

- The runtime has already paid the hard part of C-8b's cost: participant outputs are stored under stable, attributable, merge-ordered keys. The missing piece is entirely on the binding/authoring side — a canonical result-binding contract (D5) can be defined over what the runtime already records.
- The body-suppression-on-failed-join rule (L431-443) is the precedent WS-3 should follow for any new binding-resolution failure at join loci: refuse loudly, keep outputs attributable, never execute on silence.

---

## Area 7 — Provider/assembly lowering (`chord/bootstrap/assembly_lowering.py`)

### Verified facts

- Lowering scope (L1-25): assembly graph nodes → canonical `prompt` stages (WP1), transition synthesis `stage_Start → stage_<node>… → stage_End` (WP2), output contract binding (WP3). Conservative trigger: fires only when the canonical scena has **no** stages and the `run` directive resolves to assemblies with graph nodes (L410-419). Fail-closed on unsupported features (edges L132-136, node routing/memory/hooks/execution L169-172, multi-part interpolations L89-92, non-ratified output references L282-287).
- **The `input_bindings` producer: the commission's "~205–210" figure is accurate** — `_lower_node` builds `config = {"model_provider_id": …, "prompt_template": …, "input_bindings": {}, "structured_output_schema": {}}` at **L205-212** (`input_bindings: {}` at L208, within the quoted range). Lowered assembly nodes currently author **no** input bindings; node arguments (`node.args`) are carried as provenance metadata, not bindings (L192-203, L200).
- Entry-stage seeding: `stage_Start` composite with `sub_stage_ids: []` at L429-442 and the linear transition chain at L469-483; `context_builder` entry-stage resolution (`context_builder.py:325-355`) then selects it. **This is the WS-1-closed seeding — documented here as existing**, not as new work.
- Output contract (WP3): `{{node.output.response}}` references lower to `{"source": "accumulated_outputs", "path": "stage_<node>.output_payload.text"}` (`_node_response_binding` L258-262, applied L288-292); literals lower to `{"source": "literal", "value": …}` (L293-295); optional memory-slot writes lower to `memory_write` bindings with a resolved nested value binding (L303-316). Evidence is carried in `metadata["assembly_lowering"]["output_bindings"]` (L289-295, L389).
- Metadata seeding refuses to clobber authored metadata keys (L485-496); provenance carriage follows the ratified synthesis pattern (L498-506).

### Interpretation

- Lowering is the only place today that emits `accumulated_outputs` bindings with deep paths (`stage_<node>.output_payload.text`) — i.e. the de-facto canonical shape for "a prompt stage's LLM payload" is `output_payload.text`. WS-3's result-binding contract should treat this as the existing precedent rather than inventing a second deep-path dialect.
- Lowered nodes author no input bindings at all, so assembly-driven flows currently have no value flow between nodes beyond the implicit linear prompt chain — reinforcing that the binding environment (C-8a's "binding environment" obligation) is the missing general mechanism.

---

## Area 8 — Governance surfaces that touch values (R-5 leakage risk check)

### Verified facts

- **Admissibility (`admissibility.py`)** is structural: `RuntimeCeilings` (recursion depth, persona hops, fanout, concurrency — L43-60) and `ProviderCapabilityEnvelope` (allowed providers/model families/tool classes/memory types — L63-80). **No check governs which values flow between stages.**
- **Tool governance (`tool_governance.py`)** operates per invocation: `DefaultToolGovernanceEnforcer.validate_request` — tool allowed/denied (L94-96), argument constraints (`_validate_argument_schema` L161-183), **sensitive-data blocking inside arguments** against `governanceMetadata["sensitive_patterns"]` (`runtime.policy.sensitive_data_blocked`, L108-110), and **redaction of argument values** via `redaction_metadata` (L112-113, `_redaction_map`/`_apply_redaction` L215-228). `sanitize_response` redacts response payload fields (L137-154). So values ARE policed at the tool-invocation boundary — arguments in, outputs out — with the normalized (post-redaction) arguments feeding the provider call (`tool_invoker.py:232-236`).
- **Memory governance (`memory_governance.py`)** operates per memory operation: `validate_request` (operation, scope, payload) → `MemoryGovernanceDecision` with `normalized_payload` and `redaction_applied` (L12-17, L54-64); `sanitize_response` on results (L21-25, L127+). Enforced at every binding-level memory op (`stage_executor.py:1244-1252`, `1303-1312`).
- **No admission/restriction layer exists for stage-to-stage value flow**: `accumulated_outputs`, `stage_locals`, `initial_payload` and `context` binding sources are resolved with no governance consultation (`_resolve_binding`, `stage_executor.py:1081-1114` — no governance call on any non-memory source). A binding can read any accumulated output, any stage-local, any context field, any initial-payload path.
- **Governance state itself rides inside the value store**: the circuit-breaker `_policy_state` map is written into `state.accumulated_outputs` (`stage_executor.py:1772-1780`) and read back from it (L1743-1748) — a governance surface collocated with (and addressable by) the general binding source `accumulated_outputs`.

### Interpretation

- The R-5 observation stands: **value-flow governance exists only at boundaries (tool calls, memory ops), not at bindings.** Any value that reaches a boundary is policed; any value that moves stage-to-stage via bindings is not. If WS-3 introduces participant-qualified binding (C-8b) or interpolation (C-8a), the policy surface for "what may a stage read" currently does not exist — C8B-10 ("Result access restrictions preserved") will need either a new binding-level admission check or an explicit recorded position that boundary policing is sufficient.
- `_policy_state` inside `accumulated_outputs` is a concrete leakage-shaped example: a generic `accumulated_outputs` binding with path `_policy_state` would hand Chord-visible binding resolution the internal circuit-breaker state, because nothing distinguishes reserved keys from stage values.

---

## Area 9 — Provenance/replay: value-origin evidence

### Verified facts

- **Binding resolution emits no value-origin evidence.** `_resolve_binding` (`stage_executor.py:1081-1114`) accepts an `events` list but only the memory-operation sources append events (`memory_operation_start/end`, `memory_governance_preflight/postflight`, `memory_adapter_call` — L1235-1348, L1379-1390, L1537-1544). A repo-wide grep for `binding_resolved` / `binding_source` / `value_origin` / `resolved_from` finds **no production hits** — no event kind, metadata field, or record captures *where* a consumed literal/initial_payload/accumulated_outputs/stage_locals/context/current_error value came from, nor which binding key consumed it.
- The frozen trace vocabulary confirms this: `RuntimeTraceEventKind` (`runtime_classes.py:29-49`, duplicated L72-92) contains tool and memory operation events but no binding events. Trace-governance source constraints (`trace_governance.py:66-86`) likewise.
- **Tool-call-level provenance exists**: `_ensure_replay_metadata` (`tool_invoker.py:577-616`) injects `replay_metadata`, `replay_sealing_contract` and `provider_raw` (tool_input, tool_output, tool_error, provider_name/version) into each tool result payload — i.e. *what was sent to and returned from a provider* is recorded, but *which binding produced the tool_input arguments* is not.
- **Governance/replay provenance exists at the execution level, not value level**: `provenance_chain.py` builds a `ProvenanceBundle` from audit records with identity, governance-decision, operational, restart, lowering and provider-selection chains (`build_provenance_bundle_from_audit`, L43-60); `runtime_trace_schema.json` and `replay_contract.py` govern event replay equivalence. None of these record binding provenance.
- Join evidence (Area 5) is the closest value-adjacent provenance: per-participant keys, statuses, completion order, merge order, attribution codes (`parallel_coordinator.py:1039-1094`) — provenance of *coordination outcomes*, not of consumed values.
- Event identity is deterministic: `event_id = f"{stage_id}:{logical_time:08d}:{event_kind}"` with `logical_time` incremented per event (`stage_executor.py:1865-1882`); `_build_invocation_metadata` uses deterministic uuid5 + synthetic epoch (`tool_invoker.py:546-567`).

### Interpretation

- **Nothing currently records WHERE a consumed value came from** (outside memory operations and raw provider payloads). The binding source, path, and resolved-key lineage are invisible in the trace. WS-3's C8A obligations ("attribution, provenance, replay" per FCQR INDEX L138) and C8B-12 (replay of selected populations) will require a binding-resolution provenance surface — the join-evidence pattern (structured, staged, riding existing event metadata rather than new event kinds) is the house style to follow.

---

## (a) Table of runtime value stores

| Store / field | Shape | Key format | Writers | Readers | Chord-visible? |
|---|---|---|---|---|---|
| `RuntimeState.accumulated_outputs` (`runtime_classes.py:471`) | `dict[str, Any]`; values are `canonical_payload` outputs (mappings canonicalised; non-mappings wrapped `{"value": …}`) | Bare `stage_<id>` for executed stages; `stage:<id>` for Level-S join-flushed participants; reserved `__last_error__`, `_policy_state` | `stage_executor.execute` L151-152, L153-154; Level-S flush `runtime_loop.py:1124-1125`; circuit breaker `stage_executor.py:1772-1780` | `_resolve_binding` `accumulated_outputs` source L1098-1099; error stage L1016-1017; empty-scope wait L1206-1216; circuit breaker L1743-1748; `RuntimeResult` L129-144 | Partially — reachable via `accumulated_outputs` bindings with path; only `stage_<node>.output_payload.text` is authorable today (assembly lowering L258-262). `stage:<id>` keys and reserved keys unreachable from Chord |
| `RuntimeState.stage_locals` (`runtime_classes.py:473`) | `dict[str, Any]`, per-stage ephemeral | `inputs`, `rendered_prompt`, `tool:<tool_id>`, `decision`, `incoming_error`, `__tool_call_count__`, `__memory_ops__`, `__ws4_join_evidence__` | Stage executors (L281/284, L442/831, L907, L1026, L98/114, L1584-1589, L780) | `stage_locals` binding source L1100-1101; join-evidence pop L157-159 | Partially — `stage_locals` bindings are authorable in spec but no lowering emits them; contents destroyed at stage end L170 |
| `RuntimeState.memory_deltas` (`runtime_classes.py:472`) | `dict[stage_id, list[dict]]`; entries `{"kind", "scope", "request", "result"}` | stage id → ordered list | `_append_memory_delta` L1884-1895 (call L1335-1340) | Surfaced on `RuntimeResult` (L129-144); not read by binding resolution | No binding source reads it |
| `PersonaRuntimeContext.initial_payload` (`runtime_classes.py:200-282`) | frozen mapping; entry payload | dotted paths via `_lookup_path` | Context/persona construction at invocation start | `initial_payload` binding source L1096-1097 | Yes in spec — no current lowering emits `initial_payload` bindings |
| `PersonaRuntimeContext.provider_bindings` | `dict[tool_id → provider_id]` plus `"default"` | tool id keys | Persona/registry construction | Provider resolution L419-425, L679-685 | No (infrastructure, not values) |
| `PersonaRuntimeContext.governanceMetadata` / `default_governanceMetadata` | frozen mappings | governance keys (`sensitive_patterns`, `tool_denylist`, `max_stages_executed`, …) | Host/persona construction | Governance checks (`stage_executor.py:1707-1726`, `tool_governance.py:108`) | No |
| `RuntimeContext.tool_registry["args_schema"]` (`context_builder.py:213-218`) | `dict[target → {stage_id, args_schema}]` | tool target | `build_runtime_context` L200-218 | `ExecutablePlanBuilder` tool policies only (`executable_plan.py:364-381`); **`args_schema` never consumed** | No |
| `RuntimeContext.memory_registry` (`context_builder.py:220-251`) | scope declarations from `metadata["memory_scopes"]` or invocation auto-discovery | scope names | `build_runtime_context` | memory governance / adapters | No |
| Memory adapter scopes (via binding ops) | adapter-defined; normalised to `{"scope", "records"/"matches"/"key"/"acknowledged"}` payloads (`_memory_binding_payload` L1547-1582) | scope + key/query | `_memory_operation` pipeline L1223-1349 | `memory_read/search/write/delete` binding sources L1106-1113 | Yes in spec — memory bindings are authorable; governed per op (Area 8) |
| Join outputs (transient → accumulated) | `merged_outputs: dict[participant_key → payload]` in authored order | `tool:<target>#<index>` (Level-I, output keys collapse to bare target when unique, `stage_executor.py:656-668`) and `stage:<id>` (Level-S, `runtime_loop.py:1069/1078`) | `ParallelCoordinator._build_result` L830-1037; flush L1124-1125 | Stage outputs → `accumulated_outputs`; join_evidence in `stage_end` metadata | **No** — C-8b: no authoring surface can reference them |
| `JoinResult.join_evidence` (`parallel_coordinator.py:1039-1094`) | structured dict: per-participant key/status/completion_order/post_join/attribution_codes, merge_order, cancelled_keys, drain info | participant keys | `_build_result` | `stage_end` / `stage_execution_end` metadata only | No |
| Tool result payloads (per call) | `payload` mapping + `replay_metadata`/`provider_raw` (`tool_invoker.py:577-616`) | keyed by tool id in stage outputs L458 | `DefaultToolInvoker.invoke` L111-329 | stage executors; `ToolInvocationResult.output` | No (consumed values, not addressable stores) |
| Circuit-breaker `_policy_state` (`stage_executor.py:1772-1780`) | `dict[stage_id → {circuit_open: bool}]` inside `accumulated_outputs` | stage id | `_record_circuit_breaker_outcome` L1756-1780 | `_validate_circuit_breaker` L1728-1754 | **Incidentally yes** — addressable by a generic `accumulated_outputs` binding (leakage-shaped, Area 8) |

## (b) Table of value-flow gaps (what the runtime has but Chord cannot reach)

| Gap ID | What the runtime has | What Chord cannot reach | Evidence |
|---|---|---|---|
| **C-8b (recorded obligation, WS3-C8B-01..10)** | Participant outputs stored under attributable, merge-ordered `stage:<id>` / `tool:<target>#<index>` keys; join evidence with statuses, completion and merge order; failed/refused/late participants attributed in evidence and errors | Any authoring or lowering surface producing bindings to participant results; participant-qualified access; winner/eligible-set selection under ANY/FIRST/QUORUM; failed/refused treatment as values (non-merged outputs are dropped, not stored) | `runtime_loop.py:1069, 1078, 1124-1125`; `parallel_coordinator.py:805-828, 1039-1094`; FCQR INDEX `future/fcqr/INDEX.md:139-140` |
| **C-8a runtime half (obligation WS3-C8A-01..06)** | Binding resolution with fixed source vocabulary; prompt `format_map` rendering | Missing-reference diagnostics: unknown binding `source` returned verbatim (silent), missing path → empty, missing template field → empty string; no resolution contract, precedence statement, or type-preservation guarantee visible to authors | `stage_executor.py:1114, 1897+` (`_lookup_path`), `1671-1674`; FCQR INDEX `future/fcqr/INDEX.md:138` |
| **G-1: reserved-key leakage surface** | `_policy_state` and `__last_error__` live in the same dict the `accumulated_outputs` binding source reads | No admission check distinguishes reserved keys from stage values; a generic binding could read internal policy state | `stage_executor.py:1743, 1772-1775` vs `1098-1099`; Area 8 finding (no binding-level governance) |
| **G-2: args_schema dead carriage** | Authored invocation arguments captured into `tool_registry[target]["args_schema"]` | No consumer anywhere; authors cannot reason that the registry snapshot reflects what executes (the invocation rows are the real path) | `context_builder.py:213-218` (sole `args_schema` production hit); `executable_plan.py:364-381` |
| **G-3: stage_locals non-promotion** | Intra-stage values (`inputs`, `tool:<id>` arguments, `decision`, `incoming_error`, `__memory_ops__`) exist in `stage_locals` | Nothing promotes them to `accumulated_outputs`; `stage_locals` bindings are spec-authorable but no lowering emits them; contents destroyed at L170 | `stage_executor.py:170, 281, 442, 907, 1026, 1584-1589` |
| **G-4: memory_deltas unreachable** | Ordered per-stage memory operation journal with request/result payloads | No binding source reads `memory_deltas`; only adapter round-trips are bindable | `runtime_classes.py:472`; `stage_executor.py:1884-1895`; `_resolve_binding` L1081-1114 |
| **G-5: binding provenance absent** | Deterministic event ids, tool-call `provider_raw`, join evidence, provenance bundles | No record of which binding/source/path produced a consumed value; no binding-resolution events for non-memory sources | `tool_invoker.py:577-616`; `stage_executor.py:1081-1114, 1865-1882`; `provenance_chain.py:43-60` |
| **G-6: key-dialect bifurcation** | Two key formats in one store (bare `stage_<id>` vs `stage:<id>`) | No contract tells authors which dialect applies where; empty-scope wait must probe both (`runtime_loop.py:1206-1216`) | `stage_executor.py:151-152`; `runtime_loop.py:1069, 1206-1216` |
| **G-7: type-flattening points** | `canonical_payload` wraps non-mappings as `{"value": …}`; `_normalize_output` does the same for provider outputs | No authored-side contract for the resulting shape; only the assembly-lowering deep path `output_payload.text` is stable | `runtime_classes.py:782-792`; `tool_invoker.py:395-398`; `assembly_lowering.py:258-262` |

## (c) Line-number drift vs commission-quoted figures

| Commission figure | Current location | Drift |
|---|---|---|
| Stage-executor inputs "around lines 620–715" | Sequential tool-stage input/binding block: `stage_executor.py:399-463`; prompt-stage binding: L270-284; parallel fork/work: L653-876; parallel-block EBC-1A: L515-551 | **Large drift** — the quoted range now covers mid-parallel-block machinery; the binding/invocation logic moved earlier in the file |
| Context builder "lines 198–251" | Provider registry L194-198; tool registry L200-218 (`args_schema` L213-218); memory registry L220-251 | Minor drift (start shifted 198→194); range substantially correct |
| Context builder "223–226" (metadata memory scopes) | `context_builder.py:223-226` | **Accurate** — no drift |
| Assembly lowering `input_bindings` producer "~205–210" | `chord/bootstrap/assembly_lowering.py:205-212` (`input_bindings: {}` at L208) | **Accurate** — within quoted range |
| C-7a refusal `runtime.join.aggregate_without_participants` (earlier commissions quoted ~L425/L1224) | `_refuse_empty_scope_aggregate` `runtime_loop.py:1266-1332`, error emission L1311-1328 | **Large drift** downstream |
| (Session-verified additions) EBC-1A sites L322-360 / L515-551 / L217-249; `_resolve_bindings/_resolve_binding` L1059-1114; memory pipeline L1223-1349; `_policy_state` L1743/1772-1775; `_flush_deferred_participants` L842-1131; `_validate_empty_scope_wait` L1133-1264 | — | Recorded so later WS-3 documents cite current positions |

---

*Investigation B complete. All claims above carry file:line evidence verified against the working tree this session (2026-12-14). No code, tests, or other files were modified; no commits made. This document is the sole write artefact.*
