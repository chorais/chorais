# Pipe Execution Contract - Design Contract (X.13.3)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define deterministic execution semantics for canonical pipes in Pipes Pack v1.

## 2. Execution Lifecycle
Canonical lifecycle phases:
1. Admission
2. Input normalization
3. Execution
4. Output normalization
5. Metadata attachment
6. Result emission

Lifecycle requirements:
- Phases execute in fixed order.
- Phase boundaries are deterministic and observable through canonical metadata surfaces.
- No hidden mutation outside declared output and metadata channels.

## 3. Input/Output Contract
Input contract:
- Input must be JSON-serializable or mappable into JSON-serializable canonical payload.
- Input schema expectations are declared in pipe metadata.

Output contract:
- Output must be JSON-serializable.
- Output shape must be deterministic for equivalent inputs and metadata.
- Output must not include runtime-only internal objects.

## 4. Error Propagation Rules
- Errors are explicit and non-silent.
- Error surfaces must include deterministic code, message, and contextual details.
- Errors in one pipe step must not be masked by downstream steps.
- Error payloads must be JSON-serializable.

## 5. Metadata Propagation Rules
- Execution may append metadata under declared extension fields only.
- Metadata propagation must preserve identity-relevant inputs unchanged.
- Propagated metadata must not overwrite protected identity fields.
- Provenance continuity is required across pipe phase boundaries.

## 6. Deterministic Behavior Requirements
- Equivalent input + equivalent metadata => equivalent output + equivalent execution metadata.
- Ordering of deterministic collections is fixed.
- Canonical serialization assumptions must be stable across runs.
- No dependency on wall-clock timestamps for semantic outputs.

## 7. Replay Sealing Metadata Injection Rules
- Pipe execution contributes to replay sealing via deterministic registry and envelope identity surfaces.
- Replay sealing metadata injection must include:
  - canonical pipe identity state
  - deterministic execution envelope contribution
  - provenance linkage sufficient for replay-time equivalence checks
- Divergence between sealed and replay-time pipe identity/execution surfaces is a block condition.

## 8. Contract Interaction Points
- Uses metadata schema from pipe-metadata-schema.md.
- Uses governance constraints from pipe-governance-contract.md.
- Uses protected-core identity model as authoritative identity boundary.

## 9. Non-Implementation Clause
This contract defines execution semantics only. It does not prescribe runtime adapter code, evaluator code, or engine implementation details.
