# Intrinsic Tools — Tools Pack v1
version: 1.0-beta
status: Design Only
tranche: X.13.5

## 1. Purpose
Intrinsic tools are local-execution tools within Tools Pack v1 that provide nondeterministic capability surfaces without requiring a provider binding.

They exist as a separate class from provider-backed tools to enforce a clear design boundary:
- Intrinsic tools execute within the local runtime environment.
- Provider-backed tools execute through provider contracts and external capability adapters.

Intrinsic tools are nondeterministic but local in scope. Their nondeterminism is bounded by local state, local resources, and local execution context rather than remote provider variation.

## 2. Scope
The following intrinsic tools are in scope for Tools Pack v1.

### 2.1 File System Tools
- file_search
- file_read
- file_write

### 2.2 Data Extraction and Validation Tools
- csv_parse
- pdf_extract
- docx_extract
- json_validate

### 2.3 Environment and System Tools
- environment_query
- process_info

### 2.4 Orchestration Tools
- sleep
- retry
- rate_limit

Design scope boundary:
- Intrinsic tools are limited to local capability surfaces.
- Intrinsic tools do not include provider-backed capability delegation.

## 3. Execution Model
Canonical intrinsic execution flow:

scena -> tool_invoker -> intrinsic tool

Execution model rules:
- Intrinsic tools are selected and invoked through scena-governed tool invocation semantics.
- Intrinsic tools do not perform provider resolution and do not call provider bindings.
- Intrinsic tool execution is nondeterministic by nature but bounded by local environment conditions.
- Invocation envelopes remain governed by the common tool execution contract defined for Tools Pack v1.

## 4. Determinism and Replay Semantics
Intrinsic tools are nondeterministic capability surfaces. Replay does not require deterministic re-execution of tool side effects; it requires deterministic sealing of invocation metadata shape.

Replay sealing records for intrinsic tools must include:
- tool_name
- tool_input
- tool_output (opaque)
- tool_error (if any)

Replay and identity boundaries:
- Intrinsic tools do not participate in identity hashing.
- Intrinsic tools do not participate in protected_core identity surfaces.
- Intrinsic tool records must preserve deterministic field names and envelope structure across runs.

## 5. Metadata Schema Requirements
Intrinsic tools must expose metadata with deterministic envelope semantics.

### 5.1 Required Metadata Fields
- tool_name
- tool_version
- invocation_id
- invocation_timestamp
- input_schema_version
- output_schema_version
- execution_status
- replay_metadata_version

### 5.2 Optional Metadata Fields
- tool_namespace
- declared_side_effect_class
- execution_duration_ms
- local_environment_fingerprint
- warning_list
- opaque_extension_metadata

### 5.3 Deterministic Serialization Rules
- Metadata must be JSON-serializable.
- Field names are fixed and case-sensitive.
- Omitted optional fields are omitted explicitly rather than represented by ambiguous placeholder values.
- Map/object keys must be serialized in deterministic lexical order.
- List ordering must preserve declared semantic order.
- Serialization must exclude transient transport-only wrappers not part of the sealed metadata envelope.

## 6. Tool Categories (Detailed)

### 6.1 File System Tools
Purpose:
- Provide governed local file discovery and content read/write capability.

Example tools:
- file_search
- file_read
- file_write

Expected behavior:
- Operate on local file system surfaces only.
- Respect invocation-scoped boundaries declared by governance policy.
- Return structured outputs with opaque content payload support where required.

Failure modes:
- Path not found
- Access denied
- Encoding or format mismatch
- Write conflict or write refusal

Governance constraints:
- No path traversal policy bypass.
- No bypass of scena-level authorization boundaries.
- No mutation of protected-core artefacts.

### 6.2 Data Extraction Tools
Purpose:
- Convert local document and data artifacts into structured or normalized outputs.

Example tools:
- csv_parse
- pdf_extract
- docx_extract

Expected behavior:
- Consume declared input artifacts and emit extraction outputs in governed envelopes.
- Preserve extraction provenance metadata where applicable.

Failure modes:
- Unsupported format revision
- Corrupt or unreadable source artifact
- Partial extraction with non-fatal warnings

Governance constraints:
- No hidden remote calls.
- No implicit provider binding.
- No schema-shape mutation outside declared metadata contract.

### 6.3 Data Validation Tools
Purpose:
- Validate structured data against declared constraints and report conformance status.

Example tools:
- json_validate

Expected behavior:
- Produce deterministic validation-report structure for a given input envelope.
- Separate validation outcomes from transport-level errors.

Failure modes:
- Invalid schema declaration
- Invalid input payload structure
- Unsupported validation mode

Governance constraints:
- No policy bypass through permissive fallback behavior.
- No mutation of input artifacts under validation.

### 6.4 Environment and System Tools
Purpose:
- Surface bounded local environment and process metadata needed by governed orchestration.

Example tools:
- environment_query
- process_info

Expected behavior:
- Return local state summaries scoped to allowed fields.
- Preserve deterministic output envelope and redaction behavior.

Failure modes:
- Missing environment signal
- Insufficient process introspection permissions
- Redaction-required fields omitted by policy

Governance constraints:
- No disclosure of restricted state beyond policy.
- No privilege elevation behavior.
- No protected-core state mutation.

### 6.5 Orchestration Tools
Purpose:
- Provide local control-plane primitives for sequencing, waiting, and bounded retry control.

Example tools:
- sleep
- retry
- rate_limit

Expected behavior:
- Apply invocation-scoped orchestration behavior according to declared parameters.
- Preserve explicit execution status transitions in metadata.

Failure modes:
- Invalid timing or retry configuration
- Exceeded bounded retry policy
- Invocation cancellation or timeout

Governance constraints:
- No unbounded loops.
- No hidden parallel fan-out.
- No policy bypass of scena governance controls.

## 7. Governance Boundaries
Intrinsic tools governance boundaries are normative for Tools Pack v1.

Intrinsic tools:
- are not protected_core
- must not impersonate pipes or chains
- must not bypass scena governance
- must not modify protected-core state
- must follow the tool execution contract

Additional boundary rules:
- Intrinsic tools cannot redefine pipe or chain semantics.
- Intrinsic tools cannot declare provider-backed execution identity.
- Intrinsic tools cannot introduce alternate governance channels outside scena-mediated invocation.

## 8. Out of Scope for v1
The following are explicitly excluded from intrinsic tools in Tools Pack v1:
- tool sandboxing
- permissioning
- rate-limiting policies
- parallelism
- caching
- provider-backed capabilities

## 9. Integration Points
Intrinsic tools integrate with the following design surfaces:
- scena_executor
- tool_invoker
- replay sealing
- chord configuration (provider omitted)

Integration constraints:
- Intrinsic tools do not require provider selection in chord configuration.
- Intrinsic tools remain governed by the shared tool invocation and replay envelope contracts.

## 10. Beta Value
Intrinsic tools provide the first governed local capability layer for real-world scena execution.

They unlock:
- local file and document operations
- local data extraction and validation workflows
- local environment-aware orchestration
- nondeterministic local actions under deterministic governance envelopes

In Tools Pack v1, intrinsic tools are the foundation for local nondeterministic capabilities while preserving clear separation from provider-backed capability families.
