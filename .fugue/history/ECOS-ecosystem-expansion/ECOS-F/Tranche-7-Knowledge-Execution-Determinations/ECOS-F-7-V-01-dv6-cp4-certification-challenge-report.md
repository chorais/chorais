# D-V6 — CP-4 Certification Challenge Report (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** VS-1 · **Posture:** reproduction challenge; certification determinations treated as claims, not evidence

## Component-by-component challenge

| Component | Independent challenge executed | Result |
|---|---|---|
| CP4-C1 Knowledge execution realised | Fresh battery; live CLI smokes through the production dispatch (`foundation` sqlite + filesystem; `assess` ×2) — real `cmd/lattice` processes, no test harness | REPRODUCED |
| CP4-C2 Determination correctness | Determination corpus legs in fresh battery (11.9s incl. provider legs); SD-1 determination-verify 5/5 candidates + 3/3 governance records across 4 runs; determination-compare PASS | REPRODUCED |
| CP4-C3 Trust consumption | Fresh greps (32 cache/memo hits — all comments); tri-phase no-cache tests green in both packages; live smoke trust fields identical fs/sqlite; restart-stable via 4-run chains | REPRODUCED |
| CP4-C4 Governance boundary | Zero-grant grep fresh (0 in assessment); live idempotence probe (no collision on assess re-run); single-implementation-point read of `cmd/lattice/main.go:83-118`; FD-only persistence in evolution confirmed | REPRODUCED |
| CP4-C5 CP-1/CP-2/CP-3 revalidation | Fresh battery: build/vet PASS, 21 packages ok, registergen empty diff, behaviourgen 0 orphans | REPRODUCED |
| CP4-C6 Provider & restart | 4 × 11-phase chains; five compare phases across 4 runs all AGREE; foundation SHAs byte-identical cross-run and to :7:3/:7:5 | REPRODUCED (strengthened: 4 runs vs certification's 3) |
| CP4-C7 Evolution candidates | Foundation chain phases fresh; **live re-execution collision probe** — foundation re-run failed closed `ET-1 persist: record already exists` (exit 1), exactly the certified fail-closed posture | REPRODUCED |
| CP4-C8 Repository truth | Fresh bidirectional truth inspection (D-V2): shadow search 3 benign hits identical to certification; doc-only search none; file↔test pairing complete | REPRODUCED |

## Disproof attempts that failed to disprove

1. Shuffle-ordered test runs ×2 (ordering divergence) — no divergence.
2. Fourth SD-1 run (determinism beyond certification's evidence) — byte-identical.
3. Live assess re-execution (seeking hidden persistence) — idempotent, nothing persisted.
4. Cache/memo sweep (seeking executable memoisation) — comments only.
5. Collision re-probe (seeking lenient re-execution) — fail-closed, exit 1.
6. Cross-provider live smoke SHA comparison — byte-identical FD record.

## Certification-report reconciliation

Where certification cited artefacts (e.g. `/tmp/lattice-cp4-cert-*` roots, `/tmp/lattice-cp4-cert-compare.yaml`), validation reproduced equivalents at fresh validation roots (`/tmp/lattice-v01-*`) with identical outcomes — certification evidence was never accepted on trust.

## Verdict

**NO MATERIAL CERTIFICATION ERROR FOUND.** All eight CP4 component claims REPRODUCED; two components (C6, C4) hold evidence beyond what certification recorded.
