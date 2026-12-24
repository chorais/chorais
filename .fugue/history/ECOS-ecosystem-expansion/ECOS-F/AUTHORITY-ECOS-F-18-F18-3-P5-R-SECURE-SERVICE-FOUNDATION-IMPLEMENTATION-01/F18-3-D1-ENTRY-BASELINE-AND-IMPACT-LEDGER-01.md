# F18-3-D1 — Entry Baseline and Impact Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stage:** F18-3.0 · **Gates served:** AC-01, AC-02, AC-03, AC-14, AC-15, AC-19

## 1. Entry verification (all PASS before any product change)

| Condition | Evidence | Result |
|---|---|---|
| Issuance of record | AUTHORITY ISSUANCE — ECOS-F:18 F18-3 recorded verbatim + receipt at `ECOS-F/AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01/` (chorais `ccb46d0d`) | PASS |
| Three instruments ISSUED / BINDING | commission + checklist (20 gates / 44 CK) + test matrix (46 cases), recorded at draft commit `60659ddc`, bound without modification | PASS |
| Chorais lane clean | HEAD `ccb46d0d` descends from `60659ddc`; zero tracked modifications; 24 pre-existing scratch entries preserved untouched incl. the three flagged external-provenance `*ALL_DELIVERABLES.md` aggregates | PASS |
| Lattice lane clean | HEAD `dd87774` (definitive accepted F18-2 corrective implementation); zero tracked modifications; 27 pre-existing scratch entries preserved untouched | PASS |
| F18-0 architecture | `0fcfc303` — ACCEPTED GREEN (26/26) | PASS |
| F18-1 identity foundation | `48b055d` + `f3edf0e` — ACCEPTED GREEN | PASS |
| CLI/CI-1 profile foundation | `4d149ff` — ACCEPTED GREEN WITH CARRIED QUALIFICATIONS | PASS |
| F18-2 delegation and trust | `e6ed43b` + corrective `dd87774` — ACCEPTED GREEN / CLOSED | PASS |
| Corrected password-verification contract | `PasswordVerificationResult{Verified, NeedsRehash}` present at `internal/identity/password.go`, projected unchanged | PASS |
| MSS-01..10 | Accepted design baseline; untouched | PASS |
| WS-B-3 authority contracts | Binding; `internal/operator` untouched; authentication never grants authority | PASS |
| F:17 baseline tag | `ecos-f17-wsg-accepted-preservation-baseline` (`d50c2f8`) present and intact | PASS |
| Protected surfaces / pins | `docs/adr/` (pause #9), `tests/results/**`, pins — untouched through the milestone | PASS |
| Thirteen standing pauses | UNLIFTED throughout | PASS |
| Standing AB-3 failure | `TestAbsenceGoldenEstate` carried, unwaived; regression baseline of record 1881 top = 1877/1/3 + 1657 subtests | PASS |

No material conflict was found at entry; no STOP condition of the commission was triggered.

## 2. Surface inventory (existing CLI / transport / credential entry points)

- `cmd/lattice/main.go` — existing dispatch (`case` arms per command family), global `--profile` handling and usage text (from CLI/CI-1); established exit-code convention (0 success / 1 refusal / 2 usage or internal).
- `cmd/lattice/service.go` — did not exist; created (see §3).
- `internal/profile` — accepted CLI/CI-1 root (`~/.lattice`, `LATTICE_HOME` override, `EnvHome`, `DefaultEnvironment`, `ScopeTest`, `PrincipalID(name)`, `Root.Revoke(name, now)`); resolution previously exposed metadata + secret to in-package callers only.
- Listener/transport code: **none pre-existed**. The service boundary is built exclusively on the Go standard library `net/http` — no new external dependency, satisfying the transport STOP condition by construction.
- `internal/identity` and `internal/trustfabric` — accepted F18-1/F18-2 surfaces; consumed by reference, never modified.

## 3. Implementation impact ledger (exact)

**Commit of record: lattice `5ebd1e5` — 13 paths, 2,378 insertions, local only, NO push.**

| Path | Class | Content |
|---|---|---|
| `internal/service/service.go` | new | `Config`/`New` (strict validation), `ServeHTTP` edge pipeline, `resolve()` with mandatory 401/403 stage split, `loopbackHost`, `PathAttribution = "/v1/attribution"`, `DispatchCount()` |
| `internal/service/attribution.go` | new | `ServiceAuditEvent` (closed field set), `auditLog` (0700 dir / 0600 file, JSONL at `<AuditRoot>/audit/audit.jsonl`), closed static Detail constants, `ClassAttribution` |
| `internal/service/client.go` | new | `ClientConfig{Endpoint, Timeout}` (explicit absolute **http** loopback-only URL; https refused; `Timeout > 0`), `Client.Call` → `(*Attribution, *Refusal, error)`, 64KB response cap, `ModeAsService`/`ModeOnBehalfOfUser` |
| `internal/profile/resolvesecret.go` | new (additive-only) | `ResolveSecret(name) (Metadata, string, error)` — fail-closed profile secret resolution over the accepted CLI/CI-1 root |
| `cmd/lattice/service.go` | new | `serviceCommand`: `lattice service call -endpoint URL [-mode M] [-delegation ID]`; exits 0/1/2; no `--profile` → exit 1 naming CLI-T02; attribution-summary-only output |
| `cmd/lattice/main.go` | modified (6 insertions) | `case "service":` dispatch + one usage line; no other CLI behaviour touched |
| `internal/service/harness_test.go` | new test | Real-listener fixture (127.0.0.1:0) over the REAL identity and trustfabric stores; helpers `mkPrincipal/mkCredential/mkUser/mkService/mkDelegation`; `testScope = "lattice:test"` |
| `internal/service/admission_test.go` | new test | ADM-01, 01b, 02–06, 04b |
| `internal/service/authentication_test.go` | new test | SVC-01..06 |
| `internal/service/execution_test.go` | new test | DEX-01..06, EFF-01..04 |
| `internal/service/boundary_test.go` | new test | SEC3-01..08 |
| `internal/service/disclosure_test.go` | new test | ATTR-01..03 (audit stream at `<dir>/audit/audit.jsonl`) |
| `cmd/lattice/service_cli_test.go` | new test | INT-01..06 |

**Zero-modification guarantee:** no byte of `internal/identity`, `internal/trustfabric`, `internal/iceberg`, `internal/operator`, `docs/adr/` or `tests/results/**` was touched. `internal/profile` received exactly one additive file.

## 4. Contract reconciliation — TS-01..16 and SEC-01..16 against the service surface

| Requirement | Treatment at the F18-3 boundary |
|---|---|
| TS-01 ephemeral min-permission principal | Carried (CLI/CI-1); projected via `testScope`-scoped developer/CI identities reaching the service (INT-03/INT-04) |
| TS-02 expiry/revocation | F18-1 contracts reused unchanged; verified at the boundary (SVC-04/05, INT-05) |
| TS-03 no production-resource access | Loopback-only bind + explicit-endpoint client (SEC3 posture; AC-03) |
| TS-04 missing auth fails closed | Uniform 401 envelope (ADM-03, SVC-02/03) |
| TS-05 insufficient permissions refused | 403 execution-refused envelope; governance refusal precedence (EFF-02) |
| TS-06 anonymous only where authorised | No anonymous privileged execution (SEC3-01); no anonymous endpoints exist |
| TS-07 test-only config unavailable in production | `ProfileIntegration` refused unless `Environment=test` (SEC3-02) |
| TS-08 no secrets in logs/snapshots | Closed audit field set + edge envelopes (ATTR-01..03) |
| TS-09 parallel isolation | Carried (CLI/CI-1, CI-T11 posture); CI adoption remains specification-bound |
| TS-10 test storage isolation/cleanup | Carried (CLI/CI-1); CI cleanup remains CI-adoption-bound |
| TS-11 CLI exit codes / typed errors | Preserved (INT-06; exits 0/1/2) |
| TS-12 CI without long-lived privileged credentials | **CI-platform control remains specification-bound** — no CI workflow exists (carried CLI/CI-1 qualification, unchanged) |
| TS-13 rotation isolation | Carried (F18-1/CLI/CI-1) |
| TS-14 failed setup cannot fall back to privileged anonymous execution | SEC3-06 |
| TS-15 real authenticated CLI-to-service integration | **DISCHARGED by INT-01** — implemented and passing now |
| TS-16 existing CLI behaviour compatible | INT-06 + full regression |
| SEC-01..07, SEC-10..16 | Preserved via F18-1/F18-2 reuse and the SEC3 population |
| SEC-08/SEC-09 (delegated execution) | Projected via F18-2 `ResolveServiceExecution`/`ResolveDelegatedExecution` unchanged (DEX/EFF populations) |

## 5. Deviation of record

The issued instrument sketched `ResolveSecret` as `(Metadata, string, time.Time)`. The implemented signature is `(Metadata, string, error)` — the time return is omitted because resolution performs no authentication and consumes no clock input. Recorded here as a deviation without semantic change; no other deviation from the issued instruments exists.

## 6. Threat-model update for the network surface (TM-01..16 addendum)

The CLI/CI-1 threat model (TM-01..16, residual register R-CLI1-1..4) is extended for the service boundary:

| New network-surface consideration | Mitigation | Verification |
|---|---|---|
| Endpoint probing / undeclared capability dispatch | Path checked only AFTER authentication; unknown path → 404; no capability surfaced to unauthenticated callers | ADM-04b, ADM-05 |
| Authentication-stage confusion (401 vs 403 folding) | Mandatory stage split; uniform `unauthenticated` envelope across ALL authentication causes; exact reasons audit-only | ADM-04, SVC-01..06 |
| Request smuggling via query/body | Non-empty `RawQuery` → 400; `ContentLength > 0` → 400 | boundary population |
| Oversized response exfiltration | Client 64KB response cap | client tests |
| Non-loopback bind exposure | `New` refuses non-loopback `BindAddress`, naming AC-03/R-1 | ADM-01b, AC-03 |
| TLS/transport improvisation | Forbidden — http loopback-only client; https refused; new external dependency = STOP (none introduced) | client tests; AC-14 |
| Cross-principal credential confusion | F18-2 acting-principal equality preserved | SEC3-03, DEX population |

Residual register impact: **R-CLI1-4 reassessed with evidence — see D5 §3.** No unresolved HIGH/CRITICAL risk affects the implemented surface.

## 7. Outstanding concerns

- TS-12, PROF-09/10 and CI-T01..12 remain accepted-as-reconciled CI-platform controls, not certified running CI controls (carried CLI/CI-1 qualification; unchanged by F18-3).
- `TestAbsenceGoldenEstate` remains the standing, unwaived AB-3 exclusion-plane failure (carried).
