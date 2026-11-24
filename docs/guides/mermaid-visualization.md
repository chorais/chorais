# Mermaid Visualization

Generating Mermaid diagrams from Chord artifacts to visualize scena, IR, and runtime structure, using `chord visualise`.

## Quick Start

```bash
# Visualize a .chord program's canonical execution plan to stdout
chord visualise program.chord

# Visualize a JSON artifact (scena, IR, or runtime) to stdout
chord visualise artifact.json

# Save the diagram to a .mmd file
chord visualise program.chord --output plan.mmd

# Visualize a specific artifact type
chord visualise artifact.json --type ir --output ir.mmd
```

## Concepts

**Mermaid** is a text-based diagram syntax that renders as flowcharts, sequence diagrams, and more. `chord visualise` generates deterministic Mermaid diagrams from Chord artifacts so you can see the structure of a program — its scena (state machine), intermediate representation (IR), or runtime — at a glance.

The command reads a **Chord artifact** and produces a Mermaid diagram:

- **Plan** — the canonical execution plan: the same lowered graph the runtime would execute (E-3A, AD-DEMO-AL2-COMPOSITE-01-A1). This is the default view for `.chord` source.
- **Scena** — the canonical state machine: states and transitions (available for both `.chord` source and JSON artifacts).
- **IR** — the intermediate representation: the compiled structure of the program (JSON artifacts).
- **Runtime** — the executed structure (JSON artifacts).
- **Auto** — for JSON artifacts, detect the artifact type from the JSON structure; for `.chord` source, render the execution plan.

The diagram is emitted as Mermaid syntax (`.mmd`), which you can render with tools like Mermaid Live, GitHub/GitLab markdown, Mermaid CLI, Obsidian, or Notion.

> **Note on `.chord` files:** `chord visualise` renders `.chord` source directly — the `plan` view (default) shows the canonical execution plan and the `scena` view shows the structural authoring aid. The `ir` and `runtime` views apply to exported JSON artifacts only and fail with an error when given `.chord` input.

## Prerequisites

- The toolchain installed
- A Chord artifact in JSON form (scena, IR, or runtime)
- Understanding of the Chord language (see [Getting Started](getting-started.md))

## Step-by-Step Workflow

### 1. Choose the artifact to visualize

`chord visualise` renders `.chord` source directly (plan and scena views). If you also want the IR or runtime views, first export those artifacts to JSON with `chord inspect`:

```bash
chord inspect scena program.chord --output json > scena.json
chord inspect ir program.chord --output json > ir.json
```

### 2. Visualize the artifact

```bash
chord visualise scena.json
```

This prints the Mermaid diagram to stdout. The artifact type is auto-detected from the JSON structure.

### 3. Specify the artifact type explicitly

```bash
chord visualise ir.json --type ir
```

Use `--type` when auto-detection is ambiguous or you want to force a specific interpretation. Valid values are `plan`, `scena`, `ir`, `runtime`, and `auto`: `plan` and `scena` apply to `.chord` source (plan is the default), `scena`/`ir`/`runtime` apply to JSON artifacts, and `auto` detects the artifact type from the JSON structure.

### 4. Save the diagram to a file

```bash
chord visualise ir.json --output ir.mmd
```

This writes the Mermaid syntax to `ir.mmd` and prints a confirmation:

```
[ok] Diagram written to: ir.mmd
```

### 5. Render the diagram

```bash
# With Mermaid CLI (if installed)
mmdc -i ir.mmd -o ir.svg
```

Or open `ir.mmd` in any Mermaid-aware tool (Mermaid Live, GitHub, Obsidian, Notion).

## Example: Visualizing a Program's IR

```bash
# 1. Export the IR to JSON
chord inspect ir program.chord --output json > ir.json

# 2. Generate the Mermaid diagram
chord visualise ir.json --type ir --output ir.mmd

# 3. Render it
mmdc -i ir.mmd -o ir.svg
```

The resulting diagram shows the structure of the program's intermediate representation:

```mermaid
graph TD
    A["DefaultScena"]
    A --> B["States"]
    B --> C["Initial"]
    B --> D["Active"]
    B --> E["Final"]
    A --> F["Transitions"]
    F --> G["s0->a1"]
```

## Best Practices

- **Visualize `.chord` source directly** — the `plan` view (default) shows the canonical execution plan without an export step.
- **Use `--type` when auto-detection is ambiguous** — be explicit about plan, scena, IR, or runtime.
- **Save diagrams with `--output`** — use a `.mmd` extension so tools recognize the format.
- **Keep diagrams in version control** — they document the structure of your program.
- **Render with a Mermaid-aware tool** — Mermaid Live, GitHub, Obsidian, and Notion all render `.mmd` files.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| "--type ir/runtime applies to exported JSON artifacts only" | For `.chord` input use `--type plan` (default) or `--type scena`; export the artifact with `chord inspect ... --output json` to use the ir/runtime views |
| "--type plan requires .chord source" | The plan view applies to `.chord` files; JSON artifacts render scena, ir, or runtime |
| "Unsupported file format" | `chord visualise` expects `.chord` or `.json` files |
| "Failed to generate diagram" | Verify the JSON is a valid Chord artifact (scena, IR, or runtime) |
| Diagram looks wrong | Specify the artifact type explicitly with `--type` |

## Performance Considerations

- Diagram generation is fast and deterministic for typical artifacts.
- Very large programs produce large diagrams; consider visualizing a specific artifact type (`--type ir`) rather than everything at once.
- Rendering is done by external tools (e.g. Mermaid CLI), not by `chord visualise` itself.

## Advanced Topics

- [Data Lineage Guide](data-lineage.md) — tracking data flow through programs
- [Trace Analysis Guide](trace-analysis.md) — understanding execution traces
- [Debugging Guide](debugging.md) — using structure to find bugs
- [Observability Guide](observability.md) — the full set of observability tools

## See Also

- Related CLI commands: `chord visualise`, `chord inspect`, `chord explain`
- Related guides: [Data Lineage](data-lineage.md), [Trace Analysis](trace-analysis.md), [Debugging](debugging.md)
- Reference: [chord visualise](../cli/chord/visualise/index.md), [chord inspect](../cli/chord/inspect/index.md)
- Examples: [Chord CLI](../cli/chord/index.md)
