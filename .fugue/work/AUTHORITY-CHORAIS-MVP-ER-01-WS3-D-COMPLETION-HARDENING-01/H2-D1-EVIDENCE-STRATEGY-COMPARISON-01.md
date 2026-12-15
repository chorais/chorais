# H2-D1 — Evidence Strategy Comparison

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §2 (Evidence Architecture), §2 decision rule
Executor: Zed
Date: 2026-12-15
Status: RECORDED — decision taken within existing authority

## 1. Options assessed

| Aspect | H2-A composed conformance suite | H2-B integrated execution journey |
|---|---|---|
| Mechanism | Single pytest invocation of the existing WS3-D acceptance families (fixture corpus, scena-output realisation, memory/absence, SQLite D3, CLI parity H3) | One dedicated test module driving three real CLI subprocess executions (chord run ×2, chorais ×1) across a shared isolated SQLite store |
| Coverage breadth | High — every accepted WS3-D family retains its individual identity | Narrow by design — one complete capability chain |
| Failure attribution | Per-test, per-family | Per-phase (A/B/C) with phase-scoped assertions |
| Runtime fidelity | Mixed (in-process and subprocess, per family) | Actual Chord source → actual CLI binaries → canonical runtime → real System Probe subprocess |
| Cost | ~26 s (family run) | ~3.1 s (journey module) + ~6 s wheel build per session |
| Reproducibility | Existing suites already repeatable | Isolated tmp SQLite store per run; probe wheel rebuilt per session; no fixed paths |

## 2. Decision

BOTH, per the Authority's stated preference (§2: "The Authority prefers a
two-part approach"), at the smallest combination that satisfies the decision
rule:

1. **H2-A (composed)**: the accepted WS3-D families already exist and are
   green; invoking them together requires no new machinery and preserves
   individual failure attribution (IE-16 at suite level). A single command
   is recorded in H2-D3.
2. **H2-B (integrated)**: breadth alone cannot demonstrate that persistence,
   retrieval, transformation, governance and output *work together across a
   real process boundary*. The journey module
   `tests/unit/test_ws3d_integrated_journey_h2.py` provides exactly one
   directly observable end-to-end demonstration (H2-G2), at ~3 s cost.

## 3. Rejected alternatives

- Journey-only: loses per-family failure attribution; the existing WS3-D
  acceptance families (MEM/ABS/OUT/OB/CLI-PARITY) would lose their executable
  home.
- Composed-only: every acceptance claim would be COMPOSED/COMPONENT evidence;
  H2-G2 ("at least one complete journey crosses an independent process
  boundary") could not be met.
- Journey with mocked memory or in-process `run_chord_source()` calls:
  prohibited by §5 ("shall not substitute mocked memory or direct Python
  invocation for the required runtime pathway"). Not used.

## 4. Decision rule satisfaction

| Rule criterion | Satisfaction |
|---|---|
| Complete acceptance coverage | Families cover MEM/ABS/OUT/OB/CLI-PARITY; journey covers IE-01..11, 14–16 directly |
| Reproducibility | Both run from a clean environment (fresh wheel, fresh tmp stores) |
| Independent failure attribution | Per-test in families; per-phase in journey |
| Actual runtime execution | Journey uses real CLI binaries and real probe subprocesses |
| Reasonable execution cost | ~35 s combined family+journey; ~6 min for the full unit regression |
