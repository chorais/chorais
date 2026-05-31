# Release v1.0 persona.routing.contract-definition Contract

Category: Persona Lane Macro-Tranche Design
Branch: persona
Tranche: persona.routing.contract-definition
Theme: routing
Semantic Name: contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Persona Layer Architecture Diagram
- Persona Layer Semantic Integrity Suite (SIDAS-P)
- Path-persona Overview (semantic successor to Path-C)
- docs/design/language/release-v1.0-c.language.contract-definition.md
- docs/design/compiler/release-v1.0-c.compiler.contract-alignment.md
- docs/design/compiler/release-v1.0-c.safety.semantic-enforcement.md

## 1. Scope and Non-Goals

This contract defines the complete deterministic routing contract for persona selection, lineage, metadata propagation, and binding surfaces consumed by scena, IR v2, EffectiveIR v2, and static safety analysis.

This tranche defines contract semantics only.

This tranche does not modify:
- scena syntax
- scena semantics
- IR v2 schema
- EffectiveIR v2 schema
- lowering/projection logic
- evaluator/provider runtime logic
- runtime-only constructs

## 2. Persona Routing Graph Model

### 2.1 Graph Entities

The persona routing graph G is defined as a typed directed graph:
- G = (N, E, R)
- N: persona nodes
- E: routing edges
- R: deterministic resolution function

Persona node contract (N):
- persona_id: canonical identifier (required, unique)
- persona_version: semantic version (required)
- identity_surface: canonical identity map
- lineage_surface: lineage vector map
- capability_surface: declared capability set
- metadata_surface: deterministic metadata map
- governance_surface: governance metadata map

Routing edge contract (E):
- edge_id: canonical deterministic id
- from_persona_id
- to_persona_id
- edge_kind: derive | compose | delegate | specialize
- match_predicate: deterministic metadata-aware predicate
- precedence: deterministic integer ordering key
- metadata_delta: metadata patch map
- capability_delta: capability patch set
- active: boolean

### 2.2 Routing Graph Invariants

Mandatory invariants:
- node ids are globally unique in graph scope
- every edge endpoint resolves to an existing node
- edge precedence is total-ordered per source node
- match predicates are pure and deterministic
- graph traversal order is stable for equivalent inputs
- metadata merge order is canonical and stable
- lineage vectors are append-only by route step

Acyclicity rule:
- default: graph is acyclic
- exception: explicit cycle-enabled domain requires:
  - cycle_allowlist marker
  - bounded max_hops
  - deterministic loop breaker key
- absent explicit cycle controls, any cycle is invalid

### 2.3 Deterministic Route Evaluation Order

Route evaluation for a source persona is deterministic:
1. Collect candidate outgoing edges with active=true.
2. Sort by tuple: (precedence asc, to_persona_id asc, edge_id asc).
3. Evaluate match_predicate in sorted order.
4. Select first passing edge unless routing_mode=multi_branch.
5. For multi_branch, select all passing edges in sorted order.

Tie behavior:
- ties are resolved by lexical compare of to_persona_id then edge_id
- no nondeterministic container iteration is allowed

## 3. Persona Identity, Lineage, and Inheritance

### 3.1 Identity Surfaces

Identity surface keys are contract-bound and immutable for a resolved persona:
- identity.persona_id
- identity.persona_version
- identity.family_id
- identity.namespace
- identity.origin

Identity invariants:
- persona_id/persona_version pair uniquely identifies node materialization
- family_id and namespace are required for distributed-safe resolution
- origin identifies declaration source and is immutable post-resolution

### 3.2 Lineage Vectors

Lineage is a deterministic vector of resolution hops:
- lineage.root_persona_id
- lineage.current_persona_id
- lineage.path: ordered list of persona ids
- lineage.edge_path: ordered list of edge ids
- lineage.depth: integer length(path)-1
- lineage.digest: canonical hash over path + edge_path + identity keys

Lineage invariants:
- root_persona_id equals first path element
- current_persona_id equals last path element
- edge_path length equals max(depth, 0)
- digest is stable for equivalent lineage inputs

### 3.3 Inheritance Rules

Inheritance applies in this deterministic order:
1. Base persona surface
2. Ancestor chain surfaces (oldest -> newest)
3. Current node local surface
4. Edge metadata_delta/capability_delta overlays for selected route

Inheritance classes:
- identity fields: non-overridable except namespace-compatible alias fields
- governance fields: override requires explicit override marker
- metadata fields: deep-merge with deterministic key ordering
- capabilities: additive by default; removal requires explicit deny entry

### 3.4 Override Rules

Override preconditions:
- override target key must exist in inherited surface, unless key is in allowed_extension_keys
- override action must declare reason code
- override conflict resolution is deterministic by ancestry depth then lexical key

Prohibited overrides:
- identity.persona_id
- identity.persona_version
- lineage.root_persona_id

### 3.5 Capability Inheritance Preconditions

Capability inheritance is valid only when:
- capability is declared in ancestor or local node
- capability is allowed by governance surface
- capability has compatible safety posture
- required provider compatibility markers are present

Invalid capability inheritance emits deterministic static violations.

## 4. Routing Semantics

### 4.1 Evaluation Semantics

Given input context C and source persona P0:
- compute ordered route candidates from P0
- evaluate deterministic predicates against C.metadata and C.capability_intent
- materialize selected persona Pn
- compute resolved persona envelope RP

Resolved persona envelope RP includes:
- resolved identity surface
- resolved lineage vector
- resolved metadata surface
- resolved governance/capability surfaces
- determinism proof keys (route_order_key, lineage_digest)

### 4.2 Metadata Propagation Semantics

Routing metadata propagation order:
1. source persona metadata
2. lineage cumulative metadata
3. selected edge metadata_delta
4. target persona metadata
5. input context routing metadata overlay (restricted keys only)

Propagation invariants:
- key ordering is canonical lexical
- merge strategy is key-type aware and deterministic
- collision behavior is fail-closed unless explicit merge_strategy exists

### 4.3 Distributed Safety Semantics

Distributed-safe routing requires these metadata keys:
- distributed.partition_key
- distributed.lease_key
- distributed.commit_key
- distributed.reconcile_key
- distributed.replay_collector

Routing outputs must preserve these keys unchanged unless explicit deterministic transform is declared in governance metadata.

## 5. Routing Metadata Surfaces

### 5.1 Canonical Routing Metadata Keys

Required routing metadata namespace:
- routing.route_id
- routing.route_order_key
- routing.route_mode
- routing.source_persona_id
- routing.resolved_persona_id
- routing.lineage_digest
- routing.lineage_depth
- routing.determinism_profile
- routing.metadata_profile

Optional but governed keys:
- routing.reason
- routing.hints
- routing.trace_tags

### 5.2 Metadata Invariants

- routing.route_id is stable for equivalent source+context inputs
- routing.route_order_key reflects actual deterministic sorting tuple
- routing.resolved_persona_id equals lineage.current_persona_id
- routing.lineage_depth equals lineage.depth
- routing.determinism_profile must be non-empty
- unknown routing.* keys are rejected unless allowed by contract extension list

### 5.3 Metadata Merge Rules

Merge strategy by type:
- scalars: last-writer by deterministic precedence chain
- maps: recursive lexical-key merge
- lists: stable append with canonical dedupe

Any ambiguous merge path is a deterministic validation failure.

## 6. Routing Determinism Surfaces

Deterministic surfaces that must be statically enforceable:
- deterministic route candidate ordering
- deterministic lineage vector materialization
- deterministic metadata key ordering
- deterministic metadata merge outcomes
- deterministic capability inheritance resolution
- deterministic persona -> scena binding selection
- deterministic persona -> IR v2 envelope projection

Static enforceability preconditions:
- no unordered-map iteration in contract surfaces
- no time/random/process-dependent keys
- no external network lookup in routing decision contract
- all predicates are pure and side-effect free

Safety alignment:
- all determinism surfaces are consumable by C.safety.semantic-enforcement without introducing new runtime behavior

## 7. Routing -> Scena Binding Semantics

### 7.1 Binding Rules

persona -> scena binding is declarative and deterministic:
- resolved persona id binds to scena persona surface
- resolved capability set gates invocation-bearing stage eligibility
- resolved governance metadata propagates to scena governance surface
- resolved routing metadata propagates to scena metadata surface

Binding preconditions:
- scena declares compatible persona/capability requirements
- resolved persona scope satisfies scena scope constraints
- required distributed metadata keys are complete

### 7.2 Binding Metadata Propagation

Mapped into scena metadata namespace:
- routing.route_id -> scena.metadata.routing.route_id
- routing.route_order_key -> scena.metadata.routing.route_order_key
- routing.lineage_digest -> scena.metadata.routing.lineage_digest
- identity.family_id -> scena.metadata.persona.family_id
- lineage.path -> scena.metadata.persona.lineage_path

### 7.3 Scena Binding Determinism

- bind target selection uses resolved_persona_id only
- no fallback persona selection is permitted at binding time
- capability gating decisions are deterministic and replayable

## 8. Routing -> IR v2 and EffectiveIR v2 Binding Semantics

### 8.1 Persona -> IR v2 Binding Rules

Routing-derived surfaces bind into IR v2 metadata envelopes:
- persona metadata surface -> PersonaMetadataV2
- capability surface -> CapabilityMetadataV2
- routing metadata namespace -> MetadataV2.extra.routing
- lineage vector -> MetadataV2.extra.lineage

Binding preconditions:
- persona_id non-empty
- capability_id present when invocations exist
- provider candidate compatibility markers present when invocations exist
- routing determinism_profile present

### 8.2 Persona -> EffectiveIR v2 Binding Rules

EffectiveIR v2 must preserve:
- resolved persona identity keys
- lineage digest and depth
- routing route_order_key
- distributed routing metadata keys

EffectiveIR projection compatibility requirement:
- projection must not alter route identity or lineage digest surfaces
- projection may only canonicalize ordering, never semantic values

### 8.3 IR/EffectiveIR Determinism

- equivalent routing inputs produce equivalent PersonaMetadataV2/CapabilityMetadataV2 envelopes
- canonical ordering is preserved across lowering/projection boundaries
- deterministic failure families are emitted for missing persona/capability/routing preconditions

## 9. Static Analysis Preconditions for persona.safety.semantic-enforcement

Static analyzers must enforce:
- graph integrity (node/edge endpoint validity)
- acyclicity or explicit cycle policy controls
- deterministic edge ordering and predicate purity
- lineage vector invariants and digest stability
- metadata namespace validity and required key presence
- deterministic merge strategy validity
- scena binding preconditions
- IR/EffectiveIR binding preconditions

Deterministic failure families should include at minimum:
- E-PRC-GRAPH
- E-PRC-LINEAGE
- E-PRC-METADATA
- E-PRC-DET
- E-PRC-SCENA-BIND
- E-PRC-IR-BIND

## 10. Contract Publication and Compliance Statement

This document is the authoritative v1.0 routing contract for persona routing semantics.

Compliance requires:
- deterministic routing graph model adherence
- deterministic lineage/inheritance behavior
- metadata-preserving binding to scena and IR v2 surfaces
- compatibility with C.language.contract-definition
- compatibility with C.compiler.contract-alignment
- compatibility with C.safety.semantic-enforcement

No syntax/semantic/schema/runtime implementation changes are introduced by this contract.
