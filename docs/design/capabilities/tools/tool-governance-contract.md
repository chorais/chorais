# Tool Governance Contract — Tools Pack v1
version: 1.0-beta
status: Design Only
tranche: X.13.5

## 1. Purpose
Tools Pack v1 requires a unified governance contract so nondeterministic tool execution remains safe, auditable, and deterministic at envelope level.

The governance contract exists to:
- define normative behavior for tool invocation under scena authority
- constrain nondeterministic tool behavior within deterministic orchestration envelopes
- enforce auditable boundaries across intrinsic and provider-backed tool classes
- preserve replay-stable invocation records for governance and traceability

## 2. Scope
This governance contract applies to all Tools Pack v1 tools:
- intrinsic tools
- provider-backed tools

Governance is enforced at the following boundaries:
- scena boundary (intent declaration and policy authority)
- tool_invoker boundary (contract validation and dispatch control)
- replay sealing boundary (authoritative execution record capture)

## 3. Governance Principles
Tools Pack v1 governance is anchored by the following principles:

- deterministic envelope structure
- explicit capability declaration
- no undeclared execution surfaces
- no bypass of scena governance
- no impersonation of pipes or chains
- no modification of protected-core state

Principle interpretation rules:
- Nondeterministic outputs are permitted only within deterministic envelope contracts.
- Governance rules apply equally to success and failure paths.

## 4. Invocation Governance
Invocation governance applies to transitions:

scena -> tool_invoker -> tool

Required validation steps:
- validate tool_name against declared tool surface
- validate invocation_parameters against declared contract
- validate input payload compatibility with declared input schema
- validate metadata envelope presence and schema conformance

Required metadata presence:
- metadata envelope must be present for every invocation
- replay metadata envelope must be present for every invocation outcome

Forbidden invocation shortcuts:
- direct tool execution outside scena-mediated invocation authority
- tool dispatch with missing or partial required envelope fields
- bypass of validation stages for "trusted" or "internal" tool calls

Governance of invocation_parameters:
- invocation_parameters must be explicitly declared and schema-valid
- undeclared parameters are prohibited
- parameter coercion outside declared schema behavior is prohibited

## 5. Capability Governance
Capability declarations are mandatory governance surfaces.

Rules:
- Tools must declare capability class.
- Provider-backed tools must bind to a provider.
- Intrinsic tools must not declare provider identity fields.
- Implicit capability escalation is prohibited.
- Undeclared capability substitution is prohibited.

Capability integrity invariants:
- A tool invocation may execute only within its declared capability class.
- Capability identity must remain stable in replay metadata for equivalent invocation classes.

## 6. Provider Governance (High-Level)
Provider governance for provider-backed tools is mandatory and identity-centric.

Rules:
- Provider identity must be explicit.
- Provider capability mismatch is a hard failure.
- Fallback to undeclared providers is prohibited.
- Provider metadata must be replay-stable.

Boundary note:
- Detailed provider binding and resolution rules are defined in provider-binding-contract.md and are not redefined here.

## 7. Error Governance
Error handling is governed as a first-class contract surface.

Required error envelope structure:
- tool_name
- execution_status
- error_code
- error_class
- error_message
- error_metadata (optional, governed)

Required propagation rules:
- Errors must propagate according to scena-level policy.
- Recoverable/non-recoverable classification must be explicit.
- terminal non-recoverable errors must not be suppressed.

Prohibited behaviors:
- silent failures
- synthetic success states after non-recoverable errors
- undeclared error-shape mutation across equivalent failure classes

Scena-level policy enforcement:
- Scena governance remains authoritative for continuation, retry, or abort decisions.
- Tools must not override scena policy decisions with local bypass behavior.

## 8. Replay Governance
Replay governance defines authoritative sealing behavior for tool invocation outcomes.

Required replay fields:
- tool_name
- provider_name (if any)
- provider_version
- tool_input
- tool_output (opaque)
- tool_error

Replay rules:
- Replay envelope shape must be deterministic.
- Opaque output payloads are allowed.
- Provider identity fields are required for provider-backed tools.
- Replay sealing is the authoritative execution record for governance audit.

Determinism boundary:
- Envelope determinism is mandatory.
- Output value determinism is not required for nondeterministic tools.

## 10. Boundary Conditions
Boundary constraints are normative and non-bypassable.

Tools must not:
- mutate scena state
- mutate protected-core state
- introduce new governance channels
- bypass metadata schema
- bypass execution contract

Tools must:
- emit schema-conformant envelopes
- follow deterministic serialization rules

Boundary invariants:
- Governance channel set is closed under Tools Pack v1.
- Any new boundary surface requires governed tranche authorization.

## 11. Out of Scope for v1
The following governance surfaces are explicitly out of scope:
- tool permissioning
- sandboxing
- provider federation
- provider failover
- caching/batching/parallelism
- cross-tool orchestration policies

## 12. Integration Points
Tool governance contract integrates with:
- scena_executor
- tool_invoker
- provider registry
- replay sealing
- chord configuration

Integration constraints:
- Governance validation must be preserved at all invocation boundaries.
- Replay sealing metadata remains the authoritative governance audit record.
- Provider-backed governance remains compatible with provider identity surfaces.

## 13. Beta Value
Tool governance in Tools Pack v1 ensures:
- safe external capability invocation under scena authority
- deterministic orchestration envelopes for nondeterministic execution
- auditable tool behavior across success and error paths
- stable integration with scena and provider capability layers

In Tools Pack v1, the governance contract is the canonical policy baseline that makes external tool capability usable without sacrificing deterministic control surfaces.
