# X.5.6.7 — Standard Library & Plugin Compatibility Metadata

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Overview

X.5.6.7 implements the **compatibility metadata layer** — the seventh pillar of the X.5.6 alignment work.

This tranche defines metadata surfaces that allow personas, clusters, providers, and plugins to declare:

- which posture models they support
- which governance profiles they require
- which metadata surfaces they depend on or forbid
- which providers and plugins are allowed, forbidden, or required

This is a **metadata-only tranche** — no runtime behavior changes are introduced. Enforcement remains in X.5.5.

---

## Schema

### CompatibilityProfile

The top-level compatibility metadata block. Placed in the `config` block of persona/cluster/provider/plugin definitions.

| Field | Type | Description |
|-------|------|-------------|
| `postures` | `tuple[str, ...]` | Compatible posture model versions. Deduplicated and sorted. |
| `requires` | `RequirementsProfile` | Required metadata surface declarations |
| `forbids` | `ForbiddanceProfile` | Forbidden metadata surface declarations |
| `governance_levels` | `tuple[str, ...]` | Required governance levels (e.g. `medium-risk`) |
| `provider_constraints` | `ProviderConstraintProfile` | Provider compatibility constraints |
| `plugin_constraints` | `PluginConstraintProfile` | Plugin compatibility constraints |

---

### RequirementsProfile

Declares required metadata surface fields across all six metadata dimensions.

| Field | Type | Description |
|-------|------|-------------|
| `identity` | `tuple[str, ...]` | Required identity fields |
| `governance` | `tuple[str, ...]` | Required governance fields |
| `behavioral` | `tuple[str, ...]` | Required behavioral fields |
| `lifecycle` | `tuple[str, ...]` | Required lifecycle fields |
| `forensics` | `tuple[str, ...]` | Required forensics fields |
| `ethics` | `tuple[str, ...]` | Required ethical fields |

All fields are deduplicated and sorted on construction.

---

### ForbiddanceProfile

Declares forbidden metadata surface fields across all six metadata dimensions.

| Field | Type | Description |
|-------|------|-------------|
| `identity` | `tuple[str, ...]` | Forbidden identity fields |
| `governance` | `tuple[str, ...]` | Forbidden governance fields |
| `behavioral` | `tuple[str, ...]` | Forbidden behavioral fields |
| `lifecycle` | `tuple[str, ...]` | Forbidden lifecycle fields |
| `forensics` | `tuple[str, ...]` | Forbidden forensics fields |
| `ethics` | `tuple[str, ...]` | Forbidden ethical fields |

All fields are deduplicated and sorted on construction.

---

### ProviderConstraintProfile

| Field | Type | Description |
|-------|------|-------------|
| `allowed_providers` | `tuple[str, ...]` | Providers this component may use |
| `forbidden_providers` | `tuple[str, ...]` | Providers this component may not use |
| `required_capabilities` | `tuple[str, ...]` | Provider capabilities required (e.g. `explainability`, `streaming`) |

---

### PluginConstraintProfile

| Field | Type | Description |
|-------|------|-------------|
| `allowed_plugins` | `tuple[str, ...]` | Plugins this component may use |
| `forbidden_plugins` | `tuple[str, ...]` | Plugins this component may not use |
| `required_interfaces` | `tuple[str, ...]` | Plugin interface contracts required (e.g. `audit`, `tracing`) |

---

## Posture Defaults

### `chorais@1.0.0`

- `postures`: `("chorais@1.0.0",)` — permissive single-posture default
- `governance_levels`: `()` — no required governance levels
- `provider_constraints`: all empty — no provider restrictions
- `plugin_constraints`: all empty — no plugin restrictions
- `requires` / `forbids`: all empty — no required or forbidden surfaces

### `raise-aligned@1.0`

- `postures`: `("chorais@1.0.0", "raise-aligned@1.0")` — supports both
- `governance_levels`: `("medium-risk", "partial-auditability")`
- `provider_constraints.required_capabilities`: `("explainability",)` — providers must support explainability
- Validation rule added: `compatibility_profile_required`

---

## Merge Semantics

Compatibility metadata merges **posture default → persona → cluster → workspace** using set-union on all collection fields:

- `postures` — union of all declared posture sets
- `governance_levels` — union of all declared governance levels
- `requires.*` — union across each dimension
- `forbids.*` — union across each dimension
- `provider_constraints.allowed_providers` — union
- `provider_constraints.forbidden_providers` — union
- `provider_constraints.required_capabilities` — union
- `plugin_constraints.allowed_plugins` — union
- `plugin_constraints.forbidden_plugins` — union
- `plugin_constraints.required_interfaces` — union

All output collections are sorted before assignment.

---

## Validation Rules

### Chord-Load Validation

Implemented by `validate_chord_load_compatibility_metadata`:

1. Placement must be in `config` block — error: `compatibility_metadata_must_be_in_config_block`
2. Selected posture must be in `CompatibilityProfile.postures` — error: `selected_posture_not_in_compatibility_postures`
3. `requires` and `forbids` must not overlap in any dimension — error: `compatibility_requires_forbids_conflict:<dim>:<fields>`
4. `provider_constraints.allowed_providers` and `forbidden_providers` must not intersect — error: `compatibility_provider_allowed_forbidden_conflict:<providers>`
5. `plugin_constraints.allowed_plugins` and `forbidden_plugins` must not intersect — error: `compatibility_plugin_allowed_forbidden_conflict:<plugins>`
6. If `CompatibilityDeclaration` present, selected posture must be in it — error: `selected_posture_not_in_compatibility_declaration`

### EffectiveIR Validation

Implemented by `validate_effective_ir_compatibility_metadata`:

Same rules as chord-load, applied to the merged profile. Stage name: `effective_ir_compatibility`.

### raise-aligned@1.0 Requirements

- `CompatibilityProfile` must be present — error: `compatibility_profile_required_for_posture`
- Validation rule `compatibility_profile_required` in posture model

---

## EffectiveIR Integration

### New Fields

Three EffectiveIR dataclasses receive a new `compatibility_metadata` field:

```python
# chord/ir/types.py
PersonaEffectiveIR.compatibility_metadata: dict[str, ValueIR]
ClusterEffectiveIR.compatibility_metadata: dict[str, ValueIR]
ChorusEffectiveIR.compatibility_metadata: dict[str, ValueIR]
```

### Extraction

`EffectiveIRBuilder._extract_compatibility_metadata(values)` extracts the `"compatibility"` key from config fields as a `MapIR.entries` dict.

### Resolution

`resolve_effective_ir_compatibility_profile(...)` produces an `EffectiveIRCompatibilityResolution` with:

| Field | Type | Description |
|-------|------|-------------|
| `selected_posture_model` | `str` | Active posture model |
| `resolved_compatibility_profile` | `CompatibilityProfile` | Merged profile |
| `compatibility_governance_binding` | `CompatibilityGovernanceBinding` | Binding surfaces |
| `merged_layers` | `tuple[str, ...]` | Which layers contributed |
| `compatibility_declarations_checked` | `tuple[str, ...]` | Postures from CompatibilityDeclaration |
| `validation` | `MetadataValidationResult` | Stage: `effective_ir_compatibility` |
| `resolution_hash` | `str` | Stable deterministic hash |

---

## CompatibilityGovernanceBinding

Produced by `_build_compatibility_governance_binding`. Contains six surface dicts:

| Surface | Contents |
|---------|----------|
| `posture_surface` | Supported postures and governance levels |
| `requirements_surface` | Required fields per dimension |
| `forbiddance_surface` | Forbidden fields per dimension |
| `governance_level_surface` | Required governance levels |
| `provider_surface` | Provider constraints |
| `plugin_surface` | Plugin constraints |

All surfaces carry `"declarative_only": True` — these are assertions, not enforcement triggers.

---

## Registry Schema Extensions

All three registry extension dataclasses now carry a `compatibility_profile` field:

```python
# chorais/persona/registry.py
PersonaMetadataExtension.compatibility_profile: CompatibilityProfile | None

# chorais/cluster/registry.py
ClusterMetadataExtension.compatibility_profile: CompatibilityProfile | None

# chorais/providers/registry.py
ProviderMetadataExtension.compatibility_profile: CompatibilityProfile | None
```

---

## Public API

| Symbol | Category |
|--------|----------|
| `CompatibilityProfile` | Schema |
| `RequirementsProfile` | Schema |
| `ForbiddanceProfile` | Schema |
| `ProviderConstraintProfile` | Schema |
| `PluginConstraintProfile` | Schema |
| `CompatibilityGovernanceBinding` | Binding |
| `EffectiveIRCompatibilityResolution` | Resolution |
| `default_compatibility_profile_for_posture` | Defaults |
| `normalize_compatibility_postures` | Normalization |
| `validate_chord_load_compatibility_metadata` | Validation |
| `validate_effective_ir_compatibility_metadata` | Validation |
| `resolve_effective_ir_compatibility_profile` | Resolution |

All symbols exported from `chorais.runtime.orchestration`.

---

## Non-Goals

X.5.6.7 does **not**:

- Enforce compatibility declarations at runtime
- Restrict provider or plugin selection
- Modify capability/authority enforcement
- Introduce new syntax or DSL constructs
- Change any existing runtime behavior

Enforcement of compatibility constraints will be addressed in future tranches.
