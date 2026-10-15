# 2026-05-31 - C.language.contract-definition Language Definition + IR v2 Specification Session Log

## Intake

Tranche: C.language.contract-definition - Scena Language Definition + IR v2 Specification
Lane: C - Semantic Compiler and Language Definition
Type: Macro-Tranche (Design)
Authority stack:
- Release v1.0 Governance Charter
- Release v1.0 Lane C Persona Definition
- Release v1.0 Architecture Diagram
- Release v1.0 SIDAS-C
- Release v1.0 Tranche Overview
- spec/chord.ebnf authoritative syntax contract

## Objectives

1. Formalize scena language definition directly from EBNF.
2. Generate complete AST model from EBNF with one node per production and no patching.
3. Define deterministic scena semantics (execution, transitions, invocation, persona/capability, metadata, governance, registry, run, chorus binding).
4. Define IR v2 node/edge/metadata/determinism/error/distributed surfaces.
5. Define distributed metadata and persona/capability compile-time enforcement surfaces.
6. Publish authoritative C.language.contract-definition language contract document.
7. Update SIDAS-C with Section 21.1 tranche-specific surfaces.
8. Update Path C overview with C.language.contract-definition registration.

## Work Completed

- Parsed spec/chord.ebnf as authoritative syntax source.
- Produced comprehensive C.language.contract-definition contract at:
  - docs/design/language/release-v1.0-c.language.contract-definition.md
- Contract includes:
  - scena syntax contract anchoring
  - complete production-to-AST node coverage
  - scena semantics contract
  - IR v2 specification (nodes, edges, metadata, determinism, distributed, persona/capability, errors)
  - lowering/projection/static-analysis preconditions for C.compiler.contract-alignment/C.C

- Created Lane C SIDAS contract at:
  - docs/audit/release-v1.0-lane-c-sidas.md
- Added required tranche section:
  - Section 21.1 - C.language.contract-definition Language Definition + IR v2 Specification

- Created Path C overview at:
  - docs/design/tranches/release-v1.0-path-c-overview.md
- Added required C.language.contract-definition tranche registration and downstream consumer contract statements.

## Determinism and Integrity Notes

- EBNF authority preserved with no grammar edits.
- AST contract is one-production-per-node and explicitly enumerated.
- Semantics, metadata propagation, and IR surfaces defined as deterministic and statically enforceable.
- Runtime-only evaluator/provider logic excluded from IR v2 contract.

## Test Delta

No code/runtime behavior was changed in this tranche.
No test execution required for documentation-only artifact publication.

## Outcome

C.language.contract-definition tranche outputs are complete and published.
C.compiler.contract-alignment and C.C now have an authoritative language/AST/IR contract input baseline.
