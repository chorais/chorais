# ECOS-F:3:2
# D-3 — FA Collection Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:2
F-A Knowledge Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for:

```text
FA-COLLECTION   (CCR-STAGE-3)
```

Derivation order position: 7 of 7 (final class of the cohort, per the
mandatory ECOS-F:3:2 derivation order). Register location:

```text
lattice/contracts/families/fa-knowledge.yaml
```

---

# FA-COLLECTION (CCR-STAGE-3)

## Owning Record

```text
ADR-0125 — Collections
D-6 structure responsibility table (L621-673, 11 responsibilities)
D-7 lifecycle (L675-751); D-8 lineage; D-4 stewardship; D-5 governance
profile; D-3 visibility policy
F:8 Addendum A (Scope and Membership Rules inline ratified sets)
F8-OQ1 (behaviour defaults precedence); F8-D8 (lifecycle independence)
```

## Admission Discipline

Per ADR-0125 D-6, all eleven responsibilities are present at admission,
with single-valued fields non-empty — the FA-ASSERTION precedent
(ADR-0116 "thinner producer records completed to full responsibility grade
at admission"). Purpose is the only explicitly-mandatory item in the owning
table; the remaining single-valued fields carry the admission-discipline
requirement.

## Derived Field Surface (13 fields)

| # | Field | Source locator |
|---|-------|----------------|
| 1 | Id | ADR-0125 D-6 Identity — immutable System Id, never re-pointed (D-7) |
| 2 | Name | ADR-0125 D-6 Identity — queryable |
| 3 | Description | ADR-0125 D-6 Identity — human-readable; non-empty per admission discipline |
| 4 | Purpose | ADR-0125 D-6 Purpose — "why the collection exists (mandatory)"; the only explicitly-mandatory item |
| 5 | Scope | ADR-0125 D-6 Scope (F:8 Addendum A) — enum [Personal, Project, Organisation, Mesh]; Mesh reserved inactive per ADR-0136 D-5 (mirrors the Visibility Classification precedent, ADR-0127/ADR-0136 D-5) |
| 6 | Stewardship | ADR-0125 D-6 Stewardship; D-4 — Collection Steward record plus Contributor/Consumer participation classes |
| 7 | Governance Profile | ADR-0125 D-6 Governance Profile; D-5 — policy class: admissibility inputs, review requirements, automation class |
| 8 | Visibility Policy | ADR-0125 D-6 Visibility Policy; D-3 — visibility expression consumed by the Visibility instrument; expression form not enumerated |
| 9 | Behaviour Defaults | ADR-0125 D-6 Behaviour Defaults — governance/visibility/audit/lifecycle defaults applied at attribution time; F8-OQ1: defaults never persist as competing per-collection authorities; precedence "Artefact Behaviour > Collection Defaults"; profiles owned by ADR-0117 |
| 10 | Membership Rules | ADR-0125 D-6 (F:8 Addendum A) — enum [Manual, Rule Derived, Query Derived, Hybrid] |
| 11 | Lifecycle | ADR-0125 D-7 (F8-D8) — enum [Draft, Active, Restricted, Archived, Retired] with state meanings recorded in value_rule |
| 12 | Lineage | ADR-0125 D-8 — Parent Collection, Merged From, Split From, Supersedes, Derived From |
| 13 | Metadata | ADR-0125 D-6 Metadata — reserved extension area; never semantic (ADR-0140 D-2 Metadata rule) |

## Derived Invariants

| # | Invariant | Source |
|---|-----------|--------|
| INV-1 | Immutable identity — System Id never re-pointed; lineage records successor relationships | ADR-0125 D-7, D-8 |
| INV-2 | Membership is a curation act, never an epistemic act — never changes Fact Status, Engram Acceptance State or member content | ADR-0125 D-7 |
| INV-3 | Independence — archiving/retiring a collection never archives or invalidates referenced artefacts; collection lifecycle independent of member lifecycle | ADR-0125 D-7; F8-D8; F:8.10 |
| INV-4 | Default precedence — Artefact Behaviour > Collection Defaults | F8-OQ1 |

## Enumerated Sets (Ratified Inline)

Scope and Membership Rules are the only ADR-0125 value sets ratified inline
by the owning determination (F:8 Addendum A); both are transcribed as
value-carrying enums with recorded `enum_authority`. All other ADR-0125
surfaces (Stewardship, Governance Profile, Visibility Policy, Behaviour
Defaults, Lineage) are StructuredRecord — no value set was fabricated.

## Classification Grade Recording

FA-COLLECTION: `grade: full` — basis cites ADR-0125 D-6 eleven-responsibility
structure table ratified at responsibility grade; all responsibilities
transcribed; Scope and Membership Rules enumerated from the inline ratified
sets. Generation deferred (standing pause, TA-01 D-7).

## No Synthetic Derivation

No field was introduced without an owning-record locator; no illustrative
value list was promoted to an enum.

## End Of D-3
