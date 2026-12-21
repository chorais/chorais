# Example: Language Basic Syntax

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/language/basic_syntax/source.chord`

This example demonstrates:
- profile + posture compatibility declaration
- assembly + chorus wiring
- deterministic two-stage scena with explicit goto
- anchored tool stage (`stage Start: tool`) invoking the registered production tool
  `llm_generate` with an explicit provider hint

Expected behavior:
- deterministic AST/IR/effective IR/canonical scena outputs
- deterministic runtime behaviour through the frozen pipeline: the anchored tool stage fails
  closed with the governed refusal `runtime.binding.provider_not_found` in the default CLI
  posture (zero tool execution, zero provider calls; registry-tool provider binding is not yet
  authorable through the production CLI grammar — successor obligation RC-WS5A-TOOL-BINDING-01)

See also:
- [Chord Language Spec](../chord-language-spec.md)
- [Chord Profiles and Postures](../chord-profiles-and-postures.md)
