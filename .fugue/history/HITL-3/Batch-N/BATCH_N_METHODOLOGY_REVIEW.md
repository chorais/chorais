# BATCH_N_METHODOLOGY_REVIEW — Fugue Methodology Assessment Across HITL-3 Batch N

**Version:** 1.0
**Date:** 2026-10-07 (per system clock)
**Session:** N.11 (dedicated methodology-review session)
**Status:** Analysis artefact only. This document is NOT reconciliation, ratification, closure, baseline evolution, FM disposition, or tranche-state change. No work unit is opened; `fugue-reconcile` is not run; no governance model is mutated; no FM item is dispositioned; no classification in FUGUE_BASELINE.md §2 is altered; `.fugue/state/` is untouched. FM candidates are assessed for strength only (§9); no promotion is recommended.
**Sources reviewed in full for this assessment:** `FUGUE_BASELINE.md` v1.7 (Freeze Integrity Baseline, §0–§7, Update Rule); `N1_PROCESS_REPORT.md` … `N7_PROCESS_REPORT.md` (all seven, including every §H comparison); `session-log.md` §1–§6 (sessions N.1–N.10); the frozen baseline models — `decor-model.md` v1.0, `work-model.md` v1.0, `execution-model.md` v1.0; the Governance Core (`SKILL.md` v1.0).
**Method:** evidence-only. Every conclusion cites `<artefact> <locator>`. Frequency labels (Observed Once / Twice / Three+) are treated as evidence strength, never as truth. Documentary (N7) and implementation (N1–N6) units are analysed separately (§8) before cross-comparison. Code-site locators are cited as recorded in the reviewed sources; this session independently verified the reviewed documents themselves, and no citation below relies on a locator this session did not observe inside a source. Section locators of the form "§C.1" refer to the numbered sections of the cited process report.
**Terminology:** "seven units" means N1–N7 inclusive. "Mid-execution authority event" means an authority decision obtained during a unit's execution window, as distinct from authority consumed at tranche opening (A1/A2/A3) or dispositioned at unit authoring.

---

## 1 Executive Summary

**Overall assessment.** Fugue governed all seven charter work units of Batch N — five implementation units (N1, N2, N3, N4, N5), one documentary unit (N7), and one certified-surface additive unit (N6) — under a frozen baseline of four models (Governance Core v1.0, DECOR Model v1.0, Work Model v1.0, Execution Model v1.0; FUGUE_BASELINE.md §1). Across all seven process reports, the "Must Fix" sections record the same verdict: no governance failure impeded, misled, or nearly-misled the execution (N2_PROCESS_REPORT.md §F; N3 §F; N1 §F; N4 §F; N5 §F; N7 §F; N6 §F). Every unit's five-link traceability audit returned "broken links: none" (N2 §G; N3 §G; N1 §G; N4 §G; N5 §G; N7 §G; N6 §G). The nearest misses — a no-op implementation path (N2 §C.1), a budget premise contradicting recorded behaviour (N1 §C.1), fixtures contradicting the corpus oracle (N3 §C.2), a falsified handoff claim (N6 §A6) — were all caught by existing governance requirements and surfaced, never absorbed.

**Methodology maturity.** Batch N proves the execution layer of Fugue and leaves the tranche lifecycle's upper end unproven. All nine baseline capability classifications remain justified on current evidence (§4): five PROVEN, one PARTIALLY PROVEN (Pause-and-Ask), three NOT YET PROVEN (Reconciliation, Ratification, Closure; FUGUE_BASELINE.md §2). The frozen models were each exercised in multiple configurations (§3), and the two work-unit completion configurations (resolved-decision and open-decision) are both demonstrably normal shapes, each exercised more than once (FUGUE_BASELINE.md §6, Work Model row).

**Principal conclusions.**

1. **Governance load scales with certified-surface interaction, not work-unit size.** Observed identically in all seven units and confirmed from both the implementation and documentary directions (§6). This is the strongest emergent characteristic in the record.
2. **Three authority modes emerged:** authority-first (N2's mid-execution posture ruling), evidence-first (N3/N4/N5/N7 — zero authority events, non-gating forks recorded OPEN), and design-delegated disposition (N6 — decisions pre-delegated by the validated design, dispositioned at authoring). Six of seven units consumed zero mid-execution authority events (§7).
3. **Evidence engineering, not authority handling, was the dominant methodological activity.** The record's novelties concentrate in oracle engineering (corpus-as-oracle, machine-oracle replay, replay through the runtime implementation itself, grounding matrices) rather than in authority mechanics (§5, §10).
4. **Honest non-transition discipline held seven times.** RECONCILED was never forced despite completion pressure at every unit (FUGUE_BASELINE.md §2, Honest non-transition row; each report's §A).
5. **Documentary units were absorbed by the existing models without lifecycle change.** N7 required new evidence forms (grounding matrix) and authority-form observations, but no new lifecycle stage (§8).

**Major risks.** Reconciliation is the largest unproven surface and the convergence point of the entire accumulated record: nine-plus recorded open decisions, carried risks, and disclosed limitations across the seven units are flagged for it (§13). The mechanics reconciliation will exercise for the first time — work-model §10 dispositions, the §6 return-to-Active path, decor-model §8 dispositions, decor-model §9 closure rule as a completed act — have never run (§12). A second risk class: several high-impact concepts (anti-circularity, design-delegated dispositions, absence-semantics guards) rest on single observations (§9 Group C) and are not yet replayed evidence.

**Major successes.** The anti-circularity discovery that prevented a compliant-but-empty N2 implementation (§10.1); corpus-as-oracle validation that converted "looks right" into measured fidelity (§10.2); handoff-claim falsification converted into a positive absence-semantics guard (§10.7); self-auditing grounding-matrix evidence (§10.6); and systematic authority conservation (§10.4).

**What did Batch N teach us about Fugue?** That Fugue's execution-layer models are fit for purpose across every unit shape yet tried, that their costs concentrate exactly where certified surfaces are touched, that pre-positioned authority and delegated design can eliminate mid-execution round-trips without governance loss — and that the methodology's open risk is not execution but the unproven tranche-level lifecycle on which all seven units' deferred material now converges.

---

## 2 Batch N Overview

The table summarises each unit's methodological profile; the paragraphs extract only what each unit contributed to the methodology record. Work-unit detail lives in the governed records (`work-units/Nx-work-unit.md`) and is deliberately not repeated here.

| Unit | Type | Authority profile | Implementation profile | Validation profile |
|---|---|---|---|---|
| N1 | Implementation (additive transport) | A3 consumed at opening; 0 mid-execution events | 1 module + 1 suite; zero certified-surface edits | 17 deterministic + 1 executed LIVE (51.27s) + declared regression 55/55 (N1_PROCESS_REPORT.md §A/§B) |
| N2 | Implementation (certified seam) | 1 mid-execution A3 ruling (authority-first) | Writer + suite (6); modified the delegated seam | 125 combined (6 suite + 119 regression) (N2_PROCESS_REPORT.md §A/§B) |
| N3 | Implementation (consumer-side) | 0 events (evidence-first) | 1 module (pure functions) + 32 tests + contract | Suite 32 + F-2 corpus replay (672 rows, both ledgers) + N2 cross-check 6/6 (N3_PROCESS_REPORT.md §A/§B) |
| N4 | Implementation (consumer-side) | 0 events (evidence-first; no applicable A3 — reasoned) | 1 module + 61 tests + contract | Oracle replay parity (958/100/55; 828/196/89; 1113 obs each) + dark-precedent replay + cross-check 6/6 (N4_PROCESS_REPORT.md §A/§B) |
| N5 | Implementation (consumer-side) | 0 events (evidence-first; one user direction consumed as evidence, not authority) | 1 module composing N3+N4 + 51 tests + contract | Three-oracle replay (D-6 machine JSON incl. repair-probe 29; F table; 1012-report summary) + same-construction parity 0 mismatches + 1008-cell byte-identity (N5_PROCESS_REPORT.md §A/§B) |
| N7 | Documentary (planning-only) | Unit-scoped A1 lift with internal exclusion + planning-only A3, consumed at opening; 0 execution-time events | Foundations record + grounding matrix; zero code | Grounding matrix 52/52 (three runs: 31 → 51 → 52) + cross-check 6/6; no pytest suite — disclosed (N7_PROCESS_REPORT.md §A/§B) |
| N6 | Implementation (certified-surface additive) | Design-delegated dispositions at authoring under held grants; 0 mid-execution events | Derivation module + 2 surgical edits + docstring amendment + contract | Suite 25 incl. executed live crossing + declared regression 316/316 + cross-check 6/6 + 672-row oracle replay through the runtime derivation (4704/4704 field checks, coverage 1.0) (N6_PROCESS_REPORT.md §A/§B) |

**N1's methodological contribution.** First exercise of the Execution Model as a cited governing reference — stages, declared validation gates, separation principle (N1_PROCESS_REPORT.md §E). Produced two new concepts: recorded-behaviour precedence (the budget premise corrected against a RECORDED Batch M finding at the cost of one failed test cycle; §C.1) and live-evidence gating (declared gate, property assertions, disclosed skip path; §C.2). Second exercise of the open-decision completion configuration (Decision 1 recorded non-gating; §B.2).

**N2's methodological contribution.** The record's authority-first anchor: its posture fork was resolved by a tech-lead ruling before implementation (session-log.md §6 N.2), and its decisive evidence finding — anti-circularity — exposed a compliant-but-empty implementation path before any code was written (N2_PROCESS_REPORT.md §C.1). Introduced the status-authority-point friction (§C.2) and the evidence-session bundle (§D.1) that recur in every subsequent unit.

**N3's methodological contribution.** The evidence-first anchor: posture resolved by evidence within existing grants, zero authority events, the remaining fork recorded OPEN and ridden through completion (N3_PROCESS_REPORT.md §B.2, §C.3). Produced the acceptance-oracle precedence concept (§C.2) and the authority-consumption calculus (§C.3); first resumption-discipline exercise (mid-session pause, §C.4); first Complete-with-open-decision completion (§A).

**N4's methodological contribution.** First exercise of the charter-addition DECOR configuration (no predecessor routing, no applicable A3 — reasoned, not forced; N4_PROCESS_REPORT.md §E, DECOR Model row). Produced derivation-provenance reuse (§C.2 — the recorded derivation imported read-only rather than re-implemented) and validation-scope disclosure (§F.4); second application of acceptance-oracle precedence in a new form (code oracle, §C.3); first uninterrupted open-and-complete session (§A).

**N5's methodological contribution.** Third consecutive zero-authority unit; its novelties were again oracle engineering: machine-readable oracle replay without transcription (§C.2), same-construction parity asserted per corpus row (§C.2), evidence-artefact anti-transcription (§C.3), and real-corpus schema discovery via smoke-before-suite that prevented a silent 39-row misclassification (§C.4/§C.5).

**N7's methodological contribution.** First documentary unit — a new unit shape for the record (N7_PROCESS_REPORT.md header). Proved the models absorb the shape: posture resolved from grant text with zero authority round-trips (§B.3); evidence took a new form (grounding matrix, 52/52 claims mechanically verified, §B.5); produced the derived-locator hazard, the citation-display path convention, the suffix-discipline rule, and the A1-exclusion-binding authority form (§C.2–§C.6). Its D1/D2 forks received tech-lead rulings applied as recorded recommendations (session-log.md §6 N.9; §6 N.10 effect line).

**N6's methodological contribution.** The record's completeness point: first certified-surface unit since N1, first implementation unit under an applicable unit-scoped A1 lift, and the source of the third authority mode — design-delegated decision dispositions at authoring, yielding zero mid-execution authority events despite the heaviest validation of the seven units (N6_PROCESS_REPORT.md §B overall, §C.5). Produced handoff-claim falsification (§C.2 — a negative handoff claim falsified by direct read and repurposed as an absence-semantics guard) and the second resolved-decision completion (§E, Work Model row).

**Cross-unit reading.** The seven profiles vary widely in shape, size, authority posture, and validation depth — yet every unit completed with evidence, held all five links, and recorded an honest non-transition. That invariance across shapes, not any single unit's content, is Batch N's core methodological result.

---

## 3 Model Exercise Review

This section reviews each frozen model separately: what was proven, what repeated, what was never exercised. The model-exercise matrix (FUGUE_BASELINE.md §6) is the baseline record; this section assesses it against the seven reports.

### 3.1 Governance Core

**Proven behaviour.** Citation discipline held across every artefact produced in every unit — work units, session-log entries, contracts, evidence JSON, derivation scripts, and process reports all carry `<path> <locator>` citations (N2 §E; N3 §E; N1 §E; N4 §E; N5 §E; N7 §E; N6 §E). KNOWN/INFERRED/UNKNOWN labelling was applied to determinations throughout (e.g., N1's scope determination labelled INFERRED with stated reasoning, N1_PROCESS_REPORT.md §G; N2 §E). Conflict surfacing (N-S6 lineage) was exercised many times and never absorbed a contradiction: the N2 shape triangulation (N2 §B.2), the N3 fixture-vs-corpus discrepancy and locator drift (N3 §E), the N4 placeholder correction, locator-drift disclosure, and N1-suite-omission disclosure (N4 §E), the N5 corpus-schema discovery and §12-slip correction (N5 §E), the N7 four derived-locator corrections, two verifier defects, and skeleton-docstring drift ×2 (N7 §E), and the N6 falsified handoff claim plus three suite-engineering defects (N6 §E). The no-commit rule (N-S4) held in every session (session-log.md §6, all entries). Mutation discipline (what/why/authority/evidence) was followed at every recorded mutation (each report's §B.6).

**Repeated behaviour.** Surfacing and citation are the Core's two universal behaviours — they appear in all seven units' model-validation rows (FUGUE_BASELINE.md §6, Governance Core row). Pause-and-ask restraint and surfacing repeated at every completion close (surfaced items for tech-lead attention at the briefing rather than blocking completion — N3 §E; N4 §E; N5 §E; N7 §E; N6 §E).

**Unexercised behaviour.** Three gaps are recorded and remain: sub-30 confidence hard-stop (stop-and-wait) behaviour within a unit; compatibility mode (the core-missing path); and tranche-level contradiction categories at unit scope (FUGUE_BASELINE.md §6, Governance Core row, final column). Numeric confidence scoring was exercised at tranche level (opening transition confidence 40/LOW with explicit arithmetic, session-log.md §5 L237–252) and the Known/Inferred/Unknown triad at unit level, but the threshold bands' stop behaviour never fired — no unit's evidence state dropped below the proceed threshold.

### 3.2 DECOR Model

**Proven behaviour.** Anchor routing motivated and bounded every unit: DECOR-X.9.1 routed items carried on every artefact, with routed rows cited at every reference (N2 §E; N3 §E; N1 §E; N4 §E; N5 §E; N7 §E; N6 §E). The five-link traceability discipline — decor-model.md §10's requirement that work reference its motivating DECOR items — was load-bearing at every mutation in all seven units (each report's §G). Four distinct DECOR configurations were exercised (FUGUE_BASELINE.md §6, DECOR row): predecessor-routed + A3 grant (N1, N2, N3); charter-addition with no predecessor routing and no applicable grant (N4 first, N5 second — reasoned and recorded rather than forced, N4 §E; N5 §E); predecessor-routed + planning-only A3 + unit-scoped A1 lift with internal exclusion (N7 — the routed disposition clause and the lift jointly bounded the unit, N-R3 cited as scope authority, N7 §E); and predecessor-routed + A3 + unit-scoped A1 lift in implementation form (N6 — the routed row's own disposition bounded a code-touching unit; N6 §E).

**Repeated behaviour.** Anchor-plus-five-link repetition is total: no unit mutated a record without citing its DECOR row (§G audits, all seven). The no-invention discipline of decor-model.md §12 (never invent Design items, Constraints, Risks, or Authority) held by construction — N4 and N5 recorded the *absence* of an applicable grant rather than forcing one (N4 §G Charter row; N5 §G).

**Unexercised behaviour.** Two classes, both reconciliation-time by design: DECOR mutation during execution (decor-model.md §7) — no new DECOR items were discovered in any unit, so no evolution occurred (FUGUE_BASELINE.md §6, DECOR row); and reconciliation dispositions (decor-model.md §8 — RECORDED/PARTIAL/DEFERRED/REJECTED/SUPERSEDED were never assigned to any element). The DECOR states Reconciled, Ratified, and Archived (decor-model.md §4) were never entered. The DECOR closure rule (§9) has never been evaluated as a completed act.

### 3.3 Work Model

**Proven behaviour.** The Work Model is the most heavily exercised component (FUGUE_BASELINE.md §6, Work Model row). The five links held in all seven units with zero broken links (§G audits). The state machine ran with no skips across seven completions (work-model.md §5–§6): every unit recorded Draft → Authorised → Active at creation and Active → Complete at completion, with the Reconciled transition honestly not attempted every time (work-model.md §14 applied seven times; each report's §A final row). §8 mutation records were kept at every transition (N2 §B.6; N3 §B.6; N1 §B.6; N4 §B.6; N5 §B.6 — including the append-not-replace near-miss that validated the rule; N7 §B.6; N6 §B.6). §9 evidence discipline held, including the namespace rule — the O-1 identifier collision was disambiguated by cited row, never bare (N1 §B.1; work-model.md §9). §11 operated in both completion configurations: resolved-decision (N2 — decision resolved/narrowed during execution; N6 — all decisions resolved at authoring) and open-decision (N3, N1, N4, N5, N7 — five exercises, N7 the first with two simultaneous open decisions; FUGUE_BASELINE.md §2, Work Unit Completion row).

**Repeated behaviour.** The five-link table at every mutation, the mutation record at every transition, and the honest non-transition at every completion are the model's three universal behaviours — seven occurrences each (FUGUE_BASELINE.md §2; §6 Work Model row). The three-point status synchronisation friction also repeated seven times (§5.1 below).

**Unexercised behaviour.** Four classes: reconciliation dispositions (§10) — never assigned; the closure rule as a completed act (§11's RECONCILED outcome) — reserved at every completion; the §6 return-to-Active path (a Complete unit found lacking evidence at reconciliation) — never triggered because reconciliation never ran; and mid-execution scope/authority changes (§8's scope adjustments) — none were needed in any unit (FUGUE_BASELINE.md §6, Work Model row, final column). Sequencing/posture capture as dated user statements (§7) was exercised once (the N2 sequencing acceptance recorded in work-model.md §15's worked example).

### 3.4 Execution Model

**Proven behaviour.** Five exercises as a cited governing reference, in four configurations (FUGUE_BASELINE.md §6, Execution Model row): N1 first exercise — stages (execution-model.md §2) visible in the record, minimum-authorised-blast-radius (§1) governing the additive posture, validation gates (§4) declared in the work unit, executed, and evidenced, separation principle (§8) held (N1 §E); N4 second (blast radius one module + one suite; no live crossing forced; normalisation pinned as-observed; N4 §E); N5 third (one module composing N3+N4 consumed, not modified; corpus accepted as real-wired coverage; N5 §E); N7 fourth in the documentary configuration — no implementation stage, blast radius at its floor, no fabricated validation, principles held by extension (N7 §E); N6 fifth in the certified-surface configuration — the smallest certified-surface change since N1, the live gate declared and executed, classifier reused not re-implemented, gates declared/executed/evidenced (N6 §E).

**Repeated behaviour.** Minimum-authorised-blast-radius held in all five implementation units; evidence-over-momentum held in every unit that faced a live/corpus decision (N1 live gate; N4 corpus instead of live; N5 corpus as basis; N6 recorded corpus as the O5 basis); retrofit-over-rewrite held wherever a rewrite temptation existed (N4 normalisation pinned as-observed; N5 recovery delivered consumer-side as the probe's own construction; N6 classifier reuse); the separation principle held in all seven units — RECONCILED was never self-declared (execution-model.md §8; FUGUE_BASELINE.md §2, Honest non-transition row).

**Unexercised behaviour.** Three classes: the sub-30 hard-stop and compatibility mode (shared with the Core; FUGUE_BASELINE.md §6, Execution Model row); the declared-but-never-exercised live-skip path — the endpoint was LIVE at both N1 and N6 validation times, so the skip-with-disclosure branch never ran (N1 §9 R3; N6 §B.5; FUGUE_BASELINE.md §6); and pause conditions (§5) as a firing hard stop — they were evaluated in every unit and none fired (forks resolved as recorded open decisions instead; N1 §E; N6 §E). The stage list's silence on documentary units is a visible but non-blocking limitation: the model "did not mislead" in the degenerate configuration (N7 §E, Execution Model row).

**Model-exercise synthesis.** What we know the models can do: bound and evidence work of every shape tried — consumer-side, certified-surface additive, documentary, validated-contract — under two completion configurations and four DECOR configurations, with zero broken traceability links and zero fabricated completeness. What has never been demonstrated: everything above the Complete state (dispositions, ratification, closure, return-to-Active), the failure paths (hard stops, compatibility mode, live-skip), and DECOR evolution. The models are proven in their success paths; their failure and lifecycle paths remain unexercised.

This completes the model-exercise review; §4 evaluates the capability classifications built on it.

---

## 4 Capability Assessment

This section evaluates whether the classifications in FUGUE_BASELINE.md §2 remain justified on the evidence now assembled. Per the assessment rules, classifications are not changed — only evaluated.

**Tranche Opening — PROVEN. Classification justified.** The live opening was executed under Governance Core v1.0 + tranche-open v1.3 with A1/A2/A3 captured verbatim, the five-state precondition taxonomy applied, and records promoted into programme-record locations (session-log.md §5, §3; FUGUE_BASELINE.md §2). The blocking path is separately proven: the v1.1 dry run correctly blocked a hypothetical opening with zero artefacts (.fugue/FUGUE_ARCHITECTURE_V1.md §9). Both the proceed and block faces of the capability have live evidence; nothing since has weakened either. The opening's transition confidence (40, LOW) was itself an exercise of the confidence framework's threshold behaviour — proceeding with warning, assumptions listed (session-log.md §5 L237–252).

**Work Unit Creation — PROVEN. Classification justified, and stronger than at classification time.** Seven units created under work-model v1.0 with five-link traceability and explicit epistemic labelling (FUGUE_BASELINE.md §2). Since the classification was written, the configuration coverage widened: N7 exercised the first documentary configuration and N6 the validated-contract implementation configuration with design-delegated decisions (FUGUE_BASELINE.md §2, Work Unit Creation row; N7-work-unit.md §2; N6-work-unit.md §8). The classification now rests on seven instances across four unit shapes rather than the two that originally grounded it.

**Authority Resolution — PROVEN. Classification justified, and extended.** All three resolution modes now have live evidence: authority-first (N2's verbatim posture ruling, session-log.md §6 N.2), evidence-first (N3 §2, N4 §2, N5 §2, N7 §2 posture resolutions — zero authority events in five units), and design-delegated disposition (N6 §8; FUGUE_BASELINE.md §2, Authority Resolution row). The no-applicable-grant configuration (N4, N5) and the unit-scoped-A1-lift configurations (N7 planning form; N6 implementation form) were both exercised after the initial classification. The classification's evidential base is the widest in the record.

**Pause-and-Ask — PARTIALLY PROVEN. Classification justified; the unobserved sub-case is precise.** What is observed: restraint (runtime mutation withheld pending the N2 ingress decision — session-log.md §6 N.1 L260, L279) and systematic surfacing at every completion close (each report's pause-and-ask items). What is not observed: a mid-execution hard stop that halts a session outright pending user input (FUGUE_BASELINE.md §2, Pause-and-Ask row). The distinction matters and is confirmed by the N2 sequence: the N.2 ruling was sought, received, and recorded as a governance event across sessions, but no session ever stopped mid-execution on a sub-30 confidence state or an unresolvable fork — every fork was either evidence-resolvable, non-gating, or covered by an existing grant. The PARTIALLY PROVEN label remains exactly right, and the same sub-case remains unproven after seven units.

**Work Unit Completion — PROVEN. Classification justified, with configuration coverage doubled.** Seven completions with evidence; both §5/§11 configurations exercised repeatedly — resolved-decision twice (N2, N6), open-decision five times including one dual-fork unit (N7; FUGUE_BASELINE.md §2, Work Unit Completion row). The certified-surface cross-check discipline (N2 suite re-run 6/6) is established as standing practice across six of seven units (N3, N4, N5, N7, N6; plus N1's declared regression scope 55/55). Completion is the record's most-repeated lifecycle act and its evidence is uniform.

**Honest non-transition discipline — PROVEN. Classification justified.** Seven recorded non-transitions with reasons (each report's §A final row; FUGUE_BASELINE.md §2). This is the capability with the cleanest per-unit evidence: every completion expressly declined the RECONCILED transition citing work-model §11/§3, and no fabricated completeness claim ever appeared despite completion pressure in every session.

**Reconciliation — NOT YET PROVEN. Classification remains justified.** No work unit has been reconciled; fugue-reconcile v1.0 has not run against live Batch N records (FUGUE_BASELINE.md §2). Nothing in Batch N changed this: the separation principle held at every completion precisely so that this capability would remain unexercised until the designated skill runs. The classification is not merely justified — it was actively preserved by seven honest non-transitions.

**Ratification — NOT YET PROVEN. Classification remains justified.** No tranche has been ratified under the current baseline; Batch M's closure and ratification (commits fea5d41a → 36ea1854) predate the Governance Core and are not governed by it (FUGUE_BASELINE.md §2). The N7 D1/D2 rulings touch ratification-adjacent territory — promotion into docs/design/ was explicitly deferred as “a ratification-stage activity” (session-log.md §6 N.9, D1 ruling) — but no ratification act occurred.

**Closure — NOT YET PROVEN. Classification remains justified.** No tranche closed under the current baseline (FUGUE_BASELINE.md §2). The closure-adjacent machinery (decor-model.md §9; work-model §11's completed act) has never executed.

**Assessment conclusion.** All nine classifications survive contact with the full seven-unit record. The PROVEN entries strengthened (creation and authority-resolution configuration coverage roughly tripled); the PARTIALLY PROVEN entry held with its unobserved sub-case precisely identified; the NOT YET PROVEN entries were deliberately preserved by the separation principle. The classification table required no correction — which, for a table built incrementally across seven sessions under an append-only discipline, is itself evidence of the classification discipline's soundness.

---

## 5 Recurring Methodology Patterns

Eight patterns are analysed below — the minimum required set. For each: origins, frequency, later appearances, strength of evidence, coverage across unit types, and a verdict on whether it is a local observation or an emergent methodology characteristic. Frequency labels follow FUGUE_BASELINE.md §3; they measure evidence strength, not truth.

### 5.1 Status authority point

**Origins.** First recorded at N2: unit status is asserted in three locations (header status line, §1 Identity table row, §12 status line) with no model rule designating one authoritative, so every transition requires manual multi-point synchronisation (N2_PROCESS_REPORT.md §C.2).

**Frequency and appearances.** Observed Three+ Times — in fact at every transition in all seven units (N2 §C.2; N3 §C.1; N1 §C.3; N4 §C.1; N5 §C.1; N7 §C.1; N6 §C.1; FUGUE_BASELINE.md §3 row 1). N3's mid-session pause widened the drift window (N3 §B.6); the friction survived every session shape, including the one-session units where synchronisation happened once (N4 §A; N5 §A).

**Strength and coverage.** The strongest frequency evidence in the record: seven-for-seven units, implementation and documentary alike (N7 §C.1 is the documentary occurrence).

**Verdict.** Emergent — a structural property of the work-unit document format, not a quirk of any session. It appears whenever a transition occurs, regardless of unit type, session shape, or authority posture.

### 5.2 Evidence-session bundle

**Origins.** First recorded at N2 §D.1: locator verification, surface mapping, transcript capture to the tranche results directory, structured evidence records, §7/§10 updates, §12 mutation entries.

**Frequency and appearances.** Observed Three+ Times — performed twice within each of the seven units (N2 §D.1; N3 §D.1; N1 §D.1; N4 §D.1; N5 §D.1; N7 §D.1; N6 §D.1; FUGUE_BASELINE.md §3 row 2). Later appearances enriched the bundle: N1 added the live-gating pattern (N1 §D.2), N4 added the derivation-provenance script (N4 §D.1), N7 added grounding-matrix generation (N7 §D.1), N6 added claim falsification to the recovery half (N6 §D.1).

**Strength and coverage.** Fourteen within-unit exercises across seven-for-seven units; the bundle is identical in structure across unit types.

**Verdict.** Emergent — and the strongest missing-skill candidate in the record: it is procedural, cross-unit, and already named as the natural core of a future `fugue-verify` (work-model.md header names fugue-verify as a future consumer; FM-7, FUGUE_BASELINE.md §7).

### 5.3 Acceptance-oracle precedence

**Origins.** Constructed in-session at N3 to answer “which is wrong — the module or the fixture?”: the accepted recorded corpus is the oracle; fixtures must match the corpus, never the reverse (N3_PROCESS_REPORT.md §C.2).

**Frequency and appearances.** Observed Three+ Times, in four distinct forms: data oracle (N3 fixture triage — 5 fixture failures corrected to corpus style, module unchanged); code oracle (N4 derivation transpose — recorded derivation wins over re-implementation; N4 §C.3); machine oracle + same-construction parity (N5 — replay against machine-readable JSON directly, per-row parity between call sites of one construction; N5 §C.2); machine oracle through the runtime implementation itself (N6 — the validated F-3 JSON replayed through `derive_completion_metadata`, 4704/4704 field checks; N6 §B.5; FUGUE_BASELINE.md §3 row 6).

**Strength and coverage.** Four applications across four units, each form escalating the prior one's rigour; implementation-unit coverage 4/6 (N3, N4, N5, N6). N7's grounding matrix is a claim-verification analogue rather than an oracle exercise, so documentary coverage is partial (analogue only).

**Verdict.** Emergent — the record's clearest example of a practice stabilising into an implicit rule through repeated successful exercise, still unrecorded in any baseline model (FM-4, Observed Three+).

### 5.4 Authority-consumption calculus for design forks

**Origins.** Constructed at N3 from the N2/N3 contrast: a fork is evidence-resolvable when it separates into a delivered baseline touching no authority-gated surface plus explicitly-authorised extensions; otherwise it is resolved by authority; non-gating forks may ride through completion recorded OPEN (N3_PROCESS_REPORT.md §C.3).

**Frequency and appearances.** Observed Three+ Times — six non-gating rides through completion across five units (N3 §8 first; N1 §8 Decision 1; N4 §8; N5 §8; N7 §8 D1/D2 — the first dual-fork unit; FUGUE_BASELINE.md §3 row 7). N6 is the boundary case that completes the pattern: its fork was neither evidence-resolvable-by-default nor authority-requiring mid-execution, because the validated design had pre-delegated the decision (§7 below).

**Strength and coverage.** Five units applied it; every application was audited at completion with the fork flagged for reconciliation review (each report's pause-and-ask items). Implementation coverage 5/6; documentary coverage 1/1 (N7 rode two forks OPEN).

**Verdict.** Emergent — the operative rule that made six-of-seven zero-authority executions possible without governance loss.

### 5.5 Resumption discipline

**Origins.** First observed at N3's mid-session pause: the resuming session re-verified every locator from the handoff before mutating records (N3_PROCESS_REPORT.md §C.4).

**Frequency and appearances.** Observed Three+ Times — four exercises of increasing scope: N3 (locators); N.8 and N.9 compaction-handoff resumptions (all handoff locators re-verified before mutation; session-log.md §6 N.8, §6 N.9); N.10 (locators *and claims* — one false negative handoff claim falsified by direct read; session-log.md §6 N.10; FUGUE_BASELINE.md §3 row 8).

**Strength and coverage.** Four exercises across three session mechanisms (mid-session pause, two clean compaction handoffs, one handoff with a false claim). The N.10 falsification is the pattern's proof of operational value: without it, a false “verified absence” would have entered the record (N6 §A6; §10.7 below).

**Verdict.** Emergent and strengthening — the only pattern whose definition expanded under operational pressure (FM-6, extended by FM-25).

### 5.6 Recorded-behaviour precedence

**Origins.** N1: the natural implementation premise (caller-supplied budget via `provider_config`) failed against a RECORDED Batch M behaviour finding (§21.7 provider-config lineage), costing one failed test cycle before correction (N1_PROCESS_REPORT.md §C.1).

**Frequency and appearances.** Observed Once (FUGUE_BASELINE.md §3 row 9). No later unit re-encountered the specific configuration — a seam carrying recorded prior-session behaviour findings that contradicted a natural premise.

**Strength and coverage.** Single occurrence; implementation-unit coverage 1/6; documentary coverage 0/1. The correction was made durable (cited in the N1 suite so future units inherit the finding — N1 §F.1), which mitigates recurrence rather than creating it.

**Verdict.** Local observation. Plausible as a general rule but unreplicated; under the frequency-as-strength rule it remains weak evidence despite its evident good sense (FM-11, Observed Once).

### 5.7 Live-evidence gating

**Origins.** N1: the LIVE crossing required an environment-dependent gate — reachability probe, declared gate, property assertions rather than persisted unverifiable content, disclosure of a non-executed skip path (N1_PROCESS_REPORT.md §C.2).

**Frequency and appearances.** Observed Twice — the gate was declared and executed at both live-gated units (N1: 51.27s crossing; N6: executed live crossing with real-payload fidelity assertions; FUGUE_BASELINE.md §3 row 10). The skip path itself was never exercised — the endpoint was LIVE at both validation times.

**Strength and coverage.** Two exercises, both implementation units (N1, N6) — the two certified-surface-interacting units; documentary coverage 0/1 (no live surface exists for N7).

**Verdict.** Moderate-strength emergent pattern, bounded by its substrate: it can only replay in units with provider-facing surfaces. Its companion disclosure obligation (validation-scope disclosure, §5.8) generalised beyond it.

### 5.8 Validation-scope disclosure

**Origins.** N4 §F.4: electing not to re-run an available cross-check suite is disclosed with its reasons, never silently dropped (the N1 suite, live-gated, not re-run in N4).

**Frequency and appearances.** Observed Three+ Times — N1's suite omission disclosed (N4 §F.4); N5's secondary-base designation (D-6 under the F primary per user direction) disclosed with reasons (N5 §F.4); N7's no-pytest-suite scope disclosed with its substitutes named (N7 §F.6); N6's declared regression scope and oracle-basis selection (E-vs-F corpus distinction) disclosed (N6 §B.5; FUGUE_BASELINE.md §3 row 12).

**Strength and coverage.** Four exercises across four units spanning implementation and documentary types — the disclosure obligation replayed in every unit that faced a scope-selection decision.

**Verdict.** Emergent — the general form of the live-gating instinct: any election about validation scope is a disclosure event.

**Pattern synthesis.** Six of the eight patterns are emergent; one is moderate (live-evidence gating, substrate-bounded); one is local (recorded-behaviour precedence). The emergent set splits into two families: structural bookkeeping patterns (status authority point, evidence-session bundle) that are artefacts of the record format itself, and epistemic patterns (oracle precedence, authority calculus, resumption discipline, scope disclosure) that are decision procedures constructed in-session and stabilised through replay. The second family is where Fugue's implicit methodology actually lives — none of its members is yet written down in a baseline model, yet all four governed real executions repeatedly.

---

## 6 Governance Load Analysis

The candidate law: **governance load scales with certified-surface interaction, not work-unit size.** First stated at N3 (N3_PROCESS_REPORT.md §H), confirmed at N4, N5, N7, and N6, and unchanged across all seven exercises (N6_PROCESS_REPORT.md §H final paragraph). This section tests it explicitly.

**Operationalising “load”.** From the process reports' §B tables, governance load has four observable components: (1) authority events consumed during execution; (2) the weight of the heaviest phase; (3) mandated validation rigour (gates declared and executed); (4) recurring per-unit overhead (status synchronisation, mutation records, session-log entries).

**The data.**

| Unit | Code delta (size proxy) | Certified-surface interaction | Mid-execution authority events | Heaviest phase | Validation rigour |
|---|---|---|---|---|---|
| N2 | 2 files, +88 lines — the smallest code delta of the batch | Modified the delegated seam (behavioural-effect authority consumed) | 1 (posture ruling) | Evidence recovery | 6 + 119 regression (N2_PROCESS_REPORT.md §B) |
| N1 | 1 module + 1 suite (18 tests) | Production transport path; zero certified-surface edits (additive) | 0 | Validation + live capture | 17 + 1 LIVE (51.27s) + declared regression 55 (N1_PROCESS_REPORT.md §B) |
| N3 | 1 module + 32 tests + contract | None (consumer-side; untouched by construction) | 0 | Validation | 32 + corpus replay 672×2 + cross-check 6/6 (N3_PROCESS_REPORT.md §B) |
| N4 | 1 module + 61 tests + contract | None | 0 | Validation | 61 + oracle replay + dark-precedent replay + cross-check 6/6 (N4_PROCESS_REPORT.md §B) |
| N5 | 1 module + 51 tests + contract | None | 0 | Validation | 51 + three-oracle replay + 1008-cell basis + cross-check 6/6 (N5_PROCESS_REPORT.md §B) |
| N7 | Zero code — a prose record + derivation script | None (zero code touched) | 0 | Evidence recovery + grounding matrix | 52/52 claims + cross-check 6/6; lowest governance load of the units (N7_PROCESS_REPORT.md §B overall) |
| N6 | 1 module + 2 surgical edits + 1 docstring amendment | Metadata authoring on certified bridge/envelope/result surfaces (additive) | 0 | Evidence recovery + validation | 25 suite incl. executed live + declared regression 316 + cross-check 6/6 + 672-row replay — the heaviest validation of the seven (N6_PROCESS_REPORT.md §B) |

**Testing the law against size.** If load scaled with unit size, N2 (smallest delta) would be lightest — it carried the batch's only mid-execution authority ruling and a three-session shape (N2_PROCESS_REPORT.md §H: 3 sessions vs N3's 1). N6 (modest code delta) would be light — it carried the heaviest validation of the seven (N6 §B overall: “four evidence artefacts incl. a live crossing and a 672-row replay”). N7 (a substantial prose artefact, 52 verified claims) would be heavy — it carried the *lowest* governance load (N7 §B overall: “Governance load was the lowest of the six units … while evidence rigour was the highest per artefact”). Size predicts none of this.

**Testing the law against certified-surface interaction.** The units that touched certified/production surfaces (N2: mutation; N1, N6: additive on production paths) are exactly the units with the heaviest validation, declared regression scopes, and (for N2) an authority event — and the event sat precisely on the behavioural-effect boundary (N2 §9 R2; FUGUE_BASELINE.md §5, Behavioural-effect authority gating). The four units with zero certified interaction (N3, N4, N5, N7) consumed zero authority events and leaned on cross-checks to *prove* the non-interference rather than assume it (N3 §B.2: “consumer-side attach touches no certified surface, so no authority is consumed”). The correlation is seven-for-seven.

**Comparative reading of N1/N3/N4/N5/N7/N6 (the designated comparison set).** N1 → N6 form a monotone story on the interaction axis: N1 (additive on production path, regression 55, live executed), N3–N5 (consumer-side, zero authority, oracle-heavy validation), N7 (documentary, zero code, lowest load), N6 (certified-surface additive, regression 316, live executed, heaviest validation). Within the zero-interaction group, load differences track evidence ambition, not governance demand: N4 and N5 had heavier *validation* phases than N3, but that is oracle engineering chosen by the units, not governance imposed on them — each report assesses the load as “necessary and efficient” with zero authority round-trips (N4 §B.2; N5 §B.2).

**One refinement the record forces.** Certified-surface interaction predicts *where load appears* (validation rigour, authority need), but N6 shows the *timing* of authority load is controllable: N6 touched certified surfaces and still consumed zero mid-execution authority events, because its validated design had pre-delegated the implementation decisions (N6 §B overall: “the pre-authoring decision disposition (A2) is a new efficiency shape: N2 paid a mid-execution ruling round-trip for the same class of behavioural-effect fork; N6 did not, because the fork's decision authority had been delegated by the design document itself”). N2-vs-N6 is a controlled comparison — same fork class, same interaction level, different authority timing — and the load total was lower where authority was pre-positioned. The refined law: certified-surface interaction determines the *magnitude and location* of governance load; whether that load lands mid-execution or at opening/authoring depends on whether authority was pre-positioned by grants or design delegation.

**The constant component.** Component (4) — per-unit overhead — is approximately invariant: status synchronisation (7/7), mutation records (7/7), evidence-session bundle (14 exercises), session-log entries (7/7). This overhead is size-independent and interaction-independent; it is the fixed cost of operating under the Work Model, and it is where the recurring friction lives (§11).

**Reasoned conclusion.** The law is supported by the full record, with the timing refinement above. Its practical significance: governance cost is predictable *before* a unit begins — from the unit's certified-surface footprint, not its estimated size — and can be shaped by pre-positioning authority. That predictability is itself a governance capability the baseline models never state but the record demonstrates seven times.

This completes the governance-load analysis; §7 turns to the authority events behind it.

---

## 7 Authority Analysis

This section evaluates every authority-consumption event in the Batch N record and classifies the modes that emerged.

**The full authority inventory.**

1. **Tranche opening (once, for all units).** Three standing-pause lifts with scopes (“no Batch N” unconditional; “no handoff-contract implementation” scoped to N6; “no cluster cognition work” scoped to N7 preparation/planning with activation excluded by the lift's own text), one carry-forward (“no ADR-RX-01 implementation”), the A2 opening authorisation verbatim, and six A3 precondition decisions including the explicit cluster-activation refusal (session-log.md §5 L156–225). This single event pre-positioned the authority that five of seven units would later rely on.
2. **N2 mid-execution posture ruling.** The batch's only authority event obtained during a unit's execution window: the A3 Implementation Posture Decision fixing ingress at the production-decorated seam (session-log.md §6 N.2, verbatim ruling). Runtime mutation had been withheld pending it (session-log.md §6 N.1).
3. **N7 D1/D2 tech-lead rulings.** Received after N7's completion and applied as recorded recommendations only — foundations-record promotion deferred as a ratification-stage activity; skeleton-docstring drift left recorded with disposition deferred to reconciliation (session-log.md §6 N.9 “Rulings received”; §6 N.10 effect line recording N7 §8 D1/D2 → RESOLVED BY RECORDED RECOMMENDATION).
4. **N6 design-delegated dispositions.** Decisions D1–D3 pre-delegated by the validated design (§6.1–§6.3) to the implementation tranche; dispositioned at authoring under the charter authority with the delegation cited (N6-work-unit.md §8; N6_PROCESS_REPORT.md §A A2/§C.5).
5. **Mid-session user direction at N5.** The response.txt validation-source direction was consumed as *evidence refining validation sources within charter scope*, explicitly not an authority event (N5_PROCESS_REPORT.md §A A2b).

**Mode classification and observed costs.**

*Authority-first (N2).* The fork is resolved by authority before implementation. Observed once. Effectiveness: the boundary was fixed before any code existed, and the ruling's precision let N3 later inherit a citable posture (C-2) without new authority (N3 §B.2). Cost: one full round-trip and a three-session unit shape (N2_PROCESS_REPORT.md §H: 3 sessions).

*Evidence-first (N3, N4, N5, N7; N1's scope fork within the A3 grant).* Posture resolved by evidence within existing grants; non-gating forks recorded OPEN and ridden through completion. Observed in five units, zero authority round-trips in four of them. Effectiveness: zero governance loss — every ride was audited at completion and flagged for reconciliation (each report's pause-and-ask items). Cost: the open-decision inventory accumulates at reconciliation (§13).

*Design-delegated disposition (N6).* Decisions pre-delegated by the governing design document; dispositioned at authoring under grants already held. Observed once. Effectiveness: the resolved-decision completion configuration achieved without any mid-execution ruling — the only unit to combine certified-surface interaction, heaviest validation, and zero round-trips (N6 §B overall). Cost: none observed; the precondition is a validated design that explicitly delegates — a structural feature the other units lacked.

**What authority patterns actually emerged?** Three findings. First, **authority is consumed at boundaries** — at tranche opening (the A1/A2/A3 event) and at behavioural-effect boundaries — and conserved everywhere else: six of seven units recorded zero mid-execution authority events (N6_PROCESS_REPORT.md §H final table, authority-events row: 0 in every unit; N2's 1 is the exception). Second, **the mode is determined by what pre-exists**: a standing pause or uncertified fork requires authority-first; a clean separation of baseline from authorised extensions permits evidence-first; an explicit design delegation enables the third mode. No unit ever invented a fourth mode or forced a fork without coverage. Third, **authority refusal is itself recorded authority**: the cluster-activation NOT APPROVED decision (session-log.md §5 A3) and the carried-forward ADR-RX pause bounded N7 and the whole tranche as surely as any grant — N7's posture was derived *from* the refusal's text (N7 §B.3: “the grant text made the posture derivable rather than decidable”).

**Frequency summary.** Authority events at opening: 1 (covering all units). Mid-execution: 1 (N2). Post-completion recommendation rulings: 1 event (N7 D1/D2). Design-delegated dispositions: 1 unit (N6, three decisions). Refusals/carry-forwards recorded: 2 (cluster activation; ADR-RX pause). The dominant pattern across the tranche is authority *conservation* — and every conservation was backed by a recorded fork or an existing grant, never by silence (work-model.md §13: authority grants are never merged, normalised, or summarised into broader permission than recorded).

---

## 8 Documentary Versus Implementation Units

N7 is the record's only documentary unit. This section compares it against N1–N6 on the five required dimensions, then determines whether documentary units require new concepts, lifecycle stages, or evidence forms.

**Governance behaviour.** Structurally identical: N7 opened under the same work-unit mechanics (Draft → Authorised → Active recorded in its §12; N7_PROCESS_REPORT.md §A A1), held the same five links with zero broken links (§G), produced the same mutation records (§B.6), and recorded the same honest non-transition (§A A5). The differences are in content, not structure: its posture was resolved from grant text (planning-only documentary form, no `-contract.md` suffix — reasoning recorded, N7 §B.3), and it carried two simultaneous open forks rather than one (§A A3).

**Evidence generation.** This is where the shapes genuinely diverge. Implementation units produce pytest suites, transcripts, and evidence JSON keyed to counts; N7 produced a grounding matrix — 52 architectural claims, each verified against its cited locator by a read-only derivation script, generated as JSON (N7 §B.5). The matrix is claim-level verification where the suites are behaviour-level verification; it extends FM-16's generated-evidence discipline from counts to claims (N7 §C.2). Its three-run iteration (31/52 → 51/52 → 52/52) was self-auditing: every intermediate failure was a verifier defect, never a claim defect, and each was fixed against source before re-encoding (N7 §B.5).

**Traceability.** All five links held, in the same form as the implementation units (N7 §G). The foundations record is a separate programme record — exactly analogous to the N3/N4/N5 contracts — cross-linked in both directions with the work unit (N7 §G, Difficult links). No traceability concept was missing.

**Validation.** No pytest suite — disclosed, never silent, with the substitutes named: the grounding matrix for claim-level verification and the N2 cross-check for certified-surface non-interference (N7 §B.6; FM-14 lineage). The cross-check discipline transferred unchanged (6/6; N7 §B.6). The Execution Model was exercised in a degenerate configuration for the first time: its stage list “visibly does not contemplate documentary units”, but its principles held by extension and the model did not mislead (N7 §E, Execution Model row).

**Authority usage.** N7 introduced a new authority form: the unit-scoped standing-pause lift whose own exclusion clause (“Cluster activation … is not granted by this lift”) binds the authorised unit as scope, quoted verbatim and applied (N7 §C.5; FM-23). Combined with the planning-only A3, this made the posture derivable from authority text with zero execution-time authority events (§B.3).

**Determination: do documentary units require new concepts, lifecycle stages, or evidence forms?**

- **New evidence forms: yes, one.** The grounding matrix (FM-19) is a genuine addition — prose records need mechanical claim verification, and nothing in the baseline models anticipated it (N7 §C.2). The derived-locator hazard (FM-20) and the citation-display path convention (FM-21) are evidence-tooling corollaries of the same discovery.
- **New authority-form concepts: yes, minor ones.** The A1-exclusion binding (FM-23) and the suffix-discipline rule for non-module artefacts (FM-22) are authority/record-class clarifications that arose only because a documentary unit faced them.
- **New lifecycle stages: no.** The Work Model's state machine ran unmodified from Draft to Complete with the Reconciled outcome reserved, exactly as for implementation units (N7 §E, Work Model row). Nothing about documentary work required a state the model lacks.
- **Verdict:** the existing models *sufficed*; the documentary configuration exposed gaps in evidence-form coverage and two record-class/authority clarifications, not in lifecycle coverage. The one visible model limitation — the Execution Model's stage list — is an observation recorded for post-tranche review, not a defect that misled execution (N7 §E).

A cross-check from the implementation side strengthens the conclusion: N6 — the other structurally novel unit — likewise required no lifecycle change, only a new decision-disposition mode (design-delegated, FM-28) and a new evidence form (absence-semantics guard, FM-27). Both novel unit shapes in Batch N stretched the models' *evidence and decision* vocabulary, not their lifecycle skeleton. That is a consistent and reassuring pattern about where future model evolution, if any, should look.

---

## 9 FM Candidate Assessment

All 28 FM items (FUGUE_BASELINE.md §7) are grouped below by evidence strength. Assessment criteria: frequency, diversity of occurrence, replay across work-unit types, and evidence quality. This is a strength assessment only — no promotion is recommended, and no FM item is dispositioned.

### Group A — strong candidates

Strong means: Observed Three+ (or equivalent multi-unit repetition), replay across unit types, and consistent primary-source evidence.

- **FM-1 (status authority point).** Seven units, every transition; implementation and documentary coverage complete; recorded independently in each report's §C before consolidation (FUGUE_BASELINE.md §7 FM-1 row; §3 row 1). The highest-frequency finding in the record.
- **FM-7 (evidence-session bundle → fugue-verify).** Seven units, twice per unit; identical structure across unit types; independently nominated by every report's §D (FM-7 row, all seven sources listed). The strongest missing-skill candidate.
- **FM-4 (acceptance-oracle precedence).** Four applications in four distinct forms across four units, each form building on the last (data → code → machine + parity → machine-through-runtime); every application's outcome independently verifiable from evidence artefacts (FM-4 row).
- **FM-5 (authority-consumption calculus).** Six non-gating rides across five units plus the N2 contrast that defines it; every ride audited at completion (FM-5 row; §3 row 7).
- **FM-6 (resumption discipline, incl. FM-25's claims extension).** Four exercises through three different session mechanisms, one of which caught a false handoff claim before it entered the record (FM-6 row; §5.5). Diversity of trigger plus demonstrated operational value.
- **FM-14 (validation-scope disclosure).** Four exercises across four units spanning both unit types; every exercise a disclosure at completion rather than a silent omission (FM-14 row).
- **FM-8 (evidence-link media span).** Recorded in six §G audits across six units, always with the same characterisation (“cosmetic, not broken”); structurally repetitive rather than incidental (FM-8 row). Strong as a *finding*; its assessed severity remains cosmetic.

### Group B — moderate candidates

Moderate means: Observed Twice, or once with multi-instance or cross-unit friction support.

- **FM-12 (live-evidence gating).** Twice, both times declared-and-executed on certified-surface units; substrate-bounded replay (FM-12 row; §5.7).
- **FM-16 (evidence-artefact anti-transcription).** Twice (N5, N6) across two different unit types — consumer-side and certified-surface — which is good diversity for a twice-observed candidate; both exercises generated counts from recorded runs with zero transcription (FM-16 row).
- **FM-15 (authored-artefact completeness).** Twice (N4 placeholder assertion; N6 wire-capture capture-list defect), both caught before evidence was recorded; assessed minor by both reports (FM-15 row).
- **FM-26 (fixture-style pinning from the recorded oracle).** The FM row says Observed Once, but its underlying friction is twice-observed across two units (N3's five-failure triage; N6's single-fixture catch — baseline §4 fixture/corpus-style row), which makes it stronger than its FM frequency label suggests (FM-26 row; §11).
- **FM-9 (pytest invocation requirement).** Twice, both within N2; a repository quirk rather than governance load — moderate as repository-conventions material only (FM-9 row).
- **FM-24 (update-rule completeness).** Observed Once, but self-observational with precise evidence (the v1.5 omission, the v1.6 repair, the v1.7 full-pass execution), and its class was immediately re-demonstrated elsewhere (see the bookkeeping divergences below) (FM-24 row).

### Group C — insufficient evidence (Observed Once, no replay)

Single-occurrence items. Several are high-impact; under the frequency-as-strength rule their evidence remains weak until replayed. No assessment of importance — only of evidential strength.

- **FM-2 (anti-circularity).** One occurrence, but the highest-impact single finding in the record (it prevented a compliant-but-empty implementation before any code existed; N2 §C.1). One unit, one shape.
- **FM-3 (no-op guard naming).** One occurrence, same session and finding as FM-2 (N2 §C.3).
- **FM-10 (dating authority).** One occurrence; the underlying question (which clock is authoritative) remains genuinely UNKNOWN — the finding is well-evidenced but unresolved by design (FM-10 row; baseline Freeze Integrity Baseline dating-discrepancy note).
- **FM-11 (recorded-behaviour precedence).** One occurrence; plausible but unreplicated (§5.6).
- **FM-13 (derivation-provenance reuse).** One occurrence in the FM table (N4); see the bookkeeping note below.
- **FM-17 (real-corpus schema discovery + smoke-before-suite).** One occurrence; assessed minor (N5 §C.4/§C.5).
- **FM-18 (append-discipline reinforcement).** One near-miss, corrected before harm (N5 §B.6).
- **FM-19 (grounding-matrix evidence form).** One occurrence, single unit type; the trend note (would recur for any documentary unit) is expectation, not evidence (N7 §C.2).
- **FM-20 (derived-locator hazard).** One session, four instances — high per-instance impact (4/4 wrong until direct read) but zero cross-unit diversity (N7 §C.3).
- **FM-21 (citation-display path convention).** One occurrence, repository-quirk class (N7 §C.4).
- **FM-22 (suffix discipline).** One occurrence; first unit to face the classification question (N7 §C.6).
- **FM-23 (A1-exclusion binding).** One occurrence in the FM table (N7); see the bookkeeping note below.
- **FM-25 (handoff-claim falsification).** One occurrence — but the one whose effect (a false absence claim caught pre-record) most deserves replay (N6 §C.2).
- **FM-27 (absence-semantics shape guard).** One occurrence; an elegant repurposing with a single data point (N6 §C.3).
- **FM-28 (design-delegated decision dispositions).** One occurrence — the third authority mode; high conceptual importance, single-unit evidence (N6 §C.5).

**Evidence-quality observation: frequency bookkeeping divergences.** Cross-referencing the FM table against the process reports reveals three cells whose frequency labels appear stale relative to their own sources — the exact FM-24 class of omission: (1) FM-1's evidence cell lists six report references but omits N5_PROCESS_REPORT.md §C.1/§F.1, which exists and records the finding as the fifth consecutive unit; (2) FM-13's table row is Observed Once (N4 only), yet N6_PROCESS_REPORT.md §E cites FM-13 for the classifier-reuse exercise (“classifier reused, not re-implemented — FM-13”), a second exercise recorded under FM-4's row instead; (3) FM-23's table row is Observed Once (N7 only), yet N6_PROCESS_REPORT.md §E records a second exercise (“FM-23's exclusion binding rule, now exercised from the implementation direction”). These are recorded here as observed divergences between the FM table and the reports; per the session's prohibitions they are not corrected in the baseline and no disposition is assigned. Their methodological significance is positive as well as cautionary: the divergences show the reports are the primary evidence and the FM table is a derived index — reconciliation should treat the reports, not the index, as authoritative when re-assessing FM strength.

**Assessment summary.** 7 strong / 6 moderate / 15 insufficient-by-frequency. The strong group is dominated by bookkeeping and evidence-procedure findings — precisely the activities `fugue-verify` would formalise — while the most conceptually significant items (anti-circularity, design-delegated dispositions, absence-semantics guards) remain single-observation candidates. Batch N has built a large candidates ledger with a narrow replayed core; that asymmetry is itself a finding about what one tranche can and cannot prove.

This completes the friction record's precursor; §11 classifies the friction observations, and §12 turns to what Batch N never exercised.

---

## 10 Methodology Successes

The seven successes the record most needs to answer for, with why each mattered. Sources: FUGUE_BASELINE.md §5 and the underlying reports.

**10.1 Anti-circularity handling (N2).** The decisive discovery that authoring governance metadata from the artefact carriage would be circular — ungoverned contexts fail CR-08 before any writer could matter; governed contexts make artefact-sourced authoring a no-op (N2 §B.1/§C.1). Why it mattered: it was found *before implementation*, from source evidence, and it eliminated a compliant-but-empty change that would have passed every test. The no-op guard it exercised (work-model §11's behavioural-effect requirement, N2 §C.3) means the catch was the governance framework working as designed, not luck.

**10.2 Corpus-as-oracle validation (N3, generalised N4–N6).** The F-2 corpus replay converted “the port looks right” into measured fidelity — the module reproduces the recorded Batch M analysis exactly on both models, 672 rows each (N3 §B.4). Why it mattered: the same instinct then scaled through four forms (§5.3), culminating in N6's replay through the runtime derivation itself — 4704/4704 field checks with a single derivation source of truth (N6 §B.5). The tranche's consumer-side units were validated by *measured parity with recorded behaviour*, not by reviewer judgement.

**10.3 Honest non-transition discipline (all seven).** RECONCILED was never forced despite completion pressure in every session; each §12 records the refusal with its reason (work-model §14 applied seven times; FUGUE_BASELINE.md §2). Why it mattered: it preserved the reconciliation capability's integrity — the entire deferred inventory reaches reconciliation un-dispositioned, exactly as the separation principle (execution-model §8) requires. Seven-for-seven is the record's most uniform evidence.

**10.4 Authority conservation (N3, N4, N5, N7, N6; rooted in N2's boundary).** Zero authority round-trips in six of seven units without governance loss — every fork either evidence-resolvable within grants or recorded OPEN with options and decision authority (N3 §B.2; FUGUE_BASELINE.md §5, Evidence-first authority conservation). Why it mattered: it demonstrates the calculus pattern (§5.4) operating at tranche scale, and it kept the authority budget for the two events that genuinely needed it — the N2 posture ruling and the tranche-opening grants.

**10.5 Replay fidelity (N3–N6).** Every oracle-bearing unit reproduced its recorded oracle exactly: N3 (container distributions, both ledgers), N4 (counts and observations, derived independently — not copied; 1113 observations each), N5 (all three oracle blocks incl. machine-readable replay with zero transcription), N6 (672/672 rows, 4704/4704 field checks, coverage 1.0, through the implementation itself). Why it mattered: fidelity claims became checkable artefacts rather than assertions, and the evidence artefacts themselves were generated from recorded runs (FM-16) so the evidence chain has no hand-typed links.

**10.6 Grounding-matrix verification (N7).** Every prose claim in a documentary record was mechanically verified — claim → file → locator → marker → verified — with the matrix's loud failures catching two verifier defects and one matching defect before any false verification could be recorded (N7 §B.5; FUGUE_BASELINE.md §5, Self-auditing evidence tooling). Why it mattered: it proved evidence discipline extends beyond code — a prose planning record was made as checkable as a test suite, and the tooling verified its own targets in the process.

**10.7 Handoff-claim falsification (N6).** The compaction handoff asserted a negative (“no exact-shape metadata assertions in integration/dark”); direct read falsified it — S4-integration L284–292 exists and is the only exact-shape assertion repo-wide (N6 §A6/§C.2). Why it mattered on three levels: a false “verified absence” was kept out of the record; the underlying safety conclusion was restated on its true, stronger basis (absence semantics) rather than the handoff's wrong reason; and the pre-existing certified assertion was repurposed as a positive guard for the new unit's core semantics (N6 §C.3). Resumption discipline graduated from verifying locators to verifying claims.

**Why these seven, as a set.** They are all instances of one property: Fugue's records make claims checkable — by oracles, by matrices, by direct reads, by refusal-to-transition — so that error is caught by structure rather than by vigilance. Every success above caught its target *before* it could enter the record or the codebase.

---

## 11 Methodology Friction

All friction from baseline §4 and the reports' §B/§C, classified by type and recurrence. No fixes are proposed (per the assessment rules); classification only.

**Governance friction.**

- *Three-point status synchronisation* (header/§1/§12) — recurring; every transition in every unit; the record's dominant friction (§5.1).
- *Evidence-link media span* (code citations ↔ transcripts ↔ evidence JSON ↔ contracts connected by cross-reference, not structure) — recurring, six §G audits, consistently assessed cosmetic (FM-8).
- *Append-discipline near-miss* (the N5 completion edit initially replaced the §12 opening record) — isolated; corrected before further writes; rule validated by near-miss (FM-18; N5 §B.6).
- *Mid-session pause record-consistency window* (N3: evidence written, records pre-completion until resumption) — isolated; no drift actually occurred (baseline §4; N3 §A).

**Repository friction.**

- *Handoff-provided locators arrive unverified* — recurring across seven record sessions; drift found three times plus one false claim (N.1's five corrections; N3's `_normalize_response` drift; N4's F-2 locator drift; N.10's falsified claim; baseline §4 handoff row). Environmental in origin (handoffs are how sessions change) but now mitigated by the resumption discipline (§5.5).
- *`python -m pytest` invocation requirement for non-package directories* — environmental quirk; twice within N2, then applied without rediscovery (FM-9).
- *Citation-display vs on-disk path convention* — environmental; 21/52 grounding claims failed on path resolution alone before the fix (FM-21; N7 §C.4).
- *Identifier namespace collisions* (“R5” carries three meanings in the Batch M corpus) — isolated; resolved by the cited-row rule, never the bare ID (baseline §4; session-log.md §6 N.1 L292).

**Tooling friction.**

- *Derived-locator hazard* (search-tool block ranges are not line numbers) — tooling-induced, one session, four instances, all caught by the matrix's loud failures (FM-20).
- *Grounding-matrix verifier defects* (path mapping; line-wrap marker) — isolated, self-caught within the same session (N7 §B.5).

**Evidence friction.**

- *Fixture/corpus style mismatch* (`**label**:` vs `**label:**`) — recurring; twice (N3's five failures; N6's one-fixture catch), with the second instance costing almost nothing because the first was recorded (FM-26; baseline §4).

**Documentation friction.**

- *Skeleton-docstring drift* (“No logic is implemented” over implemented policy bodies, ×2 sites) — isolated as an event, recorded not fixed by explicit tech-lead recommendation (D2); a documentation-vs-implementation contradiction surfaced and preserved as a reconciliation datapoint (N7 §C.1; session-log.md §6 N.9 D2 ruling).

**Recurrence classification.** Recurring: status synchronisation, evidence-link span, handoff-locator overhead, fixture-style mismatch. Isolated: the append near-miss, the pause window, the namespace collision, the verifier defects, the docstring drift. Environmental: the pytest invocation, the path convention, the derived-locator hazard (tooling), the handoff mechanism itself. The recurring set is concentrated in record *bookkeeping* (status points, media spans) and record *inputs* (handoff locators, fixture conventions) — not in governance decisions, authority handling, or validation design, which produced no recurring friction at all in seven units.

---

## 12 Unresolved Questions

The genuinely unproven areas, with exactly why each remains so.

**Reconciliation.** No unit reconciled; fugue-reconcile v1.0 exists but has never run against live records (FUGUE_BASELINE.md §2). Everything downstream of it is consequently unexercised: work-model §10 dispositions, the §6 return-to-Active path, decor-model §8 dispositions, and the first real consumption of the seven units' deferred inventory.

**Ratification.** Unproven under the current baseline — Batch M's ratification predates the Governance Core (FUGUE_BASELINE.md §2). The N7 D1 ruling explicitly frames docs/design/ promotion as ratification-stage (session-log.md §6 N.9), so the first ratification will also face the first promotion decisions.

**Closure.** Unproven; the decor-model §9 closure rule and work-model §11's completed act have never executed as acts rather than reserved outcomes.

**Hard-stop pause-and-ask.** Never observed — neither a sub-30 confidence stop-and-wait nor a mid-execution halt pending user input (FUGUE_BASELINE.md §6, Core and Execution rows). Why: every fork encountered was resolvable within grants, non-gating, or already covered; no evidence state ever dropped below the proceed threshold. The path exists in the models but has never been walked.

**Compatibility mode.** Never exercised — the core was present and read in every session; the core-missing warning path (SKILL.md, Compatibility Mode) has no live evidence.

**Live-skip path.** Declared twice (N1, N6) and never executed — the endpoint was LIVE at both validation times, so the skip-with-disclosure branch remains unexercised (FUGUE_BASELINE.md §6, Execution row).

**DECOR mutation during execution.** Never needed — no new DECOR items were discovered in any unit, so decor-model §7's evolution rules are unevidenced (FUGUE_BASELINE.md §6, DECOR row).

**Dating authority.** Which clock is authoritative for programme-record dating remains UNKNOWN (FM-10; baseline Freeze Integrity Baseline dating-discrepancy note) — a genuine unknown carried, not resolved, under Directive 1.

**Mid-execution scope/authority changes.** Never required — work-model §8's scope-adjustment path is unevidenced, benignly (no unit needed it).

The pattern across all nine: the unproven surface is almost entirely the *lifecycle above Complete* plus the *failure paths*. Batch N exercised success paths exhaustively and failure paths not at all — because nothing failed in a way that required them.

---

## 13 Reconciliation Readiness Assessment

Readiness is assessed only; nothing is reconciled, dispositioned, or pre-assigned. The word RECONCILED appears below solely as the name of the unexecuted lifecycle act.

**Input completeness.** All seven charter units are COMPLETE with evidence, and the batch status is recorded (session-log.md §6 N.10: “all seven charter work units N1–N7 COMPLETE”). Each unit's five links were audited at completion with zero broken links across seven audits (§G sections). The reconciliation links are uniformly and honestly empty (each report's §A final row) — the exact state fugue-reconcile expects to consume.

**The open-decision inventory reconciliation will face.** Recorded and flagged at each completion: N1 §8 Decision 1 (CLI Mode B transport wiring) plus the §9 R1 scope-interpretation review request; N3 §8 (runtime-carriage posture fork); N4 §8 (runtime-normalisation fork); N5 §8 (in-recovery-posture fork); N7 §8 D1/D2 — rulings received and applied as recorded recommendations, status RESOLVED BY RECORDED RECOMMENDATION, carried to reconciliation with original fork records retained (session-log.md §6 N.9; §6 N.10 effect line); N6 §7 Unknowns residual plus the D1/D2 dispositions flagged for review (session-log.md §6 N.10 pause-and-ask items). Every item carries options and a recorded decision authority — the work-model §4 requirement for open decisions held.

**Carried risks and disclosures.** N7 §9 R5 (reconciliation classification of a documentary unit) and R6 (scope interpretation of “cluster execution architecture”) are explicitly flagged for reconciliation; N2 §9 R3 remains OPEN beyond the N2 path (repo-wide census outside N2 scope); disclosed limitations include the never-exercised live-skip path, N1's unpersisted live response text, and N4's disclosed omission of the N1-suite re-run.

**Structural readiness.** The record classes are clean — programme records live in conversation_history/HITL-3/Batch-N/, results under tests/results/HITL-3/Batch-N/, working state in .fugue/state/ (N-R7; session-log.md §1). Freeze integrity was verified twice during N.10 with all four hashes matching (session-log.md §6 N.10, pre-mutation and session-end). The reconciliation skill exists in designed form (fugue-reconcile v1.0; .fugue/FUGUE_ARCHITECTURE_V1.md §8) but has zero live executions — its five-state dispositions and routing rules are untested against real records.

**Readiness conclusion.** The execution-side record is complete, internally consistent, and correctly shaped for reconciliation: every unit Complete, every fork flagged, every deferred item carrying a recorded destination or decision authority. Readiness of *inputs* is high, supported by the seven §G audits and the uniform honest-empty reconciliation links. Readiness of *mechanics* is unknown by definition — the dispositions, the return-to-Active path, and the DECOR/work-unit reconciliation rules will execute for the first time when it runs. Can Batch N proceed to reconciliation? The evidence supports that the record is ready to be consumed; whether the consuming process behaves as designed is precisely the capability whose first live test this will be.

---

## 14 Final Assessment

**1. What did Batch N prove?**

That Fugue's execution-layer governance holds across every unit shape tried: five-link traceability in seven of seven units with zero broken links; state machines run without skips; mutation discipline without a single violation (one near-miss, caught); evidence discipline including generated-from-recorded-runs artefacts; and honest non-transition seven times. It proved the emergent load law — governance load scales with certified-surface interaction, not unit size — and demonstrated all three authority modes, with authority conserved in six of seven units. It proved the models absorb novel shapes (documentary, validated-contract) without lifecycle change, and that two distinct completion configurations are both normal.

**2. What did Batch N partially prove?**

Pause-and-Ask: restraint and surfacing are proven; the hard-stop path is not. The Governance Core: citation, surfacing, labelling, and mutation discipline are proven at unit scope; sub-30 stops and compatibility mode are not. The Execution Model: four configurations exercised; the live-skip path and firing pause conditions are not. The evidence-session bundle: universal in practice, unformalised in any skill. Acceptance-oracle precedence: four replayed forms, still unwritten in a baseline model.

**3. What remains unproven?**

The entire lifecycle above Complete: reconciliation, ratification, closure, return-to-Active, DECOR evolution, reconciliation dispositions in both models. The failure paths: hard stops, compatibility mode, the live-skip branch. And per-item replay for the high-impact single observations (anti-circularity, design-delegated dispositions, absence-semantics guards, handoff-claim falsification).

**4. What findings appear strongest?**

By frequency and diversity: the status authority point (7/7 units, every transition) and the evidence-session bundle (14 exercises, 7/7 units) — both structural, both proven by uniform recurrence. By conceptual weight with multi-form replay: the acceptance-oracle precedence (four escalating forms) and the certified-surface load law (seven-for-seven, tested from both directions in §6). By demonstrated operational value in a single event: the handoff-claim falsification — one instance that prevented a false absence from entering the record.

**5. What should reconciliation pay closest attention to?**

- **The open-decision inventory** (§13) — nine-plus items across six units, each with options and recorded authority; this is the bulk of reconciliation's disposition workload, and N7's D1/D2 arrive pre-routed as recorded recommendations.
- **The documentary unit's classification questions** (N7 §9 R5/R6) — how a zero-code unit and its foundations record are dispositioned is the first exercise of reconciliation against a unit shape the execution models absorbed but reconcile has never seen.
- **The reports-versus-index relationship** (§9) — the FM table's three stale cells show the process reports are primary evidence; reconciliation should re-assess from reports and work units, not from derived indexes.
- **The certified-surface units' regression claims** (N2's 125, N1's 55+LIVE, N6's 316+LIVE+672-row replay) — these are the units whose recorded validation reconciliation must verify against results artefacts, and the N6 suite's absence-semantics guard is the recorded regression evidence for the tranche's final certified change.
- **The five-link tables as recorded in the work units** — the governed records, not the process reports' summaries of them; every audit to date was performed at completion, and reconciliation is the designated independent check.
- **What must not be lost in promotion:** the disclosed limitations (live-skip, unpersisted live text, not-re-run suites) and the preserved drift (D2) are reconciliation inputs, not defects — the record's honesty is an asset to carry forward, not noise to clean.

**Closing judgement.** Batch N set out to execute production work under a frozen methodology and to observe the methodology operating. Both happened: seven units delivered under a baseline that never moved (freeze hashes verified at every check), and the observation produced a candidates ledger whose strength profile — a narrow replayed core, a wide single-observation frontier, and an entirely unexercised lifecycle above Complete — is the honest measure of what one tranche can teach. The methodology's next proof does not lie in another work unit; it lies in whether reconciliation can consume this record as cleanly as the record was built to be consumed.

---

**Prepared by:** Zed (Fugue Governance Core)
**Session:** N.11, 2026-10-07 (per system clock)
**Document class:** methodology assessment — analysis only (not reconciliation, ratification, closure, baseline evolution, or FM disposition)
**Sources:** FUGUE_BASELINE.md v1.7; N1–N7_PROCESS_REPORT.md; session-log.md §1–§6; decor-model.md v1.0; work-model.md v1.0; execution-model.md v1.0; SKILL.md (Governance Core v1.0)
**Companion artefacts:** FUGUE_BASELINE.md (methodology chronology — unchanged); session-log.md (execution chronology — N.11 entry appended); the seven work units and process reports (unchanged)