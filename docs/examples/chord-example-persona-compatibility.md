# Example: Persona Compatibility Workflow

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/personas/persona_compatibility_workflow/source.chord`

This example demonstrates:
- persona bundle discovery and compatibility checks
- deterministic persona selection based on decision style/provider/governance constraints
- anchored tool-stage flow (`stage X: tool` with `llm_generate` provider hints) in a
  frozen-compatible scena graph

Expected ecosystem checks:
- `PersonaRegistryX102.list_persona_ids()` is deterministic
- `select_persona(...)` returns stable selection for equivalent constraints
- runtime fails closed with the governed refusal `runtime.binding.provider_not_found` in the
  default CLI posture (zero provider calls; successor obligation RC-WS5A-TOOL-BINDING-01)

See also:
- [Persona Bundles (X.10.2)](../chord-persona-bundles.md)
