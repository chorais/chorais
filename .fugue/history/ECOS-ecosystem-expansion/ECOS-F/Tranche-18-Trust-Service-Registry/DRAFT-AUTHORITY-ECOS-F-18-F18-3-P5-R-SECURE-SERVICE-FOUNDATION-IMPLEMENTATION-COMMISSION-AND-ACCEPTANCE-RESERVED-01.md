# DRAFT-AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-COMMISSION-AND-ACCEPTANCE-RESERVED-01

**Programme:** ECOS, Ecosystem Expansion
**Tranche:** ECOS-F:18
**Authority:** figurativelycthulhu
**Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** DRAFT FOR AUTHORITY ISSUANCE / NOT ISSUED / RESERVED
**Drafted:** 2026-12-24 under the implementation-movement grant recorded at `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01/AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-ADDENDUM-IMPLEMENTATION-MOVEMENT-GRANT-01.md`
**Proposed disposition:** AUTHORISE BOUNDED F18-3 IMPLEMENTATION / P5-R SECURE SERVICE FOUNDATION / CLI-CI-2 ACTIVATION / STOP AT MILESTONE RETURN

F18-2 is accepted green as an implemented Trust Fabric foundation. F18-3 should now open the secure, authenticated service boundary (P5-R) that consumes the accepted F18-1 identity and credential foundations, the CLI/CI-1 profile and test-isolation foundation, and the F18-2 delegation and trust contracts — without implementing distributed registry work (F18-4) or final integration (F18-5).

This draft separates implementation authority, acceptance gates and test evidence. Upon issuance, these texts govern implementation verbatim without modification, per the F18-1 and F18-2 precedent.

---

## INSTRUMENT 1 — AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (DRAFT)

### 1. Authority and governing baseline

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01
**Status:** DRAFT / NOT ISSUED

**1.1 Accepted predecessors**

| Accepted component | Evidence |
|---|---|
| F18-0 architecture | `0fcfc303` |
| F18-1 identity and credential foundations | `48b055d`, `f3edf0e` |
| CLI/CI-1 profile foundation | `4d149ff` |
| F18-2 delegation and Trust Fabric | `e6ed43b` |
| F18-2 password-verification correction (definitive) | `dd87774` |
| F18-2 closure (corrective accepted green) | AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01 |
| CLI-SEC assessment + Option C | Ratified |
| MSS-01..10 | Accepted design baseline |
| TS-01..16 | Binding; TS-15 and CLI-T02 deferred — **activated by this milestone** |

**1.2 Proposed release:** Upon issuance, Zed may execute F18-3.0 through F18-3.5 without another routine Authority decision. F18-4 and F18-5 remain NOT RELEASED. No automatic progression beyond F18-3 is permitted.

### 2. Governing objective

Establish the minimum secure service foundation (P5-R): an authenticated, governance-gated service boundary through which principals access Lattice capabilities — consuming, not extending, the accepted identity, delegation, trust and authority contracts. The service boundary is where F18-1 authentication, F18-2 delegation/trust and WS-B-3 governance-evaluated authority meet the network.

The governing principle is unchanged: **Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.** A network boundary changes nothing about authority semantics.

### 3. Authorised implementation scope

**F18-3-A: Service admission and authentication boundary**

- An explicit, declared listener/service admission configuration. **No implicit default binding.** When a bind address/endpoint is required but not declared, the service fails closed with a typed refusal naming the undeclared surface (the R-1 LAN-IP posture, projected to the service boundary: no unintended external exposure by default).
- Service admission evaluates identity BEFORE any capability dispatch. Unauthenticated or failed-authentication requests receive controlled, typed, non-secret-bearing refusals.
- Refusal responses must not distinguish (beyond what is operationally necessary and attributable in audit) the precise internal failure reason; exact reasons are attributed in the audit stream only (SEC2-07 posture projected to the network edge).
- Transport-security posture: the accepted design baseline (F18-0 / WS-S / MSS-01..10) governs. If the accepted architecture requires transport encryption for authenticated service exposure and no accepted mechanism exists, Zed shall surface that as a design decision in F18-3.0 rather than improvising; a new external dependency requires STOP.

**F18-3-B: Service-principal authentication**

- F18-1 credential verification (API keys, PATs, service credentials; the corrected `PasswordVerificationResult{Verified, NeedsRehash}` contract) projected across the service boundary unchanged.
- Fail closed: unknown principal, invalid credential, expired credential, revoked credential, suspended principal, missing profile/credential — every case a typed refusal.
- No anonymous privileged fallback. No test-only bypass activatable in production. No credential material in refusal payloads, logs, or operational evidence.
- Service-principal authentication establishes identity only; authority remains governance-evaluated per request.

**F18-3-C: Delegated user execution at the service boundary**

- F18-2 `ResolveServiceExecution` / `ResolveDelegatedExecution` semantics projected to the service boundary without new delegation semantics: a service key alone can never act as a user; a valid, unexpired, unrevoked delegation is required for as-user execution; effective authority = delegator's current grants ∩ every chain scope ∩ credential scope − resource restrictions.
- Credential, delegation and trust revocation takes effect for subsequent requests at the service boundary (no stale-authorised execution after revocation events).
- No durable session architecture beyond the accepted F18-2 contract.

**F18-3-D: Effective-authority enforcement and secure request attribution**

- Every admitted request carries full attribution: calling service, authenticated credential, credential owner, delegating principal (where applicable), acting principal, effective scopes, delegation identity, governance decision.
- Effective-authority enforcement is evaluated per request against WS-B-3 governance; authentication and admission never expand authority.
- Operational evidence (logs, audit, replay records) excludes secret material by construction.

**F18-3-E: CLI/CI-2 authenticated integration (activation of deferred obligations)**

- **TS-15:** real authenticated CLI-to-service integration — implemented and tested now.
- **CLI-T02:** protected commands require valid profiles — implemented and tested now.
- CLI/CI-1 profiles provide the client-side credential source; developer test identities and CI ephemeral identities (CI-SEC-01..12 posture) connect to the service in test mode only; no production credentials in CI.
- **R-CLI1-4 reassessment is mandatory before any authenticated service exposure is enabled:** the threat-model entry must be re-evaluated against the now-real service surface and re-classified with evidence; an unresolved HIGH/CRITICAL residual risk requires STOP before enabling exposure.

### 4. Implementation sequence

| Stage | Scope |
|---|---|
| F18-3.0 | Entry baseline, contract map, threat-model update incl. R-CLI1-4 reassessment, transport/listener posture determination |
| F18-3.1 | Service admission configuration and authentication boundary |
| F18-3.2 | Service-principal authentication projection and fail-closed refusals |
| F18-3.3 | Delegated user execution and revocation at the service boundary |
| F18-3.4 | Effective-authority enforcement, request attribution, CLI/CI-2 integration (TS-15, CLI-T02) |
| F18-3.5 | Security integration, regression, preservation, milestone return |

Routine progression between stages is authorised once issued. A material conflict requires STOP.

### 5. Explicit exclusions

This milestone does not authorise: F18-4 Distributed Registry or PoC Mesh; F18-5 integrated acceptance; ECOS-G opening; OAuth/OIDC production federation; cross-node trust exchange beyond accepted F18-2 contracts; general Chorais/Python as-user integration beyond the service boundary contracts; new knowledge or Engram semantics; new Chord grammar; changes to accepted WS-B-3 authority semantics or F18-2 trust contracts; general CI workflow creation beyond the CLI/CI-2 integration evidence; unauthorised protected-surface changes; lifting any standing pause; remote push.

The thirteen standing pauses remain binding.

---

## INSTRUMENT 2 — AUTHORITY-ECOS-F-18-F18-3-ACCEPTANCE-CHECKLIST-01 (DRAFT)

### 6. Mandatory acceptance gates (20)

| Gate | Requirement |
|---|---|
| F18-3-AC-01 | Accepted F18-1 / CLI-CI-1 / F18-2 baselines verified (incl. corrective `dd87774`) |
| F18-3-AC-02 | Service admission configuration explicit and fail-closed (no implicit default binding) |
| F18-3-AC-03 | R-1 posture preserved at the service boundary (no unintended external exposure) |
| F18-3-AC-04 | Unauthenticated requests refused with controlled typed dispositions |
| F18-3-AC-05 | Service-principal authentication projects F18-1 contracts unchanged |
| F18-3-AC-06 | Expired/revoked/suspended credentials fail closed at the boundary |
| F18-3-AC-07 | Delegated user execution at the boundary follows F18-2 semantics exactly |
| F18-3-AC-08 | Service keys cannot impersonate arbitrary users at the boundary |
| F18-3-AC-09 | Credential/delegation/trust revocation effective for subsequent requests |
| F18-3-AC-10 | Effective-authority intersection enforced per request |
| F18-3-AC-11 | Authentication/admission cannot expand authority (governance-negative) |
| F18-3-AC-12 | Full request attribution recorded (service, credential, owner, delegator, acting principal, scopes, decision) |
| F18-3-AC-13 | Secrets excluded from logs, refusals, replay and operational evidence |
| F18-3-AC-14 | Transport/listener posture per accepted design; no new unauthorised dependency |
| F18-3-AC-15 | R-CLI1-4 reassessed with evidence before exposure enabled; no unresolved HIGH/CRITICAL on the implemented surface |
| F18-3-AC-16 | TS-15 activated: real authenticated CLI-to-service integration passing |
| F18-3-AC-17 | CLI-T02 activated: protected commands require valid profiles |
| F18-3-AC-18 | Regression preserved: F18-1, CLI/CI-1, F18-2 populations + Lattice full regression (standing AB-3 failure carried, not waived) |
| F18-3-AC-19 | Protected surfaces, pins and thirteen pauses unchanged; WS-B-3 and F18-2 contracts unmodified |
| F18-3-AC-20 | Complete milestone return (GREEN/AMBER/RED) and Authority STOP |

GREEN requires 20/20 evidenced PASS. No security-negative test may be weakened to obtain GREEN.

### 7. Implementation checklist

Zed shall create `ECOS-F18-F18-3-IMPLEMENTATION-CHECKLIST-01.md` (each item: status, evidence, observed result, outstanding concern, gate).

**Entry (CK-01..CK-08):** verify F18-2 closure incl. corrective; reconcile TS-01..16 and SEC-01..16 against service surfaces; inventory existing CLI/lrv command surfaces and listener/transport code; update TM-01..16 threat model for the network surface; complete R-CLI1-4 reassessment; determine transport/listener posture from accepted design; establish impact ledger; verify protected surfaces and scratch baseline.

**Admission and authentication (CK-09..CK-18):** explicit admission configuration; fail-closed undeclared-endpoint refusal; identity-before-dispatch ordering; typed edge refusals; internal-reason exclusion from edge responses; F18-1 credential verification projection; expiry/revocation/suspension fail-closed; no anonymous privileged fallback; no test bypass in production; credential-free diagnostics.

**Delegation and enforcement (CK-19..CK-27):** F18-2 execution semantics projection; no-as-user-without-delegation; revocation effective for subsequent requests; per-request effective-authority intersection; governance refusal precedence; attribution record per request; audit without secrets; no durable-session expansion; no new delegation semantics.

**CLI/CI-2 integration (CK-28..CK-35):** TS-15 implementation; CLI-T02 implementation; profile-provided credentials against the service; developer test-identity integration; CI ephemeral identity integration (test mode only, no production credentials); CI-SEC-01..12 posture preserved in the new surface; secret redaction in CLI/service integration evidence; exit-code and typed-error compatibility.

**Integration and preservation (CK-36..CK-44):** security-negative execution; full-matrix disposition; F18-1/CLI-CI-1/F18-2 regression; Lattice full regression vs the 1881-top baseline (1877/1/3 + 1657; standing AB-3 failure carried); failure/skip attribution; protected surfaces and pauses; successor concerns; exact commits and scratch; GREEN/AMBER/RED return and STOP.

Checklist total: 44 items.

---

## INSTRUMENT 3 — AUTHORITY-ECOS-F-18-F18-3-TEST-MATRIX-01 (DRAFT)

### 8. Mandatory test matrix (46 cases)

**Admission (ADM-01..06):** ADM-01 undeclared endpoint fails closed naming the surface; ADM-02 explicit declared binding honoured; ADM-03 unauthenticated request refused with typed disposition; ADM-04 edge refusal excludes internal failure reason; ADM-05 admission precedes capability dispatch; ADM-06 no default network binding under default configuration.

**Service authentication (SVC-01..06):** SVC-01 valid service credential authenticates its principal; SVC-02 unknown principal fails closed; SVC-03 invalid credential fails closed; SVC-04 expired credential fails closed; SVC-05 revoked credential fails closed; SVC-06 suspended principal fails closed.

**Delegated execution (DEX-01..06):** DEX-01 valid as-user delegation executes with intersected authority; DEX-02 service key alone cannot act as a user; DEX-03 expired delegation blocks execution at the boundary; DEX-04 revoked delegation blocks execution at the boundary; DEX-05 credential scope limits delegated authority at the boundary; DEX-06 suspended delegating principal blocks execution.

**Effective authority and attribution (EFF-01..04):** EFF-01 effective authority = accepted intersection per request; EFF-02 governance refusal overrides admission and trust; EFF-03 full attribution recorded per request; EFF-04 attribution survives across requests without durable-session authority.

**Disclosure (ATTR-01..04):** ATTR-01 no credential material in refusal payloads; ATTR-02 no secret material in service logs; ATTR-03 no secret material in replay/audit records; ATTR-04 no secret material in CLI integration output.

**CLI/CI-2 integration (INT-01..06):** INT-01 TS-15: authenticated CLI-to-service round trip succeeds with profile credentials; INT-02 CLI-T02: protected command without valid profile refused; INT-03 developer test identity reaches the service in test mode; INT-04 CI ephemeral identity reaches the service in test mode without production credentials; INT-05 profile revocation blocks subsequent CLI-service requests; INT-06 existing CLI behaviour remains compatible.

**Security-negative (SEC3-01..08):** SEC3-01 anonymous privileged execution refused; SEC3-02 test-only bypass inactive in production mode; SEC3-03 cross-principal credential confusion refused; SEC3-04 privilege escalation via admission refused; SEC3-05 path/endpoint traversal to protected operations refused; SEC3-06 failed admission setup cannot fall back to privileged execution; SEC3-07 secret-bearing request rejected and never echoed; SEC3-08 missing trust/delegation data fails closed at the boundary.

**Regression (REG3-01..06):** REG3-01 F18-1 identity/credential suite passes; REG3-02 CLI/CI-1 profile suite passes; REG3-03 F18-2 delegation/trust suite passes; REG3-04 WS-B-3 governance contracts unchanged; REG3-05 Lattice full regression reconciled vs baseline (1881 top = 1877/1/3 + 1657; standing AB-3 failure carried, unwaived); REG3-06 commits, scratch and no-push verified.

Matrix total: 46 cases. Existing SEC-01..16 and TS-01..16 requirements remain binding where applicable; TS-15 and CLI-T02 are discharged by INT-01 and INT-02 respectively.

### 9. Deliverables

F18-3-D1 entry baseline and impact ledger; D2 admission/authentication implementation evidence; D3 delegated-execution and revocation-at-boundary evidence; D4 effective-authority and attribution evidence; D5 CLI/CI-2 integration evidence (TS-15, CLI-T02, R-CLI1-4 reassessment); D6 security-negative and regression ledger; D7 AC-01..20 acceptance report; D8 recording, commits, scratch preservation and STOP.

### 10. Material-conflict STOP conditions

Zed must STOP if: the accepted design requires a transport-security mechanism with no accepted implementation (new external dependency); WS-B-3 or F18-2 trust contracts require modification; the service boundary cannot be opened without implicit authority expansion; R-CLI1-4 reassessment yields unresolved HIGH/CRITICAL risk; an external identity provider becomes mandatory; a material regression cannot be attributed; a protected surface requires unauthorised modification; F18-4/F18-5 functionality becomes necessary.

Routine implementation decisions within the issued scope require no additional Authority decision.

---

## Final proposed disposition

F18-3: DRAFT / READY FOR AUTHORITY ISSUANCE — P5-R SECURE SERVICE FOUNDATION, CLI/CI-2 ACTIVATION (TS-15, CLI-T02), R-CLI1-4 REASSESSMENT.
F18-4 / F18-5: NOT RELEASED. CLI/CI-2: ACTIVATED WITHIN F18-3 ON ISSUANCE. ECOS-G: NOT OPENED / NOT CHARTERED.

Recommended next action: issue the three instruments together (a one-line binding act on these recorded texts is sufficient, per the F18-1/F18-2 precedent). Upon issuance Zed proceeds directly into F18-3.0 without further routine contact and returns at the F18-3 milestone gate.
