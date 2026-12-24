# F18-3-D7 — Acceptance Report: Gates F18-3-AC-01 through AC-20

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-ACCEPTANCE-CHECKLIST-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Milestone return: GREEN — 20/20 gates evidenced PASS.**

No criterion was satisfied by weakening a security-negative test. Every PASS cites executed evidence; design-existence alone was never accepted as PASS.

## 1. Gate dispositions

| Gate | Requirement | Status | Evidence |
|---|---|---|---|
| F18-3-AC-01 | Accepted F18-1 / CLI-CI-1 / F18-2 baselines verified (incl. corrective `dd87774`) | PASS | D1 §1 — full entry verification table; lattice `dd87774` → `5ebd1e5`; chorais issuance `ccb46d0d` |
| F18-3-AC-02 | Service admission configuration explicit and fail-closed (no implicit default binding) | PASS | D2 §1; ADM-01, ADM-06 |
| F18-3-AC-03 | R-1 posture preserved at the service boundary (no unintended external exposure) | PASS | D2 §1 (non-loopback bind refused, naming AC-03/R-1); D5 §3 |
| F18-3-AC-04 | Unauthenticated requests refused with controlled typed dispositions | PASS | D2 §2; ADM-03; uniform 401 envelope byte-exact |
| F18-3-AC-05 | Service-principal authentication projects F18-1 contracts unchanged | PASS | D2 §3; SVC-01; `internal/identity` byte-untouched |
| F18-3-AC-06 | Expired/revoked/suspended credentials fail closed at the boundary | PASS | D2 §3; SVC-04/05/06 |
| F18-3-AC-07 | Delegated user execution at the boundary follows F18-2 semantics exactly | PASS | D3 §1; DEX-01; `internal/trustfabric` byte-untouched |
| F18-3-AC-08 | Service keys cannot impersonate arbitrary users at the boundary | PASS | D3 §2; DEX-02, SEC3-03 |
| F18-3-AC-09 | Credential/delegation/trust revocation effective for subsequent requests | PASS | D3 §3; SVC-05, DEX-04, DEX-06, INT-05 |
| F18-3-AC-10 | Effective-authority intersection enforced per request | PASS | D4 §1; EFF-01, DEX-05 |
| F18-3-AC-11 | Authentication/admission cannot expand authority (governance-negative) | PASS | D4 §2; EFF-02, SEC3-04 |
| F18-3-AC-12 | Full request attribution recorded (service, credential, owner, delegator, acting principal, scopes, decision) | PASS | D4 §3; EFF-03; closed-field audit record |
| F18-3-AC-13 | Secrets excluded from logs, refusals, replay and operational evidence | PASS | D4 §4; ATTR-01..04, SEC3-07 |
| F18-3-AC-14 | Transport/listener posture per accepted design; no new unauthorised dependency | PASS | D2 §5 — stdlib `net/http` only; no TLS improvisation; STOP condition not triggered |
| F18-3-AC-15 | R-CLI1-4 reassessed with evidence before exposure enabled; no unresolved HIGH/CRITICAL on the implemented surface | PASS | D5 §3 — loopback-by-construction evidence; residual non-HIGH/CRITICAL; CI-adoption HIGH conditional dormant |
| F18-3-AC-16 | TS-15 activated: real authenticated CLI-to-service integration passing | PASS | D5 §1; INT-01 — discharged in the real runtime |
| F18-3-AC-17 | CLI-T02 activated: protected commands require valid profiles | PASS | D5 §2; INT-02 — discharged |
| F18-3-AC-18 | Regression preserved: F18-1, CLI/CI-1, F18-2 populations + Lattice full regression (standing AB-3 failure carried, not waived) | PASS | D6 §2/§3/§5 — 1922 top = 1918/1/3 + 1657; sole failure byte-identical standing AB-3 cause |
| F18-3-AC-19 | Protected surfaces, pins and thirteen pauses unchanged; WS-B-3 and F18-2 contracts unmodified | PASS | D1 §3 zero-modification guarantee; D6 §5; `internal/identity`/`trustfabric`/`operator`/`docs/adr/`/`tests/results/**` untouched |
| F18-3-AC-20 | Complete milestone return (GREEN/AMBER/RED) and Authority STOP | PASS | D7 §2; D8 — GREEN returned, STOP executed |

## 2. Milestone return determination

**Return: GREEN.** The issued acceptance rule is satisfied exactly:

- 20/20 gates evidenced PASS (this report).
- 46/46 mandatory matrix cases dispositioned (§3) — every disposition is an executed test PASS; no case was waived, weakened or design-only.
- 44/44 checklist items dispositioned (`ECOS-F18-F18-3-IMPLEMENTATION-CHECKLIST-01.md`).
- No unexplained regression (D6 §3 — every failure/skip attributed; the sole failure is the standing AB-3 condition, byte-identical in cause to every accepted baseline).
- No unauthorised protected-surface change (D1 §3).
- No security-negative test weakened (D6 §1).
- TS-15 and CLI-T02 discharged by INT-01/INT-02 — recorded as discharged, and NOT as deferred (their deferral era ended with this milestone).

## 3. Matrix dispositions (46/46)

| Population | Cases | Disposition |
|---|---|---|
| Admission | ADM-01..06 (+01b/04b) | 6/6 PASS (D2 §4) |
| Service authentication | SVC-01..06 | 6/6 PASS (D2 §4) |
| Delegated execution | DEX-01..06 | 6/6 PASS (D3 §2) |
| Effective authority/attribution | EFF-01..04 | 4/4 PASS (D4 §5) |
| Disclosure | ATTR-01..04 | 4/4 PASS — ATTR-01..03 (D4 §5); ATTR-04 via INT-01 secret-exclusion assertion (D5 §1) |
| CLI/CI-2 integration | INT-01..06 | 6/6 PASS (D5 §1/§2) |
| Security-negative | SEC3-01..08 | 8/8 PASS (D6 §1) |
| Regression | REG3-01..06 | 6/6 PASS (D6 §2/§5/§3; REG3-06 commits/scratch/no-push per D8) |

**46/46 PASS · 0 FAIL · 0 BLOCKED · 0 DEFERRED.**

## 4. Successor boundary and outstanding concerns (AC-19 successor record)

- **F18-4: Distributed Registry / PoC Mesh — NOT RELEASED. F18-5: integrated acceptance — NOT RELEASED. ECOS-G — NOT OPENED / NOT CHARTERED.**
- External/transport exposure, TLS, non-loopback binds and service discovery remain RESERVED to successor milestones; this milestone's surface is loopback-by-construction.
- CI adoption remains gated on demonstrating CI-SEC-01..12 and the CI-platform controls in an actual CI environment (carried CLI/CI-1 qualification); R-CLI1-4's HIGH conditional stays dormant until then.
- The standing `TestAbsenceGoldenEstate` AB-3 failure remains carried, unwaived, outside milestone scope.
- The two flagged external-provenance `*ALL_DELIVERABLES.md` aggregates remain untouched, reserved for separate Authority adjudication.
