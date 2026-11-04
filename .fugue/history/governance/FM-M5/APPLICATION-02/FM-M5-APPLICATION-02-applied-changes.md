# FM-M5-APPLICATION-02 — Applied Methodology Changes (AP-D2)

> Record type: applied-changes mapping. Activity: FM-M5-APPLICATION-02.
> Every change below is a verifiable amendment with a locator. No programme
> state was modified by any change.

Status: COMPLETE
Date: 2026-11-03

## 1. File Mapping

| # | File | Version | Change |
|---|---|---|---|
| 1 | `.fugue/programmes/INDEX.md` | NEW | Canonical programme-discovery surface: registry discipline (R-1…R-6: derived-not-authoritative; write points; additive edits; contradiction rule; no new lifecycle semantics; ownership attribution by act) + state-grouped sections (OPEN · ACTIVE-TRANCHE / OPEN · INTER-TRANCHE / OPEN · DORMANT / CLOSED · RETIRED / NOT OPENED) seeded from verified state domains; adjacent non-programme domains noted. |
| 2 | `.agents/skills/fugue-governance/SKILL.md` | 1.6 → **1.7** | New §9 subsection "Programme Registry and Discovery (FM-M5-APPLICATION-02)" after the dormancy subsection: discovery surface, derived-not-authoritative, precedence on contradiction, write points, ownership-by-act, dormancy-unchanged note, skill-consumption summary. Changelog v1.7 appended (ascending changelog). |
| 3 | `.agents/skills/fugue-startup/SKILL.md` | 1.2 → **1.3** | New Phase 2 subsection "Programme Registry Consult (FM-M5-APPLICATION-02)" before the artefact list: read registry first for discovery; per-programme detail still resolved from state domains; state-domain-wins contradiction rule; startup read-only against registry; absence changes nothing. Changelog v1.3 prepended (descending). |
| 4 | `.agents/skills/fugue-tranche-open/SKILL.md` | 1.7 → **1.8** | Phase 1 read list gains `.fugue/programmes/INDEX.md` line; new "Programme Registry Consult" subsection after the Dormancy Check: discovery context only, all preconditions still verified against the target programme's state domain, observed-state-wins on contradiction, absence changes nothing, dormancy STOP gate untouched. Changelog v1.8 prepended (descending). |
| 5 | `.agents/skills/fugue-reconcile/SKILL.md` | 1.1 → **1.2** | Fundamental Rules #3 extended: registry may be consulted for discovery context; registry never authoritative; reconciliation never writes registry rows; proposes (never performs) refresh on contradiction. Documentation alignment only. Changelog v1.2 prepended (descending). |
| 6 | `.fugue/FUGUE_ARCHITECTURE_V1.md` | v1.0 (unchanged version) | §4 Lifecycle Rules gains the programme-registry bullet (derived discovery surface; state domains authoritative; contradiction rule; write points). §8 versions table updated: fugue-governance 1.7, fugue-startup 1.3, fugue-tranche-open 1.8, fugue-reconcile 1.2. |

## 2. Commission Constraints Compliance

- **C-01 (no relocation):** no `.fugue/state/<programme>/` file was created,
  modified, moved or deleted. Domains verified byte-untouched after
  application. `.fugue/programmes/` is a new sibling directory, outside all
  state domains.
- **C-02 (dormancy semantics unchanged):** PROGRAMME-DORMANCY-01 /
  PROGRAMME-RESTART-01 semantics, templates, transition rules, C1–C4 entry
  conditions, D-1 prohibition and marker priority untouched. The registry's
  dormancy section only *reports* dormancy discovered by the marker; the
  marker in the state domain remains the sole live dormancy evidence.
- **C-03 (no new lifecycle states/rules):** the registry introduces no
  states, transitions, dormancy rules or restart rules — recorded
  explicitly in registry discipline R-5 and in the core §9 subsection.
- **C-04 (registry consumes, never supersedes):** recorded in registry
  discipline R-1/R-4, in the core §9 subsection, and in each skill's
  consult note.

## 3. Deliberate Non-Changes

- Global skills (`~/.agents/skills/fugue-*`): untouched, per the standing
  project-local-only application direction (global promotion remains a
  separate later authority act).
- `fugue-initialise` / programme-open: not amended. The commission's
  AO-04 scope named the four skills; registry row creation at programme
  open is covered by the registry write-point rule (R-2) without a skill
  amendment — the opening act updates the registry as part of the act.
- Dormancy templates: byte-untouched (verified by the APPLICATION-01 diff
  remaining valid; no edits touched the template blocks).
- Programme state domains: untouched (C-01, AC-05).

## 4. Verification Method

- Grep for `programmes/INDEX.md` across amended files: present in all four
  skills and the architecture record.
- Version bumps confirmed: 1.7 / 1.3 / 1.8 / 1.2.
- DORMANT → ACTIVE edge scan: same three multiline negative assertions as
  APPLICATION-01 — no positive edge exists (AC-06 corroborated).
- Programme state domain listing pre/post application: file counts and
  mtimes unchanged.
- Registry seed cross-checked against live state-domain markers (marker
  Status lines, closure records, readiness decision record).