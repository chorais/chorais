# Onboarding Example 3: Scena Library Workflow

This example mirrors a scena-library two-stage handoff pattern with deterministic topology.

The source stage is an anchored tool stage (`stage Source: tool`) invoking the registered
production tool `chunk` with schema-valid arguments (`text`, `max_chars`) and an explicit
provider hint (`provider_id: "provider.default"`).

Runtime expectation: in the default CLI posture the deterministic governed refusal
`runtime.binding.provider_not_found` is emitted (fail-closed, zero provider calls) because
registry-tool provider binding is not yet authorable through the production CLI grammar
(successor obligation RC-WS5A-TOOL-BINDING-01).

Commands:
- `chord fmt ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord lint ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord explain ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord graph ensemble/onboarding/examples/example3_scena_library/input.chord`

What to verify:
- deterministic `Source -> Sink` graph edge
- deterministic canonical scena output
- deterministic fail-closed governed refusal `runtime.binding.provider_not_found` at runtime
  (no tool execution, no provider calls) in the default CLI posture
