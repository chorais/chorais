# B2.4 Compiler Pipeline v2 (Implementation)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md | docs/adr/0078-effective-ir-v2.md | docs/audit/release-v1.0-path-b-sidas.md | chord/pipeline_v2/pipeline.py | tests/unit/test_compiler_pipeline_v2_b24.py
Status: Implemented
Lane: B2 - Compiler and Language Semantics
Date: 2026-05-31

## 1. Scope

B2.4 implements compiler-only pipeline v2 logic without modifying runtime v2 modules or Path A surfaces.

Implemented package:

- chord/pipeline_v2

Implemented capabilities:

- Scena -> IR v2 lowering
- IR v2 -> EffectiveIR v2 projection
- EffectiveIR v2 -> semantic scena projection
- deterministic ordering, canonical metadata, digest surfaces
- deterministic distributed lineage and replay metadata propagation
- canonical deterministic error envelope emission
- scena-evaluator and evaluator-runtime handoff envelope construction

## 2. Lowering Implementation Notes

Implemented in:

- chord/pipeline_v2/lowering.py

Behavior:

- consumes `ScenaIR` and emits `ScenaIRv2`
- canonicalizes invocation and transition order by deterministic keys
- normalizes metadata into explicit persona/capability/distributed/determinism/replay/governance sections
- resolves transition targets to canonical stage ids
- emits canonical lowering-time error envelope on unknown transition targets:
  - `E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET`

## 3. Projection Implementation Notes

Implemented in:

- chord/pipeline_v2/projection.py

Behavior:

- consumes `ScenaIRv2` and emits `EffectiveScenaIRv2`
- preserves deterministic stage/invocation/transition ordering
- propagates metadata/persona/capability/distributed/determinism without semantic loss
- validates projection-time metadata and graph integrity
- emits canonical projection-time errors:
  - `E-EIR-METADATA-MISSING-SCHEMA-VERSION`
  - `E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE`

## 4. Determinism Implementation Notes

Implemented in:

- chord/pipeline_v2/ordering.py
- chord/pipeline_v2/semantic_projection.py

Behavior:

- canonical JSON serialization with stable key ordering
- SHA-256 digest surfaces for semantic, ordering, and metadata vectors
- deterministic error vector ordering helper
- deterministic projection and semantic reconstruction order guarantees

## 5. Distributed Implementation Notes

Implemented in:

- chord/pipeline_v2/lowering.py
- chord/pipeline_v2/handoff.py

Behavior:

- propagates distributed lineage fields:
  - partition, lease, commit, reconcile, replay_collector
- preserves optional distributed lineage vector in deterministic order
- projects distributed metadata into evaluator-runtime envelope

## 6. Error Implementation Notes

Implemented in:

- chord/pipeline_v2/errors.py
- chord/pipeline_v2/lowering.py
- chord/pipeline_v2/projection.py

Behavior:

- canonical deterministic error envelope model (`ErrorEnvelopeV2`)
- deterministic metadata key ordering in error payload
- explicit semantic boundary attribution
- explicit determinism profile attribution

## 7. Handoff Envelope Implementation Notes

Implemented in:

- chord/pipeline_v2/handoff.py

Produced envelopes:

- scena-evaluator envelope
- evaluator-runtime envelope

Metadata included:

- persona markers
- capability markers
- determinism profile and digest markers
- replay/debug markers
- distributed lineage markers

## 8. Tests

Implemented test suite:

- tests/unit/test_compiler_pipeline_v2_b24.py

Coverage:

- lowering mapping and deterministic ordering
- projection mapping and propagation
- repeated-run determinism and digest stability
- replay equivalence surfaces
- distributed lineage and metadata propagation
- contract envelope required metadata fields
- lowering and projection error emission

Validation evidence:

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 10 passed

## 9. Boundary Compliance

- no runtime v2 module modifications
- no Path A surface modifications
- no external network or I/O integrations introduced
- implementation is compiler-only and deterministic

## 10. Fix-Forward B2.4.1

Date: 2026-05-31
Status: Implemented

This fix-forward tranche addresses only the B2.4 validation gate gaps.

### 10.1 Canonical Error-Family Coverage

- expanded canonical pipeline error code-to-family mapping in `chord/pipeline_v2/errors.py`
- added IR v2 metadata/identity boundary checks in `chord/pipeline_v2/lowering.py`
- added EffectiveIR v2 metadata/projection boundary checks in `chord/pipeline_v2/projection.py`
- all emitted errors now use canonical deterministic envelopes via canonical code registry

### 10.2 Persona/Capability Enforcement

- added explicit enforcement in `chord/pipeline_v2/semantic_projection.py`
- enforced invariants:
  - complete persona markers required
  - capability id required when invocations are present
  - provider candidates required for capability-bound invocation kinds
- rejection paths emit deterministic canonical semantic error envelopes

### 10.3 Contract-Compliance Test Deepening

- strengthened `tests/unit/test_compiler_pipeline_v2_b24.py` from field-presence checks to semantic assertions
- added deterministic envelope semantics assertions for all active pipeline error families
- added deterministic runtime envelope replay and digest assertions across repeated runs

Validation evidence:

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 20 passed
