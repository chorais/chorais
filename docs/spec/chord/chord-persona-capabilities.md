# Chord Persona Capabilities (X.10.2)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Persona Registry](./chord-persona-registry.md)
- [Persona Bundles](./chord-persona-bundles.md)

## Capability Schema
Persona capability declaration contains:
- `decision_styles`: non-empty list of decision-style identifiers
- `tool_affinities`: non-empty list of tool-affinity identifiers
- `interaction_modes`: non-empty list of interaction-mode identifiers
- `metadata`: deterministic capability metadata map

## Governance Compatibility Schema
- `governance_compatibility.supported_envelopes`: non-empty list of supported governance envelope identifiers.

## Provider Compatibility Schema
- `provider_compatibility.supported_providers`: non-empty list of supported provider identifiers.

## Optional Adapter Interface
Persona adapters may expose:
1. `invoke(prompt, context=None) -> mapping`
2. `adapter_metadata() -> mapping`

Canonical adapter interface:
- `chorais/x10/personas/adapter_interface.py`

## Invocation Example

```python
from ensemble.personas import PersonaInvocationContext, PersonaRegistryX102

registry = PersonaRegistryX102()
registry.load()

response = registry.invoke(
    "analyst-core",
    "assess provider compatibility",
    context=PersonaInvocationContext(request_id="persona-demo-1"),
)

assert response["persona_id"] == "analyst-core"
```
