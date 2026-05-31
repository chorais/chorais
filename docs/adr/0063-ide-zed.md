# ADR-0063: Official Zed Extension for Chord

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.ide-zed.md)
- [IDE VS Code ADR](0062-ide-vscode.md)

## Context

Chord has a first-party VS Code extension design and implementation path, but no first-party Zed integration. Developers using Zed currently lack native support for Chord/scena syntax highlighting, snippets, docs-linked hover guidance, command adapters for CLI actions, and inline diagnostics.

The project needs a second official editor integration optimized for speed-oriented and agentic workflows while preserving frozen runtime and language boundaries.

## Decision

Adopt a first-party Zed extension under `editors/zed/chord/` with these boundaries:

- lexical syntax highlighting for Chord/scena, IR, and EffectiveIR
- snippets for common authoring patterns
- static hover documentation with docs-site links
- command-palette integration shelling out to existing CLI commands
- inline diagnostics derived from explain/inspect output parsing
- minimal Zed-native LSP configuration stub, no server implementation

The extension is tooling-only and does not own parsing semantics, lowering semantics, runtime semantics, or governance logic.

## Consequences

Positive:

- first-party editor support for Zed users
- reduced context switching by exposing CLI workflows in-editor
- improved docs discoverability from hover/link surfaces
- preserved freeze boundaries by consuming existing command/doc interfaces

Trade-offs:

- diagnostics quality is bounded by CLI output structure
- hover content requires periodic synchronization with durable docs
- placeholder LSP config introduces future-facing maintenance surface

## Alternatives Considered

1. Defer Zed support and rely only on VS Code.
- Rejected: excludes a growing editor workflow used for high-speed and agentic development.

2. Build a full language server first for Zed.
- Rejected: exceeds scope and freeze constraints.

3. Implement commands by reusing runtime internals directly.
- Rejected: tooling layer should integrate through existing CLI contracts.

4. Embed docs content directly in extension assets.
- Rejected: violates docs-content boundary and increases drift risk.

## Documentation Lifecycle Rules

- extension behavior docs live with the extension and in tranche-level docs
- hover content must trace to durable sources in `docs/spec/`, `docs/governance/`, and `docs/examples/`
- docs-site is linked only; not embedded as canonical extension content
- future full-LSP tranches should supersede this ADR only when semantic capabilities are implemented

## Tooling Taxonomy Rules

- syntax assets are lexical, not semantic authorities
- snippets are assistive templates, not normative executable guarantees
- command definitions are adapters over existing CLI behavior
- diagnostics reflect CLI-derived confidence and must avoid false precision

## Governance Notes

This ADR authorizes tooling and editor-integration scaffolding only. It does not authorize changes to language, runtime, scena, IR, EffectiveIR, or CLI internals.