# Example: Scena Template Two-Stage

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/scena_library/template_two_stage/source.chord`

This example demonstrates:
- two-stage deterministic handoff topology
- template-style expansion behavior represented as a concrete frozen-compatible source
- anchored tool stage (`stage Source: tool` with the registered `chunk` tool and explicit
  provider hint)
- expansion to lowering to canonicalisation stability

Expected ecosystem checks:
- deterministic template rendering in X.10.3 registry
- deterministic lowering/canonicalisation on resulting source
- runtime fails closed with the governed refusal `runtime.binding.provider_not_found` in the
  default CLI posture (zero provider calls; successor obligation RC-WS5A-TOOL-BINDING-01)

See also:
- [Scena Library (X.10.3)](../chord-scena-library.md)
