# sutarti exec

Execute a Chord file on the running Sutarti server.

## Synopsis

```bash
sutarti exec <file> [--persona <NAME>] [--scenario <NAME>] [--query <TEXT>] [OPTIONS]
```

## Description

`sutarti exec` sends a Chord file to the running Sutarti server for execution. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error and suggests running `sutarti start`.

The execution runs the Chord file with the optional query. `--persona` and `--scenario` are accepted and recorded (echoed) in the execution result, but the current execution pathway does not yet consume persona or scenario selection; supplying them does not change how the Chord file executes. See the [authentication note](./index.md#authentication) — governed commands require an authenticated session with the server.

## Arguments

- `<file>` — Path to the `.chord` file to execute (required)

## Options

- `--persona <NAME>` — Persona to record for the execution (echoed in the result; not yet consumed by the runtime execution pathway)
- `--scenario <NAME>` — Scenario/scena to record for the execution (echoed in the result; not yet consumed by the runtime execution pathway)
- `--query <TEXT>` — Query or input for execution (passed to the executed Chord program)

## Examples

### Execute a Chord file

```bash
sutarti exec program.chord
```

### Execute with a query

```bash
sutarti exec program.chord --query "summarize the latest report"
```

### Record a persona and scenario alongside the execution

```bash
sutarti exec program.chord --persona support-agent --scenario onboarding
```

The persona and scenario values are echoed back in the execution result. The execution itself runs the Chord file with the query only; persona/scenario selection is not yet consumed by the runtime execution pathway.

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
