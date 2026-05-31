# Standard Library Layout

This directory stores versioned standard-library personas and clusters.

## Structure

- `personas/<snake_case_persona_name>/<version>/<snake_case_persona_name>.chord`
- `clusters/<snake_case_cluster_name>/<version>/<snake_case_cluster_name>.chord`

## Conventions

1. `<persona_name>` and `<cluster_name>` are lowercase snake_case.
2. `<version>` is semantic version (`MAJOR.MINOR.PATCH`).
3. The chord filename stem must match the artifact directory name.

Examples:

- `personas/analyst/1.0.0/analyst.chord`
- `clusters/debate_cluster/1.0.0/debate_cluster.chord`

## Why this structure

- Supports multiple versions cleanly.
- Future-proofs for support files per version (e.g. prompts, fixtures, docs, metadata).
- Makes discovery deterministic for registry loaders and regression test harnesses.

## Package boundary note

- Chord is the language package (grammar/parser/IR/validation/emitter/stdlib tooling).
- Chorais is the runtime package (execution/runtime/providers/memory/safety).
- Standard library loading and import-graph tooling in this folder intentionally belong to Chord.
