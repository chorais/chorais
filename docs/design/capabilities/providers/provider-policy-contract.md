# Provider Policy Contract — Provider Registry v2
version: 2.0-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
Provider Policy Contract defines canonical policy surfaces that govern routing and provider selection behavior in Provider Registry v2.

This contract exists to:
- declare policy-controlled routing constraints
- formalize governed fallback declarations
- constrain capability override usage
- enforce auditable provider selection boundaries

## 2. Scope
This contract applies to policy declarations for provider-backed tool routing under Provider Registry v2.

Scope boundaries:
- Design-only policy contract
- No runtime policy engine behavior definition
- No redefinition of tool execution semantics
- No changes to protected-core or governance families

## 3. Policy Types
Canonical policy types:
- routing policies
- fallback policies
- capability override rules
- provider selection constraints

Policy-type interpretation:
- routing policies define admissible selection strategies.
- fallback policies define ordered recovery declarations.
- capability override rules constrain admissible capability-provider pairings.
- provider selection constraints define hard eligibility boundaries.

## 4. Policy Metadata Schema
Required fields:
- policy_name
- policy_version
- policy_type
- policy_scope
- policy_rules
- policy_metadata

Optional fields:
- precedence_level
- policy_ref
- policy_constraints
- warning_list

Schema rules:
- policy_type must use canonical policy type vocabulary.
- policy_scope must be explicit and bounded.
- policy_rules must be deterministic in structure.
- optional fields follow omit-when-absent semantics.

## 5. Policy Enforcement Rules (Design-Only)
Enforcement rules:
- policy declarations are authoritative for admissibility decisions.
- routing and fallback declarations must honor applicable policy scope.
- capability override rules must not fabricate undeclared capabilities.
- provider selection constraints must be enforced before provider dispatch.

Enforcement boundaries:
- policy enforcement is declarative in this tranche.
- no new execution semantics are introduced.
- policy precedence must be explicit when multiple policies apply.

## 6. Deterministic Serialization Rules
Policy serialization rules are normative:
- Metadata must be JSON-serializable.
- Field names are fixed and case-sensitive.
- Object/map keys serialize in deterministic lexical order.
- List ordering preserves declared rule ordering.
- Optional fields are omitted when absent.
- Equivalent policy declarations produce equivalent envelope shape.

## 7. Governance Boundaries
Policy governance boundaries are normative.

Providers must not:
- bypass declared policy constraints
- inject undeclared policy fields
- claim policy exemptions outside declared scope

Tools must not:
- bypass policy evaluation surfaces
- override policy-controlled provider selection
- mutate policy envelopes at invocation boundary

Policy contract must:
- remain deterministic
- remain auditable
- remain replay-stable in shape

## 8. Out of Scope for v2
The following are explicitly out of scope:
- dynamic policy synthesis
- autonomous policy adaptation
- cost-aware policy optimization
- latency-aware policy optimization
- cross-domain policy federation

## 9. Integration Points
Policy contract integrates with:
- scena_executor
- tool_invoker
- provider registry v2
- replay sealing
- chord configuration

Integration constraints:
- Integration remains declarative and schema-governed.
- No new scena or replay semantics are introduced.
- Policy surfaces must remain compatible with routing, health, and federation registries.

## 10. Beta Value
Provider Policy Contract enables:
- governed routing consistency
- deterministic fallback governance envelopes
- constrained capability override behavior
- auditable provider selection controls

In Provider Registry v2, this contract provides the canonical policy baseline for safe, deterministic multi-provider governance.