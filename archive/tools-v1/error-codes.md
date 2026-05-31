# Error Codes

This reference lists the error codes emitted by the current Tools Pack v1 runtime.

## Important naming note

The current implementation does not use separate `runtime.schema.*`, `runtime.provider.*`, `runtime.execution.*`, or `runtime.replay.*` namespaces.

Instead, Tools Pack v1 uses:

- `runtime.tool.*`
- `runtime.binding.*`

and pairs those codes with a canonical `error_type`:

- `schema_error`
- `binding_error`
- `provider_error`
- `execution_error`

## `runtime.binding.*`

| Code | Meaning | Emitted by |
| --- | --- | --- |
| `runtime.binding.schema_error` | malformed binding input | `DefaultProviderBindingV1` |
| `runtime.binding.provider_not_found` | missing hinted provider, or no enabled providers for the capability | `DefaultProviderBindingV1` |
| `runtime.binding.capability_mismatch` | provider does not support requested capability | `DefaultProviderBindingV1` |
| `runtime.binding.provider_disabled` | provider exists but is disabled | `DefaultProviderBindingV1` |

## `runtime.tool.*` schema and validation errors

| Code | Meaning |
| --- | --- |
| `runtime.tool.schema_error` | invalid invocation envelope or malformed replay object in strict mode |
| `runtime.tool.invalid_arguments` | missing, invalid, or undeclared tool arguments |
| `runtime.tool.invalid_json` | invalid JSON input |
| `runtime.tool.invalid_csv` | invalid CSV input |
| `runtime.tool.invalid_pdf` | invalid PDF input |
| `runtime.tool.invalid_docx` | invalid DOCX input |

## `runtime.tool.*` local file and IO errors

| Code | Meaning |
| --- | --- |
| `runtime.tool.file_not_found` | referenced file or directory does not exist |
| `runtime.tool.decode_error` | text decoding failed |
| `runtime.tool.io_error` | local IO failure |
| `runtime.tool.write_conflict` | overwrite refused |

## `runtime.tool.*` provider and execution errors

| Code | Meaning | Typical `error_type` |
| --- | --- | --- |
| `runtime.tool.provider_not_found` | provider-backed executor could not find a provider entry | `provider_error` |
| `runtime.tool.provider_disabled` | executor found a disabled provider | `provider_error` |
| `runtime.tool.capability_mismatch` | executor provider capability mismatch | `provider_error` |
| `runtime.tool.unknown_provider` | provider lookup failed before binding | `provider_error` |
| `runtime.tool.unsupported_capability` | unsupported tool or unsupported route | `provider_error` or `execution_error` depending on origin |
| `runtime.tool.http_error` | HTTP example returned non-2xx status | `execution_error` |
| `runtime.tool.invocation_failed` | execution raised an exception | `execution_error` |
| `runtime.tool.malformed_provider_output` | provider-backed workspace result omitted `execution_status` | `provider_error` |

## `runtime.tool.*` replay errors

| Code | Meaning | Typical `error_type` |
| --- | --- | --- |
| `runtime.tool.replay_metadata_missing` | strict replay mode required replay metadata but it was absent | `execution_error` |
| `runtime.tool.schema_error` | strict replay mode detected malformed replay metadata | `schema_error` |

## Error type mapping used by `DefaultToolInvoker`

| Condition | `error_type` |
| --- | --- |
| any `runtime.binding.*` code | `binding_error` |
| provider lookup/output errors | `provider_error` |
| `runtime.tool.schema_error`, `runtime.tool.invalid_arguments` | `schema_error` |
| everything else | `execution_error` |

## Example canonical error

```json
{
  "severity": "error",
  "code": "runtime.tool.malformed_provider_output",
  "message": "Provider output missing execution_status",
  "origin": "provider_adapter",
  "error_code": "runtime.tool.malformed_provider_output",
  "error_message": "Provider output missing execution_status",
  "error_type": "provider_error",
  "metadata": {
    "error_code": "runtime.tool.malformed_provider_output",
    "error_message": "Provider output missing execution_status",
    "error_type": "provider_error",
    "provider_id": "provider.default",
    "tool_id": "llm_generate"
  }
}
```