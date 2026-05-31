# Chord Provider Registry (X.10.1)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Provider Bundles](./chord-provider-bundles.md)
- [Provider Capabilities](./chord-provider-capabilities.md)

## Purpose
The X.10.1 provider registry introduces first-class provider discovery and selection without modifying frozen runtime or language surfaces.

## Registry Schema
Each provider bundle is declared by a provider metadata file at:
- `*/provider.json`

Top-level schema:
- `schema_version`: fixed string `x10.provider.v1`
- `provider_id`: stable unique identifier
- `display_name`: human-readable name
- `version`: provider bundle version
- `metadata`: deterministic key/value map
- `capabilities`: capability declaration object
- `persona_compatibility`: persona compatibility object
- `governance_compatibility`: governance envelope compatibility object
- `adapter`: execution adapter reference

## Deterministic Behavior
Registry implementation guarantees:
1. Deterministic discovery: metadata files are sorted by POSIX path.
2. Deterministic loading: provider records are keyed and emitted by sorted `provider_id`.
3. Deterministic capability resolution: capability payload is projected from canonical metadata.
4. Deterministic selection: filtered candidates are selected by lexical ordering.

## Selection Inputs
`select_provider(...)` supports deterministic filtering over:
- `required_model`
- `require_streaming`
- `require_batch`
- `persona_id`
- `governance_envelope`

## Adapter Resolution
Adapters are referenced by:
- `adapter.entrypoint`: `module.path:AttributeName`

The registry validates that the instantiated adapter exposes:
- `invoke(request, context=None)`
- `adapter_metadata()`
- `capability_mapping()`

## Implementation References
- `chorais/x10/providers/schema.py`
- `chorais/x10/providers/registry.py`
- `chorais/x10/providers/adapter_interface.py`
