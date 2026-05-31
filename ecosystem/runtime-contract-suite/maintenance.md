# Runtime Contract Suite Maintenance Guide

## Maintenance Rules

- keep contracts explicit, deterministic, and versioned
- keep invariants and metadata schemas aligned
- keep persona/provider/capability contracts synchronized with governance policy
- preserve stable cross-links to ecosystem and docs artefacts

## Update Workflow

1. Update category contract.md, invariants.md, and metadata-schema.md.
2. Update category entries and usage examples.
3. Update taxonomy and usage docs when structure changes.
4. Run golden/dark/fastlane test tiers.
5. Update Prompt D expansion notes when checks change.

## Governance Constraints

- no changes under chord or chorais
- no scena/IR/EffectiveIR/evaluator/runtime semantic changes
- no runtime dependency additions
