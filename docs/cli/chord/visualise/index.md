# chord visualise

Generate Mermaid diagrams from Chord artifacts to visualize the canonical execution plan, scena structure, and IR/runtime artifacts.

## Synopsis

```bash
chord visualise <file> [--type {plan|scena|ir|runtime|auto}] [--output <file>] [--encoding <ENCODING>]
```

## Description

`chord visualise` generates deterministic Mermaid diagrams from Chord program artifacts.

- For a `.chord` source file, the default view (`--type plan`) is the **canonical execution plan** — the same lowered graph the runtime would execute (E-3A, AD-DEMO-AL2-COMPOSITE-01-A1). The `scena` view is a distinct, unvalidated structural authoring aid.
- For an exported JSON artifact, the artifact type (`scena`, `ir`, `runtime`) is auto-detected from the JSON structure, or you can specify it explicitly.

The diagram is emitted as Mermaid syntax (`.mmd` format). Rendering to images is done by external tools (e.g. Mermaid CLI) — `chord visualise` itself only produces Mermaid text.

## Arguments

- `<file>` — Path to the `.chord` source file or JSON artifact file (required)

## Options

- `--type {plan|scena|ir|runtime|auto}` — View to render. For `.chord` input: `plan` (default — canonical execution plan) or `scena` (structural authoring aid); `ir` and `runtime` do not apply to `.chord` input and fail with an error. For JSON input: `scena`, `ir`, or `runtime` (auto-detected if not specified); `plan` requires `.chord` source.
- `--output <FILE>` — Output file for the Mermaid diagram (default: stdout). Use a `.mmd` extension so tools recognize the format.
- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)

## Examples

### Visualize the canonical execution plan (default)

```bash
chord visualise program.chord
```

Output: Mermaid diagram of the execution plan to stdout.

```mermaid
graph TD
    A["Scena"]
    A --> B["State Machine"]
    B --> C["Initial State"]
    B --> D["Final State"]
```

### Save as Mermaid file

```bash
chord visualise program.chord --output plan.mmd
```

Prints a confirmation and creates `plan.mmd` containing the Mermaid syntax, which can be rendered with tools like Mermaid CLI, Obsidian, or GitHub:

```
[ok] Diagram written to: plan.mmd
```

### Visualize the scena authoring aid

```bash
chord visualise program.chord --type scena
```

Shows the structural scena view (states and transitions) rather than the canonical execution plan.

### Visualize an exported JSON artifact

```bash
chord visualise ir.json
chord visualise scena.json --type scena --output scena.mmd
```

For JSON artifacts the type is auto-detected from the JSON structure; use `--type` when you want to force a specific interpretation.

### Render to an image (external tools)

```bash
chord visualise program.chord --output plan.mmd
mmdc -i plan.mmd -o plan.svg
```

`.mmd` files can be rendered with:

- [Mermaid Live](https://mermaid.live)
- GitHub/GitLab markdown rendering
- [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli)
- Obsidian, Notion, and other tools with Mermaid support

## Output Format

### Mermaid Format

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

## Errors

All failures exit with code `1` and print an `[error]` message to stderr:

- `--type ir` or `--type runtime` given a `.chord` file — these views apply to exported JSON artifacts only; use `--type plan` (default) or `--type scena` for `.chord` input.
- `--type plan` given a JSON artifact — the plan view requires `.chord` source.
- Unsupported file format — expected `.chord` or `.json`.
- Diagram generation failed (for example an invalid artifact).

Ingestion failures surface loudly as errors, never as empty or placeholder diagrams; a generated diagram always contains at least one node.

## Related Commands

- [`chord inspect`](../inspect/index.md) — Detailed inspection of artifacts with raw data
- [`chord explain`](../explain/index.md) — Show stage-by-stage diagnostics summary
- [`chord run`](../run/index.md) — Execute program and get JSON output
- [`chord test`](../test/index.md) — Run tests with golden file comparison

## See Also

- [Mermaid Diagram Guide](../../../guides/mermaid-visualization.md)
- [Artifact Structure Reference](../../../runtime/overview.md)
- [Chord Language Guide](../../../user/chord/01-getting-started.md)
- [CLI Architecture](../../../design/architecture/README.md)
