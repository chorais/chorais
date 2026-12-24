# F18-4-D9 — Acceptance Gates and Checklist Crosswalk

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.6
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Acceptance gates (28/28)

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| F18-4-AC-01 | Accepted predecessor baselines verified | PASS | D1 §entry; F18-0..F18-3 + CLI/CI-1/CLI/CI-2 commits verified at F18-4.0 |
| F18-4-AC-02 | Registry model preserves identity and provenance | PASS | D2 §1; closed schema, TrustRef provenance, audit stream (REG4-08) |
| F18-4-AC-03 | Registry publication requires governed authority | PASS | D2 §2; RegistryPolicy + publisher-known gates (REG4-02, REG4-06) |
| F18-4-AC-04 | Registry expiry and revocation enforced | PASS | D2 §3; mandatory expiry, terminal Withdraw/Revoke (REG4-04/05) |
| F18-4-AC-05 | Registry integrity validation enforced | PASS | D2 §1; SHA-256 digest verified at read and ingest (REG4-03, SYNC-03) |
| F18-4-AC-06 | Discovery does not create authority | PASS | D3 §3; REG4-09, AUTH4-07 |
| F18-4-AC-07 | Unknown/untrusted publishers refused | PASS | D2 §2; REG4-06 |
| F18-4-AC-08 | Synchronisation authenticated and bounded | PASS | D3 §1; SYNC-01/02, bounded Ingest outcome set |
| F18-4-AC-09 | Duplicate and stale updates handled safely | PASS | D3 §1; SYNC-04/05 idempotent + anti-rollback |
| F18-4-AC-10 | Conflicting records deterministically dispositioned | PASS | D3 §1; SYNC-06/07 quarantine, no last-write-wins |
| F18-4-AC-11 | Revocation propagation and anti-rollback demonstrated | PASS | D3 §2; SYNC-08/09, FAIL4-07 |
| F18-4-AC-12 | Three-node Mesh established over real test boundaries | PASS | D4 §3; MESH-01/08 real TCP/HTTP loopback |
| F18-4-AC-13 | Node identities and credentials isolated | PASS | D4 §1/§3; MESH-02, isolated roots per node |
| F18-4-AC-14 | Peer trust and attestation enforced | PASS | D4 §1; F18-2 trust evaluation per request (MESH-03/05/06) |
| F18-4-AC-15 | Unauthorised peer refused | PASS | D4 §3; MESH-04 |
| F18-4-AC-16 | Revoked peer refused | PASS | D4 §3; MESH-05, RevokePeerTrust |
| F18-4-AC-17 | Cross-node delegation validated | PASS | D5 §1; unchanged F18-2 chain evaluation (AUTH4-01..05) |
| F18-4-AC-18 | Effective-authority intersection preserved | PASS | D5 §1/§2; AUTH4-06 scope escalation refused |
| F18-4-AC-19 | Local governance refusal precedence preserved | PASS | D5 §2; AUTH4-08, WS-B-3 unchanged |
| F18-4-AC-20 | Cross-node attribution complete | PASS | D5 §1; AUTH4-10, closed mesh audit fields |
| F18-4-AC-21 | Network partition fails safely | PASS | D6 §2; FAIL4-01 |
| F18-4-AC-22 | Recovery revalidates identity, trust and authority | PASS | D6 §3; FAIL4-02/03 |
| F18-4-AC-23 | Duplicate/out-of-order messages cannot create unsafe state | PASS | D6 §3; FAIL4-04/05 |
| F18-4-AC-24 | Secrets excluded from registry, logs and replay | PASS | D7 §1; SEC4-01, REG4-10 |
| F18-4-AC-25 | Security-negative and threat-model tests pass | PASS | D7 §1/§2; SEC4 6/6, TM4-01..18 mitigated and tested |
| F18-4-AC-26 | Existing F18-1/F18-2/F18-3 regression preserved | PASS | D8 §1; 0 new failures, 0 subtest delta |
| F18-4-AC-27 | Protected surfaces, pauses and scratch preserved | PASS | D10; thirteen pauses UNLIFTED, scratch untouched |
| F18-4-AC-28 | Complete evidence return and Authority STOP | PASS | D11; this return, STOP recorded |

**GREEN rule satisfied:** 28/28 gates PASS; all mandatory security-negative tests PASS; all seven stage checkpoints recorded (D1 §stages, D2–D8); three-node authenticated Mesh demonstrated over real boundaries; no unexplained regression; no unmitigated HIGH/CRITICAL risk on implemented surfaces; no unauthorised protected-surface change; complete evidence and preservation return. No gate passed solely because a design document exists — every gate cites executed tests.

## 2. Implementation checklist

The 60-item checklist `ECOS-F18-F18-4-IMPLEMENTATION-CHECKLIST-01.md` (companion file in this directory) is dispositioned **60/60 PASS**, each item recording status, evidence, observed behaviour, outstanding concern (where applicable) and acceptance-gate mapping.

## 3. Test-matrix crosswalk (62/62)

Full per-case disposition in D7 §3 (ledger), with per-case evidence in D2 (REG4), D3 (SYNC), D4 (MESH), D5 (AUTH4), D6 (FAIL4), D7 (SEC4) and D8 (REGRESS4). Test counts: 66 new top-level tests evidence the 62 cases (SYNC evidenced by 18 tests, SEC4 by 8, the remainder 1:1).
