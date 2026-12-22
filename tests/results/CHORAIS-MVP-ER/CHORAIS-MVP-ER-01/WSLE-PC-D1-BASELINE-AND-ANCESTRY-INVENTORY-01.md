# WSLE-PC-D1 — Baseline, Ancestry, Scratch and Evidence-Source Inventory (PC-D1)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-02`
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** WS-LE
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Verification HEAD:** `ebbde6d9822c6351d27494a79ef1d13feac91408`

## 1. Baseline declaration

| Item | Value |
|---|---|
| Branch | `main` |
| HEAD (full) | `ebbde6d9822c6351d27494a79ef1d13feac91408` |
| HEAD subject | MVP-ER: WS-2 scope rebase assessment executed and returned |
| Pre-M1 rollback anchor | `46c7172a856a2e6133c808ad1ab22995e55713b9` |
| Anchor is ancestor of HEAD | VERIFIED (`git merge-base --is-ancestor` → yes) |
| Commits anchor→HEAD | 28 |
| LE-M4 / sweep-baseline commit | `6ca145a5` (ancestor of HEAD — verified) |
| LE-M5 execution commit | `15d0a2ce` (ancestor of HEAD — verified) |
| LE-M5 acceptance recording commit | `3b0873f3` |
| Tracked working tree | CLEAN (no tracked modifications) |
| Remote push | NONE (local commit only) |

## 2. Commit lineage anchor→HEAD (classified)

| Class | Commits |
|---|---|
| Pre-M1 preservation | `6cb3c86c` (governance appends), `175cd4d7` (return accepted) |
| LE-M1 computed indexing | `b9b27bf3` (implementation), `958433c7` (report), `450836fa` (acceptance) |
| LE-M2 immutable define | `82bf7e3f` (implementation), `da9c7ad8` (report) |
| LE-M3 iteration/with | `98595d68` (implementation), `f006f22b` (report), `53c85b47` (doc matrix), `5cfd7f6e` (acceptance) |
| LE-M4 Model A′ | `6ca145a5` (implementation + sweep baseline) |
| LE-M5 integration | `15d0a2ce` (final integration, full regression, corpus test) |
| Block-scope assessment | `97802724`, `1a8216b6` (R-32 evidence; no product change) |
| Chord future-language / CLE | `38945003`, `a507721c`, `4601ad89`, `1e14e5c3`, `132f86d9`, `0d31164a`, `b088ad28`, `a2f3b7f4`, `2fd56e79` (CLE-SR-01) — governance/context only |
| LE-M5 acceptance | `3b0873f3` |
| Records reconciliation | `61a14091` (Commission-02 executed) |
| WS-2 assessment | `e3feade3` (commission), `ebbde6d9` (executed + returned) — governance/results only |

Every commit is attributed to an issued and recorded Authority instrument. No unattributed commit exists in the lineage.

## 3. Evidence sources relied upon

| Source | Role |
|---|---|
| `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` | LE-M5 verification evidence; sweep raw totals (line 156: `3 failed, 11913 passed, 12 skipped, 400 subtests passed in 524.85s`); population-exact math (11,869 + 44 = 11,913) |
| `AUTHORITY-...-WSLE-M5-FINAL-ACCEPTANCE-AND-PRE-CLOSURE-PROGRESSION-01.md` (recorded at `3b0873f3`) | LE-M5 ACCEPTED GREEN WITH ATTRIBUTED QUALIFICATIONS; A6 gate release |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M1-PRESERVATION-ANCHOR-AND-FINAL-WORKSTREAM-PRESERVATION-REQUIREMENT-01.md` | Binding pre-closure preservation contract (§8 mandatory commission; §8 D-10/D-11 reuse policy; §9 comparison contract) |
| `AUTHORITY-...-WSLE-PRE-CLOSURE-...-COMMISSION-01.md` | Unissued historical draft (crosswalked in PC-D0/AC-01 evidence) |
| Commission-02 (this instrument, issued 2026-12-22) | Controlling execution instrument |
| `WSLE-PC-D0-COMMISSION-CROSSWALK-01.md` | Clause-level crosswalk COMMISSION-01 → COMMISSION-02 → pre-M1 §8 |

## 4. Pre-existing untracked scratch (preserved untouched — AC-11)

15 entries, byte-identical to the pre-commission inventory; none incorporated into any commit:

`BLOCK-FIXTURES/`, `WSLE-M3-FIXTURES/`, `WSLE-M5-FIXTURES/`,
`tests/fixtures/breakthrough/sky_blue.chord.txt`,
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-R2-FIX…`,
`tests/results/.../WS2-ALL-EV…`,
`tests/results/.../WS7-M6-FIX…` (×7 strays),
`tests/results/.../WSLE-M2-FI…`, `tests/results/.../WSLE-M4-FI…`

## 5. Stop-condition screen (pre-M1 §11)

None of the twelve stop conditions fired: HEAD attributed; tracked tree clean; no unintentional untracked inclusion; XM8 manifest integrity verified (PC-D3); no unexplained protected-surface discrepancy; M7 pin **values** unchanged (failures are the recorded attributed qualifications, not pin mutation); grammar/parser consistent and reconcile PASS (PC-D3); grammar epoch verified; predecessor acceptances present; FCQR/pause posture as standing; preservation commit will contain governance/results records only; rollback anchor recorded unambiguously (§1).

**PC-D1 disposition: GREEN.**
