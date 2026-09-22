# Publishing

Publishing and distributing Chord programs with the Ensemble ecosystem tooling.

## Quick Start

```bash
# Print the deterministic first-run onboarding walkthrough
ensemble onboard

# List the example gallery
ensemble examples

# Build the ecosystem docs site
ensemble docs --output-dir ./site

# Inspect workspace asset ingestion
ensemble workspace --workspace-root .
```

## Concepts

**Ensemble** is the ecosystem-level surface for Chord. It manages onboarding, examples, documentation, and workspace asset ingestion.

- **Onboarding** — a deterministic first-run walkthrough that shows new users how to get started.
- **Example gallery** — a curated index of example programs, organized by domain.
- **Docs site** — a generated ecosystem documentation site built from the repository.
- **Workspace** — the set of assets (personas, pipes, clusters, and other registry entries) discovered in a workspace root.

**Important:** the `publish` and `bundle` commands are **reserved for a future tranche**. They are declared in the CLI but have no implemented behavior. When invoked, they print an informational message and exit successfully. Do not rely on them for distribution today — use the working commands (`onboard`, `examples`, `docs`, `workspace`) and the workspace/registry tooling instead.

## Prerequisites

- The toolchain installed
- A Chord workspace with assets to inspect
- For `docs`: a repository with documentation to build

## Step-by-Step Workflow

### 1. Run the onboarding walkthrough

```bash
ensemble onboard
```

Prints the deterministic first-run onboarding walkthrough. Use `--example <id>` to focus on a specific example and `--show-commands` to include the commands.

### 2. List the example gallery

```bash
ensemble examples
```

Prints deterministic example gallery metadata, wrapped in a NatosEnvelope. Use `--project-root <path>` to point at a specific project.

### 3. Build the docs site

```bash
ensemble docs --output-dir ./site
```

Builds the deterministic ecosystem docs site. Use `--project-root <path>` to set the project root and `--output-dir <path>` to choose where the site is written.

### 4. Inspect workspace assets

```bash
ensemble workspace --workspace-root .
```

Inspects workspace asset ingestion for ensemble loaders. Use `--onboard` to include an onboarding hint in the output.

### 5. Verify runtime overlay materialization

```bash
chorais workspace-overlays --workspace-root .
```

The `ensemble workspace --onboard` output suggests verifying runtime overlay materialization with `chorais workspace-overlays`. See the [Workspace Guide](workspace.md) for details.

## Example: Onboarding a New Workspace

```bash
# 1. Show the onboarding walkthrough with commands
ensemble onboard --show-commands

# 2. List available examples
ensemble examples

# 3. Inspect the workspace assets
ensemble workspace --workspace-root . --onboard

# 4. Verify overlays materialize into the runtime hub
chorais workspace-overlays --workspace-root .
```

## Best Practices

- **Use the working commands** — `onboard`, `examples`, `docs`, and `workspace` are implemented and safe to use.
- **Treat `publish`/`bundle` as reserved** — they are future surfaces; do not build automation around them.
- **Point `--project-root` explicitly** — avoid ambiguity when building docs or listing examples.
- **Verify overlays** — after onboarding, confirm assets materialize with `chorais workspace-overlays`.
- **Use `--output-dir` for docs** — write the site to a known location for CI artifact collection.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| `ensemble publish` does nothing | It is reserved for a future tranche — it prints an info message and exits |
| `ensemble bundle` does nothing | Same — reserved; use workspace/registry tooling for distribution today |
| Examples list is empty | Check `--project-root` points at a project with an example gallery |
| Docs site not built | Ensure `--output-dir` is set and the project root is correct |
| Workspace shows no assets | Verify `--workspace-root` and that assets are registered |

## Performance Considerations

- `ensemble docs` builds a full site — run it in CI or on demand, not on every command.
- `ensemble examples` and `ensemble workspace` are lightweight and safe to run frequently.
- Output is wrapped in a NatosEnvelope for `examples` and `docs`; `workspace` is a plain utility command.

## Advanced Topics

- [Workspace Guide](workspace.md) — workspace configuration and management
- [Registry Guide](registry.md) — registry operations and distribution
- [CI/CD Guide](ci-cd.md) — integrating builds into pipelines

## See Also

- Related CLI commands: `ensemble onboard/examples/docs/workspace`, `chorais workspace-overlays`
- Related guides: [Workspace](workspace.md), [Registry](registry.md), [CI/CD](ci-cd.md)
- Reference: [Ensemble CLI](../cli/ensemble/index.md)
- Examples: [Onboard Commands](../cli/ensemble/onboard.md), [Publish (reserved)](../cli/ensemble/publish.md)
