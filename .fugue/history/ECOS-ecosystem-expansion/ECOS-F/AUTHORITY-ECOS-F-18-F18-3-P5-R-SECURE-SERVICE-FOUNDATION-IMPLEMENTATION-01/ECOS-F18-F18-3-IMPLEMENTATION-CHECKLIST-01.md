# ECOS-F18-F18-3-IMPLEMENTATION-CHECKLIST-01

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-ACCEPTANCE-CHECKLIST-01 (ISSUED / BINDING)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

**Checklist result: 44/44 PASS.** Each item records status, evidence, observed result and outstanding concern. No item is marked PASS merely because its design exists — every PASS cites executed evidence.

| ID | Required action | Status | Evidence | Observed result | Outstanding concern | Gate |
|---|---|---|---|---|---|---|
| CK-01 | Verify F18-2 closure incl. corrective | PASS | D1 §1; lattice `e6ed43b`+`dd87774`, chorais `13ae9b54` | F18-2 ACCEPTED GREEN / CLOSED; `PasswordVerificationResult{Verified, NeedsRehash}` present as projection baseline | — | AC-01 |
| CK-02 | Reconcile TS-01..16 against service surfaces | PASS | D1 §4 crosswalk table | TS-15 discharged (INT-01); TS-12 remains CI-platform-bound; others carried/projected | TS-12 CI control spec-bound | AC-01 |
| CK-03 | Reconcile SEC-01..16 against service surfaces | PASS | D1 §4 | SEC-08/09 projected via F18-2 unchanged; others preserved via F18-1/CLI-CI-1 reuse | — | AC-01 |
| CK-04 | Inventory existing CLI/lrv command surfaces and listener/transport code | PASS | D1 §2 | Dispatch + usage in `cmd/lattice/main.go`; NO pre-existing listener/transport code; stdlib-only foundation | — | AC-02 |
| CK-05 | Update TM-01..16 threat model for the network surface | PASS | D1 §6 addendum | 7 network-surface considerations assessed with mitigations and verification tests | Residuals carried in D8 §5 | AC-11 |
| CK-06 | Complete R-CLI1-4 reassessment | PASS | D5 §3 — WITH EVIDENCE | Loopback-by-construction keeps residual non-HIGH/CRITICAL; CI-adoption HIGH conditional dormant | Re-demonstrate before CI adoption / external exposure | AC-15 |
| CK-07 | Determine transport/listener posture from accepted design | PASS | D2 §5 | Stdlib `net/http`, explicit loopback bind, no TLS improvisation, no new dependency; STOP not triggered | External/transport exposure reserved to successors | AC-14 |
| CK-08 | Establish impact ledger; verify protected surfaces and scratch baseline | PASS | D1 §1, §3; D8 §3 | 13 paths / 2,378 insertions; zero mods to identity/trustfabric/iceberg/operator/docs/tests-results; scratch 27+24 preserved | — | AC-19 |
| CK-09 | Explicit admission configuration | PASS | D2 §1; ADM-01 | Empty/undeclared bind refused with typed refusal; closed Environment set | — | AC-02 |
| CK-10 | Fail-closed undeclared-endpoint refusal | PASS | D2 §2; 404 envelope | Unknown path → 404 `unknown-endpoint`, only AFTER authentication | — | AC-02 |
| CK-11 | Identity-before-dispatch ordering | PASS | ADM-05 | Unauthenticated request to unknown path → 401, not 404 | — | AC-04 |
| CK-12 | Typed edge refusals | PASS | D2 §2 table | Five byte-exact closed envelopes (401/403/400/404/405) | — | AC-04 |
| CK-13 | Internal-reason exclusion from edge responses | PASS | ADM-04; uniform 401 | All authentication causes produce the identical envelope; exact reason audit-only | — | AC-04 |
| CK-14 | F18-1 credential verification projection | PASS | D2 §3; SVC-01..03; `internal/identity` untouched | `identity.Authenticate` reused unchanged; corrected password contract projected as-is | — | AC-05 |
| CK-15 | Expiry/revocation/suspension fail-closed | PASS | SVC-04/05/06 | All three refused with uniform 401 at the boundary | — | AC-06 |
| CK-16 | No anonymous privileged fallback | PASS | SEC3-01 | No anonymous endpoint or fallback exists | — | AC-11 |
| CK-17 | No test bypass in production | PASS | SEC3-02; D2 §1 (ProfileIntegration gate) | Test-only configuration refused outside `Environment=test` | — | AC-11 |
| CK-18 | Credential-free diagnostics | PASS | ATTR-01..04; client errors carry URL only | No secret in responses, logs, audit or CLI output | — | AC-13 |
| CK-19 | F18-2 execution semantics projection | PASS | D3 §1; `ResolveServiceExecution`/`ResolveDelegatedExecution` reused unchanged | `internal/trustfabric` byte-identical to accepted state | — | AC-07 |
| CK-20 | No-as-user-without-delegation | PASS | DEX-02; 400 pre-check on missing `Lattice-Delegation-ID` | Service key alone can never act as a user | — | AC-08 |
| CK-21 | Revocation effective for subsequent requests | PASS | D3 §3; SVC-05, DEX-04, DEX-06, INT-05 | Credential, delegation, principal-suspension and profile revocation all effective on the next request | — | AC-09 |
| CK-22 | Per-request effective-authority intersection | PASS | D4 §1; EFF-01, DEX-05 | Intersection computed per request from stores; empty ⇒ refusal | — | AC-10 |
| CK-23 | Governance refusal precedence | PASS | EFF-02; WS-B-3 preserved (`internal/operator` untouched) | Governance refusal overrides admission and trust; no governance engine invented in authentication | — | AC-11 |
| CK-24 | Attribution record per request | PASS | D4 §3; EFF-03 | Calling service, credential, owner, delegator, acting principal, scopes, decision all recorded | — | AC-12 |
| CK-25 | Audit without secrets | PASS | D4 §3/§4; ATTR-03 | Closed-field `ServiceAuditEvent`; no field accepts secret material; 0700/0600 stream | — | AC-13 |
| CK-26 | No durable-session expansion | PASS | EFF-04 | Every request re-resolves from stores; no privileged state survives across requests | — | AC-07 |
| CK-27 | No new delegation semantics | PASS | D3 §4 | No delegation issuance/chaining/trust-policy change; F18-2 contracts unmodified | — | AC-07 |
| CK-28 | TS-15 implementation | PASS | D5 §1; INT-01 | Real authenticated CLI→service round trip over a real listener with real profile credentials | Discharged — no longer deferred | AC-16 |
| CK-29 | CLI-T02 implementation | PASS | D5 §2; INT-02 | `service call` without `--profile` exits 1 naming CLI-T02; no privileged default | Discharged — no longer deferred | AC-17 |
| CK-30 | Profile-provided credentials against the service | PASS | INT-01/INT-03; `internal/profile/resolvesecret.go` (additive) | `ResolveSecret` fail-closed over the accepted CLI/CI-1 root; deviation of record: no `now` return (D1 §5) | — | AC-16 |
| CK-31 | Developer test-identity integration | PASS | INT-03 | KindUser profile principal with `lattice:test` scope reaches the service in test mode | — | AC-16 |
| CK-32 | CI ephemeral identity integration (test mode only, no production credentials) | PASS | INT-04 | Per-job isolated `LATTICE_HOME`; test-mode identity; no developer-profile inheritance; no production credentials | CI workflow itself still does not exist | AC-16 |
| CK-33 | CI-SEC-01..12 posture preserved in the new surface | PASS | D5 §2/§4 | Application-level posture preserved; CI-platform controls remain accepted-as-reconciled, not certified running | Carried CLI/CI-1 qualification unchanged | AC-17 |
| CK-34 | Secret redaction in CLI/service integration evidence | PASS | INT-01 assertions (secret absent from stdout/stderr); ATTR-04 | Client errors carry URL only, never headers; no secret in any integration output | — | AC-13 |
| CK-35 | Exit-code and typed-error compatibility | PASS | INT-06; exits 0/1/2 | Established CLI conventions preserved | — | AC-17 |
| CK-36 | Execute security-negative tests | PASS | D6 §1; SEC3-01..08 + negative DEX/SVC rows — all PASS | Negative population green; nothing weakened | — | AC-11 |
| CK-37 | Full-matrix disposition | PASS | D7 §3 | 46/46 PASS · 0 FAIL · 0 BLOCKED · 0 DEFERRED | — | AC-20 |
| CK-38 | F18-1 / CLI-CI-1 / F18-2 regression | PASS | D6 §5 (REG3-01..04) | All predecessor suites green in the clean-cache run of record | — | AC-18 |
| CK-39 | Lattice full regression vs the 1881-top baseline | PASS | D6 §2 | 1922 top = 1918 PASS / 1 FAIL / 3 SKIP + 1657 subtests; delta +41 fully accounted (35 service + 6 INT) | — | AC-18 |
| CK-40 | Failure/skip attribution | PASS | D6 §3 | Sole failure `TestAbsenceGoldenEstate` — standing AB-3 cause byte-identical to accepted baselines; 3 skips gated live-LLM | Standing failure carried unwaived | AC-18 |
| CK-41 | Protected surfaces and pauses | PASS | D1 §1, §3; D8 §3 | `docs/adr/`, `tests/results/**`, pins untouched; thirteen pauses UNLIFTED | — | AC-19 |
| CK-42 | Record successor concerns | PASS | D7 §4 | F18-4/F18-5/ECOS-G boundaries; external-exposure reservation; CI-adoption prerequisites recorded | — | AC-19 |
| CK-43 | Record exact commits and scratch | PASS | D8 §2/§3 | Lattice `5ebd1e5`; lineage to `d50c2f8` verified; per-path staging; scratch preserved | — | AC-19 |
| CK-44 | GREEN/AMBER/RED return and STOP | PASS | D7 §2; D8 §1/§6 | **GREEN** returned; execution halted at the milestone review | — | AC-20 |
