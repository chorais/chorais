# Chord Provider Capabilities (X.10.1)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Provider Registry](./chord-provider-registry.md)
- [Provider Bundles](./chord-provider-bundles.md)

## Capability Model
The provider capability declaration schema:

- `supports_streaming`: boolean
- `supports_batch`: boolean
- `supports_tools`: boolean
- `supports_vision`: boolean
- `supported_models`: non-empty list of model identifiers
- `metadata`: deterministic capability metadata map

## Persona Compatibility Model
- `persona_compatibility.allowed_personas`: non-empty list of persona identifiers accepted by the provider bundle.

## Governance Compatibility Model
- `governance_compatibility.supported_envelopes`: non-empty list of governance envelope identifiers accepted by the provider bundle.

## Adapter Interface Model
X.10 provider adapters expose:
1. `invoke(request, context=None) -> ProviderResponse`
2. `adapter_metadata() -> mapping`
3. `capability_mapping() -> mapping`

Canonical interface reference:
- `chorais/x10/providers/adapter_interface.py`

## Deterministic Capability Resolution
The registry resolves capabilities from loaded metadata and returns a stable dictionary projection.

## Invocation Example

```python
from chorais.providers.models import ProviderRequest, ProviderSignal
from ensemble.providers import AdapterInvocationContext, ProviderRegistryX101

registry = ProviderRegistryX101()
registry.load()

request = ProviderRequest(
    provider_name="echo-basic",
    model_name="echo-v1",
    signal=ProviderSignal(text="hello"),
)

response = registry.invoke(
    "echo-basic",
    request,
    context=AdapterInvocationContext(request_id="demo-1"),
)

assert response.output_text == "echo:hello"
```
