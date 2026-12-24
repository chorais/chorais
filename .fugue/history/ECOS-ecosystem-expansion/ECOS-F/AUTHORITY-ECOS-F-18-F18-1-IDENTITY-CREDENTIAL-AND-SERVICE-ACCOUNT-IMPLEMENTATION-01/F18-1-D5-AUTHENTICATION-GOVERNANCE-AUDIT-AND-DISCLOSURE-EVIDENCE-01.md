# F18-1-D5 — Authentication, Governance, Audit and Disclosure Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-1.4 (security integration — authentication and authority boundary)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Authentication boundary (`internal/identity/authentication.go`, F18-1-E)

`IdentityStore.Authenticate(secret string, mode ExecutionMode, now time.Time) (AuthContext, error)` — explicit `Now` parameter, no hidden clock.

**Uniform typed refusal:** every failure path — unknown/malformed secret, expired credential, revoked credential, suspended principal, deactivated principal, undeclared execution mode, delegated mode — folds into **one uniform ET-1 refusal** (`store.ET1("authenticate", ClassCredentialVerifier, …)`). No existence or state oracle is exposed: a caller cannot distinguish "unknown secret" from "revoked credential" from the error alone. Precise internal reasons are recorded in the audit stream for governed inspection.

**`AuthContext` carries identity and credential attribution only:**

```go
AuthContext{PrincipalID, Kind, CredentialID, Scopes, Mode}
```

— **no authority field**. WS-B-3 is structurally enforced: *Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.* Authentication cannot carry, imply, or expand authority.

**Delegated mode refused:** `ModeOnBehalfOfUser` is refused at every surface (F18-2 scope; SA-04). No partially governed impersonation pathway exists.

**Scope intersection:** `EffectiveScopes(credentialScopes, grantedScopes)` returns the intersection; a credential can never exceed its principal's governance-evaluated authority.

## 2. Governance linkage (real operator evaluation)

The governance-negative tests execute against a **real `operator` session** — not a mock. They live in the **external `identity_test` package** (`governance_test.go`) because `operator` imports `identity`; an internal test importing `operator` would be an import cycle.

| Case | Test | Demonstrates |
|---|---|---|
| GOV-01 | `TestGOV01AuthenticationDoesNotBypassGovernance` | An authenticated principal with **no ACTIVE role assignment** is REFUSED by `Session.EvaluateAuthority` for Review / Promote / Escalate — authentication establishes identity only |
| GOV-02 | `TestGOV02InsufficientAuthorityProducesGovernanceRefusal` | Insufficient authority produces the governance refusal (default-deny preserved; refusal precedence untouched) |
| ID-04 (governance half) | `TestID04AuthorityNotInferredFromIdentityOrKnowledge` | Role assignments are not inferable from identity or knowledge records; evaluation against an undeclared operation refuses |

Existing WS-B-3 contracts are untouched: `internal/operator` is absent from the change set and its pre-existing tests pass in the full suite (D6).

## 3. Audit attribution

- `audit/audit.jsonl` — append-only JSONL, fixed `AuditEvent` struct: actor, principal, credential, operation, outcome. No field accepts secret material (structural exclusion, not a convention).
- Credential lifecycle events (create/rotate/revoke/use) and principal lifecycle events (create/status change) are attributed. GOV-05: `TestGOV05ActorAndCredentialAttributionPreserved` verifies actor and credential attribution survives and remains distinct (SEC-10).

## 4. Disclosure controls

| Requirement | Evidence |
|---|---|
| GOV-03 — secrets absent from logs and error payloads | `TestGOV03SecretsAbsentFromLogsAndErrorPayloads` PASS — typed ET-1 refusals and audit events carry no secret material |
| GOV-04 — credential material absent from knowledge records | `TestGOV04CredentialMaterialAbsentFromKnowledgeRecords` PASS (external package — real knowledge-store surfaces) |
| Uniform refusal prevents state disclosure | Single ET-1 form for all authentication failures |
| Credential ID derives from verifier digest | `cred-` + digest[:16] — presentation secret never derivable from any stored or transmitted identifier |

## 5. Fail-closed inventory (AC-13 population)

| Condition | Behaviour | Evidence |
|---|---|---|
| Unknown / malformed secret | Uniform ET-1 refusal | authentication failure paths (TS-04) |
| Expired credential | Refusal | KEY-03 |
| Revoked credential | Refusal | KEY-04 |
| Suspended principal | Refusal | SA-03 |
| Deactivated principal | Refusal (terminal) | ID-05 |
| Delegated mode requested | Refusal | SA-04 |
| No privileged anonymous fallback | None exists anywhere in the package | Package-wide; no bypass surface implemented |

All listed tests PASS at `f3edf0e`; regression posture in D6.
