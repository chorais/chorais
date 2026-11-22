# ECOS-F:6:V-01 Execution Record

Work unit ECOS-F:6:V-01 — Independent Validation Review. Adversarial
Review mode: no implementation, no remediation, no self-acceptance.
All probes were executed from an untouched work tree; all scaffolding
lives outside the repository (`/tmp/ecos-f-6-v01/`).

## 1. Method

The review sought contrary evidence only. Three instrument classes were
used, none of which reuses prior results without fresh re-execution:

1. **Production-CLI probe battery** — 21 invocations (`capabilities`,
   `enumerate`, 4 query shapes, discovery) × 3 providers, plus 11
   fail-closed probes and determinism/staleness probes, all through
   the shipped `cmd/lattice` binary, one fresh OS process per
   invocation, outputs byte-compared (`md5`/`diff`) across providers
   and across repeat runs.
2. **Fresh third-root SD-1 chain** — a complete restart chain
   (persist → enumerate-verify → discovery-persist → discovery-verify
   → query-persist → query-verify → verify) executed on a third
   distinct root set with per-provider report artefacts, followed by
   the four cross-provider compares. Postgres verify ran LAST per the
   mandated disposal discipline.
3. **Source inspection** — code censuses (operator evaluation,
   executor state, import graph, write paths) and adversarial greps
   (grant verbs, cache surfaces, stub markers, status mutation),
   each result persisted under `/tmp/ecos-f-6-v01/probes/out/`.

## 2. Fresh verification gates (executed this review)

| Gate | Command | Result |
|---|---|---|
| Build | `go build ./...` | PASS (exit 0) |
| Vet | `go vet ./...` | PASS (exit 0) |
| Full battery | `go test ./... -count=1` | 18 packages, 1293/1293 PASS, 0 failures |
| CP-1 | `go run ./cmd/certify` | CERTIFICATION: PASS |
| Register | `go run ./cmd/registergen -verify` | PASS (empty diff) |
| Behaviour corpus | `go run ./cmd/behaviourgen -verify` | PASS (empty diff, 0 orphans) |

## 3. Chain results (fresh, third root set)

- 3 providers × 7 phases: **21/21 PASS**
- 4 compares × 3 pairs: **12/12 AGREE** (persist verdicts, 42-class
  canonical enumeration order, discovery estate, query estate
  byte-identical reproduction)

## 4. Incident log

- **Record restoration**: one filesystem chain-root record
  (`fb-trust-posture-record-001.yaml`) had been moved during staleness
  probing; it was restored byte-identically from its generated fixture
  (`tests/fixtures/generated/fb-trust-posture-record-positive-full.yaml`,
  verified: stored bytes equal fixture bytes across sibling records)
  **before** the verify phase, confirmed by `diff` and by post-verify
  PASS. No repository file was modified.
- **Exit-code capture**: one unknown-provider probe initially showed
  exit 0 through a `head` pipe polluting `$?`; re-run with a dedicated
  redirect captured the true exit 1. Corrected in D-3.
- **OBS-V01-A**: the early `enumerated: 0` observation was
  unreproducible after record restoration; superseding evidence
  (`enumerated: 1 / denied: 1`) is doctrine-positive. Disposition:
  RESOLVED (D-3 §4).

## 5. Compliance

- No implementation was performed (AC-12). No repository file was
  created, modified or deleted.
- No remediation was performed (AC-13). All findings were surfaced,
  not repaired; the record restoration was probe-workspace hygiene
  outside the repository, required to complete the mandated chain.
- No validation result was self-accepted (AC-14): all determinations
  VD-1..VD-7 and the closure recommendation are offered for the
  Authority's **ECOS-F:6:V-01 Acceptance Determination**.

## 6. Successor inputs

- If the Authority accepts this package, the next authority activity
  is the **ECOS-F:6 Closure Determination**.
- Standing preconditions for any future revalidation: R-1 PostgreSQL
  availability; postgres verify (disposal) runs last.
- The thirteen standing pauses remain unlifted throughout this review.
