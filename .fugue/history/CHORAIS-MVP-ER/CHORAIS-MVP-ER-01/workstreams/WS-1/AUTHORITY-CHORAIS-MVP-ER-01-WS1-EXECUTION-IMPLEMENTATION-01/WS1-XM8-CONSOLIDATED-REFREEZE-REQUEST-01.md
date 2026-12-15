# WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Phase commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01 (§9.3)
Authority: figurativelycthulhu
Executor: Zed
Classification: Prepared re-freeze request — NOT executed; execution is a separate Authority decision
Date: 12 December 2026
Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f` (branch `main`), working tree carrying the authorised WS-1 modifications (dirty by design)

Purpose: per Phase-5 commission §9.3, present the complete proposed XM8 lockdown-manifest update arising from the WS-1 authorised pinned-surface modifications, together with the pre-existing stale entries requiring repair. **This request does not authorise or execute any manifest modification.** The manifest at `tests/fixtures/mvp/lockdown_manifest.json` is UNTOUCHED (stop-condition ST-11; AC-P5-17). Re-freeze execution remains reserved to the Authority.

Digests below were recomputed with `shasum -a 256` against the evidence tree on 2026-12-12 and reconcile exactly with `WS1-FREEZE-DIGEST-LEDGER.md`.

## A. WS-1 authorised modifications — proposed manifest re-pins

Each row is separately attributable to a distinct authorised change instrument; no intermediate digest is collapsed.

| # | File | Current manifest pin (original) | Proposed new pin (resulting) | Authorised change instrument |
|---|---|---|---|---|
| A1 | `chorais/execution/admission.py` | `94c5e01664e69aeef08d54099d5d249412471b666bf9d4be305a09a4a6a10d0c` | `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272` | I-3 (A-1 three-source version carrier, `94c5e016… → d66fdfa9…`) then I-11 (bounded provider-loader disposition, `d66fdfa9… → 1a8a8449…`) — chain of two separately recorded modifications; ledger I-3 and I-11 |
| A2 | `chord/bootstrap/run_chord.py` | `2feeb1559aff37c4a3fd8184dc9ed6161d0bcbcb070dd6e200223c49ae19de48` | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` | I-4 (A-2 bridge injection, `2feeb155… → 862e99cd…`) then Phase-4 sub-modification (authored `tool_denylist` tuple carriage, `862e99cd… → a0c85617…`); accepted by Phase-4 acceptance disposition §8; ledger I-4 |
| A3 | `chorais/scena/ast.py` | `19844e11ae24e312c701821ef38e65ae5331048035b460ebabf49012f9310fd2` | `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` | I-6 (execution-anchor materialisation at Locus B, including 6b scheduling-qualifier diagnostics) |
| A4 | `chorais/runtime/stage_executor.py` | `40355060e8830cbff2d152d92d970b62c6d1c145ba51ff0f3dcc1c503957f349` | `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` | I-7 (stage-executor execution-anchor carriage) |
| A5 | `chorais/runtime/context_builder.py` | `599f5b5f3716d7244abaa47e85c8342d684da7282b20591a67ff4ebe0a78fb53` | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` | I-10 (context-builder fidelity carriage; conditional 4b exercised) |
| A6 | `tests/golden/simple/runtime_result.json` | `0273406e2b30c9bc6f57e71b0489e8171161fffba6f52aeda7f0de4dee0e6193` | `983e689762bf8ac4bc81f016640ac3f39ea031a4a04f5dd38bcba598a169139d` | I-13 recorded batch (mandated 3b `runtime.stage.invocations_unexecuted` loudness; per-leaf attribution in `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` step (a)) |
| A7 | `tests/golden/multi_stage/runtime_result.json` | `2664f34f3309e683adbb381fb63c4ea981ee187876c213c4af26ecae35b3248a` | `1e7f84f0dbb80279f6b892d811acb1f835bd51c2c48cab9d338b13cfd4bd1adb` | I-13 recorded batch (step (a)) |
| A8 | `tests/golden/transitions/runtime_result.json` | `44cf6fbf979acf616c502d14dd45c903a36b436c05051471b7f744969adbb93b` | `d05903bf8ebb2bc46832fc9a5d4000b650c1790d46a6bc4169ab7999f74a0ffd` | I-13 recorded batch (step (a)) |
| A9 | `tests/golden/invocations/runtime_result.json` | `8002bdd6ed84bd55ec21d094117d4150a6f859b8775024bd5b9f11d9964eda21` | `f640da0773d45220b619cb93d91b70eeda46f1ff813584a3800ef744b2127b2f` | I-13 recorded batch (step (a)) |
| A10 | `tests/golden/governance/runtime_result.json` | `48388189094a70f0c8f109369d3364e568bed2d1b890fd78ccef8c92452d0d7d` | `117e618cbd2e7e9b2aa8bc9fa1fba70ca928f5de82d9a2f929050bfeac96ab76` | I-13 recorded batch (step (a)) |
| A11 | `tests/golden/expansions/runtime_result.json` | `a951285bc9f135c5bd7b96940c5e95125d773130c0d5bf939682e561f1e9be9d` | `db40bb56f6f92937a9f529c20206e1d289c086a092393aa94d792c5b379ed1e1` | I-13 recorded batch (step (a)) |

Recorded deviation (ledger I-8): `chord/ir/builder.py` is a Class-B surface listed for modification in the readiness package but was **not modified** — the 6b scheduling-qualifier diagnostics were implemented at Locus B (`chorais/scena/ast.py`, row A3). Its manifest entry enters this request only under §B as pre-existing-drift repair. This deviation is recorded in `WS1-PHASE5-RECORD.md` (D2/D6) as required.

## B. Pre-existing stale manifest entries — proposed re-pin as baseline repair

These entries were stale at WS-1 opening (opening verification §2). The on-disk files are UNCHANGED from their baseline digests (recomputed and verified on 2026-12-12). Repair of these pins is NOT a WS-1 authorised modification; it is proposed only as consolidation housekeeping within the same Authority re-freeze act.

| # | File | Stale manifest pin | Current on-disk (baseline digest, unchanged) | Disposition |
|---|---|---|---|---|
| B1 | `chorais/execution/node_executor.py` | `f0a6ced9e1662e06e9be21ce2d64d2f65b08e6c4bde2542ac3ab8bbcf28be540` | `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` | Stale at baseline; repair |
| B2 | `chord/emitter/common.py` | `c548a48c92b35169e75ad82ba26754cadcedc77d3a5ff62c89fd4a7d3d01f39c` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | Stale at baseline; repair |
| B3 | `chord/ir/builder.py` | `55d51be53e4669f0b5c9454765c8cd34c291c6d9db353449fca27efccc414d4b` | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` | Stale at baseline; repair; also Class-B surface — unmodified (I-8 deviation) |
| B4 | `chord/ir/effective_builder.py` | `ddcf2f1f6c39fafc50b3b33e08d5a861fde4262a20326719c749201ee0e24cca` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | Stale at baseline; repair |

## C. Attributability and preservation rules

1. **Separate attribution:** A1's two-hop chain (I-3, I-11) and A2's two-hop chain (I-4, Phase-4 sub-modification) remain individually attributable in `WS1-FREEZE-DIGEST-LEDGER.md`; the manifest update collapses only the final pin value, not the provenance.
2. **No retrospective attribution:** the §B entries are explicitly identified as stale at WS-1 opening; they are not attributed to any WS-1 change (AC-P5-14/§9.2 discipline).
3. **Non-pinned authorised artefacts:** the new modules `chorais/execution/plugin_manifest_loader.py` and `chorais/runtime/plugin_invocation_bridge.py` (permitted by the I-11 loader disposition and the A-2 bridge ruling respectively) are new files outside the XM8 pinned set and require no manifest entry. The non-pinned expectation updates recorded by `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` steps (b)–(f) (ensemble/onboarding `expected_canonical.json`, ecos_hello replay pins, x107/x10/x5410c/xm7 test expectations) are likewise outside the manifest and are excluded from this request.
4. **No silent additions:** no other manifest entry is proposed. Frozen API/vocabulary surfaces (`_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`, `chorais.runtime.__all__`, `provider_backed_tools.py` literals) were verified untouched after each pinned edit (SC-08) and require no re-freeze action.

## D. Supporting evidence

- Freeze ledger: `WS1-FREEZE-DIGEST-LEDGER.md` (I-3, I-4, I-6, I-7, I-10, I-11, I-13, I-8 deviation, §2 pre-existing drift).
- Fixture rewrite attribution: `WS1-I13-FIXTURE-REWRITE-RECORD-01.md`.
- Phase-4 disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01 §8 (I-4 correction accepted with freeze obligations outstanding).
- Regression baselines per change recorded in the ledger entries and in `WS1-PHASE5-RECORD.md` D5/D6 (unit suite 10,007 passed / 12 skipped / 0 failed at the evidence tree).

## E. Explicit non-execution statement

The Executor has NOT executed this re-freeze. `tests/fixtures/mvp/lockdown_manifest.json` remains byte-identical to its pre-WS-1 state. Execution of the proposed update is a separate Authority decision (Phase-5 commission §1, §14; stop conditions ST-11 adjacency). Upon Authority authorisation, the update is mechanical: replace the pin values for rows A1–A11 and B1–B4 with the digests stated above; no other manifest content changes.

## F. Request

The Executor requests an Authority determination to execute the consolidated re-freeze described in §A–§B, or to prescribe a different disposition. No self-execution will occur without that determination.

Authority: figurativelycthulhu
End of WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01
