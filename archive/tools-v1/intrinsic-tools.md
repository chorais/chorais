# Intrinsic Tools

Intrinsic tools are local runtime tools executed through `IntrinsicWorkspaceAdapter` and `IntrinsicToolExecutor`.

## Tool list

| Tool | Required fields | Optional fields | Deterministic rule |
| --- | --- | --- | --- |
| `file_search` | `root_path`, `pattern` | `recursive`, `pattern_kind` | returns sorted relative matches |
| `file_read` | `path` | `mode`, `encoding` | success envelope is canonicalized |
| `file_write` | `path`, `mode`, `overwrite` | `encoding`, `content`, `content_base64` | metadata is canonicalized |
| `json_validate` | `json_text` | none | parsed JSON is canonicalized |
| `csv_parse` | `csv_text` | `delimiter`, `has_header`, `strict_row_length` | row ordering follows input order |
| `pdf_extract` | `path` | none | extracted text is wrapped in stable envelope |
| `docx_extract` | `path` | none | paragraph order is preserved |
| `environment_query` | `keys` | `whitelist` | result keys are sorted |
| `process_info` | none | `fields` | field map is canonicalized |
| `sleep` | `milliseconds` | none | reported duration is the requested integer |
| `retry` | `max_attempts`, `success_on_attempt` | `operation_name` | attempt sequence is deterministic |
| `rate_limit` | `key`, `threshold`, `window_ms` | `now_ms` | metadata is deterministic for equivalent inputs |

## Workspace execution shape

Intrinsic workspace execution returns a success envelope with these top-level fields:

- `execution_status`
- `tool_name`
- `output_payload`
- `output_metadata`
- `replay_metadata`
- `replay_sealing_contract`

On error, the invoker returns a canonical `ToolInvocationResult` with `status="error"` and a governed error object.

## Success example

`file_search` success through `DefaultToolInvoker`:

```json
{
  "output_payload": {
    "matches": [
      "a.md",
      "b.md"
    ]
  },
  "output_metadata": {
    "execution_status": "success",
    "input_schema_version": "1.0",
    "invocation_id": "3dd47fa2-...",
    "invocation_timestamp": "1970-01-01T00:00:00Z",
    "output_schema_version": "1.0",
    "replay_metadata_version": "1.0",
    "tool_name": "file_search",
    "tool_version": "1.0"
  },
  "replay_metadata": {
    "provider_name": null,
    "provider_version": null,
    "tool_error": null,
    "tool_input": {
      "pattern": "*.md",
      "pattern_kind": "glob",
      "recursive": true,
      "root_path": "/tmp/example"
    },
    "tool_name": "file_search",
    "tool_output": {
      "matches": [
        "a.md",
        "b.md"
      ]
    }
  }
}
```

## Dark examples

Missing directory:

```json
{
  "code": "runtime.tool.file_not_found",
  "error_type": "execution_error",
  "message": "Directory not found: /tmp/example/missing",
  "origin": "workspace_adapter"
}
```

Malformed JSON:

```json
{
  "code": "runtime.tool.invalid_json",
  "origin": "workspace_adapter",
  "message": "Invalid JSON input"
}
```

Write conflict:

```json
{
  "code": "runtime.tool.write_conflict",
  "origin": "workspace_adapter",
  "message": "Refusing to overwrite existing file"
}
```

## Deterministic ordering rules

- `file_search` sorts returned relative paths ascending.
- `environment_query` sorts result keys.
- `docx_extract` preserves source paragraph order.
- `rate_limit` produces canonicalized metadata for equivalent requests.

## Golden and dark path snippets

Golden `json_validate`:

```python
request = ToolInvocationRequest(
    tool_id="json_validate",
    provider_id="intrinsic.local",
    arguments={"json_text": '{"a": 1}'},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert result.success
assert result.output["output_payload"]["parsed_json"]["a"] == 1
```

Dark `retry`:

```python
request = ToolInvocationRequest(
    tool_id="retry",
    provider_id="intrinsic.local",
    arguments={"max_attempts": -1, "success_on_attempt": 1},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert not result.success
assert result.error["code"] == "runtime.tool.invalid_arguments"
```

## Notes

- Intrinsic providers use IDs beginning with `intrinsic`.
- Intrinsic replay records always set `provider_name` and `provider_version` to `null`.
- Intrinsic workspace errors originate from `workspace_adapter`; the invoker decorates them with canonical `error_type` metadata.