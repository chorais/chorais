# Provider-Backed Scena Example (X.14.2B)

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source file:
- `examples/chord/provider.chord`

Validated by:
- `tests/examples/test_provider_scena_x142.py`

## What it demonstrates
- provider-backed tool lane with capability namespaces
- provider binding v1 behavior
- dark-path transition on capability mismatch

## Key configuration
- `provider.default` with `llm.generate`
- `provider.embedding-only` with `embed`

## Stage flow
1. `Generate`: `llm_generate`
2. `Fetch`: `http_fetch`
3. `Embed`: `embed`
4. `CapabilityMismatch`: intentional mismatch (`llm_generate` on embedding-only provider)
5. `on_error` -> `Complete`

## Replay inspection
Each invocation emits:
- `output_metadata`
- `replay_metadata`
- `replay_sealing_contract`

Mismatch paths surface frozen binding/tool errors (dotted runtime namespace).
