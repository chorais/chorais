# AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-02

**WS-C Perspective & Lens Behaviour Layer Preservation — Execution Receipt**

- **Authority:** ECOS Authority
- **Receipt ID:** AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-RECEIPT-02
- **Executed under:** AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01 (APPROVED; commit message §4; refresh 285 §5) — Grant ID reissued by the Authority for this second package; filed verbatim as `AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01-2.md` (filing note inside the act; body unaltered)
- **Governed by:** AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-CHECKLIST-01 (ACTIVE; §11 gate satisfied by AUTHORITY-ECOS-F-15-WS-C-2-REVIEW-DISPOSITION-01 — WS-C COMPLETE · ACCEPTED recorded by Authority act)
- **Date:** 2026-12-05

## 1. Execution Summary

The WS-C Preservation Package (WS-C-1 + WS-C-2 — the first complete behavioural layer of ECOS-F:15) **EXECUTED**. Commits created in both estates with the grant commit message preserved verbatim — **"ECOS-F-15 WS-C behaviour layer realised"**:

- **chorais** — ADDENDUM-09 + AUTHORITY-ECOS-F-15-WS-C-2-REVIEW-DISPOSITION-01 (all other listed authority acts were committed under RECEIPT-01), session-log §§102–123, active-tranche catch-up, tranche-map WS-C entries (`:15-ws-c2-execution` · `:15-ws-c2-disposition` · preservation entry), INDEX through 285, the State-of-Play execution record (refresh 282 evidence), and the Closure Review commission filing. Exact commit hashes recorded in the session-log §123 post-commit addendum (this receipt was necessarily written pre-commit).
- **lattice** — the WS-C-2 implementation estate `internal/lens/` (lens · carriage · ies · conflict · flows · execute · synthesis + `lens_test.go` + `acceptance_test.go`) and the 9 WS-C-2 result files under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/` (D1–D8 + execution verification report). The WS-C-1 estate (`internal/perspective/` + 12 acceptance reports) was committed under RECEIPT-01.

## 2. Preservation Checklist (Grant §3) — Disposition

**Governance — ALL SATISFIED:**
- Commission preserved — `AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01.md` committed (RECEIPT-01)
- Addenda preserved — ADDENDA-01, 02, 03, 04, 06, 07, 08 committed (RECEIPT-01); **ADDENDUM-09 committed (this package)** (disclosure: ADDENDUM-05 skipped in Authority numbering, 04→06 — standing disclosure carried)
- Acceptance reviews preserved — `AUTHORITY-ECOS-F-15-WS-C-M-C1-5-REVIEW-01.md` + review report committed (RECEIPT-01); WS-C-2 acceptance evidence = execution verification report + REVIEW-DISPOSITION-01 (this package)
- Dispositions preserved — M-C1-1..M-C1-5 dispositions committed (RECEIPT-01); **AUTHORITY-ECOS-F-15-WS-C-2-REVIEW-DISPOSITION-01 committed (this package)**
- Acceptance records preserved — M-C1-5-D1/D6/D7 committed (RECEIPT-01); WS-C-2 D1–D8 + verification report committed (this package)

**Perspective Layer — ALL SATISFIED:**
- Perspective Runtime preserved — `lattice/internal/perspective/` committed (RECEIPT-01)
- Initial Working Set preserved — workingset.go + selection matrices committed (RECEIPT-01)
- Perspective Confidence preserved — confidence.go + fixed-point weighting committed (RECEIPT-01)
- Perspective Replay preserved — RAT-C1 replay estates + replay reports committed (RECEIPT-01)
- Perspective Audit preserved — M-C1-4 audit reports + audit matrices committed (RECEIPT-01)

**Lens Layer — ALL SATISFIED:**
- Lens Runtime preserved — `internal/lens/lens.go` + `carriage.go` committed
- Lens Chain Execution preserved — `execute.go` + `flows.go` committed; RAT-C2-G-series flow tests committed
- Interpretive Eligibility Set preserved — `ies.go` committed; RAT-C2 IES tests committed
- Interpretive Synthesis preserved — `synthesis.go` committed; RAT-C2 synthesis integration tests committed
- Lens Replay preserved — `WS-C-2-D6-lens-replay-report.md` + RAT-C2-G3/D-series replay tests committed
- Lens Audit preserved — `WS-C-2-D7-lens-audit-report.md` + audit matrix evidence committed

**Behaviour — ALL SATISFIED:**
- Behavioural divergence evidence preserved — RAT-C1-2-G1 + **RAT-C2-G2/G3 (Different Lens Chains = Different Interpretive Outcomes — attached particular significance by the Authority)** committed
- Selection evidence preserved — Selection Explanation Matrix (WS-C-M2-D4) committed (RECEIPT-01)
- Evaluation evidence preserved — Confidence Explanation Matrix + weighted-evaluation reports committed (RECEIPT-01)
- Explanation evidence preserved — selection + confidence explanation matrices, M-C1-4-D5, WS-C-2 D1–D8 disclosed interpretations committed

**Replay — ALL SATISFIED:**
- Perspective replay preserved — RAT-C1-2-G3/G5, RAT-C1-4-G1..G5 committed (RECEIPT-01)
- Lens replay preserved — RAT-C2-G3 + `WS-C-2-D6-lens-replay-report.md` committed
- Historical replay preserved — all D-series historical-replay tests (RAT-C1-2-D5 · RAT-C1-3-D4 · RAT-C1-4-D4 · RAT-C2-D-series) committed
- Explicit-None replay preserved — RAT-C1-2-D1/RAT-C1-4-D1/RAT-C1-5-D1 + RAT-C2 explicit-none posture tests committed

**Verification — ALL SATISFIED:**
- Golden suites preserved — RAT-C1-G1..G5 · RAT-C1-2-G1..G5 · RAT-C1-3-G1..G5 · RAT-C1-4-G1..G5 · RAT-C1-5-G1..G7 · RAT-C2-G1..G9 committed
- Dark suites preserved — RAT-C1-2-D1..D5 · RAT-C1-3-D1..D4 · RAT-C1-4-D1..D4 · RAT-C1-5-D1..D5 · RAT-C2-D1..D5 committed
- Failure suites preserved — RAT-C1-2-F1..F5 · RAT-C1-3-F1..F5 · RAT-C1-4-F1..F5 · RAT-C1-5-F1..F6 · RAT-C2-F1..F5 (all refusals) committed
- Integration suites preserved — RAT-C1-2-I1..I5 · RAT-C1-3-I1..I5 · RAT-C1-4-I1..I5 · RAT-C1-5-I1..I6 · RAT-C2-I1..I5 committed

## 3. Candidate Transition

**Vacuously satisfied (unchanged since RECEIPT-01)** — no candidate-class WS-C milestone artefacts exist anywhere under `.fugue/work/tranche-candidates/` (`ECOS-F-15/WS-C/` holds only the DG-06/07/09/10 determination packs, all DISPOSITIONED/CLOSED doctrine records, not milestone candidates). M-C1-1..M-C1-5 and WS-C-2 were executed directly as verification records, never ACTIVE-CANDIDATE. §27/§74 precedent.

## 4. State Records (Grant §2) — Verified

- **session-log §§102–122** — all present, chain unbroken through §122 (§123 preservation entry filed in the same execution window; disclosed as a manifest delta per the WS-B-5 §73 precedent)
- **active-tranche** — WS-C entries present through the WS-C-2 disposition + preservation execution
- **tranche-map** — WS-C entries present (`:15-ws-c-*` chain through `:15-ws-c2-disposition` + preservation entry)
- **INDEX refreshes 264 · 265 · 267 · 268 · 271 · 272 · 278 · 279 · 280 · 283 · 284** — all verified present in `INDEX.md` (one occurrence each, grep-verified 2026-12-05); refresh 285 (preservation) filed in the same execution window; disclosed as a manifest delta

## 5. Verification Gates (fresh, 2026-12-05)

- `gofmt -l .` — 2 pre-existing baseline flags only (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`)
- `go vet ./...` — clean
- `go test ./... -count=1` (solo) — zero failures, all packages ok (includes the DM9 access-alignment tests)
- `go test -race ./... -count=1` — full battery, EXIT 0, 40 packages ok, zero FAIL / zero DATA RACE
- `go run ./cmd/registergen -verify` — PASS (empty diff; register revision 18 standing)
- `go run ./cmd/behaviourgen -verify` — PASS (empty diff, 0 orphans)

**Environmental disclosure (standing, carried):** the postgres corpus-conformance test collided in two full-suite runs during this execution window ("no maintenance PostgreSQL server reachable" — transient connection exhaustion while package binaries run concurrently; the maintenance server was reachable throughout per direct probe). The test passes solo and passed on immediate retry and in the final solo + `-race` runs. Environmental; never "fixed". Additionally disclosed: when the collision fires, the corpus test's provider skip surfaces as a parent-level FAIL (the `runAll` closure captures the parent `t`, so a subtest skip Goexits the parent) — a latent test-harness defect observed only under the collision; recorded for a future maintenance act, not corrected in this window.

## 6. WS-C Position After Execution

**WS-C Perspective & Lens Behaviour Layer — COMPLETE · ACCEPTED · PRESERVED** — recorded per Grant §6. Perspective = Realised · Lens = Realised · Interpretive Synthesis = Realised as preserved programme assets. The "Why?" and "How?" layers of the Understanding Runtime are concluded.

## 7. Disclosures

1. Receipt written pre-commit; exact commit hashes recorded in the session-log §123 post-commit addendum (rides the next grant), per disclosure in §1.
2. Grant §2 manifest session-log scope §§102–122 necessarily extended to §§102–123 — the preservation execution entry is filed within the same execution window (WS-B-5 §73 precedent).
3. Grant §2 INDEX scope enumerates refreshes through 280 plus 283/284 but omits refresh 282 (State-of-Play); its bullet and execution record are co-committed for record contiguity (disclosed). Refresh 285 (grant §5) filed in-window — same precedent.
4. Grant ID `AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01` reissued by the Authority for this package; the grant is filed verbatim as `AUTHORITY-ECOS-F-15-WS-C-PRESERVATION-01-2.md` (filing note in the act; ID in the body unaltered). This receipt is numbered -02 accordingly.
5. AUTHORITY-ECOS-F-15-WS-C-CLOSURE-REVIEW-01 (COMMISSIONED) filed in the same execution window and included in the chorais commit to keep the tree clean — beyond WS-C manifest scope, disclosed (State-of-Play commission precedent). Its execution follows the preservation commit; the review records ride the next grant.
6. ADDENDUM-05 skipped in Authority numbering (04→06) — standing disclosure, not a preservation gap.
7. The postgres corpus-conformance collision is environmental and disclosed in §5; never "fixed".
