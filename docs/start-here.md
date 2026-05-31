# Start Here

Status: Primary onboarding entrypoint
Audience: Developers, contributors, and agents

## What Is Chorais?

Chorais is a deterministic, governance-first execution platform for the Chord language. Start with:

- [Project overview](../README.md)
- [Runtime overview](runtime/overview.md)
- [Chord language overview](chord/language_overview.md)

## What Is Chord?

Chord is the language layer used to describe personas, clusters, assemblies, choruses, scenas, profiles, postures, and related governance surfaces.

Recommended reading:

- [Chord language overview](chord/language_overview.md)
- [Chord language specification](spec/chord/chord-language-spec.md)
- [Governance blocks](spec/chord/chord-governance-blocks.md)

## How The Pipeline Works

The canonical flow is:

1. Parse source into AST
2. Build IR
3. Build EffectiveIR
4. Materialize scena structures
5. Build runtime context and execute deterministically

Entry documents:

- [Scena -> runtime pipeline](scena/runtime_pipeline.md)
- [Effective IR](scena/effective_ir.md)
- [Runtime entrypoint](runtime/entrypoint.md)
- [Scena creation and ingestion](spec/runtime/scena-creation-ingestion-materialization-spec.md)

## How To Run Examples

Use the examples category first:

- [Examples landing page](examples/README.md)
- [Basic scena example](examples/basic_scena.md)
- [Provider scena example](examples/provider_scena.md)
- [Replay inspection example](examples/replay_inspection.md)

## How To Use Diagnostics

Diagnostics commands provide read-only inspection of the pipeline:

- `chord explain <file>`
- `chord inspect scena <file>`
- `chord inspect ir <file>`
- `chord inspect effective-ir <file>`

Read:

- [Developer guide](for-developers.md)
- [CLI diagnostics contributor notes](contributing/cli-diagnostics.md)

## How To Read Scena, IR, and EffectiveIR

Recommended order:

1. [Scena overview](scena/overview.md)
2. [Scena IR](scena/ir.md)
3. [Effective IR](scena/effective_ir.md)
4. [Chord IR semantic contract](spec/chord/chord-ir-semantic-contract-frozen-xm3.md)
5. [Chord scena semantic contract](spec/chord/chord-scena-semantic-contract-frozen-xm3.md)

## Where To Go Next

- [For Developers](for-developers.md)
- [For Contributors](for-contributors.md)
- [For Agents](for-agents.md)
- [Documentation index](index.md)
