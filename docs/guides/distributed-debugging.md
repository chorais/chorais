# Distributed Debugging

Debugging distributed Chord systems by stepping through execution, inspecting distributed lanes, and analyzing traces.

## Quick Start

```bash
# Run a debugger command non-interactively
chorais debug program.chord --cmd "step-to-distributed" --format table

# Start an interactive debugger session
chorais debug program.chord

# Render a trace timeline from an envelope file
chorais trace timeline --envelope-file execution.json --format table

# Visualize distributed execution across mesh nodes
chorais distributed --envelope-file execution.json
```

## Concepts

**Distributed debugging** in Chorais combines the deterministic debugger (`chorais debug`), the trace viewer (`chorais trace`), and the distributed execution visualizer (`chorais distributed`).

- **Debugger** — a deterministic Runtime Debugger CLI session. It steps through a timeline of events, sets breakpoints, takes snapshots, and inspects envelopes. It has **no `--distributed` flag**; distributed capabilities are exposed through the interactive `step-to-distributed` command and the `distributed` subcommand.
- **Timeline** — the ordered sequence of runtime trace events the debugger steps through.
- **Lane** — a distributed lineage lane (e.g., partition, lease, commit, reconcile). The `distributed` debugger command groups events by lane.
- **Replay** — aligning a recorded trace against the current timeline to detect divergence.
- **Trace viewer** — renders deterministic views of an execution trace: `timeline`, `stream`, `inspect`, and `filter`.
- **Distributed visualizer** — analyzes distributed execution across mesh nodes, showing node coordination, message passing, and state synchronization.

## Prerequisites

- The toolchain installed
- A Chord program or a saved execution envelope/trace
- Familiarity with the [Debugging Guide](debugging.md) and [Trace Analysis Guide](trace-analysis.md)

## Step-by-Step Workflow

### 1. Start a debugger session

```bash
chorais debug program.chord
```

Starts an interactive session. The positional argument accepts a `.chord`/`.json` artifact or raw chord source. Use `--format {table|json|ndjson}` to choose output format.

### 2. Run a single command non-interactively

```bash
chorais debug program.chord --cmd "step-to-distributed" --format json
```

`--cmd` runs one debugger command and exits. This is ideal for scripting and CI.

### 3. Step to a distributed event

Inside the interactive session, use the stepping commands:

```text
debug> step-to-distributed
```

`step-to-distributed` advances the cursor to the next distributed event. Other stepping commands include `step`, `step-in`, `step-out`, `step-over`, `step-to-evaluator`, `step-to-runtime`, and `step-to-error`.

### 4. Inspect distributed lanes

```text
debug> distributed lanes
debug> distributed next
debug> distributed diff
```

- `distributed lanes` — lists events grouped by lane.
- `distributed next` — steps to the next distributed event and shows its lane.
- `distributed diff` — compares runtime lanes against replay lanes.

### 5. Inspect distributed metadata

```text
debug> inspect distributed
```

Shows the current event's distributed metadata (partition, lease, commit, reconcile keys) and the lane groupings.

### 6. Save a trace from the session

```bash
chorais debug program.chord --cmd "step-to-distributed" --trace-output trace.json
```

`--trace-output` saves the execution trace as deterministic JSON. Use `--replay-trace <file>` to load a replay trace for alignment.

### 7. Analyze the trace

```bash
chorais trace timeline --envelope-file trace.json --format table
chorais trace stream --envelope-file trace.json --domain my_domain
chorais trace inspect --envelope-file trace.json
chorais trace filter --envelope-file trace.json --severity error
```

The trace viewer has four subcommands: `timeline`, `stream`, `inspect`, and `filter`. All support filters like `--domain`, `--kind`, `--stage-id`, `--source-identity`, `--severity`, `--lane`, `--metadata-path`/`--metadata-value`, and `--error`.

### 8. Visualize distributed execution

```bash
chorais distributed --envelope-file execution.json
```

Runs the Distributed Execution Visualiser, showing node coordination, message passing, and state synchronization across mesh nodes.

## Example: Distributed Debugging Session

```bash
# 1. Run and capture an envelope
chorais run program.chord --envelope-out execution.json

# 2. Step to the first distributed event non-interactively
chorais debug program.chord --cmd "step-to-distributed" --format table

# 3. Start an interactive session and inspect distributed state
chorais debug program.chord
# debug> distributed lanes
# debug> inspect distributed
# debug> step-to-distributed
# debug> quit

# 4. Analyze the trace timeline
chorais trace timeline --envelope-file execution.json --format table

# 5. Visualize distributed execution
chorais distributed --envelope-file execution.json
```

## Best Practices

- **Use `--cmd` for automation** — run single debugger commands non-interactively in CI.
- **Step to distributed events** — use `step-to-distributed` to land on distributed transitions, not just any event.
- **Group by lanes** — `distributed lanes` and `inspect distributed` reveal how events partition across lanes.
- **Save traces** — use `--trace-output` so you can replay and analyze later.
- **Filter traces** — use `--domain`/`--kind`/`--severity` to focus on relevant events.
- **Remember there is no `--distributed` flag** — distributed debugging is done via the interactive `step-to-distributed`/`distributed` commands and the `chorais distributed` visualizer.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| `--distributed` flag not found | There is no such flag on `chorais debug`; use `--cmd "step-to-distributed"` or the interactive `distributed` command |
| No distributed events | The program may not have distributed transitions; check the timeline |
| Trace shows no data | Ensure you passed a valid envelope via `--envelope-file` or inline JSON |
| Replay misaligned | Use `--replay-trace` to load the correct replay trace for alignment |
| Wrong trace view | Choose the right subcommand: `timeline`, `stream`, `inspect`, or `filter` |

## Performance Considerations

- Interactive debugging is best for exploration; use `--cmd` for repeatable, scripted checks.
- Trace views are deterministic and cheap; run them in CI to catch regressions.
- `chorais distributed` analyzes the whole envelope — keep envelopes small or filter early.
- Filtering (`--domain`, `--kind`, `--severity`) reduces output and speeds analysis.

## Advanced Topics

- [Debugging Guide](debugging.md) — the deterministic debugger in depth
- [Trace Analysis Guide](trace-analysis.md) — understanding execution traces
- [Distributed Execution Guide](distributed-execution.md) — running on clusters

## See Also

- Related CLI commands: `chorais debug`, `chorais trace timeline/stream/inspect/filter`, `chorais distributed`
- Related guides: [Debugging](debugging.md), [Trace Analysis](trace-analysis.md), [Distributed Execution](distributed-execution.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Debug Commands](../cli/chorais/debug.md), [Trace Commands](../cli/chorais/trace.md), [Distributed Commands](../cli/chorais/distributed.md)
