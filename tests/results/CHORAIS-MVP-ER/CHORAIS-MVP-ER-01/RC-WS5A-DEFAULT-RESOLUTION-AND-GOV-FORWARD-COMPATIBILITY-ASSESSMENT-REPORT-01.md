# RC-WS5A Default-Resolution and GOV Forward-Compatibility Assessment Report 01

**Instruments (recorded verbatim at commit `b83cd562`):**

- `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02`
- `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-MINOR-CHORD-EFFECTIVEIR-DEFAULT-LOWERING-ADDENDUM-01`

**Authority:** figurativelycthulhu · **Executor:** Zed (FM-M7 Fugue-Fast) · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Concern:** RC-WS5A-TOOL-BINDING-01

**Baseline:** repo HEAD `b83cd562` (main), tracked working tree clean at assessment start. XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED — untouched. Drift ledger: 18 attributed members, zero unexplained. Classification: evidence-only; no product-source, test, fixture, grammar, XM8, M7, FCQR, or standing-pause modification performed. Scratch probes in `/tmp/rcws5a/`; evidence fixtures copied to `RC-WS5A-DEFAULT-RESOLUTION-FIXTURES/` under this results directory (recording only).

**Return: GREEN — IMPLEMENT recommended (DR-D16 §16). No stop condition triggered.**

---

## 1. Executive Summary and Root Cause (DR-D01)

The Authority's prior hypothesis — that the frozen grammar's inability to accept dotted provider identifiers in the provider declaration causes the shipped-example failure — is **refuted for string values and re-scoped for keys**. The actual root cause is a **three-layer identity-formation split**: the runtime's tool-provider identity namespace, the authored providers-block key namespace, and the binding-record population namespace never join.

### 1.1 The three layers

**Layer 1 — Grammar (values legal, keys walled).**
`chord/grammar/Chord.g4:615-619` `scenaProviderEntry : mapKey COLON mapValue`; `mapKey` is `IDENTIFIER = [a-zA-Z][a-zA-Z0-9_-]*` (`Chord.g4:1319-1326`). Declaration **keys** cannot contain dots; quoted keys hit the same wall (`chord/ir/validator.py:1260 _validate_scena_map` rejects non-identifier keys at the IR layer). Dotted string **values** parse fine everywhere — live-probed (probes A and E author `provider_id: "provider.default"` and `provider_id: "default_provider"`; no parse error; all six probe configurations reach runtime execution seams).

**Layer 2 — Registration/identity formation (keys only).**
`chorais/runtime/context_builder.py:194-197` builds `provider_registry` from the scena providers block **map keys**. `chord/bootstrap/run_chord.py:467,535` (`_to_persona_runtime_context`) sets `capability_profile.providers = tuple(sorted(provider_registry.keys()))`. The inner `provider_id` **values** (e.g. `"provider.default"`) are collected only into a **validation-only** `resolvable_providers` set (`chorais/runtime/context_builder.py:272-277`, EBC-1B): authoring-time validation accepts both namespaces, runtime registration accepts only keys. Unauthored tool stages receive a synthetic `provider_id = "default"` (`chorais/scena/ast.py:766-771`), exempted from EBC-1B validation but registered nowhere.

**Layer 3 — Binding (records from keys, hints are values).**
`chorais/runtime/provider_adapter.py:265-300` (`DefaultProviderAdapter._provider_records`) builds `ProviderRegistryRecordV1` records by calling `workspace_adapter.discover_provider(candidate)` for each `capability_profile.providers` member. The plain-CLI workspace adapter is `ProviderBackedWorkspaceAdapter` (`run_chord.py:756,762`), whose `__post_init__` ships a **built-in registry containing exactly `provider.default` (all capabilities, enabled), `provider.disabled` (disabled), `provider.embedding-only` (embed)** (`chorais/runtime/provider_backed_tools.py:679-703`) — i.e. the **value namespace is already registered at the workspace layer**. Map-key lookups miss → records always empty on plain CLI → `DefaultProviderBindingV1.bind_provider` hint-miss check (`chorais/runtime/provider_binding_v1.py:137-148`) raises `runtime.binding.provider_not_found` for **any** hint. When a providers block is present, an earlier seam fires first: `resolve_capabilities` membership precheck (`provider_adapter.py:93-94`) rejects hints not in `capability_profile.providers` → `runtime.tool.unknown_provider`.

### 1.2 Diagnostic distinction (commission §3 — mandatory)

| Phase | Determination |
|---|---|
| Parsing | **PASS.** Dotted values parse; no grammar wall for values. |
| Lowering | **PASS.** Authored `provider_id` value preserved verbatim through ScenaAST/canonicalisation into the tool invocation request (`chorais/scena/ast.py:755-771`; `chorais/runtime/tool_invoker.py` request carriage). |
| Configuration | **PARTIAL.** A provider identity `provider.default` genuinely exists (built-in workspace registry) but is declared only as an inner value; the declared key `default_provider` is what becomes a runtime identity. No default-provider mechanism exists for tool stages (see DR-D02). |
| Binding | **FAIL — the failure site.** Records built from keys; hints are values; namespaces never join; records empty on plain CLI. |
| Admission | **NOT REACHED** for bound-path tools in all six probe configurations; governance preflight ordering is itself correct (see DR-D09). |
| Execution | **WOULD SUCCEED** if binding resolved: the built-in registry entry for `provider.default` declares all capabilities, enabled (harness-delta proof, §12 Option C). |
| Provenance | **LIMITED.** Effective provider identity is recorded on bound invocations; the **resolution source** (authored vs defaulted vs synthetic) is not recorded (H-4). |

**Conclusion:** the `runtime.binding.provider_not_found` failure is **not** proof of a parser defect (commission §3 non-negotiable). The MVP-R2 report's recorded attribution "PROVIDER DEFAULT BINDING BLOCKED BY FROZEN GRAMMAR" (MVP-R2-IMPLEMENTATION-REPORT-01.md, R2-F13 record, line 69) is **incorrect as stated** and should be corrected in the successor record: the grammar wall is implicated only in that the built-in registry's dotted **value** identities cannot be authored as providers-block **keys**; parsing and lowering of dotted values are fine, and the failure occurs at the binding-record namespace join.

### 1.3 Diagnostic matrix (live CLI probes)

All rows: `.venv/bin/python -m chorais.cli.main run <chord> --output json`, plain CLI, no plugin env, HEAD `b83cd562`. Evidence: `RC-WS5A-DEFAULT-RESOLUTION-FIXTURES/probes/` and `DIAGNOSTIC-MATRIX.md`.

| Row | Providers block | Stage hint | `capability_profile.providers` | Error seam | Code |
|---|---|---|---|---|---|
| Shipped `example1_basic` | none | `provider.default` | `()` | binding records empty | `runtime.binding.provider_not_found` ("Provider hint not found: provider.default") |
| Probe A | none | `default_provider` | `()` | binding records empty | `runtime.binding.provider_not_found` (`default_provider`) |
| Probe B | key `default_provider` → value `provider.default` | `default_provider` | `("default_provider",)` | binding records empty (discover miss on key) | `runtime.binding.provider_not_found` (`default_provider`) |
| Probe C | none | synthetic `default` | `()` | binding records empty | `runtime.binding.provider_not_found` (`default`) |
| Probe D | key `default_provider` | synthetic `default` | `("default_provider",)` | membership precheck | `runtime.tool.unknown_provider` (`'default'`) |
| Probe E | key `default_provider` | `provider.default` | `("default_provider",)` | membership precheck | `runtime.tool.unknown_provider` (`'provider.default'`) |

**All six configurations fail. No authoring-only correction exists under the frozen grammar and current runtime registration** — remediation hierarchy R1 and R2 are exhausted (§12).

### 1.4 Why the MVP-R2 plugin fixtures passed (uncertainty resolved)

`R2-FIXTURE-RUNNER-01.py` F01–F06 and F13's "plugin variant" all use `greet`/`delayed_echo` with hint `probe@0.1.0` — **plugin tools absent from the frozen capability map** (`provider_binding_v1.py:9-25`, 15 tools). `capability_for_tool_id` raises `KeyError` → `DefaultProviderAdapter` `_unbound_target` escape hatch (`provider_adapter.py:219-228`) **bypasses `DefaultProviderBindingV1` and `capability_profile.providers` entirely**, resolving via `resolve_capabilities`→`workspace_adapter` answered by the plugin invocation bridge. The plugin pathway therefore never exercised the bound path (`llm_generate` is in the frozen map) and would not rescue the shipped examples. MVP-R2's fixture success is real but is evidence for a **different binding pathway**; the shipped-example failure was recorded honestly (F13) but **mis-attributed** (§1.2).

### 1.5 Harness ≠ plain CLI (x142 delta explained)

`tests/examples/test_provider_scena_x142.py` passes because its harness is not the plain CLI: `tests/examples/_x142_harness.py` `_UnifiedWorkspaceAdapter` (a) builds `capability_profile.providers` from the **stage-arg values** (`discovered_providers.add(arg_values.get("provider_id") or _default_provider_id_for_tool(tool_id))`, harness ~line 236), so membership passes and `_provider_records` discovers the built-in registry entries → records populated → hint matches → `execute_tool` hits the built-in registry; and (b) constructs `PersonaRuntimeContext` directly, bypassing the bootstrap key-based population at `run_chord.py:465-543`. The harness is exactly a working demonstration of Option C's join semantics — it is evidence, not the production pathway.

---

## 2. Existing Defaults Inventory (DR-D02)

Inspected mechanisms (commission §5 property table applies; all observations from code + live probes):

| # | Mechanism | Owner | Scope | Status |
|---|---|---|---|---|
| a | Synthetic `provider_id="default"` for unauthored tool stages | `chorais/scena/ast.py:766-771` | tool stage | **Implemented; injects a literal registered nowhere → fails closed** (probes C/D) |
| b | Bootstrap `provider_bindings["default"] = provider_names[0]` | `chord/bootstrap/run_chord.py:471-473` | persona/prompt stages | Implemented; consumed by persona stages (`stage_executor.py:1161-1173`, loud `runtime.policy.provider_missing`); prompt stages additionally require mandatory `model_provider_id` (`stage_executor.py:2993-3004`) |
| c | No-hint lexicographic-first enabled capability-matching selection | `provider_binding_v1.py:156-180` | bound tool path | Implemented but **unreachable on plain CLI** (records always empty) |
| d | `chord/defaults.py` `DefaultProfiles`/`DefaultsRegistry` (2-tier `~/.chorais/config.yaml` → `./chorais.yaml`) | `chord/defaults.py:26-417` | scena/chorus/cluster/assembly scaffolds, governance posture, memory | Implemented; supplies **no provider/model defaults** (verified: only memory provider config); **off the bootstrap `.chord`→EffectiveIR pipeline** (dual expansion engines — see §17/MC-IR) |
| e | Env-derived: `CHORAIS_OLLAMA_ENDPOINT` (fail-closed, `run_chord.py:745-753`), `CHORAIS_MEMORY_BACKEND`, `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS` | bootstrap/CLI | transport/plugin activation | Implemented; loud fail-closed, no provider substitution |
| f | Built-in tool-provider registry (`provider.default`/`provider.disabled`/`provider.embedding-only`) | `provider_backed_tools.py:679-703` | bound tool path | Implemented; **the only existing provider identity namespace for bound tools**; not joined to authored declarations |
| g | Implicit fallback / configuration inheritance for tool-stage providers | — | — | **Absent.** Nothing substitutes or inherits provider identity for bound tools (P-3/P-4 compatible). |

**Finding:** there is no default-provider or default-model mechanism for bound tool stages to reuse (R2 exhausted). The nearest existing machinery is the EBC-1B value collection (`context_builder.py:272-277`) — already computing exactly the identity set a join fix needs.

---

## 3. Profile/Posture: Grammar, IR and Runtime Treatment (DR-D03)

Headline (established in the prior session with live probes and spot-verified file:line citations): the authored `profile { posture: ... }` declaration is **inert end-to-end**. `visitProfilePostureField` emits key `"posture"` (`chord/parser/ast.py:1365-1366`) while `_extract_profile` pops key `"profile"` (`chord/ir/builder.py:270-271`) → `ProfileDefinitionIR.posture=None`, the string orphaned in `metadata["posture"]`, silently dropped by `_extract_profile_blocks` (`effective_builder.py:589-600`) → `_resolve_profile_posture_ref` finds no refs → posture validation skipped in `_resolve_governance_envelope`; `_validate_posture_compatibility` (`effective_builder.py:1063-1098`) never runs for authored docs. Posture machinery operates only for programmatically-constructed profiles (`chord/stdlib/loader.py:692-693` kwarg; governance tests kwarg-construct). Runtime posture is read from execution-context metadata (`orchestrator/runtime.py:573-579`), a separate channel. The `capability_primary` key has **zero consumers** anywhere (opaque residual config landing in provider-instance config via `hydration.py:921-1002`).

**Implication for this concern:** profiles/postures currently supply neither runtime provider configuration nor model-level admission (commission §8 boundary confirmed empirically). All posture/profile policy responsibilities remain GOV-reserved. Existing semantics unchanged by this assessment; the inertness is recorded as a finding, not remediated (no product changes authorised).

---

## 4. Interpolation and Binding Assessment (DR-D04)

- WS3-A marker roots: `{inputs, stages, joins, memory, error}` (`chorais/runtime/stage_executor.py:359-363`) — **`providers` is not a root**; a tool argument `${providers...}` would fail `binding.reference.unknown_root`.
- Compile-time reference resolution is assembly-node-only (`effective_builder.py:1683+`, `2494-2502`); scena providers entries are not in reference scope.
- Scena tool args are copied verbatim (`effective_builder.py:3534-3640 _copy_scena_stages`); no resolution pass touches `provider_id` values between authoring and invocation.
- Frozen capability map: `llm_generate`→`llm.generate` et al., 15 tools (`provider_binding_v1.py:9-25`).

**Conclusion:** there is no interpolation path from tool-stage arguments to the scena providers block today; any "default reference" expression would require new language behaviour (R5-class, not needed for the minimum correction).

---

## 5. Provider/Model Registration and Selection Contract (DR-D05)

Current selection precedence as implemented (documented behaviour only — no new hierarchy proposed, commission §11):

1. Authored invocation-level `provider_id` (first invocation hoisted to `stage.config["provider_id"]`, `chorais/scena/ast.py:766-769`) — wins the hint chain.
2. Stage-config `provider_id` — including the **synthetic `"default"`** when nothing was authored.
3. `context.provider_bindings[tool_id]` → `provider_bindings["default"]` → literal `"tool-provider"` (`chorais/runtime/stage_executor.py:3270-3276`).
4. Membership precheck: hint ∈ `capability_profile.providers` when non-empty (`provider_adapter.py:93`) → else `runtime.tool.unknown_provider`.
5. Governance preflight with resolved capabilities (`tool_invoker.py:157-176`).
6. `bind_target` → `_provider_records` (discover per capability_profile member) → `bind_provider` hint-match → `_ensure_enabled` → `_ensure_capability`.
7. Execution via `workspace_adapter.execute_tool(provider_id=binding.provider_id, ...)`.

Identity-formation ownership: **providers-block keys** → registry/capability_profile/allowlist namespace; **inner values** → validation-only namespace; **built-in dotted values** → workspace-execution namespace. Same seam family as prompt stages (name-against-materialised-registry) but divergent ownership — prompt stages resolve a *name* against mock providers registered per registry key (`run_chord.py:569-576`) plus real transport when `ollama` is declared and the endpoint env is set; tool stages resolve a *hint* against records derived from keys that values never join.

---

## 6. sky_blue.chord Authoring-Complexity Assessment (DR-D06)

Reference: `tests/fixtures/breakthrough/sky_blue.chord.txt` (118 lines; byte-identical copy of the supplied 1.txt, untracked scratch retained out of commits). Established in the prior session's read-only analysis (spot-verified):

- Provider/model identity (`ollama` / `gemma4:12b`) is restated **3× each (6 restatements)** across assembly node selections (lines 55/58), chorus providers block (79-80), and scena providers block (103-104).
- Only the **assembly-node** `providers{primary:"ollama"}` / `models{primary:"gemma4:12b"}` selections are load-bearing: `assembly_lowering.py:350-363` derives the scena provider allowlist from node selections when the scena block is absent (`"source":"assembly_node"`); the chorus providers block feeds only recorded `providers_surface` metadata (`orchestration/chorus_core.py:318-320`); the scena providers block is **strictly redundant** in this document.
- E2E trace (e2e03) shows the runtime consumed exactly 4 authored inputs: prompt literal, node provider, node model, memory slot (+ output binding for the session memory write). Persona/profile/posture/chorus/scena-providers: **0 trace occurrences**.
- Node `providers.primary` is **fail-closed required** (`assembly_lowering.py:177-183` raises `ChordIRError`; no default substitutes).
- `sky_blue_unknown_model.chord` = FAT-1 negative path: `made_up_model` fails at transport (`ollama_workspace_bridge.py:17`); visualisation is model-agnostic.

Classification per commission §6: essential-to-intent = node provider/model selections + prompt + memory; grammar-required = assembly/chorus/scena scaffolding; execution-required = `CHORAIS_OLLAMA_ENDPOINT`; duplicated-for-compatibility = chorus providers block, scena providers block; default-candidates = scaffolding, persona/profile/posture boilerplate, duplicated provider restatements; GOV-reserved = posture/profile semantics.

## 7. Minimal/Configured/Explicit Chord Feasibility (DR-D07)

- **Minimal Chord:** not supported today in the load-bearing sense — node provider/model selection is mandatory (fail-closed); a ~28/118-line equivalent of sky_blue reproduces identical execution **only by keeping node selections explicit**. ~55 lines / 5 of 14 blocks are droppable today (profile, persona+uses+using, description, chorus providers, scena providers) without execution change.
- **Configured Chord:** no existing mechanism supplies provider/model defaults for either persona or tool stages from configuration (DR-D02); feasibility requires new default-materialisation capability (deferred, §16/§17).
- **Explicit Chord:** the current full form is the only complete authoring contract and is preserved unchanged by this assessment (AC16).
- No new authoring level is implemented or authorised (commission §7 restriction observed).

## 8. Default Scope, Capability Selection and Precedence (DR-D08)

- Distinguished scopes (general/provider-specific/capability-specific/stage/tool-specific) are documented in DR-D02; only the built-in registry's per-entry capability lists exist today (`provider.default` = all capabilities; `provider.embedding-only` = embed). A text-generation model is not automatically embeddings-capable — the capability mismatch pathway is enforced at `_ensure_capability` (`provider_binding_v1.py`), demonstrated by `provider.chord`'s CapabilityMismatch stage design.
- **Capability-aware defaults are not required** to close RC-WS5A-TOOL-BINDING-01 (the join fix selects only what was authored); capability-aware default selection remains deferred (AC18 PASS by documented deferral).
- Precedence (AC08): documented as implemented in §5; no universal hierarchy established; future precedence changes separately commissioned (P-1..P-8 respected).

## 9. Governance Boundary (DR-D09)

- Governance preflight (`tool_invoker.py:157-176`) runs with resolved capabilities **before** binding; a refusal blocks the row before execution — preserved in all probes (fail-closed behaviour observed; R2-F07 governance-refusal fixture remains green).
- Provider-level admission is enforced (membership + enabled + capability). Model-level admission is **not implemented** — retained as the separate governance obligation per CQ-2 (AC10).
- Defaults do not grant authority (P-1); nothing in the observed machinery turns a declared value into a permission beyond the existing allowlist semantics.

## 10. W7-M5 Provenance and EMR Replay Compatibility (DR-D10)

- W7-M5 model attribution occurs at the persona seam and is preserved by W7-M6 recorded replay without provider re-resolution (W7-M6 F27) — the tool-binding join fix does not touch the attribution path (AC12).
- Recorded replay (MVP-R1 CLI envelope contract) replays journal content without consulting current configuration (P-6) — verified mechanism, unaffected by Option C.
- Resolution-source provenance is **not recorded today** (H-4 gap): bound envelopes record the effective provider identity but not whether it was authored, defaulted, or synthetic. Recorded as a qualification; addition is a minimal near-term hook, not part of the minimum join fix (scope ceiling).

## 11. GOV Forward-Compatibility Hook Register (DR-D11)

| Hook | Classification | Basis |
|---|---|---|
| H-1 Resolution source distinction (authored / CLI / default / profile) | **REUSABLE WITH NO CHANGE** for the join fix (values are authored declarations); **MINIMAL NEAR-TERM** if/when defaults are introduced | The join fix introduces no new resolution source |
| H-2 Resolved identity available pre-invocation | **ALREADY PRESENT** | `ProviderBindingResultV1` / `ProviderTarget` |
| H-3 Governance handoff of resolved candidate | **ALREADY PRESENT** | preflight-before-binding ordering (`tool_invoker.py:157-176`) |
| H-4 Provenance incl. resolution source | **MINIMAL NEAR-TERM ADDITION** (recommended for the implementation commission as a bounded, optional provenance field — not required for gap closure) | P-2/P-4; currently unrecorded |
| H-5 Replay preserves effective selection without re-resolution | **ALREADY PRESENT** | MVP-R1 recorded replay; W7-M6 F27 |
| H-6 Future profile/posture integration (governed config source) | **DEFER TO GOV** | commission §8; ECOS-G entry preserved |

No hook is implemented merely for hypothetical futures (commission §12 mandatory minimisation observed).

## 12. Five-Option Comparison (DR-D12)

| Option | Description | Root-cause coverage | Plain-CLI success | Grammar compat | Blast radius | XM8 impact | Governance integrity | Replay determinism | GOV compat | MVP/ECOS-F impact |
|---|---|---|---|---|---|---|---|---|---|---|
| **A** | Correct declarations/references using existing syntax | **None — proven insufficient** (probes A/B/E: no authoring form reaches execution) | No | Preserved | n/a | n/a | n/a | n/a | n/a | No |
| **B** | Reuse existing default-resolution path (no-hint selection) | None — unreachable on plain CLI (records always empty); enabling requires the same join as C | No | Preserved | n/a | n/a | n/a | n/a | n/a | No |
| **C** | Narrow resolution integration: register the declared inner `provider_id` values as runtime identities (join the EBC-1B value set into `capability_profile.providers` at the bootstrap seam) | **Yes — the namespace join** | **Yes** (harness-delta proof: values→records→bind→execute through the existing built-in registry) | Preserved (zero grammar change) | Single bootstrap seam (`run_chord.py:_to_persona_runtime_context`); persona-stage default binding unaffected (sorted first key remains `default_provider`) | +1 attributed member (`run_chord.py` is XM8; precedent W7-M5/M6) | Preserved — allowlist widens only by authored declared identities EBC-1B already accepts; no implicit substitution (P-1/P-2) | Preserved — replay reuses journal, no re-resolution (P-6) | Yes — values are authored selections; H-1/H-3/H-5 unchanged | **Smallest that closes the gap** |
| **D** | Narrow typed default-resolution contract (new defaults namespace + materialisation) | Yes (superset) | Yes | Preserved | Multiple seams (grammar-adjacent config, IR materialisation, provenance) | +2..4 members | Requires new precedence/admission design | Requires new replay semantics | Yes | Larger; deferred |
| **E** | Defer to GOV/profile configuration architecture | No (nothing closes the gap now) | No | Preserved | n/a | n/a | n/a | n/a | Yes | Violates programme priority |

**Selection rule applied (least invasive that actually closes the production gap): Option C.** R1 and R2 exhausted (§1.3, §2); R4/R5 not justified — the existence of a more elegant future architecture (Minor-Chord default materialisation, §17) is not sufficient justification (commission §13).

---

## 13. Fixture Evidence Index (DR-D13)

Evidence directory: `RC-WS5A-DEFAULT-RESOLUTION-FIXTURES/` (this results tree) plus cited in-repo fixtures. All probes executed read-only via CLI against HEAD `b83cd562`.

| Fixture | Result | Evidence |
|---|---|---|
| F01 quoted dotted value parses | **PASS** — all probes author dotted values; no parse errors; `examples/chord/provider.chord` (dotted values) parses and its x142 suite passes | probes A–E; `DIAGNOSTIC-MATRIX.md` |
| F02 literal lookup behaviour | **PASS** — membership precheck `provider_adapter.py:93-94` (unknown_provider, probes D/E); `discover_provider` exact-match against built-in registry (`provider_backed_tools.py:723-744`) | code + probes |
| F03 existing registration behaviour | **PASS** — keys→registry (`context_builder.py:194-197`); values→validation-only set (`:272-277`); keys→mock persona providers (`run_chord.py:569-576`); built-in value registry (`provider_backed_tools.py:679-703`) | code |
| F04 default-provider source identified / absence confirmed | **PASS — documented absence** for bound tool stages (DR-D02 a–g) | §2 |
| F05 default-model source identified / absence confirmed | **PASS — documented absence**; prompt stages: `model_provider_id` mandatory, no default (`stage_executor.py:2993-3004`) | §2 |
| F06 ordinary CLI failure reproduced | **PASS** — shipped `example1_basic` fresh reproduction: exit 1, `runtime.binding.provider_not_found`, "Provider hint not found: provider.default" (`EX-example1_basic-plain-cli-repro.json/.err`) | fixtures dir |
| F07 existing valid provider configuration tested | **PASS** — persona/prompt pathway: mock providers per registry key (`run_chord.py:569-576`); real ollama transport when scena declares `ollama` + `CHORAIS_OLLAMA_ENDPOINT` (W7-M5 F16 live `gemma4:12b` conformance, accepted evidence); plugin pathway (R2-F13 variant) | cited accepted evidence |
| F08 interpolation/default-reference behaviour | **PASS** — `providers` not a WS3-A root (`stage_executor.py:359-363`); no path from tool args to providers block (§4) | code |
| F09 explicit selection precedence established | **PASS** — §5 precedence chain (implemented behaviour only) | code + probes |
| F10 governance refusal preserved | **PASS** — preflight-before-binding ordering observed; all probe failures fail-closed; R2-F07 governance-refusal fixture unchanged | code + probes |
| F11 W7-M5 provenance/replay implications | **PASS** — §10; attribution and replay paths untouched by the join fix | code + accepted W7-M5/M6 evidence |
| F12 minimum viable correction demonstrated or precisely scoped | **PASS — deterministic proof of feasibility**: x142 harness demonstrates the exact join semantics (values→`capability_profile.providers`→records populated→bind→execute through the same built-in registry) on the plain-CLI adapter class; Option C scoped to a single bootstrap seam (§16) | `tests/examples/_x142_harness.py` + §12 |

## 14. Acceptance Matrix (DR-D14) — DR-AC01..AC24

| Gate | Result | Basis |
|---|---|---|
| AC01 root cause evidenced | **PASS** | §1 (three-layer split, six-probe matrix) |
| AC02 parser-vs-binding distinction | **PASS** | §1.2 table: parsing/lowering PASS; binding FAIL site |
| AC03 existing defaults inventoried | **PASS** | §2 (a–g, absence documented) |
| AC04 profile/posture semantics established | **PASS** | §3 (inert end-to-end; GOV-reserved) |
| AC05 interpolation capabilities established | **PASS** | §4 (providers not a root; no arg→block path) |
| AC06 provider registration ownership | **PASS** | §1.1 Layer 2, §5 |
| AC07 model selection ownership | **PASS** | §2 (b, e); mandatory `model_provider_id` for prompt stages |
| AC08 current precedence documented | **PASS** | §5, §8 (implemented behaviour only) |
| AC09 governance admission boundary verified | **PASS** | §9 (preflight ordering; fail-closed observed) |
| AC10 model-level authorisation limitation recorded | **PASS** | §9 (retained separate governance obligation, CQ-2) |
| AC11 replay determinism assessed | **PASS** | §10 (P-6 mechanism verified; join fix replay-neutral) |
| AC12 W7-M5 provenance compatibility assessed | **PASS** | §10 |
| AC13 sky_blue authoring-complexity analysis completed | **PASS** | §6 |
| AC14 Minimal Chord feasibility assessed | **PASS** | §7 (not supported load-bearing; ~28-line equivalent keeps node selections) |
| AC15 Configured Chord feasibility assessed | **PASS** | §7 (requires new default materialisation — deferred) |
| AC16 Explicit Chord compatibility preserved | **PASS** | §7 (unchanged; analysis-only) |
| AC17 cross-layer default propagation assessed | **PASS** | §2/§5 (no propagation mechanism today; synthetic `default` the only injection) |
| AC18 capability-specific defaults considered | **PASS** | §8 (not required for gap closure; deferred) |
| AC19 five alternatives compared | **PASS** | §12 |
| AC20 GOV-reserved responsibilities identified | **PASS** | §3/§11 (profile activation, posture policy, eligibility, governed defaults, precedence-by-policy — all reserved) |
| AC21 minimum hooks classified | **PASS** | §11 (H-1..H-6) |
| AC22 XM8/M7/standing-pause impact assessed | **PASS** | §16 (member digests + membership enumerated; no re-freeze authorised; standing pauses untouched) |
| AC23 FM-M9 closure path established | **PASS** | §15 |
| AC24 minimum implementation recommendation returned | **PASS** | §16 (DR-D16) |

**24/24 PASS** (gates may PASS by documenting genuine absence/limitation/deferral per commission §15).

## 15. FM-M9 Production-Conformance Closure Proposal (DR-D15)

Post-Option-C state (proposed): the shipped corrected examples execute `llm_generate` through the ordinary CLI via the **existing built-in provider registry** — the bound-path machinery, membership precheck, governance preflight, capability enforcement, and provenance carriage all already conform. Remaining production gaps become **explicit successor dependencies**: (i) prompt-stage model selection has no default (`model_provider_id` mandatory) — documented behaviour, not a gap for tool-stage conformance; (ii) profile/posture inertness — GOV-reserved; (iii) capability-specific defaults — deferred enhancement; (iv) model-level admission — separate governance obligation; (v) resolution-source provenance — H-4 minimal hook recommended with the implementation. Per CQ-6, the tranche FM-M9 gate MAY accept qualified downstream dependencies where the responsible successor and acceptance obligation are explicit; this report supplies those dispositions.

## 16. Minimum Implementation Commission Recommendation (DR-D16)

**Preferred option: C — narrow resolution integration (identity-namespace join).**

- **Root cause addressed:** inner providers-block `provider_id` values are validated but never registered as runtime identities; binding records and membership allowlist are populated from map keys only, so no authored value can bind and no key can discover.
- **Minimum changed surfaces (proposed):**
  - `chord/bootstrap/run_chord.py` — `_to_persona_runtime_context` (~lines 465-543): extend the provider identity population used for `capability_profile.providers` (and correspondingly `provider_bindings`) with the declared inner `provider_id` values already collected by EBC-1B (`chorais/runtime/context_builder.py:272-277` — expose/reuse that collection rather than duplicating it; a minimal companion change in `context_builder.py` is permitted if needed to expose the value set).
  - Current SHA-256: `run_chord.py` = `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555`; `context_builder.py` = `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068`. Both are **XM8 members** (verified against `tests/fixtures/mvp/lockdown_manifest.json`, 405 files): implementation will add **1–2 new attributed drift members** under the established precedent (W7-M5/M6 added members with attribution; no re-freeze).
  - Not members (verify unchanged): `provider_binding_v1.py` `f5f49b3ab0a0ebcccdd6e0c0090b5e533f049cb617717eec88c7dbedb15d4230`, `provider_backed_tools.py` `5560802a9925c9d7398bb1baf1fec4abf2ed14e84e730708ec15eab18be5c1b0`.
- **Grammar changes: NONE.** Parser regeneration: NONE.
- **Runtime behaviour change (bounded):** `capability_profile.providers` gains the declared value identities → membership precheck passes for authored values → `_provider_records` discovers the built-in registry entries → `bind_provider` matches hints → execution proceeds through the **existing** registry entries. No new transports, no provider fallback/substitution, no admission weakening: the allowlist widens only by authored declared identities that authoring-time validation already accepts (P-1..P-5 preserved).
- **Governance implications:** provider-level admission unchanged; model-level admission remains unimplemented (separate obligation, CQ-2); refusal pathways untouched.
- **Provenance/replay implications:** W7-M5 attribution and MVP-R1 recorded replay untouched; P-6 preserved (replay never re-resolves). Recommended bounded addition with the implementation: record resolution source (authored-value / synthetic-default) on the bound envelope (H-4) — optional, separable.
- **Required regression population:** x142 provider suite (`tests/examples/test_provider_scena_x142.py`); MVP-R2 fixture runner (16/16); shipped corrected examples through plain CLI (expected: exit 0 or documented typed failure — the previously-failing `runtime.binding.provider_not_found` must disappear for `provider.default`-hinted frozen-map tools); tool-binding unit tests; governance-refusal tests; targeted WS-7 selection; XM8 lockdown run (expected 18→19/20 attributed members, zero unexplained).
- **Expected production CLI acceptance:** `ensemble/onboarding/examples/example1_basic/input.chord` and `ensemble/examples/providers/provider_selection_workflow/source.chord` execute their `llm_generate` stages through the ordinary CLI.
- **Residual GOV dependencies:** H-1/H-6 deferral; capability-aware defaults; model-level admission; profile/posture semantics — all explicitly successor-owned.
- **Explicitly deferred enhancements:** Minor-Chord provider/model default materialisation into EffectiveIR (§17); configured-authoring level; capability-specific default selection; universal precedence contract.
- **Rollback approach:** single-seam revert of the join change; restore protected digests; rerun the regression population; additive governance records preserved.
- **Scope ceiling:** closure of RC-WS5A-TOOL-BINDING-01 plus the inseparable identity-exposure contract required to do so safely. No defaults framework, no simplified Chord variant, no GOV integration.

---

## 17. Minor Chord → EffectiveIR Default-Lowering (MC-IR Addendum)

### MC-IR-D01 — Minor/Full Chord contract inventory

| Question | Determination | Class |
|---|---|---|
| Minor Chord definition | Grammar-path recognition exists: `profile` value `"minor"` accepted (`chord/ir/validator.py:185,323-333`), `chord/validation/minor_validator.py` enforces field restrictions; `chord/upgrade/minor_to_major.py` upgrades Minor→Major | **Implemented (grammar path)** |
| Full Chord definition | Canonical EffectiveIR via `chord/ir/effective_builder.py` from validated FileIR | Implemented |
| Expansion boundary | Dual engines: bootstrap pipeline uses `chorais/scena/expansion/`; `chord/expander.py` + `chord/expansion/engine.py` is a separate L1/CLI/test-only path (`chord/conformance/dispositions.py:762` records the dual-engine disposition) | Implemented, **split** |
| Defaults ownership | `chord/defaults.py` (2-tier config merge) — supplies scaffolds/governance/memory only; **no provider/model defaults**; **off the bootstrap pipeline** | Partially implemented |
| Canonical output | Member-level digests only (`effective_builder.py:3375-3391`); canonical-JSON machinery exists (`chorais/runtime/canonical.py:50-68`) but is **unused for whole-EffectiveIR digests** | Documented limitation |
| Execution | Minor-expanded documents lower through the same governed runtime; no second execution engine at the bootstrap path | Same runtime |
| Failure behaviour | Omitted provider/model flows through as absent; tool stages receive the synthetic unresolvable `"default"` (probes C/D); prompt stages fail loud (`model_provider_id` mandatory) | Fail-closed |

### MC-IR-D02 — Authored Chord → EffectiveIR pipeline map

Parsing (`chord/parser/`) → AST → FileIR (`chord/ir/builder.py`) → validation (`chord/ir/validator.py`, minor classification at `:185`) → Minor→Major upgrade (`chord/upgrade/minor_to_major.py`) → expansion (`chord/expansion/engine.py` L1 path / `chorais/scena/expansion/` bootstrap path) → EffectiveIR (`chord/ir/effective_builder.py`) → bootstrap context (`chorais/runtime/context_builder.py`) → orchestration (`chord/bootstrap/run_chord.py`) → governed execution. Determinism: expansion is deterministic (deepcopy + `_ensure_precedence_stability` raising `ExpansionPrecedenceError`, `engine.py:470-489`). Provenance survives transformations structurally but **no whole-document digest** exists to verify equivalence.

### MC-IR-D03 — Default injection and provider/model materialisation

The **only** default materialisation on the bootstrap path is the synthetic `stage_config["provider_id"] = "default"` (`chorais/scena/ast.py:766-771`) — and it materialises an identity **registered nowhere**, i.e. the one implemented default on this pipeline is the defect's proximate vehicle (probes C/D). `chord/defaults.py` never supplies provider/model values. **The addendum's preferred hypothesis — defaults materialised into EffectiveIR as concrete, attributable identities — is architecturally coherent but not implemented.** A defaulted provider/model must not remain an ambiguous symbolic reference at the execution boundary; today the synthetic `"default"` violates exactly this rule in spirit (it is a literal placeholder that fails closed).

### MC-IR-D04 — Canonical EffectiveIR equivalence and provenance

Minor-expanded vs hand-explicit equivalence is **structurally arguable** (deterministic expansion; same lowering machinery; same governed runtime) but **not digest-verifiable today** (no whole-document EffectiveIR digest). Authored-vs-defaulted provenance is **not distinguishable** at present (no resolution-source carriage — H-4). Semantic equivalence does not require byte-identical source provenance (addendum §5 accepted); establishing digest-level equivalence would require a bounded future commission (deferred).

### MC-IR-D05 — GOV/posture forward-compatibility boundary

The EffectiveIR/lowering boundary is the correct future location for profile/posture-supplied default candidates: a governed configuration source could supply candidates that materialise into EffectiveIR with provenance, then pass the unchanged admission boundary (H-3/H-6 deferral). Selection data vs governance authority distinction preserved: materialisation must not convert a supplied default into a permission grant (addendum §6). No GOV policy engine, posture evaluator, model-level authorisation, or profile inheritance is authorised or proposed for implementation.

### MC-IR-D06 — MC-IR-F01..F10 evidence

| Fixture | Result | Evidence |
|---|---|---|
| F01 Minor Chord recognition established | **PASS** — grammar-path implemented (`validator.py:185`, minor_validator, minor_to_major) | code |
| F02 shorthand/desugaring path identified | **PASS** — dual engines documented (`dispositions.py:762`; `chord/expansion/engine.py`; `chorais/scena/expansion/`) | code |
| F03 defaults injection point identified | **PASS** — `chord/defaults.py` (off-pipeline) + synthetic `"default"` (`ast.py:766-771`, on-pipeline, unresolvable) | code + probes C/D |
| F04 EffectiveIR construction path traced | **PASS** — §17-D02 pipeline map | code |
| F05 explicit provider/model lowering traced | **PASS** — assembly-node selections load-bearing (`assembly_lowering.py:177-183, 350-363`); scena providers entries → `ProviderConfigEffectiveIR` (`effective_builder.py:3339`) | code |
| F06 omitted provider/model handling traced | **PASS** — absent flows through; synthetic `"default"` for tool stages; loud failure for prompt stages | code + probes |
| F07 default provenance carriage assessed | **PASS — documented absence** (no resolution-source recording; H-4) | §10 |
| F08 Minor-vs-explicit semantic equivalence assessed | **PASS** — structurally arguable, not digest-verifiable (no whole-document digest) | §17-D01/D04 |
| F09 governance and replay implications assessed | **PASS** — defaults must pass unchanged admission; replay must not re-resolve (P-6); current synthetic default fails closed | §9/§10 |
| F10 minimum compatible implementation seam recommended | **PASS** — integrated into DR-D16: Option C join at the bootstrap seam now; Minor-Chord default materialisation at the EffectiveIR/lowering boundary as the separately commissioned future capability | §16/§17 |

### MC-IR-D07 — MC-IR-AC01..AC12 acceptance matrix

| Gate | Result | Basis |
|---|---|---|
| AC01 Minor Chord contract identified | **PASS** | §17-D01 (implemented, grammar path) |
| AC02 Full Chord/EffectiveIR contract identified | **PASS** | §17-D01 |
| AC03 lowering pipeline mapped | **PASS** | §17-D02 |
| AC04 defaults injection points established | **PASS** | §17-D03 (one on-pipeline injection; off-pipeline defaults registry) |
| AC05 provider/model materialisation boundary established | **PASS** | §17-D03 (synthetic `"default"` is the boundary today; fails closed) |
| AC06 explicit-vs-default precedence assessed | **PASS** | §5/§8 |
| AC07 canonical EffectiveIR equivalence assessed | **PASS** | §17-D04 (structurally arguable; digest machinery absent) |
| AC08 authored/defaulted provenance distinction preserved | **PASS — documented absence**; distinction reserved via H-4 | §10/§17-D04 |
| AC09 governance admission boundary preserved | **PASS** | §9 |
| AC10 replay determinism assessed | **PASS** | §10 |
| AC11 future GOV hooks minimised | **PASS** | §11 (DEFER-TO-GOV for H-6 only) |
| AC12 minimum implementation recommendation integrated | **PASS** | §16 + §17-D10 |

**12/12 PASS.**

### MC-IR-D08 — Integrated recommendation

DR-D16 (Option C) stands as the minimum correction; Minor-Chord default materialisation into EffectiveIR is recorded as the preferred future architectural home for provider/model defaults (separately commissioned, after MVP/ECOS-F), with authored-vs-defaulted provenance (H-4) as its prerequisite contract and whole-EffectiveIR digests as its verification machinery candidate.

---

## 18. Stop-Condition Scan (commission §18 / addendum §10)

| Condition | Triggered? |
|---|---|
| Product-source modification required for the *assessment* | **No** — assessment complete read-only (probe files in `/tmp` + evidence fixtures under `tests/results/` are recording, not product/test code) |
| Grammar/parser change appears necessary | **No** — Option C requires none; grammar wall re-scoped (keys only) and preserved |
| Frozen-contract amendment | **No** |
| Provider fallback semantics change | **No** (Option C explicitly avoids substitution; noted as implementation constraint) |
| Governance admission weakened | **No** |
| New policy engine | **No** |
| Profile/posture semantics change | **No** (inertness recorded, unchanged) |
| Model-level authorisation implementation | **No** |
| Replay current-configuration rediscovery | **No** |
| Protected-surface modification | **No** |
| Scope expansion beyond MVP/ECOS-F | **No** (broader designs explicitly deferred) |
| Unexplained preservation discrepancy | **No** (drift ledger unchanged; no new discrepancies observed) |

**Zero stop conditions. GREEN.**

## 19. Recording, Session-Log and Working State

- Instruments recorded verbatim: commit `b83cd562` (already committed).
- Assessment report + evidence fixtures: this file + `RC-WS5A-DEFAULT-RESOLUTION-FIXTURES/` (committed additively; scratch excluded).
- Session-log append and additive Working-State update: performed alongside this report (dated 2026-12-21).
- Remote push: **not performed, not authorised.**

## 20. Final Return

- **Status: GREEN** — all commissioned deliverables produced (DR-D01..D16, MC-IR-D01..D08), all gates evidenced (DR-AC 24/24, MC-IR-AC 12/12, DR-F 12/12, MC-IR-F 10/10), no stop condition, no unexplained discrepancy, XM8/M7/FCQR/standing-pause instruments untouched.
- **Request: IMPLEMENT** — commission the Option C identity-namespace join per DR-D16 (§16), under a separate bounded implementation authority with the stated scope ceiling, regression population, XM8-drift attribution expectation (1–2 new members), and rollback approach. H-4 resolution-source provenance may be bundled as a bounded optional addition or deferred.
- **W7-M6:** independent; unaffected. **W7-M7:** not released; separate Authority progression. **GOV:** reserved. **ECOS-G:** future entry preserved.

— End of RC-WS5A Assessment Report 01.
