# FM-M5-APPLICATION-01 — Applied Methodology Changes (AP-D2)

> Record type: applied-changes mapping. Activity: FM-M5-APPLICATION-01.
> Every change below is a verifiable amendment (M5-D4 A-2); each locator
> names the file and where the amendment landed. No programme state was
> modified by any change.

Status: COMPLETE
Date: 2026-11-03

## 1. File Mapping

| # | File | Version | Change |
|---|---|---|---|
| 1 | `.agents/skills/fugue-governance/SKILL.md` | 1.5 → **1.6** | New §9 subsection "Programme Lifecycle States and Dormancy (FM-M5)" inserted between the FM-M2 block and `# 10. Mutation Discipline`; changelog v1.6 appended (ascending changelog). Contains: state vocabulary, C1–C4 transition rules, D-1 prohibition, marker priority (Priority 1 evidence), recording-not-mutation, absence fallback, contradiction rule, both canonical templates verbatim, skill-consumption summary. |
| 2 | `.agents/skills/fugue-startup/SKILL.md` | 1.1 → **1.2** | `DORMANT` added to Phase 2 work-state list; new subsection "Programme Dormancy Check (FM-M5)" after the state list (single-record reporting: reason, last decision, unresolved populations, restart conditions; never work-ready, never proposes opening); changelog v1.2 prepended. |
| 3 | `.agents/skills/fugue-tranche-open/SKILL.md` | 1.6 → **1.7** | Phase 1 read list gains the dormancy-marker line; new section "## 2.0 Dormancy Check (FM-M5)" before §2.1 (STOP on live DORMANT marker, restart authority act required, no DORMANT → ACTIVE path, opening machinery otherwise unchanged); changelog v1.7 prepended. |
| 4 | `.agents/skills/fugue-reconcile/SKILL.md` | 1.0 → **1.1** | Fundamental Rules #3 amended: dormancy is a recognised, expected STOP cause; documentation alignment only, no behavioural change; changelog v1.1 added. |
| 5 | `.fugue/FUGUE_ARCHITECTURE_V1.md` | v1.0 (unchanged version) | §4 Lifecycle Rules gains the programme-dormancy bullet (DORMANT, two transitions, D-1, canonical templates in core §9); §8 versions table updated: fugue-governance 1.6, fugue-startup 1.2, fugue-tranche-open 1.7, fugue-reconcile 1.1. |

## 2. Amendment Discipline Compliance (A-1 … A-5, M5-D4 §5)

- **A-1 Core first.** `fugue-governance` amended before the consuming skills.
- **A-2 Separately verifiable.** Each change is a single focused edit with a
  locator above; all verified by edit success + post-hoc grep.
- **A-3 Templates verbatim, no drift.** Both canonical templates in core §9
  diff byte-identical against M5-D2 §3.4.2 (source lines 212–262) and
  §3.4.3 (source lines 267–285) — verified by `diff`, result IDENTICAL for
  both templates.
- **A-4 No programme transitioned.** No file under any programme state
  domain was modified.
- **A-5 Boundaries respected.** No touch of `.fugue/state/` ECOS-legacy
  files, `.fugue/state/adr-gov/`, `.fugue/history/` (other than creating
  this APPLICATION-01 record set), protected docs areas, `archive/`, or the
  global skill set.

## 3. Deliberate Non-Changes

- **Global skills** (`~/.agents/skills/fugue-*`): untouched, per recorded
  user direction; promotion is a separate later authority act. Global
  copies now diverge further from project-local versions (see AP-D1 §4).
- **`fugue-initialise`**: untouched. Dormancy introduces no new
  foundational artefacts; existing lifecycle records are consumed at
  startup/open, not at initialise. No M5-D4 guidance requires amendment.
- **DP-4**: not applied anywhere — no skill generates dormancy artefacts at
  closure or anywhere else.
- **ADR-GOV and every other programme**: unchanged.

## 4. Verification Method

Post-edit greps for distinctive inserted strings in each file; DORMANT
occurrence counts across the five amended files (16 / 8 / 6 / 2 / 2);
grep for DORMANT → ACTIVE edges (all occurrences are negative assertions);
template diff against M5-D2 source ranges; grep confirming no dormancy
marker exists in any programme state domain.