# Execution Commands: Execute Chord Files

This guide covers the `exec` command for running Chord files with various execution contexts.

## `sutarti exec` - Execute a Chord File

Executes a Chord file with optional persona, scenario, and query parameters.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] exec FILE [OPTIONS]
```

### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `FILE` | path | Yes | Path to `.chord` file to execute |

### Options

| Option | Value | Required | Description |
|--------|-------|----------|-------------|
| `--persona` | string | No | Persona context for execution (e.g., "data_analyst", "ml_engineer") |
| `--scenario` | string | No | Scenario or scena context for execution |
| `--query` | string | No | Query or input data for execution |

### Global Options

Supports all [global options](01-getting-started.md#global-options):
- `--mode` (standalone|mesh)
- `--node-id` (string)
- `--mesh-id` (string)
- `--output` (text|json|yaml)

### Return Value (JSON)

```json
{
  "exec_id": "exec-abc123def456",
  "status": "completed",
  "chord_file": "examples/my-chord.chord",
  "persona": "data_analyst",
  "scenario": "daily_analysis",
  "query": "SELECT * FROM users WHERE active = true",
  "start_time": "2026-08-26T10:30:45.123456Z",
  "end_time": "2026-08-26T10:30:52.654321Z",
  "duration_seconds": 7.531,
  "result": {
    "output": "Analysis completed successfully",
    "rows_processed": 1250,
    "status": "success"
  },
  "error": null
}
```

### Examples

#### Example 1: Execute Chord File with Default Settings

```bash
$ sutarti exec examples/hello.chord
```

**Prerequisites**: A file at `examples/hello.chord` must exist

**Output**:
```
{'exec_id': 'exec-xyz789', 'status': 'completed', 'chord_file': 'examples/hello.chord', 'persona': None, 'scenario': None, 'query': None, 'start_time': '2026-08-26T10:30:45.123456Z', 'end_time': '2026-08-26T10:30:45.234567Z', 'duration_seconds': 0.111, 'result': {'output': 'Hello, World!', 'status': 'success'}, 'error': None}
```

#### Example 2: Execute with Persona Context (JSON Output)

```bash
$ sutarti --output json exec examples/data-analysis.chord --persona data_analyst
```

**Output**:
```json
{
  "chord_file": "examples/data-analysis.chord",
  "duration_seconds": 2.456,
  "end_time": "2026-08-26T10:30:47.580123Z",
  "error": null,
  "exec_id": "exec-abc123def456",
  "persona": "data_analyst",
  "query": null,
  "result": {
    "output": "Data analysis complete. Found 42 anomalies.",
    "status": "success"
  },
  "scenario": null,
  "start_time": "2026-08-26T10:30:45.123456Z",
  "status": "completed"
}
```

#### Example 3: Execute with Persona and Query

```bash
$ sutarti --output json exec examples/query-processor.chord --persona data_analyst --query "SELECT * FROM orders WHERE total > 1000"
```

**Output**:
```json
{
  "chord_file": "examples/query-processor.chord",
  "duration_seconds": 3.212,
  "end_time": "2026-08-26T10:30:48.335789Z",
  "error": null,
  "exec_id": "exec-query-proc-001",
  "persona": "data_analyst",
  "query": "SELECT * FROM orders WHERE total > 1000",
  "result": {
    "output": "Found 87 high-value orders. Total revenue: $125,340.",
    "rows": 87,
    "status": "success"
  },
  "scenario": null,
  "start_time": "2026-08-26T10:30:45.123456Z",
  "status": "completed"
}
```

#### Example 4: Execute with Scenario Context

```bash
$ sutarti --output json exec examples/ml-pipeline.chord --persona ml_engineer --scenario training_phase
```

**Output**:
```json
{
  "chord_file": "examples/ml-pipeline.chord",
  "duration_seconds": 15.847,
  "end_time": "2026-08-26T10:31:00.970234Z",
  "error": null,
  "exec_id": "exec-ml-train-001",
  "persona": "ml_engineer",
  "query": null,
  "result": {
    "accuracy": 0.9342,
    "model_id": "model-v2-20260826",
    "output": "Model training completed",
    "status": "success",
    "training_time_seconds": 15.2
  },
  "scenario": "training_phase",
  "start_time": "2026-08-26T10:30:45.123456Z",
  "status": "completed"
}
```

#### Example 5: Execute with All Contexts (YAML Output)

```bash
$ sutarti --output yaml exec examples/complex-workflow.chord --persona platform_engineer --scenario production_deployment --query "region=us-west-2"
```

**Output**:
```yaml
chord_file: examples/complex-workflow.chord
duration_seconds: 8.923
end_time: 2026-08-26T10:30:53.123456Z
error: null
exec_id: exec-deploy-prod-001
persona: platform_engineer
query: region=us-west-2
result:
  deployment_id: deploy-20260826-001
  health_check: passed
  output: Deployment successful
  services_deployed: 12
  status: success
scenario: production_deployment
start_time: 2026-08-26T10:30:45.123456Z
status: completed
```

#### Example 6: Execute in Mesh Mode (JSON Output)

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output json exec examples/distributed-task.chord --persona data_engineer
```

**Output**:
```json
{
  "chord_file": "examples/distributed-task.chord",
  "distributed_execution": {
    "coordinator": "worker-1",
    "participants": [
      "worker-1",
      "worker-2",
      "worker-3"
    ],
    "synchronization_time_ms": 234
  },
  "duration_seconds": 5.678,
  "end_time": "2026-08-26T10:30:50.801234Z",
  "error": null,
  "exec_id": "exec-dist-001",
  "persona": "data_engineer",
  "query": null,
  "result": {
    "output": "Distributed processing completed",
    "partitions_processed": 3,
    "status": "success",
    "total_rows": 1000000
  },
  "scenario": null,
  "start_time": "2026-08-26T10:30:45.123456Z",
  "status": "completed"
}
```

### Execution Status Values

| Status | Meaning |
|--------|---------|
| `pending` | Execution queued, waiting to start |
| `running` | Execution in progress |
| `completed` | Execution finished successfully |
| `failed` | Execution failed with error |
| `cancelled` | Execution was cancelled |

### File Formats

The `FILE` argument must be a Chord file (`.chord` extension). Chord files are structured specifications for execution workflows. Example minimal Chord file:

```chord
{
  "version": "1.0",
  "name": "hello-world",
  "steps": [
    {
      "name": "greet",
      "type": "output",
      "value": "Hello, World!"
    }
  ]
}
```

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `File not found: path/to/file` | Chord file doesn't exist at specified path | Verify file path is correct and file exists |
| `Error executing: Invalid chord file format` | File is not valid Chord format | Ensure file is properly formatted JSON/YAML |
| `Error executing: Persona not found: unknown_persona` | Persona referenced but not defined | Use a valid persona or define it in registry |
| `Runtime not started` | No active runtime | Start runtime first with `sutarti start` |
| `Error executing: Timeout` | Execution took longer than timeout | Increase timeout or optimize Chord file |

### Performance Considerations

- **Execution Duration**: Depends on Chord complexity and system resources
- **Mesh Coordination**: Multi-node execution has additional synchronization overhead
- **Resource Limits**: Individual executions may be limited by available CPU/memory
- **Concurrency**: Multiple concurrent executions compete for resources

### Advanced Usage

#### Chain Multiple Executions

```bash
#!/bin/bash

# Execute analysis chain
sutarti exec examples/extract.chord --persona data_engineer
sutarti exec examples/transform.chord --persona data_engineer
sutarti exec examples/load.chord --persona data_engineer

# Verify final state
sutarti status
```

#### Execute with Dynamic Query

```bash
#!/bin/bash

QUERY="SELECT COUNT(*) FROM users WHERE created_at > '2026-08-01'"
sutarti --output json exec examples/query.chord --persona data_analyst --query "$QUERY"
```

#### Parallel Executions (Background)

```bash
#!/bin/bash

# Start runtime
sutarti start

# Execute multiple tasks in background
sutarti exec examples/task1.chord --persona worker &
sutarti exec examples/task2.chord --persona worker &
sutarti exec examples/task3.chord --persona worker &

# Wait for all to complete
wait

# Check final status
sutarti status

# Stop runtime
sutarti stop
```

---

## See Also

- [Getting Started](01-getting-started.md)
- [Runtime Commands](02-runtime-commands.md)
- [Registry Commands](04-registry-commands.md)
- [Observability Commands](06-observability-commands.md)
- [Command Reference](07-reference.md)
