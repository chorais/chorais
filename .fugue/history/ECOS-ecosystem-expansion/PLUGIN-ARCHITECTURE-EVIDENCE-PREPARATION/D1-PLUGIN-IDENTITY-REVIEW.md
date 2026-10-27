# D1 — Plugin Identity Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D1 · Plugin Identity Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 1 |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance; no capability promoted. |
| Classification | **Present** (observed, locator given) · **Implied** (inference labelled + basis cited) · **Missing** (absence established by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D unit records live at `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/` and are cited as `ECOS-D:<n>` with the record's internal locator.

---

## 1. What is a plugin?

**Present — substrate definition.** A substrate plugin is an installed Python distribution contributing entry points under the reserved `chorus` prefix. Two injection tiers over six entry-point groups:

| Tier | Loader | Entry-point groups | Locator |
|---|---|---|---|
| Extension | `RegistryExtensionLoader` | `chorus.providers`, `chorus.memory`, `chorus.safety`, `chorus.pipes`, `chorus.scenas` | ECOS-D:1 record L149–680 (group scan L263–289) |
| Category | `RegistryCategoryLoader` | `chorus.registry_providers` | ECOS-D:1 record L683–843 (group string L731) |

**Present — a second, unrelated plugin system (web UI).** `chorais/web/plugins/schema.py` defines `PluginManifest` ("Plugin manifest (plugin.yaml)") with name/version/roles/ui/live fields (L102–112), scanned from `./plugins`; zero instances exist (ECOS-D:1 §4.7; register PG-7).

**Present — a third surface (editor extension, external format).** `editors/vscode/chord/package.json` is a VS Code extension manifest (`"publisher": "chorais"`, name `chorais-chord`, version `0.1.0`; L2–7) with `activationEvents`, `contributes` (languages/grammars/snippets/commands/configuration). Unrelated to both substrate and web identity schemes.

**Present — packaging unit.** The Python distribution `chorus-runtime` v0.1.0 (`pyproject.toml` L5–7) currently carries all packages in one distribution (`[tool.setuptools.packages.find] include = ["chord*", "chorais*", "cognition*", "sutarti*", "ensemble*"]`, L33–34). Console scripts (`chord`, `chorais`, `sutarti`, `cognition`, …) are a packaging-level entry-point mechanism distinct from the `chorus` substrate mechanism (L22–31).

**Missing — packaging recipe for substrate plugins.** No recorded packaging recipe for plugin distributions (ECOS-D:1 §6 register area).

**Implied (labelled).** A future ecosystem plugin would be a separate installed distribution discovered through the same `chorus` entry-point mechanism. Basis: the loader mechanism is environment/entry-point-driven (ECOS-D:1); the repo is today a single monorepo distribution (pyproject.toml L33–34). Direction inference, not an observed instance.

## 2. What identifies a plugin?

| Candidate | Where | Locator | Class |
|---|---|---|---|
| Entry-point name (per group) | Loaders key loaded objects into name-keyed buckets; fallback synthesises entries keyed by the requested name | ECOS-D:1 record L263–289; `chorais/execution/hub.py` L395–417 (ECOS-D:4) | Present (de facto) |
| Distribution name + version | `name = "chorus-runtime"`, `version = "0.1.0"` | `pyproject.toml` L6–7 | Present (packaging only) |
| `PluginManifest.name` (regex `^[a-z_][a-z0-9_]*$`) + semver `version` | Web plugin system | `chorais/web/plugins/schema.py` L105–106, L114–128 | Present (web system) |
| `publisher` + `name` + `version` | Editor extension | `editors/vscode/chord/package.json` L2–7 | Present (external format) |
| Registry-entry identity `namespace/name@version` | ADR-0100 Registry Identity category | `docs/adr/ADR-0100-architectural-identity-model.md` L35–111 | Present (downstream of loading) |

**ADR-0100 mapping (binding baseline — consumed, not re-litigated).** Ten ratified identity categories: Registry `namespace/name@version`; Category 8-value enum; Provenance `canonical_hash`; Scena `run_id`/`scena_id`; Execution uuid5; Selection frozen bundle + 9 `selected_*`; Invocation `invocation_hash`; Capability `CapabilityIdentity` composite; Lineage `lineage_digest`; Dependency stage `depends_on` (ADR-0100 L35–111). Amendment A1: categories are extensible, not exhaustive. **There is no ratified "Plugin" identity category today.** The closest substrate identifier is the entry-point name plus the Registry Identities of the entries it produces.

## 3. Can plugin identity be stable?

**Present (stability machinery).** ADR-0100 AF-5 freeze stability and A4 freeze-as-architectural-pattern are ratified (ADR-0100 L35–111).

**Present (destabilising evidence).**
- FB-3: `get_entry` fallback synthesises an entry with hardcoded version `(1,0,0)`, provenance `workspace`, empty metadata — fabricated identity attributes (`chorais/execution/hub.py` L395–417; ECOS-D:4 §6 FB-3).
- The provenance marker is dropped at the boundary adapter (`chorais/execution/registry_entry_boundary_adapter.py` L105–119; ECOS-D:4).
- PG-1: plugin namespace undefined (ECOS-D:1 §6).
- Version has no surface on the `chorus` entry-point mechanism; version enters only downstream at registry-entry level (ADR-0100 Registry Identity) or is hardcoded in fallback.
- Precedence vocabulary drift and a whole-category blind spot in injection resolution (ECOS-D:1 record L2115–2140, L2174–2176).

**Assessment (evidence-only).** Entry-point-name identity is stable *as declared*, but the recorded fallback and boundary behaviour means the platform can *observe* unstable identity attributes (version, provenance) for the same name depending on intake path. Whether entry-point names are globally unique across distributions is exactly the PG-1 namespace question — **Unknown**.

## 4. Identity relationships

| Relation | Evidence | Class |
|---|---|---|
| Plugin → Provider | Plugins contribute providers via `chorus.providers`; loaders instantiate provider objects from plugin callables | Implied (loading path, ECOS-D:1); no recorded formal binding of a provider to its plugin of origin |
| Plugin → Registry Entry | Loaders produce entries; entry identity per ADR-0100 Registry Identity | Present |
| Plugin → Capability | `CapabilityIdentity` composite exists in the dependency domain (ECOS-D:2 TR-9 hybrid form); no capability advertisement keyed to plugin identity | Capability identity Present; plugin-keyed capability identity Missing |
| Plugin → Dependency | `depends_on` is stage-identity referencing; only persona/cluster types enforced (`effective_builder` L2786–2803; ECOS-D:2 DE-1); no plugin-to-plugin dependency | Missing |
| Plugin → Tool | `required_tool_capabilities` operates on capability classes, not plugin identity (`chorais/runtime/admissibility.py` L452–482, L1668–1694; ECOS-D:3) | Present (class-level, not identity-level) |
| Plugin → Extension | "Extension" is the substrate term for plugin-contributed registry content (`RegistryExtensionLoader`) | Present |
| Plugin → Package | The Python distribution is the packaging unit; monorepo is one distribution today | Present (as observed); future package-level identity Unknown |

## 5. Identity boundaries and conflicts

- **Boundary — reserved prefix, asymmetrically guarded.** The `chorus` prefix is reserved: the builder path filters 8 core keys (`chorais/execution/discovery.py` L2715–2719) but hub `extra_registries` intake has no core-key collision guard (`chorais/execution/hub.py` L236, L280–284) — collision boundary unguarded on one of two intake paths (ECOS-D:1).
- **Conflict — three plugin systems.** Substrate entry-point plugins; web `PluginManifest` plugins (PG-7); editor extension format. Three identity schemes, no recorded relation between them.
- **Conflict — identity-attribute fabrication.** Fallback synthesises version/provenance/metadata (FB-3) while federated paths BLOCK on missing provenance (X.8.4.5 spec) — asymmetric identity trust by intake path.
- **Conflict — precedence blind spot.** Whole-category blind spot and vocabulary drift in injection precedence (ECOS-D:1 record L2115–2140, L2174–2176).

## 6. What remains unknown

1. Whether plugin identity will be distribution-level, entry-point-level, or a new ratified ADR-0100 category (Amendment A1 permits extension; extension is an authority act).
2. Whether entry-point names are globally unique across distributions (PG-1).
3. Whether the web plugin system and substrate system converge or remain distinct (PG-7).
4. Whether a provider→plugin-of-origin binding will exist (not recorded anywhere reviewed).
5. Ecosystem population state: workspace EXECUTED-in-tests-only / installed ZERO / ecosystem UNKNOWN (ECOS-D:1 §6, U-C1-2).

## Evidence register

- Absences PG-1 / PG-7 / FB-3 inherit the recorded searches behind ECOS-D:1 and ECOS-D:4 §6 registers.
- Read this session: `pyproject.toml` (full); `chorais/web/plugins/schema.py` L80–140; `editors/vscode/chord/package.json` (full).
- Verified this session by search: `class RuntimeRegistryHub` → `chorais/execution/hub.py` L190+; `get_entry` → L375–379; `RuntimeRegistryHubBuilder` → `chorais/execution/discovery.py` L851+.