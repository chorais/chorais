# F18-2-D1 — Entry Baseline and Implementation Impact Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Parent:** AUTHORITY-ECOS-F-18-F18-2-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-01
**Stage:** F18-2.0 (entry baseline, contract map and threat assessment)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Entry baseline verification

| Lane | Entry state | Verification |
|---|---|---|
| lattice (implementation) | `4d149ff` = accepted CLI/CI-1 implementation HEAD; 3 commits over the untouched F:17 baseline tag `ecos-f17-wsg-accepted-preservation-baseline` (`d50c2f8`) | Tag re-verified intact at entry and at return; `git status` at entry showed zero tracked modifications, 27 pre-existing scratch entries preserved |
| chorais (governance) | `4fe7433a` — F18-2 release recorded; all three F18-2 instruments ISSUED / OPERATIVE; REL-01..REL-11 11/11 PASS | Release receipt at `AUTHORITY-ECOS-F-18-F18-2-IMPLEMENTATION-RELEASE-RECEIPT-01.md`; verbatim record at `AUTHORITY-ECOS-F-18-F18-2-IMPLEMENTATION-RELEASE-RECORDED-VERBATIM-01.md` |

REL-01..REL-11 were verified 11/11 PASS at the release recording (`4fe7433a`) and re-checked at F18-2.0 and again at F18-2.5 return: ECOS-F:18 OPEN / ACTIVE; F18-0 ACCEPTED GREEN (`0fcfc303`); F18-1 ACCEPTED GREEN (`48b055d` + `f3edf0e`, governance `69d54804`); CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS (`4d149ff`, governance `29dfa3d2`); all three draft instruments present and unchanged at `74f6b95d`; MSS-01..10 accepted; WS-B-3 binding; protected surfaces and thirteen pauses unchanged; repository state and scratch inventoried; no conflicting later act.

## 2. Pre-implementation trust estate (F18-2.0 inventory)

Before F18-2 the lattice repository contained **no delegation, trust, attestation or trust-policy surface of any kind**. A full-package inventory (`go list ./...`, grep for `delegat|trust|attest` across `internal/`) confirmed:

| Surface | Pre-F18-2 state |
|---|---|
| `internal/identity` | F18-1 identity/credential store: principals, Argon2id verifiers, scoped API-key/PAT credentials, fail-closed `Authenticate` with `ModeAsService`/`ModeOnBehalfOfUser` modes — delegated mode refused everywhere (F18-2 preserve-point) |
| `internal/operator` | WS-B-3 governance evaluation (`Session.EvaluateAuthority`) — authority is governance-evaluated, never authentication-derived |
| `internal/store` | `ET1`/`ET2` typed-error convention — consumed, not modified |
| Delegation / trust / attestation | **Absent** — F18-2 creates the entire surface |
| Knowledge / Engram storage | Untouched — no trust record class exists in any knowledge class set |

## 3. Implementation impact ledger — complete change set

Full change surface `4d149ff..HEAD` (F18-2): **9 new paths, 3005 lines, zero modifications to any existing file.**

| Path | Change | Stage | Purpose |
|---|---|---|---|
| `internal/trustfabric/truststore.go` | Added (199) | F18-2.1 | File-backed TrustStore of record: closed AT-* class set, `EnforceTrustStorageSeparation`, restrictive permissions, append-only secret-free audit stream |
| `internal/trustfabric/delegation.go` | Added (~420) | F18-2.1–2.2 | `DelegationRecord`, governed `IssueDelegation`, `RevokeDelegation`, `EvaluateDelegationChain`, `IntersectScopes` |
| `internal/trustfabric/execution.go` | Added (245) | F18-2.3 | `ExecutionAttribution`, `ResolveServiceExecution`, `ResolveDelegatedExecution`, uniform oracle-free refusal |
| `internal/trustfabric/trust.go` | Added (~610) | F18-2.4 | Trust kinds/status, `EstablishTrust`/`RevokeTrust`, `EstablishAttestation`/`RevokeAttestation`, `CreateTrustPolicy`, five-component `EvaluateTrust` decision |
| `internal/trustfabric/fabric_test.go` | Added (~140) | F18-2.5 | Shared test helpers (store construction, `writeFile`, refusal assertions) |
| `internal/trustfabric/delegation_test.go` | Added (~490) | F18-2.5 | DEL-01..08 + CHAIN-01..08 (16 cases) |
| `internal/trustfabric/execution_test.go` | Added (~300) | F18-2.5 | EXEC-01..08 (8 cases) |
| `internal/trustfabric/trust_test.go` | Added (~350) | F18-2.5 | TRUST-01..08 (8 cases) |
| `internal/trustfabric/lifecycle_test.go` | Added (~360) | F18-2.5 | SEC2-01..08 (8 cases) |

**Surfaces verified untouched** (absent from the change set): `internal/identity` (all 7 files), `internal/operator`, `internal/store`, `internal/iceberg`, all knowledge/Engram storage, `cmd/**`, `~/.lattice` profile surfaces (CLI/CI-1), `docs/adr/` (pause #9), `tests/results/**`, all pins.

## 4. Contract map (F18-2.0)

- **WS-B-3** ("Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.") — preserved by construction. Trust-fabric resolution consumes governance-evaluated grants **supplied by the caller**; no trust-fabric function evaluates or mints authority. `ExecutionAttribution.GovernanceGrantsUsed` records grants that survived intersection; empty intersection fails closed (EXEC-01 negative, EXEC-08).
- **F18-1 credential contracts** — preserved unchanged: delegated `ModeOnBehalfOfUser` remains refused in `identity.Authenticate` (the F18-2 delegation path verifies the service credential directly and never re-opens that refusal); `identity.EffectiveScopes` reused as the sole scope-intersection primitive; credential lookup/revocation/expiry consumed read-only.
- **MSS-01..10** — accepted design baseline untouched; F18-2 implements the delegation/trust slice only; no network service exposure.
- **Storage separation** — the F18-0 three-domain rule (identity / authority-trust / knowledge) made executable: `EnforceTrustStorageSeparation(trustRoot, identityRoot, knowledgeRoot)` refuses coincidence or nesting in any direction; the TrustStore's closed AT-* class set refuses FA-* knowledge, FB-* governance and ID-* identity classes by construction (SEC2-06).
- **CLI-SEC Option C** — L1 isolated in-process tests throughout (per-test `t.TempDir` stores, fabricated instants); no network, no real principals beyond F18-1 in-process stores.
- **Session/credential invalidation** — §F18-2-E reconciliations implemented for credential revocation → dependent delegation (SEC2-02), principal suspension (SEC2-03), deactivation terminality with provenance preservation (SEC2-04), and fail-closed missing trust data (SEC2-08). Password-reset invalidation (SEC2-01) is **BLOCKED** by a material defect in the accepted F18-1 `VerifyPassword` API — see D7 §3 and D8 §2 (§16 STOP).

## 5. Threat assessment (F18-2.0)

Threats carried into the implementation and their dispositions (evidence in D6):

| Threat | Disposition | Evidence |
|---|---|---|
| Delegation-created authority | Refused by construction: effective authority ≤ intersection(delegator governance grants, every chain scope, credential scope, resource policy); empty intersection fails closed | DEL-06, EXEC-07, EXEC-08, CHAIN-04 |
| Anonymous / self-authorising delegation | Refused at issuance | DEL-05 |
| Unbounded / cyclic chains | Bounded depth + cycle detection + continuity validation; ambiguous chains fail closed | CHAIN-02, CHAIN-03, CHAIN-07, CHAIN-08 |
| Service-credential impersonation of arbitrary users | Acting principal of the leaf delegation must equal the credential's owning principal; service key without delegation refused | EXEC-03, SEC2-05 |
| Cross-principal authority confusion | Chain continuity `d.ActingID == child.DelegatorID` validated leaf→root; acting-principal/credential-owner equality | SEC2-05, CHAIN-07 |
| Trust as authority bypass | Governance refusal overrides an otherwise-permitted trust decision | TRUST-07 |
| Unexplained trust decisions | Five explained components (Identity / Credential / Attestation / Authority / Delegation) with per-component reasons; never a single unqualified Boolean | TRUST-01 |
| Secret disclosure into trust storage / audit / logs | Closed fixed-struct audit record with no secret-accepting field; secrets absent from trust records and errors | TRUST-08, SEC2-06, SEC2-07 |
| Oracle leakage through refusal surfaces | One uniform typed refusal for all delegated-execution failure paths; precise reason attributed only in the audit stream | SEC2-07 |
| Revoked/expired delegation or trust reuse | Terminal revocation, expiry intersection, revocation propagation along chains | DEL-03/04, CHAIN-05/06, TRUST-03/04 |
| Stale state after revocation events | Credential revocation invalidates dependent delegated execution; suspension blocks execution; deactivation terminal | SEC2-02, SEC2-03, SEC2-04 |
| Missing trust data | Fail closed | SEC2-08 |

## 6. Boundary compliance

No F18-3 P5-R network service exposure; no F18-4 Distributed Registry or PoC Mesh; no F18-5 integration; no CLI/CI-2 service integration; no ECOS-G work; no Chorais/Python as-user integration; no OAuth/OIDC federation; no new knowledge or Engram semantics; no new Chord grammar; no CI workflow creation; no CLI profile changes; no protected-surface modification; no standing pause lifted; no remote push.
