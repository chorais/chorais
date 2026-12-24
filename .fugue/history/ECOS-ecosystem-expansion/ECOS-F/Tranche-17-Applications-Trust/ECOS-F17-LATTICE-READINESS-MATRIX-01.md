# ECOS-F17-LATTICE-READINESS-MATRIX-01

**Instrument:** AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 (Instrument C)
**Deliverable:** EF-D5 — Lattice feature/service/security readiness matrix (Addendum B binding artefact)
**Authority:** figurativelycthulhu · **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** EVIDENCE-ONLY · MEASURED AGAINST LIVE LATTICE (HEAD `d50c2f8` == tag `ecos-f17-wsg-accepted-preservation-baseline`, tracked tree clean)
**Measured:** 2026-12-24 · **No invented percentages** · **GOVERNANCE-GATED is not READY and not a failure**

## Executive Ratings

| Dimension | Rating | Passing criteria | Missing criteria | Destination |
|---|---|---|---|---|
| **Feature** | **READY** | LR-F01..LR-F08 (8/8 PASS) | — | n/a — no incomplete accepted feature |
| **Service** | **GOVERNANCE-GATED** | LR-S01, S03, S04, S08 (4/8 PASS) | LR-S02, S05, S06, S07 | P5-R gate / ECOS-F:18 service realisation |
| **Security** | **GOVERNANCE-GATED** | LR-SEC04, SEC05, SEC06, SEC08 (4/8 PASS; SEC07 N/A) | LR-SEC01, SEC02, SEC03 | WS-S, ECOS-F:18 |
| **Client integration** | **PARTIAL** | LR-C01, C03..C08 (7/8 PASS) | LR-C02 | ECOS-G candidate (successor dependency) |

## 1. Feature Readiness — READY (LR-F01..F08, 8/8 PASS)

| ID | Criterion | Implementation path | Test/evidence | Actual result | Governing contract | Gap |
|---|---|---|---|---|---|---|
| LR-F01 | Accepted capability inventory complete | WSG-C1 Capability Acceptance Register (`Tranche-17-Applications-Trust/WSG-CL01-ALL_DELIVERABLES.md`) | Register maps every accepted capability to disposition evidence | 100% of commissioned capabilities dispositioned (see EF-D2 matrix) | WSG-C1 + ratified F:17 baseline | None |
| LR-F02 | Discovery and retrieval work | RegistryHub Phase-1, Registry Resolve, Pathfinder | Accepted golden + negative tests within the regression battery | Battery passes (53 pkgs, 0 FAIL) | Pathfinder/Resolve dispositions | None |
| LR-F03 | Synaptic and synthesis capabilities work | `internal/` synaptic + synthesis subsystems; `sdk/synaptic/` | Accepted golden and negative tests | Battery passes | Synthesis realisation + Synaptic Implementation-05 dispositions | None |
| LR-F04 | Understanding and Engram lifecycle | `internal/` understanding subsystems; `sdk/understand/` | Accepted lifecycle tests | Battery passes | Understanding Tension disposition (UT-01) | None |
| LR-F05 | Knowledge provenance retained | `internal/journal/` (journal.go, builder.go) | Provenance tests in battery | Source identity and attribution verified | Iceberg + Tension lineage contracts | None |
| LR-F06 | Deterministic stable outputs | certify, fidelitycheck, conformance (`cmd/`) | Determinism verification commands | Repeat runs produce identical stable fields | Accepted determinism doctrine | None |
| LR-F07 | No unexplained feature regression | Full regression battery | `go test ./internal/... ./sdk/... ./cmd/lattice/...` | 53 pkgs ok, 0 FAIL; no unexplained failure | WS-G gate WSG-G2/G4 | None (MVP C-1/C-2/C-3 attributions are MVP-scope, not WS-G) |
| LR-F08 | Feature limitations classified | Registers of record | WSG-C1, DECOR.md, FUTURE-DOC register | Every incomplete item has owner/destination | FUTURE-DOC routing act | None |

## 2. Service Readiness — GOVERNANCE-GATED (LR-S01/S03/S04/S08 PASS)

| ID | Criterion | Implementation path | Test/evidence | Actual result | Governing contract | Gap |
|---|---|---|---|---|---|---|
| LR-S01 | Service boundary established | `sdk/sdk.go` + `sdk/` subpackages (exchange, executors, knowledge, pathfinder, registry, synaptic, understand, write) | SDK contract of record | Accepted SDK/API boundary identified; **no Version constant exists in sdk.go** (verified — none invented) | P5-D Service Contract disposition (DESIGN COMPLETE) | None at SDK level |
| LR-S02 | Service availability demonstrated | — | — | **NOT demonstrated.** No network service exposure exists (`ListenAndServe`/net server absent from cmd/ and sdk/; matches only LLM-provider endpoints) | P5-R remains AG-4-gated; OSSD-RA gates network exposure | **Deliberate governance deferral** — not an implementation failure |
| LR-S03 | Request/response compatibility | `sdk/` + accepted golden tests | Golden and malformed-request tests | Pass | P5-D contract | None at SDK level |
| LR-S04 | Typed error handling | WS-7 typed-error doctrine in sdk surfaces | Missing/invalid/unsupported request tests | Documented typed errors produced | WS-7 contract | None at SDK level |
| LR-S05 | Version compatibility | — | — | **No supported client/server version pairing verified** (no pairing exists to verify; no invented version numbers) | P5-R/F:18 | Gated with network exposure |
| LR-S06 | Lifecycle and recovery | `cmd/lifecycle`, `cmd/restartcheck`, `cmd/absencecheck` | In-process lifecycle tests | Partial: lifecycle/restart behaviour tested in-process; **no network-lifecycle testing possible without S02** | Accepted lifecycle doctrine | Gated with network exposure |
| LR-S07 | Deployment/configuration | — | — | **Partial:** reproducible Go build verified (`go build ./...` exit 0); no deployment configuration exists by design | P5-R/F:18 | Gated |
| LR-S08 | No unexplained service regression | Full battery | Regression population reconciled | Pass (0 FAIL; skip enumeration not materialised — see EF-CK-33 honesty note) | WS-G gates | None |

**Service classification rationale:** network service exposure is deliberately deferred by accepted design (P5-R gated; OSSD-RA gate matrix). Per Addendum B §B3, this is classified **GOVERNANCE-GATED**, not READY, and not a failure.

## 3. Security Readiness — GOVERNANCE-GATED (LR-SEC04/05/06/08 PASS, SEC07 N/A)

| ID | Criterion | Implementation path | Test/evidence | Actual result | Governing contract | Gap |
|---|---|---|---|---|---|---|
| LR-SEC01 | Identity contract established | — | — | **Not present.** No client/service identity model exists | WS-S remit (scoping declaration §2) | WS-S, ECOS-F:18 |
| LR-SEC02 | Authentication enforced | — | — | **Not implemented** (no authn surface exists) | WS-S, ECOS-F:18 | WS-S, ECOS-F:18 |
| LR-SEC03 | Authorisation enforced | — | — | **Not implemented** (no authz/RBAC surface exists) | WS-S, ECOS-F:18 | WS-S, ECOS-F:18 |
| LR-SEC04 | Admission policy enforced | `internal/repository/layer.go` (+ certify.go, chains.go) — Layer-A admission gate | Admission refusal tests in battery | Governance refusal cannot be bypassed; certified refusal behaviour of record | Layer-A admission doctrine; AD-DP-2 (Admission Gate REALISED ≠ Federated Trust) | None at current scope |
| LR-SEC05 | Provenance integrity | `internal/journal/` (source and actor attribution) | Provenance tests | Source and actor attribution preserved | Iceberg/Tension lineage contracts | Actor-attribution extension at service exposure → WS-S |
| LR-SEC06 | Error disclosure controlled | WS-7 typed errors in sdk surfaces | Error tests | No sensitive-information leak through typed errors | WS-7 contract | Network-exposure disclosure policy → F:18 |
| LR-SEC07 | Security boundary tested (cross-client/tenant) | — | — | **N/A** — no multi-tenant or network service exists; test cannot exist without the boundary | P5-R/F:18 | Gated with S02 |
| LR-SEC08 | Security obligations routed | EF-D4 register | ISR-1..5, CF-PFR-1, DP-6, DP-10 recorded | Every security gap assigned to WS-S/ECOS-F:18 with consumer and consumption condition | FUTURE-DOC routing act; CLOSURE-ASSESSMENT-DISPOSITION-01 §6 | None |

**Security classification rationale:** SEC01–03 absences are WS-S realisation content deliberately routed to ECOS-F:18 (verified boundary in EF-D4). The realised foundations (admission gate, provenance journal, typed-error disclosure) are accepted and tested. Per Addendum B §B1, **GOVERNANCE-GATED** — not an implementation failure, not READY.

## 4. Client Integration Readiness — PARTIAL (LR-C01/C03..C08 PASS)

| ID | Criterion | Implementation path | Test/evidence | Actual result | Governing contract | Gap |
|---|---|---|---|---|---|---|
| LR-C01 | Supported client contract identified | `sdk/sdk.go` + subpackages | SDK contract of record | Consumer contract identified at SDK level | P5-D (DESIGN COMPLETE) | None at SDK level |
| LR-C02 | Real client integration demonstrated | — | — | **Missing.** No Chorais-to-Lattice client exists; no real external client invocation demonstrated | ECOS-F boundary design | **Successor dependency — ECOS-G candidate** (see ownership distinction below) |
| LR-C03 | Knowledge retrieval works (authorised + provenance) | `sdk/knowledge/`, `sdk/registry/` | Accepted retrieval tests | Authorised knowledge returned with journal provenance | Accepted knowledge contracts | None at SDK level |
| LR-C04 | Denied/missing knowledge handled | admission gate + sdk negative tests | Canonical negative-path tests | Refusal/absence behaviour verified | Layer-A admission + absencecheck doctrine | None at SDK level |
| LR-C05 | Client/server errors preserved (typed, with identity/attribution) | WS-7 typed errors | Typed-failure tests | Typed failures retain identity and attribution | WS-7 contract | None at SDK level |
| LR-C06 | No fabricated knowledge fallback | `cmd/absencecheck`, dark tests | Dark test evidence | Refusal or explicit absence confirmed; no fabrication path | Accepted refusal doctrine | None |
| LR-C07 | Replay and determinism respected | Iceberg replay/reconstruction; certify/fidelitycheck | Accepted replay + determinism contracts | Applicable accepted contracts verified | Iceberg disposition | None |
| LR-C08 | Integration gaps routed | EF-D6 | LR-C02 destination recorded | Every gap has destination and owner status | Instrument C §C5 | None |

**Ownership distinction (Addendum B §B5, binding):** the absence of a Chorais-to-Lattice client (LR-C02) is classified a **successor dependency — ECOS-G candidate** — because the accepted ECOS-F boundary provides the foundation and ECOS-G owns consumer integration. This does **not** prevent ECOS-F:17 closure. It does **not** make client integration READY: LR-C02 is not demonstrated, so the dimension is **PARTIAL**, not READY.

## 5. Measurement Honesty Notes

- Skip count: the regression run (53 pkgs ok, 0 FAIL, 1,290 test functions) was executed without `-v`; the skip count was **not captured**. Recorded as an honest evidence limitation in EF-CK-33; no skip total is invented.
- No version numbers: no Version constant exists in `sdk.go`; none is asserted anywhere in this matrix.
- All ratings are per-dimension with evidence; no combined readiness percentage is asserted anywhere.
- GOVERNANCE-GATED ≠ failure: Service and Security gating reflects deliberate, ratified governance boundaries (P5-R gate; WS-S routing), recorded with consumption conditions.
