# Tool Metadata Schema — Tools Pack v1
version: 1.0-beta
status: Design Only
tranche: X.13.5

## 1. Purpose
Tools Pack v1 requires a unified metadata schema so all tool invocations share a canonical, governance-auditable envelope regardless of tool family.

The metadata schema exists to:
- standardize tool identity and invocation declarations
- provide consistent inputs to scena-mediated execution governance
- carry provider identity surfaces for provider-backed tools
- define replay sealing envelope requirements for nondeterministic tool execution

A single schema prevents capability fragmentation and ensures composable tool contracts across intrinsic and provider-backed surfaces.

## 2. Scope
This schema applies to all Tools Pack v1 tools:
- intrinsic tools
- provider-backed tools

Scope boundary:
- Intrinsic tools use the canonical envelope without provider-only fields.
- Provider-backed tools use the same canonical envelope with additional provider and capability metadata fields.

## 3. Metadata Envelope Structure
Canonical tool metadata envelope:

- tool_name
- tool_version (if applicable)
- capability (provider-backed only)
- provider (provider-backed only)
- input_schema
- output_schema (optional)
- error_schema (optional)
- invocation_parameters
- replay_metadata

Envelope interpretation rules:
- The envelope shape is normative for Tools Pack v1.
- Provider-only fields are disallowed for intrinsic tools unless explicitly marked as null/omitted by schema rules.
- replay_metadata is required for all tool classes.

## 4. Required Fields

### 4.1 Required Fields for Intrinsic Tools
- tool_name
- input_schema
- invocation_parameters
- replay_metadata

Rationale:
- tool_name identifies invocation target deterministically.
- input_schema defines contract shape for invocation payloads.
- invocation_parameters captures invocation control surfaces.
- replay_metadata ensures consistent sealing of nondeterministic outcomes.

### 4.2 Required Fields for Provider-Backed Tools
- tool_name
- capability
- provider
- input_schema
- invocation_parameters
- replay_metadata

Rationale:
- capability binds declared tool intent to provider-supported function class.
- provider identifies execution delegate surface.
- remaining fields preserve common invocation and replay semantics.

### 4.3 Conditional Required Field
- tool_version is required when a tool family defines versioned tool identity as part of its contract; otherwise omitted.

## 5. Optional Fields
The following fields are optional in Tools Pack v1:
- tool_version (when not required by tool identity policy)
- output_schema
- error_schema

Optional extension fields (governed, declared, non-arbitrary):
- tool_namespace
- model_identifiers
- routing_hints
- provider_parameters
- warning_list
- opaque_extension_metadata

Optional-field rules:
- Optional fields may appear only when declared by schema governance.
- Optional fields must use stable names and deterministic value shapes.
- Undeclared optional fields are invalid.

## 6. Deterministic Serialization Rules
Tool metadata serialization rules are normative:

- Metadata must be JSON-serializable.
- Object/map keys must be serialized in deterministic lexical order.
- List ordering must preserve declared semantic order.
- Field names are fixed and case-sensitive.
- Omit-when-absent semantics apply to optional fields.
- replay_metadata must preserve deterministic envelope shape across equivalent invocations.

Determinism boundary:
- Envelope determinism is mandatory.
- Tool outputs may remain nondeterministic and opaque while envelope structure remains deterministic.

## 7. Replay Metadata Requirements
replay_metadata is a required sub-envelope for all tools.

Required replay fields:
- tool_name
- provider_name (if any)
- provider_version
- tool_input
- tool_output (opaque)
- tool_error

Replay rules:
- For intrinsic tools, provider_name is omitted or null by declared schema rule.
- For intrinsic tools, provider_version is omitted or null by declared schema rule.
- tool_input and tool_output may contain opaque payloads but must remain schema-valid.
- tool_error is present when an error occurs and omitted or null otherwise according to declared schema rule.

Determinism clarification:
- Replay sealing requires deterministic metadata envelope structure.
- Replay sealing does not require deterministic reproduction of nondeterministic external or local outputs.

## 8. Governance Boundaries
The tool metadata schema is normative for Tools Pack v1 and must be treated as governance-grade contract surface.

Boundary rules:
- The schema must not be extended arbitrarily.
- Tools must not bypass or partially emit metadata schema envelopes.
- Providers must not inject undeclared metadata fields.
- Metadata fields must not impersonate protected_core identity surfaces.
- Metadata envelopes must remain compatible with scena-governed invocation and replay sealing contracts.

## 9. Out of Scope for v1
The following metadata capabilities are explicitly out of scope:
- metadata version negotiation
- metadata compression
- metadata encryption
- provider federation metadata
- tool-level caching metadata

## 10. Integration Points
Tool metadata schema integrates with the following design surfaces:
- scena_executor
- tool_invoker
- provider registry
- replay sealing
- chord configuration

Integration constraints:
- All tool invocations must emit schema-conformant metadata envelopes.
- Provider-backed metadata must remain compatible with provider registry identity surfaces.
- Replay sealing consumes metadata envelopes as authoritative invocation records.

## 11. Beta Value
A unified tool metadata schema enables:
- consistent scena execution across tool families
- deterministic replay envelopes for nondeterministic tool outputs
- provider interoperability through shared metadata surfaces
- tool composability with stable invocation contracts

In Tools Pack v1, this schema is the canonical contract that stabilizes tool governance, replay observability, and cross-capability integration.
