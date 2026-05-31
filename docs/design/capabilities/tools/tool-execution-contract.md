# Tool Execution Contract — Tools Pack v1
version: 1.0-beta
status: Design Only
tranche: X.13.5

## 1. Purpose
Tools Pack v1 requires a unified execution contract so every tool invocation follows the same governance-grade lifecycle and envelope semantics.

The execution contract exists to:
- standardize scena-mediated tool invocation behavior
- define consistent handoff boundaries between tool selection, execution, and result capture
- support provider-backed execution pathways without fragmenting core tool semantics
- ensure replay sealing receives deterministic invocation/result envelopes for nondeterministic operations

## 2. Scope
This execution contract applies to all Tools Pack v1 tools:
- intrinsic tools
- provider-backed tools

Scope boundary:
- Intrinsic tools follow the common execution contract without provider interaction steps.
- Provider-backed tools follow the same base contract and add provider-specific execution stages.

## 3. Canonical Execution Flow
Canonical flow:

scena -> tool_invoker -> tool -> (provider?) -> external system

Stage responsibilities:
- scena:
	- declares tool intent and invocation context under governance policy.
- tool_invoker:
	- validates invocation envelope completeness.
	- enforces execution contract conformance before dispatch.
- tool:
	- validates input envelope against declared tool contract.
	- executes tool semantics and emits governed output or error envelope.
- provider (provider-backed only):
	- receives provider invocation envelope and executes capability-specific operation.
- external system (provider-backed only):
	- produces external effect/response represented as opaque tool output payload.

Intrinsic tool rule:
- Intrinsic tools skip provider and external-provider dispatch stages.

## 4. Invocation Envelope Requirements
Every tool invocation must provide a canonical envelope with the following required fields:
- tool_name
- invocation_parameters
- input_payload
- metadata_envelope (as defined by Tool Metadata Schema - Tools Pack v1)

Invocation envelope rules:
- Envelope field names are fixed and case-sensitive.
- Required fields must be present and schema-valid before execution begins.
- Optional sub-fields must follow omit-when-absent rules from metadata schema governance.
- Equivalent invocations must produce deterministic envelope shape even when payload values are nondeterministic.

## 5. Execution Semantics
Tool execution semantics are normative for Tools Pack v1.

Input processing rules:
- Tools must validate declared input shape before capability execution.
- Tools must process only declared invocation parameters.
- Tools must not consume undeclared execution controls.

Allowed nondeterminism:
- Intrinsic tool nondeterminism is limited to local environment variation.
- Provider-backed tool nondeterminism includes provider and external-system response variance.
- Nondeterminism is allowed at value level, not envelope-structure level.

Required output envelope structure:
- execution_status
- tool_name
- output_payload (opaque allowed)
- output_metadata
- replay_metadata

Error propagation rules:
- If execution fails, tool_error must be emitted in error envelope and replay metadata.
- Partial output is allowed only when declared by tool contract and accompanied by explicit status and error fields.
- Undeclared silent failure states are prohibited.

## 6. Provider Interaction (High-Level)
Provider-backed tools must perform the following contract stages:
- resolve provider identity
- validate capability compatibility
- construct provider invocation envelope
- capture provider response in replay metadata

Provider interaction constraints:
- Provider-backed tools must not execute as providerless surfaces.
- Provider interaction must remain compatible with declared metadata and execution envelopes.
- Detailed binding semantics are governed by Provider Binding Contract and are not redefined here.

Intrinsic tool constraint:
- Intrinsic tools must not attempt provider resolution.

## 7. Error Handling Contract
Tool error behavior is governed by a common error contract.

### 7.1 Error Classes
- Recoverable errors:
	- invocation may continue under declared scena policy (for example policy-allowed retries or alternate path handling).
- Non-recoverable errors:
	- invocation must terminate for the active tool execution path.

### 7.2 Error Envelope Structure
Error envelope must include:
- tool_name
- execution_status
- error_code
- error_class (recoverable or non_recoverable)
- error_message
- error_metadata (optional, governed)

### 7.3 Replay Metadata Requirements for Errors
- tool_error must be captured in replay_metadata.
- tool_output may be null/omitted per declared schema rule when execution fails.
- provider_name and provider_version remain required for provider-backed error cases.

### 7.4 Scena-Level Propagation Rules
- Error propagation must follow scena governance policy.
- Tools must not suppress terminal failures that governance policy requires to propagate.
- Tools must not emit synthetic success envelopes after non-recoverable errors.

## 8. Replay Sealing Requirements
Replay sealing fields required for all tool invocations:
- tool_name
- provider_name (if any)
- provider_version
- tool_input
- tool_output (opaque)
- tool_error

Replay sealing rules:
- Replay envelope structure must remain deterministic across equivalent invocations.
- Output values may remain nondeterministic and opaque.
- Provider fields are omitted or null for intrinsic tools according to declared schema rule.
- Replay metadata must represent both success and failure outcomes without shape drift.

## 9. Governance Boundaries
Tools Pack v1 execution boundaries are normative.

Tools must not:
- bypass scena governance
- bypass metadata schema
- impersonate pipes or chains
- modify protected-core state
- introduce undeclared execution surfaces

Tools must:
- follow this execution contract
- emit deterministic invocation/output/replay envelopes
- respect provider binding rules for provider-backed tools

Additional boundary rule:
- Execution contract compliance is mandatory even when tool payloads are opaque or nondeterministic.

## 10. Out of Scope for v1
The following execution capabilities are explicitly out of scope:
- parallel tool execution
- tool sandboxing
- tool permissioning
- provider federation
- provider failover
- caching semantics
- batching semantics

## 12. Integration Points
Tool execution contract integrates with:
- scena_executor
- tool_invoker
- provider registry
- replay sealing
- chord configuration

Integration constraints:
- Invocation and result envelopes must remain schema-conformant at all boundaries.
- Provider-backed execution must remain compatible with provider registry identity surfaces.
- Replay sealing consumes execution outputs as authoritative invocation records.

## 13. Beta Value
The unified tool execution contract enables:
- consistent scena behavior across intrinsic and provider-backed tools
- deterministic replay envelopes for nondeterministic tool execution
- safe external capability invocation through governed execution stages
- composable tool surfaces with shared invocation and error semantics

In Tools Pack v1, this contract is the canonical execution baseline for real-world tool capability while preserving deterministic governance envelopes.
