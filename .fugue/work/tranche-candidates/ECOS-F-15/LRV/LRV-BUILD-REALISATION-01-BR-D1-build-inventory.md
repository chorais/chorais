# LRV-BUILD-REALISATION-01 BR-D1 — Build Inventory

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Survey basis:** repository sweep of `lattice/` performed 2026-12-09 during BUILD-REALISATION-01 execution.

## 1. Module of record

| Item | Value |
|---|---|
| Module path | `github.com/chorais/lattice` |
| Go version | 1.26.0 |
| Third-party dependencies | `github.com/jackc/pgx/v5` · `gopkg.in/yaml.v3` · `modernc.org/sqlite` |
| Build system before this act | **None** — no Makefile existed; binaries were built ad hoc (`go build ./cmd/...`) and several pre-built binaries were committed at the repository root (`lattice`, `lrv`, `restartcheck`) |

## 2. Command inventory (BR-1 scope)

The module exposes **13 commands** under `cmd/`:

| Command | Role (as realised) |
|---|---|
| `lattice` | primary application binary |
| `lrv` | **Lattice Realisation Validation harness** — the descriptor-driven execution, journal, replay and live-capture surface of record for the LRV programme |
| `absencecheck` | absence verification |
| `behaviourgen` | behaviour generation |
| `certify` | certification |
| `conformance` | conformance checking |
| `fidelitycheck` | quote-fidelity verification |
| `lifecycle` | lifecycle tooling |
| `reeval` | re-evaluation |
| `registergen` | registry generation |
| `restartcheck` | restart verification |
| `semantic-matrix` | semantic matrix tooling |
| `understanding` | understanding tooling |

**Disclosure:** the pre-act survey recorded 12 commands; the full `cmd/` listing confirms **13** (`semantic-matrix` was omitted from the earlier survey). The Makefile's command list and this inventory both record the corrected count of 13.

## 3. `cmd/lrv` composition (the harness of record)

| File | Role |
|---|---|
| `main.go` | flag surface, runConfig, descriptor-driven run, perspective multiplexing |
| `provider_llm.go` | live capture-and-pin transport (Ollama-compatible), transport configuration resolution, structured-output contract |
| `recovery.go` | bounded salted recovery loop, quote-fidelity gate (PR-1), explanation-shape finding (PR-8), disclosure rendering |
| `main_test.go` | harness acceptance coverage |
| `recovery_test.go` | POSTURE-REVIEW-01 PR-1..PR-8 execution tests |
| `transport_config_test.go` | **new (BR-2)** — configuration-surface execution tests |

## 4. Build entry point (BR-3 outcome)

`Makefile` now exists at the repository root as the canonical build entry point; see BR-D3. Before this act a third party had no declared build, test, verify or run path.

## 5. Runtime boundary of record

Realised capability set covered by this inventory sits within the **Single Application / Self Hosted / Clean Room** runtime boundary of the LRV programme. Nothing in this act widens that boundary.
