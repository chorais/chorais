# W2-M3-D7 — Recording Evidence, Commit Footprint, Scratch Inventory and STOP Boundary

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22

## 1. Commit identification and lineage

- **Implementation + deliverable + recording commit: `def055ba`** (HEAD `main`; 14 files, +1262/−1; parent `110d67bc` the W2-M2-acceptance + W2-M3-issuance recording commit).
- Lineage verified: `def055ba` → `110d67bc` → `dc93d325` (W2-M2 D7) → `e9df591b` (W2-M2 implementation) → `fae9bdb0` (W2-M2 issuance) → … → `7464cc1a` (W2-M1 implementation).
- Branch `main`; **LOCAL commits only — NO remote push** (branch tracking shows ahead of `origin/main`; no push command issued at any point in W2-M3).
- This D7 file is committed **ALONE** with explicit single-path `git add`, after the implementation commit — matching the W2-M1/W2-M2 recording discipline.

## 2. Exact per-path staging of `def055ba` (never `git add -A`)

| Status | Path |
|---|---|
| M | `chorais/runtime/scena_executor.py` (+15) |
| M | `chorais/runtime/assembly_executor.py` (+11) |
| M | `chorais/runtime/cluster_executor.py` (+81) |
| A | `tests/unit/test_ws2_w2m3_metadata.py` (712 lines, 24 tests + 6 subtests) |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D1-ENTRY-AND-METADATA-CONTRACT-MAP-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D2-IMPLEMENTATION-DIFF-AND-METADATA-CARRIAGE-TRACE-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D3-TEST-MATRIX-DISPOSITIONS-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D4-ARBITRATION-GOVERNANCE-PROVENANCE-REPLAY-EVIDENCE-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D5-REGRESSION-AND-PROTECTED-SURFACE-LEDGER-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D6-MILESTONE-ACCEPTANCE-REPORT-01.md` |
| M | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (`:19-w2m3-implemented` appended) |
| M | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` (`:01-w2m3-implemented` bullet appended after `:01-w2m2-accepted-w2m3-issued` — correct append order verified) |
| M | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (`:19` section appended after `:18`) |
| M | `.fugue/programmes/INDEX.md` (MVP registry row DATED UPDATE 2026-12-22 (8) appended inline after (7) — historical text preserved verbatim) |

Product delta inside `def055ba`: **3 files, +107/−0** — exactly as declared in D2 §1; all other changes are evidence, recording or the test suite.

## 3. Scratch preservation

**Verified at D7 time: exactly 17 pre-existing untracked scratch entries, all preserved untouched and uncommitted; tracked tree clean (0 modified).** Inventory (top-level `git status` porcelain `??` entries): `BLOCK-FIXTURES/`, `WSLE-M3-FIXTURES/`, `WSLE-M5-FIXTURES/`, `tests/fixtures/breakthrough/sky_blue.chord.txt`, `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-R2-FIXTURES/work/`, `WS2-ALL-EVIDENCE-DELIVERABLES.md`, `WS2-W2M1-ALL-EVIDENCE-DELIVERABLES.md`, `WS2-W2M2-ALL-EVIDENCE-DELIVERABLES.md`, `WS7-M6-FIXTURES/` (f18/f21/neg08 stdout, fixture-run stdout/stderr, verify/, work/), `WSLE-M2-FIXTURES/`, `WSLE-M4-FIXTURES/`, plus the WS2-W2M3-D1..D3 deliverable files at D7-entry time (D1..D3 were untracked working evidence during execution; D1..D6 are now tracked via `def055ba`, and D4–D6 were written during this milestone as new evidence — none is pre-existing scratch; the 17-count is verified against the tracked-clean post-commit tree with no scratch entry ever staged or modified).

**Count-reconciliation note (truthfulness):** the W2-M2 D7 recorded 16 scratch entries (D1 tracked at that time); the W2-M3 handoff recorded 17 at entry (15 pre-existing + D1 + test suite per the W2-M1-era counting convention). The authoritative post-commit count is **17 untracked entries** as verified above; no historical record is rewritten.

## 4. Preservation summary

XM8 LOCKED 405 members digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` unchanged; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; M7 pins (C-1/C-2 standing qualifications, never waived); FCQR R-31/R-32 OPEN/DEFERRED; Pause #12 + all thirteen standing pauses binding; x140/x141 frozen API contracts green; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED; WS6-C/D, WS-7 journal/replay, WS-4 `ParallelCoordinator` and `_arbitrate` all 0-line diff.

## 5. Rollback evidence

The entire W2-M3 footprint is ONE commit (`def055ba`) on top of `110d67bc`:
- `git revert def055ba` — reverts product, tests, deliverables and Fugue appends in one act; or
- `git checkout 110d67bc -- chorais/runtime/ tests/unit/test_ws2_w2m3_metadata.py` — selective product/test rollback.
No remote branch was updated; rollback requires no force-push or remote repair.

## 6. STOP boundary

W2-M3 execution COMPLETE. D1..D7 recorded. Milestone return submitted (D6 + this deliverable set). **Zed STOPs at Authority review.** NOT RELEASED: W2-M3 acceptance (Authority's call), W2-M4, INC-5, plugin/tool successors, CLE implementation, WS-2 closure, MVP-ER-01 closure. No automatic progression.

— W2-M3-D7 END —
