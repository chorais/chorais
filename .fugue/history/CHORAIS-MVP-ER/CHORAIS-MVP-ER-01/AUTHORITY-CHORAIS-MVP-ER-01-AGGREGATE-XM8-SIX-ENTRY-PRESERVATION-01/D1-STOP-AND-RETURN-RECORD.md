# D1: Stop-and-Return Record

Authority act: AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01
Programme: CHORAIS-MVP-ER-01
Executor: Zed
Date: 2026-12-14
Disposition: **EXECUTION STOPPED AT §4.3 PRE-EXECUTION REGRESSION. RETURNED TO AUTHORITY PER ACT §8.**

This document is NOT the §7 execution record (`AGGREGATE-XM8-SIX-ENTRY-REFREEZE-EXECUTION-RECORD-01.md` is reserved for a successful execution).

---

## 1. Outcome Summary

The six-entry XM8 re-freeze was **NOT executed**. The pre-execution checklist §4.1 and §4.2 passed completely; §4.3 (regression verification) failed on two pre-existing test findings, each requiring a corrective surface outside the act's authorised six-entry scope. Per the act's failure conditions (§8: "A regression appears without attribution", "A fixture requires further re-baselining"), the Executor stopped and returned without modifying the manifest.

**No manifest modification was performed.** The pre-edit manifest is untouched and its digest is unchanged.

## 2. Pre-Execution Checklist Results

### §4.1 Authority and attribution — ALL PASS

| Check | Result |
|---|---|
| C-7a closure disposition recorded | PASS — `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md` |
| Aggregate-strategy implementation authority verified | PASS — RC-FCP-1 commission evidence (D1–D16) |
| Fixture-limitations corrective authority verified | PASS — fixture-limitations commission D1–D11; D-REQ-1 corrections authorised in commit `12ae3728` |
| D-REQ-1 source evidence verified | PASS — both re-authored golden fixtures on disk match the authorised resulting digests |
| Populations A and B separately attributed | PASS — A1–A4 (aggregate-strategy + C-7a), B1–B2 (fixture-limitations commission) |
| No unrelated modification included | PASS — six-entry scope only |

### §4.2 Digest verification — ALL PASS

All six on-disk SHA-256 digests recomputed and matched the authoritative resulting digests:

| ID | Surface | On-disk (verified = required resulting digest) | Current manifest value (pre-edit) |
|---|---|---|---|
| A1 | `chorais/runtime/runtime_loop.py` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` | `c8af6cd1…` (superseded aggregate-strategy digest) |
| A2 | `chord/ir/builder.py` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | `0a0dc79b…` |
| A3 | `chord/parser/ast.py` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | `d466f393…` |
| A4 | `chord/parser/generated/ChordParser.py` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` | `6345a102…` |
| B1 | `tests/golden/errors/ir_error.chord` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | `15f1e03b…` |
| B2 | `tests/golden/errors/validation_error.chord` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | `ac96e0bf…` |

Additional verification:

- Original manifest entries for A1–A4 match the RC-FCP-1 D14/D1-opening-baseline "original" column exactly.
- Pre-edit manifest digest: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` (matches the recorded baseline).
- Manifest membership: 397 entries, as required.
- Manifest is not self-pinned.
- No unattributed drift exists.

### §4.3 Regression verification — PARTIAL FAIL

| Check | Result |
|---|---|
| C-7a tests pass | PASS — 15/15 |
| Aggregate-strategy conformance passes | PASS — targeted suite 123 passed |
| Chord sanity passes | PASS — 105/105, both invocations (`.venv/bin/python scripts/chord-sanity-all` and `.venv/bin/python scripts/chord-sanity tests`), repeat-stable |
| Parser-negative fixtures remain invalid | PASS — negative-conformance family 23 passed |
| IR-negative and validation-negative fixtures produce expected failures | PASS — via sanity expected-failure mechanism |
| Relevant golden tests pass | **FAIL — two findings (below)** |
| Existing unit regression remains green | PASS — full `tests/unit` suite 10,262 passed / 12 skipped / 0 failed (recorded at HEAD `6708b89c`; not re-run) |

## 3. Blockers (§4.3 findings)

Both findings are **pre-existing relative to this act**: neither was introduced by any C-7a or aggregate-strategy change, and neither can be corrected within the six-entry scope (each would require modifying a surface outside the six manifest entries).

### Blocker 1 — Legacy dark-pipeline test subfail on `validation_error.chord`

- **Test:** `tests/mvp/test_xm7_full_system_validation.py::TestXM7DarkPipelines::test_dark_parse_ir_validation_errors`
- **Behaviour:** The legacy dark test expects `run_chord_source` to raise `ChordScenaValidationError` for `validation_error.chord`. The re-authored fixture (authorised under the fixture-limitations commission, commit `12ae3728`) actually raises `ChordIRError` via the `run_chord_source` dark ingestion pathway: `[chord.ir_error] Chorus 'Suite@1.0' references assembly 'Missing@1.0' (alias 'main') …`.
- **Attribution chain:** passes at `07f98492`; subfail appears exactly at `12ae3728` (the authorised fixture re-authoring); persists through `c6d2b17b` and HEAD `6708b89c`. Verified by worktree pytest runs against each commit.
- **L-2 seam:** The accepted sanity mechanism (`@expect_validation_error`, enforced via `IRValidator.validate_file` → `ChorusAssemblyReferenceError`) classifies this condition at the validation layer, while the `run_chord_source` dark pathway surfaces it at the IR layer. The fixture commission's D3/D4/D9 evidence is internally consistent; its acceptance scope did not include this `tests/mvp` dark suite, so the dark test was never re-baselined. The `ir_error.chord` dark subtest passes (expects and gets `ChordIRError`).
- **Not covered by the six-entry act:** the dark test file is not among the six entries; §8 prohibits any change exceeding the issued authority.

### Blocker 2 — Golden artifact fingerprint drift

- **Test:** `tests/mvp/test_xm7_full_system_validation.py::TestXM7GoldenFixtures::test_mvp_golden_fingerprints_match`
- **Behaviour:** AssertionError — actual `_project_artifacts()` keys begin with `admission_conformance_report` while the expected pin (`tests/fixtures/mvp/golden_artifact_fingerprints.json`, itself XM8-pinned) begins with `canonical_scena`.
- **Attribution chain:** fails at `c725cceb` (the RC-WS4-6 "lockdown fully green" preservation point), `07f98492`, `12ae3728`, `c6d2b17b`, and HEAD. Unrelated to the two error fixtures and long-standing.
- **Not covered by the six-entry act:** correcting it would require a seventh manifest entry (the fingerprint pin) or an adjacent authorised action.

## 4. Proposed Smallest Corrective Dispositions (for Authority determination)

1. **Blocker 1:** Re-baseline the legacy dark test's exception expectation for `validation_error.chord` (one line: `ChordScenaValidationError` → `ChordIRError`), accompanied by an authoritative L-2 layer-classification ruling for the `run_chord_source` dark-ingestion versus sanity (`IRValidator.validate_file`) seam — i.e. which layer owns assembly-reference failure when it is reached through ingestion rather than validation.
2. **Blocker 2:** Separate disposition of the long-standing fingerprint-pin drift, likely a stale `tests/fixtures/mvp/golden_artifact_fingerprints.json` pin. If treated as a re-pin, it is a seventh-entry/adjacent action requiring explicit Authority authorisation beyond the six-entry act.

Both dispositions are returned for Authority determination; nothing was implemented.

## 5. State Preserved for Resumption

- The verified six-entry digest table (§4.2 above) remains valid as of HEAD `6708b89c`; the working tree is clean apart from untracked governance records.
- The pre-edit manifest digest `c29c6aeb…` and membership 397 remain unchanged.
- Upon Authority determination of the two blockers (plus, if required, an amended act), the re-freeze can be executed directly against this verified baseline, followed by the §5 execution controls and §6 post-execution checklist.

## 6. Executor Statement

The Executor stopped at the first mandatory failing precondition rather than execute a re-freeze that would render XM8 lockdown green while leaving "relevant golden tests green" (§6) unsatisfied. Neither blocker was silently absorbed, auto-corrected, or re-pinned. Completion determination and any corrective authorisation remain reserved to the Authority.
