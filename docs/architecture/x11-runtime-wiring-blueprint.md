# X.11 Runtime Wiring Blueprint

Version: X.11.0
Date: 2026-05-30
Status: Architecture Blueprint
Lane: Real Execution

## 1. Overview

### Design intent

Define the canonical hot-path runtime wiring for X.11 so bootstrap execution uses real runtime engines under existing governance, precedence, provenance, security, compatibility, and lifecycle policies.

### Runtime surfaces involved

- `chord/bootstrap/run_chord.py`
- `chorais/runtime/context_builder.py`
- `chorais/runtime/executable_plan.py`
- `chorais/runtime/runtime_loop.py`
- `chorais/runtime/stage_executor.py`
- `chorais/execution/hub.py`

### Governance constraints

- no changes to frozen X.M.* surfaces
- no language semantic changes under `chord/`
- no bypass around runtime hub enforcement
- lifecycle semantics remain delegated to ADR-0058

### Dataflow diagram

```text
Chord Source -> Parse/Lower -> Effective Scena -> Runtime Plan -> Runtime Loop
    -> Stage Executor -> Hub-Governed Resolution -> Outputs + Diagnostics + Provenance
```

### Execution lifecycle notes

- lifecycle entry starts at bootstrap runtime context creation
- execution remains deterministic through ordered stage dispatch
- replay uses same contracts and policy boundaries

### Invariants

- deterministic ordering and output binding
- fail-closed policy for governance/security violations
- authoritative state emitted by runtime hub path only

### Failure modes

- bootstrap still bound to synthetic path
- missing hub-resolved component at execution time
- policy rejection on provider/memory/pipe resolution

## 2. Alignment with X.10.N-1 and X.10.N-2

### Design intent

Carry forward X.10 diagnostic and migration outcomes as hard architecture constraints for X.11 wiring.

### Runtime surfaces involved

- `chorais/execution/discovery.py`
- `chorais/execution/hub.py`
- `chorais/workspace/registry.py`

### Governance constraints

- retain distributed precedence model and hub choke points (X.10.N-1)
- preserve runtime/ensemble layer split and compatibility posture (X.10.N-2)

### Dataflow diagram

```text
Discovery + Manifests + Workspace overlays
  -> RuntimeRegistryHub build
  -> Admissibility enforcement (governance/security/provenance/precedence)
  -> Execution consumers + tooling snapshot consumers
```

### Execution lifecycle notes

- alignment is precondition for runtime activation
- migration shims stay transitional until full snapshot cutover

### Invariants

- runtime authority never moves to ensemble layer
- precedence and security checks are non-bypassable

### Failure modes

- tooling snapshot drift from runtime-effective state
- layer inversion where consumer path becomes authoritative

## 3. Multi-layer architecture (runtime -> ensemble -> plugins -> workspace)

### Design intent

Keep execution authority centralized while enabling permissive ecosystem composition.

### Runtime surfaces involved

- `chorais/execution/hub.py`
- `chorais/execution/discovery.py`
- `chorais/workspace/registry.py`

### Governance constraints

- all plugin/workspace assets admitted via existing policy gates
- workspace overlay semantics remain deterministic

### Dataflow diagram

```text
[Runtime Layer]   resolve + enforce + execute
      |
      v
[Ensemble Layer]  consume snapshot + diagnostics
      |
      v
[Plugins Layer]   contribute adapters/metadata via discovery
      |
      v
[Workspace Layer] local overlays/materialized assets
```

### Execution lifecycle notes

- layers 2 and 3 supply candidates
- layer 0 determines admissibility and effective execution state
- layer 1 projects runtime truth to users

### Invariants

- runtime-first authority
- deterministic overlay ordering
- no policy bypass between layers

### Failure modes

- nondeterministic overlay resolution
- stale consumer snapshots

## 4. Bootstrap -> Runtime Wiring

### Design intent

Switch public runner from synthetic governed stage outputs to real runtime stack composition while preserving governance gates.

### Runtime surfaces involved

- `chord/bootstrap/run_chord.py`
- `chorais/runtime/runtime_loop.py`
- `chorais/runtime/stage_executor.py`
- `chorais/runtime/provider_adapter.py`
- `chorais/runtime/memory_adapter.py`

### Governance constraints

- execution must remain hub-governed
- no direct adapter invocation outside approved stage/runtime path

### Dataflow diagram

```text
run_chord_source
  -> build runtime context
  -> build executable plan
  -> runtime loop
  -> stage executor (real invocations)
  -> runtime result envelope
```

### Execution lifecycle notes

- input payload threading begins at bootstrap entry
- stage execution transitions remain deterministic

### Invariants

- governed pre/post checks preserved
- deterministic stage execution order preserved

### Failure modes

- partially wired path mixes synthetic and real outputs
- missing input payload propagation to stage bindings

## 5. Scena Execution Engine

### Design intent

Materialize deterministic scena graph execution semantics in runtime loop.

### Runtime surfaces involved

- `chorais/runtime/scena_runtime.py`
- `chorais/runtime/assembly_executor.py`
- `chorais/runtime/runtime_loop.py`
- `chorais/scena/registry.py`

### Governance constraints

- scena lifecycle and tier handling remain governed by ADR-0058 and runtime registry contracts

### Dataflow diagram

```text
Scena graph nodes
  -> ordered dispatch
  -> node executor selection
  -> stage outputs + transitions
  -> deterministic completion
```

### Execution lifecycle notes

- execution state advances per node completion
- lifecycle transitions remain externalized to existing contracts

### Invariants

- deterministic node ordering
- replay-safe graph traversal

### Failure modes

- illegal node transition
- unresolved node executor mapping

## 6. Invocation Execution

### Design intent

Enable provider, memory, persona, and cluster invocation paths as real runtime operations.

### Runtime surfaces involved

- `chorais/runtime/stage_executor.py`
- `chorais/runtime/provider_runtime.py`
- `chorais/runtime/persona_executor.py`
- `chorais/runtime/cluster_executor.py`
- `chorais/runtime/memory_adapter.py`

### Governance constraints

- invocation targets must resolve through hub-enforced registries
- policy violations must return structured fail-closed diagnostics

### Dataflow diagram

```text
Invocation list (ordered)
  -> resolve target
  -> execute provider/memory/persona/cluster op
  -> collect output alias
  -> feed downstream invocation/stage bindings
```

### Execution lifecycle notes

- invocations execute in declared order
- each invocation emits trace/diagnostic/provenance metadata

### Invariants

- ordered invocation semantics
- deterministic target resolution

### Failure modes

- unknown invocation target
- provider/memory backend rejection
- incompatible persona/provider mapping

## 7. Dataflow Engine

### Design intent

Provide typed, deterministic value propagation between nodes and invocations.

### Runtime surfaces involved

- `chord/ir/types.py`
- `chord/ir/builder.py`
- `chord/ir/effective_builder.py`
- `chorais/runtime/executable_plan.py`
- `chorais/runtime/stage_executor.py`

### Governance constraints

- dataflow contracts cannot mutate frozen language semantics
- type adaptation must be explicit and deterministic

### Dataflow diagram

```text
Input payload + prior outputs + memory reads
   -> binding resolver
   -> optional pipe transforms
   -> typed invocation inputs
   -> typed stage outputs
```

### Execution lifecycle notes

- binding table is advanced after each successful operation
- unresolved bindings produce deterministic diagnostics

### Invariants

- no implicit nondeterministic binding fallback
- stable alias resolution order

### Failure modes

- missing output alias
- incompatible type coercion
- circular binding dependency

## 8. Deterministic Output Binding

### Design intent

Guarantee stable output contract for downstream consumers and replay checks.

### Runtime surfaces involved

- `chorais/runtime/stage_executor.py`
- `chorais/runtime/runtime_loop.py`
- runtime result models

### Governance constraints

- binding precedence must respect upstream policy outcomes

### Dataflow diagram

```text
Invocation/stage outputs
  -> output key normalization
  -> deterministic merge
  -> final return envelope
```

### Execution lifecycle notes

- output table sealed at run completion
- replay compares envelope identity and ordering

### Invariants

- identical input + registry state => identical output envelope
- stable key ordering

### Failure modes

- key collision without deterministic policy
- output omission in merge path

## 9. Execution Provenance Chain

### Design intent

Record end-to-end execution lineage and merge it with registry provenance context.

### Runtime surfaces involved

- `chorais/runtime/provenance_chain.py`
- `chorais/runtime/provenance_lifecycle.py`
- `chorais/registry_provenance_attacher.py`
- execution trace emitters

### Governance constraints

- provenance attachment and merge rules from X.6.9 policies are binding

### Dataflow diagram

```text
Registry provenance + execution events
   -> provenance attach/inherit/merge
   -> replay equivalence check
   -> audited provenance bundle
```

### Execution lifecycle notes

- provenance records start at runtime admission
- each operation appends deterministic provenance event(s)

### Invariants

- provenance never omitted for canonical entries
- deterministic merge outcomes

### Failure modes

- provenance merge conflict
- replay equivalence failure

## 10. Hub Snapshot API (Full Version)

### Design intent

Publish one authoritative snapshot contract representing effective runtime state and execution-adjacent metadata.

### Runtime surfaces involved

- `chorais/execution/hub.py`
- `chorais/execution/discovery.py`
- `chorais/workspace/registry.py`

### Governance constraints

- snapshot reflects policy outcomes; it must not skip policy evaluation

### Dataflow diagram

```text
Effective registries + workspace overlays + precedence outcomes + provenance pointers
   -> hub snapshot export (canonical schema)
   -> CLI/LSP consumers
```

### Execution lifecycle notes

- snapshot produced after hub materialization and at execution observation points
- consumers treat snapshot as read-only authority

### Invariants

- snapshot determinism for equivalent effective state
- category coverage across runtime + workspace-visible assets

### Failure modes

- incomplete category projection
- stale snapshot cache versus runtime-effective state

## 11. Execution Diagnostics

### Design intent

Standardize deterministic diagnostics for runtime execution and policy failures.

### Runtime surfaces involved

- runtime loop and stage executor diagnostics emitters
- `chorais/execution/hub.py` boundary diagnostics
- diagnostics payload schemas

### Governance constraints

- diagnostics cannot mask policy failures
- sensitive policy internals must remain bounded

### Dataflow diagram

```text
Failure event
  -> classify (provider/memory/pipe/dataflow/policy/lifecycle)
  -> enrich with boundary context
  -> emit structured diagnostic
  -> surface to CLI/LSP/test harness
```

### Execution lifecycle notes

- diagnostics emitted at failure boundary and at reconciliation checkpoints

### Invariants

- stable diagnostic code taxonomy
- deterministic payload shaping

### Failure modes

- ambiguous error classification
- non-deterministic message rendering across runs

## 12. Integration with CLI and LSP

### Design intent

Align CLI and LSP with real execution lane through authoritative snapshot and diagnostics contracts.

### Runtime surfaces involved

- hub snapshot full export
- execution diagnostics models

### Governance constraints

- integrations are consumer-only and do not mutate runtime policy state

### Dataflow diagram

```text
Runtime execution + snapshot + diagnostics
   -> CLI command projection
   -> LSP symbol/completion/diagnostic projection
   -> user-visible execution observability
```

### Execution lifecycle notes

- CLI and LSP refresh from runtime-authoritative exports
- no side-channel metadata assembly for authoritative state

### Invariants

- CLI/LSP parity with runtime-effective state
- deterministic representation for equal runtime state

### Failure modes

- projection drift between CLI and LSP
- stale consumer refresh windows

## 13. Future alignment with X.12 (Distributed Registry/Engine)

### Design intent

Ensure X.11 outputs are compatible with distributed registry and execution federation planned for X.12.

### Runtime surfaces involved

- provenance/federation-ready metadata paths
- precedence and governance contracts
- hub snapshot contract for remote aggregation

### Governance constraints

- distributed evolution cannot weaken fail-closed policy guarantees

### Dataflow diagram

```text
X.11 local authoritative execution state
   -> federation-ready snapshot/provenance contracts
   -> X.12 distributed registry + distributed execution orchestration
```

### Execution lifecycle notes

- X.11 closure should publish freeze/evidence contract consumable by X.12 planners

### Invariants

- deterministic local behavior remains baseline for distributed behavior
- governance precedence provenance security policies remain non-bypassable

### Failure modes

- incompatible snapshot schema for federation
- provenance chain gaps that block distributed replay validation

## Normative Cross-References

- [x6-canonical-registry-architecture-governance-diagrams.md](x6-canonical-registry-architecture-governance-diagrams.md)
- [scena-creation-ingestion-materialization-spec.md](../specs/runtime/scena-creation-ingestion-materialization-spec.md)
- [0058-scena-lifecycle-contract.md](../adr/0058-scena-lifecycle-contract.md)
- [x6-registry-governance-metadata-policy.md](../governance/x6-registry-governance-metadata-policy.md)
- [x6-registry-precedence-policy.md](../governance/x6-registry-precedence-policy.md)
- [x6-registry-provenance-policy.md](../governance/x6-registry-provenance-policy.md)
- [x6-registry-security-policy.md](../governance/x6-registry-security-policy.md)
