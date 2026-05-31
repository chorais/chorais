# Provider Health Metadata — Provider Registry v2
version: 2.0-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
Provider Health Metadata defines a normalized health signal contract for governed provider selection in Provider Registry v2.

This metadata exists to:
- represent provider readiness using stable health states
- support policy-governed routing constraints
- preserve auditable health context in routing envelopes
- prevent ambiguous health interpretation across providers

## 2. Scope
This document applies to provider-backed routing metadata under Provider Registry v2.

Scope boundaries:
- Design-only health metadata contract
- No runtime health probing behavior definition
- No changes to scena or replay semantics
- No redefinition of provider binding contract

## 3. Health State Model
Canonical health states:
- healthy
- degraded
- unavailable

State model interpretation:
- healthy indicates admissible provider state for normal routing.
- degraded indicates constrained admissibility subject to policy.
- unavailable indicates provider is not selectable.

State transition boundary:
- Transition logic is policy-governed and out of runtime scope in this design tranche.

## 4. Health Metadata Schema
Required fields:
- provider_name
- provider_version
- health_state
- health_score
- health_metadata

Optional fields:
- health_source
- health_timestamp
- degradation_reason
- policy_constraint_ref

Schema rules:
- health_state must use canonical state vocabulary.
- health_score must use deterministic normalized representation.
- health_metadata must remain schema-conformant and auditable.
- optional fields must use omit-when-absent semantics.

## 5. Deterministic Serialization Rules
Health metadata serialization rules are normative:
- Metadata must be JSON-serializable.
- Field names are fixed and case-sensitive.
- Object/map keys serialize in deterministic lexical order.
- List ordering preserves semantic ordering.
- Optional fields are omitted when absent.
- Equivalent health declarations produce equivalent envelope shape.

## 6. Health-Based Routing Constraints (Design-Only)
Design constraints:
- healthy providers are admissible by default unless policy disallows.
- degraded providers are admissible only under declared policy constraints.
- unavailable providers are non-admissible.

Constraint governance:
- health constraints must be explicit in routing metadata.
- health constraints must not bypass routing policy registry.
- health constraints remain declarative in this tranche.

## 7. Governance Boundaries
Health metadata governance boundaries are normative.

Providers must not:
- self-assert undeclared health schema fields
- mutate canonical state vocabulary
- bypass policy constraints via metadata substitution

Tools must not:
- reinterpret health states outside declared contract
- route to unavailable providers
- bypass health-based constraints

Health metadata must:
- be deterministic in envelope shape
- be auditable
- remain subordinate to policy governance

## 8. Out of Scope for v2
The following are out of scope:
- active health probing logic
- adaptive health scoring heuristics
- latency-driven health scoring
- cost-driven health scoring
- autonomous remediation workflows

## 9. Integration Points
Health metadata integrates with:
- scena_executor
- tool_invoker
- provider registry v2
- replay sealing
- chord configuration

Integration constraints:
- Health metadata integration is declarative and schema-driven.
- No new scena or replay semantics are introduced.
- Health signals must remain compatible with routing and policy registries.

## 10. Beta Value
Provider Health Metadata enables:
- stable health-state interpretation
- policy-governed admissibility constraints
- deterministic health annotations in routing surfaces
- auditable provider readiness context

In Provider Registry v2, this contract provides the canonical health context needed for safe, deterministic multi-provider governance.