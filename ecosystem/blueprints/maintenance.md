# Blueprint Maintenance Guide

## Maintenance Rules

- Every category must keep README, templates, usage examples, and cross-links current.
- New templates require deterministic placeholders and usage notes.
- Lifecycle updates must be documented in tranche/ADR references.
- Deprecated templates should remain discoverable with replacement guidance.

## Review Checklist

- Structural completeness (templates + docs + examples).
- Deterministic behavior and no network dependencies.
- Cross-links to docs site, IDE extensions, and CLI references.
- No changes under chord/ or chorais/ code surfaces.

## Governance Links

- ADR: ../../docs/adr/0064-blueprints.md
- Tranche design: ../../docs/design/tranches/ecosystem.blueprints.md
- Diagram: ../../docs/design/diagrams/blueprints/overview.mmd
