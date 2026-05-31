# Agent Bundle Publishing Maintenance Guide

## Maintenance Rules

- keep publishing entries deterministic, explicit, and versioned
- keep metadata schema and entry fields aligned
- keep governance and lifecycle surfaces synchronized with release policy
- preserve stable cross-links to ecosystem and docs artefacts

## Update Workflow

1. Update section publishing.md and entries.
2. Update section usage examples for changed policy.
3. Update taxonomy and usage docs when structure changes.
4. Run golden/dark/fastlane tests for publishing tranche.
5. Update Prompt D expansion notes when audit checks change.

## Governance Constraints

- no changes under chord/ or chorais/
- no scena/IR/EffectiveIR/runtime semantic changes
- no runtime dependency additions
