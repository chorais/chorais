# Contributor Notes: Ecosystem Blueprints

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.blueprints

## Purpose

Define how contributors add, evolve, and govern deterministic ecosystem blueprints while preserving language/runtime freeze boundaries.

## Blueprint Ownership Boundaries

Blueprint contributors may change:

- blueprint manifests
- template bundles
- metadata and lifecycle state files
- blueprint documentation and indexes

Blueprint contributors must not change:

- chord or chorais implementation code
- runtime/compiler/scena/IR/EffectiveIR semantics
- CLI semantics

## Source of Truth Rules

- compatibility and semantic references must map to docs/spec
- governance and lifecycle references must map to docs/governance
- practical starter behavior must map to docs/examples where applicable

If blueprint guidance conflicts with durable contract docs, durable docs win.

## Blueprint Authoring Workflow

1. select blueprint category
2. create/update manifest with deterministic fields
3. add template payloads and parameter declarations
4. add provenance and compatibility links
5. validate deterministic rendering assumptions
6. update changelog and lifecycle state

## Lifecycle Guidance

- draft: exploratory and not default
- candidate: under review with validation evidence
- stable: approved for default consumption
- deprecated: replacement guidance required where possible
- retired: archived for lineage

## Review Checklist

- manifest fields complete and ordered
- compatibility envelope declared
- provenance links resolve
- no dynamic/network template behavior
- lifecycle transition is valid

## Agent and Automation Guidance

- keep manifest and parameter naming stable
- use explicit schema-aligned keys
- avoid hidden assumptions in template expansion
- ensure render outcomes are deterministic for identical inputs

## Future Tranche Expectations

- blueprint validation tooling implementation
- richer blueprint catalogs
- policy-driven blueprint quality scoring
- ecosystem docs-site integration refinements