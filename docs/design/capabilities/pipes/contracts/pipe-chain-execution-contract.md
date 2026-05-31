# Pipe Chain Execution Contract - Design Contract (X.13.4)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define deterministic execution semantics for multi-hop pipe chains in Pipe Chains Pack v1.

## 2. Execution Lifecycle
Canonical chain lifecycle phases:
1. Chain admission
2. Chain metadata normalization
3. Hop plan materialization
4. Ordered hop execution
5. Aggregate output normalization
6. Chain metadata finalization
7. Result emission

Lifecycle requirements:
- Phase order is fixed and deterministic.
- Each hop executes under explicit, immutable hop index identity.
- No hidden mutation outside declared output and metadata channels.

## 3. Deterministic Hop Ordering
- ordered_pipe_list defines canonical hop order.
- Hop execution order must be index-ascending and deterministic.
- No runtime reordering is permitted in v1.

## 4. Input and Output Propagation Rules
- Hop 0 input is chain input.
- Hop N input is hop N-1 output.
- Final chain output is output of last executed hop.
- Chain output must be JSON-serializable.

## 5. Error Propagation Rules
- Errors are explicit and non-silent.
- A failing hop emits deterministic error payload with hop index and pipe identity reference.
- Downstream hops do not execute after a blocking hop failure unless explicitly declared by governed policy.
- Error payloads must be JSON-serializable.

## 6. Metadata Propagation Rules
- Chain metadata propagates across hops as immutable base metadata plus declared additive hop metadata.
- Identity-relevant chain fields must not be overwritten by hop execution.
- Provenance continuity across hop boundaries is mandatory.

## 7. Replay Sealing Metadata Injection Rules
Replay metadata must include deterministic chain-level surfaces:
- chain_identity_hash
- chain_version
- chain_type
- ordered_hop_identity_trace
- execution_envelope_hash contribution for chain execution

Replay invariants:
- Sealed chain identity and hop trace must match replay-time canonical chain identity and hop trace.
- Divergence is a replay block condition under existing replay enforcement families.

## 8. Restrictions (v1)
- No dynamic branching in v1 runtime behavior.
- No runtime-generated pipes.
- No non-deterministic hop selection.
- branching_chain remains design-only until implementation tranche.

## 9. Contract Interaction Points
- Metadata shape: pipe-chain-metadata-schema.md
- Governance envelope: pipe-chain-governance-contract.md
- Hop semantics: Pipes Pack v1 contracts remain authoritative per hop.

## 10. Non-Implementation Clause
This contract is design-only and does not define runtime engine implementation details.
