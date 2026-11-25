# sutarti registry

Manage local and distributed registries.

## Synopsis

```bash
sutarti registry <subcommand> [OPTIONS]
```

## Description

`sutarti registry` provides access to the Sutarti registry, allowing you to snapshot, merge, and export registry state. All subcommands operate against the running Sutarti server (the active endpoint, or the global `--endpoint` if provided). If no server is running, the command reports an error and suggests running `sutarti start`.

## Subcommands

### snapshot

Export a registry snapshot.

```bash
sutarti registry snapshot [--output-file <FILE>]
```

**Options:**
- `--output-file <FILE>` — Save the snapshot to a file

**Example:**
```bash
sutarti registry snapshot --output-file /tmp/registry.json
```

When `--output-file` is provided, the snapshot is written to the file and a confirmation is returned. Without it, the snapshot is printed directly.

---

### merge

Merge a distributed registry snapshot from a peer.

```bash
sutarti registry merge <snapshot_file>
```

**Arguments:**
- `<snapshot_file>` — Path to the snapshot file to merge (required)

**Example:**
```bash
sutarti registry merge /tmp/registry.json
```

> **Runtime status (truthful absence):** `merge` currently reports
> `501 not_implemented` — no truthful runtime source exists for registry
> merge on the operator origin (AD-DEMO-AL2-COMPOSITE-01 ruling Q4). The
> command prints the structured signal and exits `1`.

---

### export

Export the registry to distributed peers.

```bash
sutarti registry export [--object-type <TYPE>]
```

**Options:**
- `--object-type <TYPE>` — Filter by object type (personas, scenas, providers, etc.)

**Example:**
```bash
sutarti registry export --object-type personas
```

> **Runtime status (truthful absence):** `export` currently reports
> `501 not_implemented` — no truthful runtime source exists for registry
> export on the operator origin (AD-DEMO-AL2-COMPOSITE-01 ruling Q4). The
> command prints the structured signal and exits `1`.

## Output Format

The result of each subcommand is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Runtime Status Summary

- `snapshot` — Operational: returns the distributed registry snapshot (or writes it to `--output-file`).
- `merge` — Truthful absence: reports `501 not_implemented` and exits `1`.
- `export` — Truthful absence: reports `501 not_implemented` and exits `1`.

## Error Codes

- `0` — Success
- `1` — Runtime not running, unknown registry command, or error during the operation

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti cluster`](./cluster.md) — Manage mesh cluster membership
- [`chorais registry`](../chorais/registry.md) — Language-level registry operations

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Registry Guide](../../guides/registry.md)
