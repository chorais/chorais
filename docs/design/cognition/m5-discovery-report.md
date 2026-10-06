# M.5 Discovery Report

| Field | Value |
| --- | --- |
| Status | DISCOVERY ARTEFACT — awaiting tech-lead review |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 tranche opening (discovery mode) |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Mode | Discovery and analysis only — no implementation, no code/test/ADR mutation, no retirement, no tranche execution |

> **Path convention.** All paths are repository-relative. Line references were re-verified
> against the working tree on 2026-10-01 unless explicitly marked *prior-verified*.
> Statements the evidence does not support are marked **UNVERIFIED** or **UNCERTAIN**
> and are recorded as uncertainty, never speculated into findings.

---

## 1. Purpose and Directive Scope

This report records the discovery phase of the M.5 tranche opening under the HITL-3 / Batch M
directive. The directive authorises discovery, analysis, scoping, and tranche preparation only.
The deliverable set is: this discovery report, the M.5 DECOR analysis, the M.5 Conflict Register,
the M.5 EBA-P Conformance Assessment, the M.5 Candidate Structure, and a session-log entry.

No mutation of any kind has been performed. The candidate structure recommends only; it
authorises nothing.

---

## 2. Provisional Working Objective — Evidence-Based Assessment

The directive states the provisional M.5 objective:

> Transform Persona specifications into provider-executable cognition requests and return real
> model-mediated responses through the EBA-P bridge.

The objective is *provisional and may be refined by evidence*. The evidence gathered supports
the following assessment:

**The chain mechanics exist end-to-end except for one missing core: provider execution.**

| Chain stage | State | Primary evidence |
| --- | --- | --- |
| Materialise persona | Scaffolded | Delegated resolution exists (`cognition/engine/runtime.py` :214–225, `PersonaModel` only); hydration supports full persona resolution (`chorais/runtime/hydration.py` :645–663) but the sole production caller omits the `persona_effective_ir` kwarg (`chorais/cli/runtime_cli.py` :320) — see §7 and CR-16 |
| Project into cognition request | Exists | `PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py` :31–109); canonical query lineage intact (:61–65) per DR-S6 |
| Render for provider | Exists | `cognition/provider/render.py::render_text_prompt` :7–32 — the live render path, invoked inside provider clients |
| Execute against provider | **Absent** | Zero provider invocations anywhere in the engine/bridge chain — see §5 |
| Interpret and return response | Absent (echo only) | Delegated response echoes the prompt as output (`cognition/engine/runtime.py` :244; `chorais/runtime/persona_executor.py` :780–792) |

Three refinement questions arise directly from the evidence and are packaged for tech-lead
ruling in the candidate structure (not resolved here):

1. **Who executes** — how delegated cognition obtains provider execution under the
   one-authority rule (R2/R3; WS-G #20 already ruled the bridge must consume the existing
   runtime execution environment). Decision package DP-1.
2. **What "real provider" means for M.5 completion** — Chorais package code carries real
   wire-format provider backends but no production HTTP transport (injection-only). DP-5.
3. **Whether personas author provider selection** — the persona grammar currently carries no
   singular provider/model/temperature keywords; routing travels via the delegation contract,
   not persona cognition. CR-09.

---

## 3. The Delegated Execution Path Today — Evidence Walk

The full delegated journey, as it exists after M.4 closure:

| Step | Owner | Surface | Evidence | What happens |
| --- | --- | --- | --- | --- |
| 1. Delegation request build | Chorais (Host) | `chorais/runtime/persona_executor.py` | `_build_delegation_request` :563–661 | Query verbatim; context/memory values per D-4; execution parameters (temperature, max_tokens, requested provider/model); runtime metadata (provider, model, D-8 counter/identity) |
| 2. Bridge crossing | Boundary | `cognition/engine/runtime.py` | `execute_delegation` :182–251 | Loud contract validation (:197–210); D-8 identity echo comment :230–232 |
| 3. Resolution | Engine | `cognition/engine/runtime.py` :214–225 via `cognition/registry/resolve.py` | Only `PersonaModel` resolves; **CLUSTER and ARBITER raise `ValueError`** (:222–225) — see CR-05 |
| 4. Context construction | Engine | `_delegation_execution_context` :253–296 | `user_intent=request.query` (:285); routing_metadata {provider, model} from request (:266–272); GovernanceContext from governance contract (:288–292) |
| 5. Persona execution | Engine | `execute_persona_only` :105–130 → orchestrator | Orchestrator `execute` :84–121; persona stage `_execute_personas` :176+ |
| 6. Output fabrication | Engine | `cognition/engine/orchestrator.py` | `output_payload = {"persona_id", "prompt", …}` :200–204; `confidence=0.5, dissent=False, score=None` :221–237 — **no model is consulted** |
| 7. Response assembly | Engine | `cognition/engine/runtime.py` :238–250 | `outputs=dict(result.output_payload)` (prompt echo); `adjudication_outcomes={}` :247; `memory_outputs=()` :248; D-8 replay metadata echoed :233–237 |
| 8. Envelope return | Boundary | `_delegation_response_envelope` :298+ | NATOS delegation envelope |
| 9. Chorais-side wrap | Chorais (Host) | `_delegation_provider_response` :780–792 | Docstring :784–792 records: *"No provider adapter is invoked on this path — provider execution wiring into the delegated path is recorded M.5 scope (absent provider execution)"* |

The code itself records the M.4/M.5 boundary at `cognition/engine/runtime.py` :241–243:

> "Prompt-level persona output (output_payload verbatim) — the recorded M.5 boundary:
> fabricated execution / absent provider execution are engine deficiencies, not bridge concerns."

**Net statement:** the delegated path today delivers the *request* to cognition and returns a
*prompt echo*. It is a structurally complete, identity-correct, governance-carried transport —
with no cognition execution behind it.

---

## 4. The Ten R11 Defect Classes — Re-verified Map

All ten classes from the M.4 acceptance lineage were re-verified against the current tree:

| # | Defect class | Primary evidence | Status |
| --- | --- | --- | --- |
| 1 | Fabricated execution outputs | `cognition/engine/orchestrator.py` :200–204 (output_payload), :221–237 (constant confidence/dissent/score); `cognition/engine/runtime.py` :105–130 (persona-only path) | Confirmed present |
| 2 | Absent provider execution | No provider call in engine/bridge; the only cognition provider call sites are Mode A CLI (`cognition/cli/main.py` :139–141) and simulation (`cognition/simulation/persona_scoring.py` :42–52); `chorais/runtime/persona_executor.py` :784–792 records the absence | Confirmed present |
| 3 | Inert consensus | `cognition/consensus/engine.py` :88–103 — real weighted aggregation (veto at dissent_ratio > 0.66, :91); wired at `cognition/engine/orchestrator.py` :287–306 but receives constant fabricated inputs | Confirmed present |
| 4 | Inert persona-level arbitration | `cognition/governance/arbiter.py::evaluate_persona_output` :28–51 — carries real rules (:82–96 forbidden fields; :98–128 redaction/rights) but is **never invoked**; only `evaluate_final_output` :53–73 is wired (`cognition/engine/runtime.py` :92, :154) | Confirmed present |
| 5 | Adapter hardcoding | `cognition/registry/chord_adapter.py` — weights `{"base": 1.0}` :49; behaviour triggers `{"default": {"user_intent": "analysis"}}` :50–53; hooks name-collection :54–60; memory_spec :56–62; stdlib-IR variant `_persona_model_payload_from_ir` :120–128 carries **no behaviour_config** | Confirmed present |
| 6 | Hydration field-mapping loss | `chorais/runtime/hydration.py` :645–663 (K.4 optional `persona_effective_ir`), :900–943; sole production caller `chorais/cli/runtime_cli.py` :320 omits the kwarg (CG-AT-2 / MP-6) | Confirmed present |
| 7 | Governance partial (persona-level arbitration unwired) | X.7.3-family surfaces real — `arbiter.py` :82–96, :98–128; X.9 gates real (`chorais/execution/x9_enforcement_contract.py`) but see §7 | Confirmed present |
| 8 | Tool-use absent | No tool surface in the engine chain | Confirmed absent (post-boundary per WS-G #16) |
| 9 | Memory persistence absent | `cognition/memory/manager.py::EphemeralMemoryManager` — in-process scope allocation only (`_allocate_scope` :92+, dict-backed); no persistence write-path; MESC gate family `cognition/memory/memory_runtime_integration.py` :51–234 test-consumed only | Confirmed absent |
| 10 | Engine stub consolidation | `cognition/engine/__init__.py` (~516 lines, *prior-verified*) — contract dataclasses :23–197 coexist with stubs raising `NotImplementedError`: `canonicalize_trace` :235–240, `verify_trace_determinism` :244–248, `ContractLoader` :256–264, `IOConstraintValidator` :267–288, `IntentRiskBinder` :291–293, `DeterministicTraceEngine` :440–447, and a duplicate `CognitionEngineRuntime` :455–513 | Confirmed present |

**Documentation-drift observation (new, minor):** `cognition/governance/arbiter.py` :22–25 and
`cognition/memory/manager.py` docstrings both still declare *"No logic is implemented. All method
bodies must raise NotImplementedError()"* while the bodies carry real or partial logic. The
docstrings are stale. Recorded only; no mutation authorised.

---

## 5. Provider Execution Capability — Two Families, No Connection

Two real provider-client families exist in the tree. Neither is reachable from the delegated
chain.

### 5.1 Cognition family — `cognition/provider/`

Seven LLM client modules (openai, azure, claude, gemini, ollama, vllm, local) plus
`base.py`, a dispatcher (selected via the `COGNITION_LLM_PROVIDER` environment), `render.py`,
`truncation.py`, and the error-* modules. These are real stdlib-HTTP clients.

**Consumers:** Mode A CLI only (`cognition/cli/main.py` :139–141 — `_build_client` :52–56 via
dispatcher; truncation detection :147–150) and the simulation scorer
(`cognition/simulation/persona_scoring.py` :42–52). The engine and the bridge never import them.

### 5.2 Chorais family — `chorais/providers/`

Real wire-format backends: `openai_llm.py`, `ollama_llm.py`, `vllm_llm.py`, `lmstudio_llm.py`,
plus `openai_embeddings.py` and `ollama_embeddings.py`; adapter/registry/certification/
governance/provenance/version-negotiation machinery; mocks (`mock_provider.py`).

**Transport is injection-only.** Default backend construction raises `TypedProviderError`;
`transport=` appears only in tests (*prior-verified*). The authoritative invocation path is
`chorais/runtime/provider_runtime.py::invoke_provider` :239–340 → X.9 gate with
`call_site="provider"` (:248–265) → `chorais/execution/provider/execution_runtime.py::
ProviderExecutionRuntime.invoke_request` :84+ (retry/fallback; deterministic `select_provider`
:102–134, raising `ProviderSelectionRuntimeError` when no candidate exists).

### 5.3 The missing connection

The delegated seam reaches neither family. The already-recorded WS-G #20 ruling constrains the
repair: *provider authority stays with `chorais/runtime/provider_runtime.py::invoke_provider`;
the bridge must consume the existing runtime execution environment rather than create a
parallel one.* The architectural shape of that consumption — engine calls into the host
execution environment, versus engine returns a composed request that the host executes — is
**not** yet ruled and is packaged as DP-1.

---

## 6. Prompt Chain State

- `PersonaPromptBuilder.build` (`cognition/prompt_builder/persona.py` :31–109) produces the
  builder dict — `{prompt_type, query, system, instructions, input_payload, weights,
  behaviour_state, memory_snapshot, persona, context, cognition}` — with the canonical S6
  query lineage (`context.user_intent → prompt["query"]`, :61–65) intact.
- **The live render path is `cognition/provider/render.py::render_text_prompt` :7–32**,
  invoked inside the provider clients. It serialises the persona, `behaviour_state`, and
  `context` blocks into the rendered prompt (:11–17). Which rendered section receives the
  persona serialisation is **UNVERIFIED** in this pass (the module was sampled, not fully read).
- `cognition/renderer/text_renderer.py` and `json_renderer.py` are **orphaned** (zero
  production consumers after S8) and mismatch the builder's persona keys
  (they expect `id/revision/style/constraints/weights`; the builder emits
  `persona_id/version/cognition/config`). Disposition is a retirement-shaped decision for the
  tech lead under the standing retirement-evidence principle — recorded as CR-12, not acted on.

**Boundary note (per the M.4 closure rulings):** prompt-projection architecture
(Persona → CognitionContext → PromptProjection), persona templates, persona filter files,
provider-specific prompt templates, and semantic prompt synthesis remain future cognition
design work — explicitly outside M.5. The chain above is the *current* projection mechanism;
M.5 exercises it, it does not redesign it.

---

## 7. Governance State — the Ungoverned-Default Finding

The most consequential governance finding of this discovery pass:

- **No production writer of `context.metadata["governanceMetadata"]` exists.**
  `ExecutionContextBuilder.from_ir` constructs contexts with `metadata={}`
  (`chorais/runtime/context.py` :639). Registry-level `governanceMetadata` lands in
  `entry.metadata_extensions`, not context metadata (*prior-verified*).
- The X.9 metadata builders read exactly that key: `chorais/runtime/persona_executor.py`
  :865–886 and `chorais/runtime/provider_runtime.py::_build_x9_provider_metadata` :33–62
  (`context.metadata.get("governanceMetadata")`).
- When the contract is absent, the X.9 gate treats the call site as **UNGOVERNED** and returns
  `allowed=True` — `chorais/execution/x9_enforcement_contract.py` :49–54, reason
  *"governance_schema_version enforcement not required for ungoverned metadata"*.

**Why this is latent today but live for M.5:** the delegated path invokes no provider, so no
X.9 provider call site fires. The moment M.5 wires provider execution into the delegated path,
the X.9 gate becomes load-bearing — and today it would pass everything as ungoverned. This is
recorded as CR-08. Note that `PersonaRuntimeContextBuilder` does resolve governance metadata
for its own persona runtime context (`chorais/runtime/context.py` :932–1012), but whether that
resolution ever reaches `ExecutionContext.metadata` for X.9 call sites is **UNVERIFIED** —
the two carriage paths appear distinct.

The delegation contract itself carries governance correctly:
`DelegationRequest.governance_metadata` → engine `GovernanceContext`
(`cognition/engine/runtime.py` :260–292). What is missing is the Chorais-side annotation of the
execution context that X.9 consumes (WS-G #15, D-5 post-boundary work).

---

## 8. Persona Grammar State

- The persona `cognition` field is an **enumerated list** in the grammar — 27 fields,
  `spec/chord.ebnf` :149–175 (*prior-verified*).
- There are **no singular `provider` / `model` / `temperature` lexer keywords**; only the
  plural `providers` exists (*prior-verified*). `minor_validator` tolerates a singular
  `provider` as `StringIR` for MINOR personas (:164, :175–182) and rejects
  tool/tools/pipe/pipes. Full-profile treatment of a singular `provider` key is **UNVERIFIED**.
- `ProviderIR` and `ProvenanceIR` classes **do not exist** in the IR family.
- `cognition/registry/chord_adapter.py` passes `provider` / `model` / `temperature` keys
  verbatim into `PersonaModel.cognition` (:41–62 region) — so such keys *can* arrive in the
  engine contract today. Where they are consumed downstream is **UNCERTAIN**: no consumer was
  found in this pass; routing currently derives from the `DelegationRequest`
  (`cognition/engine/runtime.py` :266–272) and Chorais execution parameters
  (`chorais/runtime/persona_executor.py` :563–661), not from persona cognition.

Implication: provider routing is presently a **contract-level concern, not a persona-grammar
concern**. Whether it should become persona-authored is recorded as CR-09 and requires a
grammar-policy ruling before any grammar work could be authorised.

---

## 9. The In-Process Path as Contrast

Chorais' own in-process persona execution is a working end-to-end reference (with mock/echo
backends):

- `PersonaExecutor.execute` :111–182; `_invoke_provider` :340–459 orders the gates:
  X.9 → delegation attempt (S3 seam) → boundary validation → X.7.3 shadow gate → adapter
  lookup :411 → `invoke_provider_backend` :427–432 (paths mutually exclusive).
- The provider receives a **prompt-with-memory-prefix** only (`_to_provider_request`
  :811–862; memory injection "[Memory]…[Input]…" :888–909). The persona specification is not
  sent verbatim (*prior-verified*).
- Delegated requests carry D-4 values-in-context (:563–661) and verify echo identity plus
  replay drift (:738–778).

This is the environment the WS-G #20 ruling says the bridge must consume. It is also the
natural source of evidence for DP-1's design.

---

## 10. Dependency Gates Carried into M.5 (WS-G)

| Gate | Subject | Depends on | M.5 relevance |
| --- | --- | --- | --- |
| #7 | Fabricated-execution repair | #8 (provider execution) first | Core M.5 outcome |
| #8 | Provider execution | #20 ruling (answered: existing authority) | Core M.5 outcome; DP-1/DP-5 |
| #9 | Consensus activation | #7 | Real outputs before aggregation means anything |
| #10 | Arbitration activation | #7, #8, D-9 | Persona-level arbiter + escalation mapping; CR-05 tension |
| #11 | Adapter hardcoding | M-S9 family | Materialisation fidelity |
| #12 | Hydration field-mapping | — | CR-16; must precede or accompany materialisation |
| #14 | Memory write-path | D-4-compatible design first | DP-3 |
| #15 | Governance annotation | D-5 post-boundary | CR-08; becomes live with provider wiring |
| #16 | Tool-use | Post-boundary | Not M.5 |
| #17 | Stub consolidation | Individual rulings per stub | Candidate late stage; standing retirement standard |
| #18 | TAB indentation fold-in | — | Hygiene stage |
| #21 | QNC | Optional | Not required |
| #22 | Batch O | Separate tranche | Not M.5 |

---

## 11. Latent Concerns Carried into M.5

| Concern | Disposition |
| --- | --- |
| x499 (S1-era observation) | Unchanged — latent, non-blocking, monitored only |
| LC-M4-S6-INGRESS (canonical `user_intent` convergence; several ingress paths construct `user_intent="analysis"` while carrying the task elsewhere — e.g. `cognition/cli/main.py` :65) | Open; a future ruling is required before any ingress repair; DP-4 |
| x78 / x8132 | Unchanged |
| DR-S7-1 (Mode B CLI has no DelegationProfile consultation; command = explicit request) | Open; future governance-ingress design; CR-15 |
| CompatibilityStatus NameError; SDK fallback; hydrator `envelope_version` observations | Unchanged, recorded |
| Orphaned renderers (`cognition/renderer/text_renderer.py`, `json_renderer.py`) | CR-12 — retirement decision reserved to tech lead with caller/connection evidence |
| Stale `NotImplementedError` docstrings (`arbiter.py` :22–25, `manager.py`) | New minor observation — documentation drift only |
| Cluster implications | All deferred under §16.25.2; recorded, never implemented |

---

## 12. Directive Status-Block Discrepancy (CR-01)

The opening directive's STATUS block records:

> ADR-0093 (EBA-P) — PENDING RATIFICATION REVIEW
> Registry Amendment — COMPLETE, PENDING RATIFICATION REVIEW

The session log §17.7 records the tech lead's explicit ruling of 2026-10-01 — *"This
constitutes full ADR-0093 ratification"* — with the ADR-0093 status fields flipped to
**Ratified** and the amendment review updated accordingly. One of the two statements is stale.

**Handling under discovery mode:** no ADR was touched. The discrepancy is recorded as CR-01 in
the conflict register, escalated in the session log, and raised to the tech lead for a
one-word confirmation. All ADR-0093-lens analysis in the companion documents proceeds on the
§17.7 basis (ADR-0093 Ratified) until explicitly superseded. The discrepancy is classified as
an evidence/documentation defect, not an architectural one — it changes no ownership model,
no boundary, and no M.5 analysis outcome.

---

## 13. Uncertainties (Explicit Register)

1. Full-profile (non-MINOR) treatment of a singular `provider` key in the persona grammar —
   **UNVERIFIED**.
2. Downstream consumers of `provider` / `model` / `temperature` keys arriving inside
   `PersonaModel.cognition` — **UNCERTAIN** (none found; routing currently contract-owned).
3. Which rendered section of `render_text_prompt` output receives the persona serialisation —
   **UNVERIFIED** (module sampled, not fully read).
4. Whether `PersonaRuntimeContextBuilder`'s resolved governance metadata ever reaches
   `ExecutionContext.metadata` at X.9 call sites — **UNVERIFIED**; the two carriage paths
   appear distinct.
5. Whether the Chorais real wire-format backends have ever been exercised against live
   providers — **UNVERIFIED**; package evidence shows injection-only transport.
6. Quality characteristics of consensus aggregation under real (non-constant) inputs —
   **UNASSESSED** (the engine exists; its behavioural quality is out of discovery scope).

---

## 14. Disposition

Discovery is complete. The evidence base is sufficient to support the DECOR analysis, the
conflict register, the EBA-P conformance assessment, and a candidate structure — all delivered
as companion documents. Nothing is authorised; the tranche remains sealed pending tech-lead
review of:

- the provisional objective's three refinement questions (DP-1, DP-5, CR-09),
- the conflict register (17 recorded conflicts, no resolutions),
- the candidate stage sequence, and
- the CR-01 ratification-status confirmation.
