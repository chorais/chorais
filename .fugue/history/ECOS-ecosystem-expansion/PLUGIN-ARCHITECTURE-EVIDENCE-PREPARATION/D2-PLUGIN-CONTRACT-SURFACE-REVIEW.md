# D2 — Plugin Contract Surface Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D2 · Plugin Contract Surface Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 2 |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. What the platform reads today before it can reason about a substrate plugin

Observed contract sequence: **group name → loader scan → callable → object → metadata.**

1. Group strings: `chorus.{providers,memory,safety,pipes,scenas}` + `chorus.registry_providers` (ECOS-D:1 record L263–289, L731).
2. Objects must satisfy protocol shapes: `RuntimeRegistry` protocol is shape-only get/list/capabilities (`chorais/execution/runtime_registry.py` L9–49); `RegistryProvider` protocol (ECOS-D:1).
3. Metadata: the hub enforces seven metadata families over `metadata_extensions` (`chorais/execution/hub.py` L465–559; ECOS-D:2 DE-3 records that **dependency is not among them** — no dependency metadata contract key).

## 2. Per-category census (authority's category list)

| Category | Substrate entry-point mechanism | Web plugin system | Editor extension | Classification |
|---|---|---|---|---|
| Plugin Id | Entry-point name, per group (ECOS-D:1 L263–289, L731) | `PluginManifest.name`, identifier-regex validated (`chorais/web/plugins/schema.py` L105, L114–118) | `name` in package.json (L4) | Present (three different schemes; substrate namespace Missing — PG-1) |
| Display Name | None recorded | `description` field (schema.py L107); no displayName | `displayName` (package.json L3) | Missing (substrate) / Present (web description; editor displayName) |
| Version | No version surface; fallback hardcodes `(1,0,0)` (`chorais/execution/hub.py` L395–417; FB-3) | semver-validated `version` (schema.py L106, L121–128) | `version` (L5) | Missing (substrate) / Present (web, editor, packaging `pyproject.toml` L7) |
| Publisher | None recorded | No publisher field (schema.py L102–112) | `"publisher": "chorais"` (L6) | Missing (substrate + web) / Present (editor, external format) |
| Capabilities | Objects may expose `capabilities()` — 35 implementations in 4 incompatible shapes (ECOS-D:3); hub reads declarative `metadata_extensions["capabilities_contract"]` (hub.py L2521–2549) and typed `PipeCapabilityContract` (hub.py L1627–1637) | None recorded | None recorded | Present (machinery, divergent) / Missing (uniform plugin-level capability contract — CA register) |
| Dependencies | No dependency metadata contract key (DE-3; hub.py L465–559) | Circular-plugin-dependency dark test implies web-internal dependency semantics (`docs/spec/test_plugin_hot_reload_x27.md`) | None recorded | Missing (substrate) |
| Resources | None recorded | None recorded | None recorded | Missing (see D9) |
| Trust Posture | Not declared — **derived**: `DiscoverySecurityMetadata` computed by the discovery security gate (`chorais/discovery_security_gate.py` L93–103) | None recorded | None recorded | Present (derived) / Missing (declared) |
| Lifecycle Hooks | Load-only: two loaders, no unload/reload hooks recorded (ECOS-D:1) | add/update/remove lifecycle with mtime+TTL(5min) cache and ETag-from-manifest-hash (`docs/spec/test_plugin_hot_reload_x27.md`) | `activationEvents` (package.json L17–20) | Missing (substrate) / Present (web) |
| Configuration | None recorded | `schema.json` manifests (spec) | contributes.configuration properties (package.json L126–145) | Missing (substrate) / Present (web, editor) |
| Registration Metadata | `metadata_extensions` — seven enforced families (hub.py L465–559); intake via hub `extra_registries` (hub.py L236, L280–284) and builder filter of 8 core keys (`chorais/execution/discovery.py` L2715–2719) | `metadata.json`/`schema.json` (spec) | `contributes` block | Present (substrate, partial) / Present (web, editor) |

## 3. Contract asymmetries recorded

1. **Gate asymmetry:** extension tier receives X8419 pre-load gate + X.9; category tier receives X.9 only (ECOS-D:1 record L744–777 vs L332–420).
2. **Intake asymmetry:** hub `extra_registries` has no core-key collision guard; builder path filters 8 core keys (hub.py L236, L280–284 vs discovery.py L2715–2719).
3. **Identity-metadata asymmetry:** fallback entries are synthesised with empty metadata while the normal path enforces seven metadata families (hub.py L395–417 vs L465–559).
4. **Manifest asymmetry:** the web system has a first-class manifest (`PluginManifest`); the substrate has no manifest analogue — its "contract" is the entry-point group + callable + `metadata_extensions`.

## 4. What remains unknown

1. Whether a first-class substrate plugin manifest (analogous to `PluginManifest`) will exist, or whether `metadata_extensions` remains the surface.
2. Which of the seven enforced metadata families (hub.py L465–559) are plugin-facing vs runtime-facing — families recorded as enforced; per-family plugin relevance not re-enumerated this session.
3. Whether the substrate and web contract surfaces converge (PG-7).
4. Whether publisher/version display metadata will be declared at plugin level or remain registry-entry-level (ADR-0100 Registry Identity).

## Evidence register

- Category absences inherit the recorded searches behind ECOS-D:1/2/3/4 §6 registers (PG, DE, CA, FB).
- Read this session: `pyproject.toml` (full); `chorais/web/plugins/schema.py` L80–140; `editors/vscode/chord/package.json` (full).
- Verified this session: `class RuntimeRegistryHub` and `get_entry` in `chorais/execution/hub.py` (L190+, L375–379); `RuntimeRegistryHubBuilder` in `chorais/execution/discovery.py` (L851+).