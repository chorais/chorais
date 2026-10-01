# M.4 FINAL ACCEPTANCE ASSESSMENT
# Architectural Connectivity, Ownership and Bridge Assurance

| Field | Value |
|---|---|
| Tranche | HITL-3 / Batch M / M.4 Final Acceptance Review |
| Date | 2026-10-01 |
| Authority | Tech Lead (Calum / figurativelycthulhu) |
| Executor | Zed (GC) |
| Status | REVIEW COMPLETE — awaiting tech-lead verdict |
| Mutation rule | Evidence gathering and analysis only. No code, documentation, test, or retirement changes. The only write performed is this assessment file. |
| Session log | Recording is DEFERRED to ratification — the no-documentation-changes rule was read as covering the Batch M session log. No log entry was appended. |
| Path convention | Package-relative paths as used by the governing M.4.2 documents (e.g. `chorais/runtime/persona_executor.py` denotes `chorais/chorais/runtime/persona_executor.py`; `cognition/...` is repo-root resident). All line numbers verified this session. |

---

## EXECUTIVE SUMMARY

M.4 set out to wire the existing Cognition Engine into Chorais across an ADR-0092 delegation boundary, under the ratified rulings D-1..D-10, R1..R12, DR-1, DR-S3, DR-S6-1..5, DR-S7-1, and the binding implementation principle mutation > extension > creation.

This review, performed on the current tree with no prior reports assumed, finds:

1. **The bridge is real and demonstrable.** One delegation crossing exists — `CognitionEngineRuntime.execute_delegation` (`cognition/engine/runtime.py`, defined once at L182). It has exactly two production callers: the workflow seam (`chorais/runtime/persona_executor.py` L731) and the Mode B CLI shared core (`chorais/cli/cognition_integration.py` L160). Every other reference in the tree (50 grep hits) is test-side capture or patching in the S1–S8 suites.

2. **The ownership model is realised.** Chorais owns orchestration, identity, policy, materialisation, persistence and audit. Cognition owns actor resolution, cognition execution and response production. The facade never imports `chorais` (in-code comment L172–180 + S1 import-direction guard). The contract family is the sole approved creation (`cognition/delegation/contracts.py`) and is 100% stdlib.

3. **The execution path is connected end to end** on both required ingress paths: workflow delegation (`X.9 gate → DelegationProfile → bridge`) and Mode B CLI (`chorais cognition run → shared core → bridge`), with `DelegationRequest.query` surviving to rendering (R10 closed at S6) and the real response envelope reaching the caller unmodified.

4. **The authority model is coherent.** Retirements (S5 pseudo-envelope, S8 provider-invoker authority, S7 fabricated CLI pipelines) are verified by absence on the current tree. Provider authority is singular (`chorais/runtime/provider_runtime.py::invoke_provider`, X.9-gated, L239). Registry resolution for the bridge is singular (`cognition/registry/resolve.py`). Delegation policy is singular (`DelegationProfile`, `chorais/runtime/orchestration/identity_governance.py` L597).

5. **Known engine deficiencies remain and are correctly outside M.4.** The cognition engine's internal scaffolding (no provider execution inside cognition, fixed confidence, inert consensus/arbitration branches, dormant CEIT/RDBC/ECE families, the `cognition/engine/__init__.py` stub family) is pre-existing and was confirmed by R11 to be M.5 work. None of it blocks the bridge.

**Recommendation: M.4 COMPLETE WITH RECORDED DEFERREDS.** Every deferred item is either an M.5-classified cognition-engine deficiency, a §16.25.2 cluster deferral, a recorded latent concern, or a future-design observation — each explicitly outside M.4 scope by standing rulings. Evidence per claim is cited throughout.

---

## REPORT 1 — AUTHORITATIVE EXECUTION PATH REVIEW

### 1.1 Mode B CLI path: `chorais cognition run`

| # | Step | Owner | Implementation surface | Inputs | Outputs | Authority exercised |
|---|---|---|---|---|---|---|
| 1 | Command registration | Chorais CLI | `chorais/cli/main.py::_build_parser` L822–826 → `register_cognition_subcommand` | argparse subparsers | registered `cognition` command | R6/R7 CLI ownership; snapshot registered (`chorais/runtime/cli_lsp_schema_snapshot.json` `commands.cognition`) |
| 2 | Dispatch + version context | Chorais CLI | `chorais/cli/cognition_integration.py::handle_cognition_command` / `handle_cognition_run` | argv | versioned context, parsed args | CLIVersioningIntegration; errors via `format_cli_error_output`, exit 1 |
| 3 | Shared execution core | Chorais CLI (authoritative, R8) | `cognition_integration.py::run_cognition_delegation` | query, actor_reference, provider, execution_id | DelegationRequest | Counter=1 (CLI = fresh execution, DR-1); identity computed Chorais-side |
| 4 | Identity computation | Chorais (D-8 owner) | `chorais/natos/execution_identity.py::compute_delegation_identity` | execution_id, stage_id=`cognition.cli`, actor_reference, actor_type=PERSONA, context_values, execution_parameters, counter=1 | stable delegation identity (sha256 over registered stable fields) | Chorais assigns identity; Cognition never re-derives |
| 5 | Request contract build | Chorais | DelegationRequest construction (S1 contract) | query verbatim; runtime_metadata {provider, delegation_counter, delegation_identity}; governance_metadata {} (DR-S7-1) | frozen 10-field contract | Boundary contract ownership (D-3 caveat) |
| 6 | NATOS materialisation | Chorais (NATOS V1 owner) | `PersonaExecutor._materialise_delegation_request` (`persona_executor.py` L691–720) | request + identity | `NatosEnvelope` kind=DELEGATION, type=delegation.request, `envelope_id=delegation-request-{identity}`, trace_hash=sha256(canonical payload) | D-2/Q-M4-1: NATOS begins at materialisation; identity required loudly (D-8 §9.6) |
| 7 | Bridge crossing | The ONE bridge | `CognitionEngineRuntime.execute_delegation` (`cognition/engine/runtime.py` L182) | envelope dict, repo_root, runtime_hub | response envelope dict | ADR-0092 seam; loud envelope validation (kind/type/payload mapping → TypeError/ValueError) |
| 8 | Contract materialisation | Cognition boundary | `DelegationRequest.from_dict` (contracts.py L193–215) | envelope payload | frozen DelegationRequest | Missing/unknown keys rejected loudly (S1 rulings) |
| 9 | Actor resolution | Cognition (R5 owner) | `cognition/registry/resolve.py::resolve_reference` | kind, reference, repo_root, runtime_hub | PersonaModel (via runtime hub → chord_adapter, stdlib fallback) | Runtime-hub resolution FIRST (R5); loud `InvalidReferenceError`/`ArtifactNotFoundError`; non-Persona rejected |
| 10 | Context translation | Cognition facade | `runtime.py::_delegation_execution_context` L278–288 | request fields | engine-native ExecutionContext (`user_intent=request.query` per DR-S6-2; governance from `governance_metadata["governance_contract"]` with defaults; routing from runtime_metadata; determinism_seed defaults execution_id) | Internal cognition form (F2: no third context) |
| 11 | Cognition execution | Cognition engine | `execute_persona_only` (runtime.py L105–130) → `CognitionOrchestrator.execute` (`cognition/engine/orchestrator.py` L84–121) | pseudo-cluster, persona model, context | PersonaExecutionResult; metadata["governance"]={profile_id, policy_version, evaluated} (runtime.py L92–99) | Cognition owns cognition (ADR-0092). Persona scaffold = prompt + input echo (no LLM — M.5) |
| 12 | Response assembly | Cognition facade | DelegationResponse construction (runtime.py, D-8 echo block) | result.output_payload, result.trace_event_ids, result.metadata | DelegationResponse with `replay_metadata={delegation_counter, delegation_identity}` echoed verbatim | Echo-or-produce, never re-derive (design §4.3) |
| 13 | Response envelope | Cognition facade | `_delegation_response_envelope` (runtime.py) | response | NATOS delegation.response, `id=delegation-response-{identity}`, trace_hash=sha256(canonical response dict), `created_at`=wall-clock (operational only) | NATOS ends at cognition boundary handling |
| 14 | Dematerialisation + audit | Chorais | `PersonaExecutor._dematerialise_delegation_response` (L737–778) | envelope dict + request | DelegationResponse (loud kind/type checks; `echoes(request)` identity check; replay echo enforcement) | M-S9 loud failure; identity drift fails |
| 15 | Emission | Chorais CLI | `emit_delegation_response` | response + envelope | json/yaml/text of the REAL envelope (no re-wrapping) | R7: raw cognition output contract for Mode B |

### 1.2 Workflow delegation path

Entry: scena → stage executor → `PersonaExecutor.execute` → `_invoke_provider` (`persona_executor.py` L368–383). Binding order (comment in code): **X.9 gate first** (`run_x9_gate_with_session_log`), then `_execute_via_delegation` (L460–523):

1. `_delegation_policy(persona_ir)` (L522–547): reads authored `governance_metadata['delegation']` rules and coerces through the authoritative `GovernanceProfile` → `DelegationProfile`. No second policy system (R4).
2. `_delegation_authorised` (L549–563): DR-S3 sub-rulings — `max_depth >= 1` (0 prohibits), forbidden targets win, exact string match on `actor_reference`, `require_explicit` composed with the `execution_flags["delegation"]` carrier.
3. Not authorised → `None` → **existing in-process provider path unchanged** (`_to_provider_request` L813+ → `provider_runtime.invoke_provider`, X.9-gated). Default-green preserved (DR-S3).
4. Authorised → `_build_delegation_request` (L563–661): execution identity required loudly; stage_id from cluster_id/assembly_id/persona_id; D-4 memory references (entries with explicit `id`/`ref` only); `context_values={execution_id, trace_id, memory_values}`; `execution_parameters={temperature, max_tokens, requested_provider, requested_model}`; **query = `_request_prompt(request_payload["input"])` verbatim** — the same source the in-process path uses (L942–946, L836); `governance_metadata = _build_x9_persona_provider_metadata(context)` — single governance derivation, two consumers (X.9 and the envelope); counter from `_next_delegation_counter` (L663–689: metadata **top level**, +1 on issue, loud `TypeError` on corrupt state); identity via `compute_delegation_identity`.
5. Materialise → cross bridge → dematerialise (identical to steps 6–14 above; hub passed through — R5).
6. `_delegation_provider_response` (L780–811): wraps DelegationResponse as `ProviderResponse` — `output_text = outputs['output']` when a string, else canonical JSON of outputs; `metadata={delegated: True, delegation_execution_id, actor_reference, requested_provider, requested_model}`; `raw_output` carries the full response dict for audit. The executor's post-provider flow logs `persona.provider.delegated.ok` (L147–156). Comment records explicitly: no provider adapter is invoked on this path — provider execution wiring into the delegated path is M.5 scope (absent provider execution).

### 1.3 Sequence diagram (Mode B and workflow converge at step 6)

```mermaid
sequenceDiagram
    participant CLI as Chorais CLI (Mode B)
    participant WF as PersonaExecutor (workflow seam)
    participant CH as Chorais identity/NATOS
    participant B as Bridge: CognitionEngineRuntime.execute_delegation
    participant R as registry/resolve.py
    participant E as CognitionOrchestrator
    participant D as Dematerialiser (Chorais)

    CLI->>CH: run_cognition_delegation (counter=1)
    WF->>CH: X.9 gate -> DelegationProfile -> authorised
    CH->>CH: compute_delegation_identity (D-8)
    CH->>CH: _materialise_delegation_request -> NATOS delegation.request
    CH->>B: execute_delegation(envelope, repo_root, runtime_hub)
    B->>B: loud envelope + contract validation
    B->>R: resolve_reference(actor_reference) via runtime hub
    R-->>B: PersonaModel
    B->>E: execute_persona_only(context{user_intent=query})
    E-->>B: PersonaExecutionResult (+ governance metadata)
    B->>B: DelegationResponse (replay_metadata ECHOED)
    B-->>D: NATOS delegation.response envelope
    D->>D: echoes(request) + replay-echo checks (loud)
    D-->>CLI: response + real envelope emitted
    D-->>WF: ProviderResponse(delegated=true)
```

### 1.4 Authority map

| Authority | Owner surface | Evidence |
|---|---|---|
| Delegation policy | `DelegationProfile` (`chorais/runtime/orchestration/identity_governance.py` L597; embedded in `GovernanceProfile` L775) | R4; seam consults only |
| Delegation identity | `chorais/natos/execution_identity.py` | D-8; computed Chorais-side only |
| NATOS taxonomy | `chorais/natos/natos_envelope.py` V1 (L25–34 kinds, L65–76 delegation types) | R1 ruling; V2 untouched (zero `delegat` matches in `natos_envelope_v2.py`) |
| Bridge crossing | `cognition/engine/runtime.py::execute_delegation` L182 | single definition; 2 production callers |
| Actor resolution | `cognition/registry/resolve.py` | R5 activation; hub passed through |
| Provider execution (Chorais) | `chorais/runtime/provider_runtime.py::invoke_provider` L239 (X.9-gated) | R3/F1 |
| Provider dispatch (harness only) | `cognition/provider/dispatcher.py` | callers: `cognition/cli/main.py` L11, `cognition/simulation/cli.py` L7, provider tests only |
| Orchestration / stage progression | Chorais runtime (PersonaExecutor + stage executor) | D-1 |
| Cognition execution | `cognition/engine/orchestrator.py` | ADR-0092 |
| Trace generation | `cognition/trace/engine.py::DeterministicTraceEngine` (canonical hash L103–108) | engine-side trace; ids echoed into response |
| Persistence | Chorais (stores, replay artefacts, audit) | D-4/D-7; cognition `memory_outputs` declarations only |

---

## REPORT 2 — ENVELOPE TRANSFORMATION REVIEW

### 2.1 Ingress transformation chain (Chorais → Cognition)

```
DelegationRequest (frozen slots contract, 10 fields)
    │  to_dict(): canonical dict — recursively sorted keys, tuples→lists (contracts.py L176–191)
    ▼
NatosEnvelope.create — V1 taxonomy (persona_executor.py L691–720)
    │  envelope_kind=DELEGATION, envelope_type=delegation.request
    │  envelope_id = "delegation-request-{identity}"   ← D-8, replay-stable
    │  trace_hash  = sha256(json canonical of payload)
    │  metadata    = {execution_id, stage_id, actor_reference}
    │  payload     = canonical contract dict
    ▼
envelope.to_dict() — wire representation
    │  (crossing: the ONE bridge)
    ▼
Facade loud validation (runtime.py L182+): envelope_kind/type checks, payload mapping check
    ▼
DelegationRequest.from_dict (contracts.py L193–215)
    │  required keys: actor_reference, actor_type, execution_id, query, stage_id
    │  unknown keys → ValueError; missing keys → ValueError; non-mapping → TypeError
    ▼
Engine-native ExecutionContext (runtime.py L278–288) — internal cognition form
```

**Producer/consumer per transformation:** Chorais produces the contract and the NATOS envelope; the facade consumes the wire dict and re-materialises the contract; the facade alone produces the internal context. **Mapping rules:** contract fields map 1:1 to dict keys; `actor_type` string→enum coerces loudly; `user_intent` ← `request.query`; governance envelope ← `governance_metadata["governance_contract"]` with sanctioned defaults (profile `default`, policy `1.0.0`, risk `low`); routing ← `runtime_metadata` provider/model; `determinism_seed` defaults to `execution_id`.

**Validation/rejection rules:** every violation loud — `TypeError` for type violations, `ValueError` for structurally-valid-but-semantically-invalid values (S1 secondary defaults, tech-lead-approved). Query stored verbatim, validated non-empty-after-strip, never mutated (M-S9).

### 2.2 Egress transformation chain (Cognition → Chorais)

```
PersonaExecutionResult (+ governance metadata)
    ▼
DelegationResponse (frozen slots contract, 8 fields; runtime.py D-8 echo block)
    │  outputs = dict(result.output_payload); traces = tuple(result.trace_event_ids)
    │  governance_outcomes = result.metadata.get("governance", {})
    │  adjudication_outcomes = {}          ← D-9 declarations (empty today)
    │  memory_outputs = ()                 ← D-4 declarations only (empty today)
    │  replay_metadata = {delegation_counter, delegation_identity} ECHOED from request
    ▼
to_dict(): canonical dict (contracts.py L278–291)
    ▼
_delegation_response_envelope (runtime.py)
    │  envelope_kind=DELEGATION, envelope_type=delegation.response
    │  id = "delegation-response-{identity}" (uuid4 fallback ONLY if identity absent —
    │       unreachable in production: Chorais materialisation fails loudly without identity)
    │  trace_hash = sha256(canonical response dict); created_at = wall-clock (operational)
    ▼
envelope dict — returned to Chorais
    ▼
_dematerialise_delegation_response (persona_executor.py L737–778)
    │  dict/TypeError; kind/ValueError; type/ValueError; payload-mapping/TypeError
    │  DelegationResponse.from_dict → echoes(request) identity check →
    │  replay echo enforcement (counter/identity drift → ValueError)
    ▼
ProviderResponse wrap (persona_executor.py L780–811) → executor post-provider flow
```

### 2.3 Information accounting

- **Preserved verbatim:** `query`; `execution_id` and `actor_reference` (echo-only, `echoes()` enforced); `delegation_counter`/`delegation_identity` (double-enforced echo: facade assembles from request, Chorais verifies); governance envelope (read-only — D-5); memory references and values-in-context (D-4); provider/model routing; outputs; trace event ids; full response dict in `raw_output` for audit.
- **Transformed:** contract ↔ canonical dict; actor *reference* → resolved *model* inside cognition (the expansion never crosses back — D-2 anti-drift); engine result → response contract; response contract → `ProviderResponse` wrap at egress.
- **Discarded:** nothing from the contract is silently dropped (`from_dict` unknown-key rejection guarantees it). Currently-empty by design: `adjudication_outcomes` (D-9 runtime mapping is future), `memory_outputs` (declarations only, persistence is Chorais-owned). In-process-only operational fields (e.g. `ProviderSignal.timestamp`) never enter the delegated path.

### 2.4 Future-engine extensibility (assessment only)

The pattern — NATOS kind/type boundary + a boundary-owned contract family + a facade that validates loudly and translates to engine-native forms — is structurally engine-agnostic:

- **Transport abstraction:** the V1 taxonomy proved extensible by adding `delegation.request`/`delegation.response` (S2) without schema upheaval; a future engine family would add boundary types in the same taxonomy. `ActorType` already encodes the capability model (persona/cluster/arbiter) rather than a concrete engine.
- **Ownership separation:** the facade never imports the host (S1 crossing freeze, enforced by test); the contract is stdlib-only. A future engine plugs in behind the same contract discipline.
- **Couplings to note (not defects):** the facade itself contains cognition-specific translation (`_delegation_execution_context`, persona resolution). A second engine family would add its own facade entry keyed on its own envelope type — no second bridge, but facade code is per-engine by design. `repo_root` and `runtime_hub` parameters today assume the Chorais repository layout (`Path(__file__).parents[2]` at the workflow call site).
- **Portability:** identity lifecycle (host-computed, echoed), replay model (recorded artefacts, identity-stable ids) and versioned NATOS transport are all portable properties. **Caution:** the contract family itself carries no explicit schema-version field today; versioning currently rides on the NATOS envelope `envelope_version`. A future multi-engine world may want contract-level versioning — recorded as architectural debt, not an M.4 item.

---

## REPORT 3 — IDENTITY, REPLAYABILITY AND REPRODUCIBILITY REVIEW

### 3.1 Deterministic infrastructure (verified)

| Property | Owner surface | Mechanism | Evidence |
|---|---|---|---|
| Delegation identity | `chorais/natos/execution_identity.py::compute_delegation_identity` | sha256 over canonical JSON of the registered stable-field set `(actor_reference, actor_type, context_values, delegation_counter, execution_id, execution_parameters, stage_id)`; recursive key-sorted normalisation; **any datetime → `1970-01-01T00:00:00Z` sentinel** (wall-clock exclusion, x8133 precedent); `runtime_metadata` deliberately excluded (no circularity) | file read this session |
| Counter lifecycle | `PersonaExecutor._next_delegation_counter` | metadata **top level**; +1 when issued (per-attempt semantics ratified at S4 review); per-scena-execution scope (DR-1); loud `TypeError` on corrupt state; CLI fixed at 1 (fresh execution) | L663–689 |
| Request envelope id | `_materialise_delegation_request` | `delegation-request-{identity}` — derived, not generated | L712 |
| Request trace_hash | same | sha256 of canonical request dict | L703–705 |
| Response identity echo | facade | `replay_metadata` copied verbatim from `request.runtime_metadata`; never re-derived | runtime.py echo block; dark tests `test_replay_echo_enforcement` (S4) |
| Response envelope id | `_delegation_response_envelope` | `delegation-response-{identity}` | runtime.py |
| Trace canonical hash | `cognition/trace/engine.py::finalize` L74–108 | sha256 over canonical stream (sorted keys, compact separators) | file read |
| Replay | D-7 | Replay re-validates the **recorded** artefact; no re-delegation | S4 integration `test_recording_validates_without_redelegation` (bridge monkeypatched to raise; recording still validates) — L297–299 |
| Envelope fidelity | SDK hydration | `EnvelopeHydrator` (`chorais/sdk/hydration.py` L47–76); S3/S7 integration tests prove real bridge envelopes hydrate faithfully and round-trip through JSON | `test_real_bridge_envelopes_hydrate_faithfully`, `test_envelopes_round_trip_through_json` |

### 3.2 The ratification statement

> "identical inputs produce identical bridge identities and replay artefacts regardless of execution time"

**TRUE for the bridge identity layer and identity-bearing replay artefacts**, with two precisely-scoped operational exceptions, both excluded from identity inputs by construction:

1. **Response envelope `created_at`** is wall-clock (`datetime.now(timezone.utc)` in `_delegation_response_envelope`). It is an operational stamp on the envelope, not part of the identity, not part of `trace_hash` (which hashes the response *contract* dict, not envelope fields), and not part of `replay_metadata`. Two identical crossings produce identical identities and identical `trace_hash`/`replay_metadata` with different `created_at` values — by design (D-8 wall-clock exclusion).
2. **The uuid4 fallback** in the response envelope id (`delegation-response-{uuid4()}`) triggers only when the request carries no identity. It is unreachable from production crossings because Chorais materialisation fails loudly (`ValueError`, L698–701) when `runtime_metadata['delegation_identity']` is absent. It is a defensive branch for boundary-valid-but-identity-less envelopes, outside the Chorais-issued identity lifecycle.

Additional precision: response *content* determinism is currently total because cognition's delegated execution is deterministic scaffolding (prompt construction, fixed confidence 0.5, deterministic trace, echo payload) — probabilistic model output does not enter the delegated path today because provider execution does not occur inside cognition (M.5 item). When provider execution is wired in (M.5), response content becomes probabilistic by nature; the deterministic claim must then be read as scoped to infrastructure (identities, counters, envelope ids, trace hashes, replay echoes), which is exactly how D-8 was ratified. Scena-level `run_id`/`play_id` (uuid4 instance ids in `ExecutionIdentity`) are a different layer entirely and are not bridge identity.

### 3.3 What can be replayed / reproduced / verified / what remains probabilistic

- **Replayable:** the recorded request + response envelope pair (identity-stable ids), re-validatable without re-delegation (D-7, S4 evidence).
- **Reproducible:** delegation identity, counter ordinals, envelope ids, trace canonical hashes, replay_metadata echoes — for identical inputs, independent of execution time.
- **Verifiable:** identity drift (response `echoes` + replay-echo double enforcement), envelope integrity (trace_hash over canonical dicts), hydration fidelity (SDK round-trip tests).
- **Probabilistic (today, none in the bridge):** LLM output variance would enter only via future provider-execution wiring inside cognition (M.5). The engine's current fixed scaffolding (confidence 0.5) is deterministic.

---

## REPORT 4 — PROMPT CONSTRUCTION REVIEW (architectural assessment only)

**Where prompts originate.** `PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py` L31–109) constructs a pure structured prompt dict — the class explicitly does NOT integrate with any LLM provider. Persona information enters from the resolved `PersonaModel` (persona_id, version, cognition, config blocks); weights/behaviour/memory enter from engine subsystems; governance from the context.

**Where query lineage originates.** The canonical task-input chain, repaired at S6 and verified this session:

```
DelegationRequest.query (verbatim, non-empty-after-strip)
    → ExecutionContext.user_intent          (runtime.py L278–288, _delegation_execution_context)
    → prompt["query"] = context.user_intent (persona.py L61–65, S6 comment in code)
    → Renderer USER section                 (renderer reads the "query" key and nothing else for USER)
```

Producer-side repair per DR-S6-1: the renderer contract was NOT changed; no precedence chain exists; `input_payload["query"]` is not consulted as a source. Per DR-S6-5, USER carries the query and nothing else — persona, governance, weights, behaviour, memory each remain in their own structured blocks of the prompt dict.

**Query is canonical task input; query is not the prompt.** Evidenced by the builder structure: `query` is one semantic element alongside `system`, `instructions`, `weights`, `behaviour_state`, `memory_snapshot`, `persona`, `context`, `cognition` blocks. Prompt-projection architecture (persona templates, provider-specific templates, reasoning-modality projection, semantic prompt synthesis) remains future cognition design work — explicitly recorded as out of M.4 scope and not influenced here.

**Current limitations (recorded, not repaired):**
- `instructions.user_intent` duplicates the query value as a structured field — deliberate under DR-S6-1 (single USER source = `query` key), but the duplication of the *value* across two prompt locations is a future projection-design concern.
- **LC-M4-S6-INGRESS (recorded concern, unchanged):** several cognition ingress paths still construct `ExecutionContext` with the synthetic `user_intent="analysis"` while carrying the real task in `input_payload["query"]`: `cognition/cli/main.py::_build_context` (L59–74), `cognition/simulation/cli.py` (L72–82), `cognition/tools/benchmark.py` (L55–65), `cognition/tools/debug_personas.py` (L72–82), `cognition/ui/cluster_viewer.py` (L84–94), plus hardcoded behaviour triggers keyed on `"analysis"` (`cognition/registry/chord_adapter.py` L50–53, `cognition/simulation/cli.py` L41–44, `cognition/tools/benchmark.py` L25–28, `cognition/tools/debug_personas.py` L26–29; consumed by `cognition/behaviour/engine.py` L65–81). Convergence onto the canonical lineage requires a future ruling; not repairable in M.4.
- The in-process Chorais provider path assembles its prompt Chorais-side (`_to_provider_request` + `_inject_memory_into_prompt`) and does not use the cognition renderer — consistent with M.4 scope (engine-side repair); noted so nobody mistakes the renderer for the sole prompt path in the system.
- Stale skeleton docstrings ("All method bodies must raise NotImplementedError") persist in several implemented files (`cognition/engine/orchestrator.py` L52–55, `cognition/prompt_builder/persona.py` L25–28, `cognition/trace/engine.py` L21–27) — cosmetic M.5 cleanup class.

---

## REPORT 5 — MODE A / MODE B REVIEW

| Dimension | Mode A — Developer Harness | Mode B — Chorais Cognition |
|---|---|---|
| Exists | YES — `cognition/cli/main.py` (209 lines, fully read) | YES — registered `chorais cognition run` (`chorais/cli/main.py` L822–826; snapshot entry present) |
| Functional | YES — resolve → `runtime.execute` → provider client `generate` → truncation detection → report | YES — S7/S8 integration suites drive `main([... cognition run ...])` through the real bridge and assert stdout carries the real envelope |
| Authority | Cognition-owned clean-room harness | Chorais CLI ownership (`chorais/cli/cognition_integration.py`) |
| Intended users | Cognition developers; cognition in isolation | Chorais users; cognition through the ADR-0092 boundary |
| Execution context | Direct cognition context (`_build_context`); own resolution (`cognition/cli/resolve.py`); real provider dispatch (`cognition/provider/dispatcher.py`) | Runtime-backed context; shared core `run_cognition_delegation`; bridge crossing with runtime hub (R5) |
| Dependencies | None on scena/assembly/memory-stores/abyss/workflow orchestration | Memory/governance/registry via Chorais runtime; command = explicit delegation request (DR-S7-1) |
| Lifecycle | Retained (R6/R7/R9) | Retained; consolidation disposition deferred to M.4-close/future (S5-ratified) |

**Was Mode A preserved? YES.** The file is intact and its behaviour unchanged by M.4; it imports only a utility module from Chorais (`chorais.cli.argparse_utils`, guarded by `try/ImportError` fallback — utility reuse, not runtime coupling). Its provider dispatch and resolution remain harness-scoped.

**Does Mode B exercise the real bridge? YES.** Evidence: `test_response_originates_from_the_one_bridge` (S5 integration L111–123 and S8 integration L115–127) captures `execute_delegation` and asserts the response originates from the authoritative facade; `test_main_run_envelopes_hydrate_faithfully` and `test_cli_request_materialises_and_round_trips` (S7 integration) prove envelope fidelity through `main()`; the S7 snapshot amendment registered the command.

**No ownership contamination.** Both modes use the same single cognition runtime (`CognitionEngineRuntime` from `cognition.engine.runtime` — Mode A via `execute`/orchestrator, Mode B via `execute_delegation` → same facade → same orchestrator), which is precisely the R8 outcome: one cognition implementation, distinction by execution context only. No duplicated cognition execution logic exists.

---

## REPORT 6 — AUTHORITY RETIREMENT REVIEW

### 6.1 Retirements verified on the current tree

| Retired surface | Stage | Verification |
|---|---|---|
| `cognition/execution_integration.py` (pseudo-envelope surface) | S5 | Absent from tree (`find_path` no match); discovery-set correction recorded at S5 review |
| `cognition/invocation/` namespace incl. `provider_invoker.py` | S8 | Absent from tree; `tests/cognition/test_provider_invoker.py` also gone |
| Fabricated CLI pipelines (handlers, traces, registry output, replay paths in stale CLI files) | S7 | Replaced by real bridge-backed implementation; module docstring records the disposition |

### 6.2 One-of-each verdicts

| Claim | Verdict | Evidence |
|---|---|---|
| One bridge | **YES** | `execute_delegation` defined once (`cognition/engine/runtime.py` L182). Production callers: exactly two (`persona_executor.py` L731; `cognition_integration.py` L160). Full-project grep (50 hits): every other reference is test-side capture/patching in S3/S4/S5/S7/S8 suites. |
| One contract family | **YES** | `cognition/delegation/contracts.py` is the sole creation (M.4.4 sole-approved-creation); `cognition/crc/__init__.py` and `cognition/replay/__init__.py` are docstring-only (AST-pinned at S1, `test_crc_replay_inits_are_docstring_only`); no second delegation representation (`natos_envelope_v2.py` contains zero delegation members — R1 compliance). |
| One ingress path | **YES** | Both production ingresses funnel through the same materialise → `execute_delegation` → dematerialise chain; no second entry point exists (grep census). |
| One response path | **YES** | Single response-envelope constructor (facade) and single dematerialisation validator (`_dematerialise_delegation_response`); CLI emits the returned envelope without re-wrapping. |
| One replay path | **YES** (production) | D-7 recorded-artefact replay; identity-stable artefact ids. Dormant families (`cognition/replay/` RDBC, `cognition/crc/` CEIT, `cognition/e2e_envelope/` ECE 1.0) are self-contained, test-consumed only — no production imports (import census this session) — and are therefore not competing replay paths, but they ARE duplicate *intent* surfaces awaiting future disposition. |
| One provider authority | **YES** | `chorais/runtime/provider_runtime.py::invoke_provider` (X.9-gated, L239) is the sole production provider-execution authority (F1 collision resolved). `cognition/provider/dispatcher.py` callers: Mode A CLI, simulation CLI, provider tests — harness/simulation only. CEIT adapter skeleton (`cognition/adapter/provider_adapter.py`) is a TODO/simulated placeholder. S8 retired the would-be second authority. |
| One registry path (bridge) | **YES** | `cognition/registry/resolve.py` is the bridge resolution owner (R5 activation; hub passed from both ingress paths). `cognition/cli/resolve.py` serves Mode A only — harness-scoped, pre-existing, not a bridge path; recorded as an observed distinction, not a violation (Mode A is cognition-in-isolation by charter). |
| One cognition runtime | **YES** (production) — with a recorded caveat | The real facade `cognition/engine/runtime.py` is the single production runtime (all modes, simulation surfaces, tools, and UI instantiate the same class). CAVEAT: `cognition/engine/__init__.py` defines a second, stub `CognitionEngineRuntime` (L455+) plus ~20 `NotImplementedError` subsystem stubs (L235–361) — a dormant duplicate *name* (production imports use the explicit `cognition.engine.runtime` submodule, so no shadowing). Classified M.5 (engine stub consolidation, F3). |

### 6.3 Remaining duplicate-intent inventory (all dormant; none touched by M.4)

| Surface | Status | Disposition |
|---|---|---|
| `cognition/engine/__init__.py` stub family incl. duplicate `CognitionEngineRuntime` name | Dormant / Legacy | M.5 — engine stub consolidation (R11) |
| `cognition/e2e_envelope/` ECE 1.0 family (6 modules, own tests) | Dormant — self-contained imports, test-consumed only | Future retirement candidate; any retirement requires the standing evidence principle (connections/callers + purpose, tech-lead decision) |
| `cognition/crc/` + `cognition/replay/` RDBC/CEIT discipline families | Dormant — test-consumed only; S1 packaging made them importable (docstring-only inits) | R2 disposition preserved: discipline may be reused, authority retired; future disposition |
| `cognition/adapter/provider_adapter.py` | Dormant TODO skeleton ("simulate the call", L95–107) | M.5 — adapter hardcoding / fabricated execution class |
| `cognition/normalisation/provider_normaliser.py` | Partially implemented; unreachable dead tail L188–231 incl. unreachable `return {}` | M.5 cleanup |
| `cognition/cli/resolve.py` | Active (Mode A only) | Retain — harness-scoped |

---

## REPORT 7 — ECOS AND FUTURE BRIDGE READINESS (assessment only)

**Transport abstraction — STRONG.** The boundary is keyed on NATOS kind/type pairs over plain dicts; S2 proved the V1 taxonomy extends without schema upheaval; V2 remains a version-detection/verification capability, not a competing representation (R1 confirmed: zero delegation members in V2). New engine families can add boundary types without a new bridge.

**Ownership separation — STRONG.** The facade never imports the host (in-code statement + S1 guard); the contract family is stdlib-only; identity and policy are host-side. This is the property that makes multi-engine futures viable: an engine behind the boundary cannot reach back into host authority.

**Authority isolation — STRONG.** Identity computed by the host and echo-enforced twice; policy consulted, never duplicated; provider authority untouched by the bridge.

**Identity lifecycle — PROVEN, portable.** D-8 (host-assigned counter, wall-clock exclusion, echo discipline) is implemented and test-pinned; the same lifecycle is directly reusable for any future engine family.

**Replay model — PORTABLE.** Recorded-artefact replay with identity-stable ids does not depend on engine internals.

**Versioning strategy — ADEQUATE TODAY, ONE GAP.** Transport versioning rides on NATOS `envelope_version`; the contract family itself has no explicit schema-version field. For a single contract family this is workable; for an ECOS-scale multi-family future, contract-level versioning is the main architectural debt identified by this review. Recorded; no proposal made.

**NATOS alignment — STRONG.** Boundary = NATOS, internals = native (Q-M4-1 Option C) is implemented exactly as ruled; SDK hydration participates (`EnvelopeHydrator`, fidelity tests), keeping the boundary inspectable by SDK consumers.

**Cautions (assessment, not defects):** facade translation is per-engine by design (each engine family brings its own facade entry — acceptable under ADR-0092 but worth tracking as the family count grows); `repo_root`/`runtime_hub` parameterisation currently assumes the host repository layout; the SDK `_get_envelope_kind` prefix mapping (`chorais/sdk/versioning.py` L34–44) is coarsely permissive for non-runtime/output/language/message prefixes — pre-existing, uniform, recorded at S2, becomes relevant only if it ever masks a materialisation defect (no such evidence exists).

**Scaling considerations:** the single-crossing property is enforced socially (rulings) and evidentially (greps/tests) rather than mechanically; if engine families multiply, a static crossing guard (extending the S1 import-direction pattern to ingress counts) would be the natural hardening — noted as a future option only.

---

## REPORT 8 — GAP ANALYSIS

No M.4 defects were found. All findings classify as follows:

**M.5 boundary (cognition-engine internal; R11-confirmed class; each evidenced):**
1. **Absent provider execution** — orchestrator persona execution produces prompt + input echo (`orchestrator.py` L200–204), no LLM call; `raw_output`/comments record this explicitly (`persona_executor.py` L788–791).
2. **Inert consensus / scaffolded arbitration / fixed confidence** — `confidence=0.5` hardcoded (L230), `score=None`; consensus and governance branches are structural scaffolding; cognition-side governance currently evaluates final-output rights only (L378–399).
3. **Adapter hardcoding / fabricated execution** — `cognition/adapter/provider_adapter.py` simulated adapter (TODO-marked, L95–107); hardcoded `user_intent="analysis"` triggers in `chord_adapter`, `simulation`, `tools` surfaces.
4. **Engine stub consolidation (F3)** — `cognition/engine/__init__.py` stub family incl. duplicate `CognitionEngineRuntime` name; stale skeleton docstrings in implemented files.
5. **Dead code** — `provider_normaliser.py` unreachable tail (L188–231).
6. **Governance/tool-use/memory-persistence activation** — `adjudication_outcomes` always empty (D-9 runtime mapping future); `memory_outputs` declarations always empty; governance outcomes minimal.
7. **LC-M4-S6-INGRESS** — synthetic `user_intent="analysis"` across six ingress/tooling surfaces (Report 4); convergence needs a future ruling.
8. **SDK observations (recorded-not-acted, S2)** — permissive `_get_envelope_kind` OUTPUT fallback; `EnvelopeHydrator` ignores `envelope_version`.
9. **Pre-existing M.2-classified issues** — e.g. `CompatibilityStatus` NameError (phase8b9 test surface); direct-run failures unrelated to M.4.

**Cluster-deferred (§16.25.2, binding):** cluster-executable delegation path, cluster-scoped identity/counters, cluster fan-out bridge semantics, `ActorType.CLUSTER` activation. Regression surfaces exercising cluster fan-out remain regression evidence only.

**Deferred items (explicitly out of M.4):**
- x499 — stochastic latent concern; reruns only; never a diagnosis trigger.
- Runner contention x78/x8132 (S8 full-run file-level timeouts) — recorded test-runner configuration item; no M.4 action.
- DR-S7-1 — CLI ingress policy consultation: future governance-ingress design, separately ruled.
- Prompt-projection architecture / persona-semantic projection / cognition-context projection — future cognition design (recorded observation, S6/S7 reviews).
- Dormant duplicate-intent families (e2e_envelope, crc/replay, engine stubs) — future disposition under the standing retirement evidence principle.
- text_renderer production-wiring observation (renderer currently exercised via engine paths and tests; provider harness uses `cognition/provider/render.py`) — informational.

---

## RISKS

| # | Risk | Likelihood | Impact | Mitigation posture |
|---|---|---|---|---|
| R-1 | Future edits accidentally add a second bridge crossing or second policy/identity owner | Low (rulings + capture tests + census documented here) | High | The S1 import-direction guard and one-bridge capture tests pin current reality; this document records the census for re-verification |
| R-2 | M.5 provider-execution wiring changes response content determinism assumptions | High (planned work) | Medium | D-8 claim already correctly scoped to infrastructure; re-affirm identity layer when wiring lands |
| R-3 | Dormant duplicate-intent families get revived as "quick wins", creating second authorities | Low–Medium | High | Standing retirement principle requires tech-lead decision on evidenced for/against; this review supplies the baseline evidence |
| R-4 | `engine/__init__.py` duplicate `CognitionEngineRuntime` name causes accidental stub imports | Low (explicit submodule imports everywhere in production) | Medium | M.5 consolidation; import convention documented here |
| R-5 | Contract family lacks explicit schema version; evolution under NATOS `envelope_version` alone | Medium (over time) | Medium | Recorded as architectural debt (Report 7); no M.4 action |
| R-6 | LC-M4-S6-INGRESS divergence confuses future prompt-projection work | Medium | Medium | Recorded concern with full surface list; requires future ruling before repair |

---

## DEFERRED ITEMS (consolidated)

1. M.5 cognition-engine deficiency set (Report 8 items 1–9) — R11 boundary holds.
2. §16.25.2 cluster deferrals — binding through M.4 closure.
3. x499, x78/x8132 runner observation, M.2-classified pre-existing failures — recorded, non-blocking.
4. DR-S7-1 future governance-ingress design.
5. Prompt-projection / persona-projection future architecture.
6. Dormant family dispositions (e2e_envelope, crc/replay, engine stubs, adapter skeleton, normaliser dead tail).
7. Contract-level schema versioning consideration.
8. Session-log entry for this review — deferred to ratification (no-doc-changes rule).

---

## CONFIDENCE ASSESSMENT

**HIGH** for the central claims — bridge singularity, ownership realisation, path connectivity, authority coherence, identity/replay determinism. These rest on direct file reads of every production surface (all cited with line numbers), an exhaustive project-wide crossing census, absence-verification of all retired surfaces, 32 S1–S8 test suites across unit/golden/dark/integration, the tranche aggregate (`tests/results/HITL-3/Batch-M/testsuite-M4.json`: 17,933 passed / 0 failed / 17 skips at S8), and capture tests that prove the response originates from the one bridge.

**MEDIUM** (with stated method) for dormancy classifications of the duplicate-intent families: based on exhaustive import greps of the tree; dynamic/reflective imports cannot be fully excluded by static search, though none were observed. This uncertainty does not affect any M.4 verdict — the families are dormant either way and their disposition is future work.

**Scope caveat:** the engine's internal scaffolding quality (M.5 class) is assessed only as it bears on bridge correctness; its remediation is explicitly outside this review and outside M.4.

---

## ACCEPTANCE RECOMMENDATION

M.4 promised: one bridge, one contract family, one ingress path, one response path, one replay path, one provider authority, one delegation policy owner, one registry resolution path, one cognition runtime; developer harness retained; Chorais cognition command added; no duplicated cognition execution logic. Every promise is evidenced above as met, with the sole structural caveat (the dormant `engine/__init__.py` stub duplication) pre-existing, non-live, and correctly classified M.5.

All deferred items are governed by standing rulings (R11, §16.25.2, latent-concern registers) and none blocks the architectural objective of ADR-0092 realisation.

**Verdict: M.4 COMPLETE WITH RECORDED DEFERREDS.**

Awaiting tech-lead ratification. Upon ratification: append the session-log record for this review (deferred under the no-documentation-changes rule) and authorise the next tranche.