# Chord Persona Bundles (X.10.2)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Persona Registry](./chord-persona-registry.md)
- [Persona Capabilities](./chord-persona-capabilities.md)

## Bundle Layout
Persona bundles are stored under:

```text
chorais/x10/personas/bundles/
  analyst_core/
    persona.json
  operator_guard/
    persona.json
```

## Required Bundle Sections
Each `persona.json` includes:
1. Identity: `persona_id`, `description`, `version`
2. Metadata: authorship and tags metadata map
3. Capabilities: decision styles, tool affinities, interaction modes
4. Governance compatibility: supported envelopes
5. Provider compatibility: supported providers
6. Adapter reference: optional module entrypoint and adapter metadata

## Example Bundle (Analyst Core)

```json
{
  "schema_version": "x10.persona.v1",
  "persona_id": "analyst-core",
  "description": "Analytical persona focused on evidence-driven decomposition.",
  "version": "1.0.0",
  "metadata": {"author": "chorais-x10", "tags": ["analysis", "structured", "audit"]},
  "capabilities": {
    "decision_styles": ["deliberative", "comparative"],
    "tool_affinities": ["registry", "validation"],
    "interaction_modes": ["concise", "evidence-first"],
    "metadata": {"profile": "analyst"}
  },
  "governance_compatibility": {"supported_envelopes": ["baseline", "strict"]},
  "provider_compatibility": {"supported_providers": ["echo-basic", "upper-ops"]},
  "adapter": {
    "entrypoint": "ensemble.personas.adapters:AnalystPersonaAdapter",
    "metadata": {"adapter_id": "analyst-core-adapter"}
  }
}
```

## Example Bundle (Operator Guard)
- Metadata file: `chorais/x10/personas/bundles/operator_guard/persona.json`
- Adapter: `ensemble.personas.adapters:OperatorPersonaAdapter`
- Compatibility focus: strict governance envelope and `upper-ops` provider

## Validation Rules
Bundle loading enforces:
- structural metadata validity
- non-empty capability declarations
- governance compatibility declarations
- provider compatibility declarations
- valid optional adapter references
