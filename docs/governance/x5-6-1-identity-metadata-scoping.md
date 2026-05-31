# X.5.6.1 Identity Metadata and Scoping

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## Overview

X.5.6.1 introduces identity metadata as a typed, posture-aware semantic layer.
The implementation is additive and does not alter runtime behavior.

Primary implementation module:
- `chorais/runtime/orchestration/identity_governance.py`

## Identity Metadata Fields

Identity metadata is represented by `IdentityProfile`.

Fields:
- `kind`: `agent | system | service | ephemeral`
- `purpose`: string
- `owner`: string
- `scopes`: tuple of `IdentityScope`
- `lifecycle`: optional `LifecycleProfile`
- `posture`: posture model ID

Lifecycle metadata is represented by `LifecycleProfile`:
- `provision`
- `reevaluate`
- `expire`

## Scope Definitions

Supported typed scope identifiers:
- `memory.local`
- `memory.workspace`
- `memory.shared`
- `context.local`
- `context.workspace`
- `trace.local`
- `trace.workspace`

Scope normalization and validation are provided by:
- `normalize_identity_scopes()`

## Posture Semantics

### `chorais@1.0.0` (default)
- metadata remains optional
- default identity kind is `agent`
- default scopes are local memory/context/trace

### `raise-aligned@1.0` (optional)
- `owner` required
- `purpose` required
- `lifecycle` required
- explicit `scopes` required
- compatibility declarations required for non-default posture selection

## Validation Pipeline

### Chord Load
`validate_chord_load_metadata()` checks:
- posture model selection
- config-surface placement requirement
- posture-specific required fields
- lifecycle metadata shape
- compatibility declaration membership
- registry compatibility declarations (persona/cluster/plugin/provider)

### EffectiveIR
`validate_effective_ir_metadata()` checks:
- merged identity profile presence for non-default posture
- posture compatibility declaration membership
- authority floor satisfaction against resolved capabilities
- authority ceiling violations
- lifecycle metadata shape

## EffectiveIR Identity Resolution

`resolve_effective_ir_identity_profile()` performs semantic identity resolution by:
- merging layers: persona, cluster, workspace, posture defaults
- producing a resolved `IdentityProfile`
- producing an `IdentityGovernanceBinding` containing:
  - scope bindings to memory/context/trace surfaces
  - roles
  - capabilities
  - authority floors/ceilings
  - security classes

The result shape is `EffectiveIRIdentityResolution`.

## Compatibility Checks

Compatibility declarations are represented by `CompatibilityDeclaration`.

Registry posture compatibility checks are provided by:
- `validate_posture_compatibility_declarations()`

Checked categories:
- persona
- cluster
- plugin
- provider

## Registry Schema Extensions

Additive metadata extension support is available in registries:
- `PersonaMetadataExtension` on `PersonaRegistry`
- `ClusterMetadataExtension` on `ClusterRegistry`
- `ProviderMetadataExtension` on `ProviderRegistry`

Stored metadata surfaces include:
- identity metadata
- lifecycle metadata
- posture selection
- compatibility declarations
