# CLI-SEC-D5 — CLI Compatibility and Test-Migration Plan

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

**Companion deliverables:** CLI-SEC-D1 (inventory), CLI-SEC-D2 (exposure-risk matrix), CLI-SEC-D3 (Option A/B/C comparison), CLI-SEC-D4 (recommended architecture), CLI-SEC-D6 (TS-01..TS-16 acceptance-test specification), CLI-SEC-D7 (preservation and decision register).
**Gates addressed:** CLI-SEC-AC-10 (protected CLI, governance and test contracts preserved), CLI-SEC-AC-11 (bounded implementation and migration proposal).

---

## §1. Grounding rule — PROSPECTIVE design determinations

All classifications in this document are **PROSPECTIVE design determinations**, not descriptions of current behaviour.

- **Today no Lattice command performs network authentication.** No server code exists; the SDK is a pure-data facade (`Open(ProviderSpec{Name, Location})`); the only outbound network dependency is the `http.Client` to Ollama used by lrv/generation, which carries **no authentication today** (hardcoded `WS_D_LLM_*` LAN-IP default `http://192.168.68.86:11434`). No credentials, tokens, test identities or bypass flags exist anywhere in the tree — the fail-closed posture is already structural (frozen-kernel config screening in `internal/platform/config.go` refuses bypass-shaped keys).
- The per-command posture specified in §3 defines what **WS-S SHALL require** once each surface exists and is authenticated, per the WS-S design (F18-D3): D-1 Argon2id credential verification, D-2 two-mode execution (Mode A execute-as-service / Mode B execute-on-behalf-of-user), Layer-A admission preserved (ADR-0157), authority intersection computed at decision time, typed governance refusals, default-deny.
- **Finalisation discipline:** every PENDING item names its destination phase. No prospective posture below is self-executing; each takes effect only under the separate Authority release of that phase (no automatic progression, R-18-8). The **agreed companion conclusions** of CLI-SEC-D3/D4 — **Option C hybrid test architecture recommended**, **fail-closed provisioning**, **no test-mode bypass** — are treated as settled inputs to this document.

## §2. Classification framework

### §2.1 Test/execution classes (instrument §2, as applied per command)

| Class | Meaning | Credential supply mechanics |
|---|---|---|
| **AUTHENTICATED** | Command requires an authenticated principal under WS-S (D-2 Mode A or Mode B). | Credentials supplied per the Security Addendum: PAT/API-key (verifier-only storage, scoped, expiring) or service-account credentials; short-lived/workload identity preferred over long-lived static secrets. **No test-service-principal credential is hardcoded, committed, or static.** |
| **ANONYMOUS-PUBLIC** | Explicitly authorised public operation; anonymous execution permitted *only* where the accepted contract explicitly allows it — never merely because a command runs today without authentication. | None. The accepted supported-operation registry (F18-3, P5-R) is the sole record of what is anonymous-authorised. |
| **IN-PROCESS** | Isolated in-process test execution for pure knowledge/algorithmic functionality; no network, no authentication surface touched. | None. Identity is not supplied at the CLI surface; internal Layer-A/authority evaluation continues exactly as today. |
| **TEST-PRINCIPAL** | Requires an ephemeral governed test principal (Option A mechanics embedded in Option C). | Ephemeral, minimum-permission, test-scoped credentials provisioned deterministically at test setup; expiry and revocation on teardown; **fail-closed provisioning** — if identity provisioning fails, the test fails (never falls back to anonymous privileged execution, TS-14). |
| **SECURITY-NEGATIVE** | Separate test whose purpose is to verify refusal/fail-closed behaviour (typed governance refusals, no silent fallback). | Depends on the negative being exercised (missing credential, expired/revoked credential, insufficient scope). |
| **UNAFFECTED** | Command surface and its existing tests are unchanged by WS-S at the CLI boundary. | None. |

### §2.2 Credential-supply mechanics consistent with the WS-S design

- **D-2 two-mode execution (F18-D3 §4):** commands operating as a service principal use Mode A (service account's own permissions); commands acting on behalf of a user use Mode B (validated delegation ∩ user authority ∩ token scope ∩ resource policy). Possession of a key never authorises impersonation; the service never silently substitutes its own broader permissions.
- **Credential types:** PAT/API-key per F18-D3 §3.2 (scoped, mandatory expiry, bounded-overlap rotation, immediate-or-bounded revocation, reveal-once generation); service-account credentials per §3.3 (stable principal identity, accountable owner, bounded capabilities); password verification is Argon2id server-side (§3.1) and is never a CLI-supplied credential surface for these commands.
- **Config precedence preserved:** flags → env → `.lattice/config.yaml`, with credential *values* never entering `.lattice/config.yaml` (frozen-kernel screening refuses secret/identity/bypass-shaped keys; WS-S identity configuration must be designed to pass this screening).
- **Test supply:** ephemeral test principals obtain credentials through the same provisioning boundary as production service accounts, with minimum permissions, scoped authority, test-specific storage, deterministic setup/teardown, credential expiry and revocation, and no access to production data. A reusable test *identity definition* is acceptable; a reusable static *secret* is not (instrument §3 Option A).
- **Failure reporting:** authentication failure fails closed and cannot bypass Layer-A admission (SEC-14); authorisation refusal is a typed governance refusal, never an error masquerading as empty success (MSS-08).

## §3. Per-command compatibility specification

Inventory basis (CLI-SEC-D1): **14 `cmd/` entry points**, confirmed by directory listing: `lattice` (38-case dispatcher covering the discovery/query/registry/synaptic/lens/engram subcommand families), `lattice-exchange`, `lrv`, `absencecheck`, `behaviourgen`, `certify`, `conformance`, `fidelitycheck`, `lifecycle`, `reeval`, `registergen`, `restartcheck`, `semantic-matrix`, `understanding`. Test estate (CLI-SEC-D1): ~1,773 test functions / 187 files — internal/ 1,530, tests/ 81, cmd/ 109, sdk/ 53; subprocess tests only in `sdk/sdk_test.go` and `internal/platform/platform_test.go`.

Legend for §3.1–§3.2: fields follow instrument §5 exactly — **Auth** (authentication required under WS-S), **Principal** (which principal acts), **Authority** (which authority is evaluated), **Anon** (anonymous access permitted), **Creds** (how credentials are supplied), **Fail** (how failures are reported), **Offline** (can run offline), **TestID** (how test execution supplies identity), **TestChange** (how existing tests must change), **Compat** (compatibility preserved without bypassing security).

### §3.1 `lattice` — 38-case dispatcher

**Grounded default (justified):** the discovery/query/registry/synaptic/lens/engram subcommand families operate purely on local knowledge stores through the SDK (`Open(ProviderSpec{Name, Location})`), with no server code and no authenticated network surface today; authority evaluation is already internal (Layer-A admission, ADR-0157, preserved as authoritative per F18-D3 §1). Therefore at the CLI surface these families are **IN-PROCESS / UNAFFECTED**.

| Field | Determination |
|---|---|
| Auth | **No (at present surface)** — local knowledge-store operations through the SDK carry no network authentication. **PROSPECTIVE:** any subcommand variant re-exposed through the P5-R network service SHALL require authentication per the accepted MSS contract. |
| Principal | The operating principal of the local process (declared identity substrate, `internal/identity/declared.go`); no network principal acts today. |
| Authority | Internal governance evaluation: Layer-A admission (`internal/authoritytrust/gate.go`), operator participation/authority records (`internal/operator/permission.go`, `authority.go`), platform Roles (RoleNone/Deploy/Config/Ops) and actions A-1..A-14 (`internal/platform/authsecrets.go`). **Unchanged by WS-S at this surface.** |
| Anon | Not applicable at the CLI surface (no network request exists). Local operations are governed by internal authority evaluation exactly as today. |
| Creds | None required today. **PROSPECTIVE (network-service variants):** PAT/API-key or service-account credential per §2.2; PENDING (DEST: F18-3). |
| Fail | Existing typed CLI errors, unchanged. **PROSPECTIVE:** WS-S refusals surface as typed governance refusals, never silent success (MSS-08); PENDING (DEST: F18-3). |
| Offline | Yes — fully offline except any lrv/generation LLM call (see §3.2 note on `lrv`). |
| TestID | In-process; no identity supplied at CLI surface. **Unaffected.** |
| TestChange | None for the local surface. cmd/-family tests (~109) continue in-process. **PROSPECTIVE:** tests of any future network-service subcommand variant migrate to ephemeral test principals as that variant gains authentication; PENDING (DEST: F18-3). |
| Compat | **Preserved without bypassing security** — no bypass exists or is created; internal authority evaluation is untouched. |

### §3.2 Local offline analysis commands — `certify`, `conformance`, `fidelitycheck`, `semantic-matrix`, `understanding`, `behaviourgen`, `lrv`, `absencecheck`, `reeval`, `registergen`, `restartcheck`, `lifecycle`

**Grounded default (justified):** all twelve are local offline analysis/generation commands over the knowledge estate; no server code, no network authentication today. Their prospective classification **depends on whether they ever access the network service** — a design decision not yet taken, so recorded **PENDING (DEST: F18-3)**; in-process test identity is unaffected in the meantime.

Common spec (applies to each of the twelve):

| Field | Determination |
|---|---|
| Auth | **No today. PROSPECTIVE: PENDING (DEST: F18-3)** — if a command is granted access to the P5-R network service, it SHALL require authentication per the MSS contract; if it remains purely local, it remains UNAFFECTED. |
| Principal | Local process principal (declared identity). PROSPECTIVE: if network-enabled, D-2 Mode A or Mode B per the command's documented purpose; PENDING (DEST: F18-3). |
| Authority | Internal governance evaluation as in §3.1, unchanged. PROSPECTIVE network path: Layer-A admission + authority intersection at decision time; PENDING (DEST: F18-3). |
| Anon | No anonymous network execution exists or may be presumed. Any future anonymous-authorised public operation must be explicitly recorded in the accepted supported-operation registry; PENDING (DEST: F18-3). |
| Creds | None today. PROSPECTIVE: PAT/API-key or service-account credential per §2.2; PENDING (DEST: F18-3). |
| Fail | Existing typed CLI errors unchanged. PROSPECTIVE: typed governance refusals on any authenticated path; PENDING (DEST: F18-3). |
| Offline | Yes — all twelve run offline today. **Note (`lrv`):** lrv/generation has an existing outbound `http.Client` to Ollama (`WS_D_LLM_*` env, hardcoded LAN-IP default `http://192.168.68.86:11434`; test controls `LATTICE_TEST_LLM_NUM_CTX`/`LATTICE_TEST_LLM_PREDICT`, provider selection `LATTICE_PROVIDER`/`LATTICE_LOCATION`). This is a network *dependency*, not an authentication surface — no credentials exist there today. Its prospective WS-S posture (whether provider calls acquire authenticated identity) is **PENDING (DEST: F18-3)**. |
| TestID | In-process; unaffected. PROSPECTIVE: tests of any network-enabled variant supply ephemeral test principals; PENDING (DEST: F18-3). |
| TestChange | None now. PROSPECTIVE: only for variants that gain authentication; PENDING (DEST: F18-3). No mass credential retrofit (§5). |
| Compat | **Preserved without bypassing security** for the local surface. |

### §3.3 `lattice-exchange` — exchange plane

**Grounded default (justified):** the exchange plane is the most likely first authenticated CLI surface — F18-D3 §1 records accepted exchange trust export/import seams (TS-1..4, P5-D SCD) with RejectAllAuthenticator/DenyAllAuthorizer/empty AuditSink as the realisation migration path (seven P5-D forward gates), and the Trust Exchange layer (F18-D3 §5) extends TS-1..4 with trust assertions travelling with exchange payloads. The honest classification of its future authenticated posture is a design decision taken at P5-R realisation: **PENDING (DEST: F18-3)**, with **test-principal provisioning required at integration**.

| Field | Determination |
|---|---|
| Auth | **No network authentication exists today. PROSPECTIVE: PENDING (DEST: F18-3)** — expected to become the first AUTHENTICATED surface when the exchange plane is exposed through P5-R; final posture set by the accepted MSS contract. |
| Principal | Today: none (local exchange export/import). PROSPECTIVE: service principal (D-2 Mode A) and/or delegated user (Mode B) for exchange operations; PENDING (DEST: F18-3). |
| Authority | Today: internal governance evaluation. PROSPECTIVE: Layer-A admission + Trust Exchange trust assertions + authority intersection; revocation propagates through exchange (F18-D3 §5); PENDING (DEST: F18-3). |
| Anon | No. DenyAllAuthorizer remains the realised default until P5-R replaces it through the forward gates; anonymous exchange operations only if explicitly registry-authorised; PENDING (DEST: F18-3). |
| Creds | None today. PROSPECTIVE: PAT/API-key or service-account credential per §2.2; PENDING (DEST: F18-3). |
| Fail | Existing typed CLI errors. PROSPECTIVE: typed governance refusals; authentication failure fails closed and cannot bypass Layer-A (SEC-14); PENDING (DEST: F18-3). |
| Offline | Export/import of local exchange payloads runs offline today. PROSPECTIVE networked exchange: offline capability bounded by the accepted contract; PENDING (DEST: F18-3). |
| TestID | **Test-principal provisioning required at integration** — ephemeral minimum-permission test principals, fail-closed provisioning, no static secrets; PENDING (DEST: F18-3). |
| TestChange | None now. At F18-3: exchange tests exercising any authenticated surface migrate to test principals; security-negative tests added per CLI-SEC-D6; PENDING (DEST: F18-3). |
| Compat | To be preserved without bypassing security at realisation; verified by TS-15/TS-16; PENDING (DEST: F18-3). |

### §3.4 First migration candidates — the two subprocess test files

`sdk/sdk_test.go` and `internal/platform/platform_test.go` are the **only two subprocess-executing test files** in the estate (CLI-SEC-D1) and are therefore the **first migration candidates for test principals** (PENDING, DEST: F18-3, as their surfaces gain authentication). All other tests execute in-process and fall under the §5 NEVER-migrate rule. The sdk/ test population (~53 functions) exercises the pure-data facade (`Open(ProviderSpec{Name, Location})`); if and when the SDK gains an authenticated provider path, its subprocess tests supply identity via ephemeral test principals, not via env-var credentials committed in fixtures. The internal/platform population (~part of 1,530) exercises platform governance (`authsecrets.go`, `config.go` frozen-kernel screening) and is where TS-07-class (test-only configuration cannot activate in production) verification naturally attaches; its identity supply, if ever needed beyond in-process evaluation, follows the same test-principal mechanics.

## §4. Output and exit-code contract preservation

1. **Preservation default.** Existing output formats and exit-code contracts are preserved wherever WS-S does not require a behavioural change. The local-surface classifications in §3.1–§3.2 preserve them entirely.
2. **Intentional change discipline.** Where WS-S security requires an intentional behavioural change — e.g., an authentication-required typed error where silent unauthenticated execution previously occurred, or a typed governance refusal replacing an implicit allow — the change **must be explicitly documented** (in the phase commission and its acceptance contract) and **covered by a typed-error negative test** aligned with **TS-11** (CLI exit codes and typed errors remain correct) and **TS-16** (existing non-security CLI behaviour remains regression-compatible).
3. **No silent elevation.** The CLI must never silently elevate anonymous execution into a privileged operation (instrument §5). Any command that would require authentication refuses with a typed error rather than proceeding anonymously; there is no code path where an anonymous invocation acquires authority beyond its contract.
4. **No silent fallback.** No silent fallback from authenticated to anonymous execution is permitted (instrument §4; aligned with TS-04 missing-authentication-fails-closed and TS-14 failed-setup-cannot-fall-back). Provisioning failure fails the operation/test closed — it never degrades to anonymous privileged execution.
5. **Refusal shape.** Security failures are typed governance refusals (MSS-08), never errors masquerading as empty success, and never silent truncation of output.

## §5. Test-migration plan (phased; no automatic progression)

Aligned to F18-D8 phases F18-1 → F18-2 → F18-3 → F18-5. **Every phase requires a separate Authority release; there is no automatic progression between phases (R-18-8); no phase below is released by this document.**

| Phase | Released capability | Test population action |
|---|---|---|
| **F18-1** — Identity/credential foundations (Identity Store, Authority Store, Argon2id, PAT/API-key lifecycle, service accounts, secrets/audit boundaries) | Credential and principal *substrate* exists; **no CLI surface changes**. | **No CLI tests migrate.** The ~1,530 internal-package pure tests remain isolated in-process (§5.1). Foundation-level acceptance is SEC-01..SEC-06, SEC-16 — tested in-process against the new stores; test identities for these are ephemeral per §2.2. TS-01/TS-02/TS-03/TS-07 (CLI-SEC-D6) attach here. |
| **F18-2** — Delegation/Trust Fabric (two-mode execution, delegation chains, revocation cascades, Trust Exchange) | Execution model exists; still no network exposure. | **No CLI tests migrate.** Delegation/authority acceptance (SEC-07..SEC-10, SEC-13, SEC-15) is in-process. TS-08/TS-09/TS-10/TS-13 attach here. |
| **F18-3** — P5-R secure service exposure (MSS realisation, typed errors, supported-operation registry) | First authenticated surfaces exist (§3.3; any §3.1/§3.2 network-service variants as accepted). | **First CLI migrations, bounded:** (a) the two subprocess test files (`sdk/sdk_test.go`, `internal/platform/platform_test.go`) migrate to ephemeral test principals **only as their exercised surfaces gain authentication**; (b) cmd/-family tests and exchange tests migrate to test principals **only as their surfaces gain authentication**; (c) security-negative tests TS-04/TS-05/TS-06/TS-11/TS-14/TS-16 specified here are introduced. **No mass credential retrofit** of the ~1,773-function estate. |
| **F18-5** — Integrated acceptance and regression (F18-X flagship; full SEC/DR-AC/TS matrices) | Whole-system verification. | Remaining TS population (TS-12 CI posture, TS-15 real integration) executed at full scope; regression-compatibility verification across the CLI estate per TS-16; no further migration beyond what F18-3 established. |

### §5.1 Explicit non-migration rule

- **The ~1,530 internal-package pure tests migrate NEVER.** They exercise pure knowledge and algorithmic functionality through isolated in-process execution (Option C, first limb). They touch no network surface, require no principal at any CLI boundary, and remain unaffected by WS-S permanently unless a package is itself later given an authenticated surface — in which case that is a new, separately authorised migration, not this plan.
- **cmd/ (~109) and subprocess tests migrate to test principals only as their surfaces gain authentication** — never preemptively, never by blanket conversion.
- **No mass credential retrofit:** no fixture sweep injecting credentials into the estate; migration is per-surface, evidence-gated, and Authority-released.
- **No automatic progression:** each phase's migrations happen only under that phase's commission.

## §6. Non-effect statement

This document is a **design assessment only**. It: implements no test; rewrites no existing test; changes no CLI command, output or exit code; introduces no credential, identity, provisioning or bypass code; creates no persistent service account; modifies no security policy, protected surface, or standing pause; alters no Lattice knowledge storage; releases no F18-1..F18-5 phase; and opens no ECOS-G. The F:17 accepted baseline is preserved. All §3 postures are prospective design determinations finalising at their named destination phases.

---

## Boundaries preserved

- **No product, CLI or test-framework change made, authorised or performed** by this document; no test specified here is implemented now.
- **F18-1 through F18-5: RESERVED** — each requires its own Authority commission; no automatic progression.
- **P5-R blocked pending MSS acceptance** (minimum secure-service contract MSS-01..10).
- **Thirteen standing pauses binding** — none lifted.
- **Fail-closed doctrine preserved** — no test-mode bypass exists or may be introduced; production security is never weakened for test compatibility.
