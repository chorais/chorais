# Contributing

## Canon Status Refresh (X.4.11.3)

The session log contains an auto-generated branch verification block and a
canon confidence line. Refresh these before committing changes that affect test
health.

Run:

```bash
make canon-status
```

This will:
- Run full test discovery and canon health subsets.
- Regenerate the Current Branch Verification block in the session log.
- Refresh the Canon Confidence line.

To verify the log is current without modifying files:

```bash
make canon-check
```

If verification fails, run `make canon-status` and commit the updated session
log.

## Unified Execution Path

The Chord CLI routes both execution commands through the same staged pipeline:

1. `load`
2. `scena_adapter`
3. `ir_adapter`
4. `effective_ir_adapter`
5. `runtime_adapter`

Command behavior:

- `chord run <path>`: minimal canonical runtime JSON output.
- `chord test <path>`: full staged reporting, replay validation, and
	golden-file comparison.

Both commands support `--no-color`.
