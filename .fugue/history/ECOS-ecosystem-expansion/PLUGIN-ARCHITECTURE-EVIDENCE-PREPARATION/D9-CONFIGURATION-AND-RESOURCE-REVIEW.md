# D9 — Configuration & Resource Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D9 · Configuration & Resource Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 9 ("probably where future cloud integrations will live") |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. Resource surfaces

| Surface | Evidence | Locator | Classification |
|---|---|---|---|
| Runtime resource ceilings | `SafetyPostureCanonical`: maximum_memory_MB, maximum_retry_limit, maximum_context_visibility, replay_restricted, forbidden_providers/operations | `chorais/runtime/orchestration_surface.py` L14702–14712 | Present (posture ceilings applied to execution — **not** plugin declarations) |
| Plugin resource declaration (required / optional / forbidden resources; resource classes; external endpoints) | No recorded surface anywhere reviewed | — | Missing |
| Provider resource context | Delegated-provider substrate resolves provider context with loud resolution gates (`build_cli_provider_context`, `build_cli_provider_transport`) | `chorais/cli/provider_transport.py` L116–126, L154–205 (ECOS-D:5) | Present (runtime resolution behaviour, not declaration) |
| Mutable runtime resource state | `provider_info` dict on ExecutionContext — no recorded schema | `chorais/runtime/context.py` L393 | Present (state, untyped) |

**Observation (recorded, not designed):** the authority hypothesises future cloud integrations (RabbitMQ, AWS, Azure, Qdrant, OpenSearch, ChatGPT/Claude APIs, websites, databases) would live here. Today there is **no resource advertisement mechanism for any plugin**; provider-specific resources are provider-feature domain, outside ECOS-D's mission (AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §Provider Boundary). The platform's only resource-adjacent machinery is posture ceilings on execution and loud provider-context resolution.

## 2. Configuration surfaces

| Surface | Evidence | Locator | Classification |
|---|---|---|---|
| Execution configuration carriage | `execution_flags` dict; `ExecutionContextBuilder` | `chorais/runtime/context.py` L388, L568+ | Present (runtime) |
| Plugin configuration declaration — substrate | None recorded | — | Missing |
| Plugin configuration declaration — web system | `schema.json` manifests | `docs/spec/test_plugin_hot_reload_x27.md` | Present (web system) |
| Plugin configuration declaration — editor extension | `contributes.configuration` properties (`chord.cliPath`, `chord.docsSiteBase`, `chord.enableDiagnostics`) | `editors/vscode/chord/package.json` L126–145 | Present (external format) |
| Configuration dependency | See D4 | — | Missing |

## 3. Per-plugin resource questions (commission's ask)

The commission asks, for every plugin: what resources **must** exist, **may** exist, are **optional**, are **forbidden**. Today the platform has no mechanism to express any of the four for a plugin. The nearest recorded concepts are (a) posture ceilings applied to execution (§1) and (b) `metadata_extensions` families (seven enforced; dependency not among them — DE-3, `chorais/execution/hub.py` L465–559).

## 4. What remains unknown

1. Whether resource declaration will be manifest-level, metadata-level, or posture-level.
2. Whether resource classes would align with the ADR-0068 capability vocabulary or introduce a separate vocabulary (D3 §1 two-catalogue finding is the precedent).
3. Whether external-endpoint declaration would interact with federated trust (X.8.4.5 provenance classification inputs; routing policies local/remote/hybrid).