# Chord Persona Registry (X.10.2)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Persona Bundles](./chord-persona-bundles.md)
- [Persona Capabilities](./chord-persona-capabilities.md)

## Purpose
X.10.2 adds first-class persona bundle discovery, loading, validation, selection, and optional invocation adapters without modifying frozen runtime persona semantics.

## Registry Schema
Each persona bundle is declared by:
- `*/persona.json`

Top-level fields:
- `schema_version`: fixed string `x10.persona.v1`
- `persona_id`: stable unique identifier
- `description`: persona description
- `version`: bundle version
- `metadata`: deterministic metadata map (author, tags, and related descriptors)
- `capabilities`: capability declaration object
- `governance_compatibility`: governance envelope compatibility object
- `provider_compatibility`: provider compatibility object
- `adapter`: optional execution adapter reference

## Deterministic Behavior
The X.10.2 persona registry guarantees:
1. Deterministic discovery by sorted metadata file paths.
2. Deterministic loading by sorted `persona_id`.
3. Deterministic capability projection from canonical metadata.
4. Deterministic selection by lexical tie-break ordering.

## Selection Inputs
`select_persona(...)` supports:
- `required_decision_style`
- `required_tool_affinity`
- `governance_envelope`
- `provider_id`

## Optional Adapter Resolution
When `adapter` is declared, entrypoint format is:
- `module.path:AttributeName`

Registry validation checks adapter exposes:
- `invoke(prompt, context=None)`
- `adapter_metadata()`

## Implementation References
- `chorais/x10/personas/schema.py`
- `chorais/x10/personas/registry.py`
- `chorais/x10/personas/adapter_interface.py`
