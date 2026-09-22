# ensemble

Ecosystem-level onboarding, examples, documentation, and workspace inspection tools.

## Synopsis

```bash
ensemble <subcommand> [OPTIONS]
```

## Description

`ensemble` provides ecosystem-level tools for:
- First-run onboarding walkthroughs
- Example gallery metadata
- Ecosystem documentation site building
- Workspace asset ingestion inspection
- Reserved future bundling and publishing surfaces

## Commands

### onboard

Print a deterministic first-run onboarding walkthrough.

```bash
ensemble onboard [--example <NAME>] [--show-commands]
```

**Options:**
- `--example <NAME>` — Select a specific example to feature in the walkthrough
- `--show-commands` — Also print the underlying commands

**Example:**
```bash
ensemble onboard --example example1_basic
```

See [onboard](./onboard.md) for details.

---

### examples

Print deterministic example gallery metadata.

```bash
ensemble examples [--project-root <PATH>]
```

**Options:**
- `--project-root <PATH>` — Project root used to locate the example gallery

**Example:**
```bash
ensemble examples
```

See [examples](./examples.md) for details.

---

### docs

Build a deterministic ecosystem docs site.

```bash
ensemble docs [--project-root <PATH>] [--output-dir <PATH>]
```

**Options:**
- `--project-root <PATH>` — Project root used to locate the docs source
- `--output-dir <PATH>` — Directory where the built site is written

**Example:**
```bash
ensemble docs --output-dir ./site
```

See [docs](./docs.md) for details.

---

### bundle

**Reserved** ecosystem bundle command (future surface).

```bash
ensemble bundle
```

Prints `[chord.info] bundle command is reserved for a future tranche`. No behavior is implemented yet.

See [bundle](./bundle.md) for details.

---

### publish

**Reserved** ecosystem publish command (future surface).

```bash
ensemble publish
```

Prints `[chord.info] publish command is reserved for a future tranche`. No behavior is implemented yet.

See [publish](./publish.md) for details.

---

### workspace

Inspect workspace asset ingestion for ensemble loaders.

```bash
ensemble workspace [--workspace-root <PATH>] [--onboard]
```

**Options:**
- `--workspace-root <PATH>` — Workspace root to inspect (default: `.`)
- `--onboard` — Add an onboarding hint to the output

**Example:**
```bash
ensemble workspace --workspace-root /path/to/workspace
```

See [workspace](./workspace.md) for details.

---

## Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### First-run onboarding

```bash
ensemble onboard --example example1_basic
```

### Inspect the example gallery

```bash
ensemble examples
```

### Build the ecosystem docs site

```bash
ensemble docs --output-dir ./site
```

### Inspect workspace asset ingestion

```bash
ensemble workspace --workspace-root /path/to/workspace
```

## Output Format

### Text Format (default)

`onboard` prints a plain-text walkthrough. `bundle` and `publish` print a single informational line.

### JSON Format

`examples` and `docs` print a JSON NatosEnvelope. `workspace` prints a JSON summary (not enveloped).

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Command error
- `1` — Workspace asset validation error

## Related Commands

- [`chord`](../chord/index.md) — Language execution
- [`chorais`](../chorais/index.md) — Runtime tools
- [`ensemble workspace`](./workspace.md) — Workspace asset inspection

## See Also

- [Getting Started Guide](../../guides/getting-started.md)
- [Configuration Guide](../../guides/configuration.md)
- [Example Gallery](../../examples/)
