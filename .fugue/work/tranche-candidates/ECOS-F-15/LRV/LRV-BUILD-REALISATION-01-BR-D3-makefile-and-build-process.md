# LRV-BUILD-REALISATION-01 BR-D3 — Makefile & Build Process

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Deliverable of record:** `lattice/Makefile` at the repository root.

## 1. Targets

| Target | Effect |
|---|---|
| `make build` (default via `all`) | compiles **every command** (13) into `bin/` |
| `make lrv` | builds the `lrv` validation harness binary at the repository root (BR-1: first-class build output) |
| `make tools` | builds all commands as root-level binaries |
| `make test` | `go test ./...` — the full suite |
| `make verify` | `go vet ./...`, then builds `./lrv` and executes an **echo-provider smoke run** over `tests/descriptors/EX-SUN.yaml`, journal written to a fresh temp directory; fails loudly on refusal |
| `make clean` | removes `bin/` and all root-level built binaries |
| `make <cmd>` | builds any single named command as a root-level binary |

## 2. Smoke-run design (why EX-SUN + echo)

`make verify` exercises the deterministic provider of record over the canonical
perspective example (EX-SUN — CAN-1 of record), producing a real journal end
to end without requiring a live endpoint or network access. The smoke run
writes only to a fresh temporary directory — it never touches an accepted
estate under `tests/results/`, honouring write-once evidence discipline.

## 3. Build process characteristics

- Single module, no code generation step required for a standard build; the
  generated-contract packages (`internal/contract/gen`) are committed source.
- `make verify` gate order: vet → build → execute — a broken module or a
  broken harness fails the target before any journal is produced.
- No hidden operational dependency in any target: `build`, `test` and
  `verify` require no network, no endpoint, no environment variables
  (AC-BR-2 posture at the build level).

## 4. Developer reproduction path (BR-4)

`make build && make test && make verify && make lrv` followed by the run
commands in `docs/developer-build-guide.md` §4 constitutes the complete
third-party workflow. Full text: **BR-D4** (`docs/developer-build-guide.md`).
