# Contributor Notes: Blueprints

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.blueprints

## Purpose

Define how contributors maintain the blueprint ecosystem under `ecosystem/blueprints/` with deterministic behavior and strict runtime/language boundaries.

## Blueprint Scope

Blueprint contributors may manage:

- blueprint templates and starter structures
- blueprint examples and documentation
- blueprint taxonomy and lifecycle metadata

Blueprint contributors must not modify:

- chord or chorais implementation code
- runtime/compiler/scena/IR/EffectiveIR semantics

## Required Blueprint Areas

- scena patterns
- persona patterns
- capability patterns
- provider patterns
- tests patterns
- project templates
- examples

## Maintenance Workflow

1. add/update blueprint template set
2. update category README and usage examples
3. update taxonomy and docs cross-links
4. validate deterministic assumptions
5. record lifecycle notes and changelog updates

## Review Checklist

- deterministic output expectations documented
- cross-links to docs site, IDEs, and CLI are present
- no runtime/compiler/language internals changed
- category and project-template coverage remains complete

## Future Tranche Expectations

- blueprint scaffolding implementation under ecosystem/blueprints
- richer validation automation
- lifecycle/deprecation tooling for blueprints