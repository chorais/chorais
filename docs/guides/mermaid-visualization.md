# Mermaid Visualization

Generating Mermaid diagrams from Chord artifacts to visualize scena, IR, and runtime structure, using `chord visualise`.

## Quick Start

```bash
# Visualize a JSON artifact (scena, IR, or runtime) to stdout
chord visualise artifact.json

# Save the diagram to a .mmd file
chord visualise artifact.json --output ir.mmd

# Visualize a specific artifact type
chord visualise artifact.json --type ir --output ir.mmd
```

## Concepts

**Mermaid** is a text-based diagram syntax that renders as flowcharts, sequence diagrams, and more. `chord visualise` generates deterministic Mermaid diagrams from Chord artifacts so you can see the structure of a program — its scena (state machine), intermediate representation (IR), or runtime — at a glance.

The command reads a **Chord artifact** and produces a Mermaid diagram:

- **Scena** — the canonical state machine: states and transitions.
- **IR** — the intermediate representation: the compiled structure of the program.
- **Runtime** — the executed structure.
- **Auto** — detect the artifact type from the JSON structure (the default).

The diagram is emitted as Mermaid syntax (`.mmd`), which you can render with tools like Mermaid Live, GitHub/GitLab markdown, Mermaid CLI, Obsidian, or Notion.

> **Note on `.chord` files:** `chord visualise` currently generates diagrams from **JSON artifacts**, not directly from `.chord` source. When given a `.chord` file, it prints an informational message telling you to first export the IR/scena to JSON, then visualize the JSON. See the workflow below.

## Prerequisites

- The toolchain installed
- A Chord artifact in JSON form (scena, IR, or runtime)
- Understanding of the Chord language (see [Getting Started](getting-started.md))

## Step-by-Step Workflow

### 1. Export a Chord artifact to JSON

Because `chord visualise` reads JSON artifacts, first export the scena or IR of your program. Use `chord inspect` to produce the artifact:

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

Use `--type` when auto-detection is ambiguous or you want to force a specific interpretation. Valid values are `scena`, `ir`, `runtime`, and `auto`.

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

- **Export artifacts to JSON first** — `chord visualise` reads JSON artifacts, not `.chord` source directly.
- **Use `--type` when auto-detection is ambiguous** — be explicit about scena, IR, or runtime.
- **Save diagrams with `--output`** — use a `.mmd` extension so tools recognize the format.
- **Keep diagrams in version control** — they document the structure of your program.
- **Render with a Mermaid-aware tool** — Mermaid Live, GitHub, Obsidian, and Notion all render `.mmd` files.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| "To visualize a .chord file, first export its IR/scena to JSON" | Export the artifact with `chord inspect ... --output json`, then visualize the JSON |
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
