# Scena Overview

Scena is the execution-facing orchestration unit in Chord.

Pipeline:
1. Parse Chord to AST.
2. Build `ScenaIR` as part of file IR.
3. Validate IR and scena constraints.
4. Build `ScenaEffectiveIR` via reference/materialization passes.
5. Convert to semantic scena model and execute in runtime.

Scena sections include:
- resources
- providers
- memory
- safety
- ingress
- allow/deny
- registry
- run
- stages (invocations and transitions)
- metadata/governance/compatibility

Execution model:
- A scena has stages.
- Stages contain ordered invocations.
- Transitions route control (`goto`, `when`, `on_error`).
- Runtime executes invocation envelopes through `DefaultToolInvoker`.
