# F18-2-D4 — Direct and Delegated Execution Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-2.3 (direct/delegated execution and attribution)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Execution attribution contract

`ExecutionAttribution` (`internal/trustfabric/execution.go`) is the complete, secret-free attribution record of every resolved execution: `ExecutionMode`, `CallingPrincipalID`/`Kind`, `CredentialID`, `CredentialOwnerID`, `ActingPrincipalID`, `DelegatingPrincipalID` (delegated only), `DelegationID` (delegated only), `EffectiveScopes`, `EffectiveResourceRestrictions`, `EffectiveExpiry`, and `GovernanceGrantsUsed`.

## 2. Execute-as-service — `ResolveServiceExecution(is, ServiceExecutionRequest)`

The service principal acts under its own evaluated authority:

- The presented credential is verified through the **F18-1 authentication boundary unchanged** (`identity.Authenticate` with `ModeAsService`).
- Effective scope = `identity.EffectiveScopes(credential scopes, caller-supplied governance grants)`.
- **Zero governance grants ⇒ refusal:** if no governance-granted authority intersects the credential scopes, execution refuses with a typed refusal stating that authentication cannot establish authority (EXEC-01, EXEC-07). Authentication never mints authority (WS-B-3 preserved).

## 3. Execute-on-behalf-of-user — `ResolveDelegatedExecution(is, DelegatedExecutionRequest)`

The calling service acts under a valid delegation:

- The service credential is verified **directly** (digest lookup, active status, future expiry, active owning principal). The F18-1 posture that `identity.Authenticate` refuses the delegated mode everywhere is **preserved, not bypassed** — delegated mode is implemented here, at the trust-fabric boundary, as the accepted F18-2 contract.
- **No delegation declared ⇒ refusal:** a service credential alone can never act as a user (EXEC-03, SA-04).
- **Acting-principal equality:** the leaf delegation's `ActingID` must exactly equal the credential's owning principal — no service credential can ride a delegation issued to another principal, and no cross-principal confusion is possible (SEC2-05).
- The **full chain is validated** (D3) before any resolution succeeds.
- Effective scope = delegator's current governance grants ∩ every chain scope ∩ credential scope, minus the chain's resource restrictions; empty ⇒ refusal.
- Effective expiry = min(chain expiry, credential expiry).
- Credential use is attributed (`RecordCredentialUse`) and the audit stream records mode, acting principal, credential and delegation identity.
- **Uniform refusal surface:** every failure path folds into one typed, oracle-free refusal — `ET-1 execution-resolve [AT-DELEGATION]: delegated execution refused: the presented execution context is not accepted` — with the precise internal reason attributed only in the audit stream (SEC2-07). No caller can distinguish which credential, principal, delegation or state caused a refusal from the error surface alone.

## 4. Impersonation prohibitions (F18-2-C restrictions)

| Prohibition | Enforcement |
|---|---|
| Service key alone impersonates a user | Missing/empty `DelegationID` refuses (EXEC-03) |
| Service key rides another principal's delegation | `leaf.ActingID != credential owner` refuses (SEC2-05) |
| A PAT independently grants delegation | PATs authenticate only; delegation issuance is a separate governed act with identity validation (DEL-05, D2 §2) |
| Delegation bypasses resource governance | Resource restrictions subtract from effective scope; governance refusal precedence preserved (EXEC-08, TRUST-07) |
| Revoked/expired delegation reuse | Chain validation refuses at any point (DEL-04, CHAIN-06, EXEC-04, EXEC-05) |

## 5. Test evidence (`internal/trustfabric/execution_test.go`)

| Case | Result | Evidence |
|---|---|---|
| EXEC-01 Execute-as-service uses service authority | PASS | `TestEXEC01ExecuteAsServiceUsesServiceAuthority` |
| EXEC-02 Valid as-user delegation succeeds | PASS | `TestEXEC02ValidDelegatedExecutionSucceeds` |
| EXEC-03 Service key alone cannot impersonate | PASS | `TestEXEC03ServiceKeyAloneCannotImpersonate` |
| EXEC-04 Expired delegation blocks execution | PASS | `TestEXEC04ExpiredDelegationBlocksExecution` |
| EXEC-05 Revoked delegation blocks execution | PASS | `TestEXEC05RevokedDelegationBlocksExecution` |
| EXEC-06 Acting principal and service both attributed | PASS | `TestEXEC06ActingPrincipalAndServiceBothAttributed` |
| EXEC-07 Credential scope limits delegated authority | PASS | `TestEXEC07CredentialScopeLimitsDelegatedAuthority` |
| EXEC-08 Resource policy refusal preserved | PASS | `TestEXEC08ResourcePolicyRefusalPreserved` |

8/8 PASS. Command of record: `GOPROXY=off go test ./internal/trustfabric -run 'TestEXEC' -v`.
