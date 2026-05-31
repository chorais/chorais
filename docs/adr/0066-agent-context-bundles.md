# ADR-0066: Agent Context Bundles

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.agent-context-bundles.md)
- [Bundle architecture diagram](../design/diagrams/agent-context-bundles/overview.mmd)
- [Contributor notes](../contributing/agent-context-bundles.md)

## Context

Chorais/Chord currently has strong durable docs and blueprint governance surfaces, but lacks a canonical set of ingestion-safe context bundles for agentic consumers.

Without first-party bundles, agent tooling must assemble context ad hoc, causing inconsistent scope, non-deterministic coverage, and governance drift risks.

## Decision

Adopt first-party Agent Context Bundles under `ecosystem/agent-context-bundles/` with canonical categories:

- scena
- ir
- effective-ir
- persona
- capability
- provider
- runtime-contract
- governance
- blueprints
- audit

Each bundle must define deterministic, minimal, ingestion-safe context with curated links and no runtime/compiler code.

This ADR also approves audit surface expansion by extending blueprint audit Prompt D with bundle structural, determinism, and governance checks.

## Consequences

Positive:

- consistent agent ingestion surfaces
- predictable bundle structure and governance alignment
- clearer release gate via golden/dark/fastlane validation

Trade-offs:

- increased documentation and curation maintenance overhead
- stricter deterministic constraints for bundle evolution

## Alternatives Considered

1. Keep context curation ad hoc across docs and examples.
- Rejected: inconsistent ingestion boundaries and weak determinism.

2. Generate bundles directly from runtime/compiler artefacts.
- Rejected: violates tranche boundary and introduces coupling risk.

3. Delay bundle work until registry and pattern-library integration.
- Rejected: bundles are a prerequisite for safe agent readiness.

## Governance Rules

The tranche enforces:

1. No modifications under `chord/` or `chorais/`.
2. No scena/IR/EffectiveIR/runtime/compiler semantic changes.
3. No runtime dependency additions.
4. Deterministic, minimal, ingestion-safe bundle content.
5. Acceptance criteria mapped to mandatory golden/dark/fastlane tests.

## Determinism Rules

1. Bundle inventories and references are maintained in stable lexical order.
2. Bundle docs avoid non-deterministic fields (timestamps, random IDs, ephemeral payloads).
3. Audit expansion checks for bundles must emit stable machine-readable sections.
4. Test suites must validate determinism without runtime/compiler execution.

## Governance Notes

This ADR establishes the agent-readiness gate for context distribution and requires audit integration before broader agent bundle enablement.
