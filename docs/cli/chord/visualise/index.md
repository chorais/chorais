# chord visualise

Generate Mermaid diagrams from Chord artifacts to visualize scena, IR, effective-IR, and runtime structure.

## Synopsis

```bash
chord visualise <file> [--type {scena|ir|effective-ir|runtime|auto}] [--output <file>] [OPTIONS]
```

## Description

`chord visualise` generates deterministic Mermaid diagrams from Chord program artifacts. It automatically detects the artifact type (scena, IR, effective IR, or runtime) from the JSON structure, or you can specify the type explicitly.

This command:
- Reads a `.chord` source file or JSON artifact
- Parses and builds the appropriate artifact stage
- Generates a Mermaid diagram representing the structure
- Outputs as Mermaid syntax (`.mmd` format) or directly as SVG/PNG (if conversion tools available)
- Supports filtering and metadata inclusion for complex diagrams

## Arguments

- `<file>` — Path to the `.chord` source file or JSON artifact file (required)

## Options

### Visualization Options

- `--type {scena|ir|effective-ir|runtime|auto}` — Artifact type to visualize. `auto` (default) detects from file structure.
- `--output <FILE>` — Output file for the Mermaid diagram (default: stdout). Use `.mmd` extension.
- `--format {mermaid|svg|png}` — Output format (default: `mermaid`). SVG/PNG require external converters.
- `--include-metadata` — Include metadata annotations in the diagram.
- `--detailed` — Include detailed node information (types, line numbers, etc).
- `--compact` — Minimal visualization (only essential nodes).

### Input Options

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--no-color` — Disable ANSI color output

### Output Formatting

- `--max-depth <N>` — Limit diagram depth to N levels (default: unlimited)
- `--filter <PATTERN>` — Only include nodes matching pattern (regex)
- `--exclude <PATTERN>` — Exclude nodes matching pattern (regex)

## Examples

### Basic visualization - auto-detect type

```bash
chord visualise program.chord
```

Output: Mermaid diagram to stdout
```mermaid
graph TD
    A["Scena"]
    A --> B["State Machine"]
    B --> C["Initial State"]
    B --> D["Final State"]
```

### Save as Mermaid file

```bash
chord visualise program.chord --output diagram.mmd
```

Creates `diagram.mmd` containing the Mermaid syntax that can be rendered with tools like Mermaid CLI, Obsidian, or GitHub.

### Visualize specific artifact type

```bash
chord visualise program.chord --type ir --output ir_diagram.mmd
```

### Include detailed metadata

```bash
chord visualise program.chord --type scena --detailed --include-metadata
```

Output includes origin tracking, inheritance information, and type annotations.

### Convert to SVG (if mmdc installed)

```bash
chord visualise program.chord --output diagram.mmd
mmdc -i diagram.mmd -o diagram.svg
```

Or directly:
```bash
chord visualise program.chord --format svg --output diagram.svg
```

### Compact visualization

```bash
chord visualise program.chord --compact
```

Shows only essential structure without type details or metadata.

### Filter diagram to specific nodes

```bash
chord visualise program.chord --filter "state_.*" --type scena
```

Only includes nodes matching the regex `state_.*`.

### Exclude certain patterns

```bash
chord visualise program.chord --exclude "metadata|internal" --type ir
```

Hides metadata and internal nodes from the diagram.

### Visualize with depth limit

```bash
chord visualise program.chord --type effective-ir --max-depth 3
```

Limits expansion to 3 levels of nesting to avoid overwhelming large programs.

### Full diagnostic visualization

```bash
chord visualise program.chord --type scena --detailed --include-metadata --output full_diagram.mmd
```

Generates comprehensive diagram with all available information for detailed analysis.

## Output Format

### Mermaid Format (default)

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

When saved to `.mmd` file, can be rendered with:
- [Mermaid Live](https://mermaid.live)
- GitHub/GitLab markdown rendering
- [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli)
- Obsidian, Notion, and other tools with Mermaid support

### SVG Format (with converter)

```bash
chord visualise program.chord --format svg --output diagram.svg
```

Produces an SVG file ready for embedding in documentation or web pages.

### PNG Format (with converter)

```bash
chord visualise program.chord --format png --output diagram.png
```

Produces a PNG image file suitable for presentations and reports.

### Detailed Metadata Example

```mermaid
graph TD
    A["Scena<br/>line: 1<br/>origin: stdlib/core"]
    A --> B["state: Initial<br/>type: State<br/>inherited: false"]
    A --> C["state: Active<br/>type: State<br/>inherited: true<br/>from: Base.Active"]
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format (ignored for visualise; uses `--format`)
- `NO_COLOR` — Disable ANSI colors when set
- `MERMAID_OUTPUT_FORMAT` — Default Mermaid format (mermaid, svg, png)

## Error Codes

- `0` — Success
- `1` — Syntax error in source file
- `2` — Invalid artifact type specified
- `3` — Output file not writable
- `4` — Diagram generation failed
- `5` — File not found
- `6` — Converter not installed (for SVG/PNG output)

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
