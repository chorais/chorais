# Methodology Ratification Directive — FM-M1 / FM-M2

```text
DRAFT ONLY — NOT ISSUED

Status:   Draft authority directive prepared for future
          consideration after live operational validation.

Issued:   NO
Ratified: NO
Binding:  NO

No governance status change occurs from this document.
```

**Record IDs:** FM-M1 (Executive Summary Layer) · FM-M2 (Canonical Work Item Identifiers)
**Series:** Fugue Model methodology amendments (FM-M series)
**Recorded:** 2026-10-19
**Authority source:** figurativelycthulhu (Tech Lead) — verbatim instruction, 2026-10-19:

> "We will hold full ratification and methodology change approval for FM-M1 and FM-M2 off until we have completed ECOS-B and can assess runthrough evidence. As such record the below until after we hit tranche closure for ECOS-B and then we will revisit it and amend/approve accordingly."

**Placement:** `.fugue/history/governance/` — FM-queue governance-record convention (FM-29 precedent: `FM-29_PROGRAMME_GOVERNANCE_LAYER.md`).
**Discoverability:** catalogued as row **B17** of the ECOS entry debt register (`.fugue/history/ECOS-ecosystem-expansion/programme-debt-register.md` §B), so the review trigger is visible to ECOS-B's charter evaluation and to the post-closure review.

**Standing of this record:** this record holds the Authority's draft directive in reserve, recorded verbatim below. It issues nothing, ratifies nothing, and changes no skill semantics. The FM-M1/FM-M2 implementations already present in the Fugue skill set remain in force as authorised operational trial usage; this directive governs only their future ratification posture. It is revisited after ECOS-B tranche closure, whereupon Authority amends/approves accordingly.

---

## 1. Context

During execution of:

- **ECOS-A** — Stage & Action Semantics Unification

two methodology improvements were identified and subsequently implemented on a trial basis:

- **FM-M1** — Executive Summary Layer
- **FM-M2** — Canonical Work Item Identifiers

The improvements have been incorporated into the Fugue skill set but have not yet completed a full tranche lifecycle under operational conditions.

Authority therefore records them as:

- **Implemented** — but **not yet ratified**, pending practical validation.

---

## 2. FM-M1 Ratification Candidate

**Amendment:** Executive Summary Layer

Adds:

- `TRANCHE_OPEN_SUMMARY.md`
- `TRANCHE_CLOSE_SUMMARY.md`

as mandatory tranche artefacts.

**Intent** — improve:

- Discoverability
- Stakeholder communication
- Human understanding

without changing:

- Authority
- Evidence discipline
- Governance records
- Ratification requirements
- Closure requirements

**Governance Position** — executive summaries remain:

- Informational
- Non-authoritative

Authoritative sources continue to be:

- Session Log
- DECOR
- ADRs
- Ratification Records
- Closure Records

**Ratification Condition** — Authority will consider FM-M1 ratified after:

- At least one complete tranche lifecycle has used the mechanism successfully.

**Recommended validation tranche:** ECOS-B or successor.

---

## 3. FM-M2 Ratification Candidate

**Amendment:** Canonical Work Item Identifiers

Introduces:

```text
<Programme>-<Tranche>:<WorkUnit>[:<Variant>]
```

Examples:

- `ECOS-A:1`
- `ECOS-A:3:D`
- `ECOS-A:R1`
- `ECOS-A:10`

**Intent** — improve:

- Global uniqueness
- Cross-tranche traceability
- Historical retrieval
- Searchability

without changing:

- Governance
- Authority
- Evidence requirements
- Closure criteria

**Compatibility Position** — historical identifiers remain valid. Examples:

- `WU-3D`
- `WU-8`
- `RET-1`

remain recognised as **legacy aliases** for:

- `ECOS-A:3:D`
- `ECOS-A:8`
- `ECOS-A:R1`

respectively.

- No historical records require modification.
- No retrospective renaming programme is authorised.

**Ratification Condition** — Authority will consider FM-M2 ratified after:

- At least one tranche has been executed using canonical identifiers from opening through closure.

**Recommended validation tranche:** ECOS-B or successor.

---

## 4. Trial Period Status

Authority records:

| Amendment | Status |
|---|---|
| FM-M1 | Implemented — Trial Status |
| FM-M2 | Implemented — Trial Status |

Both amendments are authorised for operational use.

Neither amendment is yet considered **Ratified Governance** until evidence from a completed tranche lifecycle has been reviewed.

---

## 5. Future Authority Review Trigger

The review shall occur after completion of the first tranche that uses:

- `TRANCHE_OPEN_SUMMARY.md`
- `TRANCHE_CLOSE_SUMMARY.md`
- Canonical Work Item Identifiers

through the full lifecycle.

Review questions:

1. Did FM-M1 increase clarity?
2. Did FM-M1 create governance ambiguity?
3. Did FM-M2 improve retrieval?
4. Did FM-M2 create identifier friction?
5. Are amendments required?
6. Should either amendment be withdrawn?
7. Should either amendment be ratified unchanged?

---

## 6. Draft Disposition

If post-trial evidence is positive, authority's current expectation is:

| Amendment | Disposition |
|---|---|
| FM-M1 | Ratify |
| FM-M2 | Ratify |

with any evidence-driven adjustments identified by the ECOS-B lifecycle review.

---

## 7. Version Alignment Deferral

Recorded 2026-10-19 alongside the directive (verbatim authority instruction):

> "Lets change versions once the changes are ratified as working properly at the end of the tranche, we can align versions etc then."

Skill-set version alignment is therefore **deferred to the post-trial ratification review** — including the `fugue-governance/SKILL.md` header line, which currently reads `Version: 1.0` while its own changelog records v1.2 (FM-M1) and v1.3 (FM-M2). No version bumps, header alignments, or renumbering occur before ratification.

---

## 8. Implementation Evidence (recorded, not amended)

The skill-set implementations cited by this directive were verified 2026-10-19. This table records what exists; it amends nothing and defers all version alignment to §7.

| Artefact | FM-M coverage | Recorded state |
|---|---|---|
| `.agents/skills/fugue-governance/SKILL.md` | §8 Executive Summaries (FM-M1); §9 Canonical Work Item Identifiers + Backwards Compatibility (FM-M2) | changelog v1.2 (FM-M1), v1.3 (FM-M2); header line still reads `Version: 1.0` (alignment deferred, §7) |
| `.agents/skills/fugue-tranche-open/SKILL.md` | `TRANCHE_OPEN_SUMMARY.md` creation (Phase 6), template, briefing, checklist, completion criteria, success definition | v1.4 (changelog: "Executive Summary Layer (FM-M1)") |
| `.agents/skills/fugue-tranche-closure/SKILL.md` | Phase 14 — Executive Close Summary; Historical Preservation Rule; success definition | v1.1 (changelog: "Executive Summary Layer (FM-M1)") |
| `.agents/skills/fugue-governance/contracts/closure-output-contract.md` | Class 5 — Communication Outputs; close-summary verification; compatibility rule | v1.1 (dated note citing FM-M1) |
| `.agents/skills/fugue-governance/work-model.md` | §1 Canonical Work Item Identifier, usage rules; §4 identity field; §9 evidence discipline | v1.2 (dated note citing FM-M2) |

---

## 9. End Status

**Draft only. Held in reserve. Not issued. Not binding.**

Revisit trigger: ECOS-B tranche closure — at which point Authority revisits this record and amends/approves accordingly (§5 review trigger; §6 draft disposition).