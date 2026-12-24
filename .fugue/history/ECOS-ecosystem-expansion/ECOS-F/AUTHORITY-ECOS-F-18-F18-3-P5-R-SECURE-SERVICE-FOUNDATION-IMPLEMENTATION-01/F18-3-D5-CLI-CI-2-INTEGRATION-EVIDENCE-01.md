# F18-3-D5 — CLI/CI-2 Integration Evidence (TS-15, CLI-T02, R-CLI1-4 Reassessment)

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stage:** F18-3.4 · **Gates served:** AC-15, AC-16, AC-17 · **Evidence:** INT-01..06 (cmd/lattice/service_cli_test.go, 6/6 PASS)

## 1. TS-15 — DISCHARGED: real authenticated CLI-to-service integration (AC-16)

The obligation deferred since CLI/CI-1 ("Real authenticated CLI-to-service integration — DEFER to CLI/CI-2 / F18-3") is now implemented and passing in the real runtime, not merely destination-recorded:

- INT-01 (`TestINT01AuthenticatedServiceRoundTripTS15`) — a real profile created in a real CLI/CI-1 root, its secret resolved through the new additive `profile.ResolveSecret`, driven over an actual network round trip (`service.NewClient` → real listener on `127.0.0.1:0`) with the service principal authenticated through the real F18-1 store and the attribution summarised without secret material. The test additionally asserts the profile secret appears in neither CLI stdout nor stderr (ATTR-04 evidence).
- TS-15 is therefore recorded as **DISCHARGED / PASSING** — never claimed during CLI/CI-1, now genuinely satisfied. The standing crosswalk entry "TS-15 → DEFERRED: CLI/CI-2 / F18-3" is closed by this evidence.

## 2. CLI-T02 — DISCHARGED: protected commands require valid profiles (AC-17)

- INT-02 (`TestINT02ProtectedServiceCommandRequiresProfileCLI_T02`) — `lattice service call` without an explicit `--profile` exits 1 and names CLI-T02; there is no privileged default profile and no silent fallback. This closes the single deferred CLI-T population case from CLI/CI-1.
- INT-03 — developer test identity (KindUser profile principal, `lattice:test` scope) reaches the service in test mode.
- INT-04 — CI ephemeral identity reaches the service in test mode via an isolated `LATTICE_HOME` per job (`t.Setenv(profile.EnvHome, ...)`), with no production credentials and no developer-profile inheritance.
- INT-05 — profile revocation (`root.Revoke(name, now)`) blocks subsequent CLI-service requests: the next call fails closed (exit 1, typed refusal) and the service refuses the now-invalid credential with the closed envelope.
- INT-06 — existing CLI behaviour remains compatible (established exit codes 0/1/2, typed errors, unrelated commands unaffected — cross-checked by the full regression REG3 population).

CI-SEC-01..12 posture is preserved in the new surface: the CLI integration consumes only test-mode profile identities; no CI workflow exists (carried CLI/CI-1 qualification — CI-platform controls remain specification-bound, unchanged by F18-3).

## 3. R-CLI1-4 reassessment — WITH EVIDENCE (AC-15)

R-CLI1-4 (CLI/CI-1 register): *"LOW currently; HIGH if CI is adopted without controls"* — reassessment was mandatory before authenticated service exposure could be enabled.

**Evidence-based reassessment — residual remains non-HIGH/CRITICAL on the implemented surface:**

| Factor | Evidence |
|---|---|
| Bind exposure | `service.New` refuses non-loopback `BindAddress` by construction; no implicit default binding exists (ADM-01/06) — the service cannot be exposed to a LAN/external interface through configuration alone |
| Client exposure | `service.NewClient` refuses non-loopback and `https` endpoints; explicit absolute URL required |
| Test/production separation | `ProfileIntegration` refused unless `Environment=test` (SEC3-02); CI/developer identities are test-mode-only (INT-03/04) |
| Credential material | Reveal-once `latt_` secrets never appear in any edge response, audit field, CLI output or error (ATTR-01..04) |
| Revocation at exposure | Profile revocation blocks subsequent authenticated requests (INT-05) |

**Conclusion:** the implemented authenticated surface is loopback-by-construction with test-mode-only profile integration; the R-CLI1-4 HIGH conditional (CI adopted without controls) remains **dormant** — no CI workflow exists, and CI adoption or external/transport exposure remains RESERVED to successor milestones with the CI-adoption controls as binding prerequisites. No unresolved HIGH/CRITICAL risk affects the implemented surface; the commission's R-CLI1-4 STOP condition was not triggered.

## 4. Outstanding concerns

- TS-12 / CI-T01..12 / PROF-09/10 remain accepted-as-reconciled, not certified running CI controls (carried; must be demonstrated in an actual CI environment before CI adoption).
- External/transport exposure (non-loopback bind, TLS, service discovery) is NOT authorised by F18-3 and remains reserved to successor milestones.
