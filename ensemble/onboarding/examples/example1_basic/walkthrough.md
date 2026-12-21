# Onboarding Example 1: Language Basics

This example introduces the frozen Chord-to-runtime path using a two-stage scena.

The start stage is an anchored tool stage (`stage Start: tool`) invoking the registered
production tool `llm_generate` with an explicit provider hint (`provider_id: "provider.default"`).
Anchoring is the accepted authoring contract: a `tool` row inside an unanchored (composite)
stage is intentionally refused with `runtime.stage.invocations_unexecuted`.

Runtime expectation: in the default CLI posture the deterministic governed refusal
`runtime.binding.provider_not_found` is emitted because registry-tool provider binding is not
yet authorable through the production CLI grammar (successor obligation
RC-WS5A-TOOL-BINDING-01). The refusal is fail-closed and makes zero provider calls.

Commands:
- `chord fmt ensemble/onboarding/examples/example1_basic/input.chord`
- `chord lint ensemble/onboarding/examples/example1_basic/input.chord`
- `chord explain ensemble/onboarding/examples/example1_basic/input.chord`
- `chord graph ensemble/onboarding/examples/example1_basic/input.chord`

What to verify:
- deterministic transition `Start -> Done`
- deterministic canonical scena output
- deterministic fail-closed governed refusal `runtime.binding.provider_not_found` at runtime
  (no tool execution, no provider calls) in the default CLI posture
