# ECOS-F:7:V-01 — Validation Execution Record (D-V1)

**Work Unit:** ECOS-F:7:V-01 — Independent Validation (protected activity)
**Date:** 2026-11-22
**Repository:** `lattice` (`github.com/chorais/lattice`)
**Commissioned purpose:** independently challenge certification claims, repository truth, provider equivalence, restart equivalence, governance doctrine claims and M-5 achievement, using fresh validation evidence — assuming certification may be wrong and favouring disproof.

## Validation posture

- Certification reports were consulted as **provenance only**; no certification determination was accepted as evidence.
- Every disproof-seeking probe below was executed fresh against the final code state on 2026-11-22.
- All validation artefacts were written to fresh `/tmp/lattice-v01-*` roots, deliberately distinct from the certification roots (`/tmp/lattice-cp4-cert-*`), so no certification artefact could contaminate validation.
- The repo-root binaries `lattice` / `restartcheck` (stale-binary observation carried from D-8) were **not used**; all validation ran through `go run ./cmd/...` against the final code state.
- Validation modified nothing in `lattice` (git work estate unchanged; the :7 work remains uncommitted exactly as before validation).

## What was executed

### 1. Fresh verification battery (VS-1 baseline)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok, 0 FAIL
                                      (PostgreSQL legs: store/postgres 6.9s;
                                      corpus provider legs assessment 10.5s /
                                      determination 11.9s / evolution 12.1s)
go run ./cmd/registergen -verify      PASS — empty diff
go run ./cmd/behaviourgen -verify     PASS — empty diff, 0 orphans
```

### 2. Ordering-divergence challenge (VS-3)

`go test ./... -count=1 -shuffle=on` executed twice: 21 packages ok on both runs, no FAIL, no panic. No ordering divergence found.

### 3. SD-1 chains — four independent runs (VS-1, VS-4)

The full 11-phase chain (persist → enumerate-verify → discovery-persist → discovery-verify → determination-persist → determination-verify → foundation-persist → foundation-verify → query-persist → query-verify → verify), each phase a separate OS process, all exit 0:

| Run | Provider | Root | Phases |
|---|---|---|---|
| A | filesystem | `/tmp/lattice-v01-fs-a` | 11/11 PASS |
| B | filesystem (determinism re-run) | `/tmp/lattice-v01-fs-b` | 11/11 PASS |
| C | sqlite | `/tmp/lattice-v01-sqlite` | 11/11 PASS |
| D | postgres | `/tmp/lattice-v01-pg` | 11/11 PASS (final verify disposes the store) |

### 4. Cross-run equivalence compares (VS-3, VS-4)

Five compare phases across all four runs (reports comma-joined fs-a, fs-b, sqlite, postgres):

```text
enumerate-compare     ENUMERATION RESTART EQUIVALENCE: PASS     /tmp/lattice-v01-compare-enum.yaml
discovery-compare     DISCOVERY RESTART EQUIVALENCE: PASS       /tmp/lattice-v01-compare-disc.yaml
determination-compare DETERMINATION RESTART EQUIVALENCE: PASS   /tmp/lattice-v01-compare-det.yaml
foundation-compare    FOUNDATION RESTART EQUIVALENCE: PASS      /tmp/lattice-v01-compare-fnd.yaml
query-compare         QUERY RESTART EQUIVALENCE: PASS           /tmp/lattice-v01-compare-qry.yaml
```

### 5. Foundation SHA determinism (VS-4)

`record_sha256` from the foundation manifests — byte-identical across all four runs and identical to the :7:3/:7:5 recorded values:

- det-001 `faf4b4633ea3da161c28d833333575a00860180f54af3da29a78ffd38c356a82` (Governance Initiation, linkage 2)
- det-002 `01986c4cde0d61d9b58af9b3c7c68cde4cfad2df870a35ae16ec783bea925d49` (Explicit Submission, linkage 0)

### 6. Live production-CLI probes (VS-1, VS-3, VS-5)

- **Foundation smoke (sqlite, `/tmp/lattice-v01-sqlite`):** request `fnd-v01-val-smoke-001`, record `fd-re-evaluation-trigger-v01-val-smoke` — full outcome, `round_trip_verified: true`, `governance_proposals: 1`, transition `Evidenced → Authorised` **proposed** with `stored: Evidenced` (proposal recorded; record not advanced).
- **Foundation smoke (filesystem, `/tmp/lattice-v01-fs-a`):** identical request — full outcome with the **identical FD record SHA-256** `5dd532bee931da8ba6697b5b7b1660428ee50ca38914a1d03b86af802a198078` — cross-provider persistence byte-identity at the live CLI level.
- **Re-execution collision probe:** repeating the foundation smoke against the same sqlite store failed closed — `ET-1 persist: record already exists`, exit 1. Exactly the certified collision posture.
- **Assessment idempotence probe:** `lattice assess` (evolution assessment, subject `asrt-det-001`) executed **twice** against `/tmp/lattice-v01-fs-a` — both exit 0, byte-identical output, **no collision**. Assessment persists nothing; zero grant paths demonstrated live, not only by grep.
- Assessment smoke outcome carries doctrine surfaces live: `visibility: gated: true, denied: false`, `trust: consumed: true, resolved: None`, `governance_proposals: 1`, `proposals: []`.

### 7. Doctrine / truth greps (VS-2, VS-5)

- Grant paths: `Persist|WriteRecord` in `internal/assessment` production — **0 hits**.
- Persist posture: evolution production — single `st.Persist` (`execute.go:414`, FD records); determination production — `propose.go:249` (candidate) + `determine.go:159` (governance record); assessment — none.
- Trust/memo cache search across `internal/{assessment,determination,evolution,invocation}` production: **32 hits, all `//`-comment doctrine assertions ("never cached")** — zero executable memoisation constructs.
- Shadow search (TODO/FIXME/not implemented/unimplemented/panic): **3 hits, all benign fail-closed mapNode invariants** (`internal/assessment/outcome.go:474`, `internal/determination/outcome.go:739`, `internal/evolution/outcome.go:380`), matching the CP-3 precedent (`internal/query/outcome.go:246`) and the certification inspection exactly.
- Behavioural kinds: `internal/invocation/invocation.go:31-34` — exactly six kinds; single implementation point per kind in `cmd/lattice/main.go:83-118` (verified by direct read).

### 8. Test-inventory sweep (VS-2)

- Test functions: assessment 22, determination 38, evolution 38, restart 28 — matches certification inventory.
- `TestTrustNoCacheTriPhase` present in both `internal/assessment` (assessment_test.go:552) and `internal/determination` (determination_test.go:1097); `TestDeterminismAndZeroGrantPaths` (assessment_test.go:499) — all executed green in the battery.
- Production-file ↔ test-file pairing: every production `.go` file in the three :7 estates has test-file references. No untested production file found.

## Observations (non-blocking)

1. **SQLite bootstrap root requirement:** `restartcheck` filesystem `persist` creates its storage root; sqlite `persist` requires the root to pre-exist (`unable to open database file (14)` on a missing root; reproduced once, then resolved by `mkdir -p`). Consistent with CP-3-era chain usage; an operator/bootstrap nuance, not a behavioural divergence — no equivalence, persistence or restart claim depends on root auto-creation. Carried as a validation observation.
2. **Stale repo-root binaries:** `lattice` / `restartcheck` untracked binaries at the repo root may be stale relative to the work estate. Validation deliberately used `go run` exclusively. Carried (same as D-8).
3. **Live cross-provider smoke limited to filesystem + sqlite:** the postgres store is disposed by its final chain `verify` phase (by design), so a live third-provider smoke was not re-executable post-chain. Cross-provider equivalence for postgres is covered by the corpus provider-conformance tests (battery green) and the four-run compare estate.

## Validation exclusions held

VE-1..VE-8 held: no implementation, no certification execution, no feature development, no governance authority, no tranche closure, no milestone determination, no :9/:11 activity. Register Revision 11 unchanged (`registergen -verify` empty diff). CP-1/CP-2/CP-3 and M-4 preserved.

## Status

**EXECUTION COMPLETE — submitted for the ECOS-F:7:V-01 Validation Determination.** Deliverables D-V2..D-V9 deposited alongside this record.
