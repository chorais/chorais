# LRV-BUILD-REALISATION-01 BR-D6 — Third-Party Build Validation

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Validation executed:** 2026-12-09, against the working tree as modified by this act.

## 1. Executed validation matrix

| # | Validation | Command | Result |
|---|---|---|---|
| 1 | Module compiles | `go build ./...` | **PASS** |
| 2 | Harness vets clean | `go vet ./cmd/lrv/...` (and full `go vet ./...` inside `make verify`) | **PASS** |
| 3 | Harness test suite | `go test ./cmd/lrv/...` | **PASS** (`ok github.com/chorais/lattice/cmd/lrv`) |
| 4 | Full suite | `make test` → `go test ./...` | **PASS** — 47 packages `ok`, 0 failures |
| 5 | Canonical build entry point | `make verify` (vet → build → echo smoke run over EX-SUN) | **PASS** — smoke journal produced; digest `e38b90e149e1fa5952b0a64cedb0f01714a0c9d1e2ed224920499a2220f4b11c` (recorded from the equivalent direct invocation `go run ./cmd/lrv -provider echo -descriptor tests/descriptors/EX-SUN.yaml`) |
| 6 | All-command build | `make build` → 13 binaries in `bin/` | **PASS** |
| 7 | First-class harness output | `make lrv` → `./lrv` at repository root | **PASS** |
| 8 | Deterministic reproduction | two echo runs, identical flags + fixed `-executed-at 2026-12-09T00:00:00Z` | **PASS** — journals **byte-identical** (`diff` clean) |
| 9 | Estate neutrality | session write-set review | **PASS** — writes confined to `cmd/lrv/*` (5 files), `Makefile` (new), `docs/developer-build-guide.md` (new), build artifacts `bin/` + `./lrv`. No file under `tests/results/` or any accepted pack touched |

## 2. New test coverage introduced with BR-2

`cmd/lrv/transport_config_test.go` (6 tests, all passing):

1. `TestTransportConfigDefaultsReproduceHistoricalPosture` — no-flag/no-env
   resolution reproduces every default of record (endpoint, model, budget,
   bound 3) — the AC-BR-7/AC-BR-8 no-drift guarantee.
2. `TestTransportConfigPrecedenceFlagOverEnvOverDefault` — flag beats env
   beats default, per-parameter.
3. `TestTransportConfigFlagModelBoundByClosedSet` — flag-declared model is
   bound by the closed set; refusal names `-llm-model`.
4. `TestTransportConfigMaxAttemptsGovernedBound` — `-1` and `4` refused
   against the PR-5 bound; `1` admissible.
5. `TestRecoveryTightenedBoundExecutesAndDiscloses` — a bound of 1 executes
   exactly one attempt, records `Bound: 1`, and the journal disclosure
   renders `max 1 attempts`.
6. Existing PR tests updated only in signature (`newLLMProvider` now takes
   the transport config; empty struct = default posture) — assertions
   unchanged.

## 3. Journal byte-neutrality evidence

- `llmRecovery.disclosure()` renders the run's actual bound; when the bound
  is 3 (default) the rendered string is **byte-identical** to the pre-act
  output (`max 3 attempts, first gate-passing attempt accepted, no semantic
  retry (POSTURE-REVIEW-01 PR-5; AC-PR-8)`).
- Echo path untouched: `TestEchoJournalCarriesNoLiveDisclosure` passes
  unchanged; echo journals reproduce byte-identically (validation #8).
- No accepted estate modified; digests of accepted estates are untouched by
  construction (validation #9).

## 4. AC-BR-1..8 assessment

| AC | Determination | Evidence |
|---|---|---|
| AC-BR-1 LRV buildable from repository root | **SATISFIED** | `make lrv`, `make build` (#6, #7) |
| AC-BR-2 Runtime endpoint configurable | **SATISFIED** | `-llm-endpoint` flag > env > default (BR-D2) |
| AC-BR-3 Model configurable | **SATISFIED** | `-llm-model`, closed set disclosed and enforced (BR-D2) |
| AC-BR-4 Context limits configurable | **SATISFIED** | `-llm-num-ctx`, `-llm-num-predict`, plus `-llm-max-attempts` |
| AC-BR-5 Provider assumptions documented | **SATISFIED** | guide §5: closed model set, LAN default disclosure, Ollama-compatible endpoint requirement |
| AC-BR-6 Independent developer can follow documented steps | **SATISFIED** | guide §§2–6 are executable without programme history; every step validated in this matrix |
| AC-BR-7 No accepted LRV evidence invalidated | **SATISFIED** | validations #8, #9; defaults byte-identical; estates untouched |
| AC-BR-8 Existing estates remain replayable | **SATISFIED** | replay doctrine unaffected — journals are validated, never regenerated; echo journals reproduce byte-identically; disclosure line byte-identical at default bound |

## 5. Residual disclosures

- The smoke-run digest cited in #5 is from the direct invocation; `make
  verify` produces an equivalent journal (same descriptor, digest excludes
  `-executed-at`). The executor has not recorded a separate digest per
  `make verify` execution — disclosed rather than invented.
- Command count correction (12 → 13, `semantic-matrix`) is disclosed in
  BR-D1.
