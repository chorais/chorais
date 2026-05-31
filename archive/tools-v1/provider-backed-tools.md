# Provider-Backed Tools

Provider-backed tools execute through `ProviderBackedWorkspaceAdapter`, `DefaultProviderAdapter`, and `DefaultToolInvoker`.

## Capability identifiers

| Tool | Capability |
| --- | --- |
| `llm_generate` | `llm.generate` |
| `llm_chat` | `llm.chat` |
| `embed` | `embed` |
| `retrieve` | `retrieve` |
| `hybrid_search` | `hybrid.search` |
| `rerank` | `rerank` |
| `chunk` | `chunk` |
| `vector_store_query` | `vector_store.query` |
| `vector_store_upsert` | `vector_store.upsert` |
| `http_fetch` | `http.fetch` |
| `image_generate` | `image.generate` |
| `audio_transcribe` | `audio.transcribe` |
| `calendar_create_event` | `calendar.create_event` |
| `slack_post_message` | `slack.post_message` |
| `github_issue_create` | `github.issue_create` |

## Schema summary

| Tool | Required | Optional |
| --- | --- | --- |
| `llm_generate` | `prompt` | `model`, `temperature`, `max_tokens` |
| `llm_chat` | `messages` | `model`, `temperature` |
| `embed` | `texts` | `dimension` |
| `retrieve` | `query`, `documents` | `top_k` |
| `hybrid_search` | `query`, `lexical_results`, `vector_results` | `lexical_weight`, `vector_weight`, `top_k` |
| `rerank` | `query`, `documents` | `top_k` |
| `chunk` | `text`, `max_chars` | `overlap_chars` |
| `vector_store_query` | `query_vector`, `items` | `top_k` |
| `vector_store_upsert` | `collection`, `items` | none |
| `http_fetch` | `url` | `method`, `headers`, `status_code`, `response_body` |
| `image_generate` | `prompt` | `size`, `format` |
| `audio_transcribe` | `segments` | `language` |
| `calendar_create_event` | `title`, `start_time`, `end_time` | `timezone` |
| `slack_post_message` | `channel`, `text` | none |
| `github_issue_create` | `repo`, `title` | `body`, `labels` |

## Built-in provider fixtures

`ProviderBackedWorkspaceAdapter` exposes three deterministic providers out of the box.

- `provider.default`
  - enabled
  - advertises every provider-backed capability
- `provider.disabled`
  - disabled
  - advertises every provider-backed capability
- `provider.embedding-only`
  - enabled
  - advertises only `embed`

## Success envelope additions

Provider-backed success envelopes extend the common tool success shape with:

- `provider_binding`
- `tool_invocation`
- provider-populated `replay_metadata.provider_name`
- provider-populated `replay_metadata.provider_version`

## Success example

`llm_generate` success:

```json
{
  "provider_binding": {
    "capability": "llm.generate",
    "provider_name": "Provider Default",
    "provider_version": "1.0.0"
  },
  "tool_invocation": {
    "backend_route": "provider.default:llm_generate:tool",
    "capability": "llm.generate",
    "provider_id": "provider.default",
    "tool_id": "llm_generate"
  },
  "output_payload": {
    "text": "generated: hello world"
  },
  "replay_metadata": {
    "provider_name": "Provider Default",
    "provider_version": "1.0.0",
    "tool_error": null,
    "tool_input": {
      "prompt": "hello world"
    },
    "tool_name": "llm_generate",
    "tool_output": {
      "text": "generated: hello world"
    }
  }
}
```

## Dark examples

Provider not found through binding:

```json
{
  "code": "runtime.binding.provider_not_found",
  "error_type": "binding_error",
  "origin": "provider_binding_v1"
}
```

Capability mismatch through binding:

```json
{
  "code": "runtime.binding.capability_mismatch",
  "error_type": "binding_error",
  "origin": "provider_binding_v1"
}
```

Disabled provider through binding:

```json
{
  "code": "runtime.binding.provider_disabled",
  "error_type": "binding_error",
  "origin": "provider_binding_v1"
}
```

HTTP dark path:

```json
{
  "code": "runtime.tool.http_error",
  "origin": "workspace_adapter",
  "message": "HTTP request returned a non-success status"
}
```

## Deterministic ordering rules

- `retrieve` sorts by score descending and then document ID ascending.
- `hybrid_search` merges lexical and vector scores deterministically.
- `rerank` sorts by score descending and then document ID ascending.
- `vector_store_query` sorts by similarity deterministically.
- `chunk` emits chunks in `index` ascending order.
- `vector_store_upsert` returns sorted `upserted_ids`.
- `http_fetch` canonicalizes header key ordering.

## Golden and dark snippets

Golden `retrieve`:

```python
request = ToolInvocationRequest(
    tool_id="retrieve",
    provider_id="provider.default",
    arguments={
        "query": "alpha beta",
        "documents": [
            {"id": "b", "text": "beta"},
            {"id": "a", "text": "alpha beta"},
        ],
    },
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert result.success
assert result.output["output_payload"]["results"][0]["id"] == "a"
```

Dark binding example:

```python
request = ToolInvocationRequest(
    tool_id="llm_generate",
    provider_id="provider.embedding-only",
    arguments={"prompt": "x"},
    stage_id="stage-1",
    invocation_index=0,
    call_kind="tool",
    persona_id=context.persona_id,
    policies={"stage": {}, "tool": {"allowed": True}},
)
result = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
assert not result.success
assert result.error["code"] == "runtime.binding.capability_mismatch"
```