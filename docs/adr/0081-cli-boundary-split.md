# ADR-0081: CLI Boundary Split

Category: ADRs
Related: docs/adr/0080-debugger-cli-integration.md | docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md | docs/design/tranches/release-v1.0-path-b-b3.4.split-cli-boundary-audit-command-surface-split-design.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | chorais/cli/main.py | chord/cli.py | pyproject.toml
Status: Accepted (Design)
Date: 2026-05-31

## Context

Path B currently exposes language and runtime commands through a mixed parser surface, and packaging maps both `chord` and `chorais` scripts to the same entrypoint module. This creates governance ambiguity and a risk of domain drift:

- language commands can appear under runtime naming
- runtime debugger commands can appear under language naming
- editor adapters cannot rely on stable domain roots
- future distributed runtime tooling lacks a dedicated command namespace

B3.4 and B3.4.1 delivered runtime debugger CLI implementation and tests/docs. B3.4.SPLIT is required to lock the command boundary model for the rest of Lane B3.

## Decision

Adopt a three-root canonical CLI model with strict domain ownership:

1. `chord` for language/compiler/static analysis only.
2. `chorais` for runtime execution and runtime observability only.
3. `sutarti` for distributed runtime operational surfaces.

Additional decisions:

- tooling commands are canonical subcommands under `chorais` (Option A).
- optional first-class wrappers (`chorais-debug`, etc.) are allowed as compatibility aliases only.
- mixed-root command patterns are deprecated with deterministic migration diagnostics.

## Rationale

- Enforces governance boundary: Chord language vs Chorais runtime.
- Stabilizes API surfaces for VSCode and Zed integrations.
- Preserves deterministic output and error contracts under one runtime root.
- Prevents command taxonomy drift as B3 adds trace/profile/lineage tooling.
- Enables distributed runtime operations to evolve independently under `sutarti`.

## Governance Boundaries

Mandatory boundaries after adoption:

- `chord` must not expose runtime stepping/replay/distributed commands.
- `chorais` must not expose parser/lint/format/compiler artifact commands.
- `sutarti` must remain runtime-distributed only and contract-consumptive.
- Cross-domain behavior must go through explicit transport adapters, not direct command leakage.

## Alternatives Considered

1. Keep current mixed root and rely on naming conventions.
- Rejected: high risk of future command drift and governance violations.

2. Use first-class standalone tooling commands only (`chorais-debug`, etc.).
- Rejected as canonical model: fragments discovery and editor integration contracts.

3. Collapse distributed operations into `chorais distributed` only.
- Rejected as sole model: does not provide an operationally isolated distributed namespace for future expansion.

## Consequences

Positive:

- clear command ownership and stable migration target
- deterministic UX and output behavior can be enforced per domain root
- improved IDE automation reliability

Trade-offs:

- migration burden for legacy mixed-root invocations
- temporary alias surface increases short-term maintenance complexity

## Compatibility and Migration Notes

- one release-cycle deprecation window for moved commands
- deterministic deprecation payload must include replacement command and removal release
- compatibility aliases remain non-canonical and must delegate without semantic changes

## Future-Proofing Notes

- reserve `sutarti` for future distributed execution and lineage tools
- reserve runtime tooling namespaces under `chorais` (`trace`, `profile`, `lineage`)
- require schema-versioned JSON outputs for editor integrations on all runtime observability commands

## Distributed Runtime Naming

The distributed runtime root command is reserved as `sutarti`.

- `sutarti` is the canonical distributed-runtime namespace for Path B and forward lanes.
- legacy placeholder naming forms (for example, `chorais-dist`) are non-canonical and must not be used in new docs, tests, or editor bindings.
- VSCode and Zed integrations should bind distributed-runtime invocation surfaces to `sutarti`.
