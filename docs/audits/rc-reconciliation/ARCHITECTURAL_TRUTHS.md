# Architectural Truths: What the Chorais Codebase Actually Represents

## Executive Summary

The Chorais codebase represents a **governance-driven, contract-enforced, determinism-obsessed orchestration engine** for coordinating AI agent execution across distributed systems. It is NOT simply a runtime execution system—it is a multi-layered IR compilation pipeline with explicit contracts that enforce determinism, governance, and identity tracking at every boundary.

The code reveals a system where **contracts are first-class citizens**, determinism is enforced at validation/compilation time rather than runtime, and governance decisions are propagated as metadata through the entire execution pipeline rather than evaluated dynamically.

---

## Top 10 Architectural Realities

### 1. Determinism is enforced at the Effective IR compilation layer, NOT at runtime execution

**Code Evidence:**
- `chorais/chorais/runtime/determinism_contract.py` (L69-521): `DefaultDeterminismContractValidator` validates inputs, execution, trace, termination, schema drift, and replay determinism
- `chorais/chord/ir/effective_builder.py` (L282+): `EffectiveIRBuilder` transforms validated IR into deterministic semantic IR with explicit contracts
- `chorais/chorais/runtime/determinism_contract.py` (L73-91): `.validate()` method runs 6 separate validation phases on trace/context/plan, checking for non-deterministic fields, schema drift, and replay markers

**What it means:**
The system does NOT attempt to enforce determinism by sandboxing or constraining runtime execution. Instead, it enforces determinism at compile-time through contract validation: inputs are canonicalized and validated before execution, and runtime trace events are POST-validated against a determinism contract. The actual execution engine (`chorais/chorais/execution/engine.py`) remains pure orchestration logic with no determinism enforcement.

**Scope:**
This covers the entire traced execution path (persona → cluster → assembly) and replay validation, but does NOT cover distributed eventually-consistent scenarios where partition tolerance is required. Replay determinism is only checked after execution, not prevented.

**Implications for RC:**
- Release must include comprehensive trace schema versioning (governance_schema_version is mandatory for governed contexts)
- Runtime traces are auditable artifacts, not just logs
- Replay failures are not automatically corrected; they generate diagnostics
- Any non-deterministic behavior in context, trace ordering, or schema must be caught at compile time

---

### 2. Provider binding is capability-namespace-based, but MCP protocol implementation is incomplete

**Code Evidence:**
- `chorais/chorais/execution/registry.py` (L30-86): `CapabilityMetadata`, `ModelMetadata`, `ProviderMetadata` define the registry contract
- `chorais/chorais/runtime/mcp/client.py` (L11-16, L54+): `MCPClientV1` protocol exists but only lists tools and invokes them; no schema negotiation
- `chorais/chorais/providers/adapter.py` (L48-55): `ProviderAdapter` is a backward-compatibility alias; actual binding is through `ProviderBackend.execute(model, args, context)`
- `chorais/chorais/runtime/mcp/provider.py` (L14-24): `MCPToolProviderV1` lists tools but capability mapping is manual, not protocol-derived

**What it means:**
The system defines providers as capability-keyed namespaces with models and tools underneath. Provider invocation is NOT protocol-aware—backends are just callables that accept model name + args + context. MCP integration exists as a thin wrapper layer, but the MCP protocol itself (schema negotiation, capability exchange, versioning) is NOT implemented in the execution path. MCP is transport/discovery only; execution remains provider-agnostic.

**Scope:**
Covers LLM, HTTP, function, and tool providers via `ProviderBackend`. MCP is partially implemented in `chorais/chorais/runtime/mcp/` but is NOT used in the hot path (see `NodeExecutor.execute_node()` at line 115: it calls `backend.execute()`, not MCP).

**Implications for RC:**
- Provider protocol negotiation must happen out-of-band before execution
- Tool discovery is static (from MCP lists), not dynamic schema exchange
- Provider failure handling is coarse-grained (no protocol-level retry semantics)
- Third-party provider integration requires manual schema adaptation

---

### 3. Replay is a 4-phase model that BLOCKS on divergence but does NOT auto-correct

**Code Evidence:**
- `chorais/chorais/execution/replay_engine.py` (L456-615): `RuntimeReplayEngine.run()` implements 4 phases:
  1. Normalize ingress (L459-481)
  2. Reconstruct envelope (L483-485)
  3. Validate governance (L494-498)
  4. Execute & compare (L505-531)
- `chorais/chorais/execution/replay_engine.py` (L742-806): `_compare_live_baseline()` and `_compare_golden_baseline()` generate diagnostics but do NOT mutate outputs
- `chorais/chorais/runtime/replay_contract.py` (L21-159): Immutable frozen dataclasses define replay artifacts (IdentityChain, GovernanceDecisionChain, OperationalEventChain)

**What it means:**
The replay system treats live execution and golden baseline as read-only reference points. Divergence is detected and recorded as diagnostics, but the system does NOT attempt to heal, merge, or correct divergences. If behavioral_equivalence_class doesn't match (line 535), a diagnostic is added; execution continues without intervention.

**Scope:**
Covers single-scena replay (envelope reconstruction + live comparison). Does NOT cover:
- Multi-scenario replay (that's in `run_multi_scenario()`)
- Distributed replay across partitions
- Recovery or compensation for divergence
- Automatic version rollback or provider substitution

**Implications for RC:**
- Replay is a validation/audit tool, not a correction mechanism
- Divergence diagnostics must be manually triaged
- Golden baselines are immutable reference snapshots
- Operator must manually revert, retry, or compensate for divergences

---

### 4. Registry is capability-keyed and precedence-ordered, but lacks federated consensus semantics

**Code Evidence:**
- `chorais/chorais/execution/registry.py` (L125-165): `ProviderRegistry` is ONLY coupling point to execution engine; purely name→backend lookup
- `chorais/chorais/execution/canonical_registry_contract.py` (L573-582): `CanonicalRegistryValidator` protocol validates entries but does NOT define resolution semantics
- `chorais/chorais/execution/precedence_engine.py` (L159-169): `PrecedenceArbitrationEngine` has explicit `_CATEGORY_RANK` but is NOT used in registry lookup
- `chorais/chorais/execution/distributed_registry_consistency_contract.py` (filename exists but consistency is CONTRACT-based, not enforced)

**What it means:**
The registry is a simple name→backend mapping with metadata. It does NOT implement federated consensus, quorum reads, or cross-partition reconciliation. Precedence arbitration exists but is applied at evaluator level (L24-29 of precedence_engine.py: governance > security > precedence > federation > ...), not at registry lookup time. Registry entries are validated against contracts but conflicts are NOT automatically resolved.

**Scope:**
Covers single-workspace, single-node provider lookup. Does NOT cover:
- Multi-node federated registry consensus
- Provider selection across geographic regions
- Registry entry versioning conflicts
- Automatic provider failover based on capability match

**Implications for RC:**
- Provider availability is static within a workspace session
- Provider conflicts must be pre-resolved at workspace initialization
- Registry conflicts generate governance diagnostics, not automatic recovery
- Cross-region provider routing is manual (operator-defined)

---

### 5. Governance is metadata-propagated, not runtime-enforced; decisions are recorded, not applied

**Code Evidence:**
- `chorais/chord/ir/effective_builder.py` (L29-36): `GovernanceBridgeContext` and `attach_governance_metadata()` attach governance as IR metadata
- `chorais/chorais/runtime/determinism_contract.py` (L116-127): Governance context validation checks for `governanceId`, `governance_profile_id`, `governance_schema_version` but does NOT enforce policy
- `chorais/chorais/runtime/replay_contract.py` (L61-67): `GovernanceDecision` is frozen and immutable; decision.decision ∈ {allow, deny, lower, stasis}
- `chorais/chorais/runtime/admissibility.py` (L1074+): `RuntimeAdmissibilityEngine` checks governance but raises errors rather than applying dynamic policy

**What it means:**
Governance is baked into IR as metadata during compilation. At runtime, the system CHECKS that governance metadata is present and consistent, but does NOT dynamically evaluate policy. Governance decisions (allow/deny/lower/stasis) are recorded in replay chains as immutable facts, not applied as runtime gates. Policy violations raise governance errors, but policy application is not runtime-dynamic.

**Scope:**
Covers governance metadata continuity (validation that it exists and is well-formed), not policy evaluation. Governance decision recording is comprehensive but post-hoc (after execution).

**Implications for RC:**
- Governance policies must be baked into the Chord file or injected at compile time
- Runtime governance enforcement is binary (allow/deny), not fine-grained
- Policy changes require recompilation, not runtime reconfiguration
- Governance audit is complete (all decisions recorded) but policy application is static

---

### 6. Memory system is retrieval-pipeline-based, NOT cache-coherence-based

**Code Evidence:**
- `chorais/chorais/memory/backend.py` (L57-90): `MemoryBackend` protocol defines 5 methods: embed, retrieve, score, write, capabilities
- `chorais/chorais/memory/backend.py` (L92-100): `embed()` and `retrieve()` are deterministic (same input → same output); no versioning/invalidation
- `chorais/chorais/memory/pipeline.py` (implied by structure): Memory is retrieved via pipeline, not cached coherently
- `chorais/chorais/memory/backend.py` (L82-85): `write()` is idempotent (same entry written twice is a no-op), but read path does NOT check write visibility

**What it means:**
Memory is accessed through a unidirectional pipeline: query → embed → retrieve → score. There is NO cache coherence, no read-after-write guarantees, no invalidation protocol. Write operations are fire-and-forget idempotent operations. This means memory is eventually consistent; a freshly written entry may not be immediately visible to queries.

**Scope:**
Covers single-workspace, single-session memory access. Does NOT cover:
- Cross-workspace memory sharing
- Distributed memory coherence
- Write propagation timing guarantees
- Memory versioning or temporal queries

**Implications for RC:**
- Memory writes may not be immediately visible
- Queries may return stale results
- No guarantees on memory consistency across distributed personas
- Tests must account for memory pipeline lag

---

### 7. Cognition engine is entirely stubbed (NotImplementedError); it's a CONTRACT, not an implementation

**Code Evidence:**
- `chorais/cognition/engine/orchestrator.py` (L52-56): "MVP rules: No logic is implemented. All method bodies must raise NotImplementedError()."
- `chorais/cognition/behaviour/engine.py` (L19-28): Same MVP rule stated explicitly
- `chorais/cognition/consensus/engine.py` (L20-29): Consensus aggregation is NotImplementedError
- `chorais/cognition/__init__.py` (L3-10): "implementations are stubs – methods simply raise NotImplementedError"

**What it means:**
The Cognition Engine is NOT part of the executing system today. It exists as a contract (interface + data models) but has no implementation. The actual AI execution happens in the runtime loop (`chorais/chorais/runtime/runtime_loop.py`), not in cognition. Persona execution, epistemic ops, weight composition, and consensus are all stubbed pending implementation.

**Scope:**
Covers the entire cognition subsystem (behavior, consensus, epistemic ops, weights, trace, metadata propagation). Does NOT cover any actual cognitive execution.

**Implications for RC:**
- Cognition engine is NOT part of the MVP release
- Persona execution path is NOT yet cognitive (it's just IR execution)
- Any features that depend on cognition (multi-persona consensus, epistemic reasoning) are not available
- Cognition interface is frozen but implementation is deferred

---

### 8. Distributed execution is stability-envelope-based, but envelopes are contract definitions, NOT implementations

**Code Evidence:**
- `chorais/chorais/distributed/stability_envelope.py` (L1-13): Entire module is stubs (SubsystemName, EnvelopeValue, StabilityEnvelope are empty classes)
- `chorais/chorais/distributed/endpoints.py` (implied filename): Distributed endpoints exist but are not implemented
- `chorais/sutarti/engine/` (directory structure exists but files are empty/stubs)
- `chorais/chorais/runtime/distributed_determinism_scoring.py`, `distributed_consistency.py`, `distributed_hooks_v2.py`, etc.: All distributed contracts are defined, but execution paths are not wired

**What it means:**
The distributed system is architected as stability envelopes (immutable execution snapshots propagated across nodes) but the actual envelope construction, propagation, and reconciliation logic is NOT implemented. Sutarti (the distributed service layer) exists as a stub. This means the system is currently single-node/workspace-scoped.

**Scope:**
Covers distributed system DESIGN (what contracts exist), not distributed EXECUTION. Does NOT cover:
- Multi-node consensus
- Cross-partition determinism enforcement
- Distributed replay
- Envelope propagation or merging

**Implications for RC:**
- MVP is single-node/single-workspace
- Distributed execution is designed but not implemented
- Stability envelope infrastructure is contract-only
- Sutarti integration is future work

---

### 9. Error routing is graph-based but lacks dynamic recovery semantics

**Code Evidence:**
- `chord/ir/types.py` (ErrorRouteIR): Error routes are statically defined in the IR (source→target edges)
- `chorais/chorais/execution/error_router.py` (filename): Error routing exists but is implicit graph traversal
- `chorais/chorais/runtime/recovery_v2.py` (L16-26): `RecoveryEngineV2` returns a recovery PLAN (fallback providers, retry schedules) but does NOT execute it
- `chorais/chorais/runtime/policy_violation_handler.py` (implied filename): Policy violations are handled but recovery is not automatic

**What it means:**
Error routing is deterministic graph traversal (if A fails, go to B). Error routes are static IR edges, not dynamic policies. Recovery planning exists (fallback providers, retry schedules) but is returned as data, not executed. The system does NOT implement automatic failover, circuit breakers, or adaptive recovery.

**Scope:**
Covers static error routing (defined edges in the IR graph). Does NOT cover:
- Dynamic provider selection based on failure patterns
- Automatic retry with backoff
- Circuit breaker semantics
- Compensation transactions

**Implications for RC:**
- Error routes must be statically defined in the Chord file
- Recovery must be explicitly programmed (error route leads to explicit fallback)
- No automatic provider failover
- Retry/backoff is manual (via explicit recovery routes)

---

### 10. IR compilation is 5-task pipeline with explicit contract seams; effective IR is the determinism seal

**Code Evidence:**
- `chord/` directory structure: Task 1 (parsing), Task 2 (expansion), Task 3 (validation/minor_validator.py), Task 4 (effective_builder.py), Task 5 (semantic/emitter)
- `chorais/chord/ir/effective_builder.py` (L282+): `EffectiveIRBuilder` is the explicit Task 4 seam where IR becomes Effective (determinism-sealed)
- `chorais/chord/ir/validator.py` (L68-73): `IRValidationError` marks Task 3 completion; errors at this point block Task 4
- `chorais/chord/pipeline_v2/types.py` (L172-177): `CompilerPipelineV2Result` has `ir_v2`, `effective_ir_v2`, `semantic_scena_v2` as distinct stages

**What it means:**
The system implements a strict 5-stage IR compilation pipeline with explicit contract boundaries:
1. **Parse** → AST
2. **Expand** → IR (with uses/references)
3. **Validate** → Validated IR (all references resolved)
4. **Effective** → Effective IR (determinism-sealed, governance-propagated, contracts enforced)
5. **Semantic** → Executable form (for runtime)

Each stage has explicit contracts. Once IR reaches Effective stage, it is deterministically sealed; further stages cannot change semantic meaning. This is NOT a typical compiler; it's a CONTRACT-enforced pipeline.

**Scope:**
Covers the entire Chord → Runtime compilation path. Does NOT cover:
- Runtime behavioral changes (those go through recovery routes or new compilation)
- Dynamic IR mutation
- Just-in-time optimization

**Implications for RC:**
- Determinism guarantees apply ONLY to EffectiveIR and beyond
- Any semantic change requires recompilation from source
- Semantic IR is the execution ground truth
- Compilation is part of the release/deployment artifact

---

## Cross-Cutting Architectural Patterns

### Contract-First Design
Every major subsystem defines contracts BEFORE implementation:
- `chorais/chorais/runtime/determinism_contract.py`: Determinism validation contract
- `chorais/governance/runtime/canonical_runtime_continuity_contract.md`: Governance contract (WRITTEN FIRST)
- `chorais/execution/registry.py`: Registry contract (abstract base classes)
- `chorais/memory/backend.py`: Memory protocol contract
- `chorais/cognition/engine/contracts.py`: Cognition contract (NotImplementedError)

### Immutability & Frozen Dataclasses
Canonical artifacts are frozen:
- `chorais/chorais/runtime/replay_contract.py`: All replay artifacts are `@dataclass(frozen=True)`
- This makes them hashable and tamper-proof

### Explicit Contracts Over Implicit Behavior
- Registry lookup is explicit (name→backend), not implicit routing
- Error handling is explicit (error routes in IR), not implicit exception handling
- Governance is explicit metadata, not implicit runtime policy
- Recovery is explicit (returned as plan data), not automatic (executed by system)

### Metadata Propagation Over Runtime Enforcement
- Governance decisions are metadata that flows through IR → execution → replay chains
- Provider capabilities are metadata discovered upfront, not negotiated at runtime
- Identity and posture flow as immutable metadata, not runtime state

---

## What's NOT in the Codebase

1. **MCP Protocol Negotiation** — MCP exists as a thin wrapper but protocol-level schema negotiation, capability exchange, and versioning are not in the hot path
2. **Cognitive Execution** — All cognition engines are stubs (NotImplementedError)
3. **Distributed Consensus** — Stability envelopes are defined but not propagated or reconciled
4. **Dynamic Policy Application** — Governance is metadata-based, not runtime-enforced
5. **Automatic Recovery** — Recovery plans are generated but not executed by the system
6. **Cache Coherence** — Memory is eventually consistent, not coherent
7. **Multi-Workspace Sharing** — Registry, memory, and distributed systems are single-workspace scoped
8. **Runtime Determinism Enforcement** — Determinism is validated POST-execution, not enforced at runtime

---

## Summary for Release Planning

**What IS implemented:**
- Single-workspace, single-node execution engine
- Determinism validation (post-execution)
- Contract-based IR compilation with effective IR sealing
- Governance metadata propagation
- Static error routing and recovery planning
- Memory pipeline (with eventual consistency)
- Replay validation (no auto-correction)

**What IS NOT implemented:**
- Cognitive execution (entire cognition engine is stubs)
- Distributed execution (Sutarti/stability envelopes are stubs)
- MCP protocol negotiation
- Dynamic policy application
- Automatic recovery execution
- Cache-coherent memory

**Architectural Implications:**
- MVP is suitable for single-user, single-agent scenarios
- Multi-persona consensus and distributed execution require substantial future work
- Governance enforcement is design-time, not runtime
- System is audit-friendly (immutable chains) but lacks runtime adaptability
- Contract-first design means adding features requires upfront contract definition, not just code
