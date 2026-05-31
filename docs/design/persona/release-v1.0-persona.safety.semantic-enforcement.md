# Release v1.0 persona.safety.semantic-enforcement Contract

Category: Persona Lane Macro-Tranche Implementation
Branch: persona
Tranche: persona.safety.semantic-enforcement
Theme: safety
Semantic Name: semantic-enforcement
Status: Implemented
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Persona Layer Architecture Diagram
- Persona Layer Semantic Integrity Suite (SIDAS-P)
- Path-persona Overview
- docs/design/persona/release-v1.0-persona.routing.contract-definition.md
- docs/design/persona/release-v1.0-persona.capability.resolution-engine.md
- docs/design/language/release-v1.0-c.language.contract-definition.md
- docs/design/compiler/release-v1.0-c.compiler.contract-alignment.md
- docs/design/compiler/release-v1.0-c.safety.semantic-enforcement.md

## 1. Scope and Non-Goals

This tranche implements deterministic static safety enforcement over persona routing and capability resolution surfaces.

This tranche does not modify:
- scena syntax or semantics
- IR v2 or EffectiveIR v2 schema/contracts
- persona routing semantics
- capability resolution semantics
- evaluator/provider runtime logic
- runtime-only constructs

## 2. Persona Routing Static Analysis Rules

Implemented static routing analysis checks:
- unreachable persona nodes from source persona id
- unreachable active routing edges
- invalid routing edge source/target references
- duplicate node ids and duplicate edge ids
- lineage reference validity against declared node/edge sets
- invalid lineage chain shape (empty, root mismatch, resolved mismatch, cycle)
- routing metadata map-order determinism on routing predicates/deltas

Contract alignment:
- deterministic edge traversal ordering by (precedence, to_persona_id, edge_id)
- metadata-aware and lineage-aware routing checks
- compatible with persona.routing.contract-definition invariants

## 3. Capability Resolution Static Analysis Rules

Implemented capability static analysis checks:
- invalid capability inference (empty ids, duplicate inference tuples)
- invalid capability resolution (empty/duplicate resolved ids, precedence/index mismatch)
- invalid capability lineage digest reproducibility
- invalid capability metadata mirrors (resolved_count/resolved_ids/lineage_digest mismatches)
- invalid capability -> persona binding
- invalid capability -> scena binding
- invalid capability -> IR v2 binding

Contract alignment:
- deterministic capability ordering and lineage checks
- metadata-consistent and resolution-contract-aware checks
- compatible with persona.capability.resolution-engine outputs

## 4. Persona/Capability Compatibility Enforcement Rules

Implemented deterministic compatibility checks:
- capability-bearing persona nodes require persona metadata domain
- forbidden persona/capability combinations are rejected
- binding capability ids must originate from resolved capabilities or declared IR capability surfaces
- invocation capability bindings must map to resolution outputs

Compatibility properties:
- deterministic
- statically enforceable
- metadata-preserving

## 5. Persona Metadata Enforcement Rules

Implemented metadata enforcement checks:
- node metadata shape must be mapping
- recursive metadata map-order determinism checks on:
  - resolution.metadata
  - bindings.persona_binding
  - bindings.scena_binding
  - bindings.ir_v2_binding
- capability and lineage metadata invariants in resolution envelope

Metadata compatibility:
- scena metadata surfaces via invocation binding checks
- IR metadata surfaces via ir_v2_binding capability/extra checks

## 6. Persona Determinism Enforcement Rules

Implemented determinism checks:
- canonical resolved capability ordering
- deterministic capability precedence index mapping
- deterministic scena invocation binding ordering by invocation_id
- deterministic provider_candidates uniqueness and sorting
- deterministic lineage digest recomputation checks
- deterministic diagnostic ordering and report digest generation

Determinism properties:
- statically enforceable
- compatible with persona routing and capability contracts

## 7. Distributed Persona Safety Enforcement Rules

Implemented distributed safety checks:
- required distributed keys:
  - partition_key
  - lease_key
  - commit_key
  - reconcile_key
  - replay_collector
- cross-node consistency between IR v2 and EffectiveIR v2 distributed keys
- distributed lineage consistency between resolution and IR binding lineage surfaces
- distributed persona -> scena -> IR consistency via lineage digest continuity

## 8. Diagnostic Surfaces

Implementation surface:
- chorais/persona/semantic_enforcement.py

Diagnostic models:
- PersonaSemanticDiagnostic
  - code
  - family
  - severity
  - surface
  - path
  - message
  - metadata (sorted-key deterministic map)
- PersonaSemanticEnforcementReport
  - diagnostics (deterministically ordered)
  - grouped (deterministic family ordering)
  - summary (counts + deterministic digest)

Diagnostic families:
- E-PSAF-ROUTING
- E-PSAF-LINEAGE
- E-PSAF-CAPABILITY
- E-PSAF-COMPAT
- E-PSAF-METADATA
- E-PSAF-DET
- E-PSAF-DIST
- E-PSAF-BIND

Determinism guarantees:
- stable code/family/path/message ordering
- stable grouped family ordering
- stable report digest for equivalent inputs across runs/machines

## 9. Preconditions for persona.verification.golden-dark-fastlane

Verification preconditions emitted by this tranche:
- deterministic routing and capability diagnostics are machine-readable
- distributed safety invariants are statically checkable
- binding envelopes are validated for persona/scena/IR compatibility
- deterministic diagnostics are grouped and digest-sealed for repeat-run equivalence

## 10. Published Artifacts and Verification

Code:
- chorais/persona/semantic_enforcement.py
- chorais/persona/__init__.py

Tests:
- tests/unit/test_persona_semantic_enforcement.py

Targeted validation:
- pytest -q tests/unit/test_persona_semantic_enforcement.py tests/unit/test_persona_capability_resolution_engine.py
- result: 7 passed
