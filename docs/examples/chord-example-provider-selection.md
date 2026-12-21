# Example: Provider Selection Workflow

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/providers/provider_selection_workflow/source.chord`

This example demonstrates:
- deterministic provider registry load order
- capability-based provider selection
- stable lexical tie-breaking for selected provider IDs
- anchored tool stages (`stage X: tool` with `llm_generate` and explicit provider hints)

Expected ecosystem checks:
- `ProviderRegistryX101.list_provider_ids()` is deterministic
- `select_provider(...)` returns stable selection for equivalent constraints
- runtime fails closed with the governed refusal `runtime.binding.provider_not_found` in the
  default CLI posture (zero provider calls; successor obligation RC-WS5A-TOOL-BINDING-01)

See also:
- [Provider Registry (X.10.1)](../chord-provider-registry.md)
