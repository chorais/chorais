# X.8.2.J — Evaluator Diagnostic Domain & Error Model

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.2.G, X.8.2.H, X.8.2.I, X.8.1.K, X.8.1.L, X.8.1.M, X.8.1.N, ADR-0058

## Objective
Define and implement the canonical evaluator diagnostic language across the full X.8.2 framework:
- diagnostic object schema
- evaluator-specific diagnostic domains
- severity model
- provenance model
- code namespace rules
- pipeline propagation semantics
- deterministic ordering and hash-stability guarantees

## GC Implementation Requirement
GC must implement this ticket at code level by delivering:
- canonical domain namespace enforcement for all evaluator diagnostics
- deterministic provenance payload model for diagnostics
- code format and evaluator-domain consistency validation
- deterministic canonical serialization for diagnostics in evaluator results
- pipeline propagation behavior that preserves order, severity, and provenance
- unit/integration test coverage for domain correctness, propagation, and determinism

Reference implementation:
- [chorais/execution/evaluators/contract.py](../../chorais/execution/evaluators/contract.py)
- [tests/unit/test_evaluator_diagnostics_x82j.py](../../tests/unit/test_evaluator_diagnostics_x82j.py)

## Scope
In scope:
- diagnostic object structure and provenance
- evaluator namespaces and code prefix constraints
- severity semantics and deterministic serialization
- pipeline propagation ordering guarantees
- evaluator diagnostic integration behavior for all X.8.2 evaluators

Out of scope:
- evaluator policy rule authoring
- evaluator execution ordering rules (X.8.2.B)
- runtime hub integration wiring details (X.8.2.I)
- scena lifecycle semantic definition

## Canonical Diagnostic Schema
All evaluator diagnostics conform to the canonical model:

```python
@dataclass(frozen=True, slots=True)
class EvaluatorDiagnostic:
    code: str
    severity: EvaluatorSeverity
    evaluator_name: str
    message: str
    boundary: str
    category: str
    entry_id: str
    details: Mapping[str, Any]
    provenance: DiagnosticProvenance
```

Canonical provenance payload:

```python
@dataclass(frozen=True, slots=True)
class DiagnosticProvenance:
    workspace_id: str | None
    scena_id: str | None
    registry_entry_id: str | None
    federated_node_id: str | None
    posture: str | None
    trust_level: str | None
```

## Diagnostic Domains
Canonical evaluator diagnostic domains:
- Governance: `X7Gxx`
- Security: `X7Sxx`
- Precedence: `X7Pxx`
- Federation: `X7Fxx`
- Compatibility: `X7CPxx`
- Replay Sealing: `X7Rxx`

Compatibility note:
- Domain validation is case-insensitive on input but canonicalized to uppercase output.

## Severity Semantics
Canonical severities:
- `INFO`
- `WARN`
- `ERROR`
- `BLOCK`

Behavior contract:
- `BLOCK` indicates hard-stop violation semantics
- `ERROR` indicates malformed/failing inputs but does not force pipeline stop unless evaluator returns `allowed=False`
- `WARN` and `INFO` are non-blocking

## Code Structure Rules
Codes follow:
- `X7<Domain><NN>`
- `<Domain>` in `{G, S, P, F, CP, R}`
- `<NN>` is two digits

Validation guarantees:
- malformed codes are rejected
- evaluator-domain prefix mismatch is rejected
- blank diagnostic messages are rejected

## Propagation Rules
Pipeline behavior under X.8.2.B remains authoritative:
- diagnostics accumulate in evaluator execution order
- provenance and severity are preserved
- if evaluator returns `allowed=False`, pipeline stops and returns all diagnostics emitted so far
- if any `BLOCK` diagnostic is emitted, pipeline stops and returns all diagnostics emitted so far

## Determinism Requirements
Diagnostics are deterministic by contract:
- stable normalized code and evaluator name
- stable provenance shape
- no nondeterministic fields required by schema
- deterministic serialization through `EvaluatorResult.canonical_payload()` and `EvaluatorResult.canonical_hash()`

## Integration Points
Diagnostics are emitted and propagated consistently across:
- registry entry resolution
- scena creation
- scena ingestion/materialization
- scena persistence/retrieval
- scena execution envelope
- replay sealing

## Tests
Required coverage includes:
- domain-prefix validation by evaluator
- malformed code rejection
- severity correctness
- provenance construction and preservation
- canonical payload inclusion of provenance
- canonical-hash stability under same inputs
- propagation ordering through evaluator pipeline

Reference tests:
- [tests/unit/test_evaluator_diagnostics_x82j.py](../../tests/unit/test_evaluator_diagnostics_x82j.py)
- [tests/unit/test_evaluator_contract_x82a.py](../../tests/unit/test_evaluator_contract_x82a.py)
- [tests/unit/test_evaluator_pipeline_x82b.py](../../tests/unit/test_evaluator_pipeline_x82b.py)

## Acceptance Criteria
X.8.2.J is complete when:
1. Canonical diagnostic schema is implemented in code.
2. Canonical provenance schema is implemented in code.
3. Evaluator domain namespaces are enforced.
4. Severity semantics are codified and tested.
5. Code format and evaluator-prefix consistency checks are enforced.
6. Pipeline propagation preserves diagnostic order and provenance.
7. Deterministic serialization and hashing include diagnostic provenance.
8. Unit and integration tests pass for X.8.2.J behavior.

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-i-evaluator-integration-with-runtime-registry-hub.md](x8-2-i-evaluator-integration-with-runtime-registry-hub.md)
- [chorais/execution/evaluators/contract.py](../../chorais/execution/evaluators/contract.py)
- [tests/unit/test_evaluator_diagnostics_x82j.py](../../tests/unit/test_evaluator_diagnostics_x82j.py)
