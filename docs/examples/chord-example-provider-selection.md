# Example: Provider Selection Workflow

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/providers/provider_selection_workflow/source.chord`

This example demonstrates:
- deterministic provider registry load order
- capability-based provider selection
- stable lexical tie-breaking for selected provider IDs

Expected ecosystem checks:
- `ProviderRegistryX101.list_provider_ids()` is deterministic
- `select_provider(...)` returns stable selection for equivalent constraints

See also:
- [Provider Registry (X.10.1)](../chord-provider-registry.md)
