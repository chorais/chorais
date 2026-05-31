# Scena Pattern Maintenance Guide

## Maintenance Rules

- preserve deterministic template structure
- preserve metadata correctness and governance notes
- keep cross-links valid across blueprint and bundle surfaces
- keep pattern categories complete

## Update Workflow

1. Update category pattern.md and README.md.
2. Update templates and examples.
3. Update taxonomy and usage docs if categories shift.
4. Run golden/dark/fastlane tests.
5. Update audit expansion notes when Prompt D checks change.

## Governance Checks

- no changes under chord/ or chorais/
- no scena/IR/EffectiveIR/runtime semantic changes
- no runtime dependency additions
