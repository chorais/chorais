# Envelope Shapes

This document shows the concrete shapes returned by Tools Pack v1.

All examples are representative of the current implementation after canonicalization.

## Intrinsic success envelope

```json
{
  "execution_status": "success",
  "output_metadata": {
    "execution_status": "success",
    "input_schema_version": "1.0",
    "invocation_id": "3dd47fa2-86f7-5c2d-8d6a-bf47d7e2bfe6",
    "invocation_timestamp": "1970-01-01T00:00:00Z",
    "output_schema_version": "1.0",
    "replay_metadata_version": "1.0",
    "tool_name": "json_validate",
    "tool_version": "1.0"
  },
  "output_payload": {
    "parsed_json": {
      "ok": true
    }
  },
  "replay_metadata": {
    "provider_name": null,
    "provider_version": null,
    "tool_error": null,
    "tool_input": {
      "json_text": "{\"ok\": true}"
    },
    "tool_name": "json_validate",
    "tool_output": {
      "parsed_json": {
        "ok": true
      }
    }
  },
  "replay_sealing_contract": {
    "provider_name": null,
    "provider_version": null,
    "tool_error": null,
    "tool_input": {
      "json_text": "{\"ok\": true}"
    },
    "tool_name": "json_validate",
    "tool_output": {
      "parsed_json": {
        "ok": true
      }
    }
  },
  "tool_name": "json_validate"
}
```

## Provider-backed success envelope

```json
{
  "execution_status": "success",
  "output_metadata": {
    "execution_status": "success",
    "invocation_id": "51f9fd5d-586d-5ab1-b7e2-4cd9bf4bd2af",
    "invocation_timestamp": "1970-01-01T00:00:00Z",
    "tool_name": "llm_generate",
    "tool_version": "1.0"
  },
  "output_payload": {
    "text": "generated: hello"
  },
  "provider_binding": {
    "capability": "llm.generate",
    "provider_name": "Provider Default",
    "provider_version": "1.0.0"
  },
  "replay_metadata": {
    "provider_name": "Provider Default",
    "provider_version": "1.0.0",
    "tool_error": null,
    "tool_input": {
      "prompt": "hello"
    },
    "tool_name": "llm_generate",
    "tool_output": {
      "text": "generated: hello"
    }
  },
  "tool_invocation": {
    "backend_route": "provider.default:llm_generate:tool",
    "provider_id": "provider.default",
    "tool_id": "llm_generate"
  },
  "tool_name": "llm_generate"
}
```

## Binding envelope

```json
{
  "capability": "http.fetch",
  "provider_name": "Provider Default",
  "provider_parameters": {
    "region": "global"
  },
  "provider_version": "1.0.0"
}
```

## Invocation envelope

Input to `invoke_envelope(...)`:

```json
{
  "provider_id": "provider.default",
  "stage_id": "stage-1",
  "tool_input": {
    "prompt": "hello"
  },
  "tool_name": "llm_generate"
}
```

## Error envelope

Errors are returned in `ToolInvocationResult.error`.

```json
{
  "code": "runtime.binding.capability_mismatch",
  "error_code": "runtime.binding.capability_mismatch",
  "error_message": "Provider provider.embedding-only does not support capability llm.generate",
  "error_type": "binding_error",
  "message": "Provider provider.embedding-only does not support capability llm.generate",
  "metadata": {
    "capability": "llm.generate",
    "error_code": "runtime.binding.capability_mismatch",
    "error_message": "Provider provider.embedding-only does not support capability llm.generate",
    "error_type": "binding_error",
    "provider_id": "provider.embedding-only"
  },
  "origin": "provider_binding_v1",
  "severity": "error"
}
```

## Replay envelope

```json
{
  "provider_name": "Provider Default",
  "provider_version": "1.0.0",
  "tool_error": null,
  "tool_input": {
    "prompt": "hello"
  },
  "tool_name": "llm_generate",
  "tool_output": {
    "text": "generated: hello"
  }
}
```

## Notes

- Python-level assertions in the tests sometimes compare tuples because the runtime freezes structures internally.
- Canonical JSON output renders those collections as standard JSON arrays.