# Chorais-Sutarti Runtime Integration Audit

Date: 2026-06-02
Persona: Chorais-Sutarti Runtime Integration Auditor
Scope: post governance-elevation implementation
Method: static code audit with symbol/line evidence, targeted runtime-path reasoning, and theoretical multi-system comparison

## Section A - Chorais Embedding Inside Sutarti

### A.1 File/symbol delegation map

| Delegation target | Sutarti evidence | Chorais evidence | Behavior summary | Delegation status |
|---|---|---|---|---|
| Instantiate RuntimeRegistryHub | [sutarti/engine/runtime/engine.py#L878](sutarti/engine/runtime/engine.py#L878), [sutarti/engine/runtime/engine.py#L960](sutarti/engine/runtime/engine.py#L960) | [chorais/execution/hub.py#L190](chorais/execution/hub.py#L190) | Sutarti boot creates a Chorais hub and injects it into Sutarti RegistryHubRuntime. | Partial |
| Instantiate ExecutionEngine | [sutarti/engine/runtime/engine.py#L940](sutarti/engine/runtime/engine.py#L940), [sutarti/engine/runtime/engine.py#L976](sutarti/engine/runtime/engine.py#L976) | [chorais/runtime/execution_engine.py#L43](chorais/runtime/execution_engine.py#L43) | Sutarti boot creates Chorais ExecutionEngine and stores it in engine state + ExecutorRuntime. | Partial |
| Delegate persona/scena/IR local execution | [sutarti/engine/runtime/engine.py#L1250](sutarti/engine/runtime/engine.py#L1250), [sutarti/engine/runtime/engine.py#L1467](sutarti/engine/runtime/engine.py#L1467) | [chorais/runtime/execution_engine.py#L74](chorais/runtime/execution_engine.py#L74), [chorais/runtime/execution_engine.py#L88](chorais/runtime/execution_engine.py#L88) | Sutarti attempts Chorais first for persona/scena; IR path returns a local delegated stub, not a real Chorais IR execution call. | Partial |
| Delegate governance/security/compatibility to Chorais | [sutarti/engine/registry/hub.py#L212](sutarti/engine/registry/hub.py#L212), [sutarti/engine/registry/hub.py#L39](sutarti/engine/registry/hub.py#L39) | [chorais/execution/hub.py#L377](chorais/execution/hub.py#L377), [chorais/execution/hub.py#L420](chorais/execution/hub.py#L420) | Local registry claim retrieval goes through Chorais get_entry, which runs evaluator/enforcement hooks. Substrate compatibility remains Sutarti-local. | Partial |
| Delegate identity + replay sealing authority | [sutarti/engine/registry/hub.py#L224](sutarti/engine/registry/hub.py#L224), [sutarti/engine/execution/envelope_builder.py#L63](sutarti/engine/execution/envelope_builder.py#L63), [sutarti/engine/communication/envelope.py#L11](sutarti/engine/communication/envelope.py#L11) | [chorais/execution/hub.py#L1867](chorais/execution/hub.py#L1867), [chorais/execution/hub.py#L1947](chorais/execution/hub.py#L1947) | Sutarti consumes Chorais identity/replay metadata and prefers chorais_identity_hash when present. Sutarti still signs/validates with local CanonicalSigner for envelopes. | Partial |
| Delegate registry lookups to Chorais | [sutarti/engine/registry/hub.py#L39](sutarti/engine/registry/hub.py#L39), [sutarti/engine/registry/hub.py#L212](sutarti/engine/registry/hub.py#L212) | [chorais/execution/hub.py#L377](chorais/execution/hub.py#L377) | Local claim path uses Chorais get_entry; remote projection claims are still managed in Sutarti remote_projection. | Partial |
| Embed Chorais identity into envelopes | [sutarti/engine/communication/envelope.py#L45](sutarti/engine/communication/envelope.py#L45), [sutarti/engine/execution/envelope_builder.py#L65](sutarti/engine/execution/envelope_builder.py#L65) | n/a | Both communication and execution envelope builders can carry chorais_identity and chorais_identity_hash. | Partial |
| Embed Chorais replay metadata | [sutarti/engine/registry/hub.py#L225](sutarti/engine/registry/hub.py#L225), [sutarti/engine/execution/envelope_builder.py#L68](sutarti/engine/execution/envelope_builder.py#L68) | n/a | replay metadata is carried when present in input metadata/registry claim metadata. Not forced end-to-end in all paths. | Partial |
| Embed Chorais provenance metadata | [sutarti/engine/registry/hub.py#L226](sutarti/engine/registry/hub.py#L226), [sutarti/engine/execution/envelope_builder.py#L71](sutarti/engine/execution/envelope_builder.py#L71), [sutarti/engine/runtime/engine.py#L1522](sutarti/engine/runtime/engine.py#L1522) | n/a | Delegated path stamps delegated_component and optional chorais_provenance. Provenance model is mixed Sutarti+Chorais. | Partial |

### A.2 Critical observations

1. Chorais embedding is real but not absolute.
- State fields exist: [sutarti/engine/runtime/state.py#L23](sutarti/engine/runtime/state.py#L23).
- Boot wiring exists: [sutarti/engine/runtime/engine.py#L878](sutarti/engine/runtime/engine.py#L878), [sutarti/engine/runtime/engine.py#L960](sutarti/engine/runtime/engine.py#L960), [sutarti/engine/runtime/engine.py#L976](sutarti/engine/runtime/engine.py#L976).

2. Local fallback remains broad and silent.
- Delegation swallows any exception and falls back to legacy/local path: [sutarti/engine/runtime/engine.py#L1510](sutarti/engine/runtime/engine.py#L1510).
- This keeps availability, but weakens auditability and can hide delegation regressions.

3. IR delegation is not truly delegated to Chorais.
- No Chorais execute_ir surface is called.
- IR branch returns a synthetic delegated payload: [sutarti/engine/runtime/engine.py#L1502](sutarti/engine/runtime/engine.py#L1502).

4. Governance delegation is strongest at registry lookup boundary.
- get_entry path in Chorais includes evaluator/enforcement chain: [chorais/execution/hub.py#L377](chorais/execution/hub.py#L377), [chorais/execution/hub.py#L420](chorais/execution/hub.py#L420).
- Sutarti substrate safety/compatibility logic still local: [sutarti/engine/substrate/tool_runtime.py#L1](sutarti/engine/substrate/tool_runtime.py#L1), [sutarti/engine/substrate/memory_runtime.py#L1](sutarti/engine/substrate/memory_runtime.py#L1).

## Section B - Endpoint -> Distributed Runtime -> Chorais Dataflow

### B.1 Step-by-step flow and implementation match

```mermaid
flowchart TD
    A[Request enters Sutarti route] --> B[Route dispatch + global safety/verification]
    B --> C[Cluster selection via ClusterAdapter]
    C --> D[IR mapping and enrichment]
    D --> E[Attempt delegation to Chorais ExecutionEngine]
    E -->|persona/scena| F[Chorais executor path]
    E -->|ir/no delegate| G[Sutarti legacy/local execution path]
    F --> H[Build Sutarti communication envelope around delegated result]
    G --> H
    H --> I[Sign + verify envelope]
    I --> J[Optional sync/communication bridge]
    J --> K[Telemetry emit]
```

| Step | Sutarti module | Chorais module | Evidence | Match to theoretical model |
|---|---|---|---|---|
| 1. Request entering Sutarti | [sutarti/engine/runtime/engine.py#L235](sutarti/engine/runtime/engine.py#L235) | n/a | route entrypoint fanout is internal API style. | Partial |
| 2. Distributed routing | [sutarti/engine/runtime/engine.py#L235](sutarti/engine/runtime/engine.py#L235), [sutarti/engine/runtime/engine.py#L620](sutarti/engine/runtime/engine.py#L620), [sutarti/engine/runtime/engine.py#L308](sutarti/engine/runtime/engine.py#L308) | n/a | Route table includes cross-instance and sync bridges. | Partial |
| 3. Cluster selection | [sutarti/engine/runtime/engine.py#L1270](sutarti/engine/runtime/engine.py#L1270), [sutarti/cluster/adapter.py#L21](sutarti/cluster/adapter.py#L21) | n/a | Cluster node selected by Sutarti cluster adapter/runtime. | Partial |
| 4. Envelope construction | [sutarti/engine/communication/envelope.py#L34](sutarti/engine/communication/envelope.py#L34), [sutarti/engine/execution/envelope_builder.py#L14](sutarti/engine/execution/envelope_builder.py#L14) | n/a | Sutarti builds envelopes even for delegated flows. | Partial |
| 5. Distributed metadata injection | [sutarti/engine/registry/hub.py#L196](sutarti/engine/registry/hub.py#L196), [sutarti/engine/runtime/engine.py#L1526](sutarti/engine/runtime/engine.py#L1526) | n/a | lineage/privacy/conflict metadata injected in Sutarti wrapper. | Partial |
| 6. Chorais identity embedding | [sutarti/engine/communication/envelope.py#L11](sutarti/engine/communication/envelope.py#L11), [sutarti/engine/execution/envelope_builder.py#L65](sutarti/engine/execution/envelope_builder.py#L65) | n/a | chorais_identity_hash preferred when provided. | Partial |
| 7. Chorais governance pipeline invocation | [sutarti/engine/registry/hub.py#L212](sutarti/engine/registry/hub.py#L212) | [chorais/execution/hub.py#L377](chorais/execution/hub.py#L377), [chorais/execution/hub.py#L420](chorais/execution/hub.py#L420) | local lookup uses Chorais get_entry governance/evaluator hooks. | Partial |
| 8. Chorais persona/scena/IR execution | [sutarti/engine/runtime/engine.py#L1467](sutarti/engine/runtime/engine.py#L1467) | [chorais/runtime/execution_engine.py#L74](chorais/runtime/execution_engine.py#L74), [chorais/runtime/execution_engine.py#L88](chorais/runtime/execution_engine.py#L88) | persona/scena delegated; IR not delegated to a Chorais API. | Partial |
| 9. Chorais pipe/chain execution | no direct Sutarti call path found | [chorais/execution/hub.py#L1842](chorais/execution/hub.py#L1842), [chorais/execution/hub.py#L1924](chorais/execution/hub.py#L1924) | capability exists in Chorais, but Sutarti runtime path does not invoke it explicitly. | Low match |
| 10. Chorais replay sealing | [sutarti/engine/registry/hub.py#L225](sutarti/engine/registry/hub.py#L225), [sutarti/engine/execution/envelope_builder.py#L68](sutarti/engine/execution/envelope_builder.py#L68) | [chorais/execution/hub.py#L1867](chorais/execution/hub.py#L1867), [chorais/execution/hub.py#L1947](chorais/execution/hub.py#L1947) | replay metadata is consumed/propagated; no direct Sutarti call to sealing engine. | Partial |
| 11. Return path through Sutarti | [sutarti/engine/runtime/engine.py#L783](sutarti/engine/runtime/engine.py#L783) | n/a | execution result wrapped and sent via communication runtime. | Partial |
| 12. Distributed telemetry emission | [sutarti/engine/runtime/engine.py#L295](sutarti/engine/runtime/engine.py#L295), [sutarti/engine/runtime/engine.py#L1390](sutarti/engine/runtime/engine.py#L1390) | n/a | telemetry emitted on route and persona/scena operations. | Partial |

## Section C - Multi-System Scenario (System A provider, System B memory)

### C.1 Theoretical execution plan (target architecture)

1. Ingress and route intent.
- Request enters Sutarti on System A via route API.
- Route type should be execution+distributed memory dependency.

2. Registry discovery across systems.
- Query distributed projection for provider claim in System A and memory claim in System B.
- Claims must include identity hash, replay metadata, provenance, privacy policy, capabilities.

3. Deterministic cluster split.
- Build two execution loci:
  - Locus A: provider invocation and final assembly step.
  - Locus B: memory read/write operations.
- Resolve with deterministic precedence and conflict rules.

4. Envelope construction.
- Construct request envelope per hop with:
  - local Sutarti lineage block,
  - embedded chorais_identity_hash,
  - replay freshness token,
  - cross_instance_reference for all remote dependencies.

5. Delegation on each system.
- System B delegates local memory access to its local Chorais authority.
- System A delegates provider invocation and local persona/scena execution to its local Chorais authority.

6. Merge/return.
- System B returns memory outputs with replay seal and provenance.
- System A passes memory output into provider call, executes final local graph, emits merged provenance and distributed lineage.

7. Replay and audit.
- Combined execution record contains per-hop replay seals + global distributed lineage chain.

### C.2 Real implementation comparison

| Capability | Current state | Evidence | Assessment |
|---|---|---|---|
| Cross-instance route wrapper | Exists | [sutarti/engine/runtime/engine.py#L308](sutarti/engine/runtime/engine.py#L308) | Works at contract wrapper level |
| Distributed registry projection | Exists (in-memory projection + deterministic ranking) | [sutarti/engine/registry/hub.py#L147](sutarti/engine/registry/hub.py#L147), [sutarti/engine/registry/hub.py#L305](sutarti/engine/registry/hub.py#L305) | Partial, no durable/remote query protocol |
| Local Chorais authority invocation | Exists for persona/scena | [sutarti/engine/runtime/engine.py#L1467](sutarti/engine/runtime/engine.py#L1467) | Partial |
| IR execution via Chorais | Missing | [sutarti/engine/runtime/engine.py#L1502](sutarti/engine/runtime/engine.py#L1502) | Missing |
| Memory in B -> provider in A orchestration | No explicit multi-hop orchestrator | [sutarti/engine/runtime/engine.py#L620](sutarti/engine/runtime/engine.py#L620), [sutarti/engine/substrate/memory_runtime.py#L51](sutarti/engine/substrate/memory_runtime.py#L51), [sutarti/engine/substrate/tool_runtime.py#L51](sutarti/engine/substrate/tool_runtime.py#L51) | Missing |
| Chorais pipe/chain in Sutarti flow | Not wired in runtime path | [chorais/execution/hub.py#L1842](chorais/execution/hub.py#L1842), [sutarti/engine/runtime/engine.py#L722](sutarti/engine/runtime/engine.py#L722) | Missing |
| Replay sealing end-to-end across systems | Metadata carried, but no explicit distributed sealing aggregator | [sutarti/engine/execution/envelope_builder.py#L68](sutarti/engine/execution/envelope_builder.py#L68), [sutarti/engine/communication/signer.py#L23](sutarti/engine/communication/signer.py#L23) | Partial |
| Provenance merge policy | Basic local lineage/provenance stamps | [sutarti/engine/runtime/engine.py#L1522](sutarti/engine/runtime/engine.py#L1522), [sutarti/engine/registry/hub.py#L190](sutarti/engine/registry/hub.py#L190) | Partial |

### C.3 What requires new tranches

1. Distributed execution planner for split-locus runs (A provider + B memory).
2. Remote memory materialization protocol with deterministic cache/consistency policy.
3. Cross-instance replay-seal aggregation and verification contract.
4. Explicit IR-to-Chorais execution delegation contract.
5. Sutarti path to call Chorais pipe/chain execution where applicable.

## Section D - Gap Analysis

| Gap | Evidence | Severity | Recommended fix | New tranche |
|---|---|---|---|---|
| Delegation exception swallowing masks failures | [sutarti/engine/runtime/engine.py#L1510](sutarti/engine/runtime/engine.py#L1510) | High | Emit structured delegation failure diagnostic and fail-closed behind feature flag for strict mode. | Yes |
| IR delegation is synthetic, not real | [sutarti/engine/runtime/engine.py#L1502](sutarti/engine/runtime/engine.py#L1502) | High | Introduce canonical IR delegation interface into Chorais or translate IR to supported Chorais surfaces deterministically. | Yes |
| Governance delegation incomplete in substrate layer | [sutarti/engine/substrate/tool_runtime.py#L1](sutarti/engine/substrate/tool_runtime.py#L1), [sutarti/engine/substrate/memory_runtime.py#L1](sutarti/engine/substrate/memory_runtime.py#L1) | High | Route substrate policy checks through Chorais governance adapters or shared governance contract package. | Yes |
| Identity propagation not guaranteed end-to-end | [sutarti/engine/execution/envelope_builder.py#L63](sutarti/engine/execution/envelope_builder.py#L63) | Medium | Make chorais_identity mandatory for delegated runs; reject delegated envelopes missing identity contract. | Yes |
| Replay sealing is metadata-first, not enforcement-first | [sutarti/engine/execution/envelope_builder.py#L68](sutarti/engine/execution/envelope_builder.py#L68), [sutarti/engine/communication/signer.py#L23](sutarti/engine/communication/signer.py#L23) | High | Add replay-seal verification phase with per-hop and aggregate checks before accepting cross-instance execution. | Yes |
| Registry projection lacks transport-backed distributed query semantics | [sutarti/engine/registry/hub.py#L305](sutarti/engine/registry/hub.py#L305), [sutarti/engine/sync/sync_engine.py#L21](sutarti/engine/sync/sync_engine.py#L21) | Medium | Add canonical query/pull API with conflict proof payloads and snapshot versioning. | Yes |
| Conflict resolution policy is simplistic rank/version sort | [sutarti/engine/registry/hub.py#L292](sutarti/engine/registry/hub.py#L292) | Medium | Extend to policy-driven conflict classes (identity/governance/privacy) and include deterministic tie-break proofs. | Yes |
| Distributed privacy policy is shallow owner/mode check | [sutarti/engine/registry/hub.py#L270](sutarti/engine/registry/hub.py#L270) | Medium | Implement privacy-mode matrix with explicit exported scopes and redaction profiles. | Yes |
| Multi-system memory/provider orchestration missing | [sutarti/engine/runtime/engine.py#L722](sutarti/engine/runtime/engine.py#L722), [sutarti/engine/runtime/engine.py#L780](sutarti/engine/runtime/engine.py#L780) | High | Create distributed execution graph planner with remote dependency edges and staged execution envelopes. | Yes |
| Envelope correctness split between Sutarti and Chorais hashes | [sutarti/engine/communication/envelope.py#L11](sutarti/engine/communication/envelope.py#L11), [sutarti/engine/communication/signer.py#L23](sutarti/engine/communication/signer.py#L23) | Medium | Define canonical authority-of-hash precedence and verify signer hash compatibility with chorais_identity_hash semantics. | Yes |
| Execution-path inconsistency between delegated and fallback modes | [sutarti/engine/runtime/engine.py#L1298](sutarti/engine/runtime/engine.py#L1298), [sutarti/engine/runtime/engine.py#L1467](sutarti/engine/runtime/engine.py#L1467) | Medium | Add parity contract tests and unified post-processing pipeline for both paths. | Yes |
| Remaining duplication across Sutarti/Chorais registries/envelopes | [sutarti/engine/registry/hub.py#L147](sutarti/engine/registry/hub.py#L147), [sutarti/engine/execution/envelope_builder.py#L14](sutarti/engine/execution/envelope_builder.py#L14) | Medium | Consolidate into shared delegation SDK with strict interface and deprecate duplicated canonicalization code. | Yes |

## Section E - Architectural Scorecard (0-5)

| Domain | Score | Justification |
|---|---:|---|
| Local execution delegation correctness | 3.5 | Persona/scena delegation exists, but exception swallowing and IR non-delegation reduce correctness confidence. |
| Governance delegation correctness | 2.5 | Registry path delegates to Chorais governance hooks; substrate and several runtime checks remain local Sutarti implementations. |
| Identity elevation correctness | 3.0 | chorais_identity_hash preference is implemented, but not enforced as mandatory in delegated execution. |
| Replay sealing correctness | 2.0 | replay metadata propagation exists; authoritative distributed replay sealing/aggregation enforcement is missing. |
| Registry projection correctness | 3.0 | Deterministic local+remote candidate selection exists; distributed query/snapshot rigor remains limited. |
| Distributed routing correctness | 3.0 | Route fanout and cross-instance wrappers are present; true multi-system execution planning remains absent. |
| Distributed envelope correctness | 3.0 | Envelope builders/signers are deterministic, but authority semantics between local hash and Chorais hash are mixed. |
| Distributed metadata correctness | 3.0 | lineage/privacy/conflict blocks exist, but policy depth and proof structures are shallow. |
| Multi-system orchestration correctness | 1.5 | No explicit end-to-end orchestration for split memory/provider across systems with delegated local Chorais execution. |

Overall score (unweighted): 2.8 / 5

## Section F - Next Tranche Recommendations

### F.1 Immediate tranches (must follow now)

1. Tranche: Strict Delegation Enforcement
- Goal: no silent fallback on delegation failures.
- Unblocks: correctness guarantees for all higher packs.

2. Tranche: IR Delegation Contract
- Goal: real Chorais-backed IR execution path.
- Unblocks: Pipes/Chains alignment and IR governance parity.

3. Tranche: Distributed Split-Locus Orchestrator
- Goal: provider in A + memory in B execution graph with deterministic staging.
- Unblocks: Provider Pack v2, Memory Pack v2.

4. Tranche: Replay Seal Aggregation
- Goal: per-hop + aggregate cross-instance replay seals and verifier.
- Unblocks: governance compliance for cross-instance execution.

### F.2 Optional tranches

1. Tranche: Advanced Privacy Matrix
- Policy-rich privacy/redaction profiles and export scopes.

2. Tranche: Conflict Proof Artifacts
- Deterministic tie-break records and conflict audit payloads.

### F.3 Pack unblock mapping

| Pack | Blocking tranches |
|---|---|
| Provider Pack v2 | Strict Delegation Enforcement, Distributed Split-Locus Orchestrator, Replay Seal Aggregation |
| Memory Pack v2 | Distributed Split-Locus Orchestrator, Replay Seal Aggregation, Advanced Privacy Matrix |
| Pipes Pack v2 | IR Delegation Contract, Explicit Sutarti->Chorais pipe invocation path |
| Chains Pack v2 | IR Delegation Contract, Explicit Sutarti->Chorais chain invocation path, Conflict Proof Artifacts |

## Final Summary

The governance-elevation implementation establishes a real Chorais embedding inside Sutarti, but it is best characterized as a hybrid boundary, not full delegation. Core boot wiring and local claim delegation are in place, and delegated persona/scena execution exists. However, the implementation still contains high-impact gaps: silent fallback behavior, non-authoritative IR delegation, incomplete substrate-governance delegation, and no robust multi-system split-locus orchestration for provider/memory distribution. The codebase is directionally correct and materially improved, but not yet equivalent to the full theoretical model for distributed authoritative Chorais execution under Sutarti orchestration.
