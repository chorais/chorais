# Governance Traceability Package — CAND-0107 (SR-1 Positive Control)

**Producer:** `adr-governance` (AS-T2-D7 execution)
**Candidate:** `CAND-0107-project-local-authoritative-skills.md`
**Inputs consumed:** candidate ADR (mandatory); Context Package, Analysis Package, Quality Review, DECOR Assessment (optional, by reference)
**Traceability Assessment:** material governance references **exist** and **are linked**
**Date:** 2026-11-04

## ADR References

| Record | Relationship | Locator |
|---|---|---|
| The 8-skill ADR suite (AS-T1 baseline artefacts) | Depends on — the skills this ADR governs are AS-T1's ratified outputs | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md` §4–§5 |
| ADR-0101…ADR-0106 (corpus) | Supports contextually — this ADR joins the corpus's plugin/architecture lineage; no supersession | `docs/adr/` (accepted corpus; searched, no conflict found) |

## Question References

| Question | State | Locator |
|---|---|---|
| Global skill promotion / alignment | Open by design — explicitly a separate future authority decision (not a governance question of this ADR) | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2 scope note |

## Concern References

| Concern | State | Locator |
|---|---|---|
| Global/local skill divergence | Addressed by this ADR's designation + mirror discipline | `.agents/skills/` vs `~/.agents/skills/` (observed; Context Package K-2, K-7) |

## Determination References

| Determination | Locator |
|---|---|
| AS-T1-CLOSE-01 ratifications (incl. the constraints this ADR records as architecture) | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md` §4 |

## Authority References

| Authority act | Locator | Bearing |
|---|---|---|
| AS-T1 Opening Commission IC-4 ("Project-local skills only…") | `.fugue/history/governance/ADR-SKILLS/AS-T1/session-log.md` | Precedent constraint — recorded as authority history |
| AS-T2 Opening Commission scope note ("project-local skills are the authoritative agent skill location") | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2 | Direct binding precedent — this ADR records it at architectural level |

## Dependency Map

| Relationship | Detail |
|---|---|
| Depends on | Skill format convention (YAML frontmatter — in-repo convention, K-6); ratified AS-T1 skill baseline |
| Depended on by | Future global-alignment acts (when performed, they should reference this ADR); any future sync-tooling decision (Option C follow-on) |
| Blocked by | Nothing — decision is decidable from recorded authority + observed facts |
| Supersedes | Nothing |

## Reference Gaps

| Gap | Evidence |
|---|---|
| The authority constraints this ADR records (IC-4; AS-T2 scope note) exist only inside commission/session-log records, not in the architectural corpus | This ADR closes that gap by recording the designation in the corpus — the gap is the ADR's own motivation, corroborated |
| No recorded "alignment act" convention exists for future global alignments | Named as follow-on in the ADR and as Debt 1 in the DECOR assessment; not a defect of this candidate |

## Traceability Assessment

Material governance references exist (two authority acts, one determination, one open by-design authority question) and are linked: each carries a path locator, each relationship is typed, and none is restated as new authority — all consume by reference. The candidate's own `Source Refs` point to the Context/Analysis packages and the two session-log records, consistent with this map. No broken references.

---
End of Governance Traceability Package — CAND-0107.