# API Freeze Contract (X.14.1)

Source of truth:
- `chorais/runtime/api_freeze_manifest.json`
- `tests/unit/test_runtime_api_freeze_x141.py`

The freeze suite enforces:
1. API surface version is exactly `1.0.0-beta`.
2. Runtime export list exactly matches `frozen_symbols`.
3. Entrypoint export list exactly matches `entrypoint_symbols`.
4. Envelope field sets match frozen envelope field lists.
5. Runtime error namespace values are subset-compatible with `frozen_error_codes`.
6. Frozen metadata fields remain present on emitted envelopes.

Frozen modules:
- `chorais.runtime`
- `chorais.runtime.entrypoint`

Frozen envelope sets:
- `tool_invocation_request`
- `tool_success_envelope`
- `tool_error_envelope`
- `mcp_success_envelope`
- `mcp_error_envelope`

Frozen metadata field groups:
- `output_metadata`
- `replay_metadata`
- `canonical_error`

Compatibility guidance:
- Additive changes outside frozen lists are allowed only if tests remain green and no frozen shape drifts.
- Renaming/removing frozen symbols, fields, or error codes is a freeze violation.
