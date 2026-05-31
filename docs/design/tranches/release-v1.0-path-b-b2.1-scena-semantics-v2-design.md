# B2.1 Scena Semantics v2 (Design)

Category: Tranches
Related: docs/governance/path-b-governance-charter.md | docs/personas/release-v1.0-path-b-runtime-implementer.md | docs/audit/release-v1.0-path-b-sidas.md | docs/spec/chord/chord-language-spec.md | docs/spec/chord/chord-ir-semantic-contract-frozen-xm3.md | docs/spec/chord/chord-effective-ir.md | docs/spec/chord/chord-lowering-contract-frozen-xm3.md | docs/scena/overview.md | docs/scena/ir.md | docs/scena/effective_ir.md | docs/scena/runtime_pipeline.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | docs/design/diagrams/release-v1.0-path-b-b2.1-scena-semantics-v2.mmd | docs/adr/0076-scena-semantics-v2.md
Status: Design Complete (Prompt A)
Lane: B2 - Compiler and Language Semantics
Date: 2026-05-31
Scope: Scena language semantics, Scena AST model, Scena to IR lowering contract, determinism model, error model, contract integration, SIDAS-B expansion, test planning

## 0. Pre-Flight Integration Baseline (Mandatory)

B2.1 is not a greenfield language design. It codifies and extends existing surfaces already frozen or active in Path B:

- Existing Scena semantics from Chord/scena docs:
  - strict identifier constraints for stage/tool/transition targets
  - stage invocation and transition forms (`tool`, `memory`, `goto`, `when`, `on_error`)
  - ScenaAST to ValidatedScena to ExpandedScena to CanonicalScena pipeline
- Existing IR and EffectiveIR contracts:
  - ScenaIR/StageIR/InvocationIR/TransitionIR families
  - deterministic sorting and canonical stage id behavior
  - EffectiveIR deterministic projection and envelope propagation
- Existing evaluator and runtime contracts:
  - scena-evaluator and evaluator-runtime boundaries
  - deterministic evaluator-runtime handoff markers
  - replay/debug and error propagation contract obligations
- Existing determinism/replay/distributed surfaces:
  - stable ordering, stable metadata, stable digest and replay boundaries
  - distributed runtime hooks (partition, lease, commit, reconcile, replay collector)
- Existing error/recovery semantics:
  - canonical error family thinking from B1.3/B1.3.1
  - deterministic propagation metadata requirements

B2.1 therefore defines a Scena v2 semantic contract that is backward compatible with frozen Chord X.M.3 lowering and forward compatible with B1 runtime v2 deterministic/replay/error semantics.

## 1. B2.1 Scena Semantics v2 Design Specification

### 1.1 Purpose

Define the complete Scena semantics v2 contract for Path B lane B2, including language model, AST model, lowering rules, determinism, error semantics, contract integration, diagrams, audit expansion, and test plan.

### 1.2 Non-Goals and Boundaries

- No implementation code is introduced in B2.1.
- No grammar mutation to frozen Chord X.M.3 token and declaration forms.
- No Path A surface changes.
- No ecosystem/network/distributed-runtime feature expansion beyond semantic contract definitions.

### 1.3 Scena Language Model v2

Scena v2 language model preserves existing syntax while tightening semantic contract rules.

#### 1.3.1 Syntax and Grammar Posture

- Authoritative syntax remains Chord grammar and frozen language spec.
- Existing scena invocation and transition constructs remain canonical:
  - invocation statements: `tool` and `memory` targets
  - transitions: `goto`, `when`, `on_error`
- Identifier constraints remain strict and deterministic.
- Dotted references remain reference expressions, not declaration identifiers.

#### 1.3.2 Construct Classes

Scena v2 semantic construct groups:

- Structural constructs:
  - scena identity (`Name@Version`)
  - stage graph (entry stage, stages, transitions)
- Invocation constructs:
  - invocation kind (`tool` or `memory`)
  - target identifier
  - argument map/value payload
- Policy and metadata constructs:
  - metadata/governance/compatibility blocks
  - persona/capability routing markers
  - determinism markers
- Execution-flow constructs:
  - success transitions and conditional transitions
  - error transitions (`on_error`)

#### 1.3.3 Persona and Capability Annotation Model

Scena v2 treats persona/capability markers as metadata-bearing semantic annotations propagated across lowering boundaries.

Canonical annotation surfaces:

- scena-level annotations:
  - `persona_id`
  - `policy_version`
  - allowed capability and provider marker sets
- stage-level annotations:
  - `persona_scope`
  - required capability marker set
  - optional degraded routing eligibility marker
- invocation-level annotations:
  - `capability_id`
  - provider-candidate marker set
  - deterministic routing marker payload

#### 1.3.4 Deterministic and Forbidden Constructs

Deterministic semantic requirements:

- deterministic stage ordering and transition ordering
- deterministic invocation ordering per stage
- deterministic metadata key ordering before lowering emission
- deterministic canonicalization of non-string predicates and maps

Forbidden semantic patterns:

- non-deterministic constructs requiring wall-clock randomness or external ordering
- ambiguous stage target references that cannot be resolved deterministically
- metadata forms that bypass persona/capability/routing contracts
- any semantic bypass of evaluator-runtime intake constraints

#### 1.3.5 Distributed-Aware Constructs

Scena v2 is distributed-aware through deterministic metadata and lowering propagation, not through new syntax keywords.

Distributed-aware surfaces:

- distributed lineage markers attached in lowering metadata
- partition/reconcile intent markers propagated as deterministic annotations
- replay-equivalence markers for distributed trace comparability

### 1.4 Scena AST Model v2

Scena AST model v2 codifies existing frozen AST behavior and adds explicit semantic typing categories.

#### 1.4.1 Canonical Node Families

- Expression nodes:
  - scalar literal nodes
  - reference and interpolation nodes
  - map/list composite nodes
- Statement nodes:
  - invocation statement nodes
  - transition statement nodes
  - metadata declaration nodes
- Block nodes:
  - scena root block
  - stage blocks
  - policy/metadata blocks
- Persona-annotated nodes:
  - scena root persona policy annotations
  - stage persona-scope annotations
- Capability-annotated nodes:
  - invocation capability/provider annotation envelopes
- Deterministic nodes:
  - canonical ordering wrappers with source-order and tie-break markers
- Error-producing nodes:
  - nodes carrying lowering/validation error anchors
- Distributed-aware nodes:
  - nodes carrying distributed lineage/replay markers

#### 1.4.2 AST Structural Requirements

- ScenaAST root fields remain stable: name, version, stages, transitions, overlays, expansions, metadata, source_order.
- StageAST invariants remain mandatory: non-empty name/type, frozen config mappings.
- TransitionAST invariants remain mandatory: non-empty from and to; target resolvability required pre-lowering completion.

### 1.5 Scena to IR v2 Lowering Contract

Scena v2 lowering contract composes existing frozen lowering stages.

#### 1.5.1 Lowering Boundary Chain

1. AST to IR (`ChordFileIR` and `ScenaIR`)
2. IR to EffectiveIR (`ScenaEffectiveIR`)
3. EffectiveIR to semantic ScenaAST projection
4. validation, expansion, canonicalization
5. evaluator-runtime handoff envelope emission

#### 1.5.2 Lowering Rules

- stage rows sorted by deterministic keys before materialization
- invocations sorted by source_order with stable semantic tie-breaks
- transitions sorted by source_order and target-stage tie-breaks
- duplicate stage identifiers/names are hard errors
- transition targets normalize to canonical stage id references

#### 1.5.3 Propagation Rules

Metadata propagation:

- scena metadata maps propagate through IR and EffectiveIR with stable key ordering
- metadata schema/version markers preserved across all boundaries

Persona/capability propagation:

- persona policy and capability/provider markers propagate from scena metadata to stage/invocation envelopes
- no propagation loss allowed at EffectiveIR boundaries

Error/recovery propagation:

- lowering-time errors emit canonical deterministic codes and context anchors
- recovery eligibility metadata remains declarative and deterministic when projected

Distributed propagation:

- distributed lineage and replay markers are preserved through EffectiveIR and handoff envelopes
- distributed marker ordering remains deterministic

## 2. Semantic Rules

R1. Scena syntax and declaration forms remain frozen to current Chord grammar surfaces.

R2. Every Scena stage graph must be deterministic, connected by resolvable transition targets, and free of ambiguous stage identity.

R3. Invocation ordering within a stage must be deterministic and stable under repeated lowering.

R4. Persona and capability annotations must propagate through AST to IR to EffectiveIR without semantic loss.

R5. Lowering must preserve metadata schema/version and determinism markers at every boundary.

R6. Non-string predicate expressions in transitions must canonicalize to deterministic string payloads prior to handoff.

R7. Lowering-time errors must emit canonical deterministic error codes with stable context metadata.

R8. Scena evaluation semantics must preserve deterministic ordering and replay-safe equivalence for equivalent inputs.

R9. Distributed-aware markers must be metadata-only and must not introduce non-deterministic branching.

R10. Scena semantics must remain compliant with scena-evaluator and evaluator-runtime contracts.

R11. Scena semantics must not bypass persona enforcement, capability routing constraints, or runtime intake strictness.

R12. B2.1 must not introduce implementation behavior beyond existing semantic authority.

## 3. Invariants

### 3.1 Syntax Invariants

- I-SYN-1: identifiers for scena/stage/tool target positions remain strict identifier forms.
- I-SYN-2: dotted forms are references, not declaration identifiers.
- I-SYN-3: invocation and transition statement forms remain grammar-compatible and deterministic.

### 3.2 AST Invariants

- I-AST-1: AST node families are schema-stable and deterministic.
- I-AST-2: stage and transition ordering is deterministic.
- I-AST-3: AST metadata maps are canonicalized before lowering.

### 3.3 Lowering Invariants

- I-LOW-1: AST to IR and IR to EffectiveIR transformations preserve semantic intent without ordering drift.
- I-LOW-2: stage/invocation/transition tie-break keys are deterministic.
- I-LOW-3: metadata, persona, capability, and distributed markers survive lowering unchanged semantically.

### 3.4 Determinism Invariants

- I-DET-1: equivalent scena sources emit equivalent canonical semantic artifacts.
- I-DET-2: deterministic markers and profile/version metadata remain stable.
- I-DET-3: replay-equivalent runs preserve semantic digest equivalence.

### 3.5 Persona Enforcement Invariants

- I-PER-1: persona markers are explicit and non-null at required boundaries.
- I-PER-2: lowering cannot erase persona safety constraints.
- I-PER-3: no bypass path exists from scena constructs to runtime execution without evaluator/persona contract checks.

### 3.6 Capability Enforcement Invariants

- I-CAP-1: capability/provider annotations are explicit and deterministic.
- I-CAP-2: invocation routing markers preserve capability constraints.
- I-CAP-3: degraded-route intent markers cannot violate persona/capability safety contracts.

### 3.7 Distributed Lowering Invariants

- I-DIST-1: distributed markers are stable and deterministic across lowering.
- I-DIST-2: distributed lineage metadata is replay-safe.
- I-DIST-3: distributed semantics metadata does not alter deterministic local semantic outcomes.

## 4. Contract Integration Section

### 4.1 IR v2 Integration

- Scena v2 lowering aligns to frozen IR node families and builder invariants.
- No IR family mutation is required by B2.1.

### 4.2 EffectiveIR v2 Integration

- Scena v2 preserves EffectiveIR deterministic projection and envelope rules.
- Profile/posture/governance propagation rules remain authoritative and deterministic.

### 4.3 Evaluator Contract Integration

- scena-evaluator request fields and metadata invariants are mandatory input assumptions.
- evaluator-runtime handoff constraints (persona/capability/determinism markers) remain binding.

### 4.4 Runtime Contract Integration

- Scena lowering outputs must satisfy runtime intake strictness and replay metadata requirements.
- stage and invocation semantics must map to deterministic runtime execution expectations.

### 4.5 Determinism Contract Integration

- stable ordering rules and stable metadata rules are applied at every lowering boundary.
- determinism markers are explicit and preserved end-to-end.

### 4.6 Error Handling Contract Integration

- canonical error-family mapping and deterministic propagation context are required for lowering and evaluation surfaces.
- remediation references remain stable and traceable.

### 4.7 Replay/Debug Contract Integration

- replay and debug metadata surfaces must be emitted from deterministic semantic artifacts.
- trace payload ordering and schema versions remain stable.

## 5. Error Model

### 5.1 Canonical Scena Error Families v2

- E-SCENA-SYNTAX-* : parse and syntax surface failures
- E-SCENA-AST-* : AST structural and schema failures
- E-SCENA-LOWERING-* : AST/IR/EffectiveIR lowering failures
- E-SCENA-EVAL-CONTRACT-* : scena-evaluator/evaluator-runtime contract violations
- E-SCENA-PERSONA-* : persona annotation/enforcement violations at semantic boundaries
- E-SCENA-CAPABILITY-* : capability/provider annotation and binding violations
- E-SCENA-DETERMINISM-* : ordering/canonicalization/replay semantic drift failures
- E-SCENA-DIST-* : distributed-marker and distributed-lowering semantic violations

### 5.2 Error Envelope Requirements

Each semantic error envelope must include deterministic fields:

- code
- message
- origin_stage_or_phase
- semantic_boundary
- transition_or_invocation_anchor
- determinism_profile_id
- metadata (canonical key ordering)

### 5.3 Lowering-Time vs Evaluation-Time Errors

- Lowering-time errors: emitted at AST/IR/EffectiveIR transforms with source and boundary anchors.
- Evaluation-time semantic errors: emitted when semantic scena model violates contract preconditions.

### 5.4 Propagation and Recovery Semantics

- Error propagation follows explicit boundary chain and preserves deterministic metadata.
- Recovery-related semantic markers are declarative only in B2.1 and must not alter deterministic lowering behavior.

## 6. Determinism Model

### 6.1 Determinism Inputs

Deterministic Scena semantics are a pure function of:

- canonicalized source-derived AST/IR structures
- profile/posture/governance metadata
- deterministic ordering policies
- replay mode markers and semantic metadata

### 6.2 Determinism Controls

- stable stage/invocation/transition ordering keys
- canonical metadata key ordering
- stable error ordering and diagnostic ordering
- stable schema-version tagging

### 6.3 Replay-Safe Scena Semantics

- equivalent semantic inputs produce equivalent canonical semantic artifacts
- replay comparisons operate over semantic digests and deterministic markers
- debug-field variance must not alter semantic equivalence outcomes

### 6.4 Determinism Prohibitions

- no time/random/uuid-dependent semantic branch resolution
- no non-deterministic map iteration in ordering-sensitive boundaries
- no hidden mutable state influencing lowering order

## 7. Lowering Contract

### 7.1 Scena to IR v2 Mapping Requirements

- stage identity canonicalization remains deterministic and collision-safe
- transition targets normalize to canonical stage identities
- invocation payloads and annotations map to explicit IR fields

### 7.2 IR to EffectiveIR v2 Mapping Requirements

- profile and posture defaults apply in deterministic sequence
- governance and metadata blocks merge using canonical precedence
- stage graph and ordering projections remain deterministic

### 7.3 EffectiveIR to Semantic Scena Requirements

- stage, invocation, and transition projections preserve deterministic ordering keys
- non-string predicate normalization remains deterministic
- governance/persona/capability markers remain traceable

### 7.4 Lowering Compliance Outputs

Each lowering run must produce:

- canonical semantic lowering report
- deterministic ordering evidence vectors
- metadata propagation report
- error propagation report (if any)

## 8. Diagrams (Mermaid)

See: docs/design/diagrams/release-v1.0-path-b-b2.1-scena-semantics-v2.mmd

Included diagrams:

- Scena AST model v2
- Scena to IR v2 lowering flow
- Scena error propagation flow
- Scena determinism flow

## 9. ADR (full text)

See: docs/adr/0076-scena-semantics-v2.md

## 10. SIDAS-B Audit Expansion

B2.1 expands SIDAS-B with dedicated B2 surfaces for:

- Scena v2 syntax audit
- Scena v2 AST audit
- Scena v2 lowering audit
- Scena determinism audit
- Scena error semantics audit

## 11. Test Plan

### 11.1 Syntax Tests

- grammar-conformant scena parsing tests
- strict identifier and reference-role tests
- forbidden construct rejection tests

### 11.2 AST Tests

- node-family shape and schema tests
- deterministic AST ordering tests
- persona/capability/distributed annotation carriage tests

### 11.3 Lowering Tests

- scena to IR mapping tests
- IR to EffectiveIR mapping tests
- metadata/persona/capability/distributed propagation tests

### 11.4 Determinism Tests

- repeated-run semantic digest equivalence tests
- ordering tie-break stability tests
- deterministic error ordering tests

### 11.5 Persona and Capability Tests

- persona annotation completeness and propagation tests
- capability/provider annotation propagation tests
- contract-boundary rejection tests for missing/invalid markers

### 11.6 Error Tests

- lowering-time canonical error family tests
- evaluation-time canonical error family tests
- deterministic error envelope metadata completeness tests

### 11.7 Distributed Lowering Tests

- distributed-marker propagation tests
- distributed lineage replay-equivalence marker tests
- no semantic drift between local and distributed-aware lowering payloads

## 12. Final Summary

B2.1 defines a complete Scena semantics v2 design contract for Path B lane B2 by integrating existing frozen Chord language and lowering semantics, existing IR/EffectiveIR contracts, evaluator-runtime boundary contracts, determinism contracts, replay/debug requirements, and B1 error/distributed semantics.

The design is intentionally non-greenfield: it preserves existing syntax and lowering chain authority, formalizes AST/lowering/error/determinism invariants, and defines audit/test obligations for subsequent B2 implementation tranches without introducing implementation code.
