# DACT1-D11: Deviations and Rollback Report

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01
**Executor:** Zed · **Authority:** figurativelycthulhu
**Status:** COMPLETE — no rollback required, no preservation or retirement failure occurred

---

## 1. Deviations from the literal commission sequence

### 1.1 D-ACT-3 executed before Phase A

The narrow retirement authorised by the governing disposition (§4: two generated `__pycache__` files, `.DS_Store`, `tmp-wsb5-preserve/`) was executed **before** Phase A preservation, as part of pre-execution estate hygiene, rather than after Phase B.

**Assessment:** No gate depends on D-ACT-3 being last. Its verification record (`WR-EXEC-D-ACT-3-NARROW-RETIREMENT-EXECUTION-RECORD-01.md` in the reconciliation directory) was produced at execution time with digests, dependency checks and the single-citation mapping for `tmp-wsb5-preserve` (ECOS-F Tranche-15 session-log L4268 — historical record left unrewritten). Gate DACT1-0 was subsequently run against the post-D-ACT-3 estate with zero anomalies. No evidence lost; sequencing deviation is disclosed, not material.

### 1.2 Disclosed 35th source entry — `WS3-COMMISSIONING-INPUTS`

The commission's headline scope reads "34 completed MVP commission directories" (§2.1). The WR-D2/WR-D3-locked population contains **35** directories: `WS3-COMMISSIONING-INPUTS` (1 file, W-G duplicated/superseded material).

**Assessment:** This was disclosed in the WR reconciliation and preserved in DACT1-D1 as an explicit 35th entry with retention class W-G, rather than silently resolved. The count question (34 vs 35) is preserved and remains an Authority-visible item. Preservation of this entry is conservative and reversible; the file remains in `.fugue/work/` (HOLD, cited by `active-tranche.md`). This deviation is a **count-disclosure matter, not a scope expansion** — no directory outside the WR-D2 estate entered the population.

### 1.3 Phase A execution-script defect (mid-run, corrected)

The initial run of `tools/phase-a-preserve.py` raised a `KeyError` (map row field `destination` vs `historical_path`) partway through execution. The defect was in the *reporting* layer, not the copy layer. The script was corrected and re-run; `shutil.copy2` is idempotent, so the re-run re-verified and completed all 396 copies.

**Assessment:** No partial, corrupted or missing copy resulted. Final state: 396/396 destination digests verified, 399 pre-existing destination records unmodified. Disclosed for completeness.

## 2. Retirement-scope determinations recorded during Phase B

These are not deviations but are recorded here for Authority visibility because they shaped the executed retirement population:

1. **`WS1-EXECUTION-IMPLEMENTATION-01` downgraded from candidate to HOLD.** Initial WR-D8 sampling suggested historical-only citations; full verification found a live working-path citation in `.fugue/programmes/INDEX.md` L228 ("full text preserved byte-faithful at `.fugue/work/…/COMMISSION.md`"). Under the Commission §11 mandatory safeguard it was reclassified HOLD FOR AUTHORITY. The 29 raw grep hits decomposed into 20 `__pycache__` bytecode caches (discounted), 8 live unit-test identifier citations (resolvable via the programme-history instrument) and the INDEX.md live path citation (governing).
2. **Five zero-path-citation populations held.** `WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01` (no programme-history instrument under its exact name; cited by INDEX.md, active-tranche.md, tranche-map.md), `WS3-B-JOIN-RESULT-BINDING-REALISATION-01` (broad live identifier citations incl. 3 live unit tests and docs matrices), `WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01`, `WS3-FCQR-CURRENCY-AND-PRESERVATION-01`, `WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01` (cited by the residual register and `tests/fixtures/mvp/lockdown_manifest.json`). Held conservatively; retirement would require citation-migration analysis beyond this commission's evidence.
3. **Retirement executed conservatively (9 of 10 candidates).** Commission §12 uses "MAY"; the executor elected to retire only fully-evidenced populations and hold the remainder, consistent with the governing disposition's control posture.

## 3. Rollback events

**None.** No preservation or retirement operation failed. No population required restoration. The recoverable safeguards existed but were not consumed:

- Git history at HEAD `919797ed` (pre-execution, all retired files tracked).
- `phase-b-retirement-source-snapshot-01.tar.gz` (post-verification recoverable snapshot).

## 4. Open items returned to the Authority

1. 25 HOLD populations' citation-migration determinations (DACT1-D8 §4).
2. The 34-vs-35 population-count question (`WS3-COMMISSIONING-INPUTS`, W-G).
3. D-ACT-2 cross-programme transfers (held pending owner authority, unchanged).
4. RC-WS4-6 continuing-necessity determination (Commission §8.4).

---

*End of DACT1-D11.*
