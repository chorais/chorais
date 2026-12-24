# F18-1-D4 — API-Key / PAT Lifecycle and Service-Account Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-1.3 (API keys, PATs and service accounts)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Credential lifecycle (`internal/identity/credential.go`, F18-1-C)

| Property | Implementation |
|---|---|
| Generation | `NewSecret` — 256-bit `crypto/rand`, `latt_` + base64url presentation form |
| Storage | **Verifier-only**: SHA-256 hex digest persisted; plaintext secret never written to disk |
| Reveal-once | Secret returned only by `CreateCredential`; `CredentialIDFromDigest` derives the credential identity (`cred-` + digest[:16]) from the verifier, so the ID itself leaks no secret |
| Ownership | `CreateCredential` refuses a credential with no owning principal; principal must exist and be active |
| Expiry | **Mandatory** — `ExpiresAt` required, must be future-dated relative to a **declared** `Now` (no hidden clock anywhere in the package) |
| Scopes | At least one explicit, non-empty, duplicate-free scope; unscoped credentials refused |
| Rotation | `RotateCredential(id, newExpiresAt, overlap, now)` — governed and attributable; predecessor validity shortened to `now+overlap`, **bounded by the original expiry** (overlap can never extend credential life); negative overlap refused |
| Revocation | `RevokeCredential(id, actor, now)` — terminal and fail-closed; double-revocation refused; actor attribution recorded |
| Use attribution | `RecordCredentialUse` records use against the credential record |
| Audit | Create / rotate / revoke / use events all attributed through the audit stream |

## 2. Binding limitation honoured (governance boundary)

A PAT or API key **authenticates a credential-bearing principal** — it does not independently grant permissions. `EffectiveScopes(credentialScopes, grantedScopes)` intersects credential scopes with governance-granted scopes; the credential is the narrower term (KEY-06; GOV-01/GOV-02 in D5). **A service-owned credential must not and cannot permit arbitrary user impersonation** — delegated `ModeOnBehalfOfUser` is refused at every surface in F18-1 (SA-04), with delegated execution remaining F18-2 scope; no partially governed impersonation pathway exists.

## 3. Service accounts (F18-1-D)

First-class service principals in the same store of record:

- Stable declared identity (DP-ID-A preserved; no minting).
- **Accountable owner** (`OwnerID`, never self) and declared **purpose** — validated at creation (`ValidatePrincipal`; SA-01).
- Governed credential lifecycle identical to user credentials (expiry, rotation, revocation) — SA-02 proves a service credential authenticates **only its own principal**.
- Suspension and terminal deactivation via `SetPrincipalStatus` with actor attribution — suspended service accounts fail closed (SA-03).
- Execution modes **represented** (`ModeAsService`, `ModeOnBehalfOfUser`): `Authenticate` accepts as-service execution under the credential's principal; delegated as-user execution is refused everywhere (F18-2 scope).

## 4. Test evidence (all PASS at `f3edf0e`)

| Case | Test | Demonstrates |
|---|---|---|
| KEY-01 | `TestKEY01GeneratedSecretsAreCryptographicallyRandom` | Secrets are `crypto/rand`-derived, high-entropy, unique |
| KEY-02 | `TestKEY02PlaintextSecretNotRecoverableFromStorage` | Only verifier digest persisted; plaintext unrecoverable |
| KEY-03 | `TestKEY03ExpiredCredentialFails` | Expired credential fails closed |
| KEY-04 | `TestKEY04RevokedCredentialFails` | Revoked credential fails closed |
| KEY-05 | `TestKEY05RotationPreservesOnlyAuthorisedOverlap` | Rotation overlap bounded by original expiry; unrelated credentials unaffected |
| KEY-06 | `TestKEY06CredentialScopeCannotExceedPrincipalAuthority` | Credential scope cannot exceed principal authority |
| SA-01 | `TestSA01ServicePrincipalHasExplicitOwner` | Owner + purpose mandatory; self-ownership refused |
| SA-02 | `TestSA02ServiceCredentialAuthenticatesOnlyItsPrincipal` | Service credential binds to exactly its principal |
| SA-03 | `TestSA03SuspendedServiceAccountFailsClosed` | Suspended service account fails closed |
| SA-04 | `TestSA04ServiceKeyCannotImpersonateArbitraryUsers` | Delegated as-user mode refused; no impersonation pathway |

SEC crosswalk: SEC-04 → KEY-03/KEY-04; SEC-05 → KEY-05; SEC-06 → KEY-06 (+ governance tests); SEC-07 → SA-04; SEC-15 → KEY-04/KEY-05. Full table in D6.
