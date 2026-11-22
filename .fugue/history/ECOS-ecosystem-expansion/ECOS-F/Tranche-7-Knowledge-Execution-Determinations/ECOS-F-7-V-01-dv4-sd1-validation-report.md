# D-V4 — SD-1 Validation Report (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** VS-4 · **Posture:** disproof-seeking

## Challenge design

The SD-1 claim was challenged on its two focus axes — restart determinism and reproduction determinism — plus cross-provider equivalence, by executing the full 11-phase chain **four times** (not the certification's three): two independent filesystem runs (A and B) plus sqlite and postgres runs, all fresh validation roots, every phase a separate OS process.

## Results

| Run | Provider | Root | Outcome |
|---|---|---|---|
| A | filesystem | `/tmp/lattice-v01-fs-a` | 11/11 phases PASS |
| B | filesystem | `/tmp/lattice-v01-fs-b` | 11/11 phases PASS |
| C | sqlite | `/tmp/lattice-v01-sqlite` | 11/11 phases PASS |
| D | postgres | `/tmp/lattice-v01-pg` | 11/11 phases PASS (final verify disposes the store) |

Chain order held exactly: foundation-persist followed determination-verify; foundation-verify (population-mutating) preceded the query phases; postgres final `verify` disposed the store with no re-run.

## Restart determinism

- Every phase report: `pass: true`, `failed: 0`.
- Five compare phases across all four runs (enumerate, discovery, determination, foundation, query): **all PASS / all pairs AGREE** (`/tmp/lattice-v01-compare-{enum,disc,det,fnd,qry}.yaml`).

## Reproduction determinism

- **Run A vs Run B (same provider, independent roots, fresh processes):** identical enumeration counts, determination counts (5/5 candidates, 3/3 governance), foundation FD counts (5/5 triggers, 2/2 executions), and **byte-identical foundation record SHA-256s** — reproduction is deterministic across independent executions.
- **Cross-certification reproduction:** the four validation SHAs are byte-identical to the :7:5 certification values and the :7:3 recorded baselines — the certification evidence itself reproduces exactly.
- Foundation corpus determinism test (`TestFoundationCorpusConformance` second-execution byte-identity) executed green within the battery.

## Cross-provider equivalence

All four runs produce identical foundation estates after restart — FOUNDATION RESTART EQUIVALENCE: PASS with all pairs AGREE (fs↔fs, fs↔sqlite, fs↔postgres, sqlite↔postgres).

## Verdict

**NO MATERIAL RESTART OR REPRODUCTION DIVERGENCE FOUND.** SD-1 claim REPRODUCED and strengthened (four runs vs the certification's three).
