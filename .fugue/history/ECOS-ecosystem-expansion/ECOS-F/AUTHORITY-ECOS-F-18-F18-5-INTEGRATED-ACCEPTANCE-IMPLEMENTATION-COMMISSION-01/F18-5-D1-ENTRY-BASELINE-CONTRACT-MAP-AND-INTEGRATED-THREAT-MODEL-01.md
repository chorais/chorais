# F18-5-D1 — Entry Baseline, Contract Map and Integrated Threat Model

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5, Integrated Security, Trust, Registry and Mesh Acceptance
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Deliverable: F18-5-D1 of 12 (commission Instrument 1 §18)
Status: COMPLETE

## 1. Entry baseline verification (F18-5.0 checkpoint)

| Predecessor | Implementation of record | Status at F18-5 entry |
|---|---|---|
| F18-0 Architecture | `0fcfc303` | ACCEPTED GREEN |
| F18-1 Identity Foundation | `48b055d`, `f3edf0e` | ACCEPTED GREEN |
| CLI/CI-1 Security Foundation | `4d149ff` | ACCEPTED GREEN |
| F18-2 Delegation and Trust Fabric | `e6ed43b` | ACCEPTED GREEN |
| F18-2 Password Correction | `dd87774` | ACCEPTED GREEN |
| F18-3 Secure Service Foundation | `5ebd1e5` | ACCEPTED GREEN |
| CLI/CI-2 | Included in F18-3 | ACCEPTED |
| F18-4 Distributed Registry and PoC Mesh | `f6c1663` | ACCEPTED GREEN |

Verified at F18-5.0 entry: chorais HEAD `0ac39218` (issuance recording) clean; Lattice HEAD `f6c1663` tracked-clean; five issued instruments recorded verbatim; risk register established (12 risks, later extended to 13); thirteen pauses UNLIFTED; protected surfaces unchanged; scratch preserved; no material conflict.

Milestone lineage through execution:

| Lattice commit | Scope |
|---|---|
| `f6c1663` | Accepted F18-4 product baseline (entry baseline for F18-5) |
| `9d370b0` | F18-5 integration test infrastructure (6 paths, 4,714 insertions, zero product-line changes); stages F18-5.0–5.3 executed; material-conflict STOP captured |
| `e41f5ad` | Bounded corrective implementation (AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01): `internal/distregistry/store.go` equal-revision semantic-identical duplicate disposition + DUPX population + RI5-07 conversion. Only authorised product-line change. |

## 2. Contract map

Binding contracts consumed and preserved (no accepted predecessor contract silently modified):

| Contract | Integrated use | Preservation evidence |
|---|---|---|
| MSS-01..10 | Minimum secure-service requirements across all integrated operations | F18-3 service surface untouched; loopback-only binding preserved (MR5-01; F18-4 MESH population) |
| WS-B-3 governance authority | Governance refusal precedence over authentication, trust and delegation | IA5-12, E2E5-09, MR5-14 |
| F18-1 identity and credential lifecycle | Credential verification, expiry, revocation, principal suspension | IA5-01..05 |
| F18-2 delegation and Trust Fabric | Delegated execution, delegation/trust expiry and revocation, effective-authority intersection | IA5-06..11, RISK5-03 |
| F18-3 authenticated service admission | Fail-closed admission, 401/403 separation, typed refusals | E2E5-01..03, E2E5-07 |
| CLI/CI-1 and CLI/CI-2 | Explicit profile selection, secure client integration | E2E5-01..03 (real `lattice` binary built to `t.TempDir` and executed) |
| F18-4 registry and Mesh | Registry publication/discovery/synchronisation; three-node PoC Mesh over real loopback boundaries | RI5-01..12, MR5-01..14 |
| ADR-0151..0159 | Distributed registry architecture doctrine | D6 reconciliation (PS5-09) |
| Identity / authority / knowledge storage separation | Registry, credential, trust and audit roots isolated per node | MR5-02 |
| ET-1/ET-2 refusal conventions | Typed refusal envelopes across all boundaries | E2E5-06/07, MR5-03/04 |

## 3. Integrated threat model (TM5-01..20)

Each threat: preconditions, affected trust boundary, attack or failure scenario, existing mitigation, executed negative test, observed result, residual severity, successor disposition.

| ID | Threat | Preconditions | Trust boundary | Scenario | Existing mitigation | Executed negative test | Observed result | Residual | Successor disposition |
|---|---|---|---|---|---|---|---|---|---|
| TM5-01 | Authentication confused with authority | Valid or forged credential presented as execution grant | Service admission → execution | A credential holder treats (or a service treats) a 200 authentication outcome as permission to execute | Distinct authentication vs authorisation stages (401/403); governance evaluation after authentication | IA5-12 | Governance refusal overrides authentication and trust; authenticated + trusted call still refused | LOW | None — enforced at contract level |
| TM5-02 | Trust confused with governance permission | Valid peer trust relationship exists | Mesh peer → receiving-node governance | A trusted peer assumes (or the receiver treats) trust as an execution permission | evaluatePeer ordering; local governance decisive over any trust outcome | E2E5-09, RI5-11 | Valid trust with governance refusal → refused; discovery/confidence never creates permission | LOW | None |
| TM5-03 | Delegation scope escalation | Delegation chain exists | Delegation evaluation | Acting principal attempts to exceed delegated scope or splice an invalid chain | Bounded chain evaluation; effective-authority intersection | IA5-10, IA5-11 | Broken chain refused; authority never exceeds the intersection of applicable constraints | LOW | None |
| TM5-04 | Service credential impersonation | Service credential in attacker hands | Service/credential owner binding | Service credential rides a delegation whose acting principal is not its owner, impersonating a user | CredentialOwnerID preserved; delegation must bind exactly the credential owner | E2E5-08, RISK5-03 | Typed execution-refused; owner binding observed in both execution modes | LOW | None — carried as recorded contract |
| TM5-05 | Cross-node principal substitution | Same-named principal on two nodes; remote credential | Receiving-node principal resolution | Remote same-named credential substitutes for local principal identity | Node-qualified (not name-qualified) principal identity; per-node domains and grants | RISK5-01, RISK5-02, RISK5-06 | Remote same-named credential refused unauthenticated; local same-named credential refused at authorisation unless enrolled; attribution node-scoped | MEDIUM (TM4-08 carried) | Node-qualification formalisation reserved for successor work — see D7 |
| TM5-06 | Forged registry publisher | Attacker can publish through some surface | RegistryPolicy publication gate | Unauthorised principal publishes a record | Publication requires governed RegistryPolicy admission | RI5-02, RI5-12 | Unauthorised publication refused; unknown publisher fails closed | LOW | None for PoC; production enrolment deferred (SEC-005) |
| TM5-07 | Valid digest misused as authenticity proof | Attacker holds a structurally valid, correctly digested record | Publisher authenticity (transport + trust) | A correctly digested record from an unauthorised publisher is accepted because its digest verifies | Digest = integrity only; publisher admission independent of digest | RI5-03 (mandatory) | Structurally valid, correctly digested record from an unauthorised publisher REFUSED — integrity never treated as authenticity | MEDIUM (SEC-011 carried) | Record-level publisher authenticity deferred; SEC-011 successor obligation |
| TM5-08 | Registry discovery treated as authority | Record discovered on a registry | Discovery → execution authority | Discovered service/capability record treated as permission to execute | Discovery returns information only; execution still requires full chain | RI5-11 | Discovery confers no authority — executing against a discovered record without governed permission refused | LOW | None — enforced at contract level |
| TM5-09 | Mesh membership treated as authority | Peer enrolled in Mesh | Mesh membership → execution authority | Enrolled peer claims membership as execution permission | Membership ≠ permission; per-operation governance evaluation | RI5-11, MR5-14, E2E5-09 | No authority from membership or recovery; governance refusal decisive | LOW | None |
| TM5-10 | Stale credential reuse | Expired or revoked credential replayed | Credential lifecycle | Expired/revoked credential reused for authentication | Expiry and revocation enforced at verification | IA5-03, IA5-04 | Both refused | LOW | None |
| TM5-11 | Revoked delegation reuse | Revoked delegation replayed | Delegation lifecycle | Revoked delegation reused for execution | Revocation effective on subsequent requests | IA5-09 | Refused | LOW | None |
| TM5-12 | Stale trust during partition | Trust expires or is revoked during a network partition | Peer trust evaluation | Partitioned node continues exchanging on stale trust | No session reuse; trust evaluated per operation | MR5-08, RISK5-05 | Expired trust refused after interruption; only freshly reestablished trust admits exchange | MEDIUM (TM4-10 carried) | Revocation-lag exposure documented; see D7 |
| TM5-13 | Revoked registry-record resurrection | Older peer advertises a previously revoked record | Registry synchronisation | Anti-rollback or stale replay restores a revoked record | Terminal revocation; revision ordering; revocation propagation | RI5-10, DUPX-10, DUPX-11 | Revoked record cannot be resurrected; withdrawn record cannot be republished at any revision | LOW | None |
| TM5-14 | Duplicate distributed side effects | Same message delivered twice | Synchronisation idempotency | Duplicate delivery produces a second publication/audit side effect | IngestDuplicate no-op; duplicate-publication idempotency (corrected SEC-013) | MR5-11, DUPX-06, DUPX-07, DUPX-12 | No duplicate effects; single publication event; synchronisation idempotent after duplicate publication | LOW | None — corrected and evidenced |
| TM5-15 | Conflicting revision misresolution | Two different contents at equal revision | Conflict handling | Conflict silently resolved (e.g. last-write-wins) or misclassified as valid | Deterministic conflict quarantine; no implicit last-write-wins | RI5-09, MR5-13, DUPX-08 | Conflicting records quarantined, excluded from active resolution, evidence preserved | LOW | Conflict-resolution expansion deferred (SEC-007) |
| TM5-16 | Secret leakage across evidence surfaces | Secrets in flight during integrated operations | Audit / replay / registry / CLI output | Credential secret appears in registry metadata, audit evidence, replay or CLI output | Secret-free closed schemas at every boundary | PS5-10, PS5-11, PS5-12 | No secret in registry evidence, audit/replay, or CLI/service output | LOW | None — enforced at schema level |
| TM5-17 | Cross-boundary provenance loss | Integrated operation spans CLI → service → Mesh → registry | Provenance chain | Operation cannot be reconstructed across boundaries without exposing secrets | Secret-free closed audit streams at each surface; attribution envelope of record | PS5-01..PS5-08 | Positive and refusal provenance reconstructed; credential/delegation/trust/governance/receiving-node/registry-revision attributable; PR-1/PR-2/PR-5 documented evidence limitations recorded (D6) | MEDIUM (SEC-009 carried) | Cross-node provenance enrichment deferred; SEC-009 |
| TM5-18 | Governance refusal bypass | Governance refusal recorded on a resource | Governance evaluation | A later call path (trust change, Mesh operation, registry entry) bypasses the refusal | Refusal precedence enforced on every protected operation | IA5-12, E2E5-09 | Refusal precedence preserved across integrated paths | LOW | None |
| TM5-19 | Unsafe recovery after partition | Partition ends; nodes reconnect | Recovery protocol | Recovery accepts stale authorisation, restores revoked state or invents authority | Reauthenticate; reevaluate trust; reject stale revisions; preserve revocations; no authority invention | MR5-09, MR5-10, MR5-14, RISK5-04 | Recovery reauthenticates, reevaluates trust, enforces revocations applied during partition, creates no authority | MEDIUM (TM4-10 carried — revocation lag bounded to pre-reconnect window) | See D7 |
| TM5-20 | Unauthorised external-network exposure | PoC infrastructure reachable externally | Network binding | Accepted F18-3 endpoint or Mesh node becomes remotely accessible | Loopback-only binding everywhere; F18-3 endpoint untouched; Mesh transport a separate explicitly scoped adapter; environment closed set test-only | MR5-01 (loopback-only topology), F18-4 MESH loopback-binding refusals | All topology exchange over loopback; no public-network exposure; F18-3 service unchanged and loopback-only | LOW | Production transport security deferred (SEC-004); production federation NOT IMPLEMENTED (SEC-010) |

## 4. Threat-model disposition summary

- 20/20 threats assessed with executed negative tests.
- Residual severity: LOW × 15; MEDIUM × 5 (TM5-05/TM4-08, TM5-07/SEC-011, TM5-12/TM4-10, TM5-17/SEC-009, TM5-19/TM4-10).
- No unresolved HIGH or CRITICAL risk on any implemented surface.
- MEDIUM residuals are carried with documented successor dispositions — none is new to F18-5; each maps to an existing register entry (SEC-001, SEC-009, SEC-011) or a documented structural exposure (partition revocation lag).
- GREEN rule satisfied: no unmitigated HIGH/CRITICAL risk on implemented surfaces.

## 5. Integrated invariants mapping

| Invariant | Primary executed evidence |
|---|---|
| INV-01 Authentication does not create authority | IA5-12, E2E5-07 |
| INV-02 Trust does not create authority | E2E5-09, RI5-11 |
| INV-03 Delegation cannot create or expand authority | IA5-10, IA5-11 |
| INV-04 Registry discovery does not create authority | RI5-11 |
| INV-05 Mesh membership does not create authority | RI5-11, MR5-14 |
| INV-06 Remote assertions cannot override local governance | RISK5-02, E2E5-09 |
| INV-07 Revocation prevents subsequent authorised use | IA5-04, IA5-09, MR5-07, RISK5-04, RI5-10 |
| INV-08 A partition cannot create authority | MR5-05, MR5-14, RISK5-04 |
| INV-09 Historical provenance survives credential, trust and delegation invalidation | PS5-01, PS5-02, PS5-04, PS5-05 (refusal provenance reconstructable after invalidation — IA5-03/04/07/08/09 executed) |
| INV-10 Secrets do not enter knowledge, audit, replay or registry records | PS5-10, PS5-11, PS5-12 |
| INV-11 Effective authority never exceeds the intersection of applicable constraints | IA5-11, RISK5-03 |
| INV-12 Failure remains attributable, typed and fail-closed | E2E5-06/07, MR5-03/04/05/06, PS5-02 |

All twelve invariants evidenced through executed tests. Full per-case crosswalk in D10.

## 6. Stage checkpoints recorded

- **F18-5.0** — entry verification, contract reconciliation, integrated threat model: PASS (this deliverable). Recorded at the material-conflict STOP return and re-verified at resumption.
- **F18-5.1** — integrated identity/service/delegation/trust: PASS (IA5-01..12, D2).
- **F18-5.2** — CLI, service and Mesh integration: PASS (E2E5-01..10, D3).
- **F18-5.3** — registry integrity and distributed authority: PASS after bounded corrective implementation (RI5-01..12, DUP-COR-01..12, DUPX-01..12, D4).
- **F18-5.4** — partition, recovery and revocation: PASS (MR5-01..14, D5).
- **F18-5.5** — provenance, risk and readiness: PASS (PS5-01..12, RISK5-01..06, §F18-5-F, D6, D7, D8).
- **F18-5.6** — full regression, preservation and milestone return: PASS (D9–D12).

*End of F18-5-D1.*
