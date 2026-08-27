# Sutarti Delegation Strict Mode

## Purpose

Define deterministic strict/permissive delegation enforcement for Chorais-first execution, governance, and identity/replay elevation.

## Modes

- strict:
  - delegation failures are fail-closed
  - structured delegation errors are raised
  - no silent fallback is allowed
- permissive:
  - delegation failures emit warning + telemetry
  - local fallback remains available for compatibility

## Required Delegation Order

1. execution delegation:
   - persona -> Chorais ExecutionEngine.execute_persona
   - scena -> Chorais ExecutionEngine.execute_scena
   - ir -> strict placeholder failure until dedicated IR delegation tranche
2. governance delegation:
   - registry lookup -> Chorais RuntimeRegistryHub.get_entry first
3. identity/replay delegation:
   - prefer chorais_identity_hash for envelope identity/signatures
   - strict mode requires Chorais identity + replay metadata

## Telemetry Events

- delegation.attempt
- delegation.success
- delegation.failure
- governance.delegation.failure
- identity.delegation.failure
- replay.delegation.failure

Each event includes correlation IDs for distributed multi-hop traceability.

## Diagnostics

Structured failure envelopes must include:
- deterministic error code
- delegation target component
- request lineage context
- delegation mode (strict or permissive)
- original upstream error summary
