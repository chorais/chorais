# F18-4-D3 — Discovery, Synchronisation and Conflict Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.2 (registry discovery and synchronisation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Bounded synchronisation ingest — `internal/distregistry/sync.go` `Ingest`

`Ingest(IngestOptions)` validates and admits a peer-advertised record with a closed outcome set:

`Admitted` · `Duplicate` · `Stale` · `Conflict` · `TerminalRevoked` · `Refused`

Ordered admission checks (`admitLocked`):

1. **Integrity first (SYNC-03):** the incoming record must decode against the closed schema and its digest must verify; any integrity failure is refused before any state comparison.
2. **Terminal revocation guard (SYNC-09, TM4-04):** if the local record is already revoked, no incoming revision — including a *newer* one — resurrects it; the outcome is `TerminalRevoked` and the local terminal state stands. A previously revoked record cannot be restored merely because an older peer advertises it (anti-rollback rule, commission §10-C).
3. **Version-aware update handling (SYNC-05, TM4-03):** incoming `Revision` is compared against the local revision. A lower revision is `Stale` and never replaces the newer accepted revision. An equal revision with an identical digest is an idempotent `Duplicate`; an equal revision with a different digest is a `Conflict`.
4. **Conflict detection and quarantine (SYNC-06, SYNC-07):** where competing revisions cannot be reconciled under the deterministic revision rule, the incoming record is written to the conflicts directory and excluded from active resolution. `Resolve` reports `Conflicting`; `Discover` skips quarantined record identities. Conflict evidence is preserved on disk. **Last-write-wins is not introduced as an implicit authority rule.**
5. **Provenance gate:** the publisher node of an ingested record must be the authenticated exchanging peer; a record claiming a different publisher is refused (cross-node identity confusion, SEC4-03).

## 2. Revocation propagation (SYNC-08)

Revocation executed at the publishing node bumps the revision and recomputes the digest (`Revoke` in D2 §3). The revoked record is then pushable to peers, where the terminal-revocation guard and revision rule admit it, propagating revocation through the mesh. Revocation survives partition and recovery (FAIL4-07).

## 3. Discovery resolution discipline

`Discover` and `Resolve` recompute state per call against the current instant:

| State | Meaning |
|---|---|
| `ResolutionValid` | Known, active, unexpired, digest-verified |
| `Unknown` | No local record |
| `Expired` | `ExpiresAt` at or before the evaluation instant (REG4-04) |
| `Revoked` | Terminal revocation (REG4-05) |
| `Conflicting` | Quarantined unresolved revision (SYNC-07) |
| `Untrusted` | Publisher trust unavailable |
| `Unavailable` | Store unreadable — fail closed |

Discovery returns information, not authority: a discovered service must still pass authentication, trust evaluation and governance admission before use (AUTH4-07, D5).

## 4. Safe interruption (SYNC-10)

Synchronisation ingest is single-record transactional: each record is fully validated before any local state changes, so an interrupted exchange leaves consistent local state. Partial or duplicate re-delivery is absorbed by the `Duplicate` outcome (idempotent). Recovery after interruption re-runs the full validation pipeline — no partial state, no side effects (FAIL4-04, FAIL4-09).

## 5. Test evidence — 18 tests across two packages

**Primary evidence over real HTTP loopback boundaries (`internal/mesh/mesh_test.go`):**

| Case | Result | Test |
|---|---|---|
| SYNC-01 Authenticated peer synchronisation succeeds | PASS | `TestSYNC01AuthenticatedPeerSynchronisationSucceeds` |
| SYNC-02 Unauthenticated peer refused | PASS | `TestSYNC02UnauthenticatedPeerRefused` |
| SYNC-03 Invalid update integrity refused | PASS | `TestSYNC03InvalidIntegrityRefused` |
| SYNC-04 Duplicate update idempotent | PASS | `TestSYNC04DuplicateUpdateIdempotent` |
| SYNC-05 Stale revision rejected | PASS | `TestSYNC05StaleRevisionRejected` |
| SYNC-06 Conflicting revisions detected | PASS | `TestSYNC06ConflictingRevisionsDetected` |
| SYNC-07 Unresolved conflict excluded from active resolution | PASS | `TestSYNC07ConflictExcludedFromActiveResolution` |
| SYNC-08 Revocation propagates | PASS | `TestSYNC08RevocationPropagates` |
| SYNC-09 Old revision cannot resurrect revoked record | PASS | `TestSYNC09RevokedRecordNotResurrected` |
| SYNC-10 Interrupted synchronisation recovers safely | PASS | `TestSYNC10InterruptedSynchronisationRecoversSafely` |

**Supplementary store-level evidence (`internal/distregistry/distregistry_test.go`, SYNC-02..09 dual-evidenced against the store directly):** `TestSYNC02UnauthenticatedPeerRefused`, `TestSYNC03InvalidUpdateIntegrityRefused`, `TestSYNC04DuplicateUpdateIdempotent`, `TestSYNC05StaleRevisionRejected`, `TestSYNC06ConflictingRevisionsDetected`, `TestSYNC07UnresolvedConflictExcludedFromActiveResolution`, `TestSYNC08RevocationPropagates`, `TestSYNC09OldRevisionCannotResurrectRevokedRecord` — 8/8 PASS.

18/18 PASS. Command of record: `GOPROXY=off go test ./internal/mesh ./internal/distregistry -run 'TestSYNC' -v` at lattice `f6c1663`.
