# N4_PROCESS_REPORT — Fugue Execution Methodology Evaluation

**Work unit:** N4 — Output Conformance (HITL-3 Batch N)
**Work session:** N.7 (2026-10-07, per system clock; opened and completed in one session, no interruption)
**Scope of observation:** the N4 execution cycle — evidence recovery, posture resolution by evidence, implementation, validation (normalisation equivalence, contract/envelope conformance, dark-precedent replay, F-2 corpus-replay oracle fidelity), contract authoring, and governance-record mutation — performed under the frozen baseline (Governance Core v1.0, DECOR Model v1.0, Work Model v1.0, Execution Model v1.0; Directive 1).
**Method:** observed-only. Every finding records where and how it was observed (section, artefact, locator). No speculative or hypothetical findings are included. This is the fourth methodology evaluation (after N2, N3, N1); section H compares against the accumulated record.

---

## A. Lifecycle

| # | Subject | Transition | Authority | Evidence |
|---|---|---|---|---|
| A1 | Work unit N4 | Authorised → Active-governing (evidence recovery + posture resolution) | Charter N4 deliverables (Tech Lead, tranche opening, 2026-10-06; session-log.md §4 L99) + DECOR routed row "N4 \| Charter addition, no predecessor routing" (DECOR.md L68); **no A3 precondition grant applies** — reasoned and recorded (N4-work-unit.md §2) | N4-work-unit.md §2; session-log.md §6 N.7 |
| A2 | Conformance posture | Undesigned → resolved BY EVIDENCE (consumer-side observational layer composing N3; normalisation pinned as-observed) — no authority event consumed | Existing grants only; inheritance from the N3 ruling C-2 posture recorded with citations | N4-work-unit.md §2 Posture resolution; §8 option 1 (delivered baseline) |
| A3 | Runtime-normalisation fork | OPEN (recorded, not resolved) | Not required for delivery — option 1 baseline authorised by charter; options 2/3 reserved to tech-lead authority (behavioural-effect boundary C4; session-log.md §5 L235; work-model §9) | N4-work-unit.md §8; session-log.md §6 N.7 pause-and-ask items |
| A4 | Work unit N4 | Active-governing → **COMPLETE** | Work-model §5 (all expected outputs exist and are evidenced) | N4-work-unit.md §10 verification outcomes; tests/results/HITL-3/Batch-N/n4-output-conformance-pytest.txt (61 passed) |
| A5 | Work unit N4 | COMPLETE → RECONCILED — **NOT attempted** | Work-model §3/§11 (reconciliation link assigned by fugue-reconcile at tranche close-out; §8 OPEN — forcing the transition would violate the closure rule) | N4-work-unit.md §3 (Reconciliation PENDING), §8, §12 honest-disposition record |
| A6 | Evidence | Recovered → verified → recorded | Work-model §9 citation discipline | N4-work-unit.md §7 (locators verified at point of use; F-2-cited normalisation locator drift disclosed at authoring: L1182–1195 → current L1226–1239, then re-verified by direct read — no drift at completion) |

Session-shape observation: N.7 opened and completed the unit in one uninterrupted session — the first unit in Batch N not to span a pause or an authority ruling between opening and completion (N1 spanned evidence/design and implementation sessions N.6; N2 spanned N.1–N.3; N3 spanned a mid-session pause within N.4). The three-point status synchronisation (header, §1, §12) was therefore performed once, at completion. No governance artefact was stale or misleading at any observed point.

No state was skipped; A5 is an honest non-transition with its reason recorded rather than a fabricated completeness claim (work-model §14).

## B. Governance Load

| Phase | Governance inputs | Authority required | Evidence required | Assessment |
|---|---|---|---|---|
| 1. Evidence recovery (both normalisation sites, m5s3 dark precedents, governance derivation chain, F-2 oracle + derivation, corpus ledgers) | Governance core citation discipline; work unit §7 format | None (read-only) | Every claim cited `<path> <locator>`; verified at point of use (one disclosed drift at authoring, re-verified at completion) | **Necessary.** The posture resolution and the asymmetry record (R5) were only possible because the sites were source-verified — the `default=str` asymmetry is invisible without reading both sites. The d6_baseline clarification (recorded at authoring, §7) prevented an oracle mis-citation before it could occur. |
| 2. Posture resolution (consumer-side observational; normalisation pinning; no live crossing) | Ruling C-2 (N3 posture inheritance); behavioural-effect boundary (session-log.md §5 L235); charter scope separation N5/N3 | **None — resolved by evidence within existing grants.** Second consecutive unit resolved this way (N3 precedent). | Citations for each posture item (N4-work-unit.md §2) | **Necessary and efficient.** Zero authority round-trips during execution. The scope decision "no live provider crossing — corpus of 672 real outputs + real-chain harness satisfies N-S5" avoided consuming authority and network resources; disclosed rather than silent (§7/§10). |
| 3. Implementation (1 module, pure functions + 1 test suite) | C6 observational-only; C7 determinism; mutation discipline; execution-model minimum-authorised-blast-radius | None beyond charter | Batch M methodology locators pinned verbatim (module docstring records them) | **Necessary, low.** One module + one suite; certified surfaces untouched by construction. One authored-artefact defect (placeholder assertion) corrected before first run — see C.4. |
| 4. Validation | N-S1 results location; N-S5 real-wired; N-S6 conflict surfacing | None | 61-test suite: normalisation matrix vs the REAL site (incl. TypeError parity), D-M5.3 violation classes, envelope semantics, delegated-carriage end-to-end, dark loudness, totality, F-2 replay; transcript + derivation-provenance script + evidence JSON; N2-suite cross-check (6/6) | **Necessary — the heaviest and highest-value phase.** The oracle replay converts "the transpose looks right" into "counts and observations reproduce the recorded oracle exactly" (958/100/55, 828/196/89; 1113 observations each — derived independently, not copied). The dark-precedent replay extends Batch M's loudness guarantee to the post-N1/N2 production path. |
| 5. Contract authoring | N-R7 placement + `-contract.md` convention | None | Contract §10 provenance; parity reviewed against the module | **Necessary, low.** Programme record under conversation_history/, not a docs/ promotion (approval-gated areas untouched). |
| 6. Governance-record mutation (work unit, session log, this report) | Work-model §8 mutation-record format | Charter; status transition rule (§5) | Mutation records with citations | **Necessary.** Friction (observed, recurring): three-point status synchronisation again required manual care — fourth consecutive unit (see C.1). |

Overall: no phase felt excessive. Governance load remained low for a second consecutive consumer-side unit (zero authority events during execution, matching N3), and the load that remained paid for itself: the replay converts "the transpose looks right" into "the transpose reproduces the recorded oracle exactly", and the cross-check keeps certified-surface non-interference verified rather than assumed.

## C. Missing Concepts

Concepts required during execution but not represented by the Governance Core, DECOR model, Work Model, or Execution Model. Observed in practice only:

1. **Status authority point (recurring — fourth consecutive unit: N2, N3, N1, N4).** Work-unit status is asserted in three locations (header status line, §1 Identity table row, §12 final status line); every transition requires manual multi-point synchronisation. Observed again at the ACTIVE → COMPLETE transition. No model rule designates one location authoritative. Already tracked as baseline FM-1 / N2 C.2 / N3 C.1 / N1 C.3 — frequency now four units.
2. **Derivation-provenance reuse (observed once — first exercise).** N4 replays a recorded *derivation* (the Batch M declared-field conformance computation), and the derivation's executable form lives inside a prior tranche's evidence script (`m5s4d6-provider-corpus.py` `_d6_io_contract` L856–866). The unit reused it **read-only via importlib** rather than re-implementing it — avoiding a second implementation that could drift from the recorded one — and recorded the provenance separately (`n4-replay-derivation.py`). No model addresses reusing recorded derivation *code* as an oracle source: the work model's citation discipline covers citing records, not importing their executable implementations. The nearest related rule is N3's acceptance-oracle precedence (recorded artefact wins over hand-written fixtures); this extends it from data (corpus) to code (derivation). Risk if unaddressed: each replaying unit re-implements the derivation, and divergence from the recorded computation becomes undetectable except by oracle comparison. (N4-work-unit.md §7 Implementation and validation; tests/test_hitl_3_batch_n_n4_output_conformance.py `_load_d6` L568–576.)
3. **Acceptance-oracle precedence (recurring — second application).** The N3-recorded concept (N3_PROCESS_REPORT.md C.2) was exercised again, in a new form: the Batch M derivation was transposed with fidelity decisions (no `str()` coercion of `declared_type` — diverging deliberately from the N3 convenience path's coercion because the oracle derivation does not coerce), and the oracle ruled on the result (exact parity). The precedence rule "recorded artefact wins; fixtures/modules corrected, port never bent" held without needing restatement — but it remains unrecorded in any baseline model, and this is its second observed application. (N4-work-unit.md §7; module `classify_declared_fields` L223–242.)
4. **Authored-artefact completeness check (observed once — minor).** The test file was authored with one placeholder assertion (L542) that would have broken suite collection; it was caught and corrected before the first run. No model concept covers a pre-execution completeness check of authored artefacts (analogous to work-model §14 honest-state, but for artefact content rather than status). Observed once; recorded for frequency tracking rather than promotion — a single occurrence of an authoring slip, not a procedural gap. (Session-log.md §6 N.7 session-quirk record; N4-work-unit.md §7.)

## D. Missing Skills

Repeated activities, procedural enough to deserve their own skill. The bar: performed more than once during N4.

1. **Evidence-session bundle → supports the already-planned `fugue-verify` (baseline FM-7).** Performed twice within N4 (pre-implementation evidence recovery: locator verification, oracle clarification, ledger inspection; validation/cross-check evidence capture: transcript + derivation-provenance script + evidence JSON, §7/§10 updates, §12 mutation entries). Fourth consecutive unit exhibiting the bundle (N2, N3, N1, N4). The recurrence is real and the bundle is procedural.
2. **Status-transition bookkeeping** (multi-artefact status updates + session-log entry per transition) — performed at the N.7 completion transition; observed in every executed unit. Procedural; folds into `fugue-verify` or a future `fugue-tranche-close`.

No other activity met the more-than-once bar. (Corpus-replay harness construction was performed once within N4; its reusable pattern — read-only importlib oracle-source reuse — is recorded as concept C.2, not as a skill.)

## E. Model Validation

| Model | Verdict | Evidence |
|---|---|---|
| Governance Core | **Worked** | Citation discipline held across every artefact (work unit §7, session-log §6 N.7, contract §10, evidence JSON, derivation-provenance script); N-S6 exercised three times — the placeholder correction (surfaced, not hidden), the authoring-time locator-drift disclosure (F-2 L1182–1195 → L1226–1239), and the N1-suite omission disclosure (not silently dropped); the `default=str` asymmetry recorded, not "fixed" (N-S6 plus the behavioural-effect boundary holding together); no-commit rule held (N-S4); pause-and-ask correctly not triggered during execution (no behavioural-effect boundary crossed; the §8 fork surfaced for tech-lead attention at the briefing rather than blocking). |
| DECOR Model (decor-model v1.0) | **Worked** | **First exercise of the charter-addition-without-predecessor-routing configuration**: N4's routed row (DECOR.md L68) has no Batch-M predecessor item, and no A3 precondition grant applies — the work unit recorded the reasoning (§2) instead of forcing an inapplicable grant. The five-link table (§3) was load-bearing at every mutation. **Not exercised:** DECOR mutation during execution (no new DECOR items discovered); dispositions remain reconciliation-time acts. |
| Work Model (work-model v1.0) | **Worked** | Worked: five links; state machine (no skips); §8 mutation records; §9 evidence discipline; §14 honest non-transition. The **Complete-with-open-decision configuration exercised for the third time** (N3 first; N1 second — FUGUE_BASELINE.md §2 counts both; see also FM-5): N4 completed with the runtime-normalisation fork (§8) OPEN because it does not gate outputs. **Not exercised:** reconciliation dispositions; mid-execution authority changes (none needed); mid-session pause/resumption (none occurred — first uninterrupted unit). Friction: status multi-point redundancy (C.1, fourth unit). |
| Execution Model (execution-model v1.0) | **Worked** | Second consecutive exercise as a cited governing reference. Minimum-authorised-blast-radius held (one module + one suite); retrofit-over-rewrite held (normalisation pinned as-observed, both certified sites untouched — the §8 fork exists precisely because the model forbids silent alignment); evidence-over-momentum held (the live crossing was not forced — the accepted corpus of 672 real outputs plus the real-chain delegated harness was accepted as real-wired coverage, and the optional N1-suite cross-check was disclosed as not re-run rather than skipped silently). |

## F. Recommended Changes

Observed-only; no methodology expansion for hypothetical cases. Under the Baseline Freeze (Directive 1) these are FM candidates recorded in FUGUE_BASELINE.md, not baseline-model edits.

**Must Fix Before the Next Work Unit:** none. No governance failure impeded, misled, or nearly-misled the execution. The nearest defect — an authored placeholder assertion — was intercepted before execution (C.4) and cost nothing.

**Recommended (FM candidates, promotion after tranche reconciliation + baseline review):**

1. Work model: designate a **status authority point** (recommended §12) — all other status mentions are projections regenerated from it. Evidence: three-point synchronisation now observed at every transition in four consecutive units (N2 C.2; N3 C.1; N1 C.3; C.1 above).
2. Work model §11 (or governance core §9): record the **acceptance-oracle precedence rule** — now observed in two forms (data oracle: N3 fixtures; code oracle: N4 derivation transpose). Evidence: N3_PROCESS_REPORT.md C.2; C.2/C.3 above.
3. Work model §9 (or governance core): record a **derivation-provenance rule** — when a unit replays a recorded derivation, reuse the derivation's recorded executable implementation read-only (citing `<script> <locator>`) rather than re-implementing it; if re-implementation is unavoidable, the divergence must be disclosed and oracle-checked. Evidence: C.2 above (first exercise; the importlib reuse pattern kept a single source of truth for the D-6 IO-contract derivation).
4. Execution model (or governance core): extend the N1 **live-evidence gating** concept to cover **validation-scope disclosure for optional suites** — when a unit elects not to re-run an available cross-check suite (here N1's, live-gated), the omission is disclosed with its reason in §7/§10, never silently dropped. Evidence: N4-work-unit.md §7/§10; session-log.md §6 N.7 (extends N1_PROCESS_REPORT.md C.2 from "live gate" to "crosscheck selection").

**Future:**

5. Design `fugue-verify` around the evidence-session bundle (D.1) — recurrence now observed across four consecutive units; the bundle is the strongest missing-skill candidate in the Batch N record.

## G. Work-Unit Traceability Audit

| Link | Status | Demonstration |
|---|---|---|
| Charter | **Held** | N4 deliverables quoted and cited (N4-work-unit.md §3 Charter row → session-log.md §4 L99); A2 binding context recorded verbatim (§2; session-log.md §5 L194–201); the **absence** of an applicable A3 grant reasoned and recorded rather than assumed or invented (§2; DECOR.md L68). |
| DECOR | **Held** | Routed row cited (conversation_history/HITL-3/Batch-N/DECOR.md L68 — "N4 \| Charter addition, no predecessor routing"); rulings N-R2/N-R5/N-R7 cited (§3 DECOR row); DECOR anchor DECOR-X.9.1 carried on every artefact. |
| Work Unit | **Held** | This document; every mutation recorded under §8 discipline (what/why/authority/evidence — §12); no retrospective edits; history preserved (authoring bullet intact; completion bullet appended; §8 options retained as decision context). |
| Evidence | **Held** | §7 items cited `<path> <locator>` and verified at point of use (module locators pinned by direct read before citation: output_conformance.py L99–121/L135–162/L188–220/L223–242/L266–283/L326–359; persona_executor.py L1226–1239 re-verified by direct read; provider_runtime.py L192–220); validation evidence persisted under the tranche results location (transcript + derivation-provenance script + evidence JSON + cross-check transcript). |
| Reconciliation | **Held (honestly empty)** | Link remains PENDING; no disposition pre-filled (work-model §3); the non-transition to RECONCILED recorded with its reason (§12; §A5 above). |

**Broken links:** none.
**Difficult links:** as in N2/N3, the Evidence link spans media (code citations, validation transcripts, evidence JSON, derivation-provenance script, and the separate contract record) — anchored under §7 and connected by explicit cross-reference rather than structure. Cosmetic, not broken. Additionally the contract (O2) is a programme record distinct from the work unit — the link is maintained by citation in both directions (contract §10 provenance → work unit and session log; work unit §4/§10 → contract).

---

## H. Comparison — N1/N3 vs N4 (fourth methodology exercise)

| Dimension | N1 (Production Transport) | N3 (Structured Consumption) | N4 (Output Conformance) |
|---|---|---|---|
| Governance path | Authority-gated scope fork resolved by evidence within the A3 grant; CLI slice surfaced for tech lead | Evidence-first; posture resolved by evidence; fork carried OPEN | Evidence-first; posture resolved by evidence (inheriting the N3 C-2 posture); fork carried OPEN |
| Authority events during execution | 0 (A3 consumed at opening; N.2 ruling boundary respected) | 0 | 0 |
| Certified-surface interaction | Modified the provider backend/transport seams (additive; regression-verified 55/55 + live crossing) | None (consumer-side module) | None (consumer-side module; N2 cross-check 6/6) |
| DECOR configuration | Routed predecessor item (CR-07/O-1) + A3 grant | Routed predecessor item (F-2) + A3 grant | **First charter-addition row with no predecessor routing and no applicable A3 grant** (DECOR.md L68) |
| Heaviest phase | Validation + live evidence capture | Validation (corpus-replay fidelity + fixture triage) | Validation (oracle-replay fidelity + dark-precedent replay on the post-N1/N2 path) |
| Work-model §5/§11 configuration | Complete with R1 OPEN (scope interpretation, flagged for reconciliation) — second exercise of the open-decision configuration | Complete with decision OPEN (§8) — first exercise | Complete with decision OPEN (§8) — third exercise |
| Missing concepts | Recorded-behaviour precedence; live-evidence gating; status authority point (3rd) | Status authority point (2nd); acceptance-oracle precedence; authority-consumption calculus; resumption discipline | Status authority point (4th); **derivation-provenance reuse** (new); acceptance-oracle precedence (2nd application); authored-artefact completeness (minor, 1st) |
| Missing skills | Evidence-session bundle (3rd); live-provider capture (once) | Evidence-session bundle; status bookkeeping | Evidence-session bundle (4th); status bookkeeping |
| Traceability | All five links held | All five links held | All five links held |

Observed pattern across all four exercises, unchanged: governance load scales with certified-surface interaction, not with unit size. N4 is the second consecutive zero-authority, zero-certified-surface unit, and its distinguishing methodological novelty was not authority handling but **oracle engineering** — reusing the recorded derivation's executable form read-only instead of re-implementing it, letting the recorded Batch M computation remain the single source of truth. The status multi-point friction is now observed four times; every other repeated finding (evidence-session bundle, oracle precedence, honest non-transition) is likewise accumulating frequency evidence for post-tranche promotion under the Baseline Freeze.