# WS6-D XM8 Consolidated Re-freeze — Preservation Execution Report 01

| Field | Value |
| --- | --- |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Workstream / Phase | WS-6 / WS6-D |
| Authority | figurativelycthulhu |
| Executor | Zed |
| Governing instrument | AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-CONSOLIDATED-REFREEZE-AND-STALE-PIN-PRESERVATION-AUTHORITY-01 (DEC-1..DEC-5), under WS6-D D7 Final Authority Checkpoint Disposition (GREEN) |
| Executed at HEAD | `f667d322` (D7 disposition + preservation instrument recorded verbatim; parent `b06ff398` — the Executor hash-record commit named in instrument §2) |
| Classification | One controlled preservation cycle, preservation-only, zero behavioural change |
| Status | EXECUTED — final preservation acceptance Authority-reserved |

---

## PRES-D01: Pre-Execution Verification Record (PRES-C01..C16)

| Gate | Verification | Result |
| --- | --- | --- |
| C01 | Authority instrument recorded verbatim (commit `f667d322`) | PASS |
| C02 | HEAD `f667d322` attributed (parent `b06ff398`; lineage `7ec24557` → `57f973da` → `b06ff398` → `f667d322`); working tree clean before edit | PASS |
| C03 | Starting XM8 SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` exact | PASS |
| C04 | Starting membership exactly 399 | PASS |
| C05 | Manifest status `locked` (X.M.8) | PASS |
| C06 | Fifteen existing-member targets identified; all 15 manifest pins matched proposal §3 "Pinned" values exactly | PASS |
| C07 | Fifteen resulting digests independently recomputed and matched proposal §3 "Actual" values — ALL 15 MATCH | PASS |
| C08 | Six candidate digests independently recomputed and matched DEC-2 values — ALL 6 MATCH | PASS |
| C09 | Six candidates confirmed absent from existing membership | PASS |
| C10 | Four stale M7 pin values verified present in the test file and all four actual file digests matched DEC-3 values | PASS |
| C11 | Interim drift ledger fully reconciled (D1-1..D6-5, proposal §2, verified at D7 and re-cited in the closing entry) | PASS |
| C12 | Zero unexplained drift (D7 full-membership recompute; re-confirmed pre-edit) | PASS |
| C13 | CCE engine `cognition/consensus/engine.py` `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f` BYTE-IDENTICAL | PASS |
| C14 | No unrelated protected-surface change required or made | PASS |
| C15 | Recoverable pre-edit snapshot prepared (`/tmp/pres_snapshot/` copies of both editable files; git history independently recoverable) | PASS |
| C16 | Exact proposed diffs prepared and verified (manifest: 15 value replacements + 6 appended members + 1 additive rebaseline freeze block; test: 4 digest values + 4 attribution comments) | PASS |

**PRES-C01..C16: 16/16 PASS before any edit.** Stop conditions §12: none triggered.

## PRES-D02: Fifteen-Entry XM8 Re-pin Execution Report (DEC-1)

Exactly fifteen existing manifest entries re-pinned to the independently recomputed working-tree digests; every `from` value matched the pre-edit pin and every `to` value matched the accepted proposal. Full from/to table recorded in the drift-ledger closing entry (P-01..P-15). `git diff` vs pre-edit HEAD confirms: 15 modified entries, 0 removed, 0 unexpected changes. P-15 re-pins the manifest ENTRY for the already-accepted golden fixture; the golden fixture file itself was NOT modified.

## PRES-D03: Six-Member XM8 Admission Report (DEC-2)

Exactly six members added, appended to the `files` dict per prior-admission precedent (`chorais/admission_security_gate.py` pattern), all individually approved under DEC-2:

| Candidate | Admitted digest | Rationale (instrument §4) |
| --- | --- | --- |
| `chorais/runtime/expression_evaluator.py` | `abd9c23cf045fb4c083172de249433e3a8a71926f4cc924f9d9f2e34d00b2f41` | Typed expression evaluation / type safety (accepted D2) |
| `chorais/runtime/uses_resolution.py` | `387b563e89ff533df0f97fadb872593fbe0b9ae3dfddf2cb32e123a68dde7a09` | Predicate-filtered discovery (load-bearing WS6-D) |
| `chorais/runtime/candidate_selection.py` | `28228fcafe2ebb705f28c06f4389bd6831a4bc044269a86dd6606f5104f56d81` | Candidate Selection Process execution boundary |
| `chorais/runtime/cce_adapter.py` | `17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3` | Sole boundary to the byte-identical CCE engine |
| `chorais/runtime/accepted_output_journal.py` | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | Collective-outcome integrity and replay boundary; M7 pin RETAINED (DEC-5) |
| `chorais/runtime/institutional_provenance.py` | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` | Source-of-origin provenance contract (accepted D6) |

No additional members, no removals, no behavioural changes to admitted members.

## PRES-D04: Four-Entry M7 Test-Pin Correction Report (DEC-3)

In `tests/unit/test_ws6c_m7_fix_native_format_correction.py::_BASELINE_DIGESTS` (assertion `TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`), exactly four stale values corrected, each preceded by a concise dated attribution comment citing this instrument and the relevant ledger chains (S-1 D4A-1→D4B-1→D5-1→D6-1; S-2 D4B-3→D6-5; S-3 D6-2; S-4 D6-3). No assertion removed, no digest equality weakened, no exemptions added, no test-discovery change, no unrelated fixture change. The three remaining conformant pins and the CCE-engine pin are untouched. Independently verified through the targeted M7 test (below).

## PRES-D05: Final XM8 Manifest and SHA-256

| Anchor | Value |
| --- | --- |
| Manifest path | `tests/fixtures/mvp/lockdown_manifest.json` |
| Pre-freeze SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` |
| **Final SHA-256** | **`43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`** |
| Final membership | **405** (399 + 6) |
| Version / Status | X.M.8 / locked |
| locked_surfaces / epochs | Unchanged (8 keys; no epoch advancement) |
| Schema | Unchanged — one additive `rebaseline.ws6d_xm8_consolidated_refreeze_01` block (date, authority, old_digest, re_pinned 15×{from,to}, added 6×digest, membership string, freeze_note), mirroring the `consolidated_ws3_refreeze` precedent |
| Diff population | Exactly 15 modified entries + 6 added entries + 1 additive rebaseline block; 0 removed; every other byte unchanged (byte-stable serializer verified before edit) |

## PRES-D06: XM8 Lockdown and Targeted Regression Evidence (§10 mandatory population)

Command: `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py tests/unit/test_ws6c_m7_fix_native_format_correction.py tests/mvp/test_xm7_full_system_validation.py tests/mvp/test_xm7_documentation_examples.py tests/unit/test_chord_sanity_negative_conformance.py tests/unit/test_emr_accepted_output_journal.py tests/unit/test_emr_replay_reuse.py -q -p no:warnings` (log `/tmp/pres_validation.log`)

| Population | Result |
| --- | --- |
| **Aggregate** | **107 passed / 429 subtests passed / 0 failed (14.95 s)** |
| XM8 lockdown (`test_xm8_lockdown.py`) | Fully green — all 405 members verified against working tree; version/status/locked_surfaces assertions pass |
| M7 exempt-surface regression (`test_ws6c_m7_fix_native_format_correction.py`) | Fully green — all 8 pins verified incl. 4 corrections; persona-executor amendment assertion passes |
| XM7 golden-fingerprint validation (`test_xm7_full_system_validation.py`) | Green (P-15 re-pin validated) |
| XM7 documentation examples (`test_xm7_documentation_examples.py`) | Green |
| Chord sanity (`test_chord_sanity_negative_conformance.py`) | Green |
| EMR journal / EMR replay-reuse | Green |
| Manifest integrity validation | Covered by the lockdown manifest test |

The previously recorded 15 XM8 lockdown subfailures and the stale M7 pin failure are RESOLVED BY EXECUTION of this freeze — closed as recorded-failure dispositions, not relabelled; the historical ledger rows recording them remain unchanged.

**Full unit suite: NOT rerun** (preservation-only commission, instrument §10; no behavioural source change occurred — a behavioural change would have triggered stop-and-return).

## PRES-D07: Historical Preservation and Interim Ledger Closure

- Interim drift ledger `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` received an additive CLOSING ENTRY (55 insertions, 0 deletions — verified via `git diff --stat`): authority instrument, pre-freeze digest, final digest, the 15 re-pins (full from/to), the 6 additions, the 4 test-pin corrections, final membership 405, validation results, remaining qualifications. No historical row rewritten or deleted.
- The manifest's own additive `rebaseline.ws6d_xm8_consolidated_refreeze_01` block records the freeze with the pre-freeze digest preserved; all 22 prior rebaseline keys unchanged (verified structurally).
- Original D7 live evidence, failed-run evidence, regression artifacts, all prior Authority dispositions, RQ-1..RQ-7 and existing concern statuses preserved unchanged.
- Pre-edit snapshots preserved at `/tmp/pres_snapshot/`; git history independently recoverable from `f667d322`.
- Rollback anchor `5fd43c4d` intact; no remote push.

## Post-Preservation Acceptance (PRES-A01..A16)

| Gate | Required result | Evidence | Result |
| --- | --- | --- | --- |
| A01 | Exactly fifteen existing entries re-pinned | Structural diff: 15 changed / 0 removed / 0 unexpected | PASS |
| A02 | Exactly six members added | Structural diff: 6 added (DEC-2 set exactly) | PASS |
| A03 | Membership equals 405 | Independent count | PASS |
| A04 | Manifest schema unchanged | Top-level keys, locked_surfaces, prior 22 rebaseline keys unchanged; additive block matches precedent | PASS |
| A05 | Manifest status remains LOCKED | `status: locked`, X.M.8 | PASS |
| A06 | Final manifest SHA-256 independently computed | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | PASS |
| A07 | XM8 lockdown fully green | 405/405 members verified, 0 subtest failures | PASS |
| A08 | Four stale M7 pin corrections verified | Corrections present; M7 test green | PASS |
| A09 | M7 exempt-surface regression green | Included in aggregate run | PASS |
| A10 | Golden-fingerprint validation green | XM7 full-system + documentation suites green | PASS |
| A11 | Chord sanity green | Included in aggregate run | PASS |
| A12 | Relevant targeted preservation tests green | EMR journal + replay-reuse + manifest integrity green | PASS |
| A13 | CCE engine remains byte-identical | `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f` | PASS |
| A14 | Zero unexplained drift | Independent post-freeze recompute: 405 members, 405 identical, 0 drifted, 0 missing | PASS |
| A15 | Interim ledger closed additively | 55 insertions / 0 deletions | PASS |
| A16 | Historical evidence preserved unchanged | All prior records untouched | PASS |

**PRES-A01..A16: 16/16 PASS.**

## PRES-D08: Final Preservation Acceptance Recommendation

The WS6-D consolidated preservation cycle executed exactly within the authorised population: 15 re-pins (DEC-1), 6 individually approved admissions (DEC-2, membership 399 → 405), 4 stale M7 test-pin corrections (DEC-3), one controlled cycle (DEC-4) with all pre- and post-conditions green, and the M7 pin layer retained (DEC-5). Zero behavioural change; zero stop conditions; zero unexplained drift; the CCE engine, Registry and grammar surfaces untouched.

**Recommendation:** the 405-member manifest at SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` is the final WS6-D preservation baseline and is submitted for final Authority preservation acceptance. RQ-6 is discharged by this execution subject to that acceptance. RQ-1..RQ-5 and RQ-7 remain recorded. WS6-D and WS-6 closure remain Authority-reserved; no remote push.

---

*End of WS6D-XM8-CONSOLIDATED-REFREEZE-PRESERVATION-EXECUTION-REPORT-01.md.*
