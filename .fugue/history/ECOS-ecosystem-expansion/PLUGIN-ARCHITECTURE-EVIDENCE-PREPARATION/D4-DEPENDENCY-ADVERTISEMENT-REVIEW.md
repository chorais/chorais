# D4 — Dependency Advertisement Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D4 · Dependency Advertisement Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 4 |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. Dependency-class census (authority's class list)

| Class | Evidence | Locator | Classification |
|---|---|---|---|
| Python package | `dependencies` — 8 entries: `antlr4-python3-runtime==4.13.2`, `bcrypt>=4.1.0`, `cryptography==46.0.7`, `fastapi>=0.104.0`, `httpx>=0.24.0`, `pyyaml>=6.0`, `uvicorn[standard]>=0.24.0`, `zstandard==0.25.0` | `pyproject.toml` L11–20 | Present (packaging-level; **not** plugin-advertised) |
| Other-runtime units (npm) | `chorais-presence` v2.8.4.4 — SvelteKit web UI, 11 devDependencies (svelte, vite, tailwindcss, typescript, …), runtime `dependencies: {}` | `presence/package.json` L2–25 | Present (build/dev-time, non-runtime) |
| Other-runtime units (editor) | VS Code extension devDependencies (`@types/node`, `@types/vscode`, `typescript`) | `editors/vscode/chord/package.json` L151–155 | Present (build/dev-time) |
| Other runtime languages (jars / dotnet assemblies / go packages) | Repo-wide search for `**/package.json` returned exactly 2 matches (presence, editors/vscode/chord); no jar/assembly/go manifests observed | recorded search: find_path `**/package.json` (2026-10-22) | Missing |
| Plugin dependency (plugin→plugin) | No substrate mechanism recorded; the web system has a circular-plugin-dependency dark test, implying web-internal dependency semantics | ECOS-D:2 register; `docs/spec/test_plugin_hot_reload_x27.md` | Missing (substrate) / Present (web system, test-implied) |
| Runtime dependency (stage) | chord `depends_on` identity-referencing; grammar and IR support; emitter round-trip; `SCENA_STAGE_REFERENCE_UNKNOWN` diagnostic | `chord/grammar/Chord.g4` L808–816, L636–641, L687–695, L256–278; `chord/ir/types.py` L798–833 (ECOS-D:2 TR-9) | Present |
| Capability dependency | `required_tool_capabilities` constraint channel — enforced, unauthored (CA-1); capability-operator analysis in D3 §4 | `chorais/runtime/admissibility.py` L452–482, L1668–1694 (ECOS-D:3) | Present (as constraint) / Missing (as dependency grammar — DE-5) |
| Configuration dependency | No recorded configuration-declaration consumption by registry/dependency machinery | D9 | Missing |
| Service dependency | No service-endpoint declaration surface; `provider_info` on ExecutionContext is mutable runtime state, not a declaration | `chorais/runtime/context.py` L393 | Missing |
| Infrastructure dependency | No resource/infrastructure advertisement anywhere reviewed | D9 | Missing |
| Version dependency | Identity-driven `name@version` form (TR-9); **ranges absent from the grammar** (DE-4); the sole range parser is stdlib-internal and tests-only | `chord/stdlib/import_graph.py` L127–147 (ECOS-D:2 DE-4) | Present (pinned identity) / Missing (ranges) |

## 2. Which are already present, implied, missing

- **Already present:** stage/runtime dependency (identity-referencing, grammar-enforced); capability constraint channel (enforced, unauthored); packaging-level Python dependencies; web/editor dev-time dependencies.
- **Implied (labelled):** `required_plugin_compatibility_classes` (`chorais/runtime/orchestration_surface.py` L14702–14712; ECOS-D:3 sibling keys) is the nearest existing "plugin compatibility" expression — it constrains by class, not by plugin identity. Treating it as a dependency class is an inference from its recorded semantics.
- **Missing:** a dependency metadata contract key — the hub enforces seven metadata families and dependency is not among them (DE-3; `chorais/execution/hub.py` L465–559); plugin→plugin substrate dependency; configuration/service/infrastructure dependency classes; version ranges in any enforced grammar.

## 3. Other-runtime observation (commission's note)

The commission notes other-runtime dependency units "will be whatever runtime or build time unit is available, dependent upon core runtime implementation language". Observed: the core runtime is Python (`requires-python = ">=3.10"`, `pyproject.toml` L10); the two npm manifests are build/dev-time units for separate frontends (web presence; VS Code extension), with the presence runtime dependency set empty (`presence/package.json` L25). No evidence of a multi-language runtime dependency model.

## 4. Cross-references

- DE-1…DE-5 (ECOS-D:2 §6) are designated Plugin-Architecture ADR inputs.
- Intake decision (a)/(b) (ECOS-D:4 §5) determines where dependency metadata could be carried (registry intake vs first-class fallback).

## 5. What remains unknown

1. Whether plugin dependency declaration will be manifest-level (like `PluginManifest`) or metadata-level (`metadata_extensions`).
2. Whether version ranges will enter any enforced grammar (DE-4).
3. Whether the capability-class requirement (D3 §4) becomes *the* plugin dependency class or a separate declaration.
4. Whether non-Python runtime dependency classes will ever be in scope (no evidence today).