# ECOS-F18-F18-4-IMPLEMENTATION-CHECKLIST-01

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-ACCEPTANCE-CHECKLIST-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`
**Disposition summary: 60/60 PASS.** Each item records status, evidence, observed behaviour, outstanding concern (where applicable) and acceptance gate.

## Entry and design (CK-01..09)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-01 | Verify F18-0..F18-3 accepted baselines | PASS | D1 §entry — F18-0 `0fcfc303`, F18-1 `48b055d`/`f3edf0e`/`dd87774`, CLI/CI-1 `4d149ff`/`29dfa3d2`, F18-2 `e6ed43b`, F18-3 `5ebd1e5`; lattice HEAD descended from all | AC-01 |
| CK-02 | Verify CLI/CI-2 acceptance | PASS | D1 §entry — CLI/CI-2 accepted, TS-15/CLI-T02 discharged at `5ebd1e5` | AC-01 |
| CK-03 | Reconcile F18-3 matrix-count discrepancy | PASS | `F18-3-TEST-MATRIX-COUNT-RECONCILIATION-ADDENDUM-01.md` (F18-3 dir, recorded during F18-4.0); recording arithmetic inconsistency; no unexecuted mandatory security test; original return preserved | AC-01 |
| CK-04 | Reconcile accepted WS-I registry contracts | PASS | D1 §contract map — registry record fields crosswalked against WS-I declared-principal/governance contracts; no conflict | AC-02 |
| CK-05 | Reconcile MSS-01..10 and WS-B-3 | PASS | D1 §contract map — MSS secure-service requirements consumed unchanged; WS-B-3 governance authority preserved (AUTH4-08) | AC-19 |
| CK-06 | Inventory existing registry and Mesh interfaces | PASS | D1 §contract map — `internal/registry` (ADR-0147) and Registry Seam (ADR-0153) identified as protected, non-overlapping surfaces | AC-27 |
| CK-07 | Establish three-node test topology | PASS | D4 §3 — harness `newMeshHarness`/`newNode`; three nodes, distinct credentials, explicit trust, unauthorised + revoked peers, partition, conflict | AC-12 |
| CK-08 | Produce distributed-systems threat model | PASS | D1 §threat-model + D7 §2 — TM4-01..18 with preconditions, boundaries, mitigations, executed negative tests | AC-25 |
| CK-09 | Record preservation baseline | PASS | D1 §entry; lattice 29 scratch entries + chorais scratch inventoried, untouched | AC-27 |

## Registry lifecycle (CK-10..17)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-10 | Implement registry record contract | PASS | D2 §1 — closed 11-field schema, closed types/states, digest | AC-02 |
| CK-11 | Implement governed publication | PASS | D2 §2 — RegistryPolicy + publisher-known; REG4-02/06 | AC-03 |
| CK-12 | Implement record integrity validation | PASS | D2 §1 — SHA-256 verified at read and ingest; REG4-03 | AC-05 |
| CK-13 | Implement expiry | PASS | D2 §3 — mandatory ExpiresAt; REG4-04 | AC-04 |
| CK-14 | Implement withdrawal and revocation | PASS | D2 §3 — terminal Withdraw/Revoke, revision bump + digest recompute; REG4-05 | AC-04 |
| CK-15 | Implement discovery and resolution | PASS | D2 §3 — closed ResolutionState set, active-only Discover | AC-06 |
| CK-16 | Implement provenance | PASS | D2 §2 — TrustRef + audit stream; REG4-08 | AC-02 |
| CK-17 | Prevent authority creation through discovery | PASS | D2 §2/D3 §3 — REG4-09, AUTH4-07; no authority grant in any operation | AC-06 |

## Synchronisation (CK-18..25)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-18 | Implement authenticated synchronisation | PASS | D3 §1/D4 §2 — F18-1 authentication before any ingest; SYNC-01/02 | AC-08 |
| CK-19 | Implement version-aware updates | PASS | D3 §1 — revision ordering; SYNC-05 | AC-09 |
| CK-20 | Implement duplicate suppression | PASS | D3 §1/§4 — idempotent Duplicate outcome; SYNC-04 | AC-09 |
| CK-21 | Implement stale-update rejection | PASS | D3 §1 — Stale outcome, never replaces newer; SYNC-05, FAIL4-06 | AC-09 |
| CK-22 | Implement conflict detection | PASS | D3 §1 — equal revision + divergent digest ⇒ Conflict; SYNC-06 | AC-10 |
| CK-23 | Implement deterministic conflict disposition | PASS | D3 §1 — quarantine + exclusion from active resolution; SYNC-07; no last-write-wins | AC-10 |
| CK-24 | Implement revocation propagation | PASS | D3 §2 — revocated record pushable, terminal guard admits; SYNC-08 | AC-11 |
| CK-25 | Implement anti-rollback safeguards | PASS | D3 §1 — stale never replaces newer; revoked never resurrected; SYNC-09 | AC-11 |

## Mesh (CK-26..33)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-26 | Implement explicit node enrolment | PASS | D4 §1 — EnrolPeer with PeerSpec attribution; MESH-01 | AC-12 |
| CK-27 | Implement peer authentication | PASS | D4 §2 — F18-1 Authenticate per request; MESH-04 | AC-15 |
| CK-28 | Implement trust evaluation | PASS | D4 §1 — F18-2 trust per request; MESH-03/05/06 | AC-14 |
| CK-29 | Implement node discovery | PASS | D4 §1/§3 — trust-policy-gated discovery; MESH-07 | AC-14 |
| CK-30 | Implement registry exchange | PASS | D4 §2 — exchange/fetch pipelines over real boundaries; MESH-08 | AC-12 |
| CK-31 | Implement peer withdrawal | PASS | D4 §3 — withdrawal removes discoverability; MESH-09 | AC-12 |
| CK-32 | Implement peer revocation | PASS | D4 §3 — RevokePeerTrust; MESH-05 | AC-16 |
| CK-33 | Demonstrate three-node real-boundary operation | PASS | D4 §3 — MESH-01/02/08 over live TCP/HTTP loopback listeners | AC-12 |

## Distributed authority (CK-34..39)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-34 | Integrate delegated execution | PASS | D5 §1 — unchanged F18-2 delegation evaluation at the node; AUTH4-01 | AC-17 |
| CK-35 | Enforce effective-authority intersection | PASS | D5 §1/§2 — scopes ∩ chain ∩ governance; AUTH4-06 | AC-18 |
| CK-36 | Preserve local governance refusal | PASS | D5 §2 — local refusal decisive over trust; AUTH4-08 | AC-19 |
| CK-37 | Prevent service-key impersonation | PASS | D5 §2 — leaf ActingID == credential owner; AUTH4-09 | AC-18 |
| CK-38 | Preserve complete cross-node attribution | PASS | D5 §1 — closed audit fields; AUTH4-10 | AC-20 |
| CK-39 | Verify credential/trust/delegation revocation | PASS | D5 §2/D7 §1 — per-request revocation consultation; SEC4-02, AUTH4-04, MESH-05 | AC-16 |

## Failure and recovery (CK-40..46)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-40 | Inject network partition | PASS | D6 §2 — real Node.Stop; FAIL4-01 | AC-21 |
| CK-41 | Inject duplicate messages | PASS | D6 §3 — FAIL4-04 | AC-23 |
| CK-42 | Inject out-of-order updates | PASS | D6 §3 — FAIL4-05 | AC-23 |
| CK-43 | Inject stale registry revisions | PASS | D6 §3 — FAIL4-06 | AC-09 |
| CK-44 | Verify interrupted synchronisation | PASS | D6 §3 — FAIL4-09; transactional single-record ingest | AC-23 |
| CK-45 | Verify recovery and resynchronisation | PASS | D6 §3 — FAIL4-02/03/06/07 | AC-22 |
| CK-46 | Verify no authority escalation during recovery | PASS | D6 §3 — FAIL4-10 | AC-21 |

## Regression and preservation (CK-47..60)

| Item | Requirement | Status | Evidence | Gate |
|---|---|---|---|---|
| CK-47 | Execute registry test matrix | PASS | D2/D3 — REG4 10/10, SYNC 18 executions 10/10 | AC-25 |
| CK-48 | Execute Mesh test matrix | PASS | D4 — MESH 10/10 | AC-12 |
| CK-49 | Execute security-negative tests | PASS | D7 §1 — SEC4 8 executions 6/6; none weakened | AC-25 |
| CK-50 | Execute F18-1/F18-2/F18-3 regression | PASS | D8 §1/§7 — all predecessor populations unchanged | AC-26 |
| CK-51 | Execute relevant full Lattice regression | PASS | D8 §1 — 1,988 top-level, delta fully attributed | AC-26 |
| CK-52 | Attribute all failures and skips | PASS | D8 §3/§4 — 1 standing AB-3 failure carried unwaived; 3 standing LLM-gate skips | AC-26 |
| CK-53 | Verify protected surfaces and pauses | PASS | D10 §2 — zero modifications; thirteen pauses UNLIFTED | AC-27 |
| CK-54 | Verify scratch preservation | PASS | D10 §2 — all pre-existing scratch untouched | AC-27 |
| CK-55 | Record exact commits and no-push evidence | PASS | D10 §1/§5 — lattice `f6c1663`, per-path staging, no push | AC-28 |
| CK-56 | Produce successor obligation ledger | PASS | D10 §4 — S1..S10 | AC-28 |
| CK-57 | Complete acceptance crosswalk | PASS | D9 — 28/28 gates, 62/62 cases | AC-28 |
| CK-58 | Return GREEN/AMBER/RED | PASS | D11 §1 — GREEN returned | AC-28 |
| CK-59 | Commit governance evidence locally | PASS | D10 §1 — chorais evidence commit, local only | AC-28 |
| CK-60 | STOP at Authority review | PASS | D11 §4 — STOP recorded | AC-28 |

**Checklist total: 60/60 PASS.**
