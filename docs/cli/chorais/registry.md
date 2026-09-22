# chorais registry

Registry operations: inspect, query, and manage distributed registry state.

## Synopsis

```bash
chorais registry <subcommand> [OPTIONS]
```

## Description

`chorais registry` provides access to Chorais registry for:
- Inspecting local and distributed registry state
- Querying entries with powerful filtering
- Checking registry consistency
- Managing namespace dependencies
- Analyzing governance and provenance

## Subcommands

### inspect

Inspect local registry state with summary and detailed entry metadata.

```bash
chorais registry inspect [--format {json|yaml|text}]
```

**Example:**
```bash
chorais registry inspect --format json
```

**Output:**
```
Registry Inspection
===================

Summary:
  Total Entries: 847
  Namespaces: 3 (stdlib, workspace, plugins)
  Types: 12 (persona, pipe, cluster, invoke, etc.)

By Namespace:
  stdlib:       642 entries
  workspace:    180 entries
  plugins:      25 entries

By Type:
  persona:      245 entries
  pipe:         189 entries
  invoke:       156 entries
  cluster:      89 entries
  state:        78 entries
  ...

Recent Entries:
  1. workspace/handlers/ProcessHandler
  2. stdlib/core/Filter
  3. workspace/models/User
```

---

### distributed-inspect

Inspect distributed registry topology from Sutarti runtime endpoints.

```bash
chorais registry distributed-inspect [--endpoint <URL>] [--node <ID>] [--mesh <NAME>] [--format {json|text}]
```

**Options:**
- `--endpoint <URL>` — Remote endpoint (default: http://localhost:8080)
- `--node <ID>` — Specific node ID to inspect
- `--mesh <NAME>` — Mesh name to inspect
- `--format {json|text}` — Output format

**Example:**
```bash
chorais registry distributed-inspect --endpoint http://cluster:9999 --format json
```

**Output:**
```json
{
  "topology": {
    "mesh_id": "cluster1",
    "nodes": [
      {
        "node_id": "node1",
        "endpoint": "http://node1:9999",
        "registry_entries": 847,
        "status": "healthy",
        "last_sync": "2026-09-18T14:29:00Z"
      },
      {
        "node_id": "node2",
        "endpoint": "http://node2:9999",
        "registry_entries": 847,
        "status": "healthy",
        "last_sync": "2026-09-18T14:29:02Z"
      }
    ]
  }
}
```

---

### dependencies

Show registry dependencies for a Chord file.

```bash
chorais registry dependencies <file> [--format {json|yaml|text}] [--recursive]
```

**Options:**
- `<file>` — Path to .chord source file
- `--format {json|yaml|text}` — Output format
- `--recursive` — Include transitive dependencies

**Example:**
```bash
chorais registry dependencies program.chord --format json
```

**Output:**
```json
{
  "file": "program.chord",
  "direct_dependencies": [
    {
      "namespace": "stdlib",
      "name": "core/Handler",
      "type": "persona",
      "version": "1.2.0"
    },
    {
      "namespace": "workspace",
      "name": "handlers/ProcessHandler",
      "type": "persona",
      "version": "0.5.1"
    }
  ],
  "transitive_dependencies": [
    {
      "namespace": "stdlib",
      "name": "core/Pipe",
      "type": "pipe",
      "version": "1.0.0",
      "required_by": ["stdlib/core/Handler"]
    }
  ]
}
```

---

### check-consistency

Check registry consistency across namespaces.

```bash
chorais registry check-consistency [--strict] [--fix] [--format {json|text}]
```

**Options:**
- `--strict` — Fail on any issue (default: warnings only)
- `--fix` — Auto-fix common issues
- `--format {json|text}` — Output format

**Example:**
```bash
chorais registry check-consistency --strict --format json
```

**Output:**
```
Registry Consistency Check
===========================

Status: ✓ Consistent

Checks Performed:
  ✓ Namespace isolation: OK
  ✓ Version conflicts: None
  ✓ Governance metadata: Valid
  ✓ Stdlib immutability: OK
  ✓ Provenance chain: Valid
  ✓ Circular dependencies: None

Summary:
  Total Entries: 847
  Issues Found: 0
  Warnings: 0
```

---

### query

Query registry entries with powerful filtering and pattern matching.

```bash
chorais registry query [<pattern>] [--namespace <NS>] [--type <TYPE>] [--version <VERSION>] [--governance <POSTURE>] [--provenance <HASH>] [--regex] [--format {json|yaml|text}]
```

**Options:**
- `<pattern>` — Pattern to match (default: match all)
- `--namespace <NS>` — Filter by namespace (stdlib, workspace, plugins)
- `--type <TYPE>` — Filter by type (persona, pipe, cluster, etc.)
- `--version <VERSION>` — Filter by version (e.g., "1.0.0", "1.x", ">0.5.0")
- `--governance <POSTURE>` — Filter by governance posture
- `--provenance <HASH>` — Filter by provenance hash
- `--regex` — Use regex pattern matching (default: substring match)
- `--format {json|yaml|text}` — Output format

**Examples:**

#### Query all handlers

```bash
chorais registry query ".*Handler" --type persona --regex --format text
```

#### Query workspace entries

```bash
chorais registry query --namespace workspace --format json
```

#### Query specific version

```bash
chorais registry query "core.*" --version "1.x" --regex
```

#### Query by governance

```bash
chorais registry query --governance "restricted" --format json
```

#### Complex query

```bash
chorais registry query "^workspace/.*" \
  --type persona \
  --version ">0.5.0" \
  --governance "public" \
  --regex \
  --format json
```

**Output:**
```json
{
  "query": "^workspace/.*",
  "filters": {
    "type": "persona",
    "version": ">0.5.0",
    "governance": "public"
  },
  "results": [
    {
      "namespace": "workspace",
      "name": "handlers/ProcessHandler",
      "type": "persona",
      "version": "0.6.0",
      "governance": {
        "posture": "public",
        "owner": "team-handlers",
        "created": "2026-01-15"
      },
      "provenance": {
        "hash": "abc123...",
        "chain_length": 3
      }
    }
  ],
  "count": 5
}
```

## Output Format

### JSON Format

Detailed JSON with all registry metadata.

### YAML Format

```yaml
registry:
  entries:
    - namespace: stdlib
      name: core/Handler
      type: persona
      version: 1.2.0
      governance:
        posture: restricted
```

### Text Format

```
Registry Query Results
======================

Matches: 5

1. workspace/handlers/ProcessHandler (persona v0.6.0)
   Owner: team-handlers
   Governance: public
   
2. workspace/models/User (cluster v0.1.0)
   Owner: team-data
   Governance: internal
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Query error
- `2` — Registry connection error
- `3` — Consistency check failed
- `4` — File not found

## Related Commands

- [`chorais governance`](./index.md#governance) — Governance analysis
- [`chorais abyss`](./index.md#abyss) — Storage operations
- [`chord registry`](../chord/index.md) — Language-level registry operations

## See Also

- [Registry Guide](../../guides/registry.md)
- [Workspace Configuration](../../guides/workspace.md)
- [Governance Framework](../../guides/governance.md)
