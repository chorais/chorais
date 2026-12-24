# CLI-SEC-D1 — CLI Command and Test-Estate Inventory

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

**Satisfies:** CLI-SEC-AC-01 (Complete CLI command and authentication-assumption inventory); contributes evidence to CLI-SEC-AC-02.

**Evidence basis:** captured read-only lattice inspection findings (recorded in this assessment session); a single verification listing of `cmd/` (2026-12-24); the instrument text (§2, §4, §5, §8, §10); F18-D3 (WS-S Trust Fabric Architecture and Security Addendum Reconciliation) for WS-S design context. Every claim about the lattice repository below traces to one of these. Items not captured are recorded explicitly as PENDING / TO BE VERIFIED, not inferred.

---

## §1 CLI command inventory

### 1.1 Entry points — verified

A single verification listing of `/Users/calum.shaw-mackay/dev/lattice/cmd/` (2026-12-24) confirms **14 command entry points**:

| # | Entry point | Captured characterisation |
|---|---|---|
| 1 | `lattice` | Main CLI — a 38-case dispatcher including discovery/query/registry/synaptic/lens/engram subcommand families |
| 2 | `lattice-exchange` | Exchange-surface entry point (exchange trust seams TS-1..4 are the P5-D/P5-R design destination per F18-D3 §1) |
| 3 | `lrv` | Entry point with the only captured outbound network behaviour in the product surface (generation path; outbound `http.Client` to an Ollama-compatible provider — F18-D3 §1) |
| 4 | `absencecheck` | Standalone command entry point |
| 5 | `behaviourgen` | Standalone command entry point |
| 6 | `certify` | Standalone command entry point |
| 7 | `conformance` | Standalone command entry point |
| 8 | `fidelitycheck` | Standalone command entry point |
| 9 | `lifecycle` | Standalone command entry point |
| 10 | `reeval` | Standalone command entry point |
| 11 | `registergen` | Standalone command entry point |
| 12 | `restartcheck` | Standalone command entry point |
| 13 | `semantic-matrix` | Standalone command entry point |
| 14 | `understanding` | Standalone command entry point |

Verified count: **14** (`ls cmd/` → 14 directories). This matches the captured findings exactly; no additional or missing entry point was observed.

### 1.2 Dispatcher families — as captured

The `lattice` dispatcher contains **38 cases** per the captured inspection. The captured findings enumerate the following subcommand families: **discovery, query, registry, synaptic, lens, engram** (described as "incl.", i.e. representative, not exhaustive).

**PENDING (DEST: CLI-SEC-D5):** the complete 38-case subcommand enumeration was NOT captured in the inspection findings and is not established by the single `cmd/` listing. The full per-subcommand classification required by instrument §5 ("For each command, specify…") is finalised in CLI-SEC-D5. No subcommand list is invented here.

### 1.3 SDK surface relationship

All CLI entry points operate over the SDK, which is captured as a **pure-data facade** — `Open(ProviderSpec{Name, Location})` — with **no server code** and **no Version constant** anywhere. There is therefore no network service boundary in the SDK for any command to authenticate against today. The single outbound network behaviour captured in the product surface is the generation path's `http.Client` egress to an Ollama-compatible endpoint (reachable via `lrv`/generation), which is provider egress, not Lattice service authentication.

---

## §2 Current authentication and authorisation assumptions

**Grounded reality (from captured findings and F18-D3 §1):** today **NO command performs network authentication**. This is a structural fact, not a policy choice awaiting enforcement:

- **No server code exists.** The SDK is a pure-data facade; F18-D3 §1 records "no network server" as an explicit gap. No command can perform network authentication because there is no network service to authenticate to.
- **No credentials, tokens, test identities, or test-mode/bypass flags exist anywhere in the test estate.** There is structurally nothing to bypass. F18-D3 §1: "No test-mode/bypass flags exist anywhere — fail-closed doctrine is already structural."
- **The existing identity/authority machinery is invoked through the SDK/CLI code paths, not network authentication.** The captured auth/governance surface is:

| Machinery | Location (captured) | Current invocation posture |
|---|---|---|
| Declared identity (identity by declaration, no issuance authority) | `internal/identity/declared.go` | In-process, via SDK/CLI paths |
| Operator permissions and authority (governance-evaluated authority; FB-GOVERNANCE-ROLE-ASSIGNMENT records) | `internal/operator/permission.go`, `internal/operator/authority.go` | In-process, via SDK/CLI paths |
| Closed role set RoleNone/RoleDeploy/RoleConfig/RoleOps; closed action set A-1..A-14; pins PB-2 (secrets never create trust), PB-3 (authentication is not identity) | `internal/platform/authsecrets.go` (preservation pins PS-3 AUTH-1..9, PS-4 SEC-1..9) | In-process; substrate the WS-S authority model must preserve |
| Layer-A admission gate (ADR-0157, TR-LAYER-1) | `internal/authoritytrust/gate.go` | In-process admission; every service request passes Layer-A (F18-D3 §1) |
| Frozen-kernel configuration screening (refuses secret/identity/bypass-shaped configuration keys) | `internal/platform/config.go` | In-process; hardens against bypass-shaped configuration |

**What each command surface currently assumes** (grounded, category-level; per-command finalisation is CLI-SEC-D5):

1. **`lattice` (dispatcher) and the 11 standalone check/generation commands** — assume local, in-process execution against the SDK facade; assume identity is *declared* (by assertion), authority is evaluated by the in-process operator/authority machinery, and no credential supply is required. No command expects or accepts authentication material today (none exists to accept).
2. **`lattice-exchange`** — same in-process posture; its distinctive assumption is operation over the exchange seams (TS-1..4, P5-D design), which P5-R (F18-3) will later place behind Layer-A admission with a real authentication boundary (F18-D3 §1, §5).
3. **`lrv`** — same in-process SDK posture **plus provider egress**: the generation path opens an outbound `http.Client` to an Ollama-compatible endpoint selected by environment (`WS_D_LLM_*`, `LATTICE_PROVIDER`, `LATTICE_LOCATION` — see §3.3). This egress is unauthenticated LLM-provider traffic, not Lattice authentication, and is a network-isolation exposure (Risk R-1, CLI-SEC-D2).

**Instrument §5 compatibility requirements (authentication required? principal? authority? anonymous access? credential supply? failure reporting? offline? test identity? test change? compatibility without bypass?) are PROSPECTIVE for WS-S and are answered per command in CLI-SEC-D5.** Today the honest answers are uniform: authentication required — no (no network auth exists); principal — declared/in-process; authority — operator/authority machinery; offline — yes except `lrv` provider egress; credential supply — none. These are recorded as current facts, not as WS-S design commitments.

---

## §3 Test estate inventory

### 3.1 Scale and distribution — captured

| Directory | Test files | Test functions |
|---|---|---|
| `internal/` | 151 | 1,530 |
| `tests/` | 18 | 81 |
| `cmd/` | 9 | 109 |
| `sdk/` | 9 | 53 |
| **Total** | **187 files** | **~1,773 functions** |

### 3.2 Network-adjacent surfaces — captured

Subprocess-spawning tests exist **ONLY** in:

- `sdk/sdk_test.go`
- `internal/platform/platform_test.go`

These are the **only network-adjacent test surfaces** in the estate: they are the only tests that can observe a real process/service boundary rather than exercising in-process code. All other ~1,760+ test functions exercise in-process code through the SDK facade. This makes these two files the first surfaces that would need test-principal provisioning under WS-S (Risk R-2, CLI-SEC-D2).

### 3.3 Environment variables in tests — captured

| Variable(s) | Captured behaviour |
|---|---|
| `WS_D_LLM_*` | LLM provider configuration for tests, **with a DEFAULT that falls back to a hardcoded LAN IP `http://192.168.68.86:11434`**. This is a silent-fallback egress default — a network-isolation risk (Risk R-1, CLI-SEC-D2) and an anti-pattern against instrument §4 ("No silent fallback…"). |
| `LATTICE_TEST_LLM_NUM_CTX` | LLM context-size test parameter |
| `LATTICE_TEST_LLM_PREDICT` | LLM predict test parameter |
| `LATTICE_PROVIDER` | Provider selection in tests |
| `LATTICE_LOCATION` | Provider location selection in tests |

No credentials, tokens, or test identities are carried by any of these variables (captured: no credentials or test identities exist anywhere in the estate).

### 3.4 Test data storage state

**No dedicated test-data storage, fixture store, or test-identity store was captured in the inspection findings.** The presence of `LATTICE_PROVIDER`/`LATTICE_LOCATION` environment variables in tests is *consistent with* tests selecting an ephemeral or designated provider/location at runtime, but this is an **inference, not a captured finding**, and no storage layout, retention, or isolation property is established by it.

**TEST DATA STORAGE DETAIL: TO BE VERIFIED AT IMPLEMENTATION** (destination: CLI-SEC-D4 architecture; instrument §2 "Test data storage and isolation").

### 3.5 Test-runner and CI configuration status

**No test-runner configuration detail and no CI configuration was captured in the inspection findings.** The captured findings establish the test estate's size, distribution, and network-adjacency only. Nothing in this document asserts how tests are invoked (e.g. `go test` orchestration, caching, parallelism settings) or how CI executes them.

**CI CONFIGURATION DETAIL: TO BE VERIFIED AT IMPLEMENTATION** (destination: CLI-SEC-D4 / gate CLI-SEC-AC-08). Fail-closed rules (instrument §4: no long-lived privileged credentials, TS-12, TS-14) apply to CI regardless of what the verification finds.

---

## §4 Existing negative-path security tests

**What exists (machinery and preservation pins, captured):**

- The **auth/secret governance substrate** in `internal/platform/authsecrets.go`, carrying preservation pins **PS-3 AUTH-1..9** and **PS-4 SEC-1..9**, the closed role set (RoleNone/RoleDeploy/RoleConfig/RoleOps) and closed action set A-1..A-14, and pins **PB-2** (secrets never create trust) and **PB-3** (authentication is not identity).
- **Operator permission and authority paths** (`internal/operator/permission.go`, `internal/operator/authority.go`) implementing governance-evaluated authority — the pattern whose refusal behaviour instrument TS-05 will later exercise.
- **Layer-A admission gate** (`internal/authoritytrust/gate.go`, ADR-0157) — the admission boundary that future authentication failure must not bypass (SEC-14, F18-D3 §5).
- **Frozen-kernel configuration screening** (`internal/platform/config.go`) refusing bypass-shaped configuration keys — a standing structural negative-path: a test-mode bypass cannot be introduced via configuration.
- The estate contains 151 internal-package test files (1,530 functions) which exercise the internal machinery, including the platform package's subprocess test surface.

**What does not exist (grounded):**

- **No network-authentication negative-path suite.** None can exist pre-WS-S: there is no network service, no credential verifier, no identity store, no authority store, no session model, and no credential material anywhere (F18-D3 §1 gap list). Tests TS-04 (missing authentication fails closed), TS-05 (insufficient permissions → governance refusal over the network path), TS-06 (anonymous execution only for authorised public operations) and TS-15 (real CLI-to-service integration enforces authentication) have **no executable subject today** and are specified as future tests by instrument §7.
- **No test identities, fixtures, or credentials exist** (captured) — hence no negative tests about their misuse can exist either.

**Boundary of this section:** the captured findings establish that the machinery above exists and is pinned; they do not include a function-level audit of which negative-path assertions exist inside the 1,530 internal test functions. That audit is **PENDING (DEST: CLI-SEC-D5 / gate CLI-SEC-AC-09)** and is not guessed here.

---

## §5 Test classification framework

Instrument §2 mandates six categories and the rule: *"Do not classify a test as safely anonymous merely because it currently runs without authentication."*

### 5.1 Categories (verbatim from instrument §2)

1. Requires authenticated execution
2. Requires explicit anonymous/public access
3. Requires isolated in-process execution
4. Requires a test service principal
5. Requires a separate security-negative test
6. Unaffected

### 5.2 Application to the estate — category level, per command family

The classification below is **PROSPECTIVE**: it records what each surface **will require once WS-S lands**, at the level the captured evidence supports. **No command currently requires authentication, because no network authentication exists** — a fact, not a classification. Per-command and per-subcommand classification is finalised in CLI-SEC-D5 against the full 38-case enumeration.

| Command family / surface | Current de facto execution | Prospective WS-S classification (design-level) | Basis |
|---|---|---|---|
| `lattice` dispatcher — pure knowledge/algorithmic subcommands (discovery, query, engram, lens, synaptic families as captured) | In-process via SDK facade; offline | **Requires isolated in-process execution** for pure knowledge/algorithmic tests (Option C line 1); any subcommand promoted to a network service boundary under F18-3 becomes **Requires authenticated execution** or **Requires a test service principal** | Instrument §3 Option C; F18-D3 two-mode execution (D-2) |
| `lattice` dispatcher — registry family | In-process | As above; registry family contracts (9 families, `contracts/families/`) are accepted surfaces whose behaviour must be preserved (TS-16) | F18-D3 §1 |
| `lattice-exchange` | In-process over exchange seams | **Requires authenticated execution** prospectively — P5-R places exchange behind Layer-A admission with real enforcement (SEC-14, F18-3); tests become **Requires a test service principal** (TS-15) | F18-D3 §1, §5 |
| `lrv` (and generation path) | In-process + unauthenticated LLM-provider egress | **Requires isolated in-process execution** for algorithmic parts; provider-egress tests must run in an isolated non-network or stubbed-provider environment (Option B rule: no production service endpoints reachable); LLM-provider access is provider trust, never Lattice authority (F18-D3 §5 Provider Trust) | Captured egress facts; F18-D3 §5 |
| 11 standalone commands (absencecheck, behaviourgen, certify, conformance, fidelitycheck, lifecycle, reeval, registergen, restartcheck, semantic-matrix, understanding) | In-process; offline | **Requires isolated in-process execution** prospectively unless individually promoted to a service boundary by the F18-3 CLI design — per-command determination **PENDING (DEST: F18-3)**, finalised in CLI-SEC-D5 | Instrument §5; no evidence of per-command service posture yet |
| `sdk/sdk_test.go`, `internal/platform/platform_test.go` (subprocess tests) | Spawn subprocesses; only observers of a real process/service boundary | **Requires a test service principal** once a service boundary exists (TS-01..TS-03, TS-15); until then **Requires isolated in-process execution** with the subprocess boundary treated as the service seam | Captured subprocess finding; instrument §3 Option A/C |
| Estate-wide | No credentials/bypass flags exist | **Requires a separate security-negative test** for all future WS-S refusal behaviour (TS-04..TS-07, TS-14) — none executable today | Instrument §4, §7 |
| Estate-wide | No network auth | **Unaffected** today in the narrow sense that no test depends on an authentication contract — but per instrument §2 this is NOT evidence any test is *safely anonymous*; the honest statement is that no test can be classified anonymous vs authenticated until the WS-S access contract (which operations are public) exists | Instrument §2 rule |

### 5.3 Honest caveat

No command currently requires authentication because no network authentication exists; every classification above is prospective and category-level. The genuine open design question — which operations, if any, are explicitly anonymous/public under WS-S (instrument category 2) — is a WS-S access-contract decision not yet taken, and **PENDING (DEST: F18-1/F18-3)**; it gates the final classification in CLI-SEC-D5. No test is classified "safely anonymous" anywhere in this document.

---

## §6 Inventory conclusion and explicit non-effects

**Conclusion.** The estate is 14 CLI entry points (verified) over a pure-data SDK facade with no server code, and 187 test files / ~1,773 test functions of which only two files (`sdk/sdk_test.go`, `internal/platform/platform_test.go`) are network-adjacent via subprocess spawning. The identity/authority machinery (declared identity, operator permission/authority, Layer-A admission, frozen-kernel screening, PS-3/PS-4 pins) is real, in-process, and fail-closed structurally — no credentials, test identities, or bypass flags exist anywhere. The estate is therefore **structurally fail-closed today**: there is nothing to bypass, and equally, there is no authentication contract to preserve at the network layer. The principal inventories for CLI-SEC-D2's risk matrix are: the `WS_D_LLM_*` hardcoded LAN-IP egress default, the two subprocess surfaces, the 38-case dispatcher choke point, the flags→env→`.lattice/config.yaml` configuration precedence, the absent CI configuration detail, and the ~1,530 internal tests that must not be mass-retrofitted with principals. The classification of §5 is prospective by construction and finalises in CLI-SEC-D5.

**Explicit non-effect statement (per instrument §10).** This document is a design/assessment record only. It does **not**: implement authentication; change existing CLI commands; rewrite tests; create persistent service accounts; introduce production credential storage; open ECOS-G; release F18-1 through F18-5; modify security policy; alter Lattice knowledge storage; change protected surfaces; or lift standing pauses. No product, CLI or test-framework change was made or is authorised by this inventory.

---

**Boundaries preserved:** no product/CLI/test change made or authorised; F18-1..F18-5 RESERVED; P5-R blocked pending MSS acceptance; thirteen pauses binding; no test-mode authority bypass — fail closed.

*End of CLI-SEC-D1.*
