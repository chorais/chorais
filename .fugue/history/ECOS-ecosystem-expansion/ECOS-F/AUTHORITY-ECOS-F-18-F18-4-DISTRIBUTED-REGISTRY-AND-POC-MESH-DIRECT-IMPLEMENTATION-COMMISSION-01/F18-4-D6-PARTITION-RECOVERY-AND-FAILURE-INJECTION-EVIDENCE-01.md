# F18-4-D6 — Partition, Recovery and Failure-Injection Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.5 (partition, recovery and security hardening)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Safety property (F18-4-F, commission §10-F)

**A network partition must not cause a node to invent authority, accept untrusted registry records or bypass revocation checks. Availability may decrease during a partition; security guarantees must not.**

The implementation satisfies this structurally: every request is evaluated in full (`evaluatePeer` chain, per-record provenance, resource policy, `Ingest` validation) at the receiving node at the moment it arrives. A partition removes *availability* (transport errors, ET-1 typed failures) but removes no validation step. There is no degraded or cached-authentication path.

## 2. Partition behaviour — `internal/mesh/transport.go`

Stopping a node (`Node.Stop`) closes its listener; `Endpoint()` then returns empty. A peer attempting exchange against a stopped node receives a typed transport failure (`store.IsET1`) — fail-closed, never a silent success or a retry loop with weakened validation. During partition:

- No synchronisation occurs (FAIL4-01).
- No registry records change hands; no delegation or trust state is mutated remotely.
- Local governance state is untouched; no authority is invented (FAIL4-10).

## 3. Recovery behaviour

On reconnection, the full evaluation pipeline reruns from the beginning:

1. **Reauthentication (FAIL4-02):** the peer must present its credential again; `identity.Authenticate` runs against the F18-1 boundary at the receiving node.
2. **Trust reevaluation (FAIL4-03):** the peer's trust record is reevaluated at the current instant — expired or revoked trust acquired during the partition is refused.
3. **Stale-revision rejection (FAIL4-06):** records pushed after recovery run the full `Ingest` pipeline — stale revisions rejected, terminal revocations honoured (FAIL4-07: revocation executed during partition survives and propagates on recovery).
4. **Conflict preservation (FAIL4-08):** conflicting updates encountered after recovery remain quarantined; conflict evidence on disk is not discarded.
5. **Consistent local state (FAIL4-09):** single-record transactional ingest means an interrupted exchange leaves consistent local state; re-delivery is absorbed idempotently (`Duplicate` outcome, FAIL4-04).
6. **No duplicate side effects (FAIL4-04):** idempotent admission by (record identity, revision, digest) — duplicate messages cannot duplicate effects.
7. **Out-of-order updates (FAIL4-05):** revision ordering makes out-of-order delivery safe — an older revision arriving after a newer one is `Stale` and cannot roll back state (anti-rollback rule).

## 4. Injection matrix executed

| Injected condition | Observed behaviour | Test |
|---|---|---|
| Network partition (peer stopped) | Transport fail-closed; no unsafe synchronisation | `TestFAIL01PartitionPreventsUnsafeSynchronisation` |
| Recovery after partition | Reauthentication + trust reevaluation before any exchange | `TestFAIL02RecoveryReauthenticatesPeer`, `TestFAIL03RecoveryReevaluatesTrust` |
| Duplicate messages | Idempotent; no duplicate effects | `TestFAIL04DuplicateMessagesDoNotDuplicateEffects` |
| Out-of-order updates | Stale revisions cannot roll back state | `TestFAIL05OutOfOrderUpdatesCannotRollBackState` |
| Stale record after reconnection | Rejected by revision rule | `TestFAIL06StaleRecordRejectedAfterReconnection` |
| Revocation during partition | Survives partition; propagates on recovery | `TestFAIL07RevocationSurvivesPartitionAndRecovery` |
| Conflicting updates after recovery | Remain safely quarantined | `TestFAIL08ConflictingUpdatesRemainSafelyQuarantined` |
| Interrupted exchange | Consistent local state | `TestFAIL09InterruptedExchangeLeavesConsistentLocalState` |
| Recovery authority escalation | No authority invented during recovery | `TestFAIL10NoAuthorityInventedDuringRecovery` |

## 5. Test evidence

10/10 FAIL4 PASS. Command of record: `GOPROXY=off go test ./internal/mesh -run 'TestFAIL' -v` at lattice `f6c1663`. Partition injection is real `Node.Stop()` on live loopback listeners — no simulated failures on the transport boundary.
