# Release v1.0: Sutarti Persona-Scena Integration Implementation

## Scope
- Lane: `sutarti`
- Tranche: `sutarti.persona-scena.implementation.integration`
- Theme: `implementation`
- Semantic Name: `persona-scena.implementation.integration`

This tranche implements deterministic persona<->scena invocation integration with fail-closed compatibility, safety, verification, envelope identity integrity, and engine route integration.

## Delivered Components

1. Persona->Scena invocation rules
- File: `sutarti/persona_scena/invocation_rules.py`
- Validates contract compatibility, target scena identity, deterministic start-node transitions, and rejects nondeterministic transition keys.

2. Scena->Persona invocation rules
- File: `sutarti/persona_scena/return_rules.py`
- Validates contract compatibility, target persona identity, deterministic persona entry steps, and rejects nondeterministic step ids.

3. Persona-Scena compatibility validation
- File: `sutarti/persona_scena/validation.py`
- Validates persona/scena capabilities and deterministic constraints.
- Validates persona and scena visibility metadata compatibility.

4. Persona-Scena safety
- File: `sutarti/persona_scena/safety.py`
- Enforces fail-closed token scanning for unsafe metadata/payload values.
- Enforces deterministic request structure for both directions.

5. Persona-Scena verification
- File: `sutarti/persona_scena/verification.py`
- Verifies persona->scena/scena->persona request shape.
- Verifies metadata mappings.
- Verifies deterministic envelope hash identity.

6. Persona-Scena execution envelopes
- File: `sutarti/persona_scena/envelopes.py`
- Produces canonical deterministic envelope including:
  - `persona_id`
  - `scena_id`
  - `persona_metadata`
  - `scena_metadata`
  - `persona_memory_metadata`
  - `scena_transition_metadata`
  - `envelope_hash`

7. Persona integration
- File: `sutarti/persona/execution_adapter.py`
- Applies persona->scena verification/compatibility/invocation/safety before scena dispatch.
- Injects persona-scena envelope metadata into persona execution envelope.
- Recomputes envelope identity (`envelope_id`, `claim_hash`, `signature`) after mutation.
- Propagates scena errors via deterministic persona error envelope path.

8. Scena integration
- File: `sutarti/scena/execution_adapter.py`
- Adds scena->persona proxy that enforces persona-scena runtime checks before persona invoke.
- Injects integration envelope in scena->persona result metadata.
- Preserves deterministic scena envelope identity recomputation path.

9. Engine integration
- Files:
  - `sutarti/engine/runtime/state.py`
  - `sutarti/engine/runtime/engine.py`
- Loads `persona_scena_runtime` during execution bootstrap.
- Adds deterministic routes:
  - `persona_to_scena_execution`
  - `scena_to_persona_execution`
- Keeps routing within existing execution path (`_execute_persona_aware`) and avoids parallel runtime bypass.

10. Telemetry integration
- Files:
  - `sutarti/persona_scena/runtime.py`
  - `sutarti/engine/telemetry/runtime.py`
- Emits deterministic persona-scena events for:
  - invocation validation
  - compatibility
  - safety
  - verification
  - envelope creation
  - integration errors

11. Golden / Dark / Fastlane tests
- Files:
  - `tests/golden/test_sutarti_persona_scena_integration_golden.py`
  - `tests/unit/test_sutarti_persona_scena_integration_dark.py`
  - `tests/fastlane/test_sutarti_persona_scena_integration_fastlane.py`
- Coverage includes bidirectional invocation, compatibility/safety/verification envelopes, telemetry assertions, engine route coverage, IR transform stub path, and deterministic failure cases.

## Determinism and Governance Notes
- No random/time/uuid-based transition or invocation acceptance.
- No safety or verification bypass in either direction.
- No parallel execution path introduced; all route execution remains under existing engine execution orchestration.
- Envelope identity is recomputed after metadata mutation in adapters.

## Output Summary Mapping
- 1-6: `sutarti/persona_scena/*`
- 7: `sutarti/persona/execution_adapter.py`
- 8: `sutarti/scena/execution_adapter.py`
- 9: `sutarti/engine/runtime/state.py`, `sutarti/engine/runtime/engine.py`
- 10: `sutarti/persona_scena/runtime.py`, `sutarti/engine/telemetry/runtime.py`
- 11: tests listed above
