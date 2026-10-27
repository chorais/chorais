# D11 — Plugin Architecture Evidence Matrix

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D11 · Plugin Architecture Evidence Matrix (consolidation of D1–D10) |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Deliverable D11 |
| Boundaries | Evidence only. Consolidates D1–D10; adds no new findings. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (labelled inference) · **Missing** (absence by recorded search) · **Unknown** |

---

## 1. Master matrix

| # | Area | Finding | Class | Locator | Register / decision link |
|---|---|---|---|---|---|
| 1 | D1 Identity | Plugin = installed distribution contributing `chorus` entry points; two tiers, six groups | Present | ECOS-D:1 L149–680, L263–289, L683–843, L731 | PG register |
| 2 | D1 Identity | Three plugin systems: substrate / web `PluginManifest` / editor extension — no recorded relation | Present (conflict) | `chorais/web/plugins/schema.py` L102–112; `editors/vscode/chord/package.json` L2–7 | PG-7 |
| 3 | D1 Identity | No ratified ADR-0100 "Plugin" identity category; categories extensible per A1 | Present (baseline fact) | ADR-0100 L35–111 | identity-category extension = authority act |
| 4 | D1 Identity | De facto plugin id = entry-point name; namespace undefined | Present / Missing | ECOS-D:1 L263–289; `chorais/execution/hub.py` L395–417 | PG-1 |
| 5 | D1 Identity | Fallback fabricates identity attributes (version `(1,0,0)`, provenance `workspace`, empty metadata) | Present | `chorais/execution/hub.py` L395–417 | FB-3 |
| 6 | D1 Identity | Provenance marker dropped at boundary adapter | Present | `chorais/execution/registry_entry_boundary_adapter.py` L105–119 | FB register |
| 7 | D1 Identity | Version surface absent on entry-point mechanism; packaging recipe absent | Missing | — | PG register |
| 8 | D1 Identity | Global uniqueness of entry-point names across distributions | Unknown | — | PG-1 |
| 9 | D1 Identity | Provider→plugin-of-origin binding | Missing | — | — |
| 10 | D2 Contract | Contract sequence: group → loader scan → callable → object → metadata | Present | ECOS-D:1; `chorais/execution/hub.py` L465–559 | — |
| 11 | D2 Contract | Seven enforced metadata families; dependency NOT among them | Present | `chorais/execution/hub.py` L465–559 | DE-3 |
| 12 | D2 Contract | `capabilities_contract` + typed `PipeCapabilityContract` read channels | Present | `chorais/execution/hub.py` L2521–2549, L1627–1637 | CA register |
| 13 | D2 Contract | Trust posture derived (gate-computed), not declared | Present (derived) / Missing (declared) | `chorais/discovery_security_gate.py` L93–103 | — |
| 14 | D2 Contract | Lifecycle hooks: substrate Missing; web add/update/remove Present | Missing / Present | `docs/spec/test_plugin_hot_reload_x27.md` | — |
| 15 | D2 Contract | Gate asymmetry: extension tier X8419+X.9 vs category tier X.9 only | Present | ECOS-D:1 L744–777 vs L332–420 | PG register |
| 16 | D2 Contract | Intake asymmetry: hub `extra_registries` no core-key guard vs builder 8-key filter | Present | `chorais/execution/hub.py` L236, L280–284; `chorais/execution/discovery.py` L2715–2719 | PG register |
| 17 | D3 Capability | 35 `capabilities()` implementations in 4 incompatible shapes | Present | ECOS-D:3 | CA register |
| 18 | D3 Capability | Two disjoint catalogues: runtime string-sets vs ADR-0068 Proposed | Present | ECOS-D:3 | vocabulary unification decision |
| 19 | D3 Capability | `required_tool_capabilities`: 2 consumers, 0 producers (enforced-but-unauthored) | Present | `chorais/runtime/admissibility.py` L452–482, L1668–1694, L1671, L1939–1956 | CA-1 |
| 20 | D3 Capability | `ProviderCapabilityEnvelope` zero constructions; provider-path admissibility wiring site unlocated | Unknown | — | CA-2 |
| 21 | D3 Capability | Capability-class requirement channel consistent with binding boundaries (A5 no-resolver, no-collapse, ADR-0096 pre-freeze, DE-5 grammar exclusion) | Implied (labelled, D3 §4) | D3 §4.1–4.3 | authority adoption decision |
| 22 | D3 Capability | Resolution-by-capability (ADR-0095 sense) | Unknown | fallback resolves by name only (`hub.py` L395–417) | — |
| 23 | D4 Dependency | 8 Python deps, packaging-level only | Present | `pyproject.toml` L11–20 | — |
| 24 | D4 Dependency | npm dev-time dependencies ×2 (presence, editor); runtime deps empty | Present | `presence/package.json` L12–25; `editors/vscode/chord/package.json` L151–155 | — |
| 25 | D4 Dependency | Other-runtime manifests (jars/assemblies/go) | Missing | recorded search: `**/package.json` → 2 matches | — |
| 26 | D4 Dependency | `depends_on` identity-only grammar; ranges absent | Present / Missing | `chord/grammar/Chord.g4` L808–816; `chord/stdlib/import_graph.py` L127–147 | DE-4, DE-5 |
| 27 | D4 Dependency | Plugin→plugin substrate dependency | Missing | — | DE register |
| 28 | D4 Dependency | `required_plugin_compatibility_classes` as nearest plugin-dependency-class expression | Implied (labelled) | `chorais/runtime/orchestration_surface.py` L14702–14712 | — |
| 29 | D5 Provenance | Provenance tags `is_injected` / `tag_derived` / `strip_injected_values` | Present | `chord/ir/types.py` L215–244 | PB register |
| 30 | D5 Provenance | Persona exits strip; assembly/cluster/scena envelope exits attach-only (C-2 gap) | Present | ECOS-D:7 | PB; P-4 timing |
| 31 | D5 Provenance | Federated missing-provenance → BLOCK vs local fallback fabricates provenance | Present (asymmetry) | X.8.4.5 spec; `hub.py` L395–417 | FB-2/FB-3 |
| 32 | D5 Provenance | `DiscoverySecurityMetadata` propagation claim vs boundary-adapter drop | Present (asymmetry) | `chorais/discovery_security_gate.py` L93–103; adapter L105–119 | — |
| 33 | D6 Trust | Source-type → trust-level classification; ACCEPT/WARN/BLOCK/FAIL_CLOSED per classification | Present | `chorais/discovery_security_gate.py` L11–22, L41–47, L68–74, L661–670 | — |
| 34 | D6 Trust | Layered trust: discovery gate → X.8.4.5 federation → X.8.4.2 execution binding trust (mismatch = BLOCK) | Present | `docs/spec/security/` X.8.4.2, X.8.4.5 | — |
| 35 | D6 Trust | Declared Publisher / Maintainer fields | Missing | — | future-metadata candidates |
| 36 | D6 Trust | Future-metadata mapping: Signature/Hash/Source/Trust Class Present; Publisher/Maintainer Missing; Execution Class partial | Present + candidates | D6 §4 | — |
| 37 | D6 Trust | Hardcoded HMAC secrets; permissive wired verifier; `verify_signatures=False` sync call | Present (evidence-quality) | `chorais/providers/certification.py` L55–59; `chorais/providers/provenance.py` L48–58; adapter L391–393; `chorais/execution/distributed_registry_sync_engine.py` L184–224 | — |
| 38 | D7 Integrity | XM8 byte-identity freeze (pinned-file manifest) | Present | `tests/fixtures/mvp/lockdown_manifest.json` | XM8 discipline |
| 39 | D7 Integrity | Signature contract layer + 8-stage pipeline; wired verifier permissive (MISSING accepted) | Present | `chorais/execution/canonical_registry_contract.py` L102–107; `chorais/execution/registry_security_gate_contract.py` L272–282; adapter L391–393 | — |
| 40 | D7 Integrity | Non-cryptographic integrity models operating: replay equality (AF-6), authority-set admission, cache validation, determinism hashes | Present | ADR-0100 L35–111; `chorais/runtime/envelope.py` L80–201; gate L214–216; spec | integrity-model selection = authority decision |
| 41 | D7 Integrity | Digest-chain pattern live-tree presence | Unknown | `archive/retired/chorais/runtime/state_transition_v2.py` L37–68 (retired copy only) | — |
| 42 | D8 Governance | CR-08 parameterised carriage: host True / CLI False under AD-ECOS-D-5-CS-01 | Present | `chorais/runtime/delegated_provider.py` L21–97; `chorais/runtime/persona_executor.py` L872–893; `chorais/cli/provider_transport.py` L161–205 | — |
| 43 | D8 Governance | ExecutionContext ×3 + ECE; identity fields immutable | Present | `chorais/execution/types.py` L70–80; `chorais/runtime/context.py` L367–429; `chorais/scena/execution_envelope.py` L72–82; `chorais/runtime/admissibility.py` L304–312 | — |
| 44 | D8 Governance | Governance floor check placeholder ("would verify against bindings; pass") | Present (evidence-quality) | `chorais/runtime/orchestration_surface.py` L15032–15042 | — |
| 45 | D8 Governance | Caller-profile/permission execution | Missing (declared field) / Unknown (other carriage) | `chorais/runtime/context.py` L380–385 | — |
| 46 | D8 Governance | Plugin governance-profile declaration | Missing | — | — |
| 47 | D8 Governance | EBA-P admission machinery at registry layer (§8 step 7) + execution layer (X.8.4.2/X.8.4.5) | Present | ADR-0093 §8; `docs/spec/security/` | — |
| 48 | D9 Resources | Plugin resource declaration (required/optional/forbidden; resource classes; endpoints) | Missing | — | — |
| 49 | D9 Resources | Posture ceilings are the only resource-adjacent machinery | Present | `chorais/runtime/orchestration_surface.py` L14702–14712 | — |
| 50 | D9 Resources | Configuration: substrate Missing; web `schema.json` + editor `contributes.configuration` Present (external systems) | Missing / Present | spec; `editors/vscode/chord/package.json` L126–145 | — |
| 51 | D10 Exposure | Direct registry invocation; X.9-gated provider invocation | Present | `chorais/execution/runtime_registry.py` L9–49; `hub.py` L375–417; ECOS-D:5 | — |
| 52 | D10 Exposure | CLI Mode B external exposure with loud resolution + byte-identity deterministic path | Present | `chorais/cli/cognition_integration.py` L1–11, L148–158, L645–669, L923–934; `chorais/cli/provider_transport.py` L1–25, L154–205 | — |
| 53 | D10 Exposure | Sutarti import-level in-process coupling (8 registries + hub + ExecutionEngine) | Present | `sutarti/cli/main.py` L259–270; `sutarti/engine/registry/hub.py` L33–40; `sutarti/engine/runtime/engine.py` L982–1010 | — |
| 54 | D10 Exposure | Web `/api/runtime/plugins` + presence frontend (web plugin system) | Present | `docs/spec/test_plugin_hot_reload_x27.md` | PG-7 |
| 55 | D10 Exposure | Plugin→plugin invocation; substrate plugins via general API | Missing / Unknown | — | — |

## 2. Designated ADR-input registers and recorded destinations

| Register / decision | Contents | Recorded destination |
|---|---|---|
| PG-1…PG-10 | ECOS-D:1 §6 | Plugin-Architecture ADR (AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture) |
| DE-1…DE-5 | ECOS-D:2 §6 | Plugin-Architecture ADR (same) |
| CA-1…CA-6 | ECOS-D:3 §6 | Plugin-Architecture ADR (same) |
| FB-1…FB-5 | ECOS-D:4 §6 | Plugin-Architecture ADR (same) |
| PB-1…PB-3 | ECOS-D:7 | Plugin-Architecture ADR (same) |
| Intake decision (a)/(b) | ECOS-D:4 §5 | Plugin-Architecture ADR (same) |
| U-C1-2, U-C2-3, U-C3-2, U-C4-2 | `ECOS-D-CLOSURE-REVIEW-PACKAGE.md` | ROUTE TO PLUGIN-ARCHITECTURE ADR (AD-ECOS-D-R1 §U-C Review) |
| P-4 unification timing | ECOS-D:7; AD-ECOS-D-CLOSURE-REVIEW-01 §P-4 | DEFERRED — future-authority controlled (late ECOS-D / ECOS-I / successor ADR) |

## 3. Classification counts per area

| Area | Present | Implied | Missing | Unknown |
|---|---|---|---|---|
| D1 Identity | 5 | 0 | 3 | 2 |
| D2 Contract | 7 | 0 | 3 | 0 (+2 open questions) |
| D3 Capability | 5 | 1 | 0 | 2 |
| D4 Dependency | 4 | 1 | 3 | 0 |
| D5 Provenance | 4 | 0 | 0 | 0 (+3 open questions) |
| D6 Trust | 5 | 0 | 1 | 0 (+2 open questions) |
| D7 Integrity | 3 | 0 | 1 | 1 |
| D8 Governance | 5 | 0 | 2 | 1 |
| D9 Resources | 2 | 0 | 2 | 0 |
| D10 Exposure | 5 | 0 | 1 | 1 |

Counts follow the master matrix rows; per-area open questions listed in each D-file's "What remains unknown" section are carried into D12 §4 rather than double-counted here.