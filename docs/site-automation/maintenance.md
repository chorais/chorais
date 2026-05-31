# Docs-Site Automation Maintenance Guide

## Maintenance Rules

- keep automation entries deterministic and versioned
- keep metadata schemas and entry fields aligned
- keep governance and release gate rules current
- preserve stable cross-links to ecosystem and docs artefacts

## Update Workflow

1. Update section automation.md and entries.
2. Update section usage examples for changed rules.
3. Update taxonomy and usage docs when structure changes.
4. Run golden/dark/fastlane test tiers.
5. Update Prompt D expansion notes when checks change.

## Governance Constraints

- no changes under chord/ or chorais/
- no scena/IR/EffectiveIR/runtime semantic changes
- no runtime dependency additions
