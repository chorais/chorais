# chorais abyss

Abyss storage and versioning operations for distributed object storage.

## Synopsis

```bash
chorais abyss <subcommand> [OPTIONS]
```

## Description

`chorais abyss` manages Abyss distributed storage:
- Store versioned objects with metadata
- Retrieve objects by canonical AbyssRef URIs
- List and search stored objects
- Namespace and folder organization
- Automatic versioning

## Subcommands

### store

Store an object in Abyss storage.

```bash
chorais abyss store <file> --namespace <NS> [--type <TYPE>] [--name <NAME>] [--folder <FOLDER>] [--format {json|text}]
```

**Options:**
- `<file>` — Path to file or envelope to store (required)
- `--namespace <NS>` — Abyss namespace (required, format: `prefix/identifier[/subpath]*`)
- `--type <TYPE>` — Object type classification (default: `object`)
- `--name <NAME>` — Custom object name (default: filename)
- `--folder <FOLDER>` — Storage folder within namespace (default: `default`)
- `--format {json|text}` — Output format

**Example:**
```bash
chorais abyss store execution.json \
  --namespace team/project/executions \
  --type execution \
  --name exec_20260918 \
  --folder production
```

**Output:**
```json
{
  "ref": "abyss://team/project/executions/production/execution/exec_20260918@v1",
  "namespace": "team/project/executions",
  "folder": "production",
  "type": "execution",
  "name": "exec_20260918",
  "version": 1,
  "size_bytes": 1024,
  "created_at": "2026-09-18T14:30:00Z"
}
```

---

### get

Retrieve a versioned object from Abyss storage.

```bash
chorais abyss get <ref> [--version <VERSION>] [--output <FILE>] [--envelope] [--format {json|text}]
```

**Options:**
- `<ref>` — AbyssRef URI or shorthand (e.g., `abyss://team/project/executions/production/execution/exec_20260918@v1` or `team/project/executions/execution/exec_20260918`)
- `--version <VERSION>` — Specific version to retrieve (default: latest)
- `--output <FILE>` — Output file path (default: stdout)
- `--envelope` — Wrap output in NatosEnvelope
- `--format {json|text}` — Output format

**Example:**
```bash
# Full URI with version
chorais abyss get abyss://team/project/executions/production/execution/exec_20260918@v1

# Shorthand (latest version)
chorais abyss get team/project/executions/execution/exec_20260918

# Save to file
chorais abyss get team/project/executions/execution/exec_20260918 --output retrieved.json

# Wrap in envelope
chorais abyss get team/project/executions/execution/exec_20260918 --envelope --format json
```

---

### list

List objects in Abyss namespace.

```bash
chorais abyss list <namespace> [--folder <FOLDER>] [--type <TYPE>] [--recursive] [--format {json|yaml|text}] [--limit <N>]
```

**Options:**
- `<namespace>` — Abyss namespace to list (required)
- `--folder <FOLDER>` — Filter to specific folder (optional)
- `--type <TYPE>` — Filter by object type (optional)
- `--recursive` — Recursively list subfolders (default: false)
- `--format {json|yaml|text}` — Output format (default: json)
- `--limit <N>` — Maximum results (default: 100)

**Example:**
```bash
# List all objects in namespace
chorais abyss list team/project/executions --format json

# List execution folder only
chorais abyss list team/project/executions --folder production --type execution

# Recursive listing
chorais abyss list team/project --recursive --format text

# Limit results
chorais abyss list team/project/executions --limit 10 --format yaml
```

**Output:**
```json
{
  "namespace": "team/project/executions",
  "folder": "production",
  "objects": [
    {
      "ref": "abyss://team/project/executions/production/execution/exec_20260918@v1",
      "name": "exec_20260918",
      "type": "execution",
      "versions": [
        {
          "version": 1,
          "created_at": "2026-09-18T14:30:00Z",
          "size_bytes": 1024,
          "metadata": {}
        }
      ]
    },
    {
      "ref": "abyss://team/project/executions/production/execution/exec_20260917@v2",
      "name": "exec_20260917",
      "type": "execution",
      "versions": [
        {
          "version": 1,
          "created_at": "2026-09-17T14:30:00Z",
          "size_bytes": 1000
        },
        {
          "version": 2,
          "created_at": "2026-09-17T15:00:00Z",
          "size_bytes": 1020
        }
      ]
    }
  ],
  "total": 2,
  "limit": 100
}
```

## AbyssRef URI Format

```
abyss://namespace/folder/type/name@vN
```

Components:
- **namespace** — Namespace path (e.g., `team/project/executions`)
- **folder** — Folder within namespace (e.g., `production`, `default`)
- **type** — Object type (e.g., `execution`, `envelope`, `trace`)
- **name** — Object name (e.g., `exec_20260918`)
- **vN** — Version number (e.g., `v1`, `v2`, etc.)

## Examples

### Store execution envelope

```bash
chorais run program.chord --envelope-out /tmp/exec.json
chorais abyss store /tmp/exec.json \
  --namespace team/project/runs \
  --type execution \
  --name program_run_$(date +%s)
```

### Retrieve and analyze

```bash
chorais abyss get team/project/runs/execution/program_run_1234567890 \
  --output /tmp/analysis.json

chorais trace timeline --envelope-file /tmp/analysis.json
```

### List all executions

```bash
chorais abyss list team/project/runs --type execution --format json
```

### Retrieve specific version

```bash
chorais abyss get team/project/runs/execution/program_run_1234567890 --version 2
```

### Recursive listing

```bash
chorais abyss list team/project --recursive --format json
```

## Output Format

### JSON Format

Complete metadata and version information.

### YAML Format

Human-friendly YAML representation.

### Text Format

```
Abyss Storage List
==================

Namespace: team/project/executions
Folder: production

Objects:
  exec_20260918 (execution)
    v1: 1024 bytes, created 2026-09-18T14:30:00Z
    
  exec_20260917 (execution)
    v1: 1000 bytes, created 2026-09-17T14:30:00Z
    v2: 1020 bytes, created 2026-09-17T15:00:00Z
```

## Environment Variables

- `CHORAIS_ABYSS_ENDPOINT` — Abyss endpoint URL
- `CHORAIS_ABYSS_NAMESPACE` — Default namespace
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Storage error
- `2` — Object not found
- `3` — Version not found
- `4` — Permission denied
- `5` — Invalid URI format

## Related Commands

- [`chorais run`](./run.md) — Generate envelopes to store
- [`chorais registry`](./registry.md) — Registry operations
- [`chorais governance`](./index.md#governance) — Governance operations

## See Also

- [Abyss Storage Guide](../../guides/abyss-storage.md)
- [Namespace Organization](../../guides/namespace-organization.md)
- [Versioning Strategy](../../guides/versioning.md)
