# B2.3 EffectiveIR v2 (Design)

Category: Tranches
Related: docs/governance/path-b-governance-charter.md | docs/personas/release-v1.0-path-b-runtime-implementer.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md | docs/spec/chord/chord-effective-ir.md | docs/spec/chord/chord-ir-semantic-contract-frozen-xm3.md | docs/spec/chord/chord-lowering-contract-frozen-xm3.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | docs/adr/0074-runtime-loop-v2.md | docs/adr/0075-error-propagation-and-recovery-v2.md | docs/adr/0076-scena-semantics-v2.md | docs/adr/0077-ir-v2.md | docs/adr/0078-effective-ir-v2.md | docs/design/diagrams/release-v1.0-path-b-b2.3-effective-ir-v2.mmd
Status: Design Complete (Prompt A)
Lane: B2 - Compiler and Language Semantics
Date: 2026-05-31
Scope: EffectiveIR node families, metadata, determinism, error semantics, distributed semantics, IR to EffectiveIR projection, invariants, contract integration, SIDAS-B expansion, test planning

## 0. Pre-Flight Integration Baseline (Mandatory)

B2.3 is not a greenfield semantic layer. It is an explicit EffectiveIR v2 contract integrated with existing surfaces:

- Existing EffectiveIR X.M.3 integrated:
  - canonical projection and governance envelope merge rules
  - deterministic stage/invocation/transition ordering and tie-break posture
  - metadata schema/version and diagnostics canonicalization constraints
  - profile/posture default and validation ordering
- Existing IR integrated (X.M.3 plus B2.2):
  - IR v2 node, metadata, determinism, distributed, and error model semantics
  - IR -> EffectiveIR projection contract and invariants
- Existing Scena semantics integrated (B2.1):
  - scena metadata and persona/capability annotation semantics
  - deterministic ordering and distributed marker carriage
  - scena error and replay compatibility constraints
- Existing lowering contracts integrated:
  - AST -> IR -> EffectiveIR -> semantic scena fixed stage chain
  - deterministic ordering and metadata propagation boundaries
- Existing evaluator/runtime contract obligations integrated:
  - scena-evaluator and evaluator-runtime metadata requirements
  - replay/debug marker requirements
- Existing determinism/error/distributed semantics integrated:
  - stable metadata and digest surfaces
  - canonical error families and deterministic tags
  - partition/lease/commit/reconcile/replay-collector semantics

B2.3 therefore defines EffectiveIR v2 as a compatibility-preserving semantic contract refinement for Path B lane B2.

## 1. B2.3 EffectiveIR v2 Design Specification

### 1.1 Purpose

Define the complete EffectiveIR v2 semantic contract including node families, metadata, determinism, error semantics, distributed semantics, projection contracts, invariants, and audit/test obligations.

### 1.2 Non-Goals and Boundaries

- No implementation code changes are introduced.
- No frozen grammar or parse model changes are introduced.
- No Path A governance lock surfaces are modified.
- No ecosystem/network integrations are introduced.

### 1.3 Design Principles

- Compatibility-first with X.M.3 and B2.2 semantics.
- Determinism-first across projection, ordering, metadata, and digest surfaces.
- Contract-boundary explicitness for evaluator/runtime handoff fields.
- Distributed-equivalence preserving local semantic meaning.

## 2. EffectiveIR Node Families

EffectiveIR v2 canonical semantic node types are defined as envelopes over current EffectiveIR surfaces.

### 2.1 EffectiveScenaIRv2

- Canonical execution-ready scena entity with deterministic stage graph, governance envelope, and metadata envelope.
- Must preserve run-target and dependency enforcement semantics.

### 2.2 EffectiveStageIRv2

- Canonical stage representation with deterministic identity, source-order markers, governance stage metadata, and effective execution config.

### 2.3 EffectiveInvocationIRv2

- Canonical invocation representation containing projected invocation kind/target/arguments plus persona/capability/determinism marker envelopes.

### 2.4 EffectiveTransitionIRv2

- Canonical transition representation with normalized target identity, deterministic ordering anchors, and projection predicate canonicalization status.

### 2.5 EffectiveMetadataIRv2

- Canonical metadata envelope carrying schema/version, governance, profile/posture resolution lineage, replay markers, and diagnostics metadata.

### 2.6 EffectivePersonaIRv2

- Persona sub-envelope containing persona identity, policy version, scope and projection attestations required by evaluator/runtime contracts.

### 2.7 EffectiveCapabilityIRv2

- Capability/provider sub-envelope containing capability markers, provider-candidate compatibility markers, and policy-constrained projection metadata.

### 2.8 EffectiveDistributedIRv2

- Distributed semantics sub-envelope containing partition/reconcile/commit lineage markers and replay-collector markers.

### 2.9 EffectiveDeterminismIRv2

- Determinism sub-envelope containing ordering profile id, canonicalization policy id, digest surface references, and replay-equivalence profile markers.

### 2.10 EffectiveErrorIRv2

- Canonical error sub-envelope for projection and metadata propagation failures with deterministic tags and semantic boundary anchors.

## 3. EffectiveIR Metadata Model

### 3.1 Canonical Metadata Schema

EffectiveMetadataIRv2 must include:

- `schema_version`
- `effective_metadata_profile_id`
- `determinism_profile_id`
- `governance`
- `persona`
- `capability`
- `distributed`
- `replay`
- `diagnostics`
- `profile_posture_resolution`

### 3.2 Deterministic Key Ordering

- all metadata maps use canonical lexical key ordering before projection hash/digest use.
- nested governance and diagnostics maps use identical ordering rules.

### 3.3 Persona/Capability Propagation

- persona/capability metadata from IR v2 must be preserved with no semantic loss in EffectiveIR.
- missing required evaluator/runtime marker fields are canonical hard errors.

### 3.4 Distributed Lineage Propagation

- distributed lineage includes partition hints, reconcile ordering hints, commit lineage anchors, and replay collector markers.
- lineage is declarative and deterministic.

### 3.5 Determinism Profile Propagation

- determinism profile id is mandatory and preserved through all EffectiveIR outputs.
- equivalent projection inputs yield equivalent determinism profile carriage.

### 3.6 Replay Metadata Propagation

- replay metadata must include schema/version and semantic digest references.
- replay metadata must exclude nondeterministic runtime-only values.

### 3.7 Governance Metadata Propagation

- governance envelope merge precedence remains canonical (scena > workspace > stdlib).
- governance diagnostics are canonicalized and projected deterministically.

## 4. EffectiveIR Determinism Model

### 4.1 Deterministic Projection Rules

- projection from IR to EffectiveIR is deterministic under equivalent IR semantic inputs.
- profile/posture/governance resolution order is fixed and deterministic.

### 4.2 Deterministic Ordering Rules

- stages sorted by source-order and canonical identity tie-breaks.
- invocations sorted by source-order, kind, target, and stable index tie-breaks.
- transitions sorted by source-order and canonical target identity.

### 4.3 Deterministic Tie-Break Rules

Tie-break chain when primary fields are equal:

1. canonical identity field
2. lexical semantic label field
3. lexical canonical metadata digest

### 4.4 Canonical Identity Rules

- stage identity remains deterministic and collision-safe.
- projected transition targets must resolve to canonical stage identity.
- invocation identities remain stable under repeated equivalent projections.

### 4.5 Replay Equivalence Rules

EffectiveIR semantic equivalence requires:

- equal canonical ordering vectors
- equal canonical metadata envelopes
- equal determinism and replay profile markers
- equal canonical error semantics under equivalent failures

### 4.6 Digest Surfaces

EffectiveIR digest surfaces include:

- stage/invocation/transition ordering vectors
- canonical effective metadata payload
- governance resolution payload
- diagnostics payload

## 5. EffectiveIR Error Model

### 5.1 Canonical EffectiveIR Error Families v2

- `E-EIR-SCHEMA-*`: EffectiveIR schema/shape violations
- `E-EIR-ORDER-*`: ordering and tie-break violations
- `E-EIR-METADATA-*`: metadata completeness/canonicalization/propagation failures
- `E-EIR-GOV-*`: governance envelope merge/resolution failures
- `E-EIR-PERSONA-*`: persona propagation/contract-boundary failures
- `E-EIR-CAPABILITY-*`: capability/provider propagation failures
- `E-EIR-PROJECTION-*`: IR -> EffectiveIR projection failures
- `E-EIR-DETERMINISM-*`: determinism profile/digest/replay-equivalence failures
- `E-EIR-DIST-*`: distributed marker propagation/reconcile-order failures

### 5.2 Deterministic Error Codes

- codes are stable and family-prefixed.
- equivalent failures emit equivalent code and deterministic tags.
- no aliasing across semantic boundaries.

### 5.3 Projection-Time Errors

Projection-time failures include:

- unresolved profile/posture/governance references
- stage graph projection violations
- canonical target/identity projection failures
- deterministic ordering violations

### 5.4 Metadata Propagation Errors

- missing required schema/version metadata
- missing required persona/capability/replay markers
- non-canonical metadata ordering
- diagnostics canonicalization failures

### 5.5 Distributed Error Semantics

- distributed propagation/reconcile/replay marker errors map to `E-EIR-DIST-*`.
- distributed semantic errors are fail-closed at projection boundaries.

## 6. EffectiveIR Distributed Semantics

### 6.1 Distributed Lineage Propagation

EffectiveDistributedIRv2 carries:

- partition lineage key
- lease lineage key
- commit lineage key
- reconcile lineage key
- replay-collector lineage marker

### 6.2 Partition/Reconcile Metadata

- partition markers are deterministic functions of canonical semantic metadata.
- reconcile markers provide deterministic merge ordering hints and conflict anchors.

### 6.3 Distributed Replay Metadata

- replay collector markers and distributed digest references are projected to replay-compatible metadata envelopes.
- distributed replay semantics must align with local semantic equivalence.

### 6.4 Deterministic Distributed Ordering

Distributed ordering policy:

1. canonical partition key
2. canonical sequence watermark
3. canonical commit lineage key
4. lexical tie-break

## 7. IR -> EffectiveIR v2 Projection Contract

### 7.1 Projection Rules

- project IR v2 semantic intent into EffectiveIR v2 without semantic loss.
- preserve canonical ordering vectors and identity normalization.
- preserve profile/posture/governance merge precedence.

### 7.2 Metadata Propagation

- propagate schema/version fields, persona/capability/distributed/replay markers, and governance metadata deterministically.
- preserve canonical metadata ordering.

### 7.3 Persona/Capability Propagation

- projection must preserve required persona/capability contract markers.
- projection must not weaken safety constraints implied by IR v2 metadata.

### 7.4 Distributed Propagation

- distributed lineage and replay markers are propagated with stable ordering.
- projection cannot introduce nondeterministic distributed merge artifacts.

### 7.5 Determinism Propagation

- determinism profile and digest surfaces are preserved.
- ordering vectors remain stable across equivalent projections.

### 7.6 Error Propagation

- projection failures emit canonical `E-EIR-PROJECTION-*` or derived families.
- error envelopes include semantic boundary anchor and deterministic tags.

### 7.7 Projection Invariants

- equivalent IR semantic inputs produce equivalent EffectiveIR semantic outputs.
- projection outputs are independent of wall-clock and environment nondeterminism.
- projection diagnostics ordering is deterministic.

## 8. Invariants

### 8.1 Node Structure Invariants

- I-EIR-STR-1: all EffectiveIR v2 node families have schema-stable required fields.
- I-EIR-STR-2: required semantic envelopes are explicit and non-null on required boundaries.

### 8.2 Ordering Invariants

- I-EIR-ORD-1: stage/invocation/transition ordering is deterministic.
- I-EIR-ORD-2: tie-break chains are deterministic and stable for equivalent artifacts.

### 8.3 Metadata Invariants

- I-EIR-META-1: metadata schema/version fields are explicit.
- I-EIR-META-2: metadata keys are canonicalized deterministically.
- I-EIR-META-3: governance diagnostics metadata remains canonicalized and stable.

### 8.4 Persona/Capability Invariants

- I-EIR-PER-1: persona metadata is explicit and complete where required.
- I-EIR-CAP-1: capability metadata is explicit and complete where required.
- I-EIR-PC-1: projection cannot bypass persona/capability constraints.

### 8.5 Determinism Invariants

- I-EIR-DET-1: equivalent inputs yield equivalent EffectiveIR canonical outputs.
- I-EIR-DET-2: determinism profile and digest surfaces are stable.
- I-EIR-DET-3: replay-equivalence semantic verdicts are deterministic.

### 8.6 Distributed Semantics Invariants

- I-EIR-DIST-1: distributed lineage markers are deterministic and idempotent.
- I-EIR-DIST-2: reconcile ordering hints are deterministic and stable.
- I-EIR-DIST-3: distributed metadata does not alter local semantic meaning.

### 8.7 Error Semantics Invariants

- I-EIR-ERR-1: every EffectiveIR failure maps to one canonical family/code.
- I-EIR-ERR-2: deterministic error tags are present and stable.
- I-EIR-ERR-3: equivalent failures preserve deterministic error ordering.

## 9. Contract Integration Section

### 9.1 Scena v2 Semantics Integration

- EffectiveIR v2 consumes B2.1 scena metadata, persona/capability markers, and distributed markers without semantic loss.
- scena deterministic ordering assumptions are preserved in EffectiveIR projections.

### 9.2 IR v2 Semantics Integration

- EffectiveIR v2 directly implements B2.2 projection contract obligations.
- IR v2 determinism, metadata, error, and distributed envelopes are preserved and projected canonically.

### 9.3 Evaluator Contract Integration

- scena-evaluator and evaluator-runtime required metadata markers are represented in EffectiveMetadataIRv2/EffectivePersonaIRv2/EffectiveCapabilityIRv2.

### 9.4 Runtime Contract Integration

- EffectiveIR outputs retain deterministic and replay metadata required by runtime intake, routing, and replay/debug envelopes.
- distributed markers remain compatible with runtime partition/reconcile semantics.

### 9.5 Determinism Contract Integration

- stable ordering and stable metadata rules remain mandatory.
- digest surfaces are canonical and schema-versioned.

### 9.6 Error Handling Contract Integration

- canonical EffectiveIR error families align with deterministic error code and tag expectations.
- propagation metadata remains explicit at projection boundaries.

### 9.7 Replay/Debug Contract Integration

- replay/debug markers remain preserved and deterministic.
- EffectiveIR projection does not drop semantic surfaces required for replay equivalence.

## 10. Diagrams (Mermaid)

See: docs/design/diagrams/release-v1.0-path-b-b2.3-effective-ir-v2.mmd

Included diagrams:

- EffectiveIR v2 node families
- EffectiveIR v2 metadata model
- IR -> EffectiveIR v2 projection
- EffectiveIR v2 error propagation
- EffectiveIR v2 determinism flow

## 11. ADR (full text)

Full ADR text is provided in:

- docs/adr/0078-effective-ir-v2.md

## 12. SIDAS-B Audit Expansion

B2.3 expands SIDAS-B with dedicated EffectiveIR v2 audit surfaces for:

- EffectiveIR v2 syntax/structure validation
- EffectiveIR v2 metadata semantics
- EffectiveIR v2 projection correctness
- EffectiveIR v2 determinism and digest stability
- EffectiveIR v2 canonical error semantics
- EffectiveIR v2 distributed semantics

## 13. Test Plan

### 13.1 EffectiveIR Node-Family Tests

- schema and required-field tests for all EffectiveIR v2 node families
- stage/transition/invocation canonical identity and shape tests

### 13.2 EffectiveIR Metadata Propagation Tests

- schema/version and governance metadata propagation tests
- persona/capability/distributed/replay marker propagation tests
- canonical metadata ordering tests

### 13.3 EffectiveIR Determinism Tests

- deterministic projection equivalence tests
- ordering/tie-break stability tests
- digest-surface stability tests

### 13.4 EffectiveIR Error Tests

- projection-time canonical family/code tests
- metadata propagation error classification tests
- deterministic error envelope ordering and tags tests

### 13.5 EffectiveIR Distributed Semantics Tests

- distributed lineage marker stability tests
- partition/reconcile ordering metadata stability tests
- distributed replay marker preservation tests

### 13.6 IR -> EffectiveIR Projection Tests

- IR v2 to EffectiveIR v2 semantic projection parity tests
- determinism/persona/capability/distributed propagation parity tests
- projection failure deterministic classification tests

## 14. Final Summary

B2.3 defines a complete EffectiveIR v2 semantic contract for Path B lane B2 by integrating existing EffectiveIR X.M.3 behavior, B2.2 IR v2 semantics, B2.1 scena semantics, evaluator/runtime boundary obligations, determinism/replay contracts, and B1.3/B1.3.1 error/distributed semantics.

The design is compatibility-preserving and design-only, formalizing EffectiveIR v2 node families, metadata, determinism, error, distributed, and projection semantics while defining governance and test obligations for subsequent implementation tranches.
