# ECOS-F:10:4 — Execution Record

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:4 — Verification · Executor: Fugue · Date: 2026-11-30
Commission: AUTHORITY-ECOS-F-10-4-COMMISSION-01 · Classification: Verification Commission
Estate: lattice commit `56a7f2f0b74a1fa120abfa1698aae256731a1321` ("ECOS-F-10 surface realisation"), tree clean throughout

## 1. Scope and posture

Verification-only work unit under the ratified :10:2 specification and
:10:1 boundary estate. No implementation was modified; no specification
was modified; no requirement or milestone condition was added; no F:12
capability was opened; no pause was lifted. The work unit produced the
EV-10 evidence corpora, assessed the validator targets, verified the
M-8 acceptance model and assembled the certification package for :10:5.

## 2. Verification commands and results

All runs executed from the lattice repository root under
unchanged-repository conditions (tree clean at `56a7f2f`; Register
Revision 14 unchanged, PB-12). Test runs uncached (`-count=1`).

| # | Command | Result | Log |
|---|---|---|---|
| R-1 | `go build ./...` | **PASS** | (recorded in full-suite log context) |
| R-2 | `go vet ./...` | **PASS** | (recorded in full-suite log context) |
| R-3 | `go test ./... -count=1` | **PASS** — 30 packages ok, 0 FAIL | `ECOS-F-10-4-full-suite-uncached.log` |
| R-4 | `go test ./internal/platform -v -count=1` (16-test platform corpus) | **PASS** — 16 RUN / 16 PASS | `ECOS-F-10-4-platform-corpus-verbose.log` |
| R-5 | Transient verification harness `TestF104ContinuousPlatformChain` (I-1/I-2/I-5 continuous chain) | **PASS** | `ECOS-F-10-4-integration-chain-harness.log` |
| R-6 | `go run ./cmd/registergen -verify` (REGENERATION GATE) | **PASS** — empty diff | `ECOS-F-10-4-regeneration-gate.log` |
| R-7 | `git diff --exit-code` post-gate | exit 0 (no drift) | — |
| R-8 | `git status --porcelain` post-harness-deletion | empty (tree clean) | — |

Logs filed at `tests/results/ECOS/ECOS-F/Tranche-10-Platform-Surfaces/`.

## 3. Transient verification harness — disclosure

I-1 (the M8-7 anchor chain) required a continuous platform-path
demonstration beyond the corpus's per-surface coverage. A transient
harness (`TestF104ContinuousPlatformChain`) was authored for this work
unit and executed once against the committed estate:

- The harness exercised the full chain: build → verify → distribute →
  receive → deploy → verify → configure/apply → operate/restart, with a
  digest-invariance spine (pinned replay digest matched at every
  downstream stage), an SP-4 marker sweep across all operational records
  produced on the chain, and a zero-findings assertion.
- The harness initially failed with `seams-responsive=false`: the seam
  directories (`var/lattice/store`, `var/lattice/registry`) must exist
  before `VerifyDeployment` runs. The fix was **harness-local only** —
  the directories are created by the harness fixture before verification
  (with `defer os.RemoveAll("var")` cleanup), matching the :10:3 chain
  test's fixture posture. This was a fixture requirement of the
  verification environment, **not an implementation defect**; no
  implementation or specification change was made or needed.
- The harness was **deleted after execution**; the tree was verified
  clean (`git status --porcelain` empty) before the REGENERATION GATE
  run, which therefore passed under unchanged-repository conditions at
  `56a7f2f`. The harness execution record is preserved as evidence.

## 4. Corpus outcome

No defects were found in the implementation during :10:4. The 16-test
corpus (unchanged from :10:3) covers the full obligation estate: G-1..G-7
golden (D-1), DX-1..DX-9 dark with M8-12 aggregate 9/9 fail-closed (D-2),
I-2..I-5 integration chains (D-3; I-1 via the transient harness), O-1..O-4
operational records (D-4). VT-10-1..VT-10-8 assessed: 8 PASS, 0 FAIL,
0 FINDING (D-5). M8-1..M8-9, M8-11, M8-12 VERIFIED at implementation
grade; M8-10 NOT VALIDATED, readiness-only (D-6). CR-G1..CR-G8 all
satisfied (D-7), including the HN-1..HN-3 refresh and the carried
digest-depth limitation record for :10:5.

## 5. Commission restrictions — compliance

| Restriction | Compliance |
|---|---|
| Do not modify implementation | **OBSERVED** — lattice tree unchanged at `56a7f2f` throughout; harness was transient and deleted |
| Do not modify specifications | **OBSERVED** — :10:2 estate untouched |
| Do not open F:12 | **OBSERVED** — HN-1..HN-3 identification-only refresh; no F:12 work opened |
| Do not add new requirements | **OBSERVED** |
| Do not add new milestone conditions | **OBSERVED** |
| Verification only | **OBSERVED** — all outputs are evidence, assessment and package artefacts |

Cornerstone estate preserved throughout: PB-2 (secrets never create
trust), PB-3 (authentication ≠ identity), PB-4 (administrative access
never invalidates governance), PB-5 (no certified-surface bypass).
No governance mutation, authority mutation, identity introduction,
topology introduction, certified-surface bypass or replay recomputation
was found or introduced (RF-18 posture of :10:3 review held).

## 6. Success conditions — self-assessment

| SC | Condition | State |
|---|---|---|
| SC-1 | EV-10-B complete | **MET** — D-1 (G-1..G-7) |
| SC-2 | EV-10-X complete | **MET** — D-2 (DX-1..DX-9 fail closed; M8-12 9/9) |
| SC-3 | EV-10-I complete | **MET** — D-3 (I-1..I-5) |
| SC-4 | EV-10-O complete | **MET** — D-4 (O-1..O-4) |
| SC-5 | VT-10-1..VT-10-8 assessed | **MET** — D-5 (8 PASS, 0 FAIL, 0 FINDING) |
| SC-6 | M8-1..M8-12 verified | **MET** — D-6 (M8-10 NOT VALIDATED readiness-only, per model) |
| SC-7 | Certification package assembled | **MET** — D-7 (CR-G1..G8 satisfied) |
| SC-8 | Ready for :10:5 Certification | **MET** |

## 7. Deliverables filed

`ECOS-F-10-4-d1-golden-evidence-corpus.md`, `ECOS-F-10-4-d2-dark-
evidence-corpus.md`, `ECOS-F-10-4-d3-integration-evidence-corpus.md`,
`ECOS-F-10-4-d4-operational-evidence-corpus.md`,
`ECOS-F-10-4-d5-validator-target-assessment.md`,
`ECOS-F-10-4-d6-m8-verification-matrix.md`,
`ECOS-F-10-4-d7-certification-package.md`,
`ECOS-F-10-4-execution-record.md` — this directory.

## 8. Programme position at execution

ECOS-F:10 OPEN · ACTIVE-TRANCHE; :10:0..:10:3 COMPLETE · ACCEPTED;
:10:4 **EXECUTED — AWAITING AUTHORITY REVIEW**; :10:5 and :10:V-01
PROPOSED, NONE OPENED. Register Revision 14; thirteen standing pauses
UNLIFTED. Successor direction: **AUTHORITY-ECOS-F-10-4-REVIEW-01**
consideration, then subject to outcome **ECOS-F:10:5 Certification**.

*End of execution record.*
