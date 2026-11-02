# Mesh Federation Readiness Review

## 1. Review identity and scope

- **Programme:** Chorais Strategic Review Programme.
- **Commission:** Burn Batch 04, Runtime Neutrality and Mesh Federation Reality Review.
- **Pass:** 5, Mesh Federation Readiness Review.
- **Question:** What exists today that supports heterogeneous runtimes?
- **Date:** 2026-10-31.
- **Repository baseline:** `bdf56e9`, with existing working-tree changes preserved.
- **Status:** Technical review evidence, not an authority act, readiness approval, programme commission, implementation proposal, or roadmap.
- **Execution environment:** Repository virtual environment, Python 3.12.3.

This pass assesses envelopes, execution identity, governance, replay artefacts, capability declarations, routing contracts and runtime identity. It asks whether Python Runtime A, Rust Runtime B and Go Runtime C could participate in one Chorais mesh without treating architectural intent, node labels or HTTP availability as execution proof.

Burn Batches 01-03 remain accepted contextual evidence. Their conclusions are neither repeated nor reinterpreted. Burn Batch 04 [Pass 1](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md), [Pass 2](PYTHON-COUPLING-AUDIT.md), [Pass 3](EFFECTIVEIR-PORTABILITY-REVIEW.md) and [Pass 4](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md) supply contract, coupling, portability and determinism boundaries.

Throughout:

- **Supported:** The particular contract, implementation, recorded evidence or bounded local execution is directly evidenced. The kind of support is stated.
- **Inferred:** A consequence or possibility suggested by the evidenced mechanism, without independent implementation or complete execution proof.
- **Unsupported:** Not established by the reviewed evidence; not a claim of impossibility.

The distinctions in this report are analytical descriptions of existing surfaces. They do not establish new governance categories, authority, assignments or future obligations.

## 2. Executive determination

**Supported:** Chorais has meaningful federation preparation and local execution-related machinery:

- JSON-shaped presence, topology, capability, provenance and policy records.
- Canonical communication serialization, signed-envelope verification and dictionary reconstruction.
- Deterministic topology/routing rules and explicit capability rejection.
- Local federation/admissibility, locality, trust, precedence and replay-permission checks.
- HTTP-facing runtime control, registry exchange and generic peer forwarding.
- Recorded governed remote-provider execution and governed cluster-actor results.

These are more than architectural prose. Eight bounded probe groups and eight focused suites, **77 passed in 1.34 seconds**, provide new local Python evidence.

**Supported limits:** The reviewed mechanisms do not compose into demonstrated heterogeneous runtime execution:

- `join_mesh` records a peer without contacting it and copies the local runtime version into that record.
- Sutarti's `RemoteTransport` is an in-memory Python-object inbox; its name and attestation metadata do not establish a deployed network channel.
- The inspected cluster execution runtime returns routing/scheduling/envelope context, not remote node execution outcomes.
- A separate distributed-cluster bridge helper explicitly simulates output.
- The distributed service's remote-execution route validates a cross-instance claim and returns acceptance; this is not execution of received EffectiveIR.
- Runtime, communication, execution-envelope, provider and IR version fields have different scopes. No complete cross-runtime semantic compatibility negotiation is demonstrated.

**Inferred:** A non-Python implementation could reproduce some data/communication/routing mechanisms. The inspected data boundaries do not universally require a participant to identify itself as Python.

**Unsupported:** An operational mesh in which independently implemented Python, Rust and Go runtimes execute compatible EffectiveIR, apply equivalent governance, exchange complete replay material and reproduce compatible outcomes.

**Overall:** Federation contracts and partial implementation seams exist. Complete heterogeneous execution-federation readiness remains unestablished.

## 3. Federation is not one interchangeable concept

| Existing surface | Evidenced meaning | What it does not establish |
|---|---|---|
| Registry federation readiness | Source metadata, trust, precedence, provenance and future-distribution constraints. | A deployed registry network or foreign-runtime execution protocol. |
| Resource federation | Ratified exchange/visibility of observations, with freshness and integrity boundaries. | Guaranteed current state, architectural truth or execution compatibility. |
| Presence/membership | Node/instance/mode/version/endpoint/capability records. | Contacted, authenticated, compatible or executing peers. |
| Communication envelope | Canonical payload, metadata, provenance, logical time and signatures. | Executable EffectiveIR semantics or complete runtime admission. |
| Cluster actor | Recorded membership, ranking, selection and delegated actor output. | Multiple machine hosts or multiple runtime implementations. |
| Cluster topology/routing | Node roles, capabilities, constraints, hashes and selection strategies. | Remote dispatch completion or compatibility of full IR semantics. |
| HTTP control/proxy | Requests can be forwarded to an endpoint and JSON responses returned. | Negotiated runtime semantics, deterministic results or portable replay. |
| Remote provider | A governed provider request crosses a real service boundary in recorded evidence. | That service is a Chorais runtime executing EffectiveIR. |
| Distributed simulation | Local propagation, scheduling or output construction with distributed-shaped metadata. | Actual network participation or independent execution. |

**Supported:** These meanings coexist. They are not automatically contradictions, and incomplete future-facing surfaces are not automatically architectural defects.

## 4. Authority and historical interpretation

| Source | Evidenced posture | Boundary preserved |
|---|---|---|
| [ADR-0008](../../adr/0008-federation-readiness-contract.md) | Header says Proposed; explicitly contract-only readiness, with federation protocol separate/deferred. | Not silently promoted into a ratified operational federation protocol. |
| [ADR-0046](../../adr/0046-federation-readiness-contract.md) | Superseded archive consolidated into ADR-0008. | Not counted as a second independent active contract. |
| [ADR-0047](../../adr/0047-federation-metadata-model.md), [ADR-0048](../../adr/0048-federation-trust-model.md), [ADR-0051](../../adr/0051-federation-governance-semantics.md), [ADR-0052](../../adr/0052-federation-invariants.md) | Headers say Accepted; specify deterministic metadata, trust boundaries and non-bypass of local governance/security/precedence. | Contract status is recorded as written, not upgraded to foreign-runtime implementation certification. |
| Ratified [ADR-0097](../../adr/ADR-0097-registryhub-architectural-role.md) | RegistryHub is a composite local resolution substrate and convergence target; not a discovery surface or a registry of registries. | A distributed tier or presence system does not redefine the hub's accepted role or settle its reserved definitive-entrypoint status. |
| Ratified [ADR-0100](../../adr/ADR-0100-architectural-identity-model.md) | Layered identity is intentional; identity forms are not interchangeable. | Participant, execution, envelope and provider identifiers are not collapsed into one universal identity. |
| Ratified [ADR-0103](../../adr/ADR-0103-resource-architecture.md) | Resource federation exchanges observations. Federated evaluation uses latest advertised observations: Most Recently Known State, not Guaranteed Current State. | Visibility and freshness are not trust, transport integrity or execution compatibility. |
| Ratified [ADR-0105](../../adr/ADR-0105-provenance-trust-integrity.md) | Provenance, trust, integrity and governance consequences are separated; findings must be auditable and evidence-consuming. | A signed observation is not automatically trusted or execution-admissible. No new authority is created here. |
| Ratified [ADR-0096](../../adr/ADR-0096-deterministic-selection-identity-freeze.md) and Pass 4 | Selection/freeze/replay baseline has bounded acceptance and comparison scopes. | Neither mesh metadata nor replay approval supplies independent-runtime determinism proof. |
| Accepted review authority records: [Batch 01](../architectural-evidence-review-2026/BURN-BATCH-01-AUTHORITY-FINDINGS.md), [Batch 02](../adoption-and-discoverability-review-2026/ADOPTION-AUTHORITY-FINDINGS.md), [Batch 03](../documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-AUTHORITY-FINDINGS.md) | Historical architectural, repository and audience findings remain accepted. | They are context, not substitutes for the mesh implementation evidence required by this commission. |

## 5. Concrete repository evidence catalogue

| ID | Actual repository evidence | What it establishes |
|---|---|---|
| MF-E01 | [ADR-0008](../../adr/0008-federation-readiness-contract.md), [superseded ADR-0046](../../adr/0046-federation-readiness-contract.md) | Explicit contract-only/proposed and supersession boundaries. |
| MF-E02 | [ADR-0047](../../adr/0047-federation-metadata-model.md), [ADR-0048](../../adr/0048-federation-trust-model.md), [ADR-0051](../../adr/0051-federation-governance-semantics.md), [ADR-0052](../../adr/0052-federation-invariants.md) | Recorded federation metadata/trust/governance/invariant constraints. |
| MF-E03 | [ADR-0097](../../adr/ADR-0097-registryhub-architectural-role.md) | Ratified local hub role and non-discovery boundary. |
| MF-E04 | [ADR-0103](../../adr/ADR-0103-resource-architecture.md) | Sections 11.2-11.6: observation exchange, staleness and transport integrity separation. |
| MF-E05 | [ADR-0105](../../adr/ADR-0105-provenance-trust-integrity.md) | Normative separation of trust, integrity, provenance and governance consequences. |
| MF-E06 | [Sutarti runtime core](../../../sutarti/runtime/core.py:55) | Presence records; `join_mesh` local peer construction; execution via the local Python Chord bootstrap. |
| MF-E07 | [Sutarti web API](../../../sutarti/web/api.py:120), [CLI HTTP client](../../../sutarti/cli/client.py) | HTTP-facing execution/registry/presence endpoints and generic peer proxy. |
| MF-E08 | [communication envelope](../../../sutarti/engine/communication/envelope.py) | Versioned mapping fields, logical timing, identity delegation and envelope projection. |
| MF-E09 | [communication serializer](../../../sutarti/engine/communication/serializer.py) | Canonical JSON bytes, NFKC/newline/scalar normalization and unsupported-value rejection. |
| MF-E10 | [signer](../../../sutarti/engine/communication/signer.py), [verifier](../../../sutarti/engine/communication/verifier.py) | Signature/hash/freshness/correlation verification and dictionary-to-envelope reconstruction. |
| MF-E11 | [communication transport](../../../sutarti/engine/communication/transport.py:112) | Typed Python-object queues, remote metadata/attestation checks, no socket send in these adapters. |
| MF-E12 | [distributed service](../../../sutarti/engine/distributed_service/service.py) | Signed request routing, hooks, local lifecycle/bindings and remote-execution claim route. |
| MF-E13 | [engine cross-instance routing](../../../sutarti/engine/runtime/engine.py:310), [engine config](../../../sutarti/engine/runtime/config.py) | Identity/version guards, claim acceptance, default loopback machinery and delegation posture. |
| MF-E14 | [execution claim verifier](../../../sutarti/engine/execution/executor.py:159) | Required remote-claim fields, envelope verification, execution-ID/version/capability/lane/privacy checks. |
| MF-E15 | [topology](../../../sutarti/cluster/topology.py), [node schema](../../../sutarti/cluster/node_schema.py) | Data-shaped node/graph contracts, canonical hashes, reachability and constraints. |
| MF-E16 | [cluster router](../../../sutarti/cluster/routing.py), [safety](../../../sutarti/cluster/safety.py), [verification](../../../sutarti/cluster/verification.py) | Deterministic strategy/role selection, request validation and advertised capability checks. |
| MF-E17 | [cluster execution runtime](../../../sutarti/cluster/execution_runtime.py), [execution-envelope builder](../../../sutarti/cluster/execution_envelopes.py) | Scheduling/dispatch/failover/retry context and hashed cluster envelope construction. |
| MF-E18 | [federation metadata bridge](../../../chorais/execution/federation_metadata_bridge.py) | Local canonical federation projection plus separate distributed context/posture helpers. |
| MF-E19 | [registry federation readiness contract](../../../chorais/execution/registry_federation_readiness_contract.py) | Remote/federated source model, trust/policy/provenance schema, canonical payload and validation interfaces. |
| MF-E20 | [federation evaluator](../../../chorais/execution/evaluators/federation.py) | Locality, trust, workspace, precedence, ingestion and replay-permission checks. |
| MF-E21 | [distributed registry tier](../../../sutarti/registry/distributed.py) | Local export/import/snapshot/merge and governance-aware data preparation. |
| MF-E22 | [distributed routing](../../../chorais/runtime/distributed_routing.py), [envelope propagation](../../../chorais/runtime/distributed_envelope_propagation.py) | Routing/provenance/propagation records; local transformation/collection and timestamp/hash scopes. |
| MF-E23 | [distributed scheduler](../../../chorais/runtime/distributed_scheduler.py:263), [distributed bridge helper](../../../chorais/execution/sutarti_bridge.py:301) | Explicit simulated routing-step success and simulated cluster outputs. |
| MF-E24 | [substrate compatibility](../../../sutarti/engine/substrate/compatibility.py) | Separate tool/memory provider version, capability and metadata checks; not one universal runtime ABI. |
| MF-E25 | [production provider transport](../../../chorais/providers/ollama_runtime_transport.py), [recorded N1 evidence](../../../tests/results/HITL-3/Batch-N/n1-production-transport-evidence.json) | Real HTTP provider implementation and historical live-provider result with stated scope. |
| MF-E26 | [recorded governed cluster-actor result](../../../tests/results/HITL-3/Batch-O/materialisations/o7-cluster-executions/envelope_wins_positive.json) | Recorded declared membership, ranking, actor dispatch, governance and identity echo; not a foreign-runtime execution record. |
| MF-E27 | [mesh guide](../../guides/mesh-configuration.md), [RET-1 map](../../../.fugue/history/ECOS-ecosystem-expansion/ECOS-A/RET1-POST-RETIREMENT-MAP.md) | Workflow intent and retained-versus-retired source context, not substituted execution evidence. |
| MF-E28 | [Pass 1](RUNTIME-SUBSTITUTABILITY-ASSESSMENT.md), [Pass 2](PYTHON-COUPLING-AUDIT.md), [Pass 3](EFFECTIVEIR-PORTABILITY-REVIEW.md), [Pass 4](CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md) | Previously established portability, Python semantics, replay input addressing, canonical families and determinism limits. |

Repository source screening for `.rs`, `.go`, `.cs` and `.wasm` files returned no matches. **Supported:** No foreign implementation was found through that screening or executed here. **Unsupported:** A universal claim about implementations outside the repository, generated elsewhere or not captured by that search.

## 6. Required seven-area readiness register

| ID | Area | Supported today | Inferred possibility | Unsupported stronger claim |
|---|---|---|---|---|
| MF-R01 | Envelopes | Mapping fields, canonical bytes, signed verification/reconstruction, scoped cluster/execution records. MF-E08-E11/E17; M03/M04. | Independent implementations could reproduce a specifically defined message family. | One complete EffectiveIR execution/response protocol shared by heterogeneous runtimes. |
| MF-R02 | Execution identity | Identity/hash/provenance fields, execution-ID claim matching, logical timing and historical identity echo. MF-E08/E14/E26/E28. | Recorded identities could be carried across a language boundary with matching derivation/encoding rules. | Cross-runtime identity equivalence, globally unique fallback communication IDs or shared execution lifecycle. |
| MF-R03 | Governance | Local federation policy, locality/trust/workspace/precedence/replay checks; ratified non-bypass/integrity constraints. MF-E02-E05/E18-E20; M05; tests. | An independent participant could implement compatible evaluation if complete inputs/rules agree. | Independently executed evaluator equivalence or admission proven by presence/signature alone. |
| MF-R04 | Replay artefacts | Provenance/logical counters, signed freshness material, local snapshots and prior replay mechanisms. MF-E10/E21/E22/E28. | Some records are representable and could be consumed independently. | Complete runtime-independent replay, state transfer, distributed recovery or equal outcomes. |
| MF-R05 | Capability declarations | Presence strings, node capabilities, constraints and explicit IR-capability rejection. MF-E06/E15/E16/E24; M01/M02. | Data-level capability advertisements need not intrinsically encode Python class identity. | Capability claims certify supported IR semantics, compatible governance or actual node execution. |
| MF-R06 | Routing contracts | Deterministic topology/role/hash strategies, reachability validation, generic HTTP forwarding and request/claim routes. MF-E07/E12-E17; M02/M07. | Non-Python clients or implementations could reproduce bounded routing/message rules. | Successful remote dispatch, execution completion, failover or heterogeneous scheduling from routing context alone. |
| MF-R07 | Runtime identity | Node/instance/mode/mesh/endpoint/version fields and cross-instance identity/claim checks. MF-E06/E13/E14; M01/M08. | Runtime implementation identity could be separate from logical participant identity. | Negotiated complete semantic runtime profile, foreign implementation certification or verified mesh membership. |

## 7. Mechanism boundaries

### 7.1 Envelopes and communication

**Supported:** A signed public communication envelope can be serialized to canonical JSON, deserialized to a mapping, reconstructed and verified by the actual implementation. M03 demonstrates this. This falsifies the stronger claim that there is no data-shaped communication boundary.

**Supported:** Communication version validation accepts the declared `1.0` family and rejects the M08 `99.0` envelope. Signature, provenance, logical-time and freshness material exists; malformed/tampered messages are exercised by the existing suites.

**Supported limits:** Communication canonicalization has its own NFKC, newline and numeric rules. As established in Pass 2, non-integral floating values can become decimal strings. It is not the CIR or replay canonical family reviewed in Passes 3-4. Being JSON-shaped does not prove semantics-preserving EffectiveIR handoff or identical digest material.

**Supported:** The included loopback/remote adapters require CommunicationEnvelope objects and use local inbox lists. M04 sends and receives the same Python object and explicitly rejects serialized bytes. Other adapters are possible, but these adapters do not demonstrate a real network transport. The engine defaults to a loopback transport; the distributed service's remote-labelled binding is not itself a socket listener.

**Unsupported:** Deployed cross-language signature/key/freshness interoperability or message-to-EffectiveIR execution conformance.

### 7.2 Presence and identity

**Supported:** RuntimePresence carries node ID, instance ID, mode, health, runtime version, mesh ID, endpoint, heartbeat and sorted capabilities. M01 confirms JSON representation and local membership construction.

`join_mesh` explicitly records peers rather than performing an HTTP call. The peer's health is unknown; its version is copied from the local runtime. M01 constructs two reserved invalid-host peers and obtains a three-member local set. This is a membership-record result, not peer reachability or authentication.

**Supported identity boundary:** When no Chorais identity hash is supplied, communication envelope ID derives from a prefix of hex-encoded canonical bytes, not the full content SHA-256 used by the signer. M04's two distinct valid payloads share `env-7b22656e76656c6f70655f76`, while their signed content claim hashes differ.

This does not establish a cryptographic collision, defeat verification, or contradict every identity domain. It establishes that this fallback ID is not proven unique content identity and must not be confused with execution identity or signature/hash equality.

**Unsupported:** Verified foreign-runtime membership, a complete runtime compatibility profile, or agreement on all cross-runtime identity derivations. Pass 4's Python-text invocation seed remains relevant.

### 7.3 Topology, capabilities and routing

**Supported:** The topology model validates graph shape/reachability, roles, deterministic constraints, metadata and canonical hashes. The router checks advertised execution capabilities after deterministic selection. M02 selects a worker carrying the metadata label Rust and rejects the same role when its IR capability is removed.

The initial M02 graph was rejected because the added third node was unreachable. Adding the missing edge corrected the probe fixture; no repository implementation was changed. This rejected attempt is positive evidence of structural validation, not a product defect.

**Supported limit:** Python/Rust/Go in M02 are metadata labels inside one Python process, not independent runtimes. Advertised `execute_ir` and `deterministic_only` are declarations, not proof of compatible EffectiveIR/predicate/state/governance semantics.

The cluster execution runtime computes scheduling, dispatch, load balancing, failover/retry plans and a hashed envelope, then returns context. The inspected method does not invoke a selected node's network endpoint or return program outputs. M02's result is interpreted at that scope.

**Unsupported:** Promoting node selection or a retry/failover plan into evidence of remote execution completion.

### 7.4 HTTP control and recorded real crossings

**Supported implementation:** The web API and CLI contain HTTP requests, including a peer proxy that forwards GET/POST requests through httpx. M07 exercises the real ASGI handler using a mocked HTTP transport, verifying method, target path, body and returned JSON.

The execution API carries `chord_file`, persona/scenario and query fields. The runtime execution helper calls the local Python Chord bootstrap for an available file. This is not an ingress contract for a foreign node to consume full executable EffectiveIR independently.

**Supported recorded evidence:** The N1 production transport artefact records one live governed remote-provider test passing in 51.27 seconds, alongside stated deterministic/dark/regression results and limitations. The production transport performs HTTP POST to a provider API. This pass does not repeat that live call or reinterpret its authority.

The governed Batch O cluster-actor record separately preserves membership/ranking, delegated response, governance evaluation and identity echo. Its recorded actor-level result is not upgraded to a machine-mesh or foreign-runtime certificate.

**Unsupported:** "All networking is simulated" would be too strong. Equally Unsupported is "HTTP forwarding or remote provider execution establishes a heterogeneous Chorais execution mesh." A non-Python HTTP client would not, by being a client, become a replacement runtime.

### 7.5 Cross-instance claims versus runtime execution

**Supported:** DistributedEngineService receives object/dictionary requests, verifies signed communication context and routes through local Python engine methods. The remote-execution payload requires a local envelope and remote claim.

The engine's `remote_execution_envelope` route calls the execution claim verifier and returns `{"status": "accepted"}`. Inspection of the verifier establishes checks for required claim fields, instance identity, compatible execution-envelope version, envelope integrity, matching execution ID, execute capability, lane and privacy.

This is substantive cross-instance acceptance machinery. It is not execution of a received EffectiveIR program. Stronger claims would conflate verification of an execution claim with program execution.

**Supported version distinction:** M08's outer engine version-format guard accepts `1.0`, `99.0` and `words.words`, rejecting a string without dotted form. That particular guard does not establish semantic compatibility. The inner execution claim verifier separately parses version material and compares major/minor compatibility; tool/memory substrate checks use their own version/capability rules. The outer probe is not evidence that all these inner checks accept those strings.

**Supported local execution qualification:** Sutarti's local delegation builds Python IR objects and calls an available Chorais execution engine. EngineConfig defaults to permissive delegation in this surface; explicit strict mode rejects a missing engine. Tests preserve both behaviors. This is not a conclusion that all Chorais governance or all execution entrypoints are permissive.

**Unsupported:** A unified foreign-runtime admission/semantic compatibility negotiation across all these version, identity, capability and execution surfaces.

### 7.6 Governance, observations and registry exchange

**Supported:** Local federation models/evaluators represent remote sources, trust boundaries, locality, workspace, precedence and replay permissions. M05's distributed-context helper permits a sufficiently trusted restricted remote context and blocks a hardened remote context.

The canonical metadata bridge deliberately projects a local federation boundary. M05 passes a context boundary named remote and still receives a local projection. A separate distributed context helper carries remote/posture information. These are different scopes, not proof of one universal metadata representation or an automatic architectural contradiction.

The distributed registry tier implements local snapshot/import/export/merge preparation and governance-aware filtering. The HTTP API can expose or receive registry mappings. Neither local merge calls nor a serialized snapshot demonstrates independently synchronized, governed foreign runtimes.

The ratified resource model requires honest treatment of stale advertised observations. Signature verification, a capability claim and an observation are not substitutes for trust or admission. The reviewed mechanisms do not demonstrate a complete execution path combining all those distinctions across independent nodes.

**Unsupported:** A full heterogeneous evaluator, freshness, trust, precedence and admission equivalence result.

### 7.7 Replay, propagation and explicit simulations

**Supported:** Replay-related provenance, counters, snapshots, hashes and permissions exist. Their meaning remains bounded by prior passes: canonical families differ; complete executable IR is distinct from governance projections; replay RGE addressing can omit policy material; approval is not exact equivalence.

Distributed propagation/routing helpers construct local records and carry timestamp/hash material. Those records are not, without execution evidence, portable causal state transfer or cross-runtime recovery.

**Supported explicit simulations:**

- The scheduler's routing-step helper sleeps to simulate latency and returns simulated success.
- The distributed-cluster bridge explicitly constructs simulated node outputs from the supplied input.
- M06 reproduces that bridge result with an empty subsystem mapping and a manually marked initialized wrapper: a deterministic signature accompanies simulated output, not independent node execution.

M06's setup is an isolated reproduction of the existing test pattern, not valid deployed initialization or a runtime-substitution claim. These observations do not negate other real Python execution or recorded provider crossings.

**Unsupported:** Cross-runtime replay execution, distributed failure recovery, state convergence or equal outcomes from these local records/simulations.

## 8. Python A, Rust B and Go C participation assessment

| Participation question | Python Runtime A | Rust Runtime B | Go Runtime C | Determination |
|---|---|---|---|---|
| Can a labelled participant record exist? | Actual Python record constructors. | Rust label represented locally in M02. | Go label represented locally in M02. | **Supported** representation; labels are not implementations. |
| Can canonical JSON messages be represented? | Actual serializer/reconstructor verified in M03. | **Inferred** independently reproducible data rules. | **Inferred** independently reproducible data rules. | No foreign serializer/crypto conformance executed. |
| Can a node advertise an execution capability and be routed? | Actual local router/capability checks. | Labelled worker selected locally in M02. | Labelled secondary represented locally. | **Supported** local declaration/routing, not foreign execution. |
| Can HTTP requests be forwarded? | Actual implementation; mocked-handler execution in M07. | **Inferred** participation as a compatible endpoint/client. | **Inferred** participation as a compatible endpoint/client. | Generic HTTP does not establish runtime semantics. |
| Can the participant execute EffectiveIR independently? | Retained Python mechanisms evidenced by prior passes; no new full source execution here. | **Unsupported.** | **Unsupported.** | No second executor or complete independent conformance result. |
| Can governance, identity and replay agree? | Bounded local mechanisms and tests. | **Unsupported** complete equivalence. | **Unsupported** complete equivalence. | Required semantic/input/identity boundaries remain unresolved by evidence. |
| Have all three participated in one execution mesh? | No such joint execution demonstrated. | No implementation executed. | No implementation executed. | **Unsupported.** |

**Answer to theoretical participation:** Bounded data/control-plane participation is **Inferred** as architecturally possible. The reviewed contracts do not prove an inherent universal ban on non-Python participants. However, a theoretically complete heterogeneous execution mesh is **not established** merely by those seams: executable semantics, compatibility, governance, replay and outcome agreement remain required but unproven.

This is an evidence boundary, not a design proposal or a declaration that federation is impossible.

## 9. Executed falsification probes

Eight bounded groups imported actual repository implementations. No foreign runtime, server listener, live provider or remote network was used. M07 explicitly used ASGI and mocked HTTP transport.

| Probe | Operation | Observed result | Limit |
|---|---|---|---|
| M01 | Build mesh-mode runtime, JSON-round-trip presence, join two reserved invalid-host peers. | Three locally recorded members; peer health unknown; both peer versions copied as `1.0.0`; capabilities sorted. | No discovery/contact/authentication or foreign runtime. |
| M02 | Extend committed topology fixture with Python/Rust/Go labels; connect third node; role-weighted IR routing; remove worker IR capability. | Rust-labelled worker selected; routing context/envelopes returned; missing capability fails `E-SUT-CLUSTER-SAFETY-COMPAT`. Initial disconnected fixture failed reachability before correction. | One Python process; labels and context are not independent execution. |
| M03 | Build/sign public communication message; canonical JSON encode/decode; verify reconstructed dictionary envelope. | Canonical messages equal after verification; 1175 bytes in this probe; envelope version `1.0`. | Local key/serializer/verifier environment, no cross-language crypto or network. |
| M04 | Remote adapter send/receive; send serialized bytes; compare two distinct signed payloads' fallback IDs. | Same Python object returned from queue; bytes rejected with `E-SUT-SAFE-COMM-TRANSPORT`; fallback IDs equal while content claim hashes differ. | Not a cryptographic collision or full transport/replay failure. |
| M05 | Local federation projection with remote-named context boundary; restricted/hardened remote distributed contexts at trust rank 5. | Projection remains local; restricted remote allowed; hardened remote blocked with explicit warning. | Separate local policy/helper domains, not independently evaluated federation. |
| M06 | Existing bridge-test setup: empty subsystem mapping and initialized wrapper, three node labels and input payload. | Simulated `_cluster_id`/`_result` output and 64-character determinism signature. | Test-pattern reproduction, not proper deployment or executed nodes. |
| M07 | Real proxy ASGI handler with mocked outbound HTTP; POST execution request body to peer endpoint. | Target method/path/body preserved; returned synthetic JSON response. | No socket, actual peer program, provider or foreign runtime. |
| M08 | Outer cross-instance version guard and communication-envelope version validation. | Outer guard accepts `1.0`, `99.0`, `words.words`; undotted `99` rejected with `E-SUT-ENG-XI-VERSION`; envelope `99.0` rejected with `E-SUT-SAFE-COMM-ENVELOPE`. | Different version domains; does not bypass/prove acceptance by inner claim/provider checks. |

### Hypotheses tested or bounded

| Hypothesis | Outcome |
|---|---|
| There is no representable, verifiable communication boundary. | **Disproved locally:** M03. |
| All networking machinery is only simulation. | **Disproved as a repository claim:** HTTP source/M07 and recorded provider crossing MF-E25. M07 itself used a mock. |
| A joined peer is a contacted compatible runtime. | **Disproved for `join_mesh`:** M01 and source. |
| RemoteTransport demonstrates network delivery. | **Disproved for this adapter:** M04 and source. |
| Selecting a Rust-labelled node demonstrates Rust execution. | **Unsupported:** M02 is local declaration/routing only. |
| The inspected distributed-cluster helper executes independent nodes. | **Disproved for this helper:** explicit simulation and M06. |
| One version string proves complete compatibility. | **Unsupported:** M08 and scoped inner/provider checks. |
| Existing evidence proves Python/Rust/Go joint governed execution. | **Unsupported:** No such execution or implementations were demonstrated. |

## 10. Focused test evidence

The editor runner found no tests. The existing configured virtual environment executed:

```bash
.venv/bin/python -m pytest \
  tests/unit/test_registry_federation_readiness_contract_x68.py \
  tests/unit/test_federation_metadata_bridge_x79.py \
  tests/unit/test_federation_evaluator_x82f.py \
  tests/unit/test_distributed_federation_validation_x27.py \
  tests/unit/test_sutarti_communication_dark.py \
  tests/unit/test_sutarti_cluster_execution_dark.py \
  tests/unit/test_sutarti_distributed_service_dark.py \
  tests/unit/test_sutarti_delegation_strict.py -q
```

**Result: 77 passed in 1.34 seconds.**

Sources: [readiness model](../../../tests/unit/test_registry_federation_readiness_contract_x68.py), [metadata bridge](../../../tests/unit/test_federation_metadata_bridge_x79.py), [federation evaluator](../../../tests/unit/test_federation_evaluator_x82f.py), [distributed federation validation](../../../tests/unit/test_distributed_federation_validation_x27.py), [communication checks](../../../tests/unit/test_sutarti_communication_dark.py), [cluster execution checks](../../../tests/unit/test_sutarti_cluster_execution_dark.py), [distributed service checks](../../../tests/unit/test_sutarti_distributed_service_dark.py), [strict/permissive delegation](../../../tests/unit/test_sutarti_delegation_strict.py).

**Supported:** Bounded existing Python validation behavior. **Unsupported:** Foreign-runtime, real mesh, concurrent distributed failure/recovery, independently evaluated governance or cross-runtime replay conformance.

No dependencies were installed. No implementation, accepted authority record or prior review report was changed.

## 11. Durable findings

These sixteen findings preserve evidence rather than recommend remediation.

| ID | Finding | Current reality / support | Evidence | Historical utility |
|---|---|---|---|---|
| MF-F01 | Registry, resource, communication, cluster-actor and execution federation are different scopes. | Declared/implemented/recorded; **Supported** distinctions. | MF-E01-E05/E08/E17/E26. | Do not treat one federation surface as proof of all others. |
| MF-F02 | Federation preserves local governance and the ratified separation of observations, trust and integrity. | Contract constraints and local evaluation **Supported**; independent equivalence **Unsupported**. | MF-E02-E05/E18-E20; M05; tests. | Preserve existing authority without creating a new mesh admission category. |
| MF-F03 | Signed canonical messages have a real data/reconstruction boundary. | Implemented locally; **Supported**. | MF-E08-E10; M03; tests. | Preserve positive protocol preparation evidence. |
| MF-F04 | The included remote communication adapter is a Python-object queue. | Implemented local adapter; **Supported**. | MF-E11-E13; M04. | Remote labels/metadata/bindings are not socket-delivery proof. |
| MF-F05 | HTTP machinery and recorded real remote-provider execution exist. | Implementation/mock-handler and historical provider evidence **Supported**. | MF-E07/E25; M07. | Avoid the false blanket claim that all network-related surfaces are simulated. |
| MF-F06 | Mesh join constructs local records without verifying a peer. | Implemented membership recording; **Supported**. | MF-E06; M01. | Membership status cannot certify runtime compatibility or liveness. |
| MF-F07 | Topology capability checks are real but do not establish IR semantic conformance. | Implemented declaration/routing; **Supported**. Foreign execution **Unsupported**. | MF-E15/E16; M02. | Separate advertised ability, graph validity and executable compatibility. |
| MF-F08 | Cluster execution runtime returns orchestration context, not selected-node outcomes. | Implemented context/envelope construction; **Supported**. | MF-E17; M02. | A plan/context is not successful network dispatch. |
| MF-F09 | Some distributed execution-labelled helpers explicitly simulate. | Implemented simulations; **Supported**. | MF-E23; M06. | Deterministic simulated output/signatures do not prove independent execution. |
| MF-F10 | Remote-execution claim acceptance is verification, not received EffectiveIR execution. | Implemented claim route/checks; **Supported** inspection. | MF-E12-E14. | Preserve substantive claim checks without promoting acceptance into program execution. |
| MF-F11 | Version validation is domain-specific; the outer guard is only a dotted-form check. | Implemented scoped checks; **Supported**. Complete semantic negotiation **Unsupported**. | MF-E08/E13/E14/E24; M08. | Distinguish communication/claim/provider/IR compatibility. |
| MF-F12 | Present local execution/delegation remains a Python bridge with explicit posture. | Implemented; **Supported** code and strict/permissive tests. | MF-E06/E13/E28; tests. | Preserve default/per-surface boundaries; no universal permissiveness claim. |
| MF-F13 | Fallback communication IDs can alias distinct payloads while signed hashes differ. | Implemented fallback identity scope; **Supported** bounded witness. | MF-E08/E10; M04. | Message ID, execution identity and signed content hash are not interchangeable. |
| MF-F14 | Existing replay material does not establish complete cross-runtime state/recovery equivalence. | Local material **Supported**; complete independent replay **Unsupported**. | MF-E21/E22/E28. | Retain policy-addressing, projection and equality boundaries from Passes 3-4. |
| MF-F15 | Python/Rust/Go data/control-plane participation is conceivable but joint execution is unproven. | Bounded possibility **Inferred**; complete mesh **Unsupported**. | Catalogue; M01-M08; test scope. | Preserve possibility without certifying an absent implementation or deployment. |
| MF-F16 | Communication normalization is not automatically semantics-preserving EffectiveIR transport. | Distinct canonical families **Supported**; full handoff **Unsupported**. | MF-E09/E28. | JSON availability is not execution portability or canonical-byte agreement. |

## 12. Evidence boundary register

| ID | What was established | What was not established |
|---|---|---|
| MF-B01 | Existing authoritative/accepted/proposed contract statuses recorded separately. | New ratification, designation, programme assignment or readiness authority. |
| MF-B02 | Canonical signed JSON reconstruction in one Python environment. | Foreign serializer, key management, trust or cryptographic interoperability. |
| MF-B03 | Local presence, graph, capability and routing validation. | Contacted compatible peers or independent runtimes behind language labels. |
| MF-B04 | Local object queues and distributed-shaped service methods. | Socket listener/delivery inferred from binding or transport names. |
| MF-B05 | Real HTTP implementation and mocked proxy execution. | New real-network/remote execution by this pass. |
| MF-B06 | Historical provider and cluster-actor results retained at their recorded scope. | Foreign Chorais runtimes inferred from a service or actor result. |
| MF-B07 | Scoped remote identity/version/envelope/claim checks. | One complete semantic runtime admission profile or received EffectiveIR execution. |
| MF-B08 | Explicit simulation witnesses and local orchestration context. | Real dispatch, failover, independent node outcomes or distributed recovery. |
| MF-B09 | Local federation/governance/observation/registry preparation. | Independently equivalent evaluation, synchronized truth or freshness guarantees. |
| MF-B10 | Eight probes and 77 focused tests passed; no foreign source found in the stated extension search. | Complete conformance across Python, Rust, Go, .NET, WASM or implementations outside the examined corpus. |

## 13. Open evidence questions

These are preserved questions, not work commissions.

1. **MF-Q01:** Which specific existing protocol, if any, binds presence/identity/capability claims to an executable EffectiveIR semantic profile?
2. **MF-Q02:** Which evidence demonstrates independent participant implementations of canonical bytes, message verification, key/trust/freshness handling and execution admission?
3. **MF-Q03:** Where is the complete transition from node selection/claim acceptance to foreign execution, returned outcome and governance/replay comparison evidenced?
4. **MF-Q04:** Which complete policy/context/state material is carried across participants so replay addresses and hashes identify evaluator-relevant inputs?
5. **MF-Q05:** Which equality and lifecycle scope applies to each participant, execution, invocation and communication-envelope identity?
6. **MF-Q06:** Which distributed observation/freshness/integrity evidence is sufficient for compatible admission without treating advertised state as truth?
7. **MF-Q07:** Which existing records demonstrate actual heterogeneous failure/recovery and result equivalence rather than local plans, metadata or simulation?
8. **MF-Q08:** Which contract defines semantics-preserving translation between communication, canonical EffectiveIR and runtime/replay data families?

## 14. RN-7 and commissioned critical questions

**RN-7, contract-based mesh participation:** **Supported** for bounded contract preparation, data-shaped participation, local checks and routing/control machinery. **Inferred** for independently reproducible bounded data/control-plane participation. **Unsupported** for complete protocol-adherent heterogeneous execution, governance/replay conformance and joint outcomes.

The RN-1 to RN-6 limits established in prior passes remain prerequisites to interpreting a complete execution mesh; this pass does not erase them because nodes, HTTP endpoints or envelopes exist.

| Critical question | Pass 5 answer |
|---|---|
| Is Python an implementation or the architecture? | Contract/data seams exist beyond implementation classes, but inspected execution/delegation, state and services are Python implementations. Complete neutral federation is Unsupported. |
| What breaks if Python disappears tomorrow? | Current queue adapters, services, validators, routers and local execution/delegation stop being runnable; recorded contracts/data remain. A replacement mesh is not evidenced. |
| What contracts survive replacement? | Federation metadata/non-bypass rules, resource/trust separation, scoped message/claim/routing requirements and ratified identity/selection baselines survive as constraints. |
| Can EffectiveIR execute without Python semantics? | No new independent executor was demonstrated. Prior portability/semantic limits remain. |
| Can replay survive replacement? | Some data material is representable; complete non-Python or cross-mesh replay remains Unsupported. |
| Can determinism survive replacement? | Bounded matching rules suggest possibility; independently identical outcomes remain Unsupported under Pass 4's evidence. |
| Can governance survive replacement? | Concepts and constraints survive; independently equivalent evaluation/admission is unestablished. |
| Is mesh execution contract based or implementation based? | Participation preparation is partly contract based; inspected operations are local Python, scoped HTTP/claim interfaces or explicit simulations. Complete heterogeneous execution is Unsupported. |
| Is the architecture genuinely runtime neutral? | This pass supports partial federation preparation, not complete runtime-neutral execution federation. |
| Which files provide evidence? | MF-E01-MF-E28 identify concrete contract, source, recorded result and prior-review locations. |

## 15. Closing evidence statement

The review did not find grounds to assert either "no federation-related implementation exists" or "heterogeneous runtime federation is established."

What exists is substantive contract preparation, verifiable communication data, local policy/routing/claim machinery, HTTP surfaces, retained Python execution and recorded remote-provider/cluster-actor evidence. What remains unestablished is the complete governing chain from compatible EffectiveIR through runtime contracts to independent runtime participants, equivalent governance/replay and joint mesh outcomes.

**Bounded data/control-plane heterogeneity is Inferred; complete heterogeneous execution-federation readiness is Unsupported by the reviewed evidence.** No implementation change, new authority, programme obligation or remediation commission follows from this report.
