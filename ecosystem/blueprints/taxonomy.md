# Blueprint Taxonomy

## Category Map

1. `scena/`: orchestration flow patterns.
2. `persona/`: identity and routing patterns.
3. `capability/`: capability composition and binding patterns.
4. `provider/`: provider declaration and mapping patterns.
5. `tests/`: deterministic test templates.
6. `project-templates/`: starter repository skeletons.
7. `examples/`: concrete composed projects.

## Relationship Rules

- Scena templates should reference persona, capability, and provider templates where relevant.
- Capability templates should declare persona-routing or provider-binding explicitly when used.
- Project templates should include at least one scena and one test artifact.
- Example projects should demonstrate end-to-end composition with docs and test files.

## Determinism Rules

- Template placeholders must be explicit and deterministic.
- No network fetch behavior in template content.
- Equivalent inputs produce equivalent scaffold outputs.
