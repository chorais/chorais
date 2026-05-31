# Provider Capability Catalogue Usage Guide

## Workflow

1. Read provider and capability entries.
2. Validate provider-capability map constraints.
3. Validate metadata against schemas.
4. Check governance and lifecycle requirements.
5. Record audit results with Prompt D checks.

## Boundaries

- No runtime provider execution logic in catalogue.
- No capability execution logic in catalogue.
- Link-only references to canonical docs.

## Integration

- Blueprints consume provider and capability identifiers.
- Scena pattern library references compatibility constraints.
- Agent bundles ingest deterministic catalogue slices.
