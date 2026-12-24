# F18-1-D1 — Entry Baseline and Implementation Impact Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Parent:** AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-01
**Stage:** F18-1.0 (entry baseline, implementation impact and contract verification)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Entry baseline verification

| Lane | Entry state | Verification |
|---|---|---|
| lattice (implementation) | `d50c2f8` = tag `ecos-f17-wsg-accepted-preservation-baseline` | Tag resolved at entry and re-verified at return: `d50c2f8dbe7d3ee4223169419e139dd0e8be8c75 (tag: ecos-f17-wsg-accepted-preservation-baseline, origin/main, origin/HEAD)` — historical pin intact, never moved |
| chorais (governance) | `4084740d` — F18-1 FINAL REVIEW AND IMPLEMENTATION RELEASE recorded; both F18-1 instruments ISSUED / OPERATIVE; REL-01..REL-10 10/10 PASS | Release receipt at `Tranche-18-Trust-Service-Registry/AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-RECEIPT-01.md` |

REL-01..REL-10 were verified 10/10 PASS at the release recording (`4084740d`) and re-checked at F18-1.0: ECOS-F:18 OPEN / ACTIVE; F18-0 ACCEPTED GREEN (`0fcfc303`, accepted `0e6a54d3`); draft instruments byte-unchanged at `c02675bb`; MSS-01..10 accepted; CLI-SEC Option C ratified; WS-B-3 binding; protected surfaces and thirteen pauses unchanged; scratch inventoried; no conflicting later act.

## 2. Pre-implementation identity estate (F18-1.0 inventory)

Before F18-1 the `internal/identity` package contained exactly two files, both unchanged by F18-1:

| File | Content |
|---|---|
| `internal/identity/declared.go` | `Declare(class, id)` — DP-ID-A declared-identity contract (identity is declared, never minted; `Ref()`; retired placeholder spelling refused) |
| `internal/identity/ulid.go` | `IsULID` canonical-form validation |

Surfaces verified **untouched** by F18-1 (absent from the full change set): `internal/operator` (governance evaluation, `Session.EvaluateAuthority`), authority-trust surfaces, `internal/store` (`ET1`/`ET2` typed-error convention — consumed, not modified), `internal/iceberg`, all knowledge/Engram storage, `docs/adr/`, `tests/results/**`.

## 3. Implementation impact ledger — complete change set

Full change surface `d50c2f8..f3edf0e` (16 paths, 1971 insertions / 36 deletions), mapped to stages:

| Path | Change | Stage | Purpose |
|---|---|---|---|
| `internal/identity/principal.go` | Added (108) | F18-1-A | Principal kinds (user/service), lifecycle statuses, validation, closed identity class set |
| `internal/identity/identitystore.go` | Added (269) | F18-1-A | File-backed IdentityStore of record, storage separation enforcement, restrictive permissions, append-only audit stream |
| `internal/identity/password.go` | Added (181) | F18-1-B | Argon2id PHC hashing, versioned work factors, verify + needsRehash legacy migration |
| `internal/identity/credential.go` | Added (350) | F18-1-C | API-key/PAT lifecycle: secure generation, verifier-only storage, mandatory expiry, scopes, governed rotation, terminal revocation, use attribution |
| `internal/identity/authentication.go` | Added (~90) | F18-1-E | Uniform fail-closed `Authenticate`, authority-free `AuthContext`, `EffectiveScopes` intersection |
| `internal/identity/wsfoundation_test.go` | Added (658) | F18-1.1–1.3 | In-package test population (34 tests) |
| `internal/identity/governance_test.go` | Added | F18-1.4 | External `identity_test` package (3 tests) linking `operator.EvaluateAuthority` without an import cycle |
| `cmd/lrv/provider_llm.go` | Modified | R-1 correction | `llmEndpointDefault` constant (`http://192.168.68.86:11434`) deleted; `resolveLLMTransport` fails closed naming `WS_D_LLM_ENDPOINT` when no endpoint is declared |
| `cmd/lrv/transport_config_test.go` | Modified | R-1 | Historical-default posture test replaced by `TestTransportConfigEmptyEnvironmentFailsClosed` (REG-03) |
| `cmd/lrv/main_test.go` | Modified | R-1 | `TestLLMCaptureDirWriteOnceRefused` declares explicit loopback endpoint (previously relied on the deleted default) |
| `internal/generation/llm_phase{1,2,3}_test.go` | Modified | R-1 | Three gated live tests `t.Fatal` on missing `WS_D_LLM_ENDPOINT` instead of falling back to the LAN-IP default |
| `docs/developer-build-guide.md` | Modified | R-1 | Endpoint row records the new required-endpoint posture |
| `go.mod`, `go.sum` | Modified | F18-1-B | `golang.org/x/crypto v0.52.0` (+ `x/sys`) — resolved from module cache, `GOPROXY=off`; required by Argon2id |

## 4. Contract verification (F18-1.0)

- **WS-B-3** ("Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.") — preserved by construction: `AuthContext` carries identity and credential attribution only, no authority field; authority evaluation remains solely `operator.Session.EvaluateAuthority`. Verified by governance-negative tests (see D5).
- **MSS-01..10** — accepted design baseline untouched; F18-1 implements only the identity/credential slice; no service exposure.
- **CLI-SEC Option C** — L1 isolated in-process tests used throughout (per-test `t.TempDir` stores); no profiles, no CLI credential wiring (CLI/CI successor scope).
- **Storage-separation rule** — `EnforceStorageSeparation(identityRoot, knowledgeRoot)` refuses coincident or nested roots; credential classes refused in knowledge surfaces and governance records refused in the identity store (ID-04 both halves).

## 5. Boundary compliance

No F18-2 delegation implementation (delegated `ModeOnBehalfOfUser` refused everywhere); no F18-3 network service; no F18-4 registry/mesh; no `~/.lattice` profiles or `--profile`; no ECOS-G work; no new Chord grammar; no new Engram semantics; no protected-surface modification; no standing pause lifted.
