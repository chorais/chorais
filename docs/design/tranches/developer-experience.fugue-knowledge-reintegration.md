# Tranche Design: developer-experience.fugue-knowledge-reintegration

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Documentation and governance only
Date: 2026-05-31

## Intent

Reintegrate durable architectural, governance, and specification knowledge from archive/fugue_docs into the mainline documentation tree, using archive/fugue_docs/reclassification_report.md as the authoritative migration map.

This tranche preserves design lineage while keeping ephemeral execution artefacts archived.

## Scope

In scope:

- Restore durable files into:
  - docs/adr/
  - docs/spec/
  - docs/governance/
  - docs/design/architecture/
  - docs/design/diagrams/
  - docs/design/tranches/
  - docs/contributing/
  - docs/examples/
- Perform RESTORE WITH REWRITE normalization.
- Perform SPLIT extraction for mixed durable/ephemeral files.
- Deduplicate overlapping ADR topics (notably archive ADR 0014 and 0046 overlaps).
- Normalize flagged diagram docs to Mermaid in docs/design/diagrams/.
- Repair cross-links and update documentation navigation/index surfaces.
- Add a governing ADR for reintegration policy.

Out of scope:

- No modifications under chord/ or chorais/.
- No changes to tests/.
- No runtime/compiler/scena/IR/EffectiveIR changes.
- No new features, capabilities, or Fugue runtime reactivation.

## Boundaries and Constraints

- Follow archive/fugue_docs/reclassification_report.md exactly.
- Documentation-only tranche; no code changes are permitted.
- Preserve archival integrity: KEEP IN ARCHIVE files remain untouched.
- Preserve deterministic docs rendering and stable link targets.
- No new dependencies.

## Architectural Position

This tranche sits in the documentation governance lane and affects only knowledge topology:

- Source knowledge: archive/fugue_docs/
- Curation policy: reclassification report
- Reintegrated targets: docs/*
- Historical provenance: retained in archive for execution lineage

## Integration Points

Allowed surfaces:

- docs/adr/
- docs/spec/
- docs/governance/
- docs/design/
- docs/examples/
- docs/contributing/

Forbidden surfaces:

- chord/
- chorais/
- tests/
- runtime/scena/IR/effective-IR implementation files

## Acceptance Criteria

A. Documentation structure

- All RESTORE TO MAINLINE files moved to specified destinations.
- All RESTORE WITH REWRITE files normalized and de-enveloped.
- All SPLIT files separated into durable and ephemeral content.
- All KEEP IN ARCHIVE files unchanged.

B. ADR integrity

- Durable ADRs restored to docs/adr/.
- Overlaps consolidated and references repaired.
- Numbering normalized in mainline ADR sequence.

C. Spec integrity

- Durable specs restored to docs/spec/.
- Tranche-state sections left in archive or split out.

D. Governance integrity

- Durable governance docs restored to docs/governance/.
- Baseline/template/report scaffolds split as needed.

E. Architecture and diagrams

- Durable architecture docs restored to docs/design/architecture/.
- Diagram conversions completed for flagged files into Mermaid.

F. Contributor and examples

- Contributor method/testing guidance restored and rewritten for mainline use.
- Durable examples restored to docs/examples/.

G. Documentation integrity

- Internal links repaired.
- Navigation/index pages updated.
- Restored docs cross-link to archival lineage where relevant.

## Reintegration Flow

```mermaid
flowchart TD
    A[archive/fugue_docs/] --> B[reclassification_report.md]
    B --> C{Action Class}

    C -->|RESTORE TO MAINLINE| D[Move to docs/*]
    C -->|RESTORE WITH REWRITE| E[Rewrite and normalize]
    C -->|SPLIT| F[Extract durable section]
    C -->|KEEP IN ARCHIVE| G[No change]

    F --> H[Durable content to docs/*]
    F --> I[Ephemeral content remains archive]

    D --> J[Link repair and nav update]
    E --> J
    H --> J
    G --> K[Archival integrity retained]

    J --> L[Mainline knowledge graph]
    K --> M[Historical provenance graph]
    L --> N[Contributor and agent consumption]
    M --> N
```

## Rationale

- Durable architecture and governance knowledge should be directly discoverable in docs/.
- Execution transcripts and tranche envelopes remain valuable but should stay archival.
- Reintegrated docs strengthen contributor onboarding and agent context quality.
- The tranche preserves Fugue-era rationale without reintroducing Fugue as a runtime system.

## Alternatives Considered

1. Keep all content in archive only.
- Rejected: high discovery cost, weak mainline lineage visibility.

2. Bulk copy all archive docs into docs/.
- Rejected: imports non-durable execution artefacts and envelope noise.

3. Rewrite from scratch without preserving lineage.
- Rejected: loses historical traceability and explicit design rationale.

## Implementation Plan (Prompt B)

### 1. Execute migration matrix

- Use archive/fugue_docs/reclassification_report.md as authoritative source.
- Apply actions in deterministic order by file path.

### 2. Move RESTORE TO MAINLINE files

- Move files to mapped targets without semantic edits unless link normalization is required.

### 3. Process RESTORE WITH REWRITE files

- Remove Fugue envelope metadata blocks and tranche execution framing.
- Normalize headings, terminology, and references to mainline doc conventions.
- Preserve technical meaning and decision rationale.

### 4. Process SPLIT files

- Extract durable sections into target docs paths.
- Keep execution logs/transcripts and tranche-state sections in archive.
- Add cross-links between restored and archived artefacts.

### 5. ADR deduplication

- Consolidate overlapping ADR topics:
  - archive/fugue_docs/adr/0014-registry-version-compatibility-model.md
  - archive/fugue_docs/adr/0046-federation-readiness-contract.md
- Resolve into canonical mainline ADRs and update references.

### 6. Diagram normalization

- Convert flagged temporary/legacy diagram files to Mermaid.
- Place converted diagrams under docs/design/diagrams/ with stable names.
- Update inbound references.

### 7. Documentation navigation and links

- Update top-level documentation navigation/index surfaces.
- Validate no broken links among restored docs.

### 8. Governance recording

- Add reintegration ADR in docs/adr/.
- Record migration policy, constraints, and consequences.

### 9. Validation checklist

- No files changed outside docs/ and archive/fugue_docs allowed migration surfaces.
- KEEP IN ARCHIVE set remains untouched.
- Cross-links pass validation.
- Reintegration summary includes moved, split, rewritten, and deduplicated counts.

## Non-Goals

- No runtime or pipeline behavior changes.
- No CLI, test runner, compiler, or governance lane logic changes.
- No introduction of new architectural features.

## Related Artefacts

- [Reclassification report](../../../archive/fugue_docs/reclassification_report.md)
- [Reintegration ADR](../../adr/0060-fugue-knowledge-reintegration.md)
- [Reintegration overview diagram](../diagrams/fugue-knowledge-reintegration/overview.mmd)
- [Contributor notes](../../contributing/fugue-knowledge-reintegration.md)
