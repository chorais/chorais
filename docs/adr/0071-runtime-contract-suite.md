# ADR-0071: Runtime Contract Suite

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.runtime-contract-suite.md)
- [Contract suite diagram](../design/diagrams/runtime-contract-suite/overview.mmd)
- [Contributor notes](../contributing/runtime-contract-suite.md)

## Context

The ecosystem has blueprint, pattern-library, catalogue, bundle, publishing, and docs-site automation governance surfaces, but lacks a first-party runtime contract suite that defines deterministic, persona-safe interface contracts across scena, evaluator, runtime, provider, and capability boundaries.

Without this suite, contract expectations for metadata, determinism, error handling, and replay/debug semantics can drift across documentation surfaces.

## Decision

Adopt a first-party Runtime Contract Suite under `ecosystem/runtime-contract-suite/` with contract categories for scena-evaluator, evaluator-runtime, runtime-provider, runtime-capability, persona-enforcement, metadata, determinism, error-handling, replay-debug, governance, and examples.

This suite is documentation-only and does not modify evaluator/runtime/compiler behavior.

This ADR also approves Prompt D audit expansion with runtime-contract-suite structural, metadata, governance, determinism, and cross-link checks.

## Consequences

Positive:

- explicit governed contracts across scena -> evaluator -> runtime -> provider/capability flows
- deterministic and auditable metadata/invariant contract surfaces
- stronger persona safety and replay/debug governance traceability

Trade-offs:

- additional maintenance burden for contract and schema surfaces
- stricter release gate requirements for contract-suite updates

## Alternatives Considered

1. Keep contract expectations embedded across scattered docs and tests.
- Rejected: weak traceability and inconsistent governance coverage.

2. Implement contract semantics directly in runtime/evaluator code as part of this tranche.
- Rejected: out of scope; this tranche is ecosystem/tooling/governance only.

3. Delay runtime contract suite until distributed runtime expansion.
- Rejected: deterministic governance contracts are immediate prerequisites.

## Governance Notes

This ADR establishes the runtime contract governance gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/evaluator/runtime semantic changes
- deterministic, governed, and schema-backed contract surfaces
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Contract entries and references use stable lexical ordering.
2. Metadata and invariants avoid non-deterministic fields.
3. Persona enforcement, provider/capability invocation, and replay/debug contracts remain stable and explicit.
4. Audit and test outputs emit stable machine-readable outcomes.

## Audit Integration Notes

- Prompt D must include runtime-contract-suite structural, metadata, governance, determinism, and cross-link checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane test outputs feed contract-governance gate decisions.
