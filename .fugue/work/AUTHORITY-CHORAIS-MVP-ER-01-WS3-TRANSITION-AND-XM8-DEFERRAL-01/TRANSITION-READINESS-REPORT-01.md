# TRANSITION-READINESS-REPORT-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01
Executor: Zed. Date: 2026-12-14. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

## Recommendation

**WS-3 TRANSITION READY.** All Executor actions directed by disposition §11 are complete or recorded, the
bounded corrective work (C1–C4) and the authorised three-value fingerprint correction are executed and
validated, and the interim XM8 integrity controls are established. WS-3 implementation itself requires a
separate commission.

## Verified facts

### Corrective execution (Option C, C1–C4)

- **C1** — `tests/golden/errors/ir_error.json` regenerated from the live exception (`ChordIRError`,
  "Duplicate scena stage name: transition"), `json.dumps(indent=2, sort_keys=True)` + trailing newline.
  New digest `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42`.
- **C2** — `tests/golden/errors/validation_error.json` regenerated from the live exception (`ChordIRError`,
  missing-assembly reference). New digest `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386`.
- **C3** — `tests/golden/errors/scena_validation_error.chord` created from the historically verified
  reserved-name fixture (`git show 187dcde0:tests/golden/errors/validation_error.chord`); byte-identical,
  digest `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` — exactly the frozen baseline
  digest still pinned in the manifest for `validation_error.chord`. Unmarked → sanity-positive.
- **C4** — dark-pipeline case list in `tests/mvp/test_xm7_full_system_validation.py` repointed:
  `("scena_validation_error.chord", ChordScenaValidationError)` added and
  `("validation_error.chord", ChordIRError)` corrected, per disposition §3 C4 and the permitted additional
  IR-layer dark case.

### Golden-test alignment — D3-analysis correction (disclosure)

**D3's C5 claim was WRONG.** D3 asserted that `test_validation_error_matches_golden` in
`tests/test_golden_errors.py` was companion-JSON-driven and would pass unchanged. Inspection at execution
time showed the `assertRaises(ChordScenaValidationError)` expectation is **code-level**, not companion-driven.
The test necessarily failed against the verified current IR-layer behaviour and required an explicit edit to
`assertRaises(ChordIRError)`. This edit is within the corrective scope (test-expectation alignment, not a
reclassification to make an incorrect expectation pass — the fixture's actual failure layer is IR, verified
in the blocker-evidence commission D1–D2 and adopted by the Authority's Option C). The now-unused
`ChordScenaValidationError` import in that file was left in place to avoid an unrelated edit; it is harmless.
This disclosure is recorded so the consolidated preservation package attributes the file correctly.

### Fingerprint correction (disposition §4)

Three stale values in `tests/fixtures/mvp/golden_artifact_fingerprints.json` corrected (surgical 3-line
edit, 2-space JSON schema preserved, original fingerprint evidence and attribution preserved):

| Entry | Corrected value |
|---|---|
| admission_conformance_report | `1ae4954005591fa4e259e2b38ae62cec251e60caddbdc346c20522b632d2d201` |
| admission_replay_log | `3eae3da676e6107d9650c8c358ab98318f10ee12d30acb840e8c4389052a9787` |
| runtime_result | `2b27aa1daaef5601451edc6f9569d816534e0894415a7cbeb866b4442de26be4` |

Values were **recomputed from `_project_artifacts()` at execution time** (never hand-copied) and matched the
D4 observation records exactly — the D5 §6 stop condition was clear. Resulting file digest
`9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f`, matching the D5 prospective
cross-check exactly.

### Validation results (all executed this session, canonical commands)

| Check | Command | Result |
|---|---|---|
| Targeted (golden, dark pipelines, fingerprints) | `pytest tests/test_golden_errors.py tests/mvp/test_xm7_full_system_validation.py::<dark+golden selections>` | **8 passed** |
| Chord sanity (wrapper) | `.venv/bin/python scripts/chord-sanity-all` | all green, repeat-stable |
| Chord sanity (canonical invocation) | `.venv/bin/python scripts/chord-sanity tests` | **106/106** (predicted 105→106: new unmarked C3 fixture) |
| Full unit regression | `pytest tests/unit -q` | **10,262 passed, 12 skipped, 0 failed** — exactly the accepted baseline (canonical command per C7A D9; `tests/cognition` collection caveat noted, `tests/` not swept wholesale) |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` | **9 failed, 3 passed, 394 subtests passed** — all 9 fully ledger-attributable, zero unexplained |
| Aggregate/C-7a/WS-4 conformance family | `pytest tests/unit/test_c7a_named_aggregate.py tests/unit/test_aggregate_strategy.py tests/unit/test_ws4_probe_conformance.py tests/unit/test_lst_level_s_timeout.py -q` | **123 passed** |

Lockdown failure-direction verified before citing digests (`actual != manifest`); the 9 failing subtests
reconcile one-to-one with Rows 1–9 of the interim ledger by exact path-and-digest (never by count).

### Recording artefacts produced

- Disposition recorded verbatim: `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md`
- Interim XM8 preservation ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`
- WS-3 commissioning inputs: `.fugue/work/WS3-COMMISSIONING-INPUTS/WS3-COMMISSIONING-INPUTS-01.md`
- Active-tranche updated: `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (dated section appended)
- Six-entry re-freeze suspension status: recorded in ledger and active-tranche; the six-entry act
  (AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01) **REMAINS SUSPENDED**; its verified
  digest entries and attribution chains are preserved (Population A superseding A1 digest per C-7a closure
  disposition §7; Population B unchanged).

## Acceptance-criteria mapping (disposition §10)

| AC | Requirement | Status |
|---|---|---|
| AC-01 | D1–D7 evidence accepted | SATISFIED — acceptance is the Authority's act (§2); recorded verbatim and treated as binding |
| AC-02 | Option C corrective scope recorded | SATISFIED — history record §3 verbatim; scope constraints in ledger and commissioning inputs |
| AC-03 | C1–C4 implemented within permitted surfaces | SATISFIED — four bounded changes plus the disclosed golden-test alignment edit; no excluded surface touched |
| AC-04 | IR and Scena validation failures independently evidenced | SATISFIED — IR fixtures fail at IR layer (`ChordIRError`); Scena validation independently tested via the new fixture and dark case |
| AC-05 | Three fingerprint corrections independently attributable | SATISFIED — exact three entries; recomputed values matched D4 records; original evidence preserved |
| AC-06 | No production runtime behaviour changes | SATISFIED — zero production-code modifications under this disposition; only tests/fixtures touched |
| AC-07 | Six-entry re-freeze remains suspended | SATISFIED — no re-freeze executed; suspension recorded |
| AC-08 | Interim XM8 ledger records every authorised mismatch | SATISFIED — 9 drift rows + 3 unpinned surfaces, full path/digest/origin/evidence fields |
| AC-09 | No unexplained drift accepted | SATISFIED — lockdown 9 failed subtests all reconcile exactly; zero unexplained |
| AC-10 | Lockdown validation remains active | SATISFIED — manifest untouched (`c29c6aeb…`, 397 entries); lockdown run and gate checklist in ledger |
| AC-11 | C-8a/C-8b mandatory WS-3 requirements | SATISFIED — verbatim populations in commissioning inputs §2–§3 |
| AC-12 | Existing future-concern ownership preserved | SATISFIED — ownership table preserved unchanged (C-7b FCQR Stream G; C-8a/C-8b WS-3; RC-FCP-1B FCQR Stream G; RC-I11-1/RC-P4-1 ECOS-J; tree-sitter editor tooling; Level-S participant work; aggregate-body invocation) |
| AC-13 | WS-3 receives no implicit implementation authority | SATISFIED — commissioning inputs marked PREPARATION ONLY; WS-3 NOT OPENED |
| AC-14 | Post-WS-3 consolidated re-freeze separately authorised | SATISFIED — destination recorded in ledger; §9.2 separate-act requirement preserved |
| AC-15 | WS-5 remains unopened | SATISFIED — WS-5 NOT OPENED anywhere in this execution |

## §11 Executor-action checklist

| Action | Status |
|---|---|
| Record disposition in programme history | DONE (verbatim) |
| Execute bounded C1–C4 corrections | DONE (incl. disclosed alignment edit) |
| Execute authorised three-value fingerprint correction | DONE (recomputed, D5-matched) |
| Run targeted and full regression validation | DONE (table above) |
| Establish interim XM8 preservation ledger | DONE |
| Record suspended six-entry re-freeze status | DONE |
| Update tranche sequencing and dependency records | DONE (active-tranche append) |
| Preserve all existing future-concern destinations | DONE (no ledger or FCQR rewrites; addendum discipline only) |
| Prepare WS-3 implementation commissioning inputs | DONE |
| Return a transition-readiness report | THIS DOCUMENT |

## Constraints honoured

- XM8 manifest unmodified (digest `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`, 397 entries).
- No production code modified; WS-3 implementation reserved to its separate commission.
- WS-1/WS-4 not reopened; RC-FCP-1B not closed; WS-5 not opened.
- No remote push; repository remains local-only.

## Remaining Authority decisions

1. **Issue the WS-3 commission** (commissioning inputs ready at `.fugue/work/WS3-COMMISSIONING-INPUTS/WS3-COMMISSIONING-INPUTS-01.md`).
2. **Post-WS-3 consolidated XM8 re-freeze act** (deferred; package to include aggregate-strategy A1–A4,
   D-REQ-1 B1–B2, C1–C2 companions, C3 membership 397→398, three fingerprint values, WS-3 changes, with
   per-population attribution).
3. Standing deferred decisions unchanged: C-7b, RC-FCP-1B (FCQR Stream G), tree-sitter alignment, D-REQ-1
   preservation recording absorbed into the consolidated package, RC-I11-1/RC-P4-1 (ECOS-J), WS-5.

## Executor statement

This report is evidence-cited throughout. Completion determination remains reserved to the Authority. The
Executor does not self-certify and does not open WS-3.
