# ECOS-F:10:V-01 — D-2: Validator Execution Record

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:V-01 · Deliverable: D-2
Executor: Fugue · Status: COMPLETE · EXECUTION RECORD

> Commission (AUTHORITY-ECOS-F-10-V-01-COMMISSION-01). This record is the
> raw provenance of the validation execution (SP-3 posture). All commands
> were executed from `/Users/calum.shaw-mackay/dev/lattice` at commit
> `56a7f2f` under unchanged-repository conditions; logs filed to
> `chorais/tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/`.

## 1. Repository-truth verification (pre-activity)

| Command | Result | Log |
|---|---|---|
| `git status --porcelain` + `git log -1` | Tree clean; `56a7f2f ECOS-F-10 surface realisation` | — |
| `go build ./... && go vet ./...` | PASS, exit 0 | `ECOS-F-10-V-01-build-vet.log` |
| `go test ./... -count=1` | **30 ok / 0 FAIL**, exit 0 | `ECOS-F-10-V-01-full-suite-uncached.log` |
| `go test ./internal/platform -v -count=1` | **16 RUN / 16 PASS / 0 FAIL** | `ECOS-F-10-V-01-platform-corpus-verbose.log` |
| `go run ./cmd/registergen -verify` | **REGENERATION GATE: PASS (empty diff)**, exit 0; `git diff --exit-code` clean; status empty | `ECOS-F-10-V-01-regeneration-gate.log` |

## 2. Transient adversarial probe harness (VF-A..VF-F)

- Harness: `internal/platform/validation_v01_test.go` (validation-only;
  reuses :10:3 corpus fixtures unmodified; no implementation or
  specification file touched).
- Execution: `go vet ./internal/platform && go test ./internal/platform
  -run 'TestV01' -v -count=1 -timeout 120s`.
- Result: **6/6 PASS** (`TestV01GrantPathSweep`, `TestV01ProvenanceFalsification`,
  `TestV01PackagingDivergence`, `TestV01ReceiptTampering`,
  `TestV01SecretRematerialisation`, `TestV01MarkerTampering`), exit 0,
  runtime 0.783s.
- Observation outputs recorded in-run (`t.Log`):

| Probe | Observation |
|---|---|
| VF-B-O1 | Structurally-complete forged provenance (foreign authorityRef, forged fingerprint values) **accepted** at application; applied value plane asserted unchanged |
| VF-B-O2 | Same-count renamed fingerprint set **accepted** (cardinality-only CFG-16 defence-in-depth); applied value plane asserted unchanged |
| VF-C-O | Tampering of the derived canonical rendering (`Package.Deterministic`) alone **not detected** by `VerifyPackage` (digest recomputation keys on Contents + provenance) |
| VF-D-O | Distribution record with stripped SP-4 marker **accepted** at receipt (receipt integrity anchored on digest; marker enforced at emission) |

- Log: `ECOS-F-10-V-01-adversarial-probes.log`.
- Harness removed after execution: `rm internal/platform/validation_v01_test.go`.

## 3. Repository-truth verification (post-activity)

| Command | Result | Log |
|---|---|---|
| `git status --porcelain` | Empty (0 lines) — net diff of validation activity is nil | — |
| `git diff --exit-code` | Clean | — |
| `go run ./cmd/registergen -verify` | **REGENERATION GATE: PASS (empty diff)**, exit 0 | `ECOS-F-10-V-01-regeneration-gate-post.log` |

## 4. Invariants held throughout

- Register Revision 14 unchanged (thirteen pauses UNLIFTED; F:12 unopened).
- Commit `56a7f2f` unchanged across pre- and post-activity verification.
- No implementation, specification, certification or Authority artefact
  modified. The only transient artefact (probe harness) was added and
  removed with net-zero diff.
- FL-1 digest-depth limitation carried: digest presence + recomputation
  match demonstrated at every challenge point; deep content verification
  not performed (FCQR-9-01 lineage, re-recorded in D-4/D-5).
