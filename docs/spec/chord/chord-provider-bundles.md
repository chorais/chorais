# Chord Provider Bundles (X.10.1)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Provider Registry](./chord-provider-registry.md)
- [Provider Capabilities](./chord-provider-capabilities.md)

## Bundle Layout
Each bundle lives in a dedicated folder with a single metadata file:

```text
chorais/x10/providers/bundles/
  echo_basic/
    provider.json
  upper_ops/
    provider.json
```

## Required Bundle Sections
Each `provider.json` declares:
1. Identity: `provider_id`, `display_name`, `version`
2. Capabilities: supported models and capability flags
3. Persona compatibility: allowed persona identifiers
4. Governance compatibility: supported governance envelope identifiers
5. Adapter reference: module entrypoint and adapter metadata

## Example Bundle (Echo)

```json
{
  "schema_version": "x10.provider.v1",
  "provider_id": "echo-basic",
  "display_name": "Echo Basic",
  "version": "1.0.0",
  "metadata": {"owner": "chorais-x10", "tier": "example"},
  "capabilities": {
    "supports_streaming": false,
    "supports_batch": false,
    "supports_tools": false,
    "supports_vision": false,
    "supported_models": ["echo-v1"],
    "metadata": {"family": "echo"}
  },
  "persona_compatibility": {"allowed_personas": ["initiator", "analyst"]},
  "governance_compatibility": {"supported_envelopes": ["baseline", "strict"]},
  "adapter": {
    "entrypoint": "ensemble.providers.adapters:EchoProviderAdapter",
    "metadata": {"adapter_id": "echo-basic-adapter"}
  }
}
```

## Example Bundle (Upper Ops)
- Metadata file: `chorais/x10/providers/bundles/upper_ops/provider.json`
- Adapter: `ensemble.providers.adapters:UpperOpsProviderAdapter`
- Distinctive capabilities: streaming, batch, and tools support

## Compatibility Validation
Bundle loading validates:
- Structural metadata integrity
- Non-empty capability model declarations
- Persona compatibility declarations
- Governance envelope compatibility declarations
- Adapter reference shape
