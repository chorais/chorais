# F18-2-D7 — Acceptance Report: F18-2-AC-01 through F18-2-AC-20

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE) · Companion: AUTHORITY-ECOS-F-18-F18-2-ACCEPTANCE-CHECKLIST-01
**Stage:** F18-2.5 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

**Gate result: 19/20 evidenced PASS · 1 BLOCKED (F18-2-AC-13). GREEN is therefore not claimable; the milestone return is RED with a material-conflict STOP per commission §16.**

## 1. Gate dispositions

| Gate | Requirement | Disposition | Evidence |
|---|---|---|---|
| AC-01 | Accepted F18-1 and CLI/CI-1 baselines verified | **PASS** | REL-01..11 re-verified at entry and return (D1 §1); lattice `4d149ff`, chorais `4fe7433a` |
| AC-02 | Delegation records preserve identity and provenance | **PASS** | DEL-02, DEL-07; records persist in the trust domain with stable IDs; attribution survives revocation |
| AC-03 | Delegation issuance is governed | **PASS** | D2 §2 — completeness, identity, no-anonymous, no-self-authorising, parent-validation; DEL-01, DEL-05, DEL-08 |
| AC-04 | Delegation expiry and revocation enforced | **PASS** | DEL-03, DEL-04, CHAIN-06; terminal revocation with actor attribution |
| AC-05 | Delegation-chain depth and cycle rules enforced | **PASS** | CHAIN-02, CHAIN-03; `MaxDelegationChainDepth` + ancestor-set cycle detection |
| AC-06 | Effective-authority intersection correct | **PASS** | D3 §2 — grants ∩ chain scopes ∩ credential scope − restrictions; CHAIN-04, CHAIN-05, EXEC-07, EXEC-08 |
| AC-07 | Direct and delegated execution remain distinct | **PASS** | EXEC-01, EXEC-02; `ExecutionMode` resolved and attributed per mode |
| AC-08 | Service keys cannot impersonate arbitrary users | **PASS** | EXEC-03, SEC2-05; no-delegation refusal + acting-principal/credential-owner equality |
| AC-09 | User/service/delegation attribution preserved | **PASS** | EXEC-06, DEL-07; `ExecutionAttribution` full chain + audit stream |
| AC-10 | Trust evaluation produces attributable decisions | **PASS** | TRUST-01; five explained components, never a single Boolean |
| AC-11 | Attestation validation and refusal implemented | **PASS** | TRUST-05, TRUST-06; policy-gated attestation evaluation |
| AC-12 | Trust expiry and revocation enforced | **PASS** | TRUST-03, TRUST-04; terminal revocation |
| AC-13 | Session/credential invalidation reconciled | **BLOCKED** | SEC2-02/03/04/08 PASS — credential revocation, suspension, deactivation, fail-closed missing data all reconciled. **Password-reset invalidation (SEC2-01) cannot be evidenced**: the accepted F18-1 `VerifyPassword` API cannot express verification success under `DefaultPasswordParams` (D6 §4.1). Not waivable within F18-2 authority |
| AC-14 | Governance refusal precedence preserved | **PASS** | TRUST-07; EXEC-08; `internal/operator` untouched |
| AC-15 | Secrets excluded from trust, knowledge and replay records | **PASS** | TRUST-08, SEC2-06; closed AT-* class set, fixed-struct audit with no secret field |
| AC-16 | Security-negative tests complete | **PASS** | DEL-05/06/08, CHAIN-02/03/07/08, EXEC-03/04/05/08, TRUST-02/03/04/06/07, SEC2-05/07/08 — all PASS; none weakened (SEC2-01 is the lifecycle-invalidation population, dispositioned BLOCKED, not removed) |
| AC-17 | Existing identity, CLI and Lattice regression preserved | **PASS** | Full suite 1866 PASS / 3 SKIP / 1657 subtests; both failures attributed; zero unexplained regression (D6 §7) |
| AC-18 | Protected surfaces and thirteen pauses unchanged | **PASS** | Change set = 9 new `internal/trustfabric` paths only; `docs/adr/`, `tests/results/**`, pins untouched; no pause lifted |
| AC-19 | Successor boundaries and outstanding concerns recorded | **PASS** | D6 §4.1, D8 §2 — `VerifyPassword` defect, F18-3+ password-wiring obligation, carried risks recorded |
| AC-20 | Complete milestone return and Authority STOP | **PASS** | This report + D8; execution halted at the milestone return |

## 2. Acceptance-rule evaluation

The issued rule: GREEN requires all twenty gates evidenced PASS, complete checklist and test disposition, no unexplained regression, no unauthorised protected-surface change, no weakened security-negative test.

- Gates: **19 PASS + 1 BLOCKED** → GREEN not claimable.
- Checklist: 45/46 PASS + 1 BLOCKED (CK-34) — complete disposition, no silence.
- Test matrix: 47/48 PASS + 1 BLOCKED (SEC2-01) — complete disposition, nothing weakened or removed.
- Regression: zero unexplained; standing failure carried unwaived.
- Protected surfaces: untouched.

**Claimed disposition: RED** — one mandatory gate cannot be evidenced because of a material defect in an *accepted predecessor surface*, which the issued commission lists as a §16 STOP condition and which no F18-2-authorised action can lawfully repair.

## 3. The material conflict requiring Authority adjudication

**Defect:** `internal/identity/password.go` `VerifyPassword` (accepted F18-1 surface, `48b055d`) returns `(needsRehash, nil)` where the bool is the legacy-migration signal only. A **correct** password hashed under `DefaultPasswordParams` (the production of record) returns `(false, nil)` — byte-identical to a wrong-password outcome. The API cannot express verification success for any verifier produced at the work factors of record.

**Evidence:** D6 §4.1 (full analysis); reproduction: `GOPROXY=off go test ./internal/trustfabric -run 'TestSEC201' -v` → `lifecycle_test.go:44: the reset password must verify`; source reading confirms the doc comment documents the conflation.

**Masking:** the accepted F18-1 tests (PW-02/03/04) hash with sub-default params, so correct passwords return `(true, nil)` and the defect is invisible to the F18-1 suite.

**Blast radius:** no production callers (tests only, verified by grep); latent for F18-2, material for F18-1-B "Password verification" and any F18-3+ password-authentication wiring.

**Why Zed did not fix it:** `internal/identity` is an accepted F18-1 surface; the F18-2 release preserves F18-1 contracts by construction; §16 lists "Password hashing or token storage cannot meet the accepted design" as a STOP condition. The only in-scope "fix" would be weakening SEC2-01 to hash with sub-default params, which is forbidden.

**Decision requested of the Authority:**

1. **Ratify or amend** this RED disposition and the SEC2-01/AC-13/CK-34 BLOCKED attributions.
2. **Authorise (or not) a bounded corrective instrument** on the R-1 precedent: a minimal `VerifyPassword` result correction in `internal/identity/password.go` (e.g. a verification-success output distinct from the needsRehash signal, preserving the existing signature's callers where possible), with focused positive/negative tests including a default-params correct-password case, executed under a named corrective instrument and re-dispositioning SEC2-01, CK-34 and AC-13 before F18-2 GREEN is claimed. No other identity change would be touched.
3. **Alternatively**, direct any other disposition (e.g. record the defect as a standing F18-3-blocking obligation and accept F18-2 as AMBER-with-carried-defect).

**Successor boundaries recorded (AC-19):** F18-3 password-authentication wiring must not proceed before the `VerifyPassword` defect is dispositioned; delegation-chain depth bound and attestation semantics are implementation decisions of record inside the issued scope; TS-15 and CLI-T02 remain deferred to CLI/CI-2 / F18-3; R-CLI1-1..4 carry unchanged; `TestAbsenceGoldenEstate` carries unwaived.
