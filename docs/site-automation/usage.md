# Docs-Site Automation Usage Guide

## Workflow

1. Discover source surfaces for navigation, indexing, and cross-linking.
2. Validate metadata schemas for index, versioning, publishing, and diagrams.
3. Evaluate governance review, approval, and release gate rules.
4. Produce deterministic automation outputs and references.
5. Run Prompt D checks and golden/dark/fastlane validation.

## Lifecycle Rules

- draft: automation definitions under review
- ready: schemas and governance checks complete
- published: docs-site publish bundle approved
- deprecated: replacement path declared with migration links
- archived: historical automation snapshots retained as references

## Boundaries

- No runtime or compiler implementation logic is defined here.
- No code changes are made under chord/ or chorais/.
- References remain link-only to canonical ecosystem documents.

## Integration

- Blueprints provide core docs sources and taxonomy anchors.
- Scena patterns provide automation-linked examples.
- Provider catalogue supplies compatibility metadata references.
- Agent bundles provide ingestion-safe automation surfaces.
- Blueprint publishing metadata aligns docs-site release gate policy.
