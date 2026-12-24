# F18-3-D3 — Delegated Execution and Revocation at the Boundary

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stage:** F18-3.2 · **Gates served:** AC-07, AC-08, AC-09 · **Evidence:** DEX-01..06, SVC-05, INT-05, SEC3-03/08

## 1. Execution modes — F18-2 semantics projected exactly

The boundary adds no delegation semantics of its own. `resolve()` delegates to the accepted F18-2 trust-fabric contracts unchanged:

- **Execute-as-service** — `trustfabric.ResolveServiceExecution(is, {Secret, GrantedScopes, Now})`: the service principal acts under its own evaluated authority. Authentication alone is insufficient: when no governance-granted authority intersects the credential scopes, execution is refused (authentication cannot establish authority — WS-B-3 preserved).
- **Execute-on-behalf-of-user** — header `Lattice-Delegation-ID` present → `trustfabric.ResolveDelegatedExecution(is, {Secret, DelegationID, DelegatorGrantedScopes, Now})`: the calling service acts under a valid delegation, with the full chain validated (bounded depth, cycle detection, scope/expiry intersection, revocation propagation) and effective authority computed as the accepted intersection.

A request in `on-behalf-of-user` mode without `Lattice-Delegation-ID` is refused 400 before any authority evaluation.

## 2. Test evidence (DEX population, 6/6 PASS)

| Test | Behaviour verified |
|---|---|
| DEX-01 | Valid as-user delegation executes with intersected authority (delegation + credential + delegator grants all carry `lattice:test` + `lattice:thin`; effective scope is the intersection) |
| DEX-02 | Service key alone cannot act as a user — `on-behalf-of-user` without a delegation → 403 execution-refused |
| DEX-03 | Expired delegation blocks execution at the boundary (1ms-lifetime delegation + real-clock expiry) |
| DEX-04 | Revoked delegation (`RevokeDelegation(id, actor, now)`) blocks execution at the boundary |
| DEX-05 | Credential scope limits delegated authority at the boundary (narrower credential cannot widen the delegation) |
| DEX-06 | Suspended delegating principal blocks execution (`SetPrincipalStatus` → `identity.StatusSuspended`) |

## 3. Revocation effective for subsequent requests (AC-09)

Revocation at every layer is effective for subsequent requests, verified end to end:

- SVC-05 — credential revocation (`identity.RevokeCredential`) → subsequent request refused 401.
- DEX-04 — delegation revocation (`RevokeDelegation`) → subsequent request refused 403.
- DEX-06 — principal suspension → subsequent request refused 401.
- INT-05 — profile-level revocation (`root.Revoke(name, now)` in the CLI/CI-1 root) → the next CLI service call fails closed through `ResolveSecret` and the service refuses the (then-invalid) credential with the closed envelope. CLI exit code 1, typed refusal, no fallback.
- SEC3-08 — missing trust/delegation data (unknown delegation ID) fails closed at the boundary.
- SEC3-03 — cross-principal credential confusion refused (acting-principal equality preserved from F18-2).

Historical provenance remains intact: revocation and suspension never rewrite or erase records; they only change evaluation outcomes for subsequent requests (F18-1/F18-2 semantics, unchanged).

## 4. No new delegation semantics / no durable-session expansion

- No durable session exists: every request re-resolves identity, delegation and authority from the stores. EFF-04 verifies attribution and authority evaluation do not survive across requests as privileged state.
- No delegation issuance, chaining or trust-policy API was added, removed or altered; `internal/trustfabric` is byte-identical to the accepted F18-2 state (`5ebd1e5` touches none of it).
- The F18-1 `identity.Authenticate` delegated-mode refusal remains preserved and un-bypassed: delegated execution exists only at this trust-fabric boundary, exactly as accepted in F18-2.

## 5. Outstanding concerns

None on this surface. Note for successors: the accepted F18-2 `MaxDelegationChainDepth = 4` and chain-validation semantics apply unchanged at the boundary; any future change to them is a WS-B-3/F18-2 contract change requiring its own Authority act.
