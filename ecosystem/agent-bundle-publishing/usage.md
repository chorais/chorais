# Agent Bundle Publishing Usage Guide

## Workflow

1. Validate bundle versioning and compatibility targets.
2. Populate publishing metadata using canonical schema.
3. Apply governance review and approval rules.
4. Confirm lifecycle state and release gate readiness.
5. Generate release notes and changelog entries.
6. Run Prompt D checks and golden/dark/fastlane suites.

## Boundaries

- No runtime or compiler implementation logic is defined here.
- No code changes are made under chord or chorais.
- References remain link-only to canonical ecosystem documents.

## Integration

- Agent-context bundles are primary publishing sources.
- Scena pattern library and provider catalogue provide compatibility anchors.
- Blueprints and blueprint publishing provide governance parallels.
- Docs-site automation consumes publishing metadata and links.
