# Contributor Notes: Fugue Knowledge Reintegration

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.fugue-knowledge-reintegration

## Purpose

This guidance explains how durable knowledge restored from archive/fugue_docs should be organized and maintained in the mainline docs tree.

Primary policy source:

- archive/fugue_docs/reclassification_report.md

## Durable Knowledge Topology

Durable artefacts should live in:

- docs/adr/ for decisions and rationale lineage
- docs/spec/ for technical contracts and invariants
- docs/governance/ for policy semantics and oversight guidance
- docs/design/architecture/ for architecture decomposition and boundaries
- docs/design/diagrams/ for Mermaid diagrams and conceptual flows
- docs/design/tranches/ for curated tranche-level design intent
- docs/examples/ for durable usage examples
- docs/contributing/ for methodology and contributor workflows

Ephemeral execution artefacts remain in archive/fugue_docs.

## How Contributors Should Use Restored Docs

- Start with ADRs for rationale and decision history.
- Use specs for contract-level implementation constraints.
- Use governance docs for policy boundaries and invariants.
- Use design docs and diagrams for architecture context and decomposition.
- Use examples for concrete usage patterns.

When adding new docs, classify them as durable vs ephemeral at creation time.

## How Agents and LLMs Should Use Restored Docs

Preferred retrieval order for architectural tasks:

1. docs/adr/
2. docs/spec/
3. docs/governance/
4. docs/design/architecture/ and docs/design/diagrams/
5. docs/contributing/ and docs/examples/

Use archive/fugue_docs only for historical context, not as default source of current durable policy.

## Documentation Hygiene for Future Tranches

For each future tranche:

- include a durability classification step
- avoid embedding run-state envelopes in durable docs
- split mixed files early
- maintain link integrity after migration
- update navigation/index pages in the same tranche

Never move KEEP IN ARCHIVE artefacts into mainline docs unless reclassification is explicitly approved.

## Reintegration Maintenance Checklist

- verify action mapping against reclassification report
- confirm no code/test/runtime files were touched
- ensure Mermaid diagrams render and links resolve
- add or update ADR when migration policy changes
- provide migration summary with moved/split/rewritten counts
