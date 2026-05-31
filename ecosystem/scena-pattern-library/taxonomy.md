# Scena Pattern Taxonomy

## Category Model

- Dialogue orchestration: conversational
- Knowledge grounding: retrieval
- Deliberation control: planning
- Role separation: multi-persona
- External actioning: tool-use and provider-integrated
- Coordinated autonomy: multi-agent
- Reliability and observability: replay-debug and error-handling
- Decision logic: branching

## Composition Topology

1. Select a base category template.
2. Add persona/capability/provider bindings.
3. Add branching and error-handling overlays.
4. Add replay-debug hooks for inspection.
5. Validate determinism and governance alignment.

## Determinism Rules

- lexical file ordering for discovery
- stable metadata headings in pattern documents
- explicit stage names and transitions in templates
- no non-deterministic placeholders without declaration
