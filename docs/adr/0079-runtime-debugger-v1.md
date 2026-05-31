# ADR-0079: Runtime Debugger v1

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md | docs/design/tranches/release-v1.0-path-b-b1.1-runtime-loop-v2-design.md | docs/design/tranches/release-v1.0-path-b-b1.3-error-propagation-recovery-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.4-compiler-pipeline-v2-implementation.md | docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd | docs/audit/release-v1.0-path-b-sidas.md
Status: Accepted (B3.1 Design, B3.2 Implementation)
Date: 2026-05-31

## Context

Path B lane B3 requires a first-class runtime debugger design that can inspect scena, IR, EffectiveIR, evaluator, and runtime boundaries without changing semantics.

B3.1 must consume and align with existing normative contracts:
- Runtime Loop v2 semantics (B1.1)
- Error Propagation and Recovery v2 semantics (B1.3)
- IR v2 and EffectiveIR v2 semantic contracts (B2.2 and B2.3)
- Compiler pipeline v2 handoff envelope outputs (B2.4 and B2.4.1)
- Determinism, replay/debug, and error-handling contracts in runtime-contract-suite

Without a formal ADR, debugger behavior may drift from replay and determinism contracts, causing non-auditable debugging and misleading equivalence verdicts.

## Decision

Adopt Runtime Debugger v1 as a deterministic observability layer with explicit design contracts for:

1. debugger architecture and boundary adapters,
2. deterministic stepping model,
3. deterministic breakpoint model,
4. canonical state capture and snapshot digest model,
5. replay alignment and drift detection model,
6. distributed lineage visualization and stepping model,
7. canonical error and recovery debugging model,
8. developer-facing command and UI surfaces,
9. SIDAS-B audit obligations and test planning.

The debugger is contract-consumptive and must not redefine runtime semantics, determinism rules, or replay equivalence rules.

## Scope and Boundaries

In scope:
- debugger design semantics for stepping, breakpoints, state capture, replay alignment, distributed debugging, and error/recovery visualization
- design-time audit and test obligations for B3.1
- deterministic interaction with scena-evaluator and evaluator-runtime envelopes

Out of scope:
- runtime implementation changes
- provider execution behavior changes
- replay contract mutation
- Path A surface mutation
- ecosystem or network integrations

## Consequences

Positive:
- consistent, deterministic debugging model across compiler-runtime boundary
- explicit replay and digest alignment surfaces for drift diagnosis
- improved auditability through SIDAS-B expansion

Trade-offs:
- larger design and validation matrix for debugger behavior
- strict deterministic UI behavior limits ad hoc interactive shortcuts

Risks:
- over-coupling debugger views to envelope fields that may evolve in later tranches
- ambiguity between local and distributed timelines if lane projection is not canonical

Mitigations:
- schema-versioned envelope inspection layer
- canonical distributed ordering keys in timeline model
- explicit mismatch-domain taxonomy for replay drift

## Alternatives Considered

1. Build debugger as a generic trace UI with weak contract coupling.
- Rejected: insufficient for deterministic replay alignment and semantic auditability.

2. Defer debugger design until after additional runtime implementation tranches.
- Rejected: delays observability semantics needed for B-lane validation discipline.

3. Merge debugger concerns into B1 runtime semantics tranches.
- Rejected: lane separation requires B3 ownership for tooling and observability.

## Governance and Compliance Notes

- B3.1 is design-only and within Path B authority.
- No Path A surfaces are modified.
- No runtime semantic contracts are superseded.
- No external integrations are introduced.

## Determinism Notes

Runtime Debugger v1 determinism requirements:
- canonical event ordering and deterministic cursor progression
- deterministic breakpoint resolution for equivalent traces
- canonical snapshot key ordering and digest stability
- replay alignment using normative digest surfaces
- distributed timeline ordering using canonical lineage keys

## Replay and Distributed Semantics Notes

- replay equivalence remains governed by replay contract; debugger only visualizes and diagnoses drift
- distributed replay alignment must preserve local semantic equivalence for equivalent traces
- partition/lease/commit/reconcile markers are first-class debugger surfaces

## SIDAS-B Integration Notes

ADR-0079 expands SIDAS-B with B3.1 audit surfaces for:
- stepping semantics
- breakpoint semantics
- state capture semantics
- replay alignment semantics
- distributed debugging semantics
- error/recovery debugging semantics

## Implementation Follow-on

B3.1 is design-only.

Implementation is deferred to follow-on B3 implementation tranches and must preserve this ADR unless superseded by approved ADR.

## B3.2 Implementation Record

Status update: Implemented for Path B B3.2 Runtime Debugger v1.

Implemented modules:

- `chorais/runtime/runtime_debugger_v1.py`

Implemented capabilities:

- deterministic debugger session coordinator and command dispatcher
- deterministic stepping engine and replay-cursor-aware stepping constraints
- deterministic breakpoint engine with canonical priority and lexical tie-break
- deterministic state capture engine with canonical snapshot digests
- replay alignment engine with mismatch-domain detection and canonical envelope diffing
- distributed debugging engine with lineage lane projection and ordering
- schema-aware envelope inspection for scena-evaluator/evaluator-runtime/error envelopes
- debugger pane and command data models

## B3.2 Determinism Notes

B3.2 determinism implementation includes:

- stable step resolution for equivalent timeline inputs
- canonical breakpoint resolution ordering
- canonical snapshot payload normalization and digest stability
- stable envelope diff path ordering
- stable distributed lane ordering by logical-time/event-id/event-index tie-break chain

## B3.2 Distributed Semantics Notes

B3.2 distributed semantics implementation includes:

- deterministic lineage lane modeling for partition/lease/commit/reconcile/replay-collector markers
- deterministic step-to-distributed-event semantics
- distributed replay alignment checks preserving local/distributed equivalence expectations

## B3.2 Replay Alignment Notes

B3.2 replay alignment implementation includes:

- replay-to-debugger cursor alignment
- mismatch-domain surfacing for ordering/metadata/replay cursor drift classes
- digest surface extraction (semantic/order/metadata/transition vector)
- canonical envelope diffing for drift diagnostics

## B3.2 Validation Evidence

- `pytest tests/unit/test_runtime_debugger_v1_b32.py -q` -> 20 passed

## B3.2.1 Golden, Dark, and User Documentation Record

Status update: Implemented for Path B B3.2.1 Runtime Debugger v1 Golden/Dark Tests plus End-User Documentation.

Rationale:

- golden tests provide deterministic conformance evidence for nominal debugger workflows
- dark tests provide deterministic failure and divergence evidence for adverse conditions
- user documentation provides stable operator guidance for command semantics, replay alignment, distributed lineage, and error-chain inspection

Determinism, distributed, and replay notes:

- golden and dark suites assert stable cursor movement, stable mismatch classification, and stable diff ordering
- distributed divergence tests assert deterministic detection for partition/reconcile/commit drift surfaces
- replay mismatch tests assert deterministic mismatch-domain reporting and mismatch-gated stepping behavior

Documentation rationale:

- user guide formalizes practical debugging workflows and interpretation of drift/error surfaces
- examples cover both nominal and adverse debugging scenarios to reduce operator ambiguity
