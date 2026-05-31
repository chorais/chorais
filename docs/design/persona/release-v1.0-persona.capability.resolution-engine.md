# Release v1.0 persona.capability.resolution-engine Contract

Category: Persona Lane Macro-Tranche Design + Implementation
Branch: persona
Tranche: persona.capability.resolution-engine
Theme: capability
Semantic Name: resolution-engine
Status: Implemented (Contract + Engine)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Persona Layer Architecture Diagram
- Persona Layer Semantic Integrity Suite (SIDAS-P)
- Path-persona Overview
- docs/design/persona/release-v1.0-persona.routing.contract-definition.md
- docs/design/language/release-v1.0-c.language.contract-definition.md
- docs/design/compiler/release-v1.0-c.compiler.contract-alignment.md
- docs/design/compiler/release-v1.0-c.safety.semantic-enforcement.md

## 1. Scope and Non-Goals

This tranche defines and implements deterministic capability inference and capability resolution for persona-layer semantic surfaces and compiler-facing metadata bindings.

This tranche does not modify:
- scena syntax
- scena semantics
- IR v2 schema
- EffectiveIR v2 schema
- persona routing semantics
- evaluator/provider execution logic
- runtime-only constructs

## 2. Capability Model

### 2.1 Identity Surfaces

Capability identity is represented by:
- capability_id
- capability_version
- family_id
- namespace
- source

Identity invariants:
- capability_id must be non-empty for resolved capabilities
- source tracks provenance (lineage/inference surface)
- identity serialization is canonical and deterministic

### 2.2 Metadata Surfaces

Capability metadata keys:
- capability.resolved_count
- capability.resolved_ids
- capability.selection_profile
- capability.provider_candidates
- capability.binding_profile

Lineage metadata keys:
- lineage.root_persona_id
- lineage.resolved_persona_id
- lineage.persona_path
- lineage.edge_path
- lineage.lineage_digest

Metadata invariants:
- keys are canonical-sorted
- merge behavior is deterministic (map recursive lexical merge)
- metadata is preserved from persona node metadata and routing edge metadata deltas

### 2.3 Lineage Surfaces

Capability lineage includes:
- root_persona_id
- resolved_persona_id
- persona_path
- edge_path
- capability_path
- lineage_digest

Lineage invariants:
- lineage_digest is stable for equivalent persona path + edge path + capability path
- persona_path and edge_path preserve routing order
- capability_path is canonical-sorted

### 2.4 Inheritance and Override Rules

Deterministic inheritance order:
1. source persona node capabilities
2. selected routing edge capability_add/capability_remove deltas
3. target persona node capabilities for each resolved route hop
4. inferred capability surfaces

Override rules:
- explicit capability_remove on selected edge removes inherited capability before target-node merge
- inferred capabilities are additive only

## 3. Capability Inference Rules

Inference surfaces and deterministic extraction rules:
- persona metadata
  - persona.capability.capability_id or persona.capability.capabilities
- scena invocation metadata
  - invocation.capability_id
  - fallback deterministic synthetic id: kind.target
- IR v2
  - ir_v2.capability.capability_id
  - IR invocation nodes synthesized as kind.target
- EffectiveIR v2
  - effective_ir_v2.capability.capability_id
  - effective_ir_v2.metadata.extra.distributed.capability_hints
- distributed metadata surfaces
  - capability_hints
  - required_capabilities
  - lineage_capabilities

Inference guarantees:
- deterministic dedupe by (capability_id, source, evidence)
- deterministic ordering by (capability_id, source, evidence)
- metadata-consistent and statically enforceable inputs

## 4. Capability Resolution Rules

Resolution algorithm:
1. Build deterministic active edge order by (precedence, to_persona_id, edge_id).
2. Start at source persona node.
3. Evaluate edge match_all predicates against context metadata.
4. Select first passing edge per routing contract semantics.
5. Apply capability inheritance/override and metadata propagation per hop.
6. Append inferred capabilities.
7. Canonical-sort resolved capabilities.
8. Emit lineage digest and resolved metadata envelope.

Resolution guarantees:
- deterministic
- metadata-preserving
- lineage-preserving
- distributed-safe via preserved lineage and metadata surfaces

## 5. Capability Determinism Surfaces

Determinism surfaces:
- deterministic capability selection per routing edge precedence
- deterministic capability ordering (lexical canonical ordering)
- deterministic inheritance and edge override application
- deterministic metadata merges
- deterministic capability -> persona binding envelopes

Static enforceability preconditions:
- predicate evaluation is pure data matching (match_all)
- no time/random/process-dependent keys
- no external I/O in inference or resolution

Safety alignment:
- emitted binding metadata and deterministic ordering are directly consumable by persona safety semantic enforcement checks

## 6. Capability Metadata Surfaces

Required metadata surfaces:
- capability metadata namespace (resolved ids/count/profile)
- lineage metadata namespace (root/resolved/path/digest)
- routing-propagated metadata from persona/edge surfaces

Compatibility:
- scena compatibility via invocation binding metadata and deterministic capability ids
- IR v2 compatibility via capability envelope (capability_id/provider_candidates) and metadata.extra lineage surfaces
- persona routing compatibility via preserved persona_path/edge_path and route-derived metadata deltas

## 7. Capability -> Persona Binding

Binding rules:
- resolved capability set binds to resolved persona id
- lineage digest binds into persona capability envelope
- metadata map includes deterministic resolved ids and lineage surfaces

Binding invariants:
- deterministic capability order
- lineage-preserving persona binding metadata
- metadata-preserving merge behavior

## 8. Capability -> Scena Binding

Binding rules:
- each invocation is deterministically bound by invocation_id order
- explicit invocation capability_id wins
- fallback: kind.target if available in resolved capabilities
- final fallback: first resolved capability id

Binding invariants:
- deterministic invocation ordering
- metadata-preserving lineage digest propagation
- scena-safe capability mapping without syntax/semantic mutation

## 9. Capability -> IR v2 and EffectiveIR v2 Binding

Binding rules:
- capability envelope emits capability_id and provider_candidates
- capability_id precedence for binding:
  1. effective_ir_v2.capability.capability_id
  2. ir_v2.capability.capability_id
  3. first resolved capability id
- provider_candidates precedence:
  1. effective_ir_v2.provider_candidates
  2. ir_v2.provider_candidates

Additional IR metadata surfaces:
- extra.lineage
- extra.capability_resolution

Binding invariants:
- deterministic ordering and stable metadata keys
- metadata-preserving lineage propagation
- IR v2 compatible metadata-only enrichment

## 10. Capability Resolution Engine Implementation

Implementation artifact:
- chorais/persona/capability_resolution.py

Primary API:
- PersonaCapabilityResolutionEngine.infer_capabilities(...)
- PersonaCapabilityResolutionEngine.resolve_capabilities(...)
- PersonaCapabilityResolutionEngine.build_bindings(...)
- PersonaCapabilityResolutionEngine.resolve(...)

Primary model surfaces:
- PersonaRoutingGraph, PersonaRouteNode, PersonaRouteEdge
- CapabilityIdentity, CapabilityLineage, CapabilityRecord
- CapabilityInference, CapabilityResolution, CapabilityBindings

Behavioral guarantees:
- deterministic inference and dedupe
- deterministic routing-aware resolution
- deterministic persona/scena/IR binding envelopes
- lineage and metadata preservation across all binding surfaces

## 11. Static Analysis Preconditions for persona.safety.semantic-enforcement

Required preconditions:
- graph integrity: source node exists, edge endpoints valid, no implicit cycles
- deterministic edge ordering and pure predicate matching
- canonical capability ordering and deterministic merges
- lineage digest reproducibility
- binding envelopes include required capability and lineage metadata surfaces

Recommended deterministic diagnostic families:
- E-PRC-CAPABILITY
- E-PRC-INFERENCE
- E-PRC-RESOLUTION
- E-PRC-DET
- E-PRC-METADATA
- E-PRC-BIND

## 12. Verification

Targeted implementation verification:
- tests/unit/test_persona_capability_resolution_engine.py
- result: 3 passed
