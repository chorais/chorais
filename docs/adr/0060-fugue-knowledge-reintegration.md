# ADR-0060: Fugue Knowledge Reintegration into Mainline Documentation

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.fugue-knowledge-reintegration.md)
- [Reclassification report](../../archive/fugue_docs/reclassification_report.md)

## Context

archive/fugue_docs contains mixed-content documentation:

- durable architectural and governance knowledge
- ADR-level rationale and contracts
- durable specs and examples
- ephemeral tranche logs, persona transcripts, and execution envelopes

Durable knowledge is currently under-discoverable in mainline docs, while archival integrity must be retained.

## Decision

Adopt a policy-based reintegration process driven by archive/fugue_docs/reclassification_report.md:

- RESTORE TO MAINLINE: move durable documents into docs/* mapped destinations.
- RESTORE WITH REWRITE: migrate after removing envelope/tranche-run framing.
- SPLIT: extract durable sections to docs/* and preserve ephemeral sections in archive.
- KEEP IN ARCHIVE: leave untouched.

Additional decisions:

- normalize flagged diagrams to Mermaid in docs/design/diagrams/
- deduplicate overlapping ADR topics during restoration
- repair cross-links and documentation navigation as part of migration
- prohibit code/test/runtime changes in this tranche

## Consequences

Positive:

- improved contributor and agent access to durable architecture and governance lineage
- preserved historical provenance for execution-era artefacts
- cleaner documentation topology with explicit durability boundaries

Trade-offs:

- one-time curation cost for split/rewritten files
- temporary reference churn while links are normalized

Risk controls:

- deterministic migration order
- strict adherence to reclassification matrix
- no-touch guarantee for KEEP IN ARCHIVE set

## Alternatives Considered

1. Keep all Fugue docs in archive only.
- Rejected: weak discoverability and fragmented lineage for active contributors.

2. Copy everything from archive to docs.
- Rejected: imports non-durable logs and envelope noise into mainline docs.

3. Rewrite only summary docs and ignore detailed contracts.
- Rejected: loses granular rationale and contract history.

## Status and Follow-up

This ADR governs the documentation-only fast-lane tranche developer-experience.fugue-knowledge-reintegration (Prompt B implementation).

Prompt B must produce:

- moved/restored docs per matrix
- split and rewritten artefacts per policy
- link and navigation repair
- migration summary and integrity checks
