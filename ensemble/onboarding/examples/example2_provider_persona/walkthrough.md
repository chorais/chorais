# Onboarding Example 2: Provider and Persona Workflow

This example demonstrates additive X.10 provider and persona workflow stages while staying frozen-compatible.

Each stage is an anchored tool stage (`stage X: tool`) invoking the registered production tool
`llm_generate` with an explicit provider hint (`provider_id: "provider.default"`). Provider and
persona *selection* remain registry/bundle-loader capabilities (`ensemble/providers`,
`ensemble/personas`); the tool stages demonstrate governed invocation carriage across a
provider→persona→execution stage chain.

Runtime expectation: in the default CLI posture each stage fails deterministically with the
governed refusal `runtime.binding.provider_not_found` (fail-closed, zero provider calls) because
registry-tool provider binding is not yet authorable through the production CLI grammar
(successor obligation RC-WS5A-TOOL-BINDING-01).

Commands:
- `chord fmt ensemble/onboarding/examples/example2_provider_persona/input.chord`
- `chord lint ensemble/onboarding/examples/example2_provider_persona/input.chord`
- `chord explain ensemble/onboarding/examples/example2_provider_persona/input.chord`
- `chord graph ensemble/onboarding/examples/example2_provider_persona/input.chord`

What to verify:
- deterministic stage graph across provider/persona workflow
- deterministic lowering and canonical scena output
- deterministic fail-closed governed refusal `runtime.binding.provider_not_found` at runtime
  (no tool execution, no provider calls) in the default CLI posture
