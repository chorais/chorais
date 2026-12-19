# WS6D-D7 XM8 and Stale-Pin Consolidated Preservation Proposal 01

| Field | Value |
| --- | --- |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Workstream / Phase | WS-6 / WS6-D |
| Milestone | D7, Live Conformance, Final Regression and Preservation |
| Authority | figurativelycthulhu |
| Executor | Zed |
| Governing instrument | AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D7-LIVE-CONFORMANCE-REGRESSION-AND-PRESERVATION-ACCEPTANCE-CHECKLIST-01 (§10, §12, §13) |
| Repository HEAD at proposal | `7ec24557d560b91ed480b88388622e3f85219c91` (clean tracked tree) |
| Status | PROPOSAL ONLY — no manifest modification, no test-pin correction, no re-freeze executed |

---

## 1. Starting and Current Manifest Posture

| Anchor | Verified value |
| --- | --- |
| Manifest path | `tests/fixtures/mvp/lockdown_manifest.json` |
| Manifest SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` |
| Membership | 399 |
| Version | X.M.8 |
| Status | LOCKED |
| Rebaseline marker | 22 |
| Locked surfaces | 8 |

The manifest digest above was recomputed at D7 opening and again at proposal
time. **The manifest is unchanged.** No re-freeze, membership addition or pin
update has been executed under D7 authority.

## 2. Independent Full-Membership Recompute (§10.2)

Every one of the 399 manifest members was independently re-hashed from the
working tree at HEAD `7ec24557…`:

| Result | Count |
| --- | --- |
| Members recomputed | 399 |
| Byte-identical to pin | 384 |
| Drifted (pinned ≠ actual) | 15 |
| Missing from tree | 0 |

**Zero unexplained drift.** All 15 discrepancies reconcile 1:1 to entries in
`WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` (entries D1-1, D2L1-*, D2L2-*,
D2L3-*, D2L4-*, D4A-1, D4B-1..3, D5-1, D6-1..5), each previously accepted at
the corresponding Authority checkpoint.

## 3. Fifteen-Lockdown Reconciliation (§10.2)

XM8 lockdown evidence at D7: `tests/mvp/test_xm8_lockdown.py` — **3 passed /
15 attributed subfailures / 390 subtests**, identical to the D6-close posture.
Per-surface reconciliation (pinned = manifest value; actual = working-tree
digest recomputed at D7):

| # | Surface | Pinned (manifest) | Actual (working tree) | Attribution ledger chain |
| --- | --- | --- | --- | --- |
| 1 | `chorais/runtime/stage_executor.py` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | D1-1 → D2L3-4 → D2L4-2 → D4A-1 → D4B-1 → D5-1 → D6-1 |
| 2 | `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | D6-2 (newly drifted at D6) |
| 3 | `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | D6-3 (newly drifted at D6) |
| 4 | `chorais/runtime/runtime_classes.py` | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` | `a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63` | D2L4-1 |
| 5 | `chorais/scena/ast.py` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | `47fe7b6c3845897ac97ae0012fe07e76b87e8aa6a9bc3f6ab1b9d531dd00cf8c` | D2L3-5 → D2L4-3 |
| 6 | `chord/emitter/common.py` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | `7af9cf0a61316429d36286c1c15d846b3118a53d33f6fbb6050e3867f4f8954b` | D2L2-3 |
| 7 | `chord/ir/builder.py` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | `64f965e074d4cfacdc4ea3770084b3904da0835a85141bb2abc198939eace7e9` | D2L1-1 → D2L2-1 → D2L3-1 → D2L4-4 |
| 8 | `chord/ir/effective_builder.py` | `65b7096ed064a3fe18070f74bacb1a1289cf4fbc48bbb14dd200e64b915f4c81` | `6caa0aebc7e6c5d929f9957027ff89f92880fcedd2c8e80b7729a6552d7d947a` | D2L3-6 → D2L4-7 |
| 9 | `chord/ir/types.py` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | `21d153daaf07393eafbbf2750563ce28f9ddc3738a5458e35ba36c31a5a1b887` | D2L1-2 → D2L2-2 → D2L3-2 → D2L4-5 |
| 10 | `chord/ir/validator.py` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | `937e9a69c1eaf4b711bd0da8b02ef3e4d75ea80060281e093778c9edb9589f88` | D2L1-3 → D2L3-3 → D2L4-6 |
| 11 | `chord/parser/ast.py` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | `8c32aa37e02f2c16c4cc5f66084b1dd80f4032d02d890f81d58db43672848d03` | D2L1-4 |
| 12 | `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | `0d43493ad26f2b099fb6c53e4c8b8b78293fd204b1e8ec9fc9cd3758f9c62ded` | D2L1-5 (authorised consolidated parser regeneration) |
| 13 | `chord/parser/generated/ChordParser.py` | `720f11771d061b3709317ccd43bcc3e00ab9fb8a6eb1c1f04beb5a1e1bbaae21` | `e6add18766ff5594db5a1aad47f4d72a25fec5505fb8676539c9a93c966cc2bf` | D2L1-6 (as above) |
| 14 | `chord/parser/generated/ChordVisitor.py` | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` | `63e0300392c4863e1723848e921f549b9e3acabff1932a886246ae7891d06002` | D2L1-7 (as above) |
| 15 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d` | `81af2b5eb30538e620d50523bfa51ca4eb4e5cf27187d2d64e59bacc2998578c` | D2L3-7 → D2L4-8 (fingerprint moves PROVEN by digest inversion at D2-L3/L4) |

Every entry's final working-tree digest equals the "post-close" digest recorded
in its ledger entry. No surface drifted after its milestone-close value; no
unexplained discrepancy exists.

## 4. Four Stale M7 Pin Reconciliations (§12)

The M7 exempt-surface test
(`tests/unit/test_ws6c_m7_fix_native_format_correction.py`,
`TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`,
`_BASELINE_DIGESTS`) pins seven surfaces. At D7 close, three pins still match
byte-identically and four are stale:

### 4.1 Stale pins (test pin → current working-tree digest)

| # | Surface | Test pin (stale) | Actual at D7 | Attribution |
| --- | --- | --- | --- | --- |
| S-1 | `chorais/runtime/stage_executor.py` | `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` (D2-L4 close) | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | D4A-1 → D4B-1 → D5-1 → D6-1 (all checkpoint-accepted) |
| S-2 | `chorais/runtime/accepted_output_journal.py` | `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` (pre-D1 baseline) | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | D4B-3 → D6-5 (incl. accepted D6 write-boundary isolation correction, Q-D6-3) |
| S-3 | `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` (post-M7 baseline) | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | D6-2 |
| S-4 | `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` (post-M7 baseline) | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | D6-3 |

### 4.2 Conformant pins (verified, no action needed)

| Surface | Pin = actual |
| --- | --- |
| `chorais/providers/ollama_llm.py` | `2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5` ✓ |
| `chorais/runtime/structured_consumption.py` | `2e010eb140030c926289a76d953bd87c66c34012c18a21614e8411025befd0d6` ✓ |
| `chorais/runtime/parallel_coordinator.py` | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` ✓ |
| `chorais/runtime/persona_executor.py` (amendment assertion) | `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` ✓ |

### 4.3 Failure note

The M7 test asserts the pin dict in declaration order and fails fast on the
first stale entry, so a single run surfaces only S-1's assertion
(see `/tmp/d7_full_suite.log`, `1 failed, 11400 passed, 12 skipped`). All four
stale values were independently verified above; the suite-level failure count
(1) understates the stale population (4) and this section is the complete
reconciliation.

## 5. Six Membership Candidate Assessments (§11)

Each candidate: full path, complete SHA-256 at D7 close, manifest status,
load-bearing status, frozen/certified status, proposed action, regression
implications, and the Authority decision required. **None is currently a
manifest member; all six digests were recomputed independently at D7.**

### C-1 `chorais/runtime/expression_evaluator.py`

| Property | Value |
| --- | --- |
| SHA-256 | `abd9c23cf045fb4c083172de249433e3a8a71926f4cc924f9d9f2e34d00b2f41` |
| Manifest member | No |
| Load-bearing | Yes — D2-L3 expression evaluation and type safety; exercised by D2-L3 suite (batch A) |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | Adds 1 to membership; future edits require interim-ledger attribution and lockdown failure recording, matching WS6-D discipline already applied |
| Authority decision required | APPROVE ADDITION |

### C-2 `chorais/runtime/uses_resolution.py`

| Property | Value |
| --- | --- |
| SHA-256 | `387b563e89ff533df0f97fadb872593fbe0b9ae3dfddf2cb32e123a68dde7a09` |
| Manifest member | No |
| Load-bearing | Yes — D2-L2 predicate-filtered uses resolution; exercised by D2-L2 suite (batch A) |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | As C-1 |
| Authority decision required | APPROVE ADDITION |

### C-3 `chorais/runtime/candidate_selection.py`

| Property | Value |
| --- | --- |
| SHA-256 | `28228fcafe2ebb705f28c06f4389bd6831a4bc044269a86dd6606f5104f56d81` |
| Manifest member | No |
| Load-bearing | Yes — D3 Candidate Selection Process (CSP) execution; exercised by D3 suite (batch A) |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | As C-1 |
| Authority decision required | APPROVE ADDITION |

### C-4 `chorais/runtime/cce_adapter.py`

| Property | Value |
| --- | --- |
| SHA-256 | `17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3` (= ledger D4B-2 value; unchanged since D4b close) |
| Manifest member | No |
| Load-bearing | Yes — sole invocation boundary to the byte-identical CCE engine (`e0ce4ec9…`); exercised by D4b suite (batch A) and live D7L02 |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | As C-1; the adapter was designated a D7 membership candidate at D4b acceptance |
| Authority decision required | APPROVE ADDITION |

### C-5 `chorais/runtime/accepted_output_journal.py`

| Property | Value |
| --- | --- |
| SHA-256 | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` (= ledger D6-5 value) |
| Manifest member | No (already M7 test-pinned — see §4 S-2) |
| Load-bearing | Yes — collective-outcome journal, `CollectiveOutcomeRecord` integrity and replay boundary; exercised by EMR journal/replay suites and RP-01..RP-08 |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | As C-1; if added, the M7 test pin (S-2) remains valid but duplicates the manifest pin — recommend retaining both for independent detection |
| Authority decision required | APPROVE ADDITION |

### C-6 `chorais/runtime/institutional_provenance.py`

| Property | Value |
| --- | --- |
| SHA-256 | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` (= ledger D6-4 value; NEW at D6) |
| Manifest member | No |
| Load-bearing | Yes — source-of-origin provenance chain builder/validator/tracer (D6-ORIGIN01..12); exercised by D6 suite (batch A) and live PROV-D01..10 |
| Frozen/certified | No |
| Proposed action | ADD to manifest (new member) |
| Regression implications | As C-1 |
| Authority decision required | APPROVE ADDITION |

## 6. Proposed Manifest Diff (NOT EXECUTED)

If the Authority approves §3 re-pins and §5 additions:

1. **Re-pin (15 updates, membership unchanged per update):** replace the
   pinned digest with the §3 "Actual" value for surfaces 1–15.
2. **Add (6 new members):** append §5 C-1..C-6 with their recorded digests.
3. **Resulting membership: 399 → 405** (conditional calculation only; not an
   authorised change).
4. Resulting manifest SHA-256 cannot be precomputed without executing the
   diff; it SHALL be recomputed and recorded at re-freeze execution.
5. Proposed test-pin diff: update `_BASELINE_DIGESTS` in
   `tests/unit/test_ws6c_m7_fix_native_format_correction.py` for S-1..S-4 to
   the §4.1 "Actual" values, with dated attribution comments mirroring the
   ledger chain. No other test content changes. **No stale-pin correction has
   been executed** — this is the smallest authorised correction, reserved to
   the Authority (§12).

## 7. Regression Evidence Base

| Population | Result |
| --- | --- |
| Batch A — D1/D2-L1..L5/D3/D4a/D4b/D5/D6 suites (11 files) | 452 passed |
| Batch B — WS6-A/B/C collective surfaces (7 files) | 189 passed |
| Batch C — WS-3 binding/joins, WS-4 coordination, WS5-A/B/C, EMR journal/replay, Chord sanity (17 files) | 396 passed, 1 warning (pre-existing WS5B deprecation-format warning, unrelated) |
| Batch D — M7 exempt surface + XM8 lockdown | 25 passed, 16 failed (1 stale M7 pin + 15 attributed XM8 subfailures) |
| Batch E — relevant MVP/e2e slice (Scena invocation runtime, chord execution/compilation) | 11 passed, 6 warnings |
| **Targeted integration total (§9.1)** | **1073 passed / 16 attributed preservation failures** |
| Complete unit suite (`tests/unit -q -p no:warnings`, §9.2, once) | **11,400 passed / 12 skipped / 1 failed (stale M7 pin S-1) / 373 subtests, 476.38s** |
| Unexplained drift | Zero |

## 8. Historical Preservation Plan

1. The D7-close digests in §3/§5 are recorded in this proposal and remain
   valid only while the working tree stays at HEAD `7ec24557…` plus the
   D7 records commit; re-freeze execution SHALL recompute all affected
   digests immediately before manifest modification.
2. The interim drift ledger
   (`WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md`, entries D1-1..D6-5) remains
   the authoritative attribution history and SHALL NOT be rewritten; re-freeze
   execution SHALL append a D7 closing entry, not edit prior entries.
3. Failed-batch evidence (`WS6D-D7-LIVE-BATCH-01-FAILED-RUN-0{1,2,4}-EVIDENCE-01.json`)
   and run-4 runner provenance are preserved alongside the accepted run-5
   evidence; preservation of failed evidence is not superseded by later
   correction.
4. Known recorded failures (15 XM8 subfailures, stale M7 pin S-1) remain
   recorded failures until a separate re-freeze instrument executes; they are
   not reclassified as passing tests by this proposal.

## 9. Exact Authority Decisions Requested

| # | Decision |
| --- | --- |
| DEC-1 | APPROVE the 15-surface re-pin schedule (§3 actual values → manifest) |
| DEC-2 | APPROVE / REJECT each of the six membership additions C-1..C-6 individually (§5) |
| DEC-3 | APPROVE the four stale M7 test-pin corrections S-1..S-4 (§4.1 → §6.5 values) |
| DEC-4 | AUTHORISE the re-freeze execution instrument (separate from D7), including recomputation and recording of the resulting manifest SHA-256 and membership (399 → 405 if all additions approved) |
| DEC-5 | CONFIRM retention of the M7 pin layer for surfaces that become XM8 members (C-5), or direct its reduction |

No modification to the manifest, the M7 test pins, or any protected surface is
executed under D7 authority.

---

*End of WS6D-D7-XM8-AND-STALE-PIN-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md.*
