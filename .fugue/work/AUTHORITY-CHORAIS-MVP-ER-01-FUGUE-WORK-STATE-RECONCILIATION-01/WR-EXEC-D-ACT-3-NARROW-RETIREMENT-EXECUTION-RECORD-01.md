# WR-EXEC-D-ACT-3: Narrow Retirement Execution Record

Governing disposition: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-DISPOSITION-01 (§4)
Date: 2026-12-15
Executor: Zed
Git HEAD at execution: 919797ed

## 1. Removal population (exactly as authorised)

| # | Item | Class | Removal method | Recoverability |
|---|------|-------|----------------|----------------|
| 1 | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/probes/__pycache__/ws3d_ob_cli_probe.cpython-312.pyc` | W-H (regenerable bytecode) | `rm` | Regenerable from `probes/ws3d_ob_cli_probe.py` |
| 2 | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/probes/__pycache__/ws3d_p1p2_probe.cpython-312.pyc` | W-H (regenerable bytecode) | `rm` | Regenerable from `probes/ws3d_p1p2_probe.py` |
| 3 | `.fugue/work/.DS_Store` | W-H (macOS artefact) | `rm` | Not tracked; gitignored (`*.DS_Store`, .gitignore:37) |
| 4 | `.fugue/work/tmp-wsb5-preserve/` (contains `propagate.py`) | W-H (ECOS-owned helper; WS-B-5 PRESERVED 2026-12-04) | `git rm` | Git-tracked; recoverable from commit history |

No other file or directory was retired.

## 2. Pre-removal digest evidence (recomputed 2026-12-15)

| Item | SHA-256 | Bytes |
|------|---------|-------|
| ws3d_ob_cli_probe.cpython-312.pyc | `4eefcef9a8ae449c8ff7b9623997c92168660f771c32265bf4aa2647b394d7d9` | 14866 |
| ws3d_p1p2_probe.cpython-312.pyc | `b8dcd91b24a2a839be6ff8a13c688b74e02cb4a36741fbce1b2d981bb08ded3e` | 7749 |
| .DS_Store | `d1d35a1e1ef1b2a2d7ae2ab0a04e120b904a6b2ef957a9d38c34025a116d552a` | 49156 |
| tmp-wsb5-preserve/propagate.py | `b7a89c2ad3ece6cd549839d9fc8132405b19c83fdc0ed662e2b3a7ece770dea7` | 11569 |

Note: the two `__pycache__` files were excluded from the WR-D2 inventory by design (W-H, no evidence value); the digests above are their final-state record. `.DS_Store` appears in WR-D2 root listing (`93472da5…` at WR-D2 generation) and had not changed materially since — its final digest is recorded above.

## 3. Dependency verification

- `__pycache__` ×2: zero citations (WR-D8 contains no reference); regenerable bytecode; excluded from WR-D2.
- `.DS_Store`: zero citations; no governance or evidence value (WR-D4 §W-H).
- `tmp-wsb5-preserve`: exactly one citation, confirmed by WR-D8 and by direct grep:

> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-15-Understanding-Realisation/session-log.md` (L4268): "chorais propagation script `tmp-wsb5-preserve/propagate.py` captured with the estate and retained as a propagation record."

**Single-citation mapping preserved.** The citing record is an immutable historical session log; it is NOT rewritten (Commission §6 reference-integrity rules). Its citation remains resolvable as a historical narrative reference: the script's content is recoverable from git history at `propagate.py` (digest `b7a89c2a…` above), and the ECOS-F:13 WS-B-5 preservation it supported was executed and PRESERVED 2026-12-04, independently of this working copy.

No unexpected dependency appeared; no stop condition (disposition §4) was triggered.

## 4. Sequencing note

D-ACT-3 was executed before D-ACT-1 Phase A so that the preserved population contains no `__pycache__` artefacts and retirement attributions remain clean. Consequently the D-ACT-1 Gate DACT1-0 baseline check, which initially flagged the two excluded bytecode files (WR-D2 excluded them by design), becomes clean after this record.

## 5. Result

D-ACT-3 NARROW RETIREMENT: EXECUTED — 4 items removed, zero dependencies violated, zero unexplained drift.
