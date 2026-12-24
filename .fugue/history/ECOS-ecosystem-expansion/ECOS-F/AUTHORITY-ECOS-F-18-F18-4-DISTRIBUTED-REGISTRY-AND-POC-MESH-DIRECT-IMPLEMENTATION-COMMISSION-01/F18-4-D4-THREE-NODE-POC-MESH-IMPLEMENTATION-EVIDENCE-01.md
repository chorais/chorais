# F18-4-D4 — Three-Node PoC Mesh Implementation Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.3 (authenticated PoC mesh)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Node model (F18-4-D) — `internal/mesh/node.go`

`Node` is one independently identified mesh node with four isolated storage domains — identity (`IdentityRoot`), trust (`TrustRoot`), registry (`RegistryRoot`) and audit (`AuditRoot`) — which never coincide; co-location is refused at `OpenNode`:

| Requirement | Realisation |
|---|---|
| Explicit node enrolment | `EnrolPeer(actor, PeerSpec{NodeID, PrincipalID, Endpoint, TrustID, TrustExpires})` records `Peer{NodeID, PrincipalID, Endpoint, TrustRecordID}` |
| Distinct credentials per node | Each node's peer principal is created in the *receiving* node's F18-1 identity store (`CreatePrincipal`, KindService with mandatory OwnerID) and provisioned its own credential |
| Authenticated peer establishment | Peer authentication runs through the unchanged F18-1 `identity.Authenticate` boundary; trust is evaluated through the unchanged F18-2 `trustfabric` store (lattice-kind records) |
| Trust-policy evaluation | Trust expiry, revocation and absence are evaluated per request (`evaluatePeer`); expired and revoked peer trust refused |
| Governance hooks | `GovernanceGrants`, `RegistryPolicy` and `ResourcePolicy` are explicit local governance decisions; a nil hook authorises nothing |

Environment is a closed set: only `EnvTest` is admitted; any other environment is refused fail-closed (no public-network deployment).

## 2. Loopback-only transport adapter — `internal/mesh/transport.go`

The mesh transport is a **separate, explicitly scoped loopback-only adapter**. The accepted F18-3 service surface (`internal/service`) is consumed unchanged and is *not* made remotely accessible by this package. Binding restrictions:

- Bind address must resolve to a loopback host (`127.0.0.1`, `localhost`, `::1`); non-loopback binds refused at `Start`.
- The mesh client (`internal/mesh/client.go`) refuses non-loopback endpoints.
- Node listeners bind `127.0.0.1:0` in tests — real TCP transport, real HTTP boundaries, no public exposure (MESH-10).

Edge pipeline order of record (`ServeHTTP` → `evaluatePeer`):

1. Empty secret or absent mode ⇒ 401 authentication refusal.
2. `Authenticate(secret, ModeAsService, now)` through the F18-1 boundary; failure ⇒ 401.
3. `on-behalf-of-user` mode requires a delegation header; unknown delegation ⇒ 403; delegation resolution failure ⇒ 403.
4. Not an enrolled peer ⇒ 403; peer trust refused (expired/revoked/absent) ⇒ 403.
5. Exchange: per record — provenance check (`PublisherNode` must equal the authenticated peer's node), `ResourcePolicy` gate, then `distregistry.Ingest`.
6. Fetch: query mandatory, scope check, `ResourcePolicy` gate, then `Discover`.

All refusals are typed envelopes with closed dispositions; every request outcome is attributed in the secret-free mesh audit stream (`peer_node_id`, `peer_principal`, `credential_id`, `op`, `outcome`).

## 3. Three-node topology (MESH-01..02)

The mandatory PoC topology exercises, over real loopback listeners:

- **Three independently identified nodes** (node-a, node-b, node-c), each with its own TempDir-isolated identity, trust, registry and audit roots.
- **Distinct credentials per node** — each node's peer identity is a separate principal with its own provisioned secret; no credential is shared between nodes.
- **Explicit trust relationships** — each enrolment issues a lattice-kind trust record with declared expiry in the enrolling node's fabric.
- **At least one unauthorised peer** — an unenrolled node whose requests are refused at peer resolution (MESH-04).
- **At least one revoked peer** — `RevokePeerTrust` renders a previously valid peer refused (MESH-05).
- **Expired trust** — a peer enrolled with a short TTL is refused after expiry (MESH-06).
- **Real-boundary registry exchange** — push and fetch over actual HTTP against actual listeners (MESH-08), not mocked calls.
- **Node withdrawal** removes active discoverability (MESH-09).

## 4. Test evidence (`internal/mesh/mesh_test.go`)

| Case | Result | Test |
|---|---|---|
| MESH-01 Three independently identified nodes enrol | PASS | `TestMESH01ThreeIndependentlyIdentifiedNodesEnrol` |
| MESH-02 Distinct node credentials verified | PASS | `TestMESH02DistinctNodeCredentialsVerified` |
| MESH-03 Valid peer trust established | PASS | `TestMESH03ValidPeerTrustEstablished` |
| MESH-04 Unknown peer refused | PASS | `TestMESH04UnenrolledPeerRefused` |
| MESH-05 Revoked peer refused | PASS | `TestMESH05RevokedPeerRefused` |
| MESH-06 Expired trust refused | PASS | `TestMESH06ExpiredPeerTrustRefused` |
| MESH-07 Node discovery succeeds under trust policy | PASS | `TestMESH07NodeDiscoveryUnderTrustPolicy` |
| MESH-08 Real-boundary registry exchange succeeds | PASS | `TestMESH08RealBoundaryRegistryExchangeSucceeds` |
| MESH-09 Node withdrawal removes active discoverability | PASS | `TestMESH09NodeWithdrawalRemovesDiscoverability` |
| MESH-10 No public-network exposure occurs | PASS | `TestMESH10NoPublicNetworkExposure` |

10/10 PASS. Command of record: `GOPROXY=off go test ./internal/mesh -run 'TestMESH' -v` at lattice `f6c1663`.
