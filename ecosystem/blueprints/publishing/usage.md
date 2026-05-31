# Blueprint Publishing Usage Guide

## Workflow

1. Validate blueprint versioning intent and compatibility target.
2. Populate publishing metadata using the canonical schema.
3. Apply governance review and approval rules.
4. Confirm lifecycle state and release gate readiness.
5. Generate release notes and changelog entries.
6. Run Prompt D audit and golden/dark/fastlane tests.

## Boundaries

- No runtime or compiler implementation logic is defined here.
- No code changes are made under chord/ or chorais/.
- References remain link-only to canonical docs and ecosystem surfaces.

## Integration

- Blueprints consume publishing version and lifecycle contracts.
- Scena pattern library references publishing compatibility guidance.
- Provider capability catalogue aligns release metadata constraints.
- Agent context bundles ingest publishing governance artefacts.
