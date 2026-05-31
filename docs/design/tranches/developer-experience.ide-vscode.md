# Tranche Design: developer-experience.ide-vscode

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Tooling and editor integration only
Date: 2026-05-31

## Intent

Create the first official VS Code extension for the Chord language under `editors/vscode/chord/`.

The extension provides deterministic, offline-friendly editor ergonomics for Chord and scena authoring without modifying compiler, runtime, or language semantics. It adds syntax highlighting, snippets, hover documentation, command-palette actions, CLI-backed diagnostics, docs-site links, and a minimal future-facing language-server scaffold.

## Scope

In scope:

- VS Code extension scaffold under `editors/vscode/chord/`
- extension manifest, activation events, and packaging structure
- TextMate grammars for:
  - Chord/scena source
  - IR blocks
  - EffectiveIR blocks
- snippets for:
  - scena
  - persona
  - capability
  - provider
  - tests
  - example scena patterns
- static hover documentation sourced from restored docs under `docs/spec/` and `docs/governance/`
- command-palette integration for:
  - Chord: Run
  - Chord: Test
  - Chord: Explain
  - Chord: Inspect Scena
  - Chord: Inspect IR
  - Chord: Inspect EffectiveIR
- CLI shell-out integration and VS Code output panel routing
- inline diagnostics derived from CLI explain/inspect output
- docs-site links only
- minimal non-functional LSP placeholder scaffold
- extension README, CHANGELOG, and contributor guidance

Out of scope:

- no changes under `chord/` or `chorais/`
- no scena, IR, EffectiveIR, compiler, or runtime modifications
- no provider or capability registry implementation work
- no real LSP implementation
- no non-VS Code editor integrations
- no network-backed documentation retrieval
- no contract or test-surface changes outside extension-local tooling

## Boundaries and Constraints

- Must not modify any code under `chord/` or `chorais/`.
- Must not modify scena, IR, EffectiveIR, runtime, or CLI internals.
- Must not introduce runtime dependencies into the main project.
- Must not require internet access.
- Must not embed docs-site content directly; links are allowed.
- Must not implement full LSP features in this tranche.
- Must preserve Beta freeze by containing all implementation to editor tooling surfaces.
- Must remain deterministic in build layout, command execution routing, and bundled static assets.

## Architectural Position

This tranche creates an editor-facing adapter layer above the frozen Chord/Chorais execution stack.

The extension does not own language semantics. It consumes existing stable surfaces:

1. static language and governance knowledge from `docs/spec/` and `docs/governance/`
2. the existing Chord CLI command surface for execution and diagnostics
3. docs-site URLs as outbound references only
4. a placeholder LSP client/server shape reserved for future tranches

## Control Model

The VS Code extension is a composition of five deterministic subsystems:

1. language registration and grammar loading
2. snippet registration and insertion templates
3. hover provider backed by static local metadata tables
4. command runner backed by shell-out to the existing CLI
5. diagnostics adapter that converts CLI output into VS Code diagnostics

The future LSP scaffold exists only as a folder and activation placeholder. It must not claim capabilities that are not implemented.

## Integration Points

Allowed surfaces:

- `editors/vscode/chord/`
- `docs/spec/`
- `docs/governance/`
- `docs/design/`
- `docs/examples/`
- docs-site URLs and documentation references
- the current Chord CLI surface for run, test, explain, and inspect

Forbidden surfaces:

- `chord/`
- `chorais/`
- `tests/`
- scena / IR / EffectiveIR implementation internals
- runtime / compiler internals

## Acceptance Criteria

A. VS Code extension structure

- A complete extension exists under `editors/vscode/chord/`.
- Includes:
  - `package.json`
  - `syntaxes/chord.tmLanguage.json`
  - `syntaxes/ir.tmLanguage.json`
  - `syntaxes/effective-ir.tmLanguage.json`
  - `snippets/*.json`
  - `commands/*.ts` or `commands/*.js`
  - `client/`
  - `README.md`
  - `CHANGELOG.md`
  - `CONTRIBUTING.md`

B. Syntax highlighting

- scena keywords highlighted
- persona/capability/provider blocks highlighted
- IR and EffectiveIR JSON highlighted
- fenced embedded blocks supported where practical

C. Snippets

- scena template
- persona template
- capability template
- provider template
- test template
- example scena patterns

D. Hover documentation

- hover text for scena keywords
- hover text for persona/capability/provider terms
- hover text for IR and EffectiveIR keys
- hover payload links to docs-site pages and local docs references where useful

E. Command palette integration

- commands shell out to CLI for run/test/explain/inspect
- stdout and stderr are surfaced in a VS Code output channel or terminal surface

F. Inline diagnostics

- diagnostics surfaced from CLI explain/inspect output
- errors and warnings mapped into editor diagnostics
- no real LSP semantic diagnostics required

G. Documentation

- extension README describes features, setup, command behavior, and limits
- extension CONTRIBUTING doc explains maintenance of grammars, snippets, hover tables, and command wiring
- docs-site links are documented but not embedded

H. Determinism

- extension scaffold and packaging are deterministic
- no network dependencies

## Current Observations

Current developer experience already supports CLI-driven execution and diagnostics, but there is no official editor surface for:

- Chord syntax highlighting
- guided snippet insertion
- documentation hovers
- inline diagnostics in VS Code
- command palette routing to the CLI

This tranche closes that tooling gap while preserving the frozen execution and language layers.

## Design Model

### 1. Extension shell

The extension root under `editors/vscode/chord/` provides the manifest, activation rules, assets, documentation, and client placeholder.

### 2. Language assets

TextMate grammars define lexical highlighting only. They are intentionally separate from semantic validation and should avoid implying full parsing authority.

### 3. Hover data

Hover content is compiled from static lookup tables derived from durable documentation sources. The implementation must treat these as curated excerpts plus links, not as generated live documentation.

### 4. Command adapter

Command palette actions delegate to the existing CLI. The extension does not replicate pipeline behavior.

### 5. Diagnostics adapter

Diagnostics are generated by invoking CLI explain/inspect flows and parsing stable machine-readable or deterministic text output where available. If a richer structured output mode is not available, Prompt B should define a conservative parser and document its assumptions.

### 6. LSP placeholder

The `client/` folder reserves future shape only:

- activation hooks
- client bootstrap file
- placeholder server folder or README
- no advertised semantic completion, code actions, or incremental sync features yet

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
- IR / EffectiveIR key concepts

Hover payloads should remain concise and end with stable docs links.

## Command Model

The command palette surface should map directly to current CLI behavior:

- `Chord: Run` -> `chord run <active-file>`
- `Chord: Test` -> `chord test <active-file>`
- `Chord: Explain` -> `chord explain <active-file>`
- `Chord: Inspect Scena` -> `chord inspect scena <active-file>`
- `Chord: Inspect IR` -> `chord inspect ir <active-file>`
- `Chord: Inspect EffectiveIR` -> `chord inspect effective-ir <active-file>`

The extension should use the active editor file as the default target and fail clearly when the file type or workspace state is invalid.

## Diagnostics Model

Diagnostics should be limited to what can be deterministically inferred from CLI output.

Priority order:

1. structured output path if the CLI already exposes one for explain/inspect
2. deterministic text parsing of known explain/inspect error output
3. fallback surface to output channel without false precision in editor markers

Prompt B should prefer conservative diagnostics over speculative line mapping.

## Security and Offline Posture

- No internet access required.
- No remote docs fetching.
- No telemetry.
- No bundled executable dependencies beyond extension-local build tooling.
- No mutation of user source outside explicit snippet insertion or command invocation chosen by the user.

## Alternatives Considered

1. Build a full language server first.
- Rejected: too much scope and violates tranche intent.

2. Add editor support by modifying the runtime or CLI internals.
- Rejected: tooling tranche must consume existing surfaces, not alter them.

3. Depend on an online docs service for hover text.
- Rejected: violates offline and determinism constraints.

4. Support multiple editors in the same tranche.
- Rejected: diffuses scope and delays a usable official IDE surface.

## Risks and Mitigations

- CLI output may not expose ideal structured diagnostics.
  - Mitigation: prefer conservative parsing and document degraded fallback behavior.

- TextMate grammar may over-highlight or under-highlight edge syntax.
  - Mitigation: keep grammar lexical, test against representative examples, and defer semantic correctness to future LSP work.

- Hover content may drift from canonical docs.
  - Mitigation: source hover tables from frozen or durable docs and document update workflow in contributor notes.

- A placeholder LSP scaffold could imply unsupported features.
  - Mitigation: clearly label placeholder-only surfaces in README and manifest contributions.

## Implementation Plan (Prompt B)

### 1. Scaffold the extension workspace

- Create `editors/vscode/chord/`.
- Add extension manifest and packaging metadata.
- Add deterministic folder layout:
  - `syntaxes/`
  - `snippets/`
  - `commands/`
  - `client/`
  - docs files

### 2. Register languages and activation events

- Register Chord language IDs and file associations.
- Register IR and EffectiveIR grammar contributions.
- Define activation events for:
  - language open
  - command invocation
  - hover provider usage

### 3. Add TextMate grammars

- Create lexical grammar for Chord/scena keywords and block structures.
- Create JSON-oriented highlighting grammars for IR and EffectiveIR views or embedded documents.
- Document known lexical limits.

### 4. Add snippets

- Create snippet files for scena, persona, capability, provider, and tests.
- Add one or more example scena pattern snippets derived from durable examples.
- Keep snippets deterministic and minimal.

### 5. Add hover documentation tables

- Create static hover lookup tables sourced from restored specs and governance docs.
- Map common keywords and key-value concepts to concise hover content.
- Append docs-site links and local-doc provenance references.

### 6. Add command palette actions

- Implement commands for run/test/explain/inspect.
- Resolve the active file path.
- Shell out to the CLI without changing CLI behavior.
- Surface output in a dedicated output channel and optionally a terminal when interactive visibility is needed.

### 7. Add diagnostics adapter

- Trigger diagnostics refresh on save and explicit command invocation.
- Parse explain/inspect failures conservatively.
- Publish diagnostics to the active document only when mapping confidence is sufficient.
- Fall back to output-only reporting when precise spans are unavailable.

### 8. Add docs-site link surfaces

- Link README and hover payloads to docs-site pages.
- Keep docs-site references configurable or centrally defined to avoid scattered string duplication.

### 9. Add LSP placeholder scaffold

- Create `client/` bootstrap files and placeholder server structure.
- Document that the placeholder is non-functional in this tranche.
- Avoid contributing unsupported semantic editor capabilities.

### 10. Add extension documentation

- Add extension `README.md`.
- Add `CHANGELOG.md`.
- Add extension-local `CONTRIBUTING.md`.
- Describe feature scope, offline behavior, and future LSP direction.

### 11. Validate extension determinism

- Ensure manifest, assets, and docs do not require network access.
- Ensure commands shell out deterministically to the existing CLI surface.
- Confirm build/install instructions are reproducible.

## Non-Goals

- No full LSP implementation
- No Zed or JetBrains integrations
- No provider or capability registry work
- No runtime or compiler behavior changes
- No semantic code actions or refactors
- No contract-suite additions beyond extension-local validation if needed later

## Related Artefacts

- [IDE VS Code ADR](../../adr/0062-ide-vscode.md)
- [IDE overview diagram](../diagrams/ide-vscode/overview.mmd)
- [Contributor notes](../../contributing/ide-vscode.md)
- [CLI diagnostics tranche](developer-experience.cli-diagnostics.md)
- [Docs index refinement ADR](../../adr/0061-docs-index-refinement.md)