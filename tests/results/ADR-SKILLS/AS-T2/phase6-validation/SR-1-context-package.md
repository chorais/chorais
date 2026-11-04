# ADR Context Package — SR-1 (Positive Control)

**Produced by:** `adr-discover` (AS-T2-D7 execution)
**Question:** Should Fugue's agent-facing skills be authoritative project-locally (`.agents/skills/`) or globally (`~/.agents/skills/`)?
**Validation role:** Positive Control input — SC-01/SC-02 pipeline evidence
**Date:** 2026-11-04

## Known

| # | Fact | Class | Locator |
|---|---|---|---|
| K-1 | The repository contains 20+ project-local skills under `.agents/skills/`, including the 8-skill ADR suite implemented by AS-T2 and the fugue-* governance skills | E-1 Observed | `chorais/.agents/skills/` directory listing |
| K-2 | The user-level global skill directory (`~/.agents/skills/`) contains an overlapping but non-identical skill set (e.g. `code-review`, `tdd`, `graphify` — no `adr-*` suite, no `fugue-*` suite) | E-1 Observed | `~/.agents/skills/` directory listing |
| K-3 | The AS-T2 Opening Commission designates project-local skills as the authoritative agent skill location; global versions "will be separately aligned … at some point in the future" | E-1 Observed | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2, Commission scope note |
| K-4 | The AS-T1 Opening Commission constraint IC-4 states "Project-local skills only. Global skill promotion remains outside scope." | E-1 Observed | `.fugue/history/governance/ADR-SKILLS/AS-T1/session-log.md` (IC-4 recorded) |
| K-5 | Fugue governance skills encode ratified methodology (e.g. `adr-quality` implements Q-01…Q-10 with exact scoring anchors; `adr-decor` implements ratified bands/overrides) — skill text is executable methodology | E-1 Observed | `.agents/skills/adr-quality/SKILL.md`; `.agents/skills/adr-decor/SKILL.md` |
| K-6 | Project-local skill format is YAML frontmatter (`name:` + `description:`) followed by instruction body — consistent across all 8 adr-* skills | E-1 Observed | `.agents/skills/adr-draft/SKILL.md` L1–4; `.agents/skills/fugue-startup/SKILL.md` L1–15 |
| K-7 | No sync tooling, versioning scheme, or alignment mechanism between global and project-local skill copies exists in the repository | E-1 Observed | repository search: no sync/alignment scripts or records found |
| K-8 | AS-T1 was closed with the skill-location constraint ratified; AS-T2 inherits it as a binding scope note (T2 rulings) | E-1 Observed | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md`; AS-T2 session log §2 |

## Unknown

| # | Gap | Impact |
|---|---|---|
| U-1 | Which copy a given agent session resolves first in every host/tool configuration (resolution order is host-dependent and not controlled by this repository) | Affects enforcement strength of any authority designation; mitigation is documentation, not enforcement |
| U-2 | Whether other repositories consuming Fugue skills exist today and how they source them | Affects scope of the decision beyond `chorais` |

## Assumed

| # | Assumption | Basis |
|---|---|---|
| A-1 | Agent hosts preferentially load project-local skills when present (typical behaviour; not verified for all hosts) | Operational experience — E-4, justified by observed host conventions |

## Related ADRs

| ADR | Relationship |
|---|---|
| None in `docs/adr/` directly governs skill-location authority | — (no accepted decision found on this exact question; closest is the corpus's general plugin/architecture decisions, no overlap detected) |

## Dependencies

- Skill format convention (YAML frontmatter) — K-6
- Ratified AS-T1 baseline (the skills themselves)
- Agent-host skill resolution behaviour (external, U-1)

## Blocked By

- Nothing blocks: the question is decidable from recorded authority constraints (K-3, K-4) plus observed facts.

## Governance References

| Reference | Locator | Relevance |
|---|---|---|
| AS-T2 Opening Commission scope note (binding): project-local skills are the authoritative agent skill location | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2 | Direct authority precedent for the decision |
| AS-T1 Opening Commission IC-4: project-local skills only; global promotion outside scope | `.fugue/history/governance/ADR-SKILLS/AS-T1/session-log.md` | Authority precedent |
| AS-T1-CLOSE-01 §4 ratifications | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md` §4 | Ratified baseline containing the constraints |

## Evidence References

Handed to `adr-analyse` with classes per K-1…K-8 above; U-1/U-2 recorded as Unknown; A-1 labelled E-4.

---
End of Context Package — SR-1.