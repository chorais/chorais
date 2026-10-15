# READINESS-DETERMINE PROJECT ARTEFACT INTEGRATION REPORT

**Status:** COMPLETE — methodology implementation only
**Date:** 2026-10-15 (FM-10 dating caveat applies to all dates)
**Scope:** Phase 3 of `PROJECT-ROADMAP-INTEGRATION-PROPOSAL.md` — findings R4-a and R4-b implemented in `readiness-determine` (v0.1 Draft → v0.2) under Governance Core v1.1.
**Non-goals honoured:** This exercise was not a readiness determination, not a programme open, not a programme close, not a roadmap amendment, and not a governance proposal. No skill other than `readiness-determine` was modified.

---

## 1. Summary of Changes

All changes are in `chorais/.agents/skills/readiness-determine/SKILL.md`.

| # | Change | Where | Corresponds to |
|---|---|---|---|
| 1 | Governance Core binding section added (bound to `fugue-governance/SKILL.md`; Project Artefact rules named: positioning never authority, records precedence, §5 contradiction format) | New section after skill header | Compliance enabling — the skill previously had no core-binding declaration, unlike sibling programme-governance skills |
| 2 | **Project Roadmap added as optional contextual input**, with resolution order (1. config-defined path, 2. `.fugue/project-roadmap.md`), best-effort consumption, absence-tolerant (absence is not an error, never blocks assessment) | Inputs section, new subsection | R4-a / required Change 1 |
| 3 | **Roadmap Positioning Context** subsection: the roadmap's Current Strategic Understanding, Programme Sequence, Programme Identities, Programme Boundaries, Strategic Assumptions, and Known Uncertainties are contextual expectations only; the declared target state still originates from authority / user / programme materials | Target-State Model section | R4-a / required Change 2 |
| 4 | **Positioning-derived labelling rules**: every roadmap-derived item is labelled `positioning-derived` and cited (`path + locator`); positioning never becomes entry criteria or readiness conditions without charter/authority confirmation; positioning-vs-records disagreements follow records precedence and the §5 contradiction format | Target-State Model section | Deliverable "positioning-derived labelling rules" |
| 5 | **New Phase 3 — Project Roadmap Consultation**: explicit review step consulting the six roadmap positioning areas plus recorded divergence records; every finding classified into exactly one category — SUPPORTS TARGET STATE / REQUIRES CLARIFICATION / CONTRADICTS TARGET STATE / REQUIRES AUTHORITY DECISION; surfaces, never resolves; records contradictions in §5 format; "no project roadmap consulted" recorded when absent | Readiness Workflow, new Phase 3 | R4-b / required Change 3 |
| 6 | Phases renumbered 4–7 (State Comparison, Readiness Gaps, Readiness Risk Assessment, Authority Support Assessment) | Readiness Workflow | Consequence of Change 5 |
| 7 | **Authority routing**: Phase 7 examples extended with Roadmap Divergences and Roadmap Sequence/Boundary/Identity Questions; consultation findings classified REQUIRES AUTHORITY DECISION are routed into `readiness-authority-brief.md` under Authority Decisions Required; the skill surfaces, it may not resolve | Phase 7 | R4-b / required Change 4 |
| 8 | Outputs updated: `readiness-determination.md` gains Roadmap Consultation Result (positioning-derived; empty if no roadmap); `readiness-gap-register.md` roadmap-derived requirements labelled `positioning-derived`; `readiness-authority-brief.md` gains Roadmap Divergences Requiring Authority Decision | Outputs section | R4-b consequence |
| 9 | Non-goals extended: never amend the project roadmap, never perform roadmap reconciliation, never update roadmap status, never mutate any Project Artefact | Explicit Non-Goals | Mutation-exclusion guarantee |
| 10 | Frontmatter description, Relationship section (roadmap as consulted-but-never-mutated input), and Success Criteria (authority can learn which roadmap divergences touch the target state — surfaced and routed, never resolved) updated | Header / Relationships / Success Criteria | Coherence |
| 11 | Version v0.1 (Draft) → v0.2; first changelog entry added (v0.2, 2026-10-15, citing Phase 3 / R4-a / R4-b / Governance Core v1.1) | Header / Changelog | Deliverable "version increment, change log entry" |

## 2. Governance Compliance Review

Checked against Governance Core v1.1 (`fugue-governance/SKILL.md`) as adopted 2026-10-15:

| Core rule | Compliance mechanism in the updated skill |
|---|---|
| **Project Artefacts: no authority** (§8) | Roadmap consumed as *contextual expectations only*; declared target state originates from authority/user/programme materials (Target-State Model §Roadmap Positioning Context); positioning-derived items cannot become entry criteria without charter/authority confirmation |
| **Positioning, not operational state** (§8 Consumption rule) | Explicit rule: open/closed programme status, tranche state, execution state must be resolved from Programme Records, Working State, or Ratified Records — never from the roadmap (Inputs §Project Roadmap) |
| **Programme Records > Project Artefacts precedence** (§8 Precedence rule) | Explicit rule: where positioning and programme records disagree, records take precedence and the disagreement is surfaced, never silently resolved |
| **Contradiction handling first-class** (§5, §8) | Consultation records roadmap-vs-records contradictions in the §5 format; the consultation "surfaces; it never resolves" |
| **Mutation discipline** (§10) | Skill's State Impact remains **Read-Only**; no write path to the roadmap or any Project Artefact exists in the skill; mutation exclusion stated in Non-Goals |
| **No-authority-act principle** (skill's own) | Unchanged: no authority act, no transition, no approval; roadmap items are *surfaced to* authority, never decided by the skill |
| **Absence tolerance** (integration proposal §5.4) | Missing roadmap = "no project roadmap consulted" + continue; resolution order anticipates missing config support via the `.fugue/project-roadmap.md` fallback |
| **Mandate bounded** (§10) | All changes are within readiness-determine's own workflow; no other artefact or skill is touched |

**Reality Over Intent posture:** the roadmap is an intent/positioning artefact; the skill treats recorded evidence as superior throughout (state resolution from records; positioning subordinate). Consistent with the core's evidence-priority ladder.

## 3. Dependencies Discovered

**No blocking dependencies.** `readiness-determine` was implementable in isolation; no other skill was modified. Two findings recorded:

1. **Non-blocking — config path not yet defined.** `.fugue/fugue-config.yaml` does not yet carry a project-roadmap key; that registration is `fugue-initialise` finding R1.4 (Phase 2 of the adoption order, not yet adopted). The skill's resolution order anticipates exactly this state: the `.fugue/project-roadmap.md` fallback is the operative path today, and the skill will pick up the config path automatically if/when Phase 2 lands. No action required for this integration to function.
2. **Non-blocking — enrichment only.** `fugue-programme-determine`'s future Roadmap Delta output (R3-b, Recommended tier, Phase 6 of the adoption order) would improve consultation evidence quality, but the consultation reads the roadmap directly and does not depend on that output. Not a dependency; noted for sequencing awareness.

## 4. Risks

| # | Risk | Mitigation in implementation |
|---|---|---|
| 1 | Positioning mistaken for entry criteria; roadmap items silently harden into requirements | `positioning-derived` labelling mandatory on every roadmap-derived item; explicit no-upgrade-without-charter/authority-confirmation rule |
| 2 | Roadmap treated as operational state (open/closed status read from it) | Explicit resolution rule: operational state comes from Programme Records / Working State / Ratified Records only |
| 3 | Consultation scope creep — re-analysing the whole roadmap every run | Consultation scoped to the six named positioning areas plus recorded divergence records; best-effort by definition |
| 4 | Authority-brief bloat from routed roadmap items | Only the four divergence classes route (sequence, boundary, identity, strategic contradiction); items that analysis *can* resolve from evidence stay in the consultation result |
| 5 | Stale positioning read as current (roadmap is not updated between programme open and close by design — Governance Core §8, integration proposal §6 Option A) | Roadmap consumed as positioning *as of its recorded date*; live state always resolved from records; the consultation's purpose is explicitly to surface divergences, which is where staleness gets caught |
| 6 | Contradiction between consultation finding and existing §5 hard-stop categories | The skill declares no new hard-stop; roadmap contradictions are surfaced and routed, consistent with the skill's decision-support role. (Core §5 lets each skill declare hard-stop categories; none added — surfacing + routing is the sanctioned path here) |

## 5. Validation Outcome

**Structural validation performed (this was not a readiness determination — none was authorised).** Walkthrough of the updated workflow against the live artefact:

1. **Read capability:** `.fugue/project-roadmap.md` exists at the fallback resolution path; the Inputs section resolves it. ✓
2. **Special validation requirement — the live ECOS sequence divergence.** Simulated consultation path (reasoning about the workflow, not executing a determination):
   - Phase 2 declares the target state (e.g. "ECOS Entry") from authority/user/programme materials — not from the roadmap. ✓
   - Phase 3 consults Programme Sequence (§7: recorded chain ECOS → HITL-4 → GOV → RC at §7.1 vs working model ECOS → GOV → DX → RC at §7.2, divergence record Resolution Status: Unresolved), Strategic Assumptions (§11 assumption 4: HITL-4 scope must be re-homed if not retained), Known Uncertainties (§12 U1: HITL-4 retention; U2: DX has no recorded programme definition). ✓ — the skill *discovers* this divergence class.
   - Classification: HITL-4 retention and DX placement are unresolved programme-sequence and identity questions that readiness analysis cannot resolve from recorded evidence → **REQUIRES AUTHORITY DECISION** → routed in Phase 7 → surfaced in `readiness-authority-brief.md` under Authority Decisions Required. ✓ — the skill *surfaces and routes*, and structurally *cannot resolve* (no authority act exists in the skill). ✓
3. **Absence tolerance:** with the roadmap removed from consideration, Phase 3 records "no project roadmap consulted" and the workflow proceeds unchanged. ✓
4. **Precedence:** any roadmap-vs-records disagreement during consultation is surfaced in §5 format with records taking precedence. ✓
5. **Renumber integrity:** Phase 3's routing reference ("routed in Phase 7") matches the post-renumber Authority Support Assessment; no stale phase cross-references remain. ✓

**Skill version:** `readiness-determine` v0.2, changelog entry present.

## 6. Roadmap Mutation Confirmation

**Confirmed: no roadmap mutation capability was introduced.**

- The skill's State Impact remains **Read-Only**.
- No edit, amendment, reconciliation, status-update, or generation pathway to `.fugue/project-roadmap.md` or any Project Artefact exists anywhere in the updated skill text; mutation exclusion is stated explicitly in Explicit Non-Goals.
- The only artefacts the skill produces are its three analysis outputs (readiness determination, gap register, authority brief), unchanged in location and nature.
- Cross-check against Governance Core v1.1 §10 (Mutation Discipline: mandate bounded; never overwrite): the skill's mandate is analysis and reporting; no roadmap write is within mandate.

---

**Integration complete.** `readiness-determine` now satisfies the adopted Phase 3 requirement with no additional roadmap lifecycle responsibilities. Per the adoption order, the next phases are Phase 2 (`fugue-initialise` birth owner) and Phase 4 (`programme-open` consumption). For Chorais specifically, the updated skill is ready to serve the ECOS Readiness Determination, where the recorded §7.2 divergence (HITL-4 retention / DX placement) will be surfaced to authority exactly as designed.