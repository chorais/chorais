# Provider Binding v1

Implementation: `chorais.runtime.provider_binding_v1.DefaultProviderBindingV1`.

## Purpose
Resolve a requested capability to a concrete provider deterministically.

## Canonical tool ID -> capability mapping
Examples from `_TOOL_CAPABILITY_IDS`:
- `llm_generate` -> `llm.generate`
- `llm_chat` -> `llm.chat`
- `hybrid_search` -> `hybrid.search`
- `vector_store_query` -> `vector_store.query`
- `http_fetch` -> `http.fetch`
- `audio_transcribe` -> `audio.transcribe`

## Provider IDs
Provider IDs are string identifiers. Dotted IDs are valid (for example `provider.default`, `mcp.default`).

`is_mcp_provider_id(provider_id)` uses `mcp.` prefix semantics.

## Binding algorithm
If `provider_hint` is present:
1. provider must exist
2. provider must be enabled
3. provider must advertise requested capability

If `provider_hint` is absent:
1. filter enabled providers
2. filter by capability membership
3. sort by (`provider_name`, `provider_version`, `provider_id`)
4. choose first candidate

## Error codes
- `runtime.binding.schema_error`
- `runtime.binding.provider_not_found`
- `runtime.binding.provider_disabled`
- `runtime.binding.capability_mismatch`
