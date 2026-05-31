# Tranche Design: developer-experience.ide-zed

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Tooling and editor integration only
Date: 2026-05-31

## Intent

Create the first official Zed editor extension for the Chord language under `editors/zed/chord/`.

The extension provides deterministic, offline-friendly editor ergonomics for Chord and scena authoring without modifying compiler, runtime, or language semantics. It adds syntax highlighting, snippets, static hover docs, command-palette actions backed by the CLI, inline diagnostics from CLI explain/inspect, docs-site links, and a minimal Zed-native LSP configuration stub.

## Scope

In scope:

- Zed extension scaffold under `editors/zed/chord/`
- extension manifest and deterministic extension layout
- syntax highlighting grammars for:
  - Chord/scena
  - IR
  - EffectiveIR
- snippets for:
  - scena
  - persona
  - capability
  - provider
  - test
  - basic scena patterns
- static hover documentation sourced from `docs/spec/` and `docs/governance/` with docs-site links
- command-palette actions shelling out to:
  - `chord run`
  - `chord test`
  - `chord explain`
  - `chord inspect scena`
  - `chord inspect ir`
  - `chord inspect effective-ir`
- inline diagnostics from CLI explain/inspect output
- minimal Zed-native LSP config stub (no server implementation)
- extension documentation:
  - `README.md`
  - `CHANGELOG.md`
  - `CONTRIBUTING.md`

Out of scope:

- no changes under `chord/` or `chorais/`
- no scena, IR, EffectiveIR, compiler, or runtime modifications
- no provider or capability registry implementation work
- no distributed execution work
- no full LSP implementation
- no JetBrains integration
- no network-backed docs retrieval

## Boundaries and Constraints

- Must not modify code under `chord/` or `chorais/`.
- Must not modify scena, IR, EffectiveIR, runtime, or compiler internals.
- Must not introduce runtime dependencies into main project surfaces.
- Must not embed docs-site content directly; links only.
- Must not implement full LSP features in this tranche.
- Must preserve Beta freeze by containing all implementation in tooling/documentation surfaces.
- Must remain deterministic in extension structure, command dispatch, and static assets.

## Architectural Position

This tranche creates a Zed editor adapter layer above the frozen Chord/Chorais execution stack.

The extension consumes existing stable surfaces:

1. durable docs knowledge in `docs/spec/`, `docs/governance/`, and `docs/examples/`
2. existing CLI command surface for run/test/explain/inspect
3. docs-site URLs as outbound links only
4. Zed-native LSP configuration placeholder for future semantic features

The extension does not own parsing semantics, lowering semantics, or runtime behavior.

## Control Model

The Zed extension is composed of six deterministic subsystems:

1. extension manifest and activation surface
2. syntax grammars for Chord/scena, IR, and EffectiveIR
3. snippet registration
4. static hover metadata table
5. CLI command adapter and output routing
6. diagnostics adapter from CLI explain/inspect output

The LSP configuration stub is explicitly non-functional and reserved for future tranches.

## Integration Points

Allowed surfaces:

- `editors/zed/chord/`
- `docs/spec/`
- `docs/governance/`
- `docs/design/`
- `docs/examples/`
- docs-site URLs (links only)
- existing Chord CLI command surface

Forbidden surfaces:

- `chord/`
- `chorais/`
- `tests/`
- scena / IR / EffectiveIR internals
- runtime / compiler internals

## Acceptance Criteria

A. Zed extension structure

- Complete extension exists under `editors/zed/chord/`.
- Includes:
  - `extension.json`
  - `syntaxes/chord.sublime-syntax` or tree-sitter grammar
  - `syntaxes/ir.sublime-syntax`
  - `syntaxes/effective-ir.sublime-syntax`
  - `snippets/*.json`
  - `commands/*.json`
  - `diagnostics/*.json`
  - `README.md`
  - `CHANGELOG.md`
  - `CONTRIBUTING.md`

B. Syntax highlighting

- scena keywords highlighted
- persona/capability/provider blocks highlighted
- scena expressions highlighted
- scena metadata blocks highlighted
- IR and EffectiveIR JSON highlighted

C. Snippets

- scena template
- persona template
- capability template
- provider template
- test template
- basic scena patterns

D. Hover documentation

- static hover text for scena keywords
- static hover text for persona/capability/provider constructs
- static hover text for IR/EffectiveIR keys
- docs-site links included

E. Command palette integration

- command actions shell out to CLI for run/test/explain/inspect
- stdout/stderr captured and surfaced in Zed output surfaces

F. Inline diagnostics

- diagnostics derived from CLI explain/inspect output
- errors and warnings surfaced inline
- no LSP semantic logic beyond shell-out parsing

G. Minimal LSP configuration

- Zed-native LSP config stub exists
- no server implementation

H. Documentation

- extension README, CHANGELOG, and CONTRIBUTING docs added

I. Determinism

- deterministic extension scaffold and behavior
- no network dependency required

## Current Observations

The current toolchain supports CLI-driven execution and diagnostics but has no first-party Zed integration for:

- Chord/scena syntax highlighting
- snippets
- static hover documentation
- CLI-backed command palette flow
- inline diagnostics in Zed

This tranche closes that tooling gap without changing frozen language/runtime surfaces.

## Design Model

### 1. Extension shell

`editors/zed/chord/` contains the deterministic manifest, language assets, command mappings, diagnostics mapping config, and docs.

### 2. Language assets

Zed syntax support uses lexical grammars (Sublime-style syntax or equivalent) and avoids claiming full semantic parse authority.

### 3. Hover data

Static hover records map common Chord/scena/IR concepts to concise summaries and docs-site links.

### 4. Command adapter

Command palette actions delegate to existing CLI commands. The extension does not replicate execution semantics.

### 5. Diagnostics adapter

Diagnostics parse CLI explain/inspect structured output when available, with deterministic text fallback and conservative inline placement.

### 6. LSP placeholder

A minimal Zed-native LSP configuration exists as a future integration placeholder only.

## Documentation Inputs for Hover and Links

Primary hover/doc sources:

- `docs/spec/chord/`
- `docs/spec/runtime/`
- `docs/governance/`
- `docs/examples/`

Preferred hover topics:

- `scena`
- `persona`
- `capability`
- `provider`
- `assembly`
- `chorus`
- `profile`
- `posture`
- IR and EffectiveIR key fields

Hover payloads should stay concise and link-oriented.

## Command Model

Command palette surface maps directly to CLI:

- `Chord: Run` -> `chord run <active-file>`
- `Chord: Test` -> `chord test <active-file>`
- `Chord: Explain` -> `chord explain <active-file>`
- `Chord: Inspect Scena` -> `chord inspect scena <active-file>`
- `Chord: Inspect IR` -> `chord inspect ir <active-file>`
- `Chord: Inspect EffectiveIR` -> `chord inspect effective-ir <active-file>`

The active document is the default target. Invalid file/workspace states should fail clearly and deterministically.

## Diagnostics Model

Diagnostics priority order:

1. structured CLI output parsing path for explain/inspect
2. deterministic text parsing for known diagnostic lines
3. output-only fallback when span precision is not trustworthy

Prompt B should prioritize correctness and conservative mapping over speculative diagnostics.

## Security and Offline Posture

- no internet required
- no telemetry required
- no remote docs fetch
- no mutation of user source except explicit snippet insertion and user-invoked commands
- docs-site references remain outbound links only

## Alternatives Considered

1. Build full LSP first.
- Rejected: exceeds scope and freeze envelope.

2. Add snippets/grammar only with no command or diagnostics integration.
- Rejected: insufficient official editor experience.

3. Modify CLI/runtime surfaces for editor convenience.
- Rejected: tooling tranche must consume existing interfaces only.

4. Bundle docs-site content directly for hovers.
- Rejected: violates docs-content boundary and increases drift risk.

## Risks and Mitigations

- CLI output format drift could affect diagnostics parsing.
  - Mitigation: structured parsing first, fallback parser documented, conservative inline publishing.

- Lexical grammar may under/over-highlight edge cases.
  - Mitigation: keep lexical scope narrow and document known limits.

- Hover content may drift from durable docs.
  - Mitigation: contributor guidance enforces source-of-truth alignment.

- Placeholder LSP may be misread as fully supported.
  - Mitigation: explicit non-functional labeling in README and manifest metadata.

## Implementation Plan (Prompt B)

### 1. Scaffold Zed extension

- Create `editors/zed/chord/`.
- Add `extension.json` manifest.
- Add deterministic folders:
  - `syntaxes/`
  - `snippets/`
  - `commands/`
  - `diagnostics/`
  - `lsp/` (or equivalent config stub location)

### 2. Register language and activation surfaces

- Register Chord file associations.
- Register IR and EffectiveIR grammar associations.
- Define deterministic activation triggers for language and command usage.

### 3. Add syntax grammars

- Implement lexical grammar for Chord/scena tokens.
- Implement IR and EffectiveIR JSON grammar overlays.
- Ensure persona/capability/provider/metadata constructs are highlighted.

### 4. Add snippets

- Add snippets for scena, persona, capability, provider, test, and basic scena pattern.
- Keep snippets deterministic and minimal.

### 5. Add hover docs

- Add static hover lookup tables for supported keywords and keys.
- Include docs-site links only, no embedded docs content.

### 6. Add command palette integration

- Add command declarations for run/test/explain/inspect actions.
- Shell out to CLI with active-file target.
- Capture stdout/stderr and route to Zed command output surface.

### 7. Add diagnostics integration

- Run explain/inspect for active documents.
- Parse JSON output where available.
- Use deterministic fallback parser for known text diagnostics.
- Publish inline diagnostics only when location confidence is sufficient.

### 8. Add LSP placeholder

- Add minimal Zed-native LSP config stub.
- Clearly label placeholder and non-functional status.

### 9. Add extension docs

- Add `README.md` with feature scope and constraints.
- Add `CHANGELOG.md`.
- Add `CONTRIBUTING.md` with extension maintenance rules.

### 10. Validate determinism and boundaries

- Verify no network dependencies are required.
- Verify no code changes in `chord/` or `chorais/`.
- Validate docs links and extension metadata consistency.

## Non-Goals

- no full LSP implementation
- no JetBrains integration
- no provider/capability registry work
- no runtime/compiler behavior changes
- no distributed runtime features
- no contract-suite expansion in this tranche

## Related Artefacts

- [IDE Zed ADR](../../adr/0063-ide-zed.md)
- [IDE Zed architecture diagram](../diagrams/ide-zed/overview.mmd)
- [Contributor notes](../../contributing/ide-zed.md)
- [IDE VS Code tranche](developer-experience.ide-vscode.md)
- [IDE VS Code ADR](../../adr/0062-ide-vscode.md)