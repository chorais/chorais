# F18-1-D2 — Identity / Authority / Knowledge Storage Implementation

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-1.1 (identity storage, principal lifecycle and separation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Logical separation implemented (F18-1-A)

The accepted WS-S architecture requires logically separate Identity, Authority and Knowledge storage. F18-1.1 implements the **Identity Store of record** and enforces the boundary mechanically; the Authority layer and Knowledge layer are **not duplicated and not modified**.

| Store | Responsibility | F18-1 treatment |
|---|---|---|
| Identity | Principals, credential verifiers, account status | **Implemented** — `internal/identity/identitystore.go`, file-backed `IdentityStore` (`principals/`, `credentials/`, `audit/audit.jsonl`) |
| Authority | Roles, permissions, grants, delegation, revocation | **Untouched** — remains `operator.Session.EvaluateAuthority` (WS-B-3: governance-evaluated). No role/permission storage was created in the identity store; `EffectiveScopes` only intersects already-evaluated granted scopes with credential scopes |
| Knowledge | Lattice knowledge, relationships, Engrams, provenance | **Untouched** — no knowledge storage change; separation enforced by refusal, not by coupling |

Separate physical databases are not mandated by the accepted architecture; logical separation is made **enforceable and tested** (gates F18-1-AC-02 / ID-03).

## 2. Storage-boundary enforcement

- `EnforceStorageSeparation(identityRoot, knowledgeRoot string) error` refuses coincident roots and either root nested inside the other (`isWithin` prefix test) — called by `OpenIdentityStore`-side wiring and exercised by `TestID03IdentityAndKnowledgeStorageSeparation`.
- **Closed identity class set**: `internal/identity` accepts only `ID-IDENTITY-PRINCIPAL` and `ID-CREDENTIAL-VERIFIER` (`IsIdentityRecordClass`). `refuseForeignClass` refuses FA-*/FB-* knowledge and governance classes in identity surfaces (ID-04 identity half: `TestID04GovernanceRecordsCannotEnterIdentityStore`).
- The reverse direction is covered in the external test package (`TestID04AuthorityNotInferredFromIdentityOrKnowledge`): governance records/role assignments are not derivable from identity or knowledge records — authority enters only through `operator.EvaluateAuthority`.
- **DP-ID-A preserved**: `Declare(class, id)` still refuses minting; principal identifiers are caller-declared and stable across lifecycle transitions (ID-01/ID-02).

## 3. Principal lifecycle (`principal.go`, `identitystore.go`)

- Kinds: `KindUser`, `KindService`. A service principal requires an accountable `OwnerID` (never itself) and a declared `Purpose` — validated by `ValidatePrincipal` (SA-01).
- Statuses: `StatusActive`, `StatusSuspended`, `StatusDeactivated`.
- `SetPrincipalStatus(id, status, actor)` records actor attribution. **Deactivation is terminal**: reactivation is refused with typed ET-1, while the principal identifier remains resolvable via `GetPrincipal` so historical provenance keeps referencing a stable principal without exposing credentials (ID-05; SEC-12 crosswalk).
- Suspended principals fail closed at authentication (SA-03, ID-05 paths).

## 4. Persistence hardening

- Directory permissions `0700`; record files `0600` — identity/credential material is never world-readable.
- **Fixed-struct append-only audit stream** `audit/audit.jsonl`: `AuditEvent` carries actor/principal/credential/outcome attribution and **no field that accepts secret material** (GOV-03/GOV-04 structural support). Entries are appended, never rewritten.
- All record writes go through `writeJSON`; audit appends inside mutex-held methods use `appendAuditLocked` (deadlock-free single-lock discipline).
- Store construction fails closed: `OpenIdentityStore` refuses unusable roots rather than degrading.

## 5. Verification

| Requirement | Evidence |
|---|---|
| Identity/authority/knowledge storage separated | `TestID03IdentityAndKnowledgeStorageSeparation` PASS |
| Governance records cannot enter identity store | `TestID04GovernanceRecordsCannotEnterIdentityStore` PASS |
| Authority not inferred from identity/knowledge | `TestID04AuthorityNotInferredFromIdentityOrKnowledge` PASS (external `identity_test`) |
| User/service principals distinct | `TestID01…`, `TestID02…`, `TestSA01…` PASS |
| Deactivated principal cannot authenticate; terminal | `TestID05DeactivatedPrincipalCannotAuthenticate` PASS |
| WS-B-3 declared-principal contracts preserved | Pre-existing `TestDeclareAcceptsOpaqueIdentifiers`, `TestDeclareRefusals`, `TestRetiredPlaceholderSpelling`, `TestIsULID*` all PASS (unchanged files) |

All tests green at `f3edf0e`; full-suite regression evidence in D6.
