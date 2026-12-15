# FM-D9 — Governance Skill and Configuration Impact Matrix

Commission §10 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSAL IMPACT ONLY — no skill, configuration or governance document was modified by this assessment (FM-WA-15 PASS).

## 1. Impact Matrix (for the proposed FM-M8 ratification + implementation commission)

| Governance surface | Current state | Proposed amendment (if FM-M8 ratified) | Change class |
|---|---|---|---|
| `.agents/skills/fugue-governance/SKILL.md` | Five record classes; §7 History Root; §8 Promotion; §9 lifecycle states | New subsection under §8 or §9: "Work-State Transition (FM-M8)" — the ten-stage preservation/retirement pattern (P-1..P-10), alignment rules (A-1, T-1..T-2, O-1), reference-migration rule | Skill content addition (bounded) |
| `.agents/skills/fugue-governance/work-model.md` | Session-log binding L77–80 | Add S-1..S-6 session-log lifecycle rules incl. mid-tranche establishment | Skill content addition (bounded) |
| `.agents/skills/fugue-tranche-open/SKILL.md` | Opening session log; anti-bleed L574–586 | Cross-reference S-rules; optional establishment helper (non-mandatory) | Reference addition |
| `.agents/skills/fugue-reconcile/SKILL.md` | Consumes tranche recorded outputs | Note discoverability expectation for path+locator-cited external evidence (C-3) | Reference addition |
| `.fugue/fugue-config.yaml` | Locations, protected surfaces, history exception | No change required (all proposed locations pre-exist); optional future key only if Authority directs | None proposed |
| `.fugue/work/README.md` (PWA-1..8) | PWA stratum rules | Add pointer note that disposition transitions follow FM-M8 once ratified (PWA-6/CR-05 remains the act mechanism) | Documentation pointer |
| `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` | FUTURE CONCERN, design-input addendum | Only via a separate Authority disposition act upon ratification (CONSUMED-BY-FM-M8 recommendation, FM-D4 §4) | Authority act (not a skill change) |
| New skill (option) | — | Optional `fugue-work-state-disposition` skill implementing P-1..P-10 as a rehearsal/execution aid; strictly alternative to the SKILL.md subsection — the Authority selects one | New skill (optional, separate commission) |

## 2. Non-Goals

- No new record class (Governance Core §8 classes unchanged; assessment labels W-A..W-I remain labels).
- No new archive directory or location convention (destinations are existing permitted locations only — D-ACT-1 destination-assessment discipline).
- No change to ADR (CM-1..CM-5), FCQR, XM8, dormancy (FM-M5), or registry (FM-M5-APPLICATION-02) governance.
- No weakening of any commission §8 protection.

## 3. Sequencing Recommendation

1. Authority ratifies (or amends) the FM-M8 directive text (FM-D10).
2. Authority dispositions FM-M6-CANDIDATE (FM-D4 §4 recommendation).
3. Separate implementation commission executes the selected skill/config amendments with its own verification gates.
4. Existing in-flight tranches (CHORAIS-MVP-ER-01, ECOS-F:17) adopt affected recording rules at their next natural boundary — no retrospective application (historical records are never rewritten to conform).
