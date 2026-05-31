# ADR-0073: CLI Diagnostics Entrypoints Through Unified Adapter Pipeline

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
References: [docs/design/tranches/developer-experience.cli-diagnostics.md](docs/design/tranches/developer-experience.cli-diagnostics.md)

## Context

The project now has a unified execution path for run/test through test_runner adapters. Diagnostics commands are needed to inspect scena, IR, and EffectiveIR states in a freeze-safe, deterministic, read-only manner.

Without a clear decision, diagnostics could diverge by:

- calling direct internals from CLI
- introducing duplicate builder logic
- bypassing shared no-color/reporting behavior
- producing non-deterministic ad-hoc output

## Decision

Introduce diagnostics CLI entrypoints that exclusively use the adapter chain:

- load_chord_file
- build_scena
- build_ir
- build_effective_ir

Add command family:

- chord explain <file>
- chord inspect scena <file>
- chord inspect ir <file>
- chord inspect effective-ir <file>

Decision constraints:

- diagnostics are read-only
- diagnostics do not call runtime execution path
- diagnostics do not call replay/golden path
- output is deterministic and structured
- no-color behavior follows global CLI formatter policy

## Consequences

Positive:

- one consistent diagnostics model
- no freeze-surface drift in compiler/runtime internals
- lower maintenance via adapter reuse
- better contributor UX and future tooling foundation

Negative:

- diagnostics depth is limited to adapter-exposed artifacts
- additional orchestration branch in test_runner pipeline

Neutral:

- no change to run/test semantics
- no change to provider/capability contracts

## Rejected Alternatives

1. Diagnostics via direct internal builders from CLI.
- Rejected because it duplicates integration logic and increases drift risk.

2. Diagnostics via existing legacy chorais CLI helper pipeline.
- Rejected because it bypasses unified adapter path requirements.

3. Diagnostics merged into run/test output stream.
- Rejected because command purpose and output contracts become ambiguous.

## Compliance Notes

- Beta freeze compliance: preserved.
- Runtime/compiler internal modifications: none required.
- Determinism: output contract enforces stable ordering and read-only rendering.
