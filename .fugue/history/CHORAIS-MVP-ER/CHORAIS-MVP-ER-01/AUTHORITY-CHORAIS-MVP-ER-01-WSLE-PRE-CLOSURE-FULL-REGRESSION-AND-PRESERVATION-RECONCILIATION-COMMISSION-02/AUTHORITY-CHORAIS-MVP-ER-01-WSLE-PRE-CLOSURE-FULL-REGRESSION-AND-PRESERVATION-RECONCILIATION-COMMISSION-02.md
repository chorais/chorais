# AUTHORITY COMMISSION — WS-LE PRE-CLOSURE FULL REGRESSION AND PRESERVATION RECONCILIATION

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-02`  
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-LE`  
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast)  
**Status:** ISSUED 2026-12-22 (recorded verbatim at execution) / PRESERVATION AND EVIDENCE ONLY / NO CLOSURE AUTHORITY  
**Disposition:** AUTHORISE MANDATORY PRE-CLOSURE PRESERVATION; RETURN FOR SEPARATE ACCEPTANCE AND CLOSURE DECISION

## 1. Mandate and controlling records

LE-M5 is **ACCEPTED GREEN WITH ATTRIBUTED QUALIFICATIONS**, recorded under `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-ACCEPTANCE-AND-PRE-CLOSURE-PROGRESSION-01` at commit `3b0873f3`. The pre-M1 preservation anchor is **`46c7172a856a2e6133c808ad1ab22995e55713b9`**. The mandatory preservation gate was reserved in the original pre-M1 instrument and was not executed by LE-M5 acceptance or the WS-2 scope-rebase assessment.

Before executing, compare the previously prepared unissued `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01.md`, the pre-M1 preservation requirement, the LE-M5 acceptance instrument and this commission. Prepare a clause-level obligation crosswalk. **No required preservation test, rollback comparison, source protection or acceptance gate may be weakened.** This commission is the proposed single controlling execution instrument upon Authority issuance; the earlier draft remains historical and unissued. If a material conflict cannot be resolved without changing the scope, STOP and return it for Authority.

The current authoritative language baseline comprises accepted LE-M0..M4 semantics and LE-M5 integration evidence: computed indexing; immutable `define`; bounded `for each`; persona-scoped `with`; Model A′ authored ERROR-stage reachability and normative `on_error`, including failed-but-complete terminal classification. Existing valid `on_error` files must remain executable without rewriting. Preserve WS-7 canonical errors, governance refusal precedence, accepted-output attribution, journal integrity and zero-call recorded replay.

## 2. Entry inventory and ancestry

Record exact current HEAD, branch, commit ancestry from the anchor, acceptance/verification commits, all intervening product/fixture/test/governance changes, tracked-tree status and pre-existing untracked scratch. The LE-M5 full-unit sweep baseline was reported as `6ca145a5`, population **11,869 existing + 44 language fixtures = 11,913 passed, 3 failed, 12 skipped, 400 subtests**, with **AC01..AC28 28/28 GREEN**, G18/D16/I10 fixture corpus (44 scenarios), 196-entry manifest and CF/CFM checks PASS. These figures are evidence to verify, not a substitute for executing the preservation gate.

The three LE-M5 sweep failures were attributed to **M7 exempt-surface digest**, **persona M7 pin**, and **DS18 stale XM8 manifest constant**. Carry them as failures with accepted attribution, not as passing tests. Recheck whether any additional failures or unexplained drift have arisen since the sweep.

## 3. Required preservation work

**P-01 — Anchor-to-final diff.** Reconcile all accepted changes since `46c7172a...` across Chord grammar/generated parser, AST, FileIR/EffectiveIR, lowering, evaluator, Canonical Scena, runtime and certified surfaces. For each changed protected file record path, before/after digest, source milestone, Authority acceptance and whether change is intentional. Distinguish accepted additive carriage from unexplained changes.

**P-02 — Pin and governance integrity.** Verify XM8/X.M.8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, LOCKED; parser pins `8602cb31`, `ab94d675`, `f1bf628f`; reserved-word pin 118; M7 pins; all thirteen standing pauses including Pause #12; FCQR R-31/R-32 OPEN/DEFERRED and all other governed statuses. **No re-pin, re-freeze, silent waiver or status mutation.**

**P-03 — Regression decision and execution.** Determine whether the LE-M5 full-unit sweep may be reused under the binding pre-M1 requirement. Reuse only if (a) relevant product-source baseline is unchanged, (b) fixture/test population is identical or demonstrably equivalent, (c) intervening changes cannot affect results, (d) complete raw evidence and attribution remain valid, and (e) the controlling preservation requirement permits reuse. If any condition is unproven, run the required full-unit regression. Record exact command, environment, timing, totals, skips, subtests, failures, error identities and causal attribution. Do not report a qualified suite as all-pass.

**P-04 — Corpus and semantic integration.** Verify G01..G18, D01..D16, I01..I10 and the 196-entry fixture manifest, documentation/CF/CFM evidence, parser regeneration/pins, dark-fidelity rejection and the accepted LE-M1..M4 language contracts through the single established pipeline. Do not create a second evaluator/resolver/scheduler or add syntax.

**P-05 — Out-of-population test-estate observations.** Separately account for the WS-2 assessment's findings, which were **outside** the LE-M5 `tests/unit` sweep: (i) roundtrip g26 **2 failed / 273 passed**, where dark fixtures `d01_duplicate_let` and `d13_error_stage_body_foreach` lack `@expect_ir_error` markers (0/16 WS-LE dark fixtures marked), with correct underlying rejections; (ii) fastlane diagnostics **1 failed / 4 passed**, where accepted LE-M3 `foreach_blocks` additive carriage moves IR and EffectiveIR fingerprint pins (prior digest prefixes `946b8a40` and `e397671b` reproduced by removing only that field; Scena pin unchanged). Determine whether either constitutes a **binding closure obligation** under the pre-M1 preservation contract or a separately attributable, carried test-estate concern. Do not silently rewrite fixtures or pins. The WS-2 assessment also re-rooted historical 33-red claims to WS3-C **39 failures + 1 error**; the unexamined remainder remains unverified and its separate triage must not be disguised as WS-LE regression.

**P-06 — Closure-readiness synthesis.** Reconcile accepted qualifications, unexplained drift, test-estate concerns, outstanding FCQRs, successor owners and exact WS-LE closure obligations. CLE `CHORD-LANGUAGE-EXTENSIONS` remains `OPEN / DESIGNED / RATIFIED / NOT STARTED`; WS-2 cognitive-orchestration scope rebase is evidence-only and does not activate implementation. Classify each remaining concern as `CLOSURE BLOCKER`, `ACCEPTED CARRIED QUALIFICATION`, or `SEPARATE SUCCESSOR CONCERN` with evidence and proposed Authority disposition.

## 4. Deliverables

**PC-D1** Baseline, ancestry, scratch and evidence-source inventory.  
**PC-D2** Anchor-to-final preservation and certified-surface ledger, with every change attributed.  
**PC-D3** Parser/M7/XM8/FCQR/pause integrity report.  
**PC-D4** Full-unit regression results or a rigorously evidenced reuse decision, with raw population and failure attribution.  
**PC-D5** Language corpus, dark-fidelity, WS-7 and on_error conformance report.  
**PC-D6** Out-of-population g26/fastlane/WS3-C test-estate disposition and closure relevance.  
**PC-D7** Closure-readiness report with GREEN/AMBER/RED verdict, carried concerns, successor map and exact blockers.  
**PC-D8** **DRAFT ONLY** final WS-LE closure and successor-handover instrument, explicitly NOT ISSUED.  
**PC-D9** Recording/commit/diff and no-remote-push preservation evidence.

## 5. Acceptance gates

**AC-01** Pre-M1 requirement and earlier unissued draft crosswalked without weakening.  
**AC-02** Anchor, current HEAD, LE-M5 sweep and acceptance ancestry accurately established.  
**AC-03** Every relevant protected change attributed to an accepted instrument or flagged.  
**AC-04** XM8/M7/parser/FCQR/pause protections verified unchanged.  
**AC-05** Regression run or reuse proven under all five conditions; exact totals reported.  
**AC-06** 44-fixture/196-manifest population and dark fidelity evidenced.  
**AC-07** WS-7 error/provenance/replay and LE-M4 on_error semantics preserved.  
**AC-08** g26/fastlane and historical triage observations accurately separated from LE-M5 sweep and classified for closure.  
**AC-09** Zero unexplained drift or explicit AMBER/RED blocker; no silent re-pin or fixture weakening.  
**AC-10** Draft closure instrument does not self-issue or change current WS-LE status.  
**AC-11** Scratch and protected surfaces untouched; exact local recording evidence; no remote push.  
**AC-12** Return has explicit Authority decision requests and STOP.

## 6. Execution limits and decision boundary

Use governing Fugue agent skills and current canonical records. This is a **preservation and evidence commission**, not remediation: no product/grammar/runtime/NATOS/blueprint/fixture/certified-surface edits, parser regeneration, pin updates or FCQR mutation. Narrow test execution and necessary full regression are permitted. If remediation is required, record the finding and request separate Authority scope. Preserve pre-existing scratch, use exact per-path staging, local commits only, no remote push.

**Gate A (this commission):** Zed executes preservation and returns PC-D1..D9. **STOP at Authority review.**  
**Gate B (separate Authority act):** Authority reviews and accepts/rejects the preservation evidence. Only then may a separately signed WS-LE closure instrument be issued. No automatic closure, no `CLOSED` registry/tranche status before that act.

**Proposed Authority disposition:** `AUTHORISE MANDATORY WS-LE PRE-CLOSURE PRESERVATION AND REGRESSION RECONCILIATION; PREPARE CLOSURE DRAFT ONLY; RESERVE FINAL CLOSURE TO AUTHORITY.`

**Signed:** `figurativelycthulhu`
