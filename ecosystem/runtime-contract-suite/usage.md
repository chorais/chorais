# Runtime Contract Suite Usage Guide

## Workflow

1. Select contract category for the boundary being validated.
2. Apply contract definitions, invariants, and metadata schema constraints.
3. Validate persona, provider, capability, and determinism invariants.
4. Validate error-handling and replay/debug contract semantics.
5. Run Prompt D checks and golden/dark/fastlane validation.

## Lifecycle Rules

- draft: contract proposal under review
- active: contract approved and governed
- deprecated: migration path documented and linked
- archived: historical contract references retained

## Boundaries

- No runtime, evaluator, compiler, or execution logic is implemented here.
- No code changes are made under chord or chorais.
- References remain link-only to canonical ecosystem and docs surfaces.

## Integration

- Scena patterns consume contract-safe routing and persona invariants.
- Provider catalogue aligns provider and capability binding expectations.
- Agent bundles ingest deterministic contract slices.
- Blueprints and publishing surfaces align governance and release gates.
- Docs-site automation ingests contract suite metadata references.
