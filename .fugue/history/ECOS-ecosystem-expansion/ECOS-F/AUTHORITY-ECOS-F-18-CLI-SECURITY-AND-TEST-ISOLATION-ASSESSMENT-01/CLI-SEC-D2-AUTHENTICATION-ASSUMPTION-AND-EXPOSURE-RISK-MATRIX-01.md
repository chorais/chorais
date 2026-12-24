# CLI-SEC-D2 — Authentication-Assumption and Exposure-Risk Matrix

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

**Satisfies:** CLI-SEC-AC-02 (Existing tests classified by security requirements — the assumption/exposure half); consumes CLI-SEC-D1 as its inventory basis.

**Evidence basis:** identical to CLI-SEC-D1 — captured read-only lattice inspection findings; single verification listing of `cmd/` (2026-12-24, 14 entry points); instrument §2, §3, §4, §5, §7, §10; F18-D3 for WS-S design context. Claims are traced; unknowns are PENDING, not guessed.

---

## §1 Method

1. **Inventory first.** Every row in §2 derives from the CLI-SEC-D1 inventory: the 14 verified `cmd/` entry points, the pure-data SDK facade (`Open(ProviderSpec{Name, Location})`, no server code, no Version constant), the test-estate distribution (187 files / ~1,773 functions), the two subprocess surfaces, and the captured environment-variable set.
2. **Assumptions stated as current facts, never as WS-S commitments.** For each command, the *current* authentication assumption is recorded from captured reality (no network authentication exists; identity is declared; authority is evaluated in-process). The *prospective* WS-S classification is recorded separately.
3. **Instrument §2 rule applied as an anti-classification guard:** *"Do not classify a test as safely anonymous merely because it currently runs without authentication."* Accordingly, no test or command is classified anonymous anywhere in this matrix. Where the future posture depends on a WS-S access-contract or CLI-boundary decision that has not been taken, the row is marked **PENDING** with an explicit destination phase (F18-1 identity/credential realisation; F18-3 CLI/service boundary realisation via P5-R). Where a directional classification is grounded in accepted design (F18-D3), it is labelled as design-level and still subject to finalisation in CLI-SEC-D5.
4. **No invention.** The 38 dispatcher subcommand families beyond the six captured (discovery/query/registry/synaptic/lens/engram) are not enumerated; the full per-subcommand matrix is CLI-SEC-D5's deliverable. CI configuration was not captured and is not assumed.
5. **Fail-closed default.** Any posture not established by evidence is treated as requiring the stricter treatment until proven otherwise — consistent with instrument §4 ("The test framework must fail closed when isolation or identity provisioning fails") and with the frozen-kernel doctrine already structural in the lattice repo.

---

## §2 Per-command authentication-assumption and exposure-risk matrix

Legend — current posture (all commands, grounded): **local / in-process via SDK facade; offline except `lrv` provider egress; no network authentication; declared identity; in-process authority evaluation.**
Prospective classification values: AUTHENTICATED REQUIRED / ANONYMOUS-PUBLIC ONLY IF AUTHORISED / ISOLATED IN-PROCESS / TEST SERVICE PRINCIPAL / SECURITY-NEGATIVE / PENDING(DEST).
"Test-estate impact" records which captured test populations the posture touches (distribution from CLI-SEC-D1 §3.1).

| # | Command | Current execution posture (grounded) | Prospective WS-S classification | Exposure risk under WS-S | Test-estate impact |
|---|---|---|---|---|---|
| 1 | `lattice` (38-case dispatcher) | Local; in-process; offline; no auth (none exists); 38 cases over discovery/query/registry/synaptic/lens/engram + uncaptured families | **PENDING (DEST: F18-3)** per subcommand — split between ISOLATED IN-PROCESS (pure knowledge/algorithmic cases, design-level direction per Option C) and AUTHENTICATED REQUIRED (any case promoted to a service boundary) | Concentration risk R-3: one dispatcher, 38 cases — a future auth requirement lands on many subcommands at once | Broadest: `cmd/` tests (9 files / 109 funcs) plus in-process `internal/` coverage (151 files / 1,530 funcs); full per-subcommand classification PENDING (DEST: CLI-SEC-D5) |
| 2 | `lattice-exchange` | Local; in-process; operates over exchange seams TS-1..4; no auth | **PENDING (DEST: F18-3)** — design-level direction: AUTHENTICATED REQUIRED once P5-R places exchange behind Layer-A with real enforcement (SEC-14; F18-D3 §1, §5); its tests then require TEST SERVICE PRINCIPAL (TS-15) | First CLI surface whose service realisation is already designed (P5-D/P5-R); refusal behaviour must be typed, never silent fallback | Exchange/trust-related tests in `internal/`; any `cmd/`-level exchange tests share the dispatcher-independent surface |
| 3 | `lrv` | Local; in-process; **plus unauthenticated outbound LLM-provider egress** (generation path `http.Client` → Ollama-compatible endpoint via `WS_D_LLM_*`) | **PENDING (DEST: F18-3)** for the Lattice authority posture; provider egress itself is provider trust, never Lattice authority (F18-D3 §5) — tests for it route to ISOLATED IN-PROCESS with stubbed/isolated provider (Option B) | R-1 (LAN-IP default egress); egress is environment-dependent (R-7) | `cmd/` tests touching generation; `WS_D_LLM_*` / `LATTICE_TEST_LLM_*` env contract |
| 4 | `absencecheck` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; current design-level direction ISOLATED IN-PROCESS unless individually promoted to a service boundary | Low individually; inherits dispatcher-era migration mechanics if promoted | `cmd/` tests (subset of 9 files / 109 funcs) |
| 5 | `behaviourgen` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 6 | `certify` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually; certification semantics may later require attributed execution records (MSS-06) — decision PENDING | `cmd/` tests (subset) |
| 7 | `conformance` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 8 | `fidelitycheck` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 9 | `lifecycle` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 10 | `reeval` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 11 | `registergen` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually; touches registry family contracts (accepted, TS-16 preservation applies) | `cmd/` tests (subset) |
| 12 | `restartcheck` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 13 | `semantic-matrix` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| 14 | `understanding` | Local; in-process; offline; no auth | **PENDING (DEST: F18-3)**; direction ISOLATED IN-PROCESS | Low individually | `cmd/` tests (subset) |
| — | Subprocess test surfaces (`sdk/sdk_test.go`, `internal/platform/platform_test.go`) — surfaces, not commands, included because they are the first principal-provisioning candidates | Spawn subprocesses; only observers of a real process/service boundary; no credentials exist | **TEST SERVICE PRINCIPAL** once a service boundary exists (design-level direction; Option A/C); ISOLATED IN-PROCESS until then | R-2 | 2 files within `sdk/` (9 files / 53 funcs) and `internal/` (151 files / 1,530 funcs) |
| — | Estate-wide negative-path subject (no network auth exists) | No executable subject | **SECURITY-NEGATIVE** (future; TS-04..TS-07, TS-14) — specified, not executable today | R-4 (preserve fail-closed screening) | New tests, not migrations |

**Matrix caveats.** (a) The directional "ISOLATED IN-PROCESS" entries are design-level expectations grounded in instrument §3 Option C and the captured in-process posture; they are **not** per-command determinations, which instrument §5 requires and CLI-SEC-D5 delivers. (b) No command is classified ANONYMOUS-PUBLIC: whether any operation is explicitly public is a WS-S access-contract decision **PENDING (DEST: F18-1/F18-3)**. (c) No command is classified AUTHENTICATED REQUIRED outright: which commands sit behind a service boundary is the F18-3 CLI design decision, **PENDING (DEST: F18-3)**.

---

## §3 Estate-level exposure risks

### R-1 — `WS_D_LLM_*` hardcoded LAN-IP default egress

**Risk.** Test LLM configuration (`WS_D_LLM_*`) carries **a DEFAULT that falls back to a hardcoded LAN IP `http://192.168.68.86:11434`**. Tests that exercise the generation path may therefore reach an unintended host **by default**, with no explicit opt-in. This is (a) a network-isolation risk — test egress to a specific physical-LAN host is environment-coupled and non-hermetic; (b) an anti-pattern against instrument §4's "No silent fallback" constraint, in miniature: a missing explicit configuration silently produces a *different* behaviour (targeting the LAN IP) rather than failing closed; (c) a hygiene risk if that host is ever a shared or production-adjacent machine. Severity: the only egress-bearing command surface is `lrv`/generation, so blast radius is bounded, but the default is exactly the shape instrument §4 prohibits.

### R-2 — Subprocess tests as the first principal-provisioning surfaces

**Risk.** Subprocess-spawning tests exist **only** in `sdk/sdk_test.go` and `internal/platform/platform_test.go`. They are the only tests that can observe a real process/service boundary. When WS-S introduces an enforceable authentication boundary, these are the **first** surfaces requiring test service-principal provisioning (TS-01..TS-03, TS-15) — ahead of the ~1,770 in-process tests, which can continue exercising authority contracts in-process. If provisioning design is deferred, the subprocess surfaces are where an improvised, insecure workaround (shared secret, bypass flag) is most likely to be invented under time pressure. Countering fact (grounded): no credentials, test identities, or bypass flags exist anywhere today, so the workaround temptation has no existing precedent in the estate — but that is also why these two files must be the *designed* first adopters of Option A/C ephemeral principals.

### R-3 — The 38-case dispatcher as a single choke point

**Risk (concentration).** `lattice` dispatches 38 cases through one entry point. Any future authentication requirement applying at the dispatcher boundary affects many subcommands simultaneously: a single change of posture (e.g. dispatcher-level credential supply or principal resolution) silently re-scopes 38 command behaviours at once, and a defect there has a 38-case blast radius. Output/exit-code contracts (TS-11, TS-16) must be checked per case, not per entry point.
**Advantage (migration).** The same choke point is a migration advantage: principal resolution, credential supply, and failure reporting (instrument §5 items) can be designed **once** at the dispatcher seam rather than 14 times across entry points, and the six captured families (discovery/query/registry/synaptic/lens/engram) plus uncaptured cases can be classified by shared posture rather than one by one. The 14 standalone entry points remain individually addressable. Net: the choke point must be treated as a *designed* seam in CLI-SEC-D5, not an accidental one.

### R-4 — Configuration precedence as a potential bypass vector; frozen-kernel screening as the standing countermeasure

**Risk.** Lattice configuration precedence is **flags → env → `.lattice/config.yaml`**. Any future test-mode convenience introduced as a flag or environment variable would occupy the *highest*-precedence tiers — precisely the tiers an operator cannot inspect from a committed config file, and the shape of instrument §4's prohibitions ("No global environment variable that disables authorisation", "No test-mode authentication bypass in production").
**Standing countermeasure (grounded, must be preserved).** `internal/platform/config.go` performs frozen-kernel screening that **refuses bypass-shaped configuration keys** — a structural fail-closed asset. It already guarantees that no bypass-shaped key can be introduced via configuration at any precedence tier. This asset is a preservation target (CLI-SEC-D7 / AC-10), not a gap: the risk is that future work assumes the screening is a substitute for not introducing bypass-shaped keys at all. It is a backstop; the design rule remains that no test-only facility can be enabled in production (Option B), and WS-S identity configuration must be designed to pass the screening (F18-D3 §1).

### R-5 — Absent CI configuration detail; credential provisioning in CI undetermined

**Risk.** CI configuration was **not captured**. How CI executes tests, whether it has network egress, whether it could reach `192.168.68.86` (R-1), and how it would provision ephemeral test principals (TS-12: "CI runs without long-lived privileged credentials") are all **undetermined**. Per §1 method, nothing is assumed: **CI CONFIGURATION DETAIL: TO BE VERIFIED AT IMPLEMENTATION** (destination: CLI-SEC-D4 / AC-08).
**Invariants regardless of findings.** The fail-closed rule applies regardless of what verification finds: no long-lived privileged credentials; failed identity provisioning must fail the run closed (TS-14), never fall back to unauthenticated privileged execution; no secrets in logs/snapshots (TS-08). R-1's LAN-IP default makes this non-abstract: if CI shares a network with that host, default-configuration test runs egress to it.

### R-6 — Mass principal-provisioning retrofit of ~1,500+ internal tests

**Risk.** The `internal/` estate alone is 151 files / 1,530 test functions, plus `tests/` (18/81) and `cmd/` (9/109). Forcing these in-process tests into test service-principal provisioning would (a) create enormous mechanical churn with no security benefit — in-process tests exercise authority evaluation directly and need no credential to do so honestly; (b) **normalise test credentials**, eroding the estate's current structural property that no credentials exist anywhere and thereby weakening vigilance for real credential leakage (TS-08); (c) multiply principal-lifecycle surface (expiry, revocation, rotation — TS-02, TS-13) for zero additional contract coverage. Instrument §3 Option C line 1 ("Isolated in-process tests for pure knowledge and algorithmic functionality") exists precisely to prevent this. Routing: **Option C isolation** — principals only where a real boundary is exercised (R-2 surfaces, future service-boundary integration tests); everything else stays isolated in-process.

### R-7 — Environment-dependent test egress target (grounded extension of R-1)

**Risk.** Beyond the hardcoded default, the captured env-var set (`WS_D_LLM_*`, `LATTICE_PROVIDER`, `LATTICE_LOCATION`, `LATTICE_TEST_LLM_NUM_CTX`, `LATTICE_TEST_LLM_PREDICT`) makes the test network surface **environment-dependent**: two runs of the same suite can target different providers/hosts depending on ambient environment. This conflicts with deterministic, hermetic test design and with instrument Option B ("No production service endpoints are reachable"). The egress target must become an explicit, asserted test input (with isolation enforced at the test-environment level), not an ambient property. Severity: low today (bounded to the generation path), but it is the same shape as R-1 and should be corrected by the same design.

---

## §4 Risk-to-requirement routing

| Risk | Addressing deliverable / gate | Phase destination | Mechanism |
|---|---|---|---|
| **R-1** LAN-IP default egress | CLI-SEC-D3 (Option B evaluation), CLI-SEC-D4 (recommended isolation architecture) | F18-1 (test isolation & credential provisioning design realisation); enforcement at implementation | Option B rule "no production service endpoints are reachable"; replace silent default with explicit, asserted provider configuration; stub or sandbox the LLM endpoint; TS-12 guard |
| **R-2** Subprocess surfaces first-principals | CLI-SEC-D3 (Option A evaluation), CLI-SEC-D4 (test-identity architecture), CLI-SEC-D5 (migration plan ordering) | F18-3 (service-boundary realisation) with identity substrate from F18-1 | Ephemeral test principals with minimal permissions, expiry/revocation (TS-01..TS-03); subprocess surfaces designated the first migration cohort |
| **R-3** Dispatcher choke point | CLI-SEC-D5 (CLI compatibility and per-subcommand migration plan) | F18-3 | Design principal resolution / credential supply / typed failure reporting once at the dispatcher seam (instrument §5 items); verify output/exit-code contracts per case (TS-11, TS-16); full 38-case enumeration prerequisite — PENDING (DEST: CLI-SEC-D5) |
| **R-4** Config-precedence bypass vector | CLI-SEC-D7 (preservation register) | F18-0 (preserved now) → F18-1 realisation | Preserve frozen-kernel screening (`internal/platform/config.go`) as a protected surface (AC-10); rule: WS-S identity configuration must pass screening (F18-D3 §1); no test-only facility activatable in production (Option B) |
| **R-5** CI undetermined | CLI-SEC-D4 (CI compatibility), gate CLI-SEC-AC-08 | Verification at implementation | **PENDING** verification of CI configuration; fail-closed invariants bind regardless: no long-lived privileged credentials (TS-12); failed provisioning fails closed (TS-14); no secrets in logs/snapshots (TS-08) |
| **R-6** Mass principal retrofit | CLI-SEC-D3 (hybrid recommendation justification), CLI-SEC-D5 (migration scoping) | F18-3 | Option C routing: in-process tests remain isolated in-process; principals only at real boundaries; prevents credential normalisation |
| **R-7** Environment-dependent egress target | CLI-SEC-D4 (deterministic test-environment architecture) | F18-1 | Same mechanism as R-1, applied to all provider-selection variables: explicit asserted inputs, hermetic environment, no ambient provider resolution |

Cross-cutting: all routes inherit the instrument §4 mandatory constraints verbatim, and the WS-S access-contract decision (which operations, if any, are anonymous-public) is **PENDING (DEST: F18-1/F18-3)** and gates final per-command/per-test classification in CLI-SEC-D5.

---

## §5 Explicit non-effect statement

**Explicit non-effects (per instrument §10).** This document is a design/assessment record only. It does **not**: implement authentication; change existing CLI commands; rewrite tests; create persistent service accounts; introduce production credential storage; open ECOS-G; release F18-1 through F18-5; modify security policy; alter Lattice knowledge storage; change protected surfaces; or lift standing pauses. It classifies nothing as safely anonymous, proposes no credential material, and records no secret values beyond the captured finding that a LAN-IP default exists (recorded for risk purposes only; no remediation is performed by this document). No product, CLI or test-framework change was made or is authorised by this matrix.

---

**Boundaries preserved:** no product/CLI/test change made or authorised; F18-1..F18-5 RESERVED; P5-R blocked pending MSS acceptance; thirteen pauses binding; no test-mode authority bypass — fail closed.

*End of CLI-SEC-D2.*
