# F18-4-D1 — Entry Baseline, Contract Map, Topology Design and Distributed-Systems Threat Model

Milestone: F18-4 Distributed Registry and PoC Mesh
Stage: F18-4.0 checkpoint (commission §11, F18-4.0 mandatory exit evidence)
Instrument of record: AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / OPERATIVE)
Executor: Zed (FM-M7 Fugue-Fast)

---

## 1. Entry verification (CK-01, CK-02)

Condition | Evidence | Disposition
--- | --- | ---
Lattice HEAD descends from accepted F18-3 implementation | `5ebd1e5` — commit message of record, zero tracked modifications at entry; lineage `5ebd1e5` ← `dd87774` ← `e6ed43b` ← `4d149ff` ← `48b055d`/`f3edf0e` | PASS
Chorais F18-4 recording commit | `d1cf1943` — five instruments recorded verbatim, F18-3 closure, reconciliation addendum, state lane (session-log §19, tranche-map, INDEX 488) | PASS
F18-0 architecture | ACCEPTED GREEN of record | PASS
F18-1 identity foundation | ACCEPTED GREEN of record; corrected `PasswordVerificationResult{Verified, NeedsRehash}` contract in force (`internal/identity`) | PASS
CLI/CI-1 | ACCEPTED GREEN of record | PASS
F18-2 Delegation and Trust Fabric | ACCEPTED GREEN / CLOSED of record; `internal/trustfabric` consumed unchanged | PASS
F18-3 Secure Service Foundation | ACCEPTED GREEN / CLOSED of record; `internal/service` consumed unchanged; loopback-only boundary BINDING (§9) | PASS
CLI/CI-2 | ACCEPTED / OBLIGATIONS DISCHARGED (TS-15, CLI-T02) | PASS
WS-B-3 authority contracts | Binding; governance refusal precedence preserved; `internal/operator` untouched | PASS
MSS-01..10 | Accepted; reconciled in §3 below | PASS
Thirteen standing pauses | Verified UNLIFTED (receipt and entry verification `F18-4-RECEIPT-AND-ENTRY-VERIFICATION-01.md`) | PASS
F18-3 matrix-count discrepancy | Reconciled additively (`F18-3-TEST-MATRIX-COUNT-RECONCILIATION-ADDENDUM-01.md`, chorais commit `d1cf1943`); canonical 46 cases all evidenced; no STOP | PASS

## 2. CK-06 — Inventory of existing registry and Mesh interfaces

Surface | Disposition for F18-4
--- | ---
`internal/registry` | The ECOS-F:14:1 governed MEANING register (ADR-0147 REG-1) over the repository layer. A single-node contract-class meaning arbiter, NOT a distributed registry. PROTECTED SINGLE-ESTATE SURFACE — untouched by F18-4. Its REG-discipline vocabulary (registry posture constrains, never empowers; RM-5/REG-10) is honoured by the new surface.
`internal/registryseam` | The Registry Seam (ADR-0153): designation resolution and authority consultation. Consults only the pinned Canonical Contract Register; never consults a remote registry; never grants authority. PROTECTED — untouched. Its no-silent-fallback rule (D-7) is mirrored by the F18-4 resolution contract.
`internal/iceberg` | Excluded-plane surface (AB-3). Reference only; no modification, no import from new F18-4 packages.
`internal/addressing` | Declared IMPLEMENTATION RENDERING of addressability with reserved registry modes and the REGISTRY plane. Reference only; the F18-4 distributed registry introduces no new address grammar, scheme or designation (no new Chord/addressing semantics — exclusion §6).
`internal/absence` VIS-CLASS-MESH gate | A KNOWLEDGE-VISIBILITY classification gate (Mesh-classified knowledge records are access-denied fail-closed). Distinct concern from the F18-4 network Mesh; the new `internal/mesh` package creates no knowledge records and touches no visibility classification. No interaction.
`internal/trustfabric` | F18-2 accepted foundation — CONSUMED unchanged: `TrustStore` (trust, attestation, policy), `IssueDelegation`/`EvaluateDelegationChain`/`IntersectScopes`, `ResolveServiceExecution`/`ResolveDelegatedExecution`, revocation, secret-excluding audit.
`internal/identity` | F18-1 accepted foundation — CONSUMED unchanged: `IdentityStore`, principals (KindUser/KindService), credentials, `Authenticate`, `EffectiveScopes`, suspension/revocation.
`internal/service` | F18-3 accepted loopback-only service — CONSUMED unchanged. The F18-4 Mesh transport is a SEPARATE, explicitly scoped loopback-only adapter (`internal/mesh`); the accepted F18-3 endpoint is not modified and does not become remotely accessible (§9 binding).
`internal/profile` | CLI/CI-1 profile foundation — untouched by F18-4 (no authorised profile changes; CLI/CI-2 obligations already discharged).

Conclusion: the F18-4 distributed registry and Mesh are NEW surfaces, realised as `internal/distregistry` (registry record model, local lifecycle, synchronisation ingest) and `internal/mesh` (node model, loopback transport adapter, peer client, distributed authority evaluation). Neither duplicates nor modifies an existing authority surface.

## 3. CK-04 / CK-05 — Contract crosswalk (WS-I registry contracts, MSS-01..10, WS-B-3)

The binding contract of record for the F18-4 registry is the issued commission §10 (F18-4-A..F18-4-F). Crosswalk:

Commission requirement | Realisation
--- | --- |
§10-A 11 required registry fields (record identifier, publishing node identity, subject/service identity, record type, capability metadata, publication time, expiry, version/revision, trust provenance, integrity information, revocation/withdrawal state) | `distregistry.Record` — closed field set, all eleven present; no additional field without justification (none required)
Publication requires authenticated authority | Publication API takes a verified publisher attribution (authenticated caller + governance-evaluated grant check); unauthenticated or unauthorised publication refused fail-closed (REG4-02)
Integrity protection | SHA-256 canonical-content digest, verified at every read and every synchronisation ingest (REG4-03, SYNC-03)
Expiry / revocation / withdrawal | Typed resolution states; expired and revoked records excluded from active resolution (REG4-04, REG4-05)
Unknown publishers fail closed | Publisher verified against the consuming node's trust fabric at ingest and resolution (REG4-06, SYNC-02, MESH-04)
Deterministic duplicate handling | Record identity + revision are the determinism key; duplicate ingest is idempotent (REG4-07, SYNC-04)
No secrets in registry metadata | Closed field set accepts no secret-typed material; integrity digest covers canonical non-secret content (REG4-10, SEC4-01)
Publication grants no execution authority | `distregistry` has no authority-returning operation; discovery returns information only (REG4-09, F18-4-AC-06)
Storage separation | Registry state lives under its own isolated root, separate from identity credentials, trust fabric, governance authority and Lattice knowledge — co-location with identity/trust roots refused at construction (mirrors F18-3 posture)
Resolution states | Known-valid / unknown / expired / revoked / conflicting / untrusted / unavailable — typed, no silent fallback to a less trusted source
Synchronisation | Authenticated peer identity (F18-1 credential), integrity verification, version-aware updates, duplicate suppression, expiry enforcement, withdrawal/revocation propagation, conflict detection with deterministic quarantine, anti-rollback (stale revision never replaces newer; revoked record never resurrected)
MSS-01..10 | Minimum secure-service requirements remain binding on the Mesh transport adapter: loopback-only binding, fail-closed admission, typed refusal envelopes, authentication/authorisation stage split, no implicit privileged admission, secret-excluding evidence
WS-B-3 | Governance refusal precedence: remote trust assertions cannot override local governance; local governance refusal always decisive (AUTH4-08). Governance grants arrive from the local governance evaluation of record, never from a registry entry or peer assertion

## 4. CK-07 — Three-node PoC topology design

Nodes (each fully isolated: own identity root, trust root, registry root, audit root, own node principal, own service credential):

- Node A, Node B, Node C — enrolled peers. Explicit trust relationships A↔B, A↔C, B↔C (`TrustKindLattice`, lattice-to-lattice), attestation where policy requires.
- Node U — UNAUTHORISED peer: holds a cryptographically valid F18-1 credential for its own principal, but no trust relationship exists with A/B/C. Every operation refused fail-closed.
- Node R — REVOKED peer: enrolled and trusted, then peer trust revoked. Subsequent operations refused; revocation survives partition and recovery.

Topology exercise (commission §10-D mandatory minimums): three independently identified nodes with distinct credentials; ≥1 unauthorised peer (U); ≥1 revoked peer (R); ≥1 network partition (transport-level severance between A and B, then recovery); ≥1 conflicting registry update (competing revisions of one record that cannot be deterministically reconciled → conflict quarantine).

Transport: real loopback listeners (127.0.0.1:0) for the end-to-end population — actual HTTP transport and actual F18-1 credential authentication boundaries, not mocked peer calls; in-memory peer binding used only for supplementary unit tests. NO public-network deployment. The mesh transport adapter is loopback-only by construction: non-loopback bind and non-loopback peer URLs are refused typed.

Attribution: every cross-node operation carries calling node principal, presenting credential, credential owner, receiving node, trust decision, delegation identity (where applicable), effective scopes and outcome — attributed and secret-free.

## 5. CK-08 — Distributed-systems threat model (TM4-01..TM4-18)

Each threat: preconditions, trust boundary, attack scenario, mitigation, executed negative test, residual severity, successor disposition.

ID | Threat | Preconditions | Trust boundary | Attack | Mitigation | Negative test | Residual | Successor
--- | --- | --- | --- | --- | --- | --- | --- | ---
TM4-01 | Malicious registry publisher | Attacker holds a valid credential for an untrusted principal | Registry publication boundary | Publish records impersonating a trusted publisher | Publication requires authenticated caller AND governance-authorised publisher grant; publisher identity is cryptographically bound to the authenticated credential owner, not asserted | REG4-02, REG4-06 | LOW | WS-I production registry hardening
TM4-02 | Forged registry record | Attacker can supply record bytes to a node (sync or discovered data) | Integrity verification boundary | Present a record with a fabricated digest or altered capability metadata | Canonical SHA-256 digest over canonical content, verified at every read and ingest; malformed/mismatched records refused and never admitted | REG4-03, SYNC-03, SEC4-04 | LOW | Carried as standing integrity discipline
TM4-03 | Stale revision replay | Attacker retransmits an older accepted revision | Version-aware ingest boundary | Replay revision 1 after revision 2 accepted, hoping to overwrite | Revision comparison at ingest: a stale revision is rejected, never replaces a newer accepted revision | SYNC-05, FAIL4-05, FAIL4-06 | LOW | Standing distributed discipline
TM4-04 | Revoked-record resurrection | Older peer retains a revoked record and re-advertises it | Revocation precedence boundary | Push the revoked revision back so the record becomes active again | Revocation/withdrawal records carry their own higher revisions; anti-rollback prevents an older revision displacing a revocation; revoked state is terminal locally | SYNC-09, FAIL4-07 | LOW | Standing distributed discipline
TM4-05 | Peer identity spoofing | Attacker presents a credential not owned by a trusted peer principal | Peer authentication boundary | Impersonate node B toward node A | Receiving node authenticates the peer credential through the F18-1 boundary; the credential's owning principal must match the trusted peer principal exactly; cross-node identity confusion refused | SEC4-03, MESH-04, AUTH4-09 | LOW | Production transport security (TLS) reserved to successor
TM4-06 | Trust-source spoofing | Attacker fabricates a trust assertion naming a trusted issuer | Local trust-fabric boundary | Claim "B trusts C" to obtain admission | Trust is evaluated ONLY against the receiving node's local trust store of record; peer-asserted trust statements are data, never decisions | MESH-03 evaluation path, AUTH4-08 | LOW | Standing authority discipline
TM4-07 | Delegation escalation | Attacker holds one narrow delegation | Delegation-chain boundary | Chain delegations or widen scopes beyond the grant | F18-2 chain evaluation unchanged: bounded depth, cycle detection, scope intersection with delegator governance grants and credential scope; escalation refused | AUTH4-05, AUTH4-06 | LOW | Carried from F18-2
TM4-08 | Cross-node principal confusion | Records from different nodes reference principals of the same name | Node-qualified identity boundary | Treat a remote node's principal as a local principal | Remote identities are node-qualified; a remote principal identity is never resolved as a local principal; local authority checks run against local identity only | SEC4-03, AUTH4-07 | MEDIUM (qualitative confusion surface) | Node-qualification formalisation in successor registry work
TM4-09 | Discovery treated as authority | Attacker injects attractive discovery records | Discovery/resolution boundary | Use a discovered service record as permission to execute | Discovery returns information, never authority; every subsequent operation still passes authentication, trust evaluation and governance admission | REG4-09, AUTH4-07 | LOW | Standing authority discipline
TM4-10 | Partition-induced stale trust | Partition delays revocation propagation | Revocation boundary | Execute against a node whose revocation knowledge is stale during partition | Fail-closed default: during partition, operations against unreachable/unverified peers are refused; availability may decrease, security must not; recovery reevaluates trust before any resumed operation | FAIL4-01, FAIL4-03, FAIL4-07 | MEDIUM (inherent distributed revocation lag; bounded by loopback PoC scope) | Consider revocation-epoch exchange in successor production work
TM4-11 | Duplicate-message side effects | Retransmitted synchronisation updates | Idempotency boundary | Duplicate ingest causes double effects | Ingest is idempotent per record identity + revision: duplicate is recognised and suppressed without state change or duplicated side effects | SYNC-04, FAIL4-04 | LOW | Standing distributed discipline
TM4-12 | Out-of-order synchronisation | Reordered delivery of updates | Version-order boundary | Deliver revision 2 then revision 1 to reverse state | Version-aware ingest orders by revision; out-of-order delivery cannot roll back accepted state | FAIL4-05, SYNC-05 | LOW | Standing distributed discipline
TM4-13 | Registry poisoning | Attacker submits high-volume or adversarial records | Publication/ingest resource boundary | Exhaust the registry with junk | Publication is authenticated + authorised; ingest enforces bounded exchange (message/record limits); malformed or failed-integrity records are refused and never persisted | SEC4-05, REG4-03 | LOW | Production rate-limiting reserved to successor
TM4-14 | Secret leakage | Secrets in registry metadata, logs or replay evidence | Secret-exclusion boundary | Store or disclose credentials in registry/audit surfaces | Registry record schema has no secret field; audit and replay evidence are closed field sets with no secret material; tests assert absence | REG4-10, SEC4-01, SEC4-06 | LOW | Standing discipline (inherited from F18-2/F18-3)
TM4-15 | Resource exhaustion | Flooded peer exchange | Exchange limits boundary | Unbounded exchange memory/CPU growth | Bounded exchange: capped message size, capped record counts per exchange, bounded chain depth inherited from F18-2 | SEC4-05 | LOW | Production quotas reserved to successor
TM4-16 | Unsafe recovery after partition | Partition heals with mixed state | Recovery revalidation boundary | Resumed operations skip reauthentication/trust/revocation checks | Recovery path reauthenticates peers, reevaluates trust, rejects stale revisions, preserves revocations and conflict evidence, avoids duplicate side effects | FAIL4-02, FAIL4-03, FAIL4-06, FAIL4-09, FAIL4-10 | LOW | Standing distributed discipline
TM4-17 | Unauthenticated Mesh enrolment | Open enrolment surface | Enrolment boundary | Enrol an unknown node without authorisation | Enrolment is explicit and governed: the enrolling node must present an authenticated credential and the enrolment must be accepted by a governed act; unknown peers fail closed | MESH-04, SEC4-02 | LOW | Production enrolment protocol reserved to successor
TM4-18 | Governance refusal bypass | Attacker combines trust + registry presence to claim authority | Governance authority boundary | Execute an operation the local governance has refused | Local governance refusal is decisive on every protected distributed operation, independent of trust, registry state or delegation presence | AUTH4-08, SEC4-02 | LOW | Standing WS-B-3 discipline

No unresolved HIGH/CRITICAL risk is identified on the implemented surfaces. TM4-08 and TM4-10 are carried at MEDIUM with explicit successor dispositions.

## 6. CK-09 — Preservation baseline

- Lattice: HEAD `5ebd1e5`; zero tracked modifications at F18-4.0 entry; scratch preserved (6 untracked root entries of record).
- Chorais: F18-4 recording commit `d1cf1943`; scratch preserved including the three flagged external-provenance `*ALL_DELIVERABLES.md` aggregates (untouched, adjudication reserved).
- Regression baseline of record (F18-3): 1,922 top-level = 1,918 PASS / 1 FAIL (`TestAbsenceGoldenEstate`, AB-3-carried, unwaived) / 3 SKIP + 1,657 subtests PASS. F18-4.6 will reconcile against this baseline.
- gofmt deviations of record (pre-existing, not touched): `internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`.
- Protected surfaces verified unchanged: `internal/identity`, `internal/trustfabric`, `internal/operator`, `internal/service`, `internal/iceberg`, `internal/registry`, `internal/registryseam`, `internal/addressing`, `internal/profile` product files; pins; the thirteen standing pauses.

## 7. F18-4.0 checkpoint determination

All mandatory exit evidence for F18-4.0 is recorded: contracts reconciled (§3), topology and trust boundaries defined (§4), threat model complete (§5), preservation baseline recorded (§6). No material-conflict STOP condition is triggered. Per the commission §11.1 executor-controlled progression rule, F18-4 proceeds to F18-4.1.
