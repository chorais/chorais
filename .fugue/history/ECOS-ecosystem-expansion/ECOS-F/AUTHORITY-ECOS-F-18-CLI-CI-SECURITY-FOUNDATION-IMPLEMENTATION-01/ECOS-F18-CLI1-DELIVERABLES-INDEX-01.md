# ECOS-F18-CLI1-DELIVERABLES-INDEX-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
Executor: Zed (FM-M7 Fugue-Fast)
Role: CLI1-D1..D8 index, CLI1-AC-01..18 disposition, and milestone-return data.

## 1. Implementation record

- Base: lattice f3edf0e (F18-1 accepted: 48b055d identity foundations + f3edf0e R-1 egress correction; accepted baseline d50c2f8, tag `ecos-f17-wsg-accepted-preservation-baseline`).
- Changed paths (exact per-path staging, local commit only, NO push):
  - `internal/profile/profile.go` — profile root, metadata/secret separation, create/load/resolve/rotate/revoke/delete over the F18-1 identity foundation, boundary validation.
  - `internal/profile/profile_test.go` — 21 package tests.
  - `cmd/lattice/main.go` — global `--profile` selection (pre-dispatch, fail-closed).
  - `cmd/lattice/profile.go` — profile management subcommands (list/create/show/delete/revoke/rotate).
  - `cmd/lattice/profile_cli_test.go` — 12 CLI-level acceptance tests.
- Verification: targeted suites green and race-clean; `go vet` and `gofmt` clean on touched surfaces; full suite `GOPROXY=off go test ./... -v`: 1831 top-level tests — 1827 PASS, 3 SKIP (gated live LLM tests), 1 FAIL (standing TestAbsenceGoldenEstate, carried and attributed); 1657 subtests all passing. No new regression.

## 2. Deliverables CLI1-D1..D8

| Deliverable | Required content | Realisation |
|---|---|---|
| CLI1-D1 | Entry baseline and accepted CLI-SEC crosswalk | This document §1 + checklist CK-01..CK-05 (ECOS-F18-CLI1-IMPLEMENTATION-CHECKLIST-01.md §2): F18-1/CLI-SEC baselines verified, inventory reused not duplicated, no-CI reality recorded |
| CLI1-D2 | TM-01..16 threat model and residual-risk register | ECOS-F18-CLI1-THREAT-MODEL-TM01-16-01.md (assets, boundaries B1..B10, all sixteen scenarios, residual register R-CLI1-1..4, verification crosswalk) — written before security-sensitive implementation (commission §4 ordering) |
| CLI1-D3 | Profile architecture and credential-storage implementation | `internal/profile/` implementation + checklist §3 (CK-09..CK-18); security posture stated in the package header |
| CLI1-D4 | CLI integration and developer test-identity evidence | `cmd/lattice/main.go` + `cmd/lattice/profile.go` + checklist §4/§5 (CK-19..CK-35) |
| CLI1-D5 | CI safeguards, provisioning and cleanup evidence | ECOS-F18-CLI1-CI-SEC-SAFEGUARDS-RECONCILIATION-01.md (CI-SEC-01..12 reconciliation, PROF-09/10 disposition, obligation transfers) + checklist §6 (CK-36..CK-48) |
| CLI1-D6 | TS/PROF security-test matrix and regression | ECOS-F18-CLI1-ACCEPTANCE-TEST-MATRIX-01.md (52 cases + TS-01..16 crosswalk + regression record) |
| CLI1-D7 | AC-01..18 acceptance and CLI/CI-2 handover | This document §3 (gate disposition) + §4 (handover) |
| CLI1-D8 | Fugue recording, commits, scratch preservation and STOP | Chorais recording (session-log §9, deliverable copy, tranche-map bullet `:18-cli-ci-1-milestone-01`); lattice per-path commit; scratch preserved; STOP at Authority review |

Supporting artefacts required by the checklist direction: ECOS-F18-CLI1-IMPLEMENTATION-CHECKLIST-01.md, ECOS-F18-CLI1-ACCEPTANCE-TEST-MATRIX-01.md, ECOS-F18-CLI1-THREAT-MITIGATION-CROSSWALK-01.md — all present in this directory.

## 3. Acceptance gate disposition (CLI1-AC-01..CLI1-AC-18)

| Gate | Requirement | Disposition | Evidence |
|---|---|---|---|
| CLI1-AC-01 | F18-1 and CLI-SEC accepted baselines verified | PASS | CK-01/CK-02; commits 48b055d, f3edf0e; CLI-SEC assessment accepted; F18-1 tests green in full suite (REG-T01) |
| CLI1-AC-02 | Prior CLI-SEC deliverables reused without duplication | PASS | CK-03/CK-04; inventory and Option C comparison reused; reserved draft reconciled without history rewrite |
| CLI1-AC-03 | Threat model TM-01..16 completed | PASS | CLI1-D2; CK-06 |
| CLI1-AC-04 | No unresolved HIGH/CRITICAL risk on implemented surfaces | PASS | Residual register R-CLI1-1..4: no HIGH/CRITICAL on implemented surfaces; carried MEDIUMs are specification-level with destinations; crosswalk §4 |
| CLI1-AC-05 | ~/.lattice profile architecture implemented securely | PASS | CK-09..CK-12; `DefaultRootPath` = `<home>/.lattice`; 0700/0600 permissions; metadata/secret separation; outside-repo boundary |
| CLI1-AC-06 | Named-profile creation, selection and deletion work | PASS | CK-13/CK-14; package + CLI tests (PROF-01, TestProfileDeleteGuard, TestNameRefusals) |
| CLI1-AC-07 | --profile resolution deterministic and fail-closed | PASS | CK-15..CK-21; PROF-03/04; TestProfileSelectionUsageErrors; no silent fallback; no implicit default profile |
| CLI1-AC-08 | Developer test identities isolated | PASS | CK-27..CK-34; TestCrossDeveloperIsolation; unique credentials; explicit environment binding; stable identity |
| CLI1-AC-09 | Credential storage, expiry, rotation and revocation enforced | PASS | CK-11/CK-12/CK-31/CK-32/CK-35; F18-1 verifier-only storage; zero-overlap rotation; terminal revocation |
| CLI1-AC-10 | CI-SEC-01..12 implemented or explicitly dispositioned | PASS | CLI1-D5: 12/12 dispositioned (implemented-at-application-level or binding CI-adoption specification); CK-48 |
| CLI1-AC-11 | CI temporary profiles and cleanup verified | PASS | CK-36/CK-44..CK-46; PROF-09/10 dispositioned with executed mechanism evidence; no-CI reality recorded |
| CLI1-AC-12 | No production authentication bypass or privileged fallback | PASS | CK-17/CK-24/CK-40/CK-47; NEG-05..NEG-10, NEG-12 all PASS; no bypass surface exists |
| CLI1-AC-13 | Secret/log/artefact disclosure tests pass | PASS | CK-18/CK-25/CK-42/CK-43; PROF-08, CLI-T06, NEG-11, REG-T07 (repository sweep clean) |
| CLI1-AC-14 | TS-01..16 crosswalk complete | PASS | Matrix §7: 15 dispositioned implemented/verified/reused; TS-15 explicitly DEFERRED to CLI/CI-2 / F18-3 (never claimed passing) |
| CLI1-AC-15 | PROF-01..12 tests dispositioned | PASS | Matrix §2: 12/12 (10 PASS, 2 DISPOSITIONED with executed mechanism evidence) |
| CLI1-AC-16 | Existing CLI and Lattice regression reconciled | PASS | CK-54..CK-56; CLI-T01..T08 (CLI-T02 DEFERRED); full-suite record with every failure/skip attributed; standing TestAbsenceGoldenEstate carried, never waived |
| CLI1-AC-17 | Protected surfaces, pauses and repository integrity preserved | PASS | CK-08/CK-57..CK-59; `docs/adr/` and `tests/results/**` zero-diff; 13 pauses intact; scratch preserved; per-path staging; local commit only, no push |
| CLI1-AC-18 | Milestone return and Authority STOP evidenced | PASS | This index + chorais recording; executor stopped at Authority review |

**18/18 PASS.** Companion rollups: 61/61 checklist items dispositioned; 52/52 matrix cases dispositioned (TS-15 and CLI-T02 explicitly DEFERRED, never counted as passing); TM-01..16 all assessed and linked to verification evidence.

## 4. CLI/CI-2 handover (reserved, F18-3)

Outstanding obligations transferred to the reserved CLI/CI-2 commission (real authenticated CLI-to-service integration):

1. **TS-15** — real authenticated CLI-to-service integration; executable only when a service exists (F18-3).
2. **CLI-T02** — protected-command population requires valid profiles; executable with the F18-3 protected command set.
3. **CI adoption safeguards** — CI-SEC-05, CI-SEC-08 and the CI-platform halves of CI-SEC-01/02/06/07/09/10 become executable preconditions for any workflow merge.
4. **Re-rated residual risks** — R-CLI1-4 (LOW now / HIGH-if-adopted-without-controls) must be closed before service exposure; TM-03/TM-04 re-rated at that milestone.
5. **No-carried-obligation rule** — nothing in this handover weakens a negative test or reopens a standing pause.

## 5. Return

**GREEN.** Basis: 18/18 acceptance gates PASS; 61/61 checklist items and 52/52 matrix cases dispositioned with executed evidence or explicitly recorded deferrals; TM verification complete with no unresolved HIGH/CRITICAL risk on implemented surfaces; no unexplained regression (the single full-suite failure is the carried, attributed standing TestAbsenceGoldenEstate under its governing authority); no weakened negative test; no protected-surface change. GREEN means the CLI/CI-1 milestone is complete — it does not assert that CI exists, that CI-SEC platform controls are running, or that TS-15/CLI-T02 have passed; those are recorded as binding obligations for CI adoption and CLI/CI-2 / F18-3.

Executor STOP: no further implementation performed; awaiting Authority review.
