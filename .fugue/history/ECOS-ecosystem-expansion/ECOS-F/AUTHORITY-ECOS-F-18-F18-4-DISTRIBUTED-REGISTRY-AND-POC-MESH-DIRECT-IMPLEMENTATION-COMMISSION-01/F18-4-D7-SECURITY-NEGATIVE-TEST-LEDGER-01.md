# F18-4-D7 — Security-Negative Test Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.5 (security hardening) and F18-4.6
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. SEC4 population — 6 cases evidenced by 8 tests

SEC4-01 and SEC4-05 are dual-evidenced at both the registry-store level and the mesh level; the remaining four are evidenced over real mesh boundaries.

| Case | Requirement | Result | Tests |
|---|---|---|---|
| SEC4-01 | Registry, audit and replay exclude secrets | PASS | `TestSEC01AuditSurfacesExcludeSecrets` (mesh, real audit streams) · `TestSEC401RegistryAuditReplayExcludeSecrets` (registry store audit) |
| SEC4-02 | Trust and credential revocation fail closed | PASS | `TestSEC02RevocationFailsClosed` |
| SEC4-03 | Cross-node identity spoofing refused | PASS | `TestSEC03CrossNodeIdentitySpoofingRefused` |
| SEC4-04 | Malformed peer messages fail safely | PASS | `TestSEC04MalformedPeerMessagesFailSafely` |
| SEC4-05 | Resource limits prevent unbounded exchange | PASS | `TestSEC05ResourceLimitsBoundedExchange` (mesh) · `TestSEC405BoundedRecordSize` (registry record bound) |
| SEC4-06 | No test-only security bypass | PASS | `TestSEC06NoTestOnlySecurityBypass` |

Mechanisms of record: closed record schema with `DisallowUnknownFields` (no secret-bearing field can enter a record, REG4-10); closed audit field sets with no secret-accepting field at both the registry store and the mesh node; provenance check refusing records whose publisher differs from the authenticated peer; strict envelope decoding and typed refusal of malformed messages; bounded record size and bounded exchange populations; environment closed set `test`-only (no production bypass).

**No security-negative test was weakened to obtain GREEN.**

## 2. Threat-model disposition (TM4-01..18, full analysis in D1 §threat-model)

| Threat | Mitigation (executed) | Negative test | Residual |
|---|---|---|---|
| TM4-01 Malicious registry publisher | Publication behind local `RegistryPolicy`; publisher-known check | REG4-02, REG4-06 | LOW |
| TM4-02 Forged registry record | SHA-256 digest verification at every read and ingest | REG4-03, SYNC-03 | LOW |
| TM4-03 Stale revision replay | Revision-ordering anti-rollback | SYNC-05, FAIL4-06 | LOW |
| TM4-04 Revoked-record resurrection | Terminal revocation guard; revocation is terminal | SYNC-09, FAIL4-07 | LOW |
| TM4-05 Peer identity spoofing | F18-1 credential authentication per request; peer↔principal binding | MESH-04, SEC4-03 | LOW |
| TM4-06 Trust-source spoofing | Trust records issued only by the local node's principal in the local fabric | MESH-05, MESH-06 | LOW |
| TM4-07 Delegation escalation | Unchanged F18-2 chain validation and scope intersection | AUTH4-05, AUTH4-06 | LOW |
| TM4-08 Cross-node principal confusion | Peer must map to a locally registered principal; provenance check | SEC4-03, SYNC provenance gate | LOW |
| TM4-09 Registry discovery treated as authority | Discovery returns information only; governance consulted separately | REG4-09, AUTH4-07 | LOW |
| TM4-10 Partition-induced stale trust | Trust reevaluated at current instant per request | FAIL4-03 | LOW |
| TM4-11 Duplicate-message side effects | Idempotent admission by (identity, revision, digest) | SYNC-04, FAIL4-04 | LOW |
| TM4-12 Out-of-order synchronisation | Revision ordering; stale cannot replace newer | FAIL4-05 | LOW |
| TM4-13 Registry poisoning | Closed schema, integrity verification, conflict quarantine | REG4-10, SYNC-06/07 | LOW |
| TM4-14 Secret leakage | Closed field sets, no secret-accepting audit field, restrictive permissions | SEC4-01, REG4-10 | LOW |
| TM4-15 Resource exhaustion | Bounded record size; bounded exchange populations | SEC4-05 | LOW |
| TM4-16 Unsafe recovery after partition | Full pipeline reexecution on recovery | FAIL4-01..10 | LOW |
| TM4-17 Unauthenticated mesh enrolment | Enrolment requires actor attribution; peer authentication mandatory | SYNC-02, MESH-04 | LOW |
| TM4-18 Governance refusal bypass | Local governance refusal decisive over trust; per-operation resource policy | AUTH4-08 | LOW |

**No unresolved HIGH/CRITICAL risk on implemented surfaces.** Residual risks are the carried programme-level qualifications (CI-platform controls outstanding; standing AB-3 absence-gate failure; external/transport exposure reserved to successor milestones) and remain outside F18-4 scope.

## 3. Ledger totals

| Population | Cases | Tests executed | Result |
|---|---|---|---|
| REG4 | 10 | 10 | 10/10 PASS |
| SYNC | 10 | 18 (10 mesh real-boundary + 8 store-level) | 10/10 PASS |
| MESH | 10 | 10 | 10/10 PASS |
| AUTH4 | 10 | 10 | 10/10 PASS |
| FAIL4 | 10 | 10 | 10/10 PASS |
| SEC4 | 6 | 8 (2 dual-evidenced) | 6/6 PASS |
| REGRESS4 | 6 | regression executions (D8) | 6/6 PASS |
| **Total** | **62** | **72 executions incl. regression** | **62/62 PASS** |

66 new top-level tests at lattice `f6c1663`; every matrix case dispositioned with executed evidence.
