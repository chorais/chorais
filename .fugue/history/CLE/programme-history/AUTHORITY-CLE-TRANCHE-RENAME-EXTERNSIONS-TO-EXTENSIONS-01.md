# AUTHORITY-CLE-TRANCHE-RENAME-EXTERNSIONS-TO-EXTENSIONS-01

**Instrument type:** Authority act — recording-return acceptance + authorised tranche rename
**Tranche:** CHORD-LANGUAGE-EXTERNSIONS → **CHORD-LANGUAGE-EXTENSIONS** (identifier key `CLE` unchanged)
**Authority:** `figurativelycthulhu`
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Supersedes:** the opening-time literal-spelling instruction ("preserve the exact supplied tranche spelling `EXTERNSIONS`; do not silently rename either") in AUTHORITY-CLE-FUGUE-TRANCHE-OPENING-ADDENDUM-01 §1 — superseded **by explicit authorisation**, not silently.
**Verbatim instruments unaffected:** AUTHORITY-CLE-FUGUE-TRANCHE-OPENING-ADDENDUM-01.md and AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-RATIFICATION-01.md in this directory remain verbatim recordings; their historical `EXTERNSIONS` spelling is retained as evidence of what was said at the time and is superseded by this instrument. Digest-protected corpus copies under `context/` and their sources under `tests/results/CHORAIS-CHORD/` are likewise unchanged (byte-identity discipline).

---

## Recorded verbatim — Authority direction (2026-12-22)

> Authority Review: CLE Ratification and MVP Programme Status
>
> Disposition: GREEN / ACCEPT RECORDING RETURN
>
> Zed's return confirms that the CLE architectural ratification has been recorded and that the programme remains correctly separated from implementation.
>
> 1. CLE status confirmed
>
> | Property | Status |
> |---|---|
> | Tranche | CHORD-LANGUAGE-EXTERNSIONS |
> | Identifier | CLE |
> | Architecture | RATIFIED |
> | Programme | OPEN |
> | Implementation | NOT STARTED |
> | Scheduling | Uncommitted |
> | Final recording commit | b088ad28 |
>
> All nine recording instructions are reported complete.
>
> The Fugue agent-skill execution model is correctly recognised, and the previous CLI-related qualification has been superseded.
>
> I recommend accepting the recording return without further CLE work at this stage.
>
> 2. MVP programme assessment
>
> The programme status check reveals an important position.
>
> Most of the commissioned MVP work is complete, and no implementation slice is currently executing.
>
> However, the MVP programme itself is not fully closed.
>
> Closed workstreams: WS-1, WS-3, WS-4, WS-5, WS-6, WS-7 — these retain their existing qualifications and successor concerns.
>
> Outstanding work: WS-2 never commissioned; WS-8 through WS-11 not started; LE-M5 verification complete with acceptance pending; R-32 assessment complete with Authority acceptance pending; WS-LE preservation reserved, unexecuted; WS-LE closure pending.
>
> The distinction between completed implementation, accepted evidence and formally closed workstreams remains important.
>
> 3. Recommended next Authority sequence
>
> First: LE-M5 acceptance (evidence reportedly complete: 28/28 acceptance checks GREEN, 11,913 tests passed, three attributed preservation failures, no unexplained drift) — the next action should be the formal LE-M5 acceptance disposition.
>
> Second: WS-LE pre-closure preservation — execute the mandatory reconciliation against rollback anchor `46c7172a`. This remains a separate, required commission.
>
> Third: WS-LE closure — once preservation is accepted, issue the formal closure instrument.
>
> Fourth: R-32 — review and disposition the completed block-scope assessment independently. Its outcome can then inform future CLE implementation without delaying WS-LE closure unnecessarily.
>
> 4. Programme-record discrepancies
>
> Zed correctly preserved several outstanding recording issues rather than silently modifying unrelated governance records: stale WS-LE status in the MVP tranche map; stale MVP registry row; Authority instruments referenced by commit SHA rather than programme-history location; missing CLE refresh-log entry. These should be assigned to a separate, narrowly scoped MVP/Fugue records-reconciliation activity. They should not be corrected through CLE language implementation.
>
> 5. Strategic position
>
> Chord's future architecture is now formally established, while the existing MVP implementation programme is approaching its remaining acceptance and closure decisions. Preserve CLE as an open architectural programme; finish WS-LE's outstanding obligations; resolve the remaining MVP governance decisions; progress ECOS, DX and GOV according to their own priorities; introduce CLE enhancements only when their requirements naturally mature.
>
> Recommendation: GREEN / ACCEPT CLE RATIFICATION RECORDING. NEXT PRIORITY: Complete LE-M5 acceptance and WS-LE preservation/closure. No CLE implementation should be released. The programme should remain OPEN / DESIGNED / RATIFIED / NOT STARTED.
>
> The ONLY change is to rename from CHORD-LANGUAGE-EXTERNSIONS to CHORD-LANGUAGE-EXTENSIONS - remove the misspelling of EXTENSIONS - this is authorised.
>
> Authority: figurativelycthulhu

---

## Executor application record (Zed, 2026-12-22)

**Tranche identity after this act:** `CHORD-LANGUAGE-EXTENSIONS` (identifier key `CLE` unchanged; programme CHORD-FUTURE-LANGUAGE-EVOLUTION unchanged; posture OPEN / DESIGNED / RATIFIED / NOT STARTED unchanged; implementation NOT STARTED unchanged).

**Changes executed under this authorisation:**
1. Directory rename (`git mv`, history preserved): `.fugue/history/CLE/CHORD-LANGUAGE-EXTERNSIONS/` → `.fugue/history/CLE/CHORD-LANGUAGE-EXTENSIONS/`; `tests/results/CLE/CHORD-LANGUAGE-EXTERNSIONS/` → `tests/results/CLE/CHORD-LANGUAGE-EXTENSIONS/`.
2. Tranche-name spelling updated `CHORD-LANGUAGE-EXTERNSIONS` → `CHORD-LANGUAGE-EXTENSIONS` in all living/operational CLE records: state domain (`.fugue/state/cle/active-tranche.md`, `tranche-map.md`, `tranche-decor.md`, `tranche-open-report.md`), tranche history records (`session-log.md`, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`, `CONTEXT-INDEX-01.md`, `CLE-PROGRAMME-CROSSWALK-01.md`, `CLE-SLICE-REGISTER-01.md`, `CLE-PRESERVATION-EVIDENCE-01.md`), programme registry row (`.fugue/programmes/INDEX.md`), and results pointer README.
3. Historical "spelling `EXTERNSIONS` preserved / never renamed" clauses rewritten to record this authorised rename; dated rename annotations added to affected records; a dated rename entry added to `session-log.md` (charter of record).

**Deliberately NOT changed:**
- The two verbatim recorded instruments in this directory (historical `EXTERNSIONS` spelling retained as evidence; superseded by this instrument).
- Digest-protected corpus copies (`context/` 20 files, byte-identity with `tests/results/CHORAIS-CHORD/` sources preserved); the two corpus sources that mention the opening-time spelling (charter §97–98 historical note; return-proposal status annotation) retain it as historical record.
- Programme key `CLE`, state domain `.fugue/state/cle/`, ratified posture, slice register contents, all §11 pins and preservation restrictions.

**No implementation, grammar, runtime, NATOS, blueprint or certified-surface change.** Local commit only; no remote push. STOP at Authority review.
