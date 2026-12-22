# INSTRUMENT A — WS-LE PRE-CLOSURE PRESERVATION FINAL ACCEPTANCE

**Instrument ID:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-PRESERVATION-FINAL-ACCEPTANCE-01`
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-LE`
**Authority:** `figurativelycthulhu` · **Executor for recording:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Disposition:** **GREEN / ACCEPT GATE A PRESERVATION WITH ATTRIBUTED QUALIFICATIONS / RELEASE GATE B FOR SEPARATE RECORDING**

## A1. Authority finding

The Authority **ACCEPTS** the Gate A preservation evidence as returned by Zed. The mandatory pre-M1 §8 preservation requirement and the unissued Commission-01 draft were crosswalked against the issued Commission-02 without weakening. The reported **AC-01..AC-12 are 12/12 GREEN**; PC-D1..PC-D9 were returned. This acceptance is of the preservation result, not a claim that the full regression suite was entirely passing.

## A2. Evidence accepted

1. **Ancestry and scope:** Verification HEAD `ebbde6d9` on `main`; pre-M1 anchor `46c7172a856a2e6133c808ad1ab22995e55713b9` is an ancestor. Twenty-eight intervening commits were attributed. LE-M5 sweep baseline `6ca145a5` and execution commit `15d0a2ce` were verified as ancestors. The recording commit is `f4f93e39` (12 files, 583 insertions, local only, no remote push). Fifteen pre-existing scratch entries remained untouched.
2. **Product preservation:** 25 changed product paths since the anchor, **100% attributed** to accepted LE milestones: LE-M1 `b9b27bf3` (sole parser regeneration), LE-M2 `82bf7e3f`, LE-M3 `98595d68`, LE-M4 `6ca145a5`. Zero unattributed product changes. Reserved-word progression 117→118 is attributed; the final reserved-word pin is 118.
3. **Protected integrity:** XM8/X.M.8 remains LOCKED, 405 members, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`. Parser pins `8602cb31`, `ab94d675`, `f1bf628f` unchanged. `reconcile_grammar.py --check` PASS. M7 pins unchanged; both attributed M7 failures reproduced live (2 failed / 21 passed). DS18 stale constant reproduced and attributed. FCQR R-31/R-32 and all other existing statuses unchanged; thirteen standing pauses, including Pause #12, remain binding.
4. **Regression evidence reuse:** All five reuse conditions accepted: no product-path diff from `6ca145a5` to verification HEAD; no `tests/` changes since `15d0a2ce`; intervening delta governance/results only; raw evidence valid and accepted; and reuse permitted under pre-M1 §8 D-10/D-11 and Commission-02 P-03(e). Standing sweep remains **11,913 passed / 3 failed / 12 skipped / 400 subtests**. The three failures (M7 exempt-surface digest, persona M7 pin, DS18 stale XM8 constant) remain **failed and attributed**, never silently waived. No new failure or unexplained drift reported.
5. **Corpus:** G18/D16/I10 = 44 fixtures verified on disk; WS-LE manifest 44 entries; master manifest 196 entries; CF/CFM PASS. WS-7 canonical error/provenance/zero-call recorded replay and LE-M4 normative `on_error` semantics preserved.
6. **Out-of-population evidence:** Roundtrip d01/d13 `@expect_ir_error` marker convention gap is a separate successor concern; fastlane `foreach_blocks` IR/EffectiveIR pin movement is an accepted carried qualification under AD-10/E3 programme-close deferral; WS3-C historical 39 failures + 1 error remains a separate successor triage concern. None is relabelled as a failure in the LE-M5 `tests/unit` sweep or silently remediated.
7. **Closure readiness:** PC-D7 returned **GREEN / ZERO BLOCKERS**, with C-1..C-4 as accepted carried qualifications and C-5..C-9 as successor concerns. **Zed must preserve the exact PC-D7 C-1..C-9 labels, descriptions and ownership in the handover; this instrument does not invent substitute descriptions for those numbered items.**

## A3. Acceptance boundaries

- The preservation gate is **ACCEPTED GREEN WITH ATTRIBUTED QUALIFICATIONS**. No claim of zero test failures is authorised.
- The accepted result does not re-pin XM8/M7/parser artefacts, close FCQRs, lift pauses or authorise implementation.
- No further WS-LE preservation test is required solely because the accepted sweep was reused under proven conditions. Any later material baseline change requires its own relevance assessment.
- The Gate A acceptance authorises **proceeding to the separately stated Gate B closure disposition**, not self-closure by the executor.

## A4. Recording direction

Record Instrument A verbatim under the governing MVP-ER/WS-LE Fugue agent-skill programme history, with a dated Gate A acceptance entry and links to Commission-02 PC-D1..PC-D9 and its return. Preserve historical statuses and source evidence. Confirm the recorded Gate A state before executing Instrument B. If the reported evidence differs materially from the canonical return, STOP and request Authority review.

**Signed:** `figurativelycthulhu`
**Authority disposition:** **GATE A ACCEPTED / GREEN WITH ATTRIBUTED QUALIFICATIONS.**
