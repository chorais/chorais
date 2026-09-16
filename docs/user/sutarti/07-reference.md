# Command Reference: Complete CLI Guide

This is the comprehensive reference guide for all Sutarti CLI commands, options, and arguments.

## Table of Contents

- [Global Options](#global-options)
- [Commands Summary](#commands-summary)
- [Detailed Command Reference](#detailed-command-reference)
- [Exit Codes](#exit-codes)
- [Environment Variables](#environment-variables)
- [Configuration Files](#configuration-files)
- [Shell Completion](#shell-completion)

---

## Global Options

Global options can be placed before any command and affect runtime behavior.

### `--mode`

**Values**: `standalone`, `mesh`  
**Default**: `standalone`  
**Description**: Runtime mode

```bash
sutarti --mode standalone start    # Single-node mode (default)
sutarti --mode mesh start          # Distributed mesh mode
```

### `--node-id`

**Type**: String  
**Default**: Auto-generated (e.g., `node-xyz789`)  
**Description**: Unique node identifier within mesh

```bash
sutarti --node-id worker-1 start
sutarti --node-id bootstrap start
sutarti --node-id node-123-abc start
```

**Best Practices**:
- Use descriptive names: `bootstrap`, `worker-1`, `worker-2`
- Keep IDs short and alphanumeric (dash-separated)
- Use consistent naming across your cluster
- Auto-generated IDs work fine for single-node or temporary clusters

### `--mesh-id`

**Type**: String  
**Default**: None (required for mesh mode)  
**Description**: Mesh cluster identifier

```bash
sutarti --mode mesh --mesh-id production-cluster start
sutarti --mode mesh --mesh-id staging-cluster start
sutarti --mode mesh --mesh-id dev-mesh start
```

**Best Practices**:
- Use descriptive names: `production-cluster`, `staging-cluster`
- All nodes in a cluster must use the same `--mesh-id`
- Avoid changing mesh ID once nodes are joined

### `--output`

**Values**: `text`, `json`, `yaml`  
**Default**: `text`  
**Description**: Output format for command results

```bash
sutarti --output text status      # Human-readable text (default)
sutarti --output json status      # Machine-readable JSON (deterministic)
sutarti --output yaml status      # YAML-like structured output
```

**Format Characteristics**:
- **text**: Human-readable, good for CLI
- **json**: Deterministic (sorted keys), good for parsing/automation
- **yaml**: Structured but readable, good for config management

---

## Commands Summary

| Command | Subcommand | Purpose |
|---------|-----------|---------|
| `start` | — | Start runtime |
| `stop` | — | Stop runtime |
| `status` | — | Show runtime status |
| `exec` | — | Execute Chord file |
| `registry` | `snapshot` | Export registry snapshot |
| `registry` | `merge` | Merge registry snapshot |
| `registry` | `export` | Export to mesh peers |
| `cluster` | `join` | Join mesh cluster |
| `cluster` | `leave` | Leave mesh cluster |
| `health` | — | Detailed health check |
| `observe` | — | Monitor events |

---

## Detailed Command Reference

### Runtime Lifecycle Commands

#### `sutarti start`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] start [OPTIONS]`

**Options**:
```
--endpoint <url>    HTTP endpoint for REST API (optional)
```

**Example**:
```bash
sutarti start
sutarti --mode mesh --mesh-id prod --node-id worker-1 start --endpoint http://localhost:9000
```

**Exit Code**: 
- `0` = Success
- `1` = Failure (see stderr for details)

---

#### `sutarti stop`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] stop`

**Options**: None

**Example**:
```bash
sutarti stop
sutarti --node-id worker-1 stop
```

**Exit Code**: 
- `0` = Success
- `1` = Runtime not running or shutdown error

---

#### `sutarti status`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] status`

**Options**: None

**Example**:
```bash
sutarti status
sutarti --output json status
sutarti --node-id worker-1 status
```

**Exit Code**: 
- `0` = Success
- `1` = Runtime not running

---

### Execution Commands

#### `sutarti exec`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] exec FILE [OPTIONS]`

**Arguments**:
```
FILE                File path to .chord file (required)
```

**Options**:
```
--persona <name>    Persona context (optional)
--scenario <name>   Scenario context (optional)
--query <string>    Query/input data (optional)
```

**Example**:
```bash
sutarti exec examples/hello.chord
sutarti exec examples/analysis.chord --persona data_analyst
sutarti exec examples/query.chord --persona analyst --query "SELECT * FROM users"
sutarti --output json exec examples/workflow.chord --scenario production
```

**Exit Code**: 
- `0` = Execution succeeded
- `1` = File not found or execution failed

---

### Registry Commands

#### `sutarti registry snapshot`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] registry snapshot [OPTIONS]`

**Options**:
```
--output-file <path>    Save snapshot to file (optional)
```

**Example**:
```bash
sutarti registry snapshot
sutarti registry snapshot --output-file backup.json
sutarti --output json registry snapshot --output-file backup.json
```

**Exit Code**: 
- `0` = Success
- `1` = Failure

---

#### `sutarti registry merge`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] registry merge SNAPSHOT_FILE`

**Arguments**:
```
SNAPSHOT_FILE       Path to snapshot file to merge (required)
```

**Options**: None

**Example**:
```bash
sutarti registry merge backup.json
sutarti --output json registry merge peer-snapshot.json
sutarti --node-id worker-1 registry merge /path/to/snapshot.json
```

**Exit Code**: 
- `0` = Merge succeeded
- `1` = File not found or merge failed

---

#### `sutarti registry export`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] registry export [OPTIONS]`

**Options**:
```
--object-type <type>    Filter by object type (optional)
```

**Example**:
```bash
sutarti --mode mesh registry export
sutarti --mode mesh registry export --object-type personas
sutarti --mode mesh --node-id worker-1 --output json registry export --object-type scenas
```

**Exit Code**: 
- `0` = Export succeeded
- `1` = Not in mesh mode or no peers

---

### Cluster Commands

#### `sutarti cluster join`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] cluster join PEER_NODE PEER_ENDPOINT`

**Arguments**:
```
PEER_NODE           Peer node ID (required)
PEER_ENDPOINT       Peer HTTP endpoint URL (required)
```

**Options**: None

**Example**:
```bash
sutarti --mode mesh --node-id worker-2 cluster join worker-1 http://worker-1.local:8000
sutarti --mode mesh --mesh-id prod --node-id w2 cluster join w1 http://192.168.1.100:9000
sutarti --mode mesh --node-id node-2 --output json cluster join node-1 http://node-1.example.com:8000
```

**Exit Code**: 
- `0` = Join succeeded
- `1` = Connection failed or mesh mode not enabled

---

#### `sutarti cluster leave`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] cluster leave`

**Options**: None

**Example**:
```bash
sutarti --mode mesh --node-id worker-1 cluster leave
sutarti --mode mesh --node-id worker-2 --output json cluster leave
```

**Exit Code**: 
- `0` = Leave succeeded
- `1` = Not in mesh or not in cluster

---

### Observability Commands

#### `sutarti health`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] health`

**Options**: None

**Example**:
```bash
sutarti health
sutarti --output json health
sutarti --node-id worker-1 health
```

**Exit Code**: 
- `0` = Health check completed (check status field in output)
- `1` = Runtime not running

---

#### `sutarti observe`

**Synopsis**: `sutarti [GLOBAL_OPTIONS] observe [OPTIONS]`

**Options**:
```
--tail <number>         Number of recent events (default: 50)
--filter <string>       Filter events by substring (optional)
```

**Example**:
```bash
sutarti observe
sutarti observe --tail 20
sutarti observe --filter execution
sutarti observe --filter mesh --tail 10
sutarti --output json observe --filter error --tail 50
```

**Exit Code**: 
- `0` = Success
- `1` = Runtime not running

---

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Command executed successfully |
| `1` | Command failed (error details in stderr) |

**Checking exit codes in shell**:

```bash
sutarti start
if [ $? -eq 0 ]; then
  echo "Start successful"
else
  echo "Start failed"
fi
```

**Using with shell conditionals**:

```bash
sutarti exec example.chord && echo "Success" || echo "Failed"
```

---

## Environment Variables

Currently, Sutarti doesn't use environment variables for configuration, but they may be useful in your scripts:

```bash
# Store node ID in environment
export SUTARTI_NODE_ID="worker-1"
sutarti --node-id $SUTARTI_NODE_ID start

# Store mesh ID
export SUTARTI_MESH_ID="production-cluster"
sutarti --mode mesh --mesh-id $SUTARTI_MESH_ID start

# Store preferred output format
export SUTARTI_OUTPUT="json"
sutarti --output $SUTARTI_OUTPUT status
```

---

## Configuration Files

Sutarti doesn't use configuration files by default, but you can create shell scripts:

**File: `sutarti-config.sh`**
```bash
#!/bin/bash

# Sutarti configuration
export SUTARTI_NODE_ID="worker-1"
export SUTARTI_MESH_ID="production-cluster"
export SUTARTI_MODE="mesh"
export SUTARTI_OUTPUT="json"

# Helper functions
sutarti_start() {
  sutarti --mode $SUTARTI_MODE \
    --mesh-id $SUTARTI_MESH_ID \
    --node-id $SUTARTI_NODE_ID \
    --output $SUTARTI_OUTPUT \
    start "$@"
}

sutarti_stop() {
  sutarti --node-id $SUTARTI_NODE_ID stop
}

sutarti_status() {
  sutarti --output $SUTARTI_OUTPUT status
}
```

**Usage**:
```bash
source sutarti-config.sh
sutarti_start
sutarti_status
sutarti_stop
```

---

## Shell Completion

### Bash Completion

**File: `/etc/bash_completion.d/sutarti`**
```bash
_sutarti_completion() {
  local cur="${COMP_WORDS[COMP_CWORD]}"
  local prev="${COMP_WORDS[COMP_CWORD-1]}"
  
  case "${COMP_WORDS[1]}" in
    start|stop|status|health|observe)
      COMPREPLY=($(compgen -W "--mode --node-id --mesh-id --output --help" -- $cur))
      ;;
    exec)
      COMPREPLY=($(compgen -W "--persona --scenario --query --help" -- $cur))
      ;;
    registry)
      COMPREPLY=($(compgen -W "snapshot merge export --help" -- $cur))
      ;;
    cluster)
      COMPREPLY=($(compgen -W "join leave --help" -- $cur))
      ;;
  esac
}

complete -F _sutarti_completion sutarti
```

**Installation**:
```bash
sudo cp completion_script /etc/bash_completion.d/sutarti
source /etc/bash_completion.d/sutarti
```

### Zsh Completion

```bash
# Add to ~/.zshrc
fpath=(~/.zsh/completion $fpath)
autoload -Uz compinit && compinit

# sutarti completion
compdef sutarti
```

---

## Advanced Usage Patterns

### Pattern 1: Function Wrapper

```bash
#!/bin/bash

sutarti() {
  command sutarti "$@"
  local exit_code=$?
  
  if [ $exit_code -ne 0 ]; then
    echo "Command failed with exit code: $exit_code" >&2
  fi
  
  return $exit_code
}
```

### Pattern 2: Automatic Retry

```bash
#!/bin/bash

sutarti_with_retry() {
  local max_attempts=3
  local attempt=1
  
  while [ $attempt -le $max_attempts ]; do
    echo "Attempt $attempt..."
    if "$@"; then
      return 0
    fi
    attempt=$((attempt + 1))
    sleep 2
  done
  
  echo "Failed after $max_attempts attempts" >&2
  return 1
}

# Usage
sutarti_with_retry sutarti cluster join worker-1 http://worker-1:8000
```

### Pattern 3: Logging

```bash
#!/bin/bash

SUTARTI_LOG="sutarti.log"

sutarti_log() {
  local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
  echo "[$timestamp] $*" >> $SUTARTI_LOG
  "$@" 2>&1 | tee -a $SUTARTI_LOG
}

# Usage
sutarti_log sutarti start
sutarti_log sutarti status
sutarti_log sutarti stop
```

### Pattern 4: Monitoring Loop

```bash
#!/bin/bash

sutarti_monitor() {
  local interval=10
  
  while true; do
    clear
    echo "=== Sutarti Status Monitor ==="
    echo "Time: $(date)"
    echo ""
    sutarti --output json status | jq '.'
    echo ""
    echo "Recent events:"
    sutarti --output json observe --tail 5 | jq '.events[] | {timestamp, event_type, message}'
    sleep $interval
  done
}

# Usage
sutarti_monitor
```

---

## Common Issues and Solutions

### Issue: "Runtime not running"

**Cause**: No active runtime process

**Solution**:
```bash
sutarti start
# Retry command
sutarti status
```

### Issue: "Mesh ID mismatch"

**Cause**: Nodes using different mesh IDs

**Solution**:
```bash
# Verify mesh ID
sutarti --mode mesh --mesh-id production status

# Use consistent ID on all nodes
export MESH_ID="production-cluster"
sutarti --mode mesh --mesh-id $MESH_ID start
```

### Issue: "Connection refused"

**Cause**: Peer endpoint unreachable

**Solution**:
```bash
# Verify peer is running
# On peer: sutarti start --endpoint http://peer-ip:port

# Try again with correct endpoint
sutarti --mode mesh cluster join peer-node http://correct-ip:port
```

### Issue: "File not found"

**Cause**: Chord file path incorrect

**Solution**:
```bash
# Verify file exists
ls -la examples/my-chord.chord

# Use correct path
sutarti exec examples/my-chord.chord
```

---

## Performance Tips

1. **Use JSON output for scripts**: It's deterministic and easy to parse
   ```bash
   sutarti --output json status | jq '.registry.convergence_status'
   ```

2. **Filter events before display**: Reduces data transfer
   ```bash
   sutarti observe --filter execution --tail 10
   ```

3. **Use `--tail` to limit events**: Faster than loading entire log
   ```bash
   sutarti observe --tail 50  # Load last 50 instead of all
   ```

4. **Run health checks periodically**: Monitor cluster health
   ```bash
   while true; do sutarti health && sleep 60; done
   ```

---

## See Also

- [Getting Started](01-getting-started.md)
- [Runtime Commands](02-runtime-commands.md)
- [Execution Commands](03-execution-commands.md)
- [Registry Commands](04-registry-commands.md)
- [Cluster Commands](05-cluster-commands.md)
- [Observability Commands](06-observability-commands.md)
