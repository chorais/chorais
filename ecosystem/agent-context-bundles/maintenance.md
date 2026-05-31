# Agent Context Bundle Maintenance Guide

## Rules

- Keep bundles deterministic and minimal.
- Keep references link-only to canonical docs.
- Do not include secrets or non-deterministic payloads.
- Do not include runtime/compiler implementation code.

## Update Workflow

1. Update bundle.md and README.md.
2. Update curated-artifacts.md.
3. Update usage example.
4. Update test coverage in golden, dark, fastlane tiers.
5. Re-run bundle audit checks.
