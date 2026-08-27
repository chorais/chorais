# Release v1.0: Sutarti Scena-IR Integration Implementation

## Scope
- Lane: sutarti
- Tranche: sutarti.scena-ir.implementation.integration
- Theme: implementation
- Semantic Name: scena-ir.implementation.integration

This tranche implements deterministic scena<->IR invocation integration with compatibility validation, safety and verification enforcement, envelope identity contracts, engine route integration, and telemetry.

## Deliverables

1. Scena->IR invocation rules
- File: sutarti/scena_ir/invocation_rules.py
- Deterministic validation of scena->IR target, start-node, and transition safety.

2. IR->Scena invocation rules
- File: sutarti/scena_ir/return_rules.py
- Deterministic validation of IR->scena target, start-node, and transition safety.

3. Scena-IR compatibility validation
- File: sutarti/scena_ir/validation.py
- Contract capability/constraint compatibility and metadata visibility compatibility checks.

4. Scena-IR safety rules
- File: sutarti/scena_ir/safety.py
- Fail-closed scanning for unsafe tokens and unsafe payload/transition metadata.

5. Scena-IR verification rules
- File: sutarti/scena_ir/verification.py
- Request, metadata, and envelope verification with deterministic hash checking.

6. Scena-IR execution envelopes
- File: sutarti/scena_ir/envelopes.py
- Canonical envelopes containing:
  - scena_id
  - ir_id
  - scena_metadata
  - ir_metadata
  - scena_transition_metadata
  - ir_transform_metadata
  - envelope_hash

7. Scena integration
- File: sutarti/scena/execution_adapter.py
- scena->IR validation and envelope construction integrated into IR request path.
- scena envelope metadata now carries scena-ir integration metadata.
- Envelope identity recomputation preserved.

8. IR integration
- File: sutarti/ir/mapping_scena.py
- IR scena-call mapping validates IR->scena invocation via scena_ir runtime.
- scena registry availability enforced.
- scena-ir integration envelope injected into mapping metadata.
- Scena-origin errors are wrapped into deterministic IRMappingError envelopes.

9. Engine integration
- Files:
  - sutarti/engine/runtime/state.py
  - sutarti/engine/runtime/engine.py
- scena_ir runtime loaded during bootstrap.
- Added deterministic routes:
  - scena_to_ir_execution
  - ir_to_scena_execution
- Routes reuse existing execution orchestration path and do not create a parallel runtime.

10. Scena-IR telemetry
- Files:
  - sutarti/scena_ir/runtime.py
  - sutarti/engine/telemetry/runtime.py
- Added emit_scena_ir_event helper.
- Emits invocation, compatibility, safety, verification, envelope, and error events.

11. Golden/Dark/Fastlane tests
- Files:
  - tests/golden/test_sutarti_scena_ir_integration_golden.py
  - tests/unit/test_sutarti_scena_ir_integration_dark.py
  - tests/fastlane/test_sutarti_scena_ir_integration_fastlane.py
- Coverage includes bidirectional invocation, compatibility/safety/verification, envelope identity, telemetry, scena graph integration, and IR transform integration route behavior.

## Determinism & Governance Guarantees
- No nondeterministic transitions accepted in integration rules.
- No safety or verification bypass.
- No parallel execution path introduced.
- Envelope identity recomputation preserved after metadata mutation.
- Existing bootstrap and transforms surfaces remain integrated and covered by targeted regressions.
