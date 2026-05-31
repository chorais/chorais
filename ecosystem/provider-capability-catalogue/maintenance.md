# Provider Capability Catalogue Maintenance Guide

## Maintenance Rules

- keep entries deterministic and versioned
- keep metadata schema and entry fields aligned
- keep governance and lifecycle docs current
- preserve stable cross-links and identifier conventions

## Update Workflow

1. Update section catalogue.md and entries.
2. Update examples for changed rules.
3. Update taxonomy/usage docs when structure changes.
4. Run golden/dark/fastlane test tiers.
5. Update Prompt D expansion notes if checks change.

## Governance Constraints

- no changes under chord/ or chorais/
- no scena/IR/EffectiveIR/runtime semantic changes
- no runtime dependency additions
