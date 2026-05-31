# Provider Registry v2 — Capability Routing & Multi-Provider Governance
version: 2.0-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
Provider Registry v1 defines provider identity and baseline capability disclosure, but it is insufficient for governed multi-provider routing in capability-heavy execution paths.

Provider Registry v2 is introduced to add:
- deterministic routing across multiple eligible providers
- governed fallback and recovery semantics
- federation-aware capability composition
- provider health metadata for routing constraints
- policy-controlled provider selection behavior

This contract ensures provider-backed delegation remains deterministic at envelope level, auditable for governance, and replay-stable under controlled nondeterminism.

## 2. Scope
Provider Registry v2 applies only to provider-backed tools.

Scope rules:
- Intrinsic tools are out of scope and must not use v2 routing or federation surfaces.
- v2 extends, but does not replace, Provider Registry v1.
- v2 introduces additive sub-registries:
  - Routing Registry
  - Health Metadata Registry
  - Federation Registry
  - Provider Policy Registry

## 3. Registry-of-Registries Model
Provider Registry v2 adopts a registry-of-registries model aligned with Chorais capability governance.

Model definition:
- A root provider-governance surface references typed, purpose-specific sub-registries.
- Each sub-registry has a bounded responsibility and deterministic schema surface.
- Cross-registry composition is declarative and replay-auditable.

Architecture boundary:
- v2 adds new registries and contracts.
- v2 does not mutate or invalidate existing v1 registry identity surfaces.
- v1 remains authoritative for baseline provider identity and capability declaration.

## 4. Routing Registry
Routing Registry is the canonical source for deterministic provider routing decisions.

Routing rules:
- capability -> provider mapping must be explicit.
- provider preference ordering must be explicit and deterministic.
- routing envelopes must be emitted for all provider-backed routing decisions.

Routing determinism requirements:
- Fixed inputs must produce fixed provider selection outcomes.
- Preference ordering must be stable and auditable.
- Ambiguous routing declarations are invalid.

Routing metadata schema (high-level):
- routing_strategy
- capability
- candidate_provider_list
- selected_provider
- preference_order
- routing_reason
- routing_metadata

## 5. Fallback and Recovery Rules
Fallback and recovery are governed routing behaviors, not ad hoc provider retries.

Fallback semantics:
- fallback is allowed only when declared by policy and routing metadata.
- fallback progression must follow pre-declared ordered chains.
- fallback decisions must preserve deterministic envelope shape.

Fallback ordering:
- primary provider attempt occurs first.
- subsequent providers follow declared fallback_chain order.
- reordered fallback execution is prohibited.

Failure classification for fallback:
- eligible_for_fallback
- non_eligible_for_fallback
- terminal_failure

Replay requirements for fallback events:
- each fallback step must be recorded with provider identity and failure classification.
- fallback sequence must be replay-visible and order-stable.

## 6. Provider Federation Registry
Federation Registry defines governed multi-provider ensembles.

Federation concepts:
- provider ensemble: declared group of providers for a capability class.
- capability federation: declared capability distribution across ensemble members.
- ensemble policy: deterministic rule set for selecting active member path.

Deterministic ensemble selection rules:
- ensemble membership must be explicit.
- member ordering and selection rules must be explicit.
- fixed routing inputs must yield fixed ensemble selection outcomes.

Ensemble metadata schema (high-level):
- federation_name
- federation_version
- capability
- ensemble_members
- selection_strategy
- selected_member
- federation_metadata

## 7. Provider Health Metadata Registry
Health Metadata Registry provides normalized provider health signals for governed routing constraints.

Provider health states:
- healthy
- degraded
- unavailable

Health scoring:
- health score must be represented in a deterministic normalized range.
- score interpretation must be policy-defined and schema-governed.
- score changes must be auditable and replay-visible when used for routing.

Health-based routing constraints:
- unavailable providers must not be selected.
- degraded providers may be selected only when allowed by policy.
- health constraints must not override explicit governance prohibitions.

## 8. Provider Policy Registry
Provider Policy Registry defines routing and fallback governance policies.

Policy surfaces:
- routing policies
- fallback policies
- capability override rules
- provider selection constraints

Policy constraints:
- policies must be explicit, versioned, and deterministic.
- policy conflicts must resolve through declared precedence rules.
- undeclared policy mutation is prohibited.

Capability override rule boundary:
- overrides may constrain selection scope.
- overrides must not fabricate undeclared provider capabilities.

## 9. Deterministic Routing Envelope
Routing envelope is the authoritative routing decision record.

Required fields:
- routing_strategy
- selected_provider
- fallback_chain
- health_state
- routing_metadata

Deterministic serialization rules:
- envelope must be JSON-serializable.
- field names are fixed and case-sensitive.
- map/object keys serialize in deterministic lexical order.
- list ordering preserves declared semantic order.
- optional fields use omit-when-absent semantics.
- envelope shape must remain stable across equivalent routing decisions.

## 10. Governance Boundaries
Provider Registry v2 governance boundaries are normative.

Providers must not:
- claim unsupported capabilities
- mutate routing envelopes
- bypass Routing Registry

Tools must not:
- select providers directly
- bypass routing rules

Routing must:
- be deterministic
- be auditable
- be replay-stable

Boundary invariants:
- routing decision authority is centralized in v2 routing surfaces.
- provider identity remains immutable once selected for an invocation path.

## 11. Replay Semantics
Replay requirements apply to all routing-governed provider selections.

Replay must record:
- routing decisions
- fallback events
- federation selection outcomes
- health-based routing constraints applied

Replay rules:
- replay envelope shape must be deterministic.
- event ordering must match original routing sequence.
- provider identities in replay must exactly match original routed identities.

Replay determinism boundary:
- routing and selection envelopes must be deterministic.
- provider output payload values may remain nondeterministic.

## 13. Out of Scope for v2
The following are explicitly out of scope for Provider Registry v2:
- dynamic provider discovery
- auto-scaling
- load balancing
- cost-based routing
- latency-based routing

## 14. Integration Points
Provider Registry v2 integrates with:
- scena_executor
- tool_invoker
- provider registry v1
- replay sealing
- chord configuration

Integration constraints:
- v2 routing inputs must remain compatible with v1 provider identity declarations.
- replay sealing must consume routing envelopes as authoritative routing records.
- chord configuration remains the declarative source for provider and policy inputs.

## 15. Beta Value
Provider Registry v2 unlocks:
- multi-model workflows
- hybrid RAG
- safe fallback
- deterministic routing
- provider ensembles

In capability expansion lanes, v2 provides the governance-grade routing foundation for multi-provider execution while preserving deterministic, auditable orchestration envelopes.
