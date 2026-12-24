# F18-D3 — WS-S Trust Fabric Architecture and Security Addendum Reconciliation (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 — reconciles AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01 with the existing accepted Lattice contracts
- **Status:** COMPLETE (design-only — NO implementation released)

## 1. Design ground truth (existing accepted Lattice surface — from read-only inspection, no modification)

| Existing contract | Location | Status | F:18 relevance |
|---|---|---|---|
| Declared identity (identity by declaration, no issuance authority) | `internal/identity/declared.go` | Accepted | Foundation of Identity = Declared; WS-S extends identity lifecycle without granting issuance authority (R-18-4) |
| Platform auth/secret governance (PS-3 AUTH-1..9, PS-4 SEC-1..9) | `internal/platform/authsecrets.go` | Accepted | Existing closed Role catalogue (RoleNone/RoleDeploy/RoleConfig/RoleOps) and closed action catalogue A-1..A-14 — the substrate the WS-S authority model must preserve |
| PB-2 secrets-never-create-trust; PB-3 authentication-is-not-identity | `internal/platform/authsecrets.go` | Accepted | Directly extended by the Security Addendum: credentials attest identity, never grant authority (R-18-4); secrets never create trust (R-18-5) |
| Participation/Authority decisions + FB-GOVERNANCE-ROLE-ASSIGNMENT records | `internal/operator/permission.go`, `internal/operator/authority.go` | Accepted | Existing governance-evaluated authority pattern; the Authority Store design extends this, it does not replace it |
| Layer-A admission gate (ADR-0157 trust layers TR-LAYER-1) | `internal/authoritytrust/gate.go` | Accepted | Must be preserved by P5-R: every service request passes Layer-A admission; authentication failure cannot bypass admission (SEC-14, MSS-08) |
| Frozen-kernel config screening (refuses secret/identity/bypass-shaped keys) | `internal/platform/config.go` | Accepted | Guarantees no bypass-shaped configuration key can be introduced — hardens R-18-2; WS-S identity configuration must be designed to pass this screening |
| Exchange trust export/import seams (TS-1..4 from P5-D SCD) | `internal/exchange` + SCD-D1..D10 | Accepted (P5-D design) | P5-R integrates with these seams; seven P5-D forward gates (incl. replacing RejectAllAuthenticator/DenyAllAuthorizer/empty AuditSink) remain the realisation migration path |
| Registry family contracts (9 families, `contracts/families/`; `contracts/register.yaml` r18) + `internal/registry` + `resolve.go` + `family.go` + `internal/registryseam` | Lattice | Accepted | WS-I foundation (F18-D5) |

**Explicit gaps in the existing surface (design must close; implementation reserved):** no identity store, no authority store, no credential verifiers, no password/PAT/API-key material, no service-account principals, no delegation records, no session model, no network server (SDK is a pure-data facade; only outbound `http.Client` to Ollama in lrv/generation), no SDK version constant, no audit sink realisation. **No test-mode/bypass flags exist anywhere** — fail-closed doctrine is already structural.

## 2. Storage separation architecture (Security Addendum §1 — design)

Three logically separate stores with separate contracts and access paths. They may share infrastructure where justified, but never share unrestricted access paths or storage contracts.

| Store | Contents | Access-path rule |
|---|---|---|
| **Identity Store** | Users, service accounts, identity-provider references, credential verifiers (hash/digest only), account status, lockout state | Reachable only through the authentication boundary; never through knowledge/Engram APIs |
| **Authority Store** | Roles, permissions, role assignments, delegation grants, revocations, token scopes | Reachable only through the governance boundary (governance evaluator reads it; requests never write it) |
| **Knowledge Store** | Knowledge, relationships, Engrams, source provenance | Provenance may reference stable principal identifiers only; never credential material |

Mandatory rules adopted as design constraints: credentials never enter knowledge records or Engrams (SEC-11); role assignments never inferred from knowledge relationships; identity deletion/deactivation never silently destroys historical provenance (provenance retains principal IDs); WS-B-3 declared-principal and authority-binding contracts remain authoritative (F18-SEC-OPEN-09); PB-2 and PB-3 remain binding. Implementation acceptance: SEC-16.

## 3. Identity and credential lifecycle design (Security Addendum §2–§4)

### 3.1 Password lifecycle
- **Algorithm:** Argon2id (memory-hard); unique cryptographically random salt per password; versioned hashing parameters; configurable work factors; safe parameter migration; constant-time verification. No reversible encryption, no plaintext storage/logging. Server-side pepper only via an appropriate secrets-management system, never stored alongside hashes (deferred to the secrets-management design in §3.3).
- **Policy surface:** creation, change, forgotten-password reset, credential-compromise response, account recovery, risk-based expiry (no routine forced rotation without security rationale), lockout/abuse protection, session invalidation on reset, legacy-hash migration. Implementation acceptance: SEC-01..SEC-03.

### 3.2 API keys and PATs
- Cryptographically secure generation; verifier-only storage (keyed digest); reveal-once display; explicit scopes and resource boundaries; mandatory expiry; rotation with bounded overlap (revoked token never regains validity via family membership); immediate-or-bounded revocation; attribution records (token identity, owner, acting principal); audit of creation/use/rotation/revocation/expiry; never in logs, errors, provenance or replay (SEC-04, SEC-05, SEC-11).
- **Security distinction (design rule):** a PAT is a delegated credential, not unlimited user authority. Effective permissions are the intersection of: user's current authority · token's declared scopes · resource policy · delegation restrictions · revocation state (SEC-06, SEC-07; R-18-6).

### 3.3 Service accounts
First-class principals with: stable principal identity, accountable owner (organisation or responsible user), explicit purpose, permitted capabilities, credential lifecycle, expiry/revocation, suspension/deactivation, audit attribution. Prefer workload identity or short-lived credentials over long-lived static secrets where feasible. Not ordinary user records with naming conventions (SEC-06).

### 3.4 Secrets management boundary
Secrets live in a dedicated secrets-management boundary (design identifies the contract; the concrete system selection is an F18-1 implementation decision requiring its own release). Audit boundaries: credential events recorded in the audit boundary, never in knowledge storage (SEC-11/SEC-12; F18-SEC-OPEN-08).

## 4. Execution model design (Security Addendum §5–§6)

Two modes, explicitly distinguished:

| Mode | Acting principal | Authority source | Required record |
|---|---|---|---|
| A — Execute as service | Service principal | Service account's own permissions | Service identity, credential ID, governance decision, attribution |
| B — Execute on behalf of user | Delegated user authority | Validated, scoped delegation ∩ user's current authority ∩ token scope ∩ resource policy | Authenticated service identity · delegating user · effective acting principal · credential/token ID · delegation scope · authority decision · expiry/revocation state |

Critical rules (R-18-6): possession of an API key does not authorise impersonation; a user-owned PAT supports execution as its owning user within scope; a service-owned key must not confer authority to act as an arbitrary user; acting as another user requires separately validated delegation; the service never silently substitutes its own broader permissions. The Chorais as-user contract field list (calling client, credential identity, credential owner, acting principal, mode, requested capability, effective permissions, governance decision, attribution) is adopted as the MSS-06/MSS-07 record schema (F18-D4 §MSS-06/07). Implementation acceptance: SEC-07..SEC-10, SEC-13.

## 5. Trust Fabric architecture (OPENING-01 §3.1 — design)

Layered over the accepted WS-S F:15 remit, preserving ADR-0157 TR-LAYER-1:

| Trust layer | Design (F18-0) |
|---|---|
| Service Trust | Service identity lifecycle (MSS-01), attestation of service capabilities, health/assurance signals (MSS-02 assurance) — design only |
| System Trust | Trust policies for Lattice-internal principals and operations; System Trust Policies extension of the closed Role/Action catalogues — design only |
| Trust Exchange | Extension of the accepted exchange trust seams (TS-1..4): trust assertions travel with exchange payloads; revocation propagates through exchange — design only |
| Lattice-to-Lattice Trust | Node identity + mutual trust establishment for WS-I cross-node operations (F18-D5 §5); revocation and re-establishment semantics — design only |
| Provider Trust | Provider principals remain subject to declared-identity + governance evaluation; provider trust never bypasses Layer-A — design only |
| Attestation / Federation | Attest-never-grant (F:15 constraint preserved): attestation supplies evidence; governance decides. Federation deferred as bounded design in F18-D8 (F18-2 scope) |

**Delegation and revocation (MSS-07):** delegation chains validated end-to-end (grantor authority → grant scope → grantee eligibility → token scope → resource policy); expiry at every hop; revocation cascades (revoking a delegation invalidates downstream exercise; SEC-09); authority intersection computed at decision time, never cached across revocation points.

**Security failure behaviour (MSS-08):** default-deny; authentication failure fails closed and cannot bypass Layer-A admission (SEC-14); authorisation refusal is a typed governance refusal (never an error masquerading as empty success); credential revocation/expiry fail closed (SEC-04); no blind retries on uncertain external outcomes; service interruption surfaces typed failure with attribution; provenance records preserved on failure paths.

**Provenance and audit (MSS-06):** every governed operation records authenticated principal, acting principal, service identity, credential ID, governance decision, source attribution — in the audit boundary, never in knowledge storage (SEC-11/SEC-12); retention boundaries specified in F18-D4 §MSS-06.

## 6. Security Addendum reconciliation table

| Addendum requirement | Existing contract coverage | Design coverage (this deliverable) | Gap → destination |
|---|---|---|---|
| Storage separation | PB-2, frozen-kernel screening | §2 store model + access-path rules | Realisation: F18-1 (SEC-16) |
| Password lifecycle | none exists | §3.1 Argon2id design | F18-1 (SEC-01..03) |
| API keys / PATs | none exists | §3.2 lifecycle + intersection rule | F18-1 (SEC-04..05) |
| Service accounts | none exists | §3.3 first-class principal model | F18-1 (SEC-06) |
| Direct/delegated execution | none exists | §4 two-mode model | F18-2 (SEC-07..10, SEC-13) |
| Chorais as-user contract | WS-B-3 declared principal | §4 field schema | F18-2; consumer integration remains ECOS-G |
| Secrets/audit boundaries | PS-4 SEC-1..9 | §3.4 | F18-1/F18-2 (SEC-11/12) |
| WS-B-3 and governance contracts preserved | WS-B-3 M-B3-1..6 PASS; operator authority records | §1 reconciliation — preserved as authoritative | F18-SEC-OPEN-09 evidence in F18-D9 |
| Attestation/federation | attest-never-grant (F:15) | §5 attestation design; federation bounded | F18-2 design realisation |

## 7. SEC-01..SEC-16 specification (future implementation acceptance — design mapping)

| Test | Specified by | F:18 destination |
|---|---|---|
| SEC-01 approved salted password hashing | §3.1 (Argon2id, per-password salt, versioned params) | F18-1 |
| SEC-02 identical passwords → distinct hashes | §3.1 (unique random salt) | F18-1 |
| SEC-03 reset invalidates credentials/sessions | §3.1 (session invalidation on reset) | F18-1 |
| SEC-04 expired/revoked PATs fail closed | §3.2 | F18-1 |
| SEC-05 rotation enforces authorised overlap | §3.2 (bounded overlap; revoked ≠ valid) | F18-1 |
| SEC-06 service accounts bounded | §3.3 | F18-1 |
| SEC-07 service keys cannot impersonate users | §4 (impersonation prohibition) | F18-2 |
| SEC-08 valid delegated as-user succeeds | §4 mode B | F18-2 |
| SEC-09 revoked delegation prevents execution | §5 revocation cascade | F18-2 |
| SEC-10 distinct user/service attribution | §4 record schema | F18-2 |
| SEC-11 secrets never in knowledge/logs/replay | §2/§3.4/§5 | F18-1/F18-2 |
| SEC-12 provenance references identity safely | §2 provenance rule | F18-2 |
| SEC-13 cross-tenant/system confusion fails closed | §4/§5 default-deny | F18-2 |
| SEC-14 authn failure cannot bypass admission | §5 Layer-A preservation (ADR-0157 gate) | F18-3 (P5-R) |
| SEC-15 service identity rotation/revocation enforced | §5 Service Trust lifecycle | F18-2 |
| SEC-16 storage separation verified | §2 | F18-1 |

## 8. Verdict

WS-S Trust Fabric architecture is **DESIGN-COMPLETE at F18-0 level** against the Security Addendum requirements, grounded in preserved accepted contracts (declared identity, PS-3/PS-4, PB-2/PB-3, operator authority records, Layer-A gate, frozen-kernel screening). Realisation is RESERVED for F18-1/F18-2 under separate Authority release. No product code, configuration, security policy or protected surface was or may be changed by this design.
