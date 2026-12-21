# PB2-AUTHORED-TOOL-STAGE-EXECUTION-CONTRACT-ASSESSMENT-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-AUTHORED-TOOL-STAGE-EXECUTION-CONTRACT-ASSESSMENT-01 (recorded verbatim in this directory)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Execution model:** FM-M7 Fugue-Fast
**Date:** 2026-12-21
**Classification:** Evidence-only contract assessment. **No source file was modified by this assessment.** No behavioural implementation is authorised or performed.
**Baseline:** HEAD `d06cb88e`, tree clean apart from untracked governance/evidence records. XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED re-verified; 14 attributed WS-7 discrepancies unchanged; zero new drift.

---

## 1. Executive Summary

The accepted MVP-PROD audit reported PB-2 as "authored tool-stage invocations are refused" through the production CLI. This assessment **sharpeners that finding into a precise, smaller truth**:

1. **Authored tool execution IS delivered and production-reachable today** — through the **anchored authoring form** `stage Name: tool { tool <target>(args) … }`. These stages materialise with `stage_type="tool"`, route to `_execute_tool_stage` (E-S / DefaultStageExecutor), and execute fully through the production CLI's wired `DefaultToolInvoker` (governance preflight → provider binding → invocation → postflight sanitisation → replay-metadata carriage).
2. **The refusing form is the composite body form** — `stage Name { tool <target>(args) goto Next }` without a `: tool` anchor — which the IR builder types as `stage_type="custom"`. `_execute_custom_stage` refuses with `runtime.stage.invocations_unexecuted`. This refusal is **mandated loudness** (WS-1 EBC-1A/1F; pinned by 6 golden fixtures per WS1-I13 and by docs-gallery and unit expectations).
3. **Every user-facing example teaches the refusing form.** All 10 ensemble examples and all 3 onboarding examples use the composite body form. None of the tools they name (`bootstrap`, `provider_select`, `persona_select`, `provider_invoke`, `check`, `audit`, `transform`) exists in the production tool registry (the `ProviderBackedWorkspaceAdapter` registry supplies 16 tools under `provider.default`: `llm_generate`, `llm_chat`, `embed`, `retrieve`, `hybrid_search`, `rerank`, `chunk`, `vector_store_query`, `vector_store_upsert`, `http_fetch`, `image_generate`, `audio_transcribe`, `calendar_create_event`, `slack_post_message`, `github_issue_create`).

**Verdict: ARCHITECTURAL ADJUDICATION REQUIRED.** No implementation seam exists that both (a) preserves the WS-1 mandated loudness for composite stages and (b) avoids modification of XM8-locked certified surfaces. The adjudication is narrow (§8): the Authority chooses between **S1** (typing promotion of exclusively-tool composite stages — requires XM8 re-freeze AND WS-1 golden-pin rewrite) and **S2** (no behavioural change; anchored syntax ratified as the delivered MVP tool-execution surface; onboarding/docs examples corrected as a bounded docs/fixture commission). **S2 is recommended as the smallest corrective work**; it preserves every fail-closed behaviour and requires zero source-surface modification.

PB-2 implementation (whichever candidate) is **independent of W7-M5** — disjoint certified surfaces (§9). W7-M5 entry-readiness matrix M5-R01..R09 included; recommendation **RELEASE WITH CONDITIONS** (§9.3).

---

## 2. PB2-C01..C12 Contract Assessment Matrix

**12/12 evidenced.** Per commission §2, a gate may PASS by establishing a genuine contract limitation; a PASS does not imply implementation acceptance.

| Gate | Verdict | Determination (evidence-anchored) |
|------|---------|-------------------------------|
| PB2-C01 | **PASS** | Two accepted authored tool syntaxes verified **empirically** (probes run against live parser/builder, HEAD `d06cb88e`). (a) **Anchored form** `stage Probe: tool { tool bootstrap(mode:"safe") goto Done }` → parses, lowers to `stage_type="tool"` with the tool row in `invocations` and `goto` in `transitions`. (b) **Composite form** `stage Start { tool bootstrap(mode:"safe") goto Done }` → lowers to `stage_type="custom"` with the tool row in `config["invocations"]` and the goto in `config["transitions"]`. Real fixtures: `ensemble/onboarding/examples/example1_basic/input.chord` (`stage Start { tool bootstrap(mode:"safe") goto Done }`), `example2_provider_persona/input.chord`, `ensemble/examples/lsp/lsp_editor_workflow/source.chord` (`stage Review { tool check(mode:"strict") }` — even a **lone** tool row lowers to custom), `ensemble/examples/cli/cli_pipeline_walkthrough/source.chord`, `ensemble/examples/language/basic_syntax/source.chord`, `ensemble/examples/language/governance_transitions/source.chord`, `ensemble/examples/personas/persona_compatibility_workflow/source.chord`, `ensemble/examples/providers/provider_selection_workflow/source.chord`, `ensemble/examples/scena_library/template_two_stage/source.chord`, `ensemble/onboarding/examples/example3_scena_library/input.chord`. **Limitation (F13-relevant):** the named tool targets in these examples match no registered production tool. |
| PB2-C02 | **PASS** | Parser accepts both forms (the probe's only parse failure was an invalid guessed anchor `stage X: tool foo(...)` — the accepted anchor is a **type block** `stage X: tool { … }`). `chord/ir/builder.py` `_build_scena_stages` sets `stage_type` **only** from an explicit anchor and **never infers** it from invocation kinds; `_build_stage_invocations` resolves kind by explicit invocation prefix → block-level `as tool` type → stage anchor default, with kinds closed to `{tool, persona, cluster, memory, custom}` and CapitalCase DSL names mapped to provider canonical IDs (J.3/4B.3, `_is_capitalcase_dsl_name` / `_dsl_name_to_provider_id`); invocation rows carry `kind, target, dsl_name, arguments (typed ScalarIR), source_order`. Empirical probe: composite → `type='custom'`, invocations=(tool row), transitions=(goto row); anchored → `stage_type='tool'`. |
| PB2-C03 | **PASS** | `chord/bootstrap/run_chord.py` `run_chord_source` L835–843 wires `DefaultStageExecutor(tool_invoker=DefaultToolInvoker(provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace_adapter), governance_enforcer=DefaultToolGovernanceEnforcer()), …)` — the existing ToolInvoker, one subsystem, no second executor. Workspace adapter on the production CLI path is `ProviderBackedWorkspaceAdapter` (or the Ollama plugin bridge when declared, fail-closed on missing endpoint). `_execute_tool_stage` (stage_executor.py L3052–3260) executes tool-anchored stages: `tool_ids` gate (`runtime.stage.tool_ids_missing`), `sequential_only` default True (`runtime.stage.parallel_tools_unsupported` otherwise), per-row dispatch, `on_error` handling (`continue` / `route_to_error_stage` → `handled_error` with W7-M3 `error_classified` evidence, else `error`), outputs keyed by tool_id. |
| PB2-C04 | **PASS with limitation** | Tool invocation identity is `(tool_id, provider_id)` — `ToolInvocationRequest` (runtime_classes.py L652–662) carries `tool_id, provider_id, arguments, stage_id, invocation_index, call_kind, persona_id, policies, redaction_metadata`. **No version field exists** at IR, request, or invoker level. Provider-level version evidence exists (registry entry `provider_version`, provider-backed replay envelope), but tool-level versioned identity is not carried by any accepted contract. Recorded as a genuine contract limitation: the future implementation commission inherits the unversioned identity contract; no frozen contract requires tool versioning, so this is not a contract conflict. |
| PB2-C05 | **PASS** | EBC-1B authored-first arguments: each kind-"tool" invocation contributes target + typed authored arguments + authored provider (stage_executor.py L3144–3160). WS3-A resolution: `_ws3a_resolve_authored_container` resolves authored markers through the canonical WS-3 contract **before** dispatch; a refusal fails the row before the dependent tool executes (L3191–3215). Binding merge precedence (recorded): `{**authored_resolved, **resolved_bindings}` — the binding layer is the interpolation/override vehicle. Unresolved `${stages.…}` markers fail loudly (no silent serialisation). |
| PB2-C06 | **PASS** | Governance admission boundary verified end-to-end in `DefaultToolInvoker.invoke` (tool_invoker.py L112–356): schema validation → `resolve_capabilities` (`runtime.tool.unknown_provider`) → **preflight** `governance_enforcer.validate_request` with stage+tool policies (decision fail-closed, typed error) → `bind_target` → invocation → output validation → **postflight** `sanitize_response` (fail-closed). Policies sourced from `plan.stage_policies` / `plan.tool_policies` (`StagePolicy` / `ToolPolicy`) via `_request_policies` (stage_executor.py L10978–10995). Policy-coded refusals (`runtime.policy.*`) are recorded as W7-M1 governance evidence at `dispatch_validation` with `execution_disposition="not_dispatched"` (stage_executor.py `_invoke_tool` L9588–9602). Refusal = zero tool execution (the preflight fires before any provider call). Provider/tool distinction preserved: provider capability resolution and binding are separate governed steps from tool dispatch. |
| PB2-C07 | **PASS** | Deterministic sequential execution only: `sequential_only` default True; parallel tool execution refuses `runtime.stage.parallel_tools_unsupported` (L3124–3135). Row order = authored `config["invocations"]` order (builder emits deterministic `source_order`); D2-L4 conditional pre-pass rows are appended **after** direct rows, preserving sequential ordering (F-C32) with the pop-with-marker contract preventing unselected-branch synthesis (F-C02/F-C23/F-C24). Side-effect bounding: execution occurs only through the workspace-adapter protocol under governance preflight; `__tool_call_count__` counter provides invocation indexing; WS-7 M1/M3 evidence recorded per governed dispatch. Ordinary tool execution vs privileged/destructive/externally consequential actions: today's registered tools are bounded workspace/provider-backed capabilities; the contract makes no privileged-execution grant, and the implementation commission must keep it so (F15). |
| PB2-C08 | **PASS** | Typed result materialisation: `outputs[tool_id] = dict(tool_result.payload)` (L3245); payload carries the canonicalised provider output plus invocation metadata injected by `_inject_metadata` and replay metadata via `_ensure_replay_metadata` (ToolInvoker L313–319); provider-backed executor emits the replay envelope (`tool_name, provider_name, provider_version, tool_input, tool_output, tool_error` + `replay_sealing_contract`). Stage success returns `StageResult(status="success", outputs=outputs, tool_results=tool_results, events=events)`. |
| PB2-C09 | **PASS** | Downstream WS-3 binding: `execute` writes `state.accumulated_outputs[stage_id] = canonical_payload(result.outputs)` (stage_executor.py L810–811), so a tool stage's tool_id-keyed outputs are addressable. Resolution goes through the single canonical WS-3 marker contract: `_ws3b_resolve_stage_outputs` (L10384–10403) maps authored stage identity to the plan id `stage_X` with recorded binding provenance (exact key match authoritative; unmappable identity fails loudly — no silent fallback), and `_ws3a_resolve_reference` walks `stages.<id>.outputs…`-rooted paths. No second resolver required for tool-stage downstream consumption. |
| PB2-C10 | **PASS with limitations** | Journal: **persona stages journal accepted outputs** via `_emr_journal_accepted_output` (two call sites, `_execute_persona_stage` only). **Tool stages do not journal accepted outputs** and do not write `provider_metadata` into their accumulated-output record (`provider_metadata` is persona-only, L1303–1307/L1366–1371). Consequence for the MVP-R1 envelope: `provider_resolution_hash` in `_envelope_replay_metadata` (cli/main.py L212–222) binds only persona-stage `provider_metadata`; a tool-only scena would produce a provider_resolution_hash over an empty map. Tool-level replay identity machinery **already exists** (`enforce_tool_replay_metadata` flag; `_ensure_replay_metadata` / `_validate_replay_metadata` strict mode; `runtime.tool.replay_metadata_missing`), and the MVP-R1 ratified `_ReplayIdentityBackend` pattern (invoke-raises, identity-only) provides the zero-tool-reinvocation replay shape. **Limitations recorded for the implementation commission:** (i) tool-stage accepted-output journalling absent; (ii) tool-stage provider evidence absent from the envelope's `provider_resolution_hash`; (iii) recorded replay of tool stages is feasible additively (identity-only stubs + existing tool replay metadata) but is NOT yet commissioned — PB2-F11/F12 define its acceptance. |
| PB2-C11 | **PASS** | Certified surfaces, XM8 impact and rollback: see §5. Every viable behavioural seam touches an XM8-locked member and/or the WS-1 golden loudness pins. XM8 manifest digests re-verified against live files at assessment time; the three current mismatches (`stage_executor.py`, `tool_invoker.py`, `runtime_classes.py`) are exactly the pre-attributed WS-7 drift set (6 M1 + 4 M2 + 4 M3) — **zero new drift**. Rollback design in §7. Pause #6 assessed: the assessment performs no provider-facing change; any S1 implementation touches dispatch routing, not provider transport — a pre-edit Pause #6 review remains mandatory in the implementation commission, no exception requested here. |
| PB2-C12 | **PASS** | Production CLI acceptance and negative-path fixtures prepared as PB2-F01..F16 (§6) — future executable acceptance requirements, none executed as passing. F13 disposition pre-established: onboarding examples as-is cannot pass even after any seam promotion (named tools unregistered); they require either the S2 example correction or an explicit justified limitation. |

---

## 3. PB2-D01: Authored Tool Contract Inventory

**Accepted authored syntax (empirical, live parser/builder):**

| Form | Example (real fixture) | IR outcome | Runtime outcome |
|------|------------------------|-----------|-----------------|
| Anchored type-block | `stage Probe: tool { tool bootstrap(mode:"safe") goto Done }` | `stage_type="tool"`, invocations=(tool rows), transitions=(goto rows) | **Executes** via `_execute_tool_stage` → `DefaultToolInvoker` |
| Composite body (unanchored) | `stage Start { tool bootstrap(mode:"safe") goto Done }` | `stage_type="custom"`, tool row in `config["invocations"]` | **Refuses** `runtime.stage.invocations_unexecuted` (EBC-1A/1F, WS-1-mandated loudness) |
| Lone tool row, unanchored | `stage Review { tool check(mode:"strict") }` | `stage_type="custom"` with one invocation row | **Refuses** — anchoring, not row count, is decisive |
| Explicit mixed-kind anchor | `stage Generate: tool { tool LlmGenerate(provider_id:"provider.default", prompt:"hello tool anchor") … }` (unit fixture, `test_ws1_semantic_fidelity_x1a.py` / `test_ws1_runtime_fidelity_x1b.py`) | `stage_type="tool"` | Executes |

**Production tool registry (CLI path, `ProviderBackedWorkspaceAdapter`):** 16 tools under `provider.default` — `llm_generate`, `llm_chat`, `embed`, `retrieve`, `hybrid_search`, `rerank`, `chunk`, `vector_store_query`, `vector_store_upsert`, `http_fetch`, `image_generate`, `audio_transcribe`, `calendar_create_event`, `slack_post_message`, `github_issue_create`. Each spec carries capability, required/optional argument sets; executor emits canonical replay envelope with provider identity and version.

**Not registered anywhere on the CLI path:** `bootstrap`, `provider_select`, `persona_select`, `provider_invoke`, `check`, `audit`, `transform` (as a tool; `transform` exists only as a pipe name).

**Accepted refusal semantics (must be preserved under any candidate):**

- `runtime.stage.invocations_unexecuted` — custom stage with non-empty invocations (EBC-1A/1F; pinned loudness).
- `runtime.stage.parallel_tools_unsupported` — tool stage with `sequential_only` false.
- `runtime.stage.tool_ids_missing` — tool stage without tool ids.
- Non-tool invocation rows inside tool-anchored stages refuse loudly (strict over ALL conditional branches).
- Aggregate-body tool invocation rows refuse (ratified Alternative 2 exclusion, WS3-B B-4, NB-09) — **out of PB-2 scope; remains binding**.

---

## 4. PB2-D02 (IR and Runtime Compatibility) · PB2-D03 (Governance and Side-Effect Contract) · PB2-D04 (Materialisation and WS-3 Binding) · PB2-D05 (Journal and Replay Contract)

These four deliverables are carried by the corresponding matrix rows (C02; C06+C07; C08+C09; C10). Consolidated contract statement:

**Compatibility.** The parser/IR contract already represents everything an anchored tool stage needs: typed arguments, provider-ID mapping, deterministic source order, transitions separate from invocations. No IR-schema change is required by *any* candidate. The only IR-level variable is `stage_type` inference, which the builder deliberately never performs (XM8-locked logic).

**Governance.** Admission is composed of authoring-time policy carriage (`StagePolicy`/`ToolPolicy` from the plan) and dispatch-time enforcement (schema → capabilities → preflight → binding → postflight). Every refusal is typed, fail-closed, and evidence-recorded (W7-M1 governance evidence; W7-M3 error attribution). No candidate may weaken any of these; S2 weakens none; S1 routes additional stages through the *existing* chain without altering it.

**Materialisation/binding.** Tool results are typed canonical payloads keyed by tool_id under the stage's accumulated-outputs record, consumable downstream through the single canonical WS-3 resolver with recorded identity mapping.

**Journal/replay.** Persona accepted-output journalling exists; tool-stage journalling and tool-stage provider evidence in the CLI replay envelope do not. Recorded replay of tool stages has a viable additive path (existing tool replay metadata + ratified identity-only replay stubs) but is a separate bounded obligation (PB2-F11/F12), not part of the seam decision.

---

## 5. PB2-D06: Certified-Surface and Preservation Schedule

Current SHA-256 captured at assessment time (HEAD `d06cb88e`); XM8 membership per `tests/fixtures/mvp/lockdown_manifest.json` (`status=locked`, `version=X.M.8`):

| Surface | Current SHA-256 | XM8 member | Manifest digest | Match | M7 pin |
|---|---|---|---|---|---|
| `chord/bootstrap/chord_to_scena.py` | `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23` | YES | `76ec5e1b…373e23` | MATCH | — |
| `chord/ir/builder.py` | `64f965e074d4cfacdc4ea3770084b3904da0835a85141bb2abc198939eace7e9` | YES | `64f965e0…9ace7e9` | MATCH | — (rebaselined `consolidated_ws3_refreeze`) |
| `chord/bootstrap/run_chord.py` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | YES | `1280925b…7446555` | MATCH | — |
| `chorais/runtime/stage_executor.py` | `aaed255bf089ef44fcbd08a2a142386f0649afbe6c062a9119f20dfb45ada828` | YES | `a283bce4…4fb57d65` | MISMATCH — pre-attributed WS-7 drift | — (rebaselined `ws6d_xm8_consolidated_refreeze_01`) |
| `chorais/runtime/tool_invoker.py` | `0c830a1598bc120d7fc2d65a4b21c41297687aba3cf2a15a6206429cb7db2442` | YES | `4658f776…3ab22fd7` | MISMATCH — pre-attributed M3 drift | — |
| `chorais/runtime/runtime_classes.py` | `4b1be93bacc2b8a1146eb72af3f8ad7143e082b101d12e96bbf4e14ea24b8d0b` | YES | `a18713de…` | MISMATCH — pre-attributed drift | — |
| `chorais/cli/main.py` | `e3ee67e1c5c63daad6d4f36eab6eb795c54dfe2594a4ce3eac68e1d61c543839` | no | — | — | — |
| `chorais/cli/runtime_cli.py` | `4acd30c9b609e7d3f3b711d3b903fa92d716b343e7c964b9a810edc899d8b3b5` | no | — | — | — |
| `chorais/runtime/hydration.py` | `a1bd425d2bf787a7151efdd15e66089751b41f6f631c92daba6cc24d5d1744cf` | no | — | — | — |

**Implications per candidate:**

- **S1 (typing promotion).** Touches `chord/ir/builder.py` (XM8-locked, currently matching) and/or `chorais/runtime/stage_executor.py` (XM8-locked, already drift-attributed). Requires: XM8 re-freeze (separately authorised — NOT authorised here), new-drift interim ledgering, and a recorded-expectation rewrite of the WS-1 EBC-1A loudness pins (6 golden fixtures per WS1-I13 plus docs-gallery/unit pins) — separately authorised.
- **S2 (no behavioural change).** Zero source-surface modification. The only touched artefacts are ensemble onboarding/docs example sources and any docs-gallery expectations that render them — a bounded docs/fixture commission with its own recorded-expectation reconciliation, **no XM8 impact, no golden runtime-pin rewrite, no Pause #6 exposure**.
- **Either candidate must preserve:** the four refusal codes above, aggregate-body exclusion, ToolInvoker as the sole subsystem, governance chain unmodified.

**Historical anchors:** WS-1 freeze digest ledger I-7 ("a single tool statement materialises as a dispatchable tool stage") and `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` (six golden fixtures mandate composite loudness) — the loudness is an *accepted recorded expectation*, not an accident.

---

## 6. PB2-D08: PB2-F01..F16 Fixture Specification (future executable acceptance requirements)

All fixtures are end-user production-CLI fixtures (fresh process, real CLI entry point), each recording: exact CLI command, authored input, exit status, result digest, provider/model/tool identity, governance disposition, call counts, expected vs actual, test function, evidence classification. Under S1, fixtures run against promoted composite stages; under S2, fixtures F01–F06/F11–F16 use **anchored** syntax (the ratified delivered form).

| Fixture | Scenario | Required outcome |
|---|---|---|
| PB2-F01 | Valid authored tool invocation (`stage T: tool { tool llm_generate(provider_id:"provider.default", prompt:"hello") }` under S2; composite form under S1) | Executes through production CLI; typed result observable |
| PB2-F02 | Tool with fully resolved arguments | Correct typed arguments reach the invoker |
| PB2-F03 | WS-3 reference in tool argument (`${stages.<id>.outputs…}`) | Correct binding; unresolved marker fails the row pre-dispatch |
| PB2-F04 | Typed tool result | Correct materialisation (payload + invocation + replay metadata) |
| PB2-F05 | Tool output consumed downstream | Correct WS-3 stage-outputs binding (identity-mapped, provenance-recorded) |
| PB2-F06 | Multiple declared invocations | Deterministic sequential ordering (authored order) |
| PB2-F07 | Governance-refused tool (policy-coded) | Zero tool calls; W7-M1 `refused` evidence with `not_dispatched` |
| PB2-F08 | Unknown tool (e.g. `tool nonexistent_tool()`) | Explicit typed failure (`runtime.tool.unknown_tool`-class) |
| PB2-F09 | Invalid arguments (missing required) | Explicit schema-validation failure preflight |
| PB2-F10 | Tool execution failure | Canonical error with origin attribution (W7-M3 carriage) |
| PB2-F11 | Journalled tool invocation | Stable invocation identity and digest (requires the C10 journal gap to be addressed by the implementation commission or explicitly limited) |
| PB2-F12 | Recorded replay of a tool-stage execution | Zero tool reinvocation (identity-only stub pattern); envelope compatibility per MVP-R1 ratified contract |
| PB2-F13 | Existing onboarding example | **Accepted execution OR explicit justified limitation.** Pre-established limitation: examples name unregistered tools; under S2 they are corrected to anchored, registered-tool form; under S1 they would still fail at unknown-tool resolution. |
| PB2-F14 | Legacy provider execution | No regression to accepted WS-5/WS-6/MVP-R1 behaviour |
| PB2-F15 | Restricted/destructive tool attempt | No unauthorised side effects; governance refusal or explicit unavailability |
| PB2-F16 | End-user CLI integration | Observable accepted result through the CLI surface (production-surface conformance, FM-M9 evidence class E1) |

Negative-path classifications required per fixture; no generic exception alone satisfies acceptance.

---

## 7. PB2-D09: Implementation Risk and Rollback

| Risk | Control |
|---|---|
| Weakened EBC-1A loudness (S1) | Golden-pin inventory enumerated before any edit; pin rewrite is a separate Authority act; S2 avoids entirely |
| Second tool-execution subsystem | ToolInvoker reuse is mandatory (PB2-D-3); fixture F01 verifies single dispatch path |
| Governance weakening | Preflight/postflight chain byte-unchanged; F07/F15 negative fixtures |
| Unbounded side effects | Workspace-protocol-only execution; F15; sequential-only preserved |
| Replay tool reinvocation | Identity-only replay stubs (MVP-R1 `_ReplayIdentityBackend` pattern); F12 zero-call spy |
| XM8 drift | S1 requires re-freeze authority + interim ledger; S2 zero drift; all new drift separately ledgered |
| Provider transport change (Pause #6) | Neither candidate alters transport; pre-edit Pause #6 review mandatory in implementation commission |
| Historical rewrite | None permitted; recorded loudness preserved under S2 |

**Rollback:** preserve failure evidence and diff; restore only the authorised implementation surfaces to verified pre-edit state; additive governance records kept; recompute protected digests; legacy CLI/replay regression; return for Authority. No destructive reset, no historical rewrite.

---

## 8. PB2-D07 (matrix) is §2 · PB2-D10: Final Scope and Implementation Recommendation

**Verdict: ARCHITECTURAL ADJUDICATION REQUIRED.**

Every viable seam requires an act this assessment cannot grant:

- **S1 — typing promotion** (builder infers `stage_type="tool"` for stages whose invocation rows are exclusively tool-kind): requires XM8 re-freeze of `chord/ir/builder.py` (and possibly `chorais/runtime/stage_executor.py`), **plus** a recorded-expectation rewrite of the WS-1 golden loudness pins. Smallest behavioural diff, greatest preservation impact.
- **S2 — no behavioural change** (recommended): ratify the **anchored form** as the delivered MVP tool-execution surface (it already executes end-to-end through the production CLI); correct onboarding/docs examples (which teach the refusing composite form *and* name unregistered tools) under a bounded docs/fixture commission. Zero source-surface modification, zero XM8 impact, zero golden-pin rewrite, all fail-closed behaviour preserved. The MVP capability "tool invocation" (CAP05) becomes demonstrably end-user reachable (PB2-F01/F16), and the onboarding gap (Priority-B) is discharged by correction rather than by promotion.

**Recommended Authority disposition:** adopt S2; direct the bounded docs/fixture commission for onboarding/docs example correction; record the C10 journal/envelope limitations as a successor-owned obligation (replay of tool stages) with explicit review trigger; retain S1 as the recorded alternative if the Authority judges composite-form authoring to be an MVP promise (in which case the re-freeze and golden-pin-rewrite acts are granted explicitly in the same instrument).

**PB-2 / W7-M5 independence:** PB-2 candidate surfaces (`chord/ir/builder.py`, `chorais/runtime/stage_executor.py`, ensemble examples/docs) and W7-M5 provider/model provenance surfaces (`chorais/cli/main.py` envelope construction, provenance derivation) are **disjoint**. One additive reconciliation note: if a later act addresses the C10 tool-stage provider-evidence limitation, that envelope change must reconcile additively with M5 provenance work. PB-2 **can proceed independently of W7-M5**.

---

## 9. W7-M5 Entry-Readiness Matrix (M5-R01..R09)

| Gate | Requirement | Position |
|---|---|---|
| M5-R01 | MVP-R1 accepted | **SATISFIED** (Authority checkpoint: ACCEPTED AS GREEN) |
| M5-R02 | PB-2 scope and ownership adjudicated | **SATISFIED BY THIS ASSESSMENT** — scope settled: PB-2 remains MVP execution-realisation scope; seam candidates S1/S2 identified; implementation awaits the narrow adjudication (S1/S2 selection). Ownership: Chorais tranche, not WS-LE. |
| M5-R03 | PB-2 implementation dependency on M5 determined | **SATISFIED** — none; disjoint certified surfaces (§8); single additive reconciliation note if C10 limitation is later addressed |
| M5-R04 | Exact M5 certified surfaces approved | **PENDING** — requires the separate W7-M5 implementation commission |
| M5-R05 | XM8/M7 drift reconciled | **SATISFIED** — 14 attributed discrepancies, zero unexplained drift re-verified at this assessment's baseline |
| M5-R06 | Pause #6 reviewed; exception granted if required | **PENDING M5 surface review** — this assessment's surfaces trigger no Pause #6 exception request; M5's own provider-provenance surfaces must be reviewed in its commission |
| M5-R07 | R-29 acceptance contract preserved | **SATISFIED** — untouched; no provenance or envelope change made by this assessment (evidence-only) |
| M5-R08 | No unresolved governance/provider-path conflict | **SATISFIED WITH RECORDED NOTE** — the only open adjudication is PB-2 S1/S2 selection, which does not conflict with M5's provider provenance scope; final entry review in the M5 commission must record the adjudication outcome |
| M5-R09 | Separate W7-M5 implementation commission issued | **NOT YET ISSUED** (correct per sequence) |

**Recommendation: RELEASE WITH CONDITIONS.** Conditions: (1) the M5 commission records the PB-2 adjudication outcome before finalising any envelope/provenance surface that could later carry tool-stage provider evidence (moot if S2 is adopted without immediate C10 work); (2) M5 remains subject to its own certified-surface schedule and Pause #6 review. Per the Authority's release-decision guidance, PB-2's scope and dependency disposition are now settled; PB-2 implementation is not a prerequisite to W7-M5.

---

## Preservation Statement

XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED — unchanged, no re-freeze performed or authorised. All thirteen standing pauses binding. FCQR unchanged (R-17 OPEN, R-27 OPEN, R-28 CLOSED, R-29 OPEN, R-30 OPEN). Zero source modification performed. No historical evidence rewritten. Local commits only; **no remote push**.

**STOPPED before behavioural implementation** — per commission §8, implementation requires the separate certified-surface grant following the S1/S2 adjudication.
