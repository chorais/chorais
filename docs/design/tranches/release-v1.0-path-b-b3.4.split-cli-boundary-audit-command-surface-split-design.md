# B3.4.SPLIT CLI Boundary Audit & Command Surface Split (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md | docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md | docs/adr/0080-debugger-cli-integration.md | docs/adr/0081-cli-boundary-split.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | docs/design/diagrams/release-v1.0-path-b-architecture.mmd | chorais/cli/main.py | chorais/cli/debug_cli.py | chord/cli.py | chord/test_runner/cli.py | pyproject.toml | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: CLI domain boundary audit, canonical command-surface split, entrypoint strategy, compatibility policy, and governance audit expansion

## 0. Pre-Flight Integration Baseline (Mandatory)

Integrated implementation and design inputs:

- Current mixed CLI entrypoint in `chorais/cli/main.py` with both language and runtime commands.
- Runtime debugger command router and deterministic renderer in `chorais/cli/debug_cli.py`.
- Existing language-only wrapper in `chord/cli.py` and diagnostics pipeline in `chord/test_runner/cli.py`.
- Packaging entrypoints in `pyproject.toml` where both `chord` and `chorais` currently target `chorais.cli.main:main`.
- Runtime debugger v1 engine boundaries in `chorais/runtime/runtime_debugger_v1.py`.
- B3.3 command/output/UX model in `docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md`.
- Runtime contracts: scena-evaluator, evaluator-runtime, replay-debug, determinism, and error-handling.
- Architecture boundary references in `docs/design/diagrams/release-v1.0-path-b-architecture.mmd`.

Governance baseline applied for this split:

- Chord CLI is language/compiler static tooling only.
- Chorais CLI is runtime execution and runtime observability only.
- Distributed runtime operational surfaces are isolated in a dedicated namespace.
- No command may cross language/runtime boundaries.

## 1. CLI Boundary Audit

### 1.1 Current Command Inventory and Classification

| Current Command Surface | Current Entrypoint | Domain Classification | Status in Audit | Design Action |
|---|---|---|---|---|
| `run` | mixed `chorais/cli/main.py` | Ambiguous (language compile + runtime execute) | Misplaced in mixed root | Split into `chord compile` and `chorais run` |
| `fmt` | mixed `chorais/cli/main.py` | Chord-domain | Correct domain, wrong root | Move to `chord fmt` |
| `lint` | mixed `chorais/cli/main.py` | Chord-domain | Correct domain, wrong root | Move to `chord lint` |
| `explain` | mixed `chorais/cli/main.py` | Chord-domain | Ambiguous label | Rename to `chord pipeline explain` |
| `inspect` | mixed `chorais/cli/main.py` | Chord-domain | Ambiguous with runtime inspect | Move to `chord inspect <scena|ir|effective-ir|metadata>` |
| `graph` | mixed `chorais/cli/main.py` | Chord-domain | Correct domain, wrong root | Move to `chord graph` |
| `workspace-list` | mixed `chorais/cli/main.py` | Runtime/tooling | Ambiguous ownership | Move to `chorais workspace list` |
| `workspace-validate` | mixed `chorais/cli/main.py` | Runtime/tooling | Ambiguous ownership | Move to `chorais workspace validate` |
| `workspace-overlays` | mixed `chorais/cli/main.py` | Runtime/tooling | Ambiguous ownership | Move to `chorais workspace overlays` |
| `exec-scena` | mixed `chorais/cli/main.py` | Runtime-domain | Correct intent, wrong root | Move to `chorais scena exec` |
| `validate-chord` | mixed `chorais/cli/main.py` | Bridge/tooling | Ambiguous bridge command | Split into `chord validate` and `chorais intake validate` |
| `debug` | mixed `chorais/cli/main.py` | Chorais runtime observability | Correct domain, wrong root | Keep as `chorais debug` |
| `chord run` (`chord/cli.py`) | wrapper | Chord-domain but executes runtime pipeline | Ambiguous with chorais run | Retain temporarily, deprecate in favor of `chord compile` + `chorais run` |
| `chord test` (`chord/cli.py`) | wrapper | Chord-domain test tooling | Correct | Keep under `chord test` |
| `chord explain` (`chord/cli.py`) | wrapper | Chord-domain | Correct but naming overlap | Keep and alias to `chord pipeline explain` |
| `chord inspect` (`chord/cli.py`) | wrapper | Chord-domain | Correct | Keep |

### 1.2 Misplacements and Ambiguities

Misplaced:

- `pyproject.toml` maps both `chord` and `chorais` to the same mixed module.
- Runtime debugger (`debug`) currently lives under an entrypoint whose parser identity is `prog="chord"` in `chorais/cli/main.py`.

Ambiguous:

- `run` conflates language and runtime concerns.
- `inspect` overlaps language metadata inspection and runtime envelope inspection semantics.
- `validate-chord` mixes language validation and runtime transport boundary behavior.

### 1.3 Promote/Demote/Split Decisions

Promote to top-level namespaces:

- `chorais replay`
- `chorais determinism`
- `chorais distributed`

Demote from flat root into grouped subcommands:

- `workspace-list`, `workspace-validate`, `workspace-overlays` -> `chorais workspace *`
- `exec-scena` -> `chorais scena exec`

Split across domains:

- `run` -> `chord compile` + `chorais run`
- `inspect` -> `chord inspect ...` vs `chorais inspect ...`
- `validate-chord` -> `chord validate` + `chorais intake validate`

## 2. Command Surface Split Plan

## 2.1 Chord CLI (Language Domain)

Canonical root: `chord`

Command groups:

- `chord parse`
- `chord fmt`
- `chord lint`
- `chord ir`
- `chord effective-ir`
- `chord compile`
- `chord validate`
- `chord inspect <scena|ir|effective-ir|metadata>`
- `chord graph`
- `chord test`

Domain rules:

- No runtime stepping/debug/replay/distributed commands.
- No runtime state mutation or runtime observability surfaces.
- Outputs are language/compiler artifacts only.

## 2.2 Chorais CLI (Runtime Domain)

Canonical root: `chorais`

Command groups:

- `chorais run`
- `chorais debug`
- `chorais replay`
- `chorais determinism`
- `chorais inspect <envelope|evaluator|runtime|distributed|error>`
- `chorais distributed`
- `chorais workspace <list|validate|overlays>`
- `chorais scena exec`
- `chorais intake validate`

Domain rules:

- No parser/IR formatting/linting commands.
- Runtime and runtime-observability commands only.
- Deterministic machine-readable output required for editor integrations.

## 2.3 Distributed Runtime CLI Namespace

Canonical distributed root: `sutarti`

Command groups:

- `sutarti run`
- `sutarti inspect`
- `sutarti lineage`
- `sutarti diff`
- `sutarti reconcile`

Namespace role:

- Dedicated operational CLI for distributed runtime topology and lineage operations.
- Must remain runtime-only and contract-consumptive.
- Must not expose language compiler actions.

## 2.4 Tooling Commands Model Decision

Chosen model: Option A (subcommands under `chorais`), with optional thin aliases for ergonomics.

Canonical tooling surfaces:

- `chorais debug`
- `chorais trace`
- `chorais profile`
- `chorais lineage`

Optional alias wrappers (non-canonical):

- `chorais-debug` -> delegates to `chorais debug`
- `chorais-trace` -> delegates to `chorais trace`
- `chorais-profile` -> delegates to `chorais profile`
- `chorais-lineage` -> delegates to `chorais lineage`

Justification:

- Stable single-root API for VSCode and Zed command invocations.
- Lower discoverability burden and fewer versioned compatibility matrices.
- Preserves deterministic global flags and render behavior across runtime tools.

## 3. CLI Naming and Entrypoint Specification

### 3.1 Entrypoint Names

Canonical scripts:

- `chord`
- `chorais`
- `sutarti`

Compatibility aliases (time-limited):

- `chorais-debug`, `chorais-trace`, `chorais-profile`, `chorais-lineage`

### 3.2 Module Layout

Proposed module layout:

- `chord/cli/main.py` (language root parser)
- `chord/cli/commands/*.py` (language command groups)
- `chorais/cli/main.py` (runtime root parser)
- `chorais/cli/commands/*.py` (runtime command groups)
- `chorais/cli/debug_cli.py` (retained for debugger command router)
- `sutarti/cli/main.py` (distributed root parser)
- `sutarti/cli/commands/*.py` (distributed command groups)

### 3.3 Import Boundaries

Required boundaries:

- `chord/cli/*` may import language/compiler modules only.
- `chorais/cli/*` may import runtime and runtime-observability modules.
- `sutarti/cli/*` may import distributed runtime orchestration/lineage modules.
- Cross-domain imports through typed transport/adapters only.

### 3.4 Packaging Boundaries

Packaging requirements:

- Publish three explicit script entrypoints in project scripts.
- No shared mixed parser for `chord` and `chorais`.
- Keep runtime-debugger and distributed dependencies out of language-only command startup path.

### 3.5 Versioning Boundaries

Version model:

- CLI surface version tracked by release lane (`v1.0 Path B`).
- Breaking command moves require one minor-cycle deprecation window.
- Deterministic output schema versions exposed per command family.

## 4. CLI Stability and Backwards-Compatibility Plan

Compatibility guarantees:

- Canonical command grammar is frozen for the remainder of Lane B3 after split adoption.
- JSON field naming for debugger/replay/determinism/distributed outputs is stable.
- Stable non-zero exit codes by error class family.

Deprecation rules:

- deprecated commands remain as aliases for one release cycle.
- each deprecated invocation emits deterministic warning payload.
- deprecations must include replacement command and cutoff release.

Migration rules:

- map mixed-root legacy commands to domain-root replacements.
- provide migration table in docs and `--help` output.
- fail closed on removed commands with explicit migration hint.

Deprecated command error payload model:

```json
{
  "code": "cli.command.deprecated",
  "message": "Command 'chord debug' has moved.",
  "replacement": "Use 'chorais debug'.",
  "removal_release": "v1.1"
}
```

## 5. UX Model for Split CLI

Help surfaces:

- `chord --help` lists language-only command tree.
- `chorais --help` lists runtime-only command tree.
- `sutarti --help` lists distributed runtime command tree.

Command discovery:

- `help` and `commands` remain deterministic and machine-parsable.
- each command family includes examples and deterministic output notes.

Error model:

- deterministic payload shape with `code`, `message`, `hint`, `context`.
- domain-crossing commands fail with `cli.domain.violation`.

Cross-tool consistency:

- common flags: `--format`, `--quiet`, `--no-color` where applicable.
- common format behaviors: sorted keys, stable row ordering, canonical null rendering.

Editor integration stability:

- stable one-command invocation root for each domain (`chord`, `chorais`, `sutarti`).
- stable JSON output contracts to support VSCode/Zed adapters.

## 6. Diagrams (Mermaid)

### 6.1 CLI Domain Split

```mermaid
flowchart LR
  A[Chord CLI] --> A1[Language Parsing]
  A --> A2[IR and EffectiveIR]
  A --> A3[Static Lint and Format]

  B[Chorais CLI] --> B1[Runtime Run]
  B --> B2[Debugger]
  B --> B3[Replay and Determinism]
  B --> B4[Runtime Inspection]

  C[Sutarti CLI] --> C1[Distributed Run]
  C --> C2[Lineage and Diff]
  C --> C3[Reconcile]

  A -. forbidden .-> B2
  A -. forbidden .-> C1
```

### 6.2 Canonical Command Hierarchy

```mermaid
flowchart TD
  ROOT[CLI Surface]
  ROOT --> CH[chord]
  ROOT --> CR[chorais]
  ROOT --> CD[sutarti]

  CH --> CH1[parse]
  CH --> CH2[fmt]
  CH --> CH3[lint]
  CH --> CH4[ir]
  CH --> CH5[effective-ir]
  CH --> CH6[compile]
  CH --> CH7[validate]
  CH --> CH8[inspect]
  CH --> CH9[test]

  CR --> CR1[run]
  CR --> CR2[debug]
  CR --> CR3[replay]
  CR --> CR4[determinism]
  CR --> CR5[inspect]
  CR --> CR6[distributed]
  CR --> CR7[workspace]
  CR --> CR8[scena exec]
  CR --> CR9[intake validate]

  CD --> CD1[run]
  CD --> CD2[inspect]
  CD --> CD3[lineage]
  CD --> CD4[diff]
  CD --> CD5[reconcile]
```

### 6.3 Entrypoint Architecture

```mermaid
flowchart LR
  EP1[script: chord] --> M1[chord.cli.main]
  EP2[script: chorais] --> M2[chorais.cli.main]
  EP3[script: sutarti] --> M3[sutarti.cli.main]

  M1 --> L[Language Modules]
  M2 --> R[Runtime Modules]
  M2 --> D[debug_cli router]
  M3 --> X[Distributed Runtime Modules]

  L -. no runtime stepping imports .-> R
  R -. no parser formatting imports .-> L
```

### 6.4 Future Distributed Runtime CLI

```mermaid
flowchart TD
  DIST[sutarti]
  DIST --> R1[run]
  DIST --> R2[lineage]
  DIST --> R3[inspect]
  DIST --> R4[diff]
  DIST --> R5[reconcile]

  R2 --> L1[partition lane]
  R2 --> L2[lease lane]
  R2 --> L3[commit lane]
  R2 --> L4[reconcile lane]
  R2 --> L5[replay collector lane]
```

### 6.5 Tooling Command Relationships

```mermaid
flowchart LR
  C[chorais]
  C --> T1[debug]
  C --> T2[trace]
  C --> T3[profile]
  C --> T4[lineage]

  A1[chorais-debug alias] -. delegates .-> T1
  A2[chorais-trace alias] -. delegates .-> T2
  A3[chorais-profile alias] -. delegates .-> T3
  A4[chorais-lineage alias] -. delegates .-> T4
```

## 7. Design Readiness Notes

Boundary-readiness assertions:

- every current mixed command has a canonical domain target.
- runtime debugger command family remains under runtime domain only.
- distributed runtime namespace is explicit and future-safe.
- editor integrations can lock to stable root command contracts.

## 8. Final Design Summary

B3.4.SPLIT defines a stable three-root command architecture (`chord`, `chorais`, `sutarti`) with strict domain boundaries, deterministic output obligations, and migration/deprecation rules. This resolves the current mixed-entrypoint ambiguity and provides a canonical command surface for the remainder of Lane B3 and downstream editor integrations.
