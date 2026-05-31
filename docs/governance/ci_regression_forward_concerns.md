# Restored from Fugue Archive

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Source: archive/fugue_docs/concerns/ci_regression_forward_concerns.md

# Cross-Task CI And Regression Concerns

Date created: 2026-03-30
Scope: Forward concerns and standing CI/regression constraints across Task X tickets.

## Standing Rule
No Task X.2 and onward ticket may be marked complete unless Task X.1 tests remain green.

## Enforcement Mechanism
- Gate script: scripts/check_x1_green_gate.sh
- CI helper integration: scripts/run_ci_checks.sh invokes the X.1 gate first.

## Task X.1 Gate Matrix
- Namespace integrity and dependency direction
- Runtime execution regression suite
- Expansion regression suite
- Emitter regression surface
- Minor to Major upgrade regression surface
- Minor profile semantics regression surface
- Stdlib regression surface
- Runtime diagnostics/execution regression surface
- Execution persona/cluster/assembly/engine regression surface

## How To Use During Future Tickets
1. Before marking any X.2+ ticket complete, run:
   - bash scripts/check_x1_green_gate.sh
2. For full repository confidence, run:
   - bash scripts/run_ci_checks.sh
3. Record results in the active ticket log in conversation_history.

## Open Forward Concerns
- Keep parser diagnostic output expectations stable where tests intentionally assert parser errors.
- Avoid introducing new chord to chorais dependency edges.
- Re-run X.1 gate after any change touching loader, emitters, expansion merge, runtime executors, or diagnostics.
