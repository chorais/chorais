# F18-2-D2 — Delegation Lifecycle Implementation

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-2.1 (delegation records and lifecycle)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Delegation record (F18-2-A)

`DelegationRecord` (`internal/trustfabric/delegation.go`) carries every mandated field:

| Field | Content |
|---|---|
| `ID` | Stable delegation identity (DEL-02) |
| `DelegatorID` | Delegating principal |
| `ActingID` | Acting principal or service |
| `Capabilities` | Explicit permitted capabilities |
| `ResourceRestrictions` | Explicit resource restrictions |
| `Status` | `delegation-active` / `delegation-revoked` (closed set) |
| `ChainParentID` | Delegation-chain reference (empty for a root delegation) |
| `IssuedAt` / `ExpiresAt` | Issuance time; mandatory future expiry |
| `RevokedAt` / `RevokedBy` | Terminal revocation with actor attribution |
| `ActorID` | Issuing actor attribution |

Records are persisted as JSON under `<trust-root>/delegations/` with restrictive permissions (`0700` dirs, `0600` files). Delegation records live **only** in the trust store (authority/trust domain) — never in the Lattice knowledge store (F18-2-A; enforced by the closed AT-* class set and `EnforceTrustStorageSeparation`, see D1 §4).

## 2. Governed issuance — `IssueDelegation(is, DelegationOptions)`

Validations, all fail-closed typed `ET-1` refusals naming the refusing field:

1. **Mandatory completeness** — delegator, acting principal, capabilities, issuer, `IssuedAt`, `ExpiresAt` all required; expiry strictly after issuance; empty capabilities refused (no unscoped delegation).
2. **Identity validation** — delegator and acting principal must exist in the identity store and be `StatusActive` (CHAIN-07 posture at issuance).
3. **No anonymous delegation** — anonymous/refused delegator refused (DEL-05).
4. **No self-authorising delegation** — a principal cannot delegate to itself (DEL-05).
5. **No authority creation** — issuance is scope declaration only; authority still comes from governance evaluation at resolution (DEL-06).
6. **Chain-parent validation** — when `ChainParentID` is declared, the parent must exist, be active, unexpired, and its `ActingID` must equal the new record's `DelegatorID` (continuity at issuance).
7. **Audit** — issuance and every refusal are attributed in the append-only audit stream (actor, principal, record, outcome; no secret-accepting field).

## 3. Expiry and revocation

- **Expiry (DEL-03):** `ExpiresAt` is mandatory at issuance; evaluation instants at-or-after expiry refuse.
- **Revocation (DEL-04):** `RevokeDelegation(id, actor, now)` is terminal — status becomes `delegation-revoked` with `RevokedAt`/`RevokedBy`; a revoked delegation can never be re-activated, re-used, or serve as a chain parent (revocation propagation, CHAIN-06). Preconditions: record exists, actor declared, not already revoked. Every revocation is audit-attributed.

## 4. Actor attribution (DEL-07)

Issuance records `ActorID`; revocation records `RevokedBy`/`RevokedAt`; resolution records the calling principal, credential and delegation identity in the audit stream. Provenance survives revocation: revoked records remain readable for historical attribution (only *use* is refused).

## 5. Test evidence (F18-2.5, `internal/trustfabric/delegation_test.go`)

| Case | Result | Evidence |
|---|---|---|
| DEL-01 Valid governed delegation issued | PASS | `TestDEL01ValidGovernedDelegationIssued` |
| DEL-02 Delegation retains stable identity | PASS | `TestDEL02DelegationRetainsStableIdentity` |
| DEL-03 Delegation expiry enforced | PASS | `TestDEL03DelegationExpiryEnforced` |
| DEL-04 Revoked delegation refused | PASS | `TestDEL04RevokedDelegationRefused` |
| DEL-05 Anonymous and self-authorising delegation refused | PASS | `TestDEL05AnonymousAndSelfAuthorisingDelegationRefused` |
| DEL-06 Delegation cannot create authority | PASS | `TestDEL06DelegationCannotCreateAuthority` |
| DEL-07 Delegation audit attribution preserved | PASS | `TestDEL07DelegationAuditAttributionPreserved` |
| DEL-08 Malformed delegation record rejected | PASS | `TestDEL08MalformedDelegationRecordRejected` |

8/8 PASS. Command of record: `GOPROXY=off go test ./internal/trustfabric -run 'TestDEL' -v` at lattice `4d149ff` + trustfabric change set.
