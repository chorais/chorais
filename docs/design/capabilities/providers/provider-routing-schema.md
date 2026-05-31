# Provider Routing Schema — Provider Registry v2
version: 2.0-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
Provider Routing Schema defines the canonical routing envelope for provider-backed capability delegation under Provider Registry v2.

This schema exists to:
- normalize capability-to-provider routing declarations
- preserve deterministic provider preference ordering
- encode declarative fallback intent without introducing execution semantics
- produce governance-auditable routing metadata surfaces

## 2. Scope
This schema applies to Provider Registry v2 routing declarations for provider-backed tools.

Scope boundaries:
- Design-only routing envelope contract
- No runtime execution behavior definition
- No changes to scena or replay contracts
- No mutation of Provider Registry v1 identity surfaces

## 3. Routing Envelope Structure
Canonical routing envelope fields:
- capability_provider_mapping
- provider_preference_order
- routing_strategy
- fallback_chain
- routing_metadata

Envelope interpretation:
- capability_provider_mapping defines admissible provider set per capability class.
- provider_preference_order defines deterministic priority ordering.
- routing_strategy declares policy-controlled selection mode.
- fallback_chain declares ordered backup candidates only.
- routing_metadata captures governance-grade routing context.

## 4. Required Fields
Required fields for every routing envelope:
- capability_provider_mapping
- provider_preference_order
- routing_strategy
- fallback_chain
- routing_metadata

Required-field constraints:
- capability_provider_mapping must be explicit and non-empty for routed capabilities.
- provider_preference_order must reference declared providers only.
- routing_strategy must be declared from governed strategy vocabulary.
- fallback_chain must be declarative and order-stable.
- routing_metadata must remain schema-conformant and auditable.

## 5. Optional Fields
Optional routing fields:
- routing_namespace
- routing_version
- routing_constraints
- policy_ref
- warning_list

Optional-field rules:
- Optional fields may appear only when declared by governance schema.
- Optional fields must be omitted when absent.
- Optional fields must not redefine required field meaning.

## 6. Deterministic Serialization Rules
Routing schema serialization rules are normative:
- Envelope must be JSON-serializable.
- Field names are fixed and case-sensitive.
- Object/map keys serialize in deterministic lexical order.
- List ordering preserves declared semantic order.
- Optional fields follow omit-when-absent semantics.
- Equivalent routing inputs must produce equivalent envelope shape.

## 7. Routing Determinism Requirements
Routing determinism requirements:
- capability to provider admissibility must be explicit.
- provider preference ordering must be stable.
- routing_strategy interpretation must be deterministic.
- fallback_chain ordering must be immutable for equivalent declarations.
- routing_metadata keys and value-shape must be replay-stable.

Determinism boundary:
- Determinism is required for routing envelope structure and selection inputs.
- Provider output variability remains outside routing schema scope.

## 8. Governance Boundaries
Routing schema governance boundaries are normative.

Providers must not:
- mutate routing envelope fields
- inject undeclared routing keys
- advertise undeclared routing overrides

Tools must not:
- bypass routing envelope declarations
- select undeclared providers directly
- mutate provider preference ordering at invocation boundary

Routing schema must:
- remain deterministic
- remain auditable
- remain replay-stable in shape

## 9. Out of Scope for v2
The following are explicitly out of scope:
- dynamic provider discovery
- runtime route mutation heuristics
- cost-based route optimization
- latency-based route optimization
- load-balancing strategies
- executable fallback semantics

## 10. Integration Points
Routing schema integrates with:
- scena_executor
- tool_invoker
- provider registry v2
- replay sealing
- chord configuration

Integration constraints:
- Integration is declarative and contract-driven.
- No new scena or replay semantics are introduced.
- Routing schema extends Provider Registry v2 without redefining tool semantics.

## 11. Beta Value
Provider Routing Schema enables:
- deterministic provider selection inputs
- stable preference ordering across capabilities
- auditable routing declarations
- safe declarative fallback planning
- governance-grade multi-provider orchestration envelopes

In Provider Registry v2, this schema provides the canonical routing contract needed for deterministic, policy-aligned provider-backed capability delegation.