# Replay Inspection Example (X.14.2D)

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Validated by:
- `tests/examples/test_replay_inspection_x142.py`
- helper pipeline: `tests/examples/_x142_harness.py`

## What to inspect
For each invocation record:
- `execution_status`
- `output_metadata`
- `replay_metadata`
- `replay_sealing_contract`

Required replay fields:
- `tool_input`
- `tool_output`
- `tool_error`

## Strict replay mode
`DefaultToolInvoker(enforce_tool_replay_metadata=True)` enforces:
- replay metadata presence after normalization
- replay metadata object shape
- required replay fields

Failure outcomes:
- `runtime.tool.replay_metadata_missing`
- `runtime.tool.schema_error`

## Practical check pattern
1. Execute scena through frozen entrypoint stack.
2. Collect replay entries.
3. Verify replay metadata field presence.
4. Verify `replay_metadata == replay_sealing_contract` on success entries.
