# Example: Language Governance Transitions

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/language/governance_transitions/source.chord`

This example demonstrates:
- stage governance annotation with `@policy(strict)` on an anchored tool stage
- explicit deterministic transition graph using `goto` and `when`
- profile/posture compatibility in a frozen-compatible shape

Expected behavior:
- deterministic lowering and canonicalisation
- stable transition graph semantics
- deterministic fail-closed runtime: the anchored tool stages refuse with
  `runtime.binding.provider_not_found` in the default CLI posture (zero provider calls;
  successor obligation RC-WS5A-TOOL-BINDING-01)

See also:
- [Chord Governance Blocks](../chord-governance-blocks.md)
- [Chord Language Spec](../chord-language-spec.md)
