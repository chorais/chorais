# WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01

⚠️ **DRAFT — NOT ISSUED — NOT EXECUTED.**

⚠️ This document is an Executor-prepared **draft of a prospective Authority act**. It is not an issued instrument. It carries no authority. Nothing in it has been executed. `tests/fixtures/mvp/lockdown_manifest.json` remains byte-identical to its pre-WS-1 state. Only `figurativelycthulhu` may issue and execute the act this draft describes. Prepared per Commission deliverable D4 of AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-ASSESSMENT-01.

---

## [DRAFT] AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-EXECUTION-01

**Authority Ruling: Consolidated XM8 Re-freeze Execution (WS-1)**

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Classification: Consolidated lockdown-manifest re-freeze act
Status: DRAFT FOR AUTHORITY ISSUE — CONTENT BELOW IS PROPOSED, NOT ENACTED
Basis: WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md; WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md (determination: READY FOR REFREEZE with conditions)

### 1. Determination [PROPOSED]

The Authority authorises execution of the consolidated XM8 re-freeze described in `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` §A–§B, validated by `WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md`.

### 2. Authorised manifest update [PROPOSED — mechanical, exhaustive]

The sole authorised change is the replacement of exactly 15 pin values in `tests/fixtures/mvp/lockdown_manifest.json` (SC-07 path). No other manifest content may change.

**A-group (WS-1 authorised modifications):**

| # | File | Old pin → New pin |
|---|---|---|
| A1 | `chorais/execution/admission.py` | `94c5e01664e69aeef08d54099d5d249412471b666bf9d4be305a09a4a6a10d0c` → `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272` |
| A2 | `chord/bootstrap/run_chord.py` | `2feeb1559aff37c4a3fd8184dc9ed6161d0bcbcb070dd6e200223c49ae19de48` → `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` |
| A3 | `chorais/scena/ast.py` | `19844e11ae24e312c701821ef38e65ae5331048035b460ebabf49012f9310fd2` → `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` |
| A4 | `chorais/runtime/stage_executor.py` | `40355060e8830cbff2d152d92d970b62c6d1c145ba51ff0f3dcc1c503957f349` → `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` |
| A5 | `chorais/runtime/context_builder.py` | `599f5b5f3716d7244abaa47e85c8342d684da7282b20591a67ff4ebe0a78fb53` → `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` |
| A6 | `tests/golden/simple/runtime_result.json` | `0273406e2b30c9bc6f57e71b0489e8171161fffba6f52aeda7f0de4dee0e6193` → `983e689762bf8ac4bc81f016640ac3f39ea031a4a04f5dd38bcba598a169139d` |
| A7 | `tests/golden/multi_stage/runtime_result.json` | `2664f34f3309e683adbb381fb63c4ea981ee187876c213c4af26ecae35b3248a` → `1e7f84f0dbb80279f6b892d811acb1f835bd51c2c48cab9d338b13cfd4bd1adb` |
| A8 | `tests/golden/transitions/runtime_result.json` | `44cf6fbf979acf616c502d14dd45c903a36b436c05051471b7f744969adbb93b` → `d05903bf8ebb2bc46832fc9a5d4000b650c1790d46a6bc4169ab7999f74a0ffd` |
| A9 | `tests/golden/invocations/runtime_result.json` | `8002bdd6ed84bd55ec21d094117d4150a6f859b8775024bd5b9f11d9964eda21` → `f640da0773d45220b619cb93d91b70eeda46f1ff813584a3800ef744b2127b2f` |
| A10 | `tests/golden/governance/runtime_result.json` | `48388189094a70f0c8f109369d3364e568bed2d1b890fd78ccef8c92452d0d7d` → `117e618cbd2e7e9b2aa8bc9fa1fba70ca928f5de82d9a2f929050bfeac96ab76` |
| A11 | `tests/golden/expansions/runtime_result.json` | `a951285bc9f135c5bd7b96940c5e95125d773130c0d5bf939682e561f1e9be9d` → `db40bb56f6f92937a9f529c20206e1d289c086a092393aa94d792c5b379ed1e1` |

**B-group (pre-existing stale entries — baseline repair, no WS-1 attribution):**

| # | File | Old pin → New pin |
|---|---|---|
| B1 | `chorais/execution/node_executor.py` | `f0a6ced9e1662e06e9be21ce2d64d2f65b08e6c4bde2542ac3ab8bbcf28be540` → `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` |
| B2 | `chord/emitter/common.py` | `c548a48c92b35169e75ad82ba26754cadcedc77d3a5ff62c89fd4a7d3d01f39c` → `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` |
| B3 | `chord/ir/builder.py` | `55d51be53e4669f0b5c9454765c8cd34c291c6d9db353449fca27efccc414d4b` → `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` |
| B4 | `chord/ir/effective_builder.py` | `ddcf2f1f6c39fafc50b3b33e08d5a861fde4262a20326719c749201ee0e24cca` → `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` |

### 3. Attributability [PROPOSED]

A1 and A2 are two-hop chains (I-3→I-11 and I-4→Phase-4 sub-modification respectively); the manifest collapses only the final pin value — the intermediate digests and instruments remain recorded in `WS1-FREEZE-DIGEST-LEDGER.md` and are separately attributable. B1–B4 remain identified as stale-at-opening baseline repair, not WS-1 modifications.

### 4. Conditions [PROPOSED]

1. Execution is mechanical: the 15 pin replacements above and nothing else.
2. The X710 golden re-baseline (`WS1-X710-REBASELINE-RECORD-01.md`, recommendation REBASELINE AUTHORISED) is NOT included in this act; it is not manifest-related and must be authorised and recorded separately.
3. Immediately post-execution, `tests/mvp/test_xm8_lockdown.py` must be fully green (0 failed subtests); any residual failure is an unauthorised manifest edit and triggers ST-11 referral.
4. The post-execution manifest digest shall be recorded in `WS1-FREEZE-DIGEST-LEDGER.md`.
5. No standing pause is lifted by this act; the R-17-6 ledger is unaffected.

### 5. Execution instruction [PROPOSED]

Upon issue, the Executor shall: (a) apply the 15 pin replacements; (b) re-run `tests/mvp/test_xm8_lockdown.py` and confirm zero failed subtests; (c) record the resulting manifest digest and green evidence in the ledger; (d) report completion to the Authority. The Executor shall not treat this draft as authorisation until the issued instrument is recorded.

---

**End of draft content. Nothing above is issued or executed.**

Prepared by: Zed (Executor)
Draft date: 12 December 2026
Validation basis: WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md (READY FOR REFREEZE, 4 conditions)
End of WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01
