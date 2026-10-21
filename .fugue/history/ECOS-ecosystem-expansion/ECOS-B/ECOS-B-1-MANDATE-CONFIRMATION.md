# ECOS-B:1 — Mandate Confirmation

```text
Work unit:      ECOS-B:1 (canonical identifier, FM-M2 / ruling B-R7)
Friendly name:  Mandate Confirmation
Tranche:        ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-19
Session:        ECOS-B-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only documentary work unit — no code, test, spec, grammar, or protected-area (`docs/architecture|design|adr`) writes; no work commissioned beyond ECOS-B:1–5; C-1/C-2/C-3 untouched (B-R4); BQ-1 not addressed here (ECOS-B:5 deliverable); standing pauses unchanged (A1); ECOS-A records protected and cited by `path + locator` only; suite untouched (documentary WU — the suite-green clause was not exercised; no failures observed because nothing ran).

---

## 1. Purpose of This Work Unit

The opening authority commissioned five investigation work units before any implementation activity (Additional Opening Direction, 2026-10-19). **ECOS-B:1** confirms the ECOS-B mandate on evidence, so that ECOS-B:2–5 operate from a single confirmed statement rather than reconstructed intent — and so any mandate defect surfaces before census work begins. This unit re-derives the mandate from the authoritative record set, verifies its internal consistency, and records what it requires, what it does not require, its gates, and its closure obligations.

## 2. Method — Evidence Sources Consumed (priority order, with locators)

1. **Opening records (this directory):** `session-log.md` §2 (rulings), §4 (scope/non-goals), §5 (verbatim grants) · `DECOR.md` (B-R1…B-R8; mandate; routed items; exit expectations) · `active-tranche.md` (working-state marker) · `TRANCHE_OPEN_SUMMARY.md` (informational, FM-M1).
2. **Authority directive, 2026-10-19** — "ECOS-B Charter Evaluation Ruling and Tranche-Open Authorisation Basis" (APPROVED WITH AMENDMENTS; B-1…B-8; BQ-1; Authority Opening Direction; Additional Opening Direction ECOS-B:1–5) — captured verbatim in `session-log.md` §5.
3. **Programme artefacts:** `programme-completion-model.md` §2 (O2 row), §4 (CC1–CC8) · `programme-map.md` §3 (ECOS-B row), §5 (topology standing — starting, not frozen) · `programme-debt-register.md` §A1–A3, §C1–C6, §E, §B17.
4. **TIER-1 charter (consumed as amended):** `ECOS-A/SUCCESSOR_TRANCHE_CHARTER.md` §2 (identity), §3 (strategic objective — as amended by B-R2), §6/§10 (candidate streams — reclassified by B-R4), §7 (non-goals), §9 (preconditions — dispositioned at opening), §11 (success criteria), §12 (deferred work), §13 (risks).
5. **ECOS-A closure evidence (protected; cited by locator):** `ECOS-A/closure-record.md` §9 (O2–O9 remain open), §10 (programme vision PARTIAL by recorded design; verified baseline inherited), §14 item 7 (per-surface provenance precedent) · `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2 (ECOS-B baseline inputs), §10 (unresolved capability questions), F-5 (CLI freshness) · `ECOS-A/ratification-record.md` (Tier-6, 2026-10-19) · `ECOS-A/SUCCESSOR_INPUTS.md` §7 (consumption notes — no routed row names ECOS-B as a destination).
6. **Governance records:** `.fugue/history/governance/FM-M1_M2_RATIFICATION_DIRECTIVE.md` (DRAFT, not binding) · `.fugue/history/governance/FM-M1_M2_TRIAL_EVIDENCE.md` Entry 1 (B-R6 answer).

## 3. The Recorded Mandate (verbatim basis)

**A2 — opening authorisation (verbatim, `session-log.md` §5):**

> "Authority authorises: fugue-tranche-open, ECOS-B, Lowering Pipeline Unification, under an evidence-first posture. The charter is APPROVED WITH AMENDMENTS."

**Authority posture (B-R1, verbatim ruling):** the implied charter premise "The lowering pipeline requires unification" is replaced with "The lowering estate requires classification and evidence-based assessment of O2 outcomes." Authority does not yet accept that unification work exists; it accepts only that O2 remains UNSATISFIED at programme level.

**Programme locus (O2, verbatim, `programme-completion-model.md` §2):** "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved" — tranche frame locus ECOS-B. Status: UNSATISFIED at programme level (`ECOS-A/closure-record.md` §10: "O2–O9 remain open… all UNSATISFIED at programme level").

**Binding rulings:** B-R1…B-R8 as recorded in `DECOR.md` §Governance Rulings (not duplicated here; the DECOR governs).

**Inherited baseline the mandate operates on (facts, `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2; fresh-verified 2026-10-19):** single lowering authority `chord/lowering/` including the `scena_provenance.py` per-surface-provenance precedent inside the lowering authority; single semantic authority `chord/ir/types.py` (AO-1) and single execution spine (AO-3); ratified digest posture option (b) with executed-path C1–C5 evidence; stable known-red suite baseline with fully-attributed failures; intact retirement boundary. Freshness note: CLI functional evidence is freshness-bounded (F-5) — any ECOS-B surface touching the CLI must re-verify functionally, not by presence.

## 4. Confirmed Mandate Statement

> ECOS-B operates under an evidence-first mandate: **determine what constitutes "One Lowering Pipeline" under O2** by classifying the lowering estate — its authorities, paths, executed/dormant status, ownership boundaries, and authority competition — and answering **BQ-1** (is O2 fundamentally an authority problem or an implementation problem?) with recorded evidence, **before any implementation stream is commissioned**. Authority does not accept that unification work exists. Candidate streams C-1/C-2/C-3 are potential outcomes requiring per-stream classification. No convergence, retirement, consolidation, or ADR-amendment stream may be commissioned until ECOS-B:5 reports. The mandate is bounded by rulings B-R1…B-R8, standing pauses (nothing lifted), the B-R8 non-goals, and the FM-M1/FM-M2 trial obligations carried through the full lifecycle.

## 5. What the Mandate Requires

| # | Requirement | Basis |
|---|---|---|
| 1 | Operate evidence-first: classification before any implementation | B-R1; A2 posture |
| 2 | Determine O2's meaning — one implementation, one authority, one ownership boundary, one canonical lowering path, or another evidenced interpretation — as mandatory opening scope | B-R2 |
| 3 | Deliver the discovery-first census: lowering authorities; lowering paths; executed vs dormant; ownership boundaries; authority competition | B-R3; via ECOS-B:2–4 |
| 4 | Answer BQ-1 with recorded evidence before any implementation commissioning | B-R5; via ECOS-B:5 |
| 5 | Classify C-1 (round-trip evidence programme), C-2 (provenance-carriage generalisation), C-3 (digest-posture completion) per stream: Required / Partially required / Already satisfied / Superseded by classification | B-R4 |
| 6 | Carry the FM-M trial obligations: FM-M1 summaries produced and usefulness evidence gathered (open-summary item answered 2026-10-19 — evidence record Entry 1; close summary at closure); FM-M2 canonical identifiers on all new work | B-R6, B-R7; register §B17 |
| 7 | Maintain governance posture: standing pauses untouched; non-goals verbatim; suite failures raised, surfaced, and attributed; known-red owners unchanged (XM8 → programme closure; S7 → ECOS-D) | A1; B-R8; AC3; charter §13 |
| 8 | Deliver standard closure: reconciliation, closure record, Tier-6 ratification, `TRANCHE_CLOSE_SUMMARY.md` — under unchanged closure/ratification criteria | DECOR exit expectation 8; FM directive |

## 6. What the Mandate Does Not Require

| # | Boundary | Basis |
|---|---|---|
| 1 | No unification implementation is commissioned by this mandate — authority does not accept that unification work exists | B-R1 |
| 2 | No convergence, retirement, consolidation, or ADR-amendment stream until ECOS-B:5 reports — and thereafter only where evidence requires and authority separately commissions | B-R3, B-R5; Additional Opening Direction |
| 3 | No absorption of the B-R8 domains: XM8 reconciliation · programme-close work · distributed substrate · mesh · Sutarti · provider-path formalisation · registry consolidation · ADR-RX-01 implementation | B-R8 (verbatim) |
| 4 | No absorption of ECOS-D-owned items (register §A1 CLI Mode B family; E1 S7 stale pin) or any of the 14 routed deferred rows — destinations unchanged | A-R2; charter §12; `SUCCESSOR_INPUTS.md` §1/§7 |
| 5 | No pause lifts, no charter-document amendment, no reopening of ECOS-A ratified determinations (AO-1..AO-5; ADR-0094; ADR-0078 conditioned C1–C5) | A1; charter header; ratification record |
| 6 | No HITL-4/multi-node validation; no per-surface semantic forks — no hidden compatibility architecture, secondary execution paths, or new lowering authorities | Charter §7; AO-1/AO-5 |
| 7 | No XM8 refreeze or manifest work (programme-close owned; no tranche-level refreeze) | Register §E3/FC-E3; A1 |

## 7. Gates and Sequencing

- **Gate 1 (BQ-1 gate):** no implementation commissioning until ECOS-B:5 reports (B-R5; Additional Opening Direction).
- **Gate 2 (classification gate):** no C-stream commissioning until per-stream classification is recorded (B-R4).
- **Gate 3 (pause gate):** any standing-pause lift is its own separate recorded authority act (A1; AC3/CC6).
- **Sequencing:** ECOS-B:1 (this unit, COMPLETE) → ECOS-B:2 Lowering Authority Inventory → ECOS-B:3 Lowering-Path Census → ECOS-B:4 Lowering Ownership Census → ECOS-B:5 O2 Interpretation Assessment. ECOS-B:2–4 are read-only surveys; whether any may proceed in parallel is an execution-planning choice with no implementation dependency — default is the directed order.

## 8. Consistency Verification

| # | Check | Result |
|---|---|---|
| V1 | Identity chain — A2 grant ↔ `active-tranche.md` ↔ `session-log.md` §1 ↔ DECOR anchor | AGREE — ECOS-B, Lowering Pipeline Unification, branch ECOS, evidence-first posture, DECOR-ECOS.2 |
| V2 | Authority posture vs programme record — B-R1 ↔ completion-model §2 (O2 locus) ↔ `closure-record.md` §10 (O2 UNSATISFIED at programme level) | AGREE |
| V3 | Strategic objective — B-R2 interpretation vs charter §3 as written | DIFFERENCE ALREADY SURFACED AND RESOLVED BY RULING — opening authority authoritative; charter document unamended on disk (DRAFT / NOT APPROVED); no new conflict |
| V4 | Candidate streams — charter §6/§10 ↔ B-R4 | AGREE — C-1/C-2/C-3 reclassified as potential outcomes; C-4 (suite-baseline maintenance) stands as a standing tranche obligation, not a commissioned stream |
| V5 | Non-goals — B-R8 ↔ charter §7 | AGREE — B-R8 is the binding reinforcement; charter §7's additional items (ECOS-D routed items, HITL-4, retirement execution, forks) carried without contradiction |
| V6 | Topology — `programme-map.md` §3/§5 ↔ tranche map ↔ session-log lineage | AGREE — deps ECOS-A (CLOSED 2026-10-19); starting topology not frozen; no amendment needed or made |
| V7 | Success criteria — charter §11 interpreted through the rulings | AGREE — §11(a) single-lowering-authority census aligns with B-R3; §11(b) round-trip/provenance evidence = C-1/C-2 potential outcomes pending B-R4 classification (not assumed); §11(c) suite baseline and §11(d) no-hidden-compatibility-architecture stand; §11 strategic success (O2 evidence posture at closure consumable by ECOS-C/ECOS-D) is outcome-neutral under the classification posture |
| V8 | Debt/obligation consumption — register §A1–A3, §C, §E, §B17 ↔ A3 grants ↔ DECOR routed items | AGREE — §A1→ECOS-D (A-R2); §A2 unchanged; §A3 exercised (P-S re-adoption); §C1–C6 in force; §E destinations unchanged (E3 → programme closure); §B17 trial carriage; P6 discharge recorded in activation artefacts |
| V9 | FM-M trial posture — B-R6/B-R7 ↔ directive ↔ evidence record | AGREE — B-R6 answered (Useful: Yes; Sufficient: Mostly; improvement candidate recorded, non-binding — `FM-M1_M2_TRIAL_EVIDENCE.md` Entry 1); B-R7 operational (this unit carries canonical ID ECOS-B:1); ratification deferred to post-closure review |

## 9. Deliberate Unknowns (correctly scoped — not mandate defects)

| # | Unknown | Resolution path |
|---|---|---|
| U1 | What the lowering estate actually contains — authorities, paths, executed/dormant, ownership, competition | ECOS-B:2–4 (B-R3) |
| U2 | The BQ-1 answer — authority problem vs implementation problem | ECOS-B:5 (B-R5) |
| U3 | C-stream classifications (C-1/C-2/C-3) | ECOS-B:5 output under B-R4 |
| U4 | What O2 means under the programme completion model | ECOS-B:5 (B-R2 mandatory opening scope) |

These are recorded as `Unknown` per the Governance Core anti-hallucination rules. They are the tranche's **mandated discovery scope**, anticipated by the mandate itself (B-R2/B-R3/B-R4/B-R5) — the mandate is not defective for leaving them open; it is defective only if they were presumed answered, which the rulings prohibit.

## 10. Confirmation Verdict

**The ECOS-B mandate is CONFIRMED: coherent, complete for opening scope, and actionable.** Every requirement traces to a verbatim authority grant or binding ruling; every boundary traces to A1, B-R8, or the ratified ECOS-A baseline; the nine consistency checks above found no new contradictions (the single charter-vs-ruling difference was already surfaced at opening and is resolved by the ruling per B-R3 of the verification table — V3). The deliberate unknowns are correctly scoped to ECOS-B:2–5.

**ECOS-B:2 (Lowering Authority Inventory) is next**, followed by ECOS-B:3–5. No implementation commissioning occurs before ECOS-B:5 reports.

## 11. Follow-On

- ECOS-B:2 — Lowering Authority Inventory (next; commissioned, not yet started)
- ECOS-B:3 — Lowering-Path Census · ECOS-B:4 — Lowering Ownership Census · ECOS-B:5 — O2 Interpretation Assessment (BQ-1)
- Session-log entry: `session-log.md` §6 (Work Unit Log) records this unit's completion.

*End of ECOS-B:1 record.*