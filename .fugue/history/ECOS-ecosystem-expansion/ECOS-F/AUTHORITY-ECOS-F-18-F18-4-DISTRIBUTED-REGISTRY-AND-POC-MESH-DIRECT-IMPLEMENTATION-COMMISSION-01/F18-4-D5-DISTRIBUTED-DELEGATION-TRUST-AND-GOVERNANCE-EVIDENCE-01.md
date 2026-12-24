# F18-4-D5 — Distributed Delegation, Trust and Governance Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.4 (distributed governance and delegation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Peer evaluation pipeline (F18-4-E) — `internal/mesh/authority.go` `evaluatePeer`

Every protected distributed operation establishes the full evaluation chain before any exchange:

| Step | Contract |
|---|---|
| Authenticated caller | `identity.Authenticate` over the unchanged F18-1 boundary; the presented credential identifies exactly one principal |
| Receiving node identity | The node evaluates the request in its own isolated domain; the peer must map to a locally registered principal (`peerByPrincipal`) |
| Applicable trust relationship | The peer's lattice-kind trust record in the local F18-2 fabric must be present, unexpired and unrevoked at the evaluation instant |
| Valid delegation (where required) | `on-behalf-of-user` mode requires a delegation record resolvable **locally** via the unchanged F18-2 `trustfabric` evaluation (`GetDelegation` / `EvaluateDelegationChain`); unknown, expired, revoked or chain-invalid delegations refuse |
| Effective credential scope | `requireScope` checks the operation against the credential and delegation scopes |
| Effective governance authority | `GovernanceGrants` evaluates WS-B-3 governance grants **locally at the receiving node** |
| Resource-policy permission | `ResourcePolicy` gates every exchange and fetch operation per record type |
| Attributable outcome | Every request writes the closed-field mesh audit event (caller node, principal, credential, op, outcome) |

## 2. Binding restrictions enforced

- **Trust permits evaluation of a relationship; governance determines authorisation.** A local governance refusal is decisive over any trust outcome (`governanceDetail = "mesh-operation-governance-evaluated-locally"`; AUTH4-08, WS-B-3 precedence preserved).
- **Remote registry entries cannot grant local authority (AUTH4-07, TM4-09):** discovery and synchronised records never confer execution permission; record-type admission at ingest is governed by the local `ResourcePolicy`, and publication by the local `RegistryPolicy`.
- **Remote trust assertions cannot override local governance:** peer trust records are issued by *this node's* principal for the peer principal in *this node's* fabric; no foreign trust assertion is consumed.
- **A service credential cannot impersonate a user (AUTH4-09):** delegation is only valid when the presented credential's owner equals the delegation leaf's `ActingID`, per the unchanged F18-2 contract; a service key alone in `on-behalf-of-user` mode without a valid delegation refuses.
- **Delegation chains remain bounded:** chain validation, depth, cycle detection and intersection are the unchanged F18-2 `EvaluateDelegationChain` contracts; the mesh adds no new delegation semantics.
- **Revocation affects subsequent requests:** `RevokeDelegation`, `RevokePeerTrust` and credential revocation are consulted per request; a revoked input fails the next evaluation (AUTH4-04, MESH-05, SEC4-02).
- **Expired trust fails closed; unknown peers fail closed; cross-node identity confusion is refused:** the provenance check refuses records whose `PublisherNode` differs from the authenticated peer's node (SEC4-03).

## 3. Critical distinction preserved (commission §10-E)

Registry membership and Mesh membership are never sufficient for execution. The `PeerContext` returned by `evaluatePeer` carries the authenticated caller, receiving node, trust relationship, delegation, effective scopes and governance decision — and the exchange/fetch handlers still consult `ResourcePolicy` per record type before acting.

## 4. Test evidence (`internal/mesh/authority_failure_test.go`)

| Case | Result | Test |
|---|---|---|
| AUTH4-01 Valid cross-node delegated operation succeeds | PASS | `TestAUTH01ValidCrossNodeDelegatedOperationSucceeds` |
| AUTH4-02 Missing delegation refused | PASS | `TestAUTH02MissingDelegationRefused` |
| AUTH4-03 Expired delegation refused | PASS | `TestAUTH03ExpiredDelegationRefused` |
| AUTH4-04 Revoked delegation refused | PASS | `TestAUTH04RevokedDelegationRefused` |
| AUTH4-05 Invalid delegation chain refused | PASS | `TestAUTH05InvalidDelegationChainRefused` |
| AUTH4-06 Scope escalation refused | PASS | `TestAUTH06ScopeEscalationRefused` |
| AUTH4-07 Remote registry entry cannot grant local authority | PASS | `TestAUTH07RemoteRegistryEntryCannotGrantLocalAuthority` |
| AUTH4-08 Local governance refusal overrides trust | PASS | `TestAUTH08LocalGovernanceRefusalOverridesTrust` |
| AUTH4-09 Service credential cannot impersonate user | PASS | `TestAUTH09ServiceCredentialCannotImpersonateUser` |
| AUTH4-10 Complete cross-node attribution preserved | PASS | `TestAUTH10CompleteCrossNodeAttributionPreserved` |

10/10 PASS. Command of record: `GOPROXY=off go test ./internal/mesh -run 'TestAUTH' -v` at lattice `f6c1663`.

## 5. Execution-mode note (audit observation, no contract change)

The `RegistryPolicy` hook gates **publication** at the publishing node; receiving-node admission of synchronised record types is governed by `ResourcePolicy` in the exchange pipeline. Both gates are local governance decisions; neither is derived from trust or registry presence. This division is recorded here for the Authority's visibility; no accepted contract was modified.
