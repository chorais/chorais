# Chorais Debugging Guide

This guide explains how to debug Chord files, traces, and observability data using Chorais CLI.

## Table of Contents

1. [Overview](#overview)
2. [Getting Envelopes](#getting-envelopes)
3. [Saving & Loading Envelopes](#saving--loading-envelopes)
4. [Trace Inspection](#trace-inspection)
5. [Replay & Determinism](#replay--determinism)
6. [Lineage Inspection](#lineage-inspection)
7. [Governance & Security](#governance--security)
8. [Examples](#examples)

## Overview

Chorais provides integrated debugging tools for:

- **Trace Viewing**: Inspect execution traces with deterministic timeline/stream views
- **Profiling**: Analyze performance and resource usage
- **Replay**: Re-execute runs with recorded state for debugging
- **Lineage**: Track data flow and execution dependencies
- **Governance**: Inspect security posture and governance metadata

All tools use **deterministic JSON output** (`sort_keys=True`) for reproducible results.

## Getting Envelopes

An "envelope" is a JSON structure containing observability data about a Chord execution.

### From `chorais run` with `--envelope-out`

```bash
# Run a chord file and save the execution envelope
chorais run path/to/file.chord --envelope-out /tmp/execution.json

# Output will be the canonical JSON execution result
# Plus an envelope file will be written to /tmp/execution.json
```

The envelope contains:
- LLM inputs/outputs
- Execution timeline
- Truncation metadata (if applicable)
- Trace hash (for determinism verification)
- Persona and scena metadata

### Manual Envelope Creation

For testing, you can create a minimal envelope:

```json
{
  "execution_id": "exec-001",
  "trace": [
    {
      "timestamp": "2026-09-07T10:00:00Z",
      "event_type": "start",
      "component": "executor"
    }
  ],
  "metadata": {
    "trace_hash": "abc123def456"
  }
}
```

## Saving & Loading Envelopes

### Save Envelope to Disk

```bash
# During execution
chorais run path/to/file.chord --envelope-out /tmp/my-run.json

# This creates: /tmp/my-run.json with deterministic structure
```

### Load Envelope from Disk

```bash
# For trace inspection
chorais trace inspect "$(cat /tmp/my-run.json)"

# For replay analysis
chorais replay "$(cat /tmp/my-run.json)"

# For lineage inspection
chorais lineage "$(cat /tmp/my-run.json)"
```

### Envelope Round-Trip

Envelopes are deterministic:

```bash
# Save
chorais run path/to/file.chord --envelope-out /tmp/env1.json

# Load and replay
chorais replay "$(cat /tmp/env1.json)" --format json > /tmp/replay1.json

# Load again and verify
chorais replay "$(cat /tmp/env1.json)" --format json > /tmp/replay2.json

# Compare (should be identical)
diff /tmp/replay1.json /tmp/replay2.json  # No differences
```

## Trace Inspection

### View Execution Timeline

```bash
# Display trace as deterministic timeline
chorais trace timeline '{"execution_id": "exec-001", "trace": [...]}'

# With filtering
chorais trace timeline '{"execution_id": "exec-001", "trace": [...]}' \
  --domain my_domain \
  --kind persona_call
```

### View Event Stream

```bash
# Display trace as event stream
chorais trace stream '{"execution_id": "exec-001", "trace": [...]}'

# Filter to errors only
chorais trace stream '{"execution_id": "exec-001", "trace": [...]}' --error
```

### Inspect Envelope Structure

```bash
# Show detailed envelope structure
chorais trace inspect '{"execution_id": "exec-001", "trace": [...]}'
```

### Filter Traces

```bash
# Filter by multiple domains and kinds
chorais trace filter '{"execution_id": "exec-001", "trace": [...]}' \
  --domain domain1 \
  --domain domain2 \
  --kind event_type1 \
  --name function_name

# Deterministic output
chorais trace filter ... --format json | jq '.' | sort_keys
```

## Replay & Determinism

### Understanding `trace_hash`

The `trace_hash` is a deterministic hash of execution events. Identical executions produce identical hashes.

```bash
# Get trace hash from envelope
chorais trace inspect /tmp/env.json | jq '.metadata.trace_hash'

# Verify determinism
chorais run path/to/file.chord --envelope-out /tmp/env1.json
chorais run path/to/file.chord --envelope-out /tmp/env2.json

# Extract trace hashes (should be identical)
cat /tmp/env1.json | jq '.metadata.trace_hash'
cat /tmp/env2.json | jq '.metadata.trace_hash'
# Both outputs should match if execution is deterministic
```

### Replay with Reference Envelope

```bash
# Replay against reference to detect divergence
chorais replay '{"execution_id": "exec-001", ...}' \
  --reference-envelope '{"execution_id": "ref-001", ...}' \
  --format json
```

### Truncation Detection

If an execution was truncated (e.g., token limit reached):

```bash
# Inspect envelope for truncation
chorais trace inspect /tmp/env.json | jq '.metadata.truncation'

# Output:
# {
#   "was_truncated": true,
#   "truncation_reason": "token_limit",
#   "tokens_used": 4096,
#   "max_tokens": 4096
# }
```

## Lineage Inspection

### View Data Dependencies

```bash
# Inspect lineage of execution
chorais lineage '{"execution_id": "exec-001", ...}'

# Shows:
# - Data inputs
# - Transformation steps
# - Output dependencies
# - Cross-module calls
```

### Filter Lineage by Name

```bash
chorais lineage '{"execution_id": "exec-001", ...}' \
  --name data_source \
  --format json
```

### Lineage with Reference

```bash
chorais lineage '{"execution_id": "exec-001", ...}' \
  --reference-envelope '{"execution_id": "ref-001", ...}' \
  --format json
```

## Governance & Security

### Inspect Active Governance Posture

```bash
# Show current governance settings
chorais governance summary

# Output:
# {
#   "active_posture": "protected",
#   "policies": [...],
#   "provenance_chain": [...]
# }
```

### View Default Governance Profiles

```bash
# Show default governance from registry
chorais governance defaults

# Output:
# {
#   "default_profile": "workspace_default",
#   "stdlib_profiles": [...],
#   "workspace_profiles": [...],
#   "plugin_profiles": [...]
# }
```

### Analyze Security for a File

```bash
# Analyze governance for a chord file
chorais governance analyze path/to/file.chord --verbose

# Output:
# {
#   "status": "secure",
#   "security_audit": {...},
#   "execution_log": {...}
# }
```

## Examples

### Complete Debugging Workflow

```bash
# 1. Run chord file and capture envelope
chorais run /tmp/my_scena.chord --envelope-out /tmp/execution.json

# 2. Load envelope into variable
ENVELOPE=$(cat /tmp/execution.json)

# 3. Inspect trace timeline
chorais trace timeline "$ENVELOPE" --format json | jq '.events[] | .timestamp'

# 4. Check for errors
chorais trace stream "$ENVELOPE" --error --format json

# 5. Inspect lineage
chorais lineage "$ENVELOPE" --format json

# 6. Verify determinism
chorais run /tmp/my_scena.chord --envelope-out /tmp/execution2.json
ENVELOPE2=$(cat /tmp/execution2.json)

# Compare trace hashes
echo "Hash 1: $(echo "$ENVELOPE" | jq '.metadata.trace_hash')"
echo "Hash 2: $(echo "$ENVELOPE2" | jq '.metadata.trace_hash')"
```

### Testing with Reference Envelope

```bash
# Create baseline
chorais run /tmp/scena.chord --envelope-out /tmp/baseline.json
BASELINE=$(cat /tmp/baseline.json)

# Test with changes
chorais run /tmp/scena.chord --envelope-out /tmp/current.json
CURRENT=$(cat /tmp/current.json)

# Compare
chorais replay "$CURRENT" --reference-envelope "$BASELINE" --format json
```

### Governance Compliance Check

```bash
# Get governance summary
chorais governance summary --format json > /tmp/gov-summary.json

# Analyze file against governance
chorais governance analyze /tmp/my_scena.chord --verbose

# Verify it matches defaults
chorais governance defaults --format json > /tmp/gov-defaults.json

# Compare
diff <(jq '.default_profile' /tmp/gov-defaults.json) \
     <(jq '.active_posture' /tmp/gov-summary.json)
```

### Batch Analysis with Determinism Verification

```bash
#!/bin/bash

CHORD_FILES=(
  /tmp/scena1.chord
  /tmp/scena2.chord
  /tmp/scena3.chord
)

for file in "${CHORD_FILES[@]}"; do
  # Run twice
  chorais run "$file" --envelope-out /tmp/run1.json
  chorais run "$file" --envelope-out /tmp/run2.json
  
  # Get trace hashes
  hash1=$(jq '.metadata.trace_hash' /tmp/run1.json)
  hash2=$(jq '.metadata.trace_hash' /tmp/run2.json)
  
  # Check determinism
  if [ "$hash1" == "$hash2" ]; then
    echo "✓ $file: Deterministic (hash: $hash1)"
  else
    echo "✗ $file: Non-deterministic!"
    echo "  Run 1: $hash1"
    echo "  Run 2: $hash2"
  fi
done
```

## Integration with Sutarti and Cognition

### Sutarti Runtime Integration

When using Sutarti standalone or mesh mode:

```bash
# Get envelope from Sutarti REST API
curl -X POST http://localhost:8080/api/execution/run \
  -H "Content-Type: application/json" \
  -d '{"chord": "path/to/file.chord"}' \
  > /tmp/sutarti-envelope.json

# Analyze with Chorais debugging
ENVELOPE=$(cat /tmp/sutarti-envelope.json)
chorais trace timeline "$ENVELOPE"
chorais lineage "$ENVELOPE"
```

### Cognition Integration

For Cognition-based reasoning:

```bash
# Get reasoning envelope from Cognition
chorais run /tmp/reasoning.chord --envelope-out /tmp/reasoning-envelope.json

# Inspect reasoning trace
chorais trace inspect "$(cat /tmp/reasoning-envelope.json)" \
  --domain cognition_reasoning \
  --format json
```

## Determinism & Reproducibility

All Chorais debugging tools produce **deterministic JSON output**:

```bash
# Run 1
chorais trace inspect /tmp/env.json --format json | md5sum
# d41d8cd98f00b204e9800998ecf8427e

# Run 2
chorais trace inspect /tmp/env.json --format json | md5sum
# d41d8cd98f00b204e9800998ecf8427e
# Identical!
```

This is guaranteed because:
1. All JSON is serialized with `sort_keys=True`
2. No random ordering of collections
3. Timestamps are frozen in envelopes
4. Trace hashes are deterministic

## Troubleshooting

### "Invalid envelope" Error

```bash
# Make sure envelope is valid JSON
cat /tmp/env.json | jq . > /dev/null && echo "Valid JSON"

# Make sure required fields are present
jq 'keys' /tmp/env.json  # Check structure
```

### Trace Hash Mismatch

```bash
# This indicates non-deterministic execution
# Check for:
# - Random number generation
# - Unordered dictionary iteration
# - Network calls
# - File I/O timing

# Compare traces side-by-side
chorais trace inspect /tmp/run1.json --format json | jq '.trace'
chorais trace inspect /tmp/run2.json --format json | jq '.trace'

# Find differences
diff <(jq '.trace | sort_by(.timestamp)' /tmp/run1.json) \
     <(jq '.trace | sort_by(.timestamp)' /tmp/run2.json)
```

### Envelope Not Created

```bash
# Make sure --envelope-out path is writable
touch /tmp/test-write.txt && rm /tmp/test-write.txt

# Make sure to redirect to a file, not stdout
chorais run /tmp/file.chord --envelope-out /tmp/env.json  # Correct
chorais run /tmp/file.chord > /tmp/result.json  # Result only, not envelope
```

## See Also

- [Registry Documentation](../registry.md) - Registry inspection and management
- [Governance Documentation](../governance.md) - Security and governance
- [CLI Reference](../cli-reference.md) - Complete CLI documentation
