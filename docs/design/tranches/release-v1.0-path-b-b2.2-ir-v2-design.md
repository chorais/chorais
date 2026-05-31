# B2.2 IR v2 (Design)

Category: Tranches
Related: docs/governance/path-b-governance-charter.md | docs/personas/release-v1.0-path-b-runtime-implementer.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md | docs/spec/chord/chord-language-spec.md | docs/spec/chord/chord-ir-semantic-contract-frozen-xm3.md | docs/spec/chord/chord-effective-ir.md | docs/spec/chord/chord-lowering-contract-frozen-xm3.md | docs/spec/chord/chord-scena-semantic-contract-frozen-xm3.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | docs/adr/0074-runtime-loop-v2.md | docs/adr/0075-error-propagation-and-recovery-v2.md | docs/adr/0076-scena-semantics-v2.md | docs/adr/0077-ir-v2.md | docs/design/diagrams/release-v1.0-path-b-b2.2-ir-v2.mmd
Status: Design Complete (Prompt A)
Lane: B2 - Compiler and Language Semantics
Date: 2026-05-31
Scope: IR node families, metadata, determinism, error semantics, distributed semantics, IR to EffectiveIR projection, invariants, contract integration, SIDAS-B expansion, test planning

## 0. Pre-Flight Integration Baseline (Mandatory)

B2.2 is not a greenfield IR redesign. It is an explicit semantic contract layer over existing frozen and active surfaces:

- Existing IR (X.M.3) integrated:
  - `ScenaIR`, `StageIR`, `InvocationIR`, `TransitionIR` families
  - deterministic stage/invocation/transition ordering
  - canonical stage identity (`slug__source_order`) behavior
  - metadata and governance envelope propagation
  - bridge error mapping (`ChordIRError` and peers)
- Existing EffectiveIR integrated:
  - deterministic projection and stable tie-break behavior
  - canonical envelope propagation and diagnostics canonicalization
  - profile/posture/governance merge ordering constraints
- Existing lowering contracts integrated:
  - AST -> IR -> EffectiveIR -> semantic scena mapping chain
  - fixed stage boundaries and no-reorder freeze posture
  - deterministic ordering and canonical normalization obligations
- Existing evaluator/runtime contracts integrated:
  - scena-evaluator metadata obligations
  - evaluator-runtime persona/capability/determinism metadata obligations
  - replay/debug metadata compatibility obligations
- Existing determinism/error/distributed semantics integrated:
  - stable metadata and ordering invariants
  - canonical error envelopes and deterministic tags from B1.3/B1.3.1
  - distributed partition/lease/commit/reconcile/replay-collector alignment

B2.2 therefore defines IR v2 as a compatibility-preserving semantic contract extension, not a syntax mutation or implementation change.

## 1. B2.2 IR v2 Design Specification

### 1.1 Purpose

Define the complete IR v2 semantic contract for Path B lane B2 with explicit rules for node families, metadata, determinism, error semantics, distributed semantics, projection to EffectiveIR, invariants, and audit/test obligations.

### 1.2 Non-Goals and Boundaries

- No implementation code changes are introduced.
- No frozen Chord grammar changes are introduced.
- No Path A contract suite surfaces are modified.
- No new ecosystem/network dependencies are introduced.

### 1.3 Design Principles

- Compatibility-first: preserve X.M.3 stable behavior while making v2 semantics explicit.
- Determinism-first: all ordering and propagation paths must be stable.
- Contract-boundary clarity: every boundary defines required metadata and canonical error behavior.
- Distributed-equivalence: distributed metadata must preserve semantic equivalence to local deterministic behavior.

## 2. IR Node Families

IR v2 canonical semantic node families are defined as envelopes over current IR families.

### 2.1 ScenaIRv2

- Canonical scena unit for lowering output.
- Includes deterministic stage map, entry-stage identity, metadata envelope, and projection profile.
- Maintains current stage graph semantics while adding explicit determinism and distributed marker compartments.

### 2.2 StageIRv2

- Canonical stage representation with deterministic identity, source ordering markers, governance annotation, and execution-intent metadata.
- Requires stable stage id and non-ambiguous name mapping.

### 2.3 InvocationIRv2

- Canonical invocation representation with invocation kind, target, arguments, persona/capability envelope, determinism markers, and optional distributed lineage markers.
- Invocation ordering keys are explicit and immutable after build.

### 2.4 TransitionIRv2

- Canonical transition representation from source stage to target stage with predicate normalization status and deterministic ordering fields.
- Must carry transition anchors used by error and replay metadata.

### 2.5 MetadataIRv2

- Canonical metadata envelope for schema/version, governance, profile/posture lineage, replay markers, and deterministic key ordering policy.
- Serves as authoritative metadata carrier across IR boundaries.

### 2.6 PersonaIRv2

- Persona metadata sub-envelope for persona id, policy version, persona scope, and contract attestations.
- Persona metadata is immutable in a single lowering run.

### 2.7 CapabilityIRv2

- Capability/provider sub-envelope for capability id, provider candidate markers, route-intent hints, and compatibility attestations.
- This is compile-time semantic intent, not runtime route selection.

### 2.8 DistributedIRv2

- Distributed lineage sub-envelope containing partition hints, reconcile hints, commit lineage anchors, and distributed replay markers.
- Distributed metadata is declarative and deterministic.

### 2.9 DeterminismIRv2

- Determinism sub-envelope carrying ordering profile id, canonicalization version, digest material surfaces, and replay-equivalence markers.
- Used to guarantee stable projection/replay behavior.

### 2.10 ErrorIRv2

- Canonical error sub-envelope for lowering and projection failures.
- Includes error code, semantic boundary, deterministic tags, and remediation references.

## 3. IR Metadata Model

### 3.1 Canonical Metadata Schema

MetadataIRv2 must include:

- `schema_version`
- `metadata_profile_id`
- `determinism_profile_id`
- `persona`
- `capability`
- `distributed`
- `replay`
- `governance`
- `diagnostics`

### 3.2 Deterministic Key Ordering

- metadata maps are canonicalized by lexical key ordering before any hash or digest surface.
- nested metadata maps follow the same ordering policy.
- ordering policy id is persisted in `DeterminismIRv2`.

### 3.3 Persona and Capability Propagation

- persona and capability metadata must propagate from Scena semantic inputs through `ScenaIRv2` and into EffectiveIR projection without semantic loss.
- missing required persona/capability fields are canonical hard errors.

### 3.4 Distributed Lineage Propagation

- distributed lineage metadata includes partition lineage keys, reconcile ordering hints, and commit lineage anchors.
- metadata must remain deterministic and transport-independent.

### 3.5 Determinism Profile Propagation

- determinism profile id is mandatory across IR build and projection surfaces.
- profile ids are stable for equivalent semantic inputs.

### 3.6 Replay Metadata Propagation

- replay metadata must include schema version, semantic digest references, and equivalence marker flags.
- replay metadata must not include nondeterministic values.

## 4. IR Determinism Model

### 4.1 Deterministic Ordering Rules

- stage ordering: stable by source order then deterministic tie-break.
- invocation ordering: stable by source order, kind, target, and stable index tie-break.
- transition ordering: stable by source order and canonical target identity.

### 4.2 Deterministic Tie-Break Rules

When primary ordering fields are equal, use deterministic tie-break chain:

1. canonical id
2. canonical name/target
3. lexical serialized metadata digest

### 4.3 Canonical Identity Rules

- stage identity canonicalization must remain deterministic and collision-safe.
- transition target identity normalization must resolve to known stage identity.
- invocation identity must be stable across equivalent inputs.

### 4.4 Replay Equivalence Rules

IR semantic equivalence requires:

- equal canonical ordering outputs
- equal deterministic metadata envelopes
- equal digest material surfaces
- equal canonical error-chain semantics for equivalent failures

### 4.5 Digest Surfaces

Digest material includes:

- stage ordering vector
- invocation ordering vector
- transition ordering vector
- canonical metadata payload
- canonical diagnostics payload

## 5. IR Error Model

### 5.1 Canonical IR Error Families v2

- `E-IR-SCHEMA-*`: IR shape/schema violations
- `E-IR-ORDER-*`: ordering and tie-break violations
- `E-IR-IDENTITY-*`: canonical identity and target normalization failures
- `E-IR-METADATA-*`: metadata completeness/canonicalization failures
- `E-IR-PERSONA-*`: persona propagation/contract violations
- `E-IR-CAPABILITY-*`: capability/provider propagation violations
- `E-IR-PROJECTION-*`: IR to EffectiveIR projection violations
- `E-IR-DETERMINISM-*`: deterministic equivalence/digest violations
- `E-IR-DIST-*`: distributed metadata or reconcile-order violations

### 5.2 Deterministic Error Codes

- codes are stable and family-prefixed.
- equivalent failures emit equivalent codes and deterministic tags.
- no family aliasing for same semantic boundary.

### 5.3 Lowering-Time IR Errors

Lowering-time errors occur during AST -> IR conversion:

- invalid node structure
- ambiguous identity construction
- missing required metadata
- nondeterministic ordering detection

### 5.4 Projection-Time IR Errors

Projection-time errors occur during IR -> EffectiveIR conversion:

- envelope merge failures
- profile/posture/governance inconsistency
- unresolved projection references
- deterministic projection ordering violations

### 5.5 Distributed IR Error Semantics

- distributed metadata errors map to `E-IR-DIST-*` family.
- distributed reconcile metadata violations are fail-closed.
- distributed replay metadata mismatch is deterministic and explicit.

## 6. IR Distributed Semantics

### 6.1 Distributed Lineage Propagation

`DistributedIRv2` carries:

- partition lineage key
- lease lineage marker
- commit lineage marker
- reconcile lineage marker

### 6.2 Partition/Reconcile Metadata

- partition hints are deterministic functions of canonical metadata.
- reconcile metadata includes deterministic ordering hints and canonical conflict keys.
- no arrival-time dependence is permitted.

### 6.3 Distributed Replay Metadata

- replay collector markers are projected from IR metadata into EffectiveIR-compatible replay envelopes.
- replay distributed semantics must remain equivalent for equivalent inputs.

### 6.4 Deterministic Distributed Ordering

Distributed ordering policy:

1. canonical partition key
2. canonical sequence watermark
3. canonical commit lineage key
4. lexical tie-break

## 7. IR to EffectiveIR v2 Projection Contract

### 7.1 Projection Rules

- projection preserves semantic intent of stage graph and invocation/transition contracts.
- projection preserves deterministic ordering vectors.
- projection preserves canonical ids and metadata schema versions.

### 7.2 Metadata Propagation

- metadata schema/version fields are preserved.
- canonical key ordering is preserved through projection.
- diagnostics emitted during projection are canonicalized and stable.

### 7.3 Persona and Capability Propagation

- persona and capability envelopes are forwarded as deterministic projection metadata.
- projection cannot erase required persona/capability constraints.

### 7.4 Distributed Propagation

- distributed lineage and replay markers are forwarded to EffectiveIR without reordering drift.
- distributed metadata remains declarative and deterministic.

### 7.5 Determinism Propagation

- ordering vectors and determinism profile ids are preserved.
- projection emits deterministic evidence fields needed by replay/debug surfaces.

### 7.6 Error Propagation

- projection failures emit canonical `E-IR-PROJECTION-*` or derivative family errors.
- projection errors include semantic boundary anchors and deterministic metadata.

### 7.7 Projection Invariants

- equal IR semantic inputs yield equal EffectiveIR semantic outputs.
- no nondeterministic map iteration may affect projection output.
- projection behavior is independent of runtime wall-clock/environment.

## 8. Invariants

### 8.1 Node Structure Invariants

- I-IR-STR-1: all IR v2 node families have schema-stable required fields.
- I-IR-STR-2: optional fields must be explicitly null or explicit value, never implicit omission when required by schema.

### 8.2 Ordering Invariants

- I-IR-ORD-1: stage/invocation/transition ordering is deterministic.
- I-IR-ORD-2: tie-break chains are deterministic and stable across equivalent runs.

### 8.3 Metadata Invariants

- I-IR-META-1: metadata schema and version are explicit.
- I-IR-META-2: metadata key ordering is canonicalized before hashing/projection.

### 8.4 Persona/Capability Invariants

- I-IR-PER-1: persona envelope is explicit and non-null on required boundaries.
- I-IR-CAP-1: capability envelope is explicit and non-null on required boundaries.
- I-IR-PC-1: projection cannot bypass persona/capability semantic constraints.

### 8.5 Determinism Invariants

- I-IR-DET-1: equivalent inputs yield equivalent IR canonical outputs.
- I-IR-DET-2: determinism profile and digest surfaces are stable.
- I-IR-DET-3: replay equivalence is stable for equivalent IR artifacts.

### 8.6 Distributed Invariants

- I-IR-DIST-1: distributed lineage markers are deterministic.
- I-IR-DIST-2: reconcile ordering markers are deterministic and idempotent.
- I-IR-DIST-3: distributed metadata does not alter local semantic meaning.

### 8.7 Error Semantics Invariants

- I-IR-ERR-1: every IR failure maps to one canonical error family/code.
- I-IR-ERR-2: deterministic tags are always present in canonical error envelopes.
- I-IR-ERR-3: equivalent failures preserve error order and envelope stability.

## 9. Contract Integration Section

### 9.1 Scena v2 Semantics Integration

- IR v2 consumes B2.1 scena semantics without syntax mutation.
- scena semantic annotations map into `MetadataIRv2`, `PersonaIRv2`, and `CapabilityIRv2`.

### 9.2 EffectiveIR v2 Semantics Integration

- IR v2 projection aligns with existing EffectiveIR deterministic and envelope rules.
- profile/posture/governance precedence remains unchanged.

### 9.3 Evaluator Contract Integration

- scena-evaluator metadata invariants are preserved through IR surfaces.
- evaluator-runtime required metadata markers are supported by projected IR metadata outputs.

### 9.4 Runtime Contract Integration

- IR projection outputs retain deterministic metadata needed by runtime intake and replay validation.
- runtime canonical error and distributed semantics can be reconstructed from projected metadata.

### 9.5 Determinism Contract Integration

- stable ordering and stable metadata rules are mandatory on all IR boundaries.
- digest surfaces are deterministic and schema-versioned.

### 9.6 Error Handling Contract Integration

- canonical error mapping is explicit for lowering and projection boundaries.
- recovery-related metadata is declarative and deterministic when present.

### 9.7 Replay/Debug Contract Integration

- replay/debug required marker fields are preserved across IR boundaries.
- projection does not drop required replay-equivalence surfaces.

## 10. Diagrams (Mermaid)

See: docs/design/diagrams/release-v1.0-path-b-b2.2-ir-v2.mmd

Included diagrams:

- IR v2 node families
- IR v2 metadata model
- IR -> EffectiveIR v2 projection
- IR v2 error propagation
- IR v2 determinism flow

## 11. ADR (full text)

Full ADR text is provided in:

- docs/adr/0077-ir-v2.md

## 12. SIDAS-B Audit Expansion

B2.2 expands SIDAS-B with dedicated IR v2 audit surfaces for:

- IR v2 syntax/structure validation
- IR v2 metadata semantics
- IR v2 lowering and projection correctness
- IR v2 determinism and digest stability
- IR v2 canonical error semantics
- IR v2 distributed semantics

## 13. Test Plan

### 13.1 IR Node-Family Tests

- schema and required-field tests for all v2 node families
- canonical identity construction tests for stages, transitions, invocations

### 13.2 IR Metadata Propagation Tests

- persona/capability metadata propagation tests
- distributed lineage propagation tests
- determinism profile and replay marker propagation tests

### 13.3 IR Determinism Tests

- ordering and tie-break stability tests
- canonical metadata ordering hash stability tests
- repeated-run semantic equivalence tests

### 13.4 IR Error Tests

- lowering-time canonical family/code tests
- projection-time canonical family/code tests
- deterministic error ordering and required-tag completeness tests

### 13.5 IR Distributed Semantics Tests

- partition/reconcile ordering marker stability tests
- distributed replay marker preservation tests
- local-vs-distributed semantic equivalence metadata tests

### 13.6 IR -> EffectiveIR Projection Tests

- deterministic projection output equivalence tests
- metadata/persona/capability/distributed propagation parity tests
- projection error deterministic classification tests

## 14. Final Summary

B2.2 defines a complete IR v2 semantic contract for Path B lane B2 by integrating existing frozen IR/EffectiveIR/lowering contracts, B2.1 scena semantics, evaluator/runtime metadata requirements, B1.3/B1.3.1 error semantics, replay constraints, and distributed determinism surfaces.

The design is intentionally compatibility-preserving and design-only. It formalizes IR v2 node families, metadata, determinism, error, distributed, and projection contracts while setting audit and test obligations for future implementation tranches without introducing code changes.
