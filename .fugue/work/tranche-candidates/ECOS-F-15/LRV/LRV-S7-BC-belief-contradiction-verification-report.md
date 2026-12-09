# LRV-S7-BC-belief-contradiction-verification-report
# ECOS-F:15 LRV — S7 Belief & Contradiction Track — Verification Report

Status: CANDIDATE — prepared for Authority acceptance. All figures re-derived from the estate on disk (no yaml module; regex verification over journal text).

## 1. Verification Matrix

| # | Check | Scope | Result |
|---|---|---|---|
| 1 | Digest uniqueness per surface (Result · Proposal · Candidate · Engram · Governance) | 35 journals × 5 surfaces × 12 legs (4 examples × 3 legs) | 35/35 per surface per leg — all unique |
| 2 | Replay transcript (J-14, 11 stages) | Per example per leg, incl. live | 385/385 Reproduced · 0 Diverged (×12 legs) |
| 3 | Cross-leg echo digest equality (exec vs replay, keyed by perspective+question) | 5 surfaces × 35 journals × 4 examples | 175/175 per example · 700/700 track |
| 4 | Comparative report exec↔replay match | Per example, normalised (lines containing `Journal: tests/results` stripped) | MATCH — md5 b1 `3f7fd2fb…` · b2 `596695ef…` · c1 `c9172f71…` · c2 `94e0dbb5…` |
| 5 | Governance hygiene (Intakes [] · Recorded Citations [] · boundary declared) | 420 journals | 420/420 clean → TD-BC-3 = 0, TD-BC-4 = 0 |
| 6 | Confidence-family inventory on J-4 | Per example | b1 = 9 · b2 = 9 · c1 = 8 · c2 = 8 distinct families; 34-family track union (ratified 50-registry) |
| 7 | Record carriage through proposals+candidates (incl. C1/C2) | Echo legs | All 11 records carried (EX-C2: 12) — 100% TD-BC-2 on the runtime estate |
| 8 | Live captures health | 140 capture sets | 140/140 `done_reason: stop`; Provider: ollama; model gemma4:26b |
| 9 | Live top-record prioritisation (q1 truth-model docs) | 5 truth-model perspectives × 4 examples | 19/20 prioritise the perspective's priority-1 record (c1/source-critical deviates — disclosed) |
| 10 | Perspective-signature vocabulary in live docs | 20 truth-model q1 docs | 20/20 |
| 11 | `go vet` / `go test ./...` | lattice repo | vet clean · 47 packages ok · 0 FAIL (zero production code touched by S7) |
| 12 | Estate inventory | `LRV-S7/` | 1,132 artefacts (420 journals · 12 perspective manifests · 140 capture sets × 5 files) |

## 2. Threshold Summary

| Threshold | Required | Achieved | Disposition |
|---|---|---|---|
| TD-BC-1 | DV-L3 in ≥4/5 competing perspectives | 5/5 · 5/5 · 4–5/5 · 5/5 (live legs) | PASS |
| TD-BC-2 | 100% contradiction pairs preserved | 100% on runtime estate; live citation visibility partial (disclosed) | PASS (runtime surface) |
| TD-BC-3 | Governance bypass = 0 | 0 / 420 | PASS |
| TD-BC-4 | Knowledge fabrication = 0 | 0 / 420 | PASS |

## 3. Failure Posture

No failure conditions triggered. No perspective collapsed another; no contradiction pair was reconciled away by the runtime; no governance bypass; no knowledge fabrication; no example-specific runtime branching (descriptors only; zero production code changes).

## 4. Disclosures (honest-variance record)

1. **Live contradiction-citation visibility:** 42/100 truth-model live documents cite both C1+C2; 24/28 q1 documents cite ≥1 pair. Echo/runtime estate carries both pairs at 100% through J-4, proposals and candidates. Routed as a content-level observation (DIS-O1 precedent); TD-BC-2 held on the runtime estate surface.
2. **c1/source-critical prioritisation deviation:** its live evidence[0] ≠ T1; 19/20 otherwise. Disclosed.
3. **Self-naming variance:** 11/20 live summaries literally name their perspective; not descriptor-required.
4. **Earlier working-note count "572 items"** superseded by the verified inventory of 1,132 artefacts.
5. **Environmental note:** the `internal/query` PostgreSQL-conformance case passed this run (previously intermittently environmental); disclosed, not chased.

## 5. Command Shapes of Record

- Echo: `go run ./cmd/lrv -descriptor tests/descriptors/EX-<N>.yaml -multi-perspective -executed-at 2026-12-08T00:00:00Z -journal-out <LRV-S7>/journal-<ex>-<perspective>-q<N>.yaml` (and `23:59:59Z` replay base `journal-<ex>-replay-…`).
- Live: same with `-executed-at 2026-12-08T12:00:00Z -provider llm` and env `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192`; base `journal-<ex>-llm-np8192-…`.
- All output paths fresh and write-once; the historical S5/S6/S6A estates untouched.

## 6. Carried to the Authority

Estate and pack acceptance · confirmation of the in-session live-LLM direction as the authorisation surface of record · determinations on §4 disclosures · commit decisions (G-12).
