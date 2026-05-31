# Provider Binding v1

Provider Binding v1 is implemented by `DefaultProviderBindingV1` in `chorais.runtime.provider_binding_v1`.

## Purpose

Provider Binding v1 maps a tool capability to a concrete provider target and returns a deterministic binding envelope.

## Key types

- `ProviderRegistryRecordV1`
  - `provider_id`
  - `provider_name`
  - `provider_version`
  - `capabilities`
  - `enabled`
  - `provider_parameters`
- `ProviderBindingEnvelopeV1`
  - `provider_name`
  - `provider_version`
  - `capability`
  - optional `provider_parameters`
- `ProviderBindingResultV1`
  - `provider_id`
  - `envelope`
- `ProviderBindingErrorV1`
  - `error_code`
  - `error_message`
  - `error_type`
  - `metadata`

## Capability matching rules

The runtime maps provider-backed tool IDs to capabilities with `capability_for_tool_id(...)`.

Examples:

- `llm_generate -> llm.generate`
- `hybrid_search -> hybrid.search`
- `vector_store_query -> vector_store.query`
- `calendar_create_event -> calendar.create_event`

## Selection rules

### Explicit provider hint

If `provider_hint` is supplied:

- it must exist in the provider set
- the provider must be enabled
- the provider must declare the requested capability

### Automatic selection

If `provider_hint` is omitted:

- disabled providers are removed first
- providers without the requested capability are removed next
- the remaining candidates are sorted by:
  - `provider_name`
  - `provider_version`
  - `provider_id`
- the first candidate is selected

## Deterministic binding envelope

```json
{
  "capability": "llm.generate",
  "provider_name": "Provider Default",
  "provider_version": "1.0.0"
}
```

If `provider_parameters` are provided, they are canonicalized and emitted under `provider_parameters`.

## Governed error codes

| Code | Meaning | `error_type` |
| --- | --- | --- |
| `runtime.binding.schema_error` | malformed binding request | `schema_error` |
| `runtime.binding.provider_not_found` | hinted provider missing, or no enabled providers | `binding_error` |
| `runtime.binding.capability_mismatch` | provider does not advertise requested capability | `binding_error` |
| `runtime.binding.provider_disabled` | provider exists but is disabled | `binding_error` |

## Golden example

```python
binding = DefaultProviderBindingV1()
providers = (
    ProviderRegistryRecordV1(
        provider_id="provider.default",
        provider_name="Provider Default",
        provider_version="1.0.0",
        capabilities=("llm.generate",),
        enabled=True,
    ),
)
result = binding.bind_provider(capability="llm.generate", providers=providers)
assert result.provider_id == "provider.default"
assert result.envelope.to_canonical_dict()["capability"] == "llm.generate"
```

## Dark examples

Hint not found:

```python
with self.assertRaises(ProviderBindingErrorV1) as raised:
    binding.bind_provider(capability="embed", provider_hint="missing", providers=providers)
assert raised.exception.error_code == "runtime.binding.provider_not_found"
```

Disabled provider:

```python
with self.assertRaises(ProviderBindingErrorV1) as raised:
    binding.bind_provider(capability="embed", provider_hint="provider.disabled", providers=providers)
assert raised.exception.error_code == "runtime.binding.provider_disabled"
```

Capability mismatch:

```python
with self.assertRaises(ProviderBindingErrorV1) as raised:
    binding.bind_provider(capability="rerank", provider_hint="provider.embedding-only", providers=providers)
assert raised.exception.error_code == "runtime.binding.capability_mismatch"
```