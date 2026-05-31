# Provider-Backed Tools — Tools Pack v1
version: 1.0-beta
status: Design Only
tranche: X.13.5

## 1. Purpose
Provider-backed tools are tool surfaces in Tools Pack v1 whose execution requires delegated capability from a declared provider.

They exist as a separate class from intrinsic tools to preserve a strict boundary:
- Intrinsic tools provide local-only nondeterministic capability.
- Provider-backed tools provide external capability through explicit provider binding.

Provider-backed tools form the external capability layer for model inference, retrieval, integration, and external system interaction under governed invocation semantics.

## 2. Scope
The following provider-backed tools are in scope for Tools Pack v1.

### 2.1 LLM Tools
- llm_generate
- llm_chat

### 2.2 Embedding Tools
- embed

### 2.3 Retrieval / RAG Tools
- retrieve
- hybrid_search
- rerank
- chunk

### 2.4 Vector Store Tools
- vector_store_query
- vector_store_upsert

### 2.5 Application Integration Tools
- calendar_create_event
- slack_post_message
- github_issue_create

### 2.6 HTTP / Network Tools
- http_fetch

### 2.7 Media Tools (Image/Audio/Video)
- image_generate
- audio_transcribe

Media scope note for v1:
- Image and audio tools are in-scope in this tranche.
- A standalone video tool contract is deferred and not canonically defined in v1.

RAG boundary clarification:
- Retrieval / RAG tools are a provider-backed subset within Tools Pack v1.
- RAG is not a separate capability pack in X.13.5.

## 3. Execution Model
Canonical provider-backed execution flow:

scena -> tool_invoker -> tool -> provider -> external system

Execution model rules:
- Provider-backed tools must bind to a declared provider before execution.
- Provider-backed tools do not execute as providerless local actions.
- Provider resolution is governed through chord configuration.
- Providers are hot-swappable by configuration without scena-level semantic rewrites.
- Invocation envelopes remain governed by the shared tool execution contract.

## 4. Provider Binding Contract (High-Level)
Provider-backed tools use a capability-first binding model.

Binding contract principles:
- A tool declares a required capability class, for example generate, embed, search, rerank, or transcribe.
- A provider declares the capability classes it supports.
- Binding is resolved through chord file configuration.
- Binding results are deterministic for a fixed chord configuration and invocation context.
- Bound provider identity is recorded in replay metadata.

Binding integrity requirements:
- Capability mismatch is a binding failure condition.
- Implicit fallback to undeclared providers is prohibited.
- Binding metadata envelope fields are fixed and governance-auditable.

## 5. Determinism and Replay Semantics
Provider-backed tools are nondeterministic by nature due to remote execution variance and external system dependencies.

Replay sealing records must include:
- tool_name
- provider_name
- provider_version
- tool_input
- tool_output (opaque)
- tool_error (if any)

Replay and identity boundaries:
- Provider-backed tools do not participate in protected_core identity hashing.
- Replay requirements are envelope-deterministic, not response-value deterministic.
- Provider identity fields must remain stable in shape and naming across equivalent invocations.

## 6. Metadata Schema Requirements
Provider-backed tools must expose deterministic metadata envelopes with explicit provider and capability declarations.

### 6.1 Required Fields
- tool_name
- provider
- capability
- input_schema

### 6.2 Optional Fields
- provider_parameters
- model_identifiers
- routing_hints

### 6.3 Deterministic Serialization Rules
- Metadata must be JSON-serializable.
- Field names are fixed and case-sensitive.
- Object/map keys must be serialized in deterministic lexical order.
- List ordering must preserve declared semantic order.
- Optional fields, when absent, must be omitted consistently.
- Provider binding metadata and tool metadata must serialize as stable envelopes for replay sealing.

## 7. Tool Categories (Detailed)

### 7.1 LLM Tools
Purpose:
- Provide generated or conversational language outputs through model providers.

Example tools:
- llm_generate
- llm_chat

Expected behavior:
- Consume structured prompt/chat input envelopes.
- Emit opaque generation results with governed status metadata.

Provider requirements:
- Support generate or chat capability class.
- Declare provider and model identity metadata surfaces.

Failure modes:
- Capability unsupported by bound provider
- Provider refusal or safety block
- Upstream timeout or unavailable provider endpoint

Governance constraints:
- No bypass of scena governance policy.
- No implicit capability escalation outside declared contract.

### 7.2 Embedding Tools
Purpose:
- Produce vector embeddings for governed downstream retrieval and ranking workflows.

Example tools:
- embed

Expected behavior:
- Accept text/document inputs and return embedding outputs in opaque payload envelopes.

Provider requirements:
- Support embed capability class.
- Declare embedding surface metadata and version identity.

Failure modes:
- Invalid input shape
- Provider model unavailable
- Embedding dimension or schema mismatch

Governance constraints:
- No undeclared model substitution.
- No bypass of replay metadata capture.

### 7.3 Retrieval / RAG Tools
Purpose:
- Perform governed retrieval, ranking, and chunk-oriented lookup workflows.

Example tools:
- retrieve
- hybrid_search
- rerank
- chunk

Expected behavior:
- Return ranked or segmented retrieval outputs in deterministic envelope structures.

Provider requirements:
- Support search, retrieve, rerank, or chunk capability classes as declared.
- Expose provider metadata sufficient for replay and audit surfaces.

Failure modes:
- Retrieval backend unavailable
- Query parsing failure
- Ranker capability mismatch

Governance constraints:
- No providerless retrieval for provider-backed category tools.
- No hidden routing outside bound provider declarations.

### 7.4 Vector Store Tools
Purpose:
- Query and upsert vector data via declared vector providers.

Example tools:
- vector_store_query
- vector_store_upsert

Expected behavior:
- Enforce structured request/response envelopes for vector operations.
- Preserve operation intent boundaries between query and mutation actions.

Provider requirements:
- Support vector query or vector upsert capability classes.
- Declare versioned provider metadata for storage interactions.

Failure modes:
- Namespace/index not found
- Incompatible vector schema
- Upsert rejection by provider policy

Governance constraints:
- No ungoverned cross-namespace operations.
- No silent fallback to alternate storage backends.

### 7.5 Application Integration Tools
Purpose:
- Drive governed actions against external application surfaces.

Example tools:
- calendar_create_event
- slack_post_message
- github_issue_create

Expected behavior:
- Execute integration actions only through declared provider bindings.
- Return opaque external response payloads with stable metadata envelopes.

Provider requirements:
- Support application-specific action capability classes.
- Declare integration identity and version metadata.

Failure modes:
- Authorization failure
- Resource validation error
- Remote API refusal or outage

Governance constraints:
- No direct unaudited external calls.
- No bypass of scena-level policy gates.

### 7.6 HTTP / Network Tools
Purpose:
- Provide governed external fetch and network interaction capability.

Example tools:
- http_fetch

Expected behavior:
- Execute declared network operations through bound provider pathways.
- Preserve request/response envelope determinism for replay metadata.

Provider requirements:
- Support network-fetch capability class.
- Declare endpoint and transport metadata surfaces as required by contract.

Failure modes:
- DNS/connectivity failure
- Response timeout
- Protocol or status rejection

Governance constraints:
- No unrestricted network egress outside policy.
- No hidden redirection to undeclared providers.

### 7.7 Media Tools
Purpose:
- Provide image/audio/video generation or transformation capability through media-capable providers.

Example tools:
- image_generate
- audio_transcribe

Scope clarification:
- Video capability semantics are defined at category level in v1.
- A dedicated video tool surface is deferred to a later tranche.

Expected behavior:
- Accept governed media input envelopes and return opaque media result payloads.

Provider requirements:
- Support media capability class such as image_generate or audio_transcribe.
- Declare model identity metadata required for replay and governance audit.

Failure modes:
- Unsupported media format
- Media payload size or policy rejection
- Provider processing failure

Governance constraints:
- No provider capability spoofing.
- No unaudited media transformation path outside bound provider.

## 8. Governance Boundaries
Provider-backed tools governance boundaries are normative for Tools Pack v1.

Provider-backed tools:
- are not protected_core
- must not impersonate pipes or chains
- must not bypass scena governance
- must not modify protected-core state
- must follow the tool execution contract
- must follow the provider binding contract
- must follow the tool metadata schema

Additional boundary rules:
- Provider-backed tools cannot redefine deterministic substrate semantics.
- Provider-backed tools cannot introduce alternate governance channels outside scena-mediated invocation.
- Provider identity must be explicit and auditable for each invocation.

## 9. Out of Scope for v1
The following are explicitly excluded from provider-backed tools in Tools Pack v1:
- provider federation
- provider failover
- provider auto-selection
- tool sandboxing
- tool permissioning
- tool-level caching
- tool-level batching
- tool-level parallelism

## 10. Integration Points
Provider-backed tools integrate with the following design surfaces:
- scena_executor
- tool_invoker
- provider registry
- replay sealing
- chord configuration

Integration constraints:
- Provider-backed invocations require explicit provider binding through chord configuration.
- Provider and tool metadata envelopes must remain replay-stable and governance-auditable.

## 11. Beta Value
Provider-backed tools enable real-world scenas by connecting governed scena intent to external capability systems.

They unlock:
- LLM-powered interactions
- retrieval and RAG workflows
- vector data operations
- external application integrations
- media and network capabilities

In Tools Pack v1, provider-backed tools are the primary external capability layer that extends deterministic orchestration into practical, real-world execution surfaces.
