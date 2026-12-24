# ECOS-F18-F18-2-IMPLEMENTATION-CHECKLIST-01

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-ACCEPTANCE-CHECKLIST-01 (ISSUED / BINDING)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

**Checklist result: 45/46 PASS · 1 BLOCKED (CK-34, material-conflict §16).** Each item records status, evidence, observed result and outstanding concern. No item is marked PASS merely because its design exists — every PASS cites executed evidence.

| ID | Required action | Status | Evidence | Observed result | Outstanding concern | Gate |
|---|---|---|---|---|---|---|
| CK-01 | Verify F18-1 acceptance | PASS | REL-03 re-verified (D1 §1); lattice `48b055d`+`f3edf0e`, governance `69d54804` | F18-1 ACCEPTED GREEN 20/20 gates | — | AC-01 |
| CK-02 | Verify CLI/CI-1 acceptance | PASS | REL-04 re-verified (D1 §1); lattice `4d149ff`, governance `29dfa3d2` | CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS 18/18 gates; TS-15/CLI-T02 deferred | CI-SEC-01..12 remain accepted-as-reconciled, not certified running | AC-01 |
| CK-03 | Reconcile MSS-01..10 | PASS | D1 §4; MSS baseline untouched | Accepted design baseline preserved; no service exposure | — | AC-01 |
| CK-04 | Identify accepted WS-B-3 authority boundaries | PASS | D1 §4, D4 §2 | Authority remains governance-evaluated only; trust fabric consumes caller-supplied grants; `internal/operator` untouched | — | AC-14 |
| CK-05 | Inventory existing trust and attestation surfaces | PASS | D1 §2 | No pre-existing delegation/trust/attestation surface; F18-2 creates the entire surface | — | AC-01 |
| CK-06 | Complete delegation and trust threat assessment | PASS | D1 §5 | 12 threat groups assessed with dispositions and test links | Residual risks recorded in D8 §2 | AC-16 |
| CK-07 | Establish implementation impact ledger | PASS | D1 §3 | 9 new paths / 3005 lines; zero existing-file modifications | — | AC-18 |
| CK-08 | Implement delegation record | PASS | `internal/trustfabric/delegation.go` `DelegationRecord`; D2 §1 | All mandated fields present; persisted 0600 in trust domain | — | AC-02 |
| CK-09 | Implement governed issuance | PASS | D2 §2; DEL-01, DEL-05, DEL-08 | Completeness/identity/no-anonymous/no-self validations fail closed | — | AC-03 |
| CK-10 | Implement expiry | PASS | DEL-03 | Mandatory future expiry; expired records refuse | — | AC-04 |
| CK-11 | Implement revocation | PASS | DEL-04, CHAIN-06 | Terminal revocation with actor attribution; propagates through chains | — | AC-04 |
| CK-12 | Preserve actor attribution | PASS | DEL-07; `DelegationRecord.ActorID/RevokedBy`; audit stream | Issuance, revocation and use all attributed | — | AC-09 |
| CK-13 | Prevent anonymous/self-authorising delegation | PASS | DEL-05 | Both refused at issuance | — | AC-03 |
| CK-14 | Establish bounded chain depth | PASS | CHAIN-02; `MaxDelegationChainDepth` | Depth bound enforced fail-closed | — | AC-05 |
| CK-15 | Detect cycles | PASS | CHAIN-03 | Ancestor-set detection along leaf→root walk | — | AC-05 |
| CK-16 | Intersect scopes | PASS | CHAIN-04; `IntersectScopes` | Chain scope intersection seeded from first record (D3 §2) | — | AC-06 |
| CK-17 | Intersect expiry | PASS | CHAIN-05 | Earliest binding expiry across chain + credential | — | AC-06 |
| CK-18 | Propagate revocation | PASS | CHAIN-06 | Revoked ancestor invalidates whole chain; revoked record can never be a parent | — | AC-04 |
| CK-19 | Verify principal identities | PASS | CHAIN-07, CHAIN-08 | Missing/inactive principals fail closed at every hop | — | AC-05 |
| CK-20 | Enforce governance authority | PASS | EXEC-07, EXEC-08; D3 §2 | Effective authority ≤ intersection incl. delegator's current grants; empty ⇒ refusal | — | AC-06 |
| CK-21 | Implement execute-as-service | PASS | EXEC-01; `ResolveServiceExecution` | F18-1 authentication reused unchanged; zero-grant refusal | — | AC-07 |
| CK-22 | Implement delegated execute-on-behalf-of-user | PASS | EXEC-02; `ResolveDelegatedExecution` | Full chain validated; attribution complete | — | AC-07 |
| CK-23 | Prevent arbitrary impersonation | PASS | EXEC-03, SEC2-05 | No-delegation refusal + acting-principal equality | — | AC-08 |
| CK-24 | Preserve user/service attribution | PASS | EXEC-06 | Calling principal, kind, credential, owner, delegator, acting principal all recorded | — | AC-09 |
| CK-25 | Preserve credential and delegation attribution | PASS | EXEC-06; audit stream (`execution-resolve` events) | Credential ID, owner and delegation ID recorded on success; reasons audit-only on refusal | — | AC-09 |
| CK-26 | Verify resource-policy enforcement | PASS | EXEC-08 | Chain resource restrictions subtract from effective scope; empty ⇒ refusal | — | AC-06 |
| CK-27 | Implement trust-decision contract | PASS | TRUST-01; D5 §4 | Five explained components + overall; never a single Boolean | — | AC-10 |
| CK-28 | Implement attestation validation | PASS | TRUST-05, TRUST-06 | Policy-gated evaluation; invalid/missing refuses component | — | AC-11 |
| CK-29 | Implement trust establishment | PASS | TRUST-01, TRUST-02; D5 §1 | Closed kind set; identity validation; mandatory expiry | — | AC-10 |
| CK-30 | Implement trust expiry | PASS | TRUST-03 | Expired trust refuses at evaluation | — | AC-12 |
| CK-31 | Implement trust revocation | PASS | TRUST-04 | Terminal, attributed, audit-recorded | — | AC-12 |
| CK-32 | Verify refusal precedence | PASS | TRUST-07, EXEC-08 | Governance refusal overrides trust and delegation outcomes | — | AC-14 |
| CK-33 | Prevent secret disclosure | PASS | TRUST-08, SEC2-06 | Fixed-struct audit with no secret field; secrets absent from trust records, decisions and errors | — | AC-15 |
| CK-34 | Reconcile credential/session invalidation | **BLOCKED** | SEC2-02/03/04/08 PASS; **SEC2-01 BLOCKED** — D6 §4.1, D7 §3 | Credential-revocation, suspension, deactivation and fail-closed reconciliations evidenced; password-reset invalidation cannot be evidenced: accepted F18-1 `VerifyPassword` cannot express verification success under `DefaultPasswordParams` | Requires Authority decision (corrective instrument or alternative disposition) — §16 STOP | AC-13 |
| CK-35 | Execute security-negative tests | PASS | DEL-05/06/08, CHAIN-02/03/07/08, EXEC-03/04/05/08, TRUST-02/03/04/06/07, SEC2-05/07/08 — all PASS | Negative population green; nothing weakened | SEC2-01 (lifecycle population) BLOCKED, not removed | AC-16 |
| CK-36 | Execute delegation-chain tests | PASS | CHAIN-01..08 8/8 (D3 §3) | Chain population green | — | AC-05 |
| CK-37 | Execute trust tests | PASS | TRUST-01..08 8/8 (D5 §6) | Trust population green | — | AC-10 |
| CK-38 | Execute F18-1 regression | PASS | D6 §6 REG2-01; full suite | `internal/identity` fully green | — | AC-17 |
| CK-39 | Execute CLI/CI-1 regression | PASS | D6 §6 REG2-02; full suite | Profile/CLI suites fully green | — | AC-17 |
| CK-40 | Execute relevant Lattice full regression | PASS | D6 §7 | 1871 top-level = 1866 PASS / 3 SKIP / 2 attributed FAIL; 1657 subtests all PASS | Both failures attributed (blocker + standing) | AC-17 |
| CK-41 | Attribute failures and skips | PASS | D6 §4.1, §7 | SEC2-01 → VerifyPassword defect (§16 STOP); `TestAbsenceGoldenEstate` → standing AB-3, unwaived; 3 skips → gated live-LLM | — | AC-17 |
| CK-42 | Verify protected surfaces and pauses | PASS | D6 §6 REG2-06/07; D1 §3 | `docs/adr/`, `tests/results/**`, pins untouched; thirteen pauses unlifted | — | AC-18 |
| CK-43 | Record successor concerns | PASS | D7 §3, D8 §2 | VerifyPassword defect, F18-3+ obligations, carried risks recorded | — | AC-19 |
| CK-44 | Record exact commits and scratch | PASS | D8 §3 | Per-path staging; scratch preserved; local-only | — | AC-18 |
| CK-45 | Return GREEN/AMBER/RED | PASS | D7 §2, D8 §1 | **RED** claimed with rationale (19/20 gates; §16 material conflict) | — | AC-20 |
| CK-46 | STOP at Authority review | PASS | D8 §1 | Execution halted at the milestone return; no further action pending Authority | — | AC-20 |
