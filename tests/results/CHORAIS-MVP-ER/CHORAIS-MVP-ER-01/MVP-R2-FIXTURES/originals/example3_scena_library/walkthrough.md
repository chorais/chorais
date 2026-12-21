# Onboarding Example 3: Scena Library Workflow

This example mirrors a scena-library two-stage handoff pattern with deterministic topology.

Commands:
- `chord fmt ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord lint ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord explain ensemble/onboarding/examples/example3_scena_library/input.chord`
- `chord graph ensemble/onboarding/examples/example3_scena_library/input.chord`

What to verify:
- deterministic `Source -> Sink` graph edge
- deterministic canonical scena output
