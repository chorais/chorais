# LRV-S6A-PH-philosophy-track-live-verification-report
# ECOS-F:15 Lattice Realisation Validation — S6A Philosophy Track Live Verification Battery

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S6A-LIVE-AUTHORISATION-01 §10. All figures below were produced by verification commands executed 2026-12-08 against the on-disk estate; nothing is derived from architecture.

## 1. Scope

Assessed estate: the four `journal-exp<N>-llm-np8192-f1` legs (140 journals · 140 capture dirs · 4 manifests) at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S6A/`. Superseded attempt estates are verified for preservation only (§4).

## 2. Mechanical Battery — All Green

| Check | EX-P1 | EX-P2 | EX-P3 | EX-P4 | Total |
|---|---|---|---|---|---|
| Journals (7 perspectives × 5 questions) | 35 | 35 | 35 | 35 | 140 |
| Replay transcript (J-14): Reproduced | 385 | 385 | 385 | 385 | 1,540 |
| Replay transcript: Diverged | 0 | 0 | 0 | 0 | **0** |
| Governance hygiene (`Intakes: []` · `Recorded Citations: []`) | 35/35 | 35/35 | 35/35 | 35/35 | **140/140** |
| Captures `done_reason: stop` | 35 | 35 | 35 | 35 | **140/140** |
| Captures model `gemma4:26b` | 35 | 35 | 35 | 35 | **140/140** |

Digest uniqueness (write-once / no-collision) — unique digests of 35 per example per surface:

| Surface | EX-P1 | EX-P2 | EX-P3 | EX-P4 |
|---|---|---|---|---|
| J-9 Result Digest | 35/35 | 35/35 | 35/35 | 35/35 |
| J-10 Proposal Digest | 35/35 | 35/35 | 35/35 | 35/35 |
| J-11 Candidate Digest | 35/35 | 35/35 | 35/35 | 35/35 |
| J-12 Engram Digest | 35/35 | 35/35 | 35/35 | 35/35 |
| J-13 Governance Digest | 35/35 | 35/35 | 35/35 | 35/35 |

**700/700 unique digests** across all five surfaces × four examples — every perspective×question execution produced a distinct artefact chain.

## 3. Build & Test

- `go vet ./...` — clean (exit 0)
- `go test ./...` — **47 packages ok, 0 failures** (packages without test files excluded)

## 4. Determinism & Attempt-Lineage Verification

- Attempt 2 (`journal-exp1-llm-np8192-r2`) reproduced attempt 1's journal digests **byte-identically** for every re-executed prompt (e.g. observed-vs-inferred q2–q5: `73f07d7d…`, `da00553a…`, `7616c25d…`, `f22a9020…` identical across attempts) — within-run determinism and replay determinism demonstrated across independent invocations (AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-CONDITIONING-02 ADDENDUM-02 §5 satisfied on the live surface).
- All six attempt estates verified present and untouched on disk; write-once discipline (A1-O2) held throughout — no journal, capture or digest was overwritten at any point (refusals enforced in code at `cmd/lrv/main.go` J-path guard and `cmd/lrv/provider_llm.go` capture-dir guard).
- Comparative-report normalisation discipline: live manifests read directly; no line-stripping normalisation was required for this report.

## 5. Verification-Command Lineage

- Digest/replay/governance/capture battery: python3 regex verification over journal text (fields J-9/J-10/J-11/J-12/J-13, `Reproduced`/`Diverged` transcript scan, hygiene fields, capture `response.json` `done_reason`/`model`) — executed once against the complete f1 estate, results as §2.
- Content battery: descriptor `perspective_bindings` parsed for declared PI-4 orders; capture `document.json` parsed for anchor-0 references, summaries, primary proposals, reasoning traces and `confidence_family` carriage — results in the comparative-analysis pack.

## 6. Conclusion

The mechanical battery is entirely green; the estate is internally consistent, replay-complete, governance-clean and digest-unique. Together with the comparative-analysis pack (TD-PH-L1..5, RAT-PH-G1..G5) and the execution-evidence pack (AC-PH-L1..10), the live leg of the Philosophy Track is complete and submitted for Authority acceptance under the authorisation act's §10 gate.
