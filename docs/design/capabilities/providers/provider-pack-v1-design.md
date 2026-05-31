# Provider Pack v1 - Design Specification (Frozen for Beta)
version: 1.0-beta

## 1. Provider API Contract (Frozen Beta Interface)

### Freeze Statement
This Provider API is frozen for Beta. No field removals, type changes, semantic changes, or error-code changes are allowed after freeze. Only additive, optional metadata fields are allowed post-freeze.

### Scope
- LLM invocation
- Embeddings invocation
- Provider metadata and capability disclosure
- Backend selection contract
- Typed provider errors with deterministic payload shape
- JSON-serializability guarantee for all request, response, provenance, diagnostics, and error payload fields

### Frozen Operations
- invoke_llm(request) -> ProviderLLMResponse or typed provider error
- invoke_embeddings(request) -> ProviderEmbeddingsResponse or typed provider error
- get_provider_metadata(provider_name, backend_kind) -> ProviderMetadata
- select_backend(provider_name, backend_kind) -> ProviderBackendHandle or typed provider unsupported-model error

### Frozen Enumerations
- backend_kind: llm, embeddings
- provider_name: openai, ollama, vllm, lmstudio
- provider_mode: cloud, local
- finish_reason: stop, length, content_filter, tool_call, unknown

### Provider LLM Request Schema
- version: string, required, fixed at 1.0 for Beta
- request_id: string, required
- timestamp: string RFC3339, required
- provider_name: string, required
- backend_kind: string, required, must be llm
- model: string, required
- messages: array of Message, required, non-empty
- temperature: number, optional, default 0.0
- max_tokens: integer, optional
- top_p: number, optional
- stream: boolean, optional, default false
- persona_context: object, required
- metadata: object, optional, JSON-serializable only

Message schema:
- role: system, user, assistant, tool
- content: string

persona_context schema:
- persona_id: string, required
- cluster_id: string or null
- assembly_id: string or null
- run_id: string or null
- workspace_id: string or null
- policy_tags: array of string, optional

### Provider LLM Response Schema
- version: string, required, fixed at 1.0
- request_id: string, required
- provider_name: string, required
- backend_kind: llm, required
- model: string, required
- output_text: string, required
- finish_reason: enum, required
- usage: object, required
- provenance: object, required
- snapshot_ref: object, required
- metadata: object, optional

usage schema:
- prompt_tokens: integer, required
- completion_tokens: integer, required
- total_tokens: integer, required, equals prompt_tokens plus completion_tokens

provenance schema:
- provider_name: string
- model_name: string
- retry_attempts: integer
- fallbacks_used: array of string
- fallback_chain: array of string
- latency_ms: integer
- attempt_index: integer
- error_recovered: boolean

snapshot_ref schema:
- snapshot_id: string, required, hub-issued only
- snapshot_kind: string, required
- timestamp: string RFC3339, required

### Provider Embeddings Request Schema
- version: string, required, fixed at 1.0 for Beta
- request_id: string, required
- timestamp: string RFC3339, required
- provider_name: string, required
- backend_kind: embeddings, required
- model: string, required
- input: string or array of string, required
- persona_context: object, required
- metadata: object, optional, JSON-serializable only

### Provider Embeddings Response Schema
- version: string, required, fixed at 1.0
- request_id: string, required
- provider_name: string, required
- backend_kind: embeddings, required
- model: string, required
- embeddings: array of EmbeddingItem, required, non-empty
- usage: object, required
- provenance: object, required
- snapshot_ref: object, required
- metadata: object, optional

EmbeddingItem schema:
- index: integer, required
- embedding: array of number, required
- dimension: integer, required

### Provider Metadata Schema
- provider_name: string
- backend_kind: llm or embeddings
- mode: cloud or local
- supports_streaming: boolean
- supports_batch_embeddings: boolean
- supports_json_mode: boolean
- max_context_tokens: integer or null
- default_model: string
- vendor: string
- api_contract_version: string fixed at 1.0

### Typed Provider Error Surfaces
- TypedProviderError
- TypedProviderConnectionError
- TypedProviderTimeoutError
- TypedProviderPayloadError
- TypedProviderUnsupportedModelError

All failures are emitted as typed, deterministic payloads aligned with X.12.1 semantics.

### JSON-Serializability Guarantees
- All requests and responses must pass canonical JSON serialization without custom encoders.
- Non-serializable values are rejected before backend execution with typed payload errors.
- Error payloads are also JSON-serializable and deterministic in key naming.

### Determinism Requirements
- No implicit fallback mutation based on message parsing.
- No substring-based error classification.
- Stable token accounting fields for identical fixture inputs.
- Stable output ordering for arrays and diagnostics.

## 2. Provider Node Design (LLM + Embeddings)

### Node Kinds
- provider-llm
- provider-embeddings
- provider (compatibility alias)

Compatibility alias mapping:
- provider maps to provider-llm when backend_kind is llm
- provider maps to provider-embeddings when backend_kind is embeddings

### Node Input Schema
- node_id: string, required
- kind: string, required
- provider_name: string, required
- backend_kind: llm or embeddings, required
- model: string, required
- prompt: string for llm path
- messages: array for llm path
- input: string or array for embeddings path
- retry_policy: object, optional
- fallback_policy: object, optional
- provider_selection_policy: object, optional
- persona_context_override: object, optional
- output_name: string, optional
- metadata: object, optional

### Node Output Schema for LLM
- status: success or failed
- output_text: string
- provider_name: string
- model_name: string
- usage: object
- provenance: object
- snapshot_ref: object
- diagnostics: array of object

### Node Output Schema for Embeddings
- status: success or failed
- embeddings: array of embedding items
- provider_name: string
- model_name: string
- usage: object
- provenance: object
- snapshot_ref: object
- diagnostics: array of object

### Provenance Events
- stage_execution_start with node_id, kind, snapshot_id
- provider_invocation_start with provider_name, backend_kind, model
- provider_invocation_end with retry and fallback metadata
- stage_execution_end with status and snapshot_id

### Snapshot References
- Pre-node and post-node references must be hub-issued.
- No local fallback snapshot generation is allowed.
- Missing or malformed snapshot authority is a typed snapshot error path.

### Typed Error Propagation Rules
- Backend and transport failures map to typed provider errors.
- Node failure payload includes error_code, error_type, message, details.
- Node diagnostics include provenance_ref with node_id.
- No substring heuristics are allowed for classification.

### Deterministic Execution Semantics
- Same node input with same fixture backend yields same response payload shape and ordering.
- Retry decisions use explicit typed error categories only.
- Fallback chain is deterministic and ordered.
- Diagnostics and provenance keys remain stable.

### Persona-Scoped Behavior
- persona_context is always forwarded to provider request metadata.
- persona_id is required in node context.
- Future persona-specific selection may override defaults only through explicit selection policy.
- Persona context does not bypass governance, lifecycle, evaluator, or DAG invariants.

### Stress and Cascade Expectations (X.12.3 Alignment)
- Provider node failures are isolated by node boundary and produce deterministic cascade diagnostics.
- Mixed failures under large scena loads preserve stable failure ordering and error typing.
- Fallback exhaustion emits deterministic terminal typed error payloads.

## 3. Deterministic Provider Fixture Spec

### Fixture Policy
- Zero external network calls.
- Zero randomness.
- Deterministic request-to-response mapping by explicit fixture key.
- Deterministic token usage metadata.
- Forced failure variants per backend.

### Fixture Envelope Schema
- fixture_id: string
- provider_name: string
- backend_kind: llm or embeddings
- request_fingerprint: string
- response_payload: object
- usage: object
- failure_mode: none or named failure
- latency_ms: integer deterministic constant

### Deterministic Mappings

OpenAI LLM fixture:
- input key: provider_name openai, backend_kind llm, model gpt-4o-mini, prompt hello
- output_text: openai:hello
- usage: prompt_tokens 3, completion_tokens 5, total_tokens 8
- finish_reason: stop

OpenAI Embeddings fixture:
- input key: provider_name openai, backend_kind embeddings, model text-embedding-3-small, input hello
- embedding index 0: [5.0, 0.25, 0.5]
- usage: prompt_tokens 2, completion_tokens 0, total_tokens 2

Ollama LLM fixture:
- input key: provider_name ollama, backend_kind llm, model llama3.2, prompt hello
- output_text: ollama:hello
- usage: prompt_tokens 2, completion_tokens 4, total_tokens 6

Ollama Embeddings fixture:
- input key: provider_name ollama, backend_kind embeddings, model nomic-embed-text, input hello
- embedding index 0: [5.0, 0.75, 0.125]
- usage: prompt_tokens 2, completion_tokens 0, total_tokens 2

vLLM LLM fixture:
- input key: provider_name vllm, backend_kind llm, model meta-llama/Llama-3.1-8B-Instruct, prompt hello
- output_text: vllm:hello
- usage: prompt_tokens 4, completion_tokens 4, total_tokens 8

LM Studio LLM fixture:
- input key: provider_name lmstudio, backend_kind llm, model lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF, prompt hello
- output_text: lmstudio:hello
- usage: prompt_tokens 3, completion_tokens 6, total_tokens 9

### Forced Failure Modes
network_error:
- returns TypedProviderConnectionError
- error_code: runtime.provider.connection_failed

timeout_error:
- returns TypedProviderTimeoutError
- error_code: runtime.provider.timeout

malformed_payload:
- returns TypedProviderPayloadError
- error_code: runtime.provider.payload_invalid

unsupported_model:
- returns TypedProviderUnsupportedModelError
- error_code: runtime.provider.unsupported_model

### Fixture Validation Rules
- Response includes required fields by backend_kind.
- usage is present and integer-typed.
- Embedding dimensions are stable for same fixture input.
- Failures include deterministic typed error payload schemas.
- Snapshot references in fixture-backed integration outputs remain hub-issued.

## 4. Typed Provider Error Model

### Typed Provider Errors
- TypedProviderError
  - error_code: runtime.provider.failed
  - error_type: TypedProviderError
  - use: generic provider invocation failure fallback

- TypedProviderConnectionError
  - error_code: runtime.provider.connection_failed
  - error_type: TypedProviderConnectionError
  - use: transport connection failures

- TypedProviderTimeoutError
  - error_code: runtime.provider.timeout
  - error_type: TypedProviderTimeoutError
  - use: backend timeout and deadline exceeded

- TypedProviderPayloadError
  - error_code: runtime.provider.payload_invalid
  - error_type: TypedProviderPayloadError
  - use: malformed request or malformed response payload

- TypedProviderUnsupportedModelError
  - error_code: runtime.provider.unsupported_model
  - error_type: TypedProviderUnsupportedModelError
  - use: selected model not available for provider and backend kind

### Backend Failure to Typed Error Mapping Rules
- OpenAI model-not-found maps to TypedProviderUnsupportedModelError.
- OpenAI timeout maps to TypedProviderTimeoutError.
- OpenAI schema parse failure maps to TypedProviderPayloadError.
- Ollama connection refused maps to TypedProviderConnectionError.
- Ollama response parse failure maps to TypedProviderPayloadError.
- vLLM timeout maps to TypedProviderTimeoutError.
- LM Studio endpoint unavailable maps to TypedProviderConnectionError.
- Any unmapped backend exception maps to TypedProviderError.

### JSON-Serializable Error Payload Schema
- error_code: string, required
- error_type: string, required
- message: string, required
- details: object, optional
- context_snapshot: object, optional
- snapshot_ref: object, optional
- provenance_ref: object, optional

details recommended fields:
- provider_name
- backend_kind
- model
- request_id
- attempt_index
- retry_attempts
- fallback_chain
- source_error_type

### Snapshot Authority Integration
- snapshot_ref is included only when sourced from hub-authoritative snapshot APIs.
- Error pathways cannot synthesize fallback snapshots.
- Missing snapshot authority surfaces typed snapshot errors, not forged provider snapshot references.

### Stress and Cascade Alignment (X.12.3)
- Under mixed-failure conditions, each failed provider node emits one terminal typed error payload.
- Retry and fallback intermediate diagnostics remain typed and JSON-serializable.
- Cross-node failure propagation preserves deterministic ordering and stable keys.

## 5. Provider Registry + Backend Selection Model

### Registry Purpose
Provide deterministic registration, lookup, capability disclosure, and backend-kind constrained selection for provider invocation.

### Registration Model
- register_llm_backend(name, backend, capabilities)
- register_embeddings_backend(name, backend, capabilities)
- register(name, backend, capabilities) as compatibility path requiring explicit backend_kind in capabilities metadata

### Capability Contract
- provider_name
- backend_kind
- mode
- supports_streaming
- supports_batch
- default_model
- vendor
- metadata object JSON-serializable

### Backend-Kind Rules
- llm operations resolve only llm backends.
- embeddings operations resolve only embeddings backends.
- kind mismatch yields typed selection failure and never silent coercion.

### Backend-Name Rules
Canonical Provider Pack v1 names:
- openai
- ollama
- vllm
- lmstudio

Canonical backend identifiers:
- openai.llm
- openai.embeddings
- ollama.llm
- ollama.embeddings
- vllm.llm
- lmstudio.llm

Registry listing is stable sorted for deterministic selection and deterministic tests.

### Deterministic Selection Model
- If provider_name is explicit, select exact backend_name first.
- If provider_name is omitted, choose deterministic defaults by backend_kind.
  - llm default: openai.llm
  - embeddings default: openai.embeddings
- If default is unavailable, use static fallback chains.
  - llm: openai.llm -> ollama.llm -> vllm.llm -> lmstudio.llm
  - embeddings: openai.embeddings -> ollama.embeddings
- Selection outcome always includes selected provider_name and backend_kind in provenance.

### Invocation Model
- Node resolves backend via registry select_backend.
- Runtime invokes backend adapter.
- Response is normalized into frozen response schema.
- Typed errors are surfaced without schema drift.
- Provenance and snapshot_ref are attached deterministically.

### Optional Future Extensions (Non-Beta)
Persona-scoped provider selection:
- Policy map may define preferred llm and embeddings backends.
- Selection remains deterministic and policy-explicit.
- Policy cannot override backend_kind constraints.

Cluster-scoped provider selection:
- Cluster policy map may define routing preferences or cost tiers.
- Deterministic precedence: explicit node setting, then persona policy, then cluster policy, then global default.

## 6. Alignment with Beta Readiness Plan

This design aligns with the Beta plan and tranche map as follows:
- X.12.1 typed semantics: all provider failures use typed errors with stable error_code and error_type.
- X.12.2 snapshot authority: all snapshot references are hub-issued only, with no fallback snapshot generation.
- X.12.3 stress and cascade expectations: deterministic mixed-failure propagation with stable diagnostics and ordering.
- X.13.1 capability boundaries: Provider Pack v1 introduces real llm and embeddings capability surfaces while preserving runtime invariants.
- Determinism principle: fixtures and selection order are fixed and reproducible.
- Observability principle: response usage, provenance, snapshot_ref, and diagnostics are explicit and JSON-serializable.

## 7. Governance Notes

- API contract is frozen for Beta.
- No governance evaluator logic changes are required by this specification.
- No scena lifecycle logic changes are required by this specification.
- No hub evaluator logic changes are required by this specification.
- No DAG mechanic changes are required by this specification.
- This artefact is documentation-only and additive.
- Post-Beta extensions are additive-only and must preserve deterministic semantics and typed error contracts.
