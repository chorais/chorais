# sutarti exec

Execute a Chord file on the running Sutarti server.

## Synopsis

```bash
sutarti exec <file> [--persona <NAME>] [--scenario <NAME>] [--query <TEXT>] [OPTIONS]
```

## Description

`sutarti exec` sends a Chord file to the running Sutarti server for execution. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error and suggests running `sutarti start`.

Execution can be customized with an optional persona, scenario, and query.

## Arguments

- `<file>` — Path to the `.chord` file to execute (required)

## Options

- `--persona <NAME>` — Persona to use for execution
- `--scenario <NAME>` — Scenario/scena to use
- `--query <TEXT>` — Query or input for execution

## Examples

### Execute a Chord file

```bash
sutarti exec program.chord
```

### Execute with a persona

```bash
sutarti exec program.chord --persona support-agent
```

### Execute with a scenario

```bash
sutarti exec program.chord --scenario onboarding
```

### Execute with a query

```bash
sutarti exec program.chord --query "summarize the latest report"
```

### Execute on a custom endpoint

```bash
sutarti exec program.chord --endpoint http://127.0.0.1:9090
```

## Output Format

The execution result is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success
- `1` — Runtime not running, or error during execution

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti status`](./status.md) — Show runtime status
- [`sutarti observe`](./observe.md) — Show observability events

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [User Guide: Runtime Execution](../../user/sutarti/03-execution-commands.md)
