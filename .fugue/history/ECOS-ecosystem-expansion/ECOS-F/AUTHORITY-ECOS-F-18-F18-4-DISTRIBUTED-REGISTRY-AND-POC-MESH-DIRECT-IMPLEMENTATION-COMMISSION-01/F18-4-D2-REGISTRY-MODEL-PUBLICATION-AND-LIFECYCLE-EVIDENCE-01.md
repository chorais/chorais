# F18-4-D2 — Registry Model, Publication and Lifecycle Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.1 (registry records and local lifecycle)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Record model (F18-4-A) — `internal/distregistry/record.go`

`Record` carries exactly the eleven commission-required fields; the field set is CLOSED:

| Field | Content |
|---|---|
| `ID` | Stable record identifier |
| `PublisherNode` | Node-qualified publishing node identity |
| `SubjectID` | Subject or service identity |
| `RecordType` | Closed set `service` \| `capability` \| `node` |
| `Capabilities` | Declared capability metadata (descriptive; never authority) |
| `PublishedAt` | Issuance/publication instant |
| `ExpiresAt` | Mandatory expiry; unbounded records refused |
| `Revision` | Monotonic version per record identity, starting at 1 |
| `TrustRef` | Trust provenance: the publisher's fabric trust record under which publication was governed |
| `Digest` | Hex SHA-256 integrity digest over canonical non-digest content |
| `State` | Closed set `active` \| `withdrawn` \| `revoked` |

Binding disciplines:

- **Closed schema (REG4-10, TM4-14):** `decodeRecord` uses `DisallowUnknownFields`, so a record carrying a secret-bearing surface cannot be decoded. Unknown publishers, types and shapes are refused with typed `ET-1` refusals.
- **Integrity (REG4-03, TM4-02):** `ComputeDigest` hashes the canonical serialisation of every other field; `VerifyDigest` refuses an empty or mismatched digest. Digests are verified at every read and at every synchronisation ingest.
- **Path safety:** record identifiers containing `/` or `..` are refused.
- **Storage separation:** registry state lives under its own isolated root; co-location with an identity or trust root is refused at `New` (identity/authority/knowledge separation preserved).
- **Not the governed meaning register:** the package header records that `internal/distregistry` is not the ECOS-F:14:1 register (`internal/registry`, ADR-0147) and does not consult or modify the Registry Seam (ADR-0153) — protected surfaces untouched.

## 2. Governed publication (F18-4-B) — `internal/distregistry/store.go` `Publish`

1. **Authorised publisher only (REG4-02):** publication requires the local `RegistryPolicy` decision wired at the node (`PublisherAuthorised`); a nil hook authorises nothing.
2. **Known publisher (REG4-06):** the publishing node identity must be a known peer of this node (`PublisherTrusted` → `n.Peer(publisherNode)` + trust evaluation); unknown publishers fail closed.
3. **Schema and integrity validation (REG4-03):** the record body is validated against the closed schema; the digest must verify before admission.
4. **Revision rule (REG4-07):** duplicate publication of the same record identity is handled deterministically — same revision and identical digest is an idempotent re-publication returning the stored record; a higher revision supersedes; a lower revision is refused as stale. No last-write-wins.
5. **Provenance (REG4-08):** publication records publisher node, `TrustRef`, revision and digest in the closed `AuditEvent` stream under the registry root.
6. **No authority creation (REG4-09):** publication returns a record. No operation in the package returns or persists an authority grant.

## 3. Resolution and lifecycle — `Resolve` / `Withdraw` / `Revoke` / `Discover`

- **`Resolve(id, now)`** returns a closed `ResolutionState`: `ResolutionValid` / `Unknown` / `Expired` / `Revoked` / `Conflicting` / `Untrusted` / `Unavailable`. Expired (REG4-04) and revoked (REG4-05) records are excluded from active resolution; conflicting records are never silently resolved. No silent fallback to a less trusted source.
- **`Withdraw` / `Revoke` (LifecycleOptions{ID, Actor, Now})**: terminal lifecycle transitions. Revision is bumped and the digest recomputed, so the withdrawal/revocation record itself is integrity-protected and pushable to peers (SYNC-08 basis). Revocation is terminal for the record identity locally (TM4-04): no later ingest restores it. Preconditions: record exists, actor declared, not already terminal — each refusal typed.
- **`Discover(type, subject, now)`**: returns active records only, filtered by the closed type set and optional subject; resolution is recomputed per call so expired and revoked records can never be returned as active.
- **Historical provenance survives terminal state:** `Get` remains readable after revocation for attribution; only *use* is refused.

## 4. Test evidence (`internal/distregistry/distregistry_test.go`, 20 tests)

| Case | Result | Test |
|---|---|---|
| REG4-01 Valid governed publication succeeds | PASS | `TestREG401ValidGovernedPublicationSucceeds` |
| REG4-02 Unauthorised publication refused | PASS | `TestREG402UnauthorisedPublicationRefused` |
| REG4-03 Invalid record integrity refused | PASS | `TestREG403InvalidRecordIntegrityRefused` |
| REG4-04 Expired record excluded from active resolution | PASS | `TestREG404ExpiredRecordExcludedFromActiveResolution` |
| REG4-05 Revoked record excluded from active resolution | PASS | `TestREG405RevokedRecordExcludedFromActiveResolution` |
| REG4-06 Unknown publisher refused | PASS | `TestREG406UnknownPublisherRefused` |
| REG4-07 Duplicate publication handled deterministically | PASS | `TestREG407DuplicatePublicationHandledDeterministically` |
| REG4-08 Registry provenance preserved | PASS | `TestREG408RegistryProvenancePreserved` |
| REG4-09 Discovery cannot grant execution authority | PASS | `TestREG409DiscoveryCannotGrantExecutionAuthority` |
| REG4-10 Secret-bearing registry fields rejected | PASS | `TestREG410SecretBearingRegistryFieldsRejected` |

10/10 REG4 PASS. Command of record: `GOPROXY=off go test ./internal/distregistry -run 'TestREG4' -v` at lattice `f6c1663`.
