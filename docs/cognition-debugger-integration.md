# Cognition Debugger Integration

Cognition traces can be adapted into the Runtime Debugger v1 timeline model.

## Components

- Adapter: `cognition/debugger/adapter.py`
  - Converts `TraceModel` events into runtime debugger `RuntimeTraceEvent` envelopes.
- Bridge: `cognition/debugger/bridge.py`
  - Loads a trace file and returns `RuntimeDebuggerSessionV1`.
- CLI: `cognition/debugger/cli.py`
  - Executes debugger commands against cognition trace sessions.

## CLI Usage

Run debugger bridge over a cognition trace:

```bash
python -m cognition.debugger.cli cognition --trace trace.json --format json
```

Run one stepping command:

```bash
python -m cognition.debugger.cli cognition --trace trace.json --cmd step-over --format json
```

Supported command aliases:

- `step-in`
- `step-out`
- `step-over`
- `step-to-evaluator`
- `step-to-runtime`
- `step-to-distributed`
- `step-to-error`
- `compare-replay`
- `capture-snapshot`

## Trace Input Shape

Expected trace JSON payload:

```json
{
  "execution_id": "example-exec-001",
  "events": [
    {
      "event_index": 0,
      "stage": "validate_input",
      "subsystem": "io_validator",
      "event_type": "validated",
      "payload": {"execution_id": "example-exec-001"}
    }
  ]
}
```
