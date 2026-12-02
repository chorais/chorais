# AUTHORITY-ECOS-F-12-4-COMMISSION-01
## Registry Architecture Review
### Architectural Determination Commission

**Programme:** ECOS (ECOS-ecosystem-expansion)

**Tranche:** ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

**Work Unit:** ECOS-F:12:4 — Registry Architecture Review

**Authority:** Programme Authority

**Classification:** Architectural Determination Commission

**Effect:** EFFECTUAL UPON ISSUE

---

## 1. Authority Basis

The Authority notes:

**AUTHORITY-ECOS-F-12-3-REVIEW-01**

```
ECOS-F:12:3
COMPLETE
ACCEPTED.
```

The Authority further notes the accepted determinations:

```
AM-1 .. AM-8
DM-1 .. DM-10
AKS-1 .. AKS-6
VG-1 .. VG-5
AA-1 .. AA-6.
```

and specifically the routing obligations:

```
AM-6
DM-8
DM-10
AA-5
AKS-1 .. AKS-5
```

which were explicitly handed forward to Registry Architecture Review.

---

## 2. Commission

**AD-12-4-1**

The Authority commissions:

```
ECOS-F:12:4
Registry Architecture Review.
```

Status becomes:

```
ECOS-F:12
REGISTRY ARCHITECTURE REVIEW
IN PROGRESS.
```

---

## 3. Purpose

The purpose of this work unit is to determine:

- What a registry is.
- What registry architecture is.
- How registries relate to authority domains.
- How registries relate to addressability and discovery.
- How registries relate to collections, families, taxonomies and meaning.

This commission does not implement registry capabilities.

This commission does not determine federation or mesh behaviour.

---

## 4. Governing Review Question

The core question of this work unit is:

> If topology determines where authority lives,
> and addressing determines how things are found,
> what determines how meaning is organised,
> discovered, aligned and governed?

The work unit shall answer that question through registry architecture.

---

## 5. Mandatory Inputs

Consume:

```
AM-6
DM-8
DM-10
AKS-1 .. AKS-5
AA-5.
```

Additionally consume:

- F12-RFC-REG-01
- ADR-0158
- ADR-0159
- F8-D9
- Registry Families pre-concern analysis
- Registry Identity and Addressability analysis
- RegistryHub analysis
- Nested Lattice Registry Hierarchy analysis
- IA-09
- IA-03
- IA-04
- Knowledge Ontology
- Collection Model
- Discovery Model.

---

## 6. Governing Questions

**RQ-1** — What is a Registry?

**RQ-2** — What architectural responsibilities belong to a Registry?

**RQ-3** — What responsibilities do not belong to a Registry?

**RQ-4** — What is the relationship between: Collections, Registries, Authority Domains, Addressable Knowledge Spaces?

**RQ-5** — Do Registry Families exist?

**RQ-6** — If Registry Families exist: What are they? What authority do they possess? What authority do they never possess?

**RQ-7** — What is the relationship between: Registry, Taxonomy, Meaning, Ontology?

**RQ-8** — What registry architecture is required before federation may be considered?

**RQ-9** — Can registry architecture exist independently of federation?

**RQ-10** — Does registry architecture introduce a new authority surface?

**RQ-11** — How does registry architecture interact with TR-10, the Positive Authority Attribution Gap?

**RQ-12** — How should F12-RFC-REG-01 be dispositioned?

---

## 7. Contradiction and Tension Ownership

This work unit inherits:

```
C-4
C-5
C-9.
```

from the contradiction register.

The work unit additionally owns:

```
TR-3
Registry Alignment Discipline.
```

No inherited contradiction may remain undispositioned.

---

## 8. Registry Family Review

The commission shall explicitly determine whether **Registry Family** is:

- A governing construct
- An organisational construct
- A discovery construct
- A taxonomy construct
- A derived construct
- Or another category.

The work unit shall not assume prior analyses are correct.

---

## 9. Authority-Axis Requirement

The authority-axis completeness test remains mandatory.

Every determination shall state:

- Where authority does not live
- Where authority does live
- What authority is exercised
- What authority is prohibited.

No registry determination is complete without explicit authority disposition.

---

## 10. Deliverables

Produce:

```
ECOS-F-12-4-d1-registry-definition.md
ECOS-F-12-4-d2-registry-family-analysis.md
ECOS-F-12-4-d3-registry-authority-analysis.md
ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md
ECOS-F-12-4-d5-contradiction-and-tension-disposition.md
ECOS-F-12-4-d6-determination-package.md
ECOS-F-12-4-execution-record.md
```

---

## 11. Acceptance Criteria

- **AC-12-4-1** — Registry definition determined.
- **AC-12-4-2** — Registry-family posture determined.
- **AC-12-4-3** — Registry authority posture determined.
- **AC-12-4-4** — Relationship to collections determined.
- **AC-12-4-5** — Relationship to taxonomies determined.
- **AC-12-4-6** — C-4 dispositioned.
- **AC-12-4-7** — C-5 dispositioned.
- **AC-12-4-8** — C-9 dispositioned.
- **AC-12-4-9** — TR-3 dispositioned.
- **AC-12-4-10** — Authority-axis completeness satisfied.

---

## 12. Review Gates

The Authority expects the review to answer:

- **RG-12-4-A** — What is a Registry?
- **RG-12-4-B** — Do Registry Families exist?
- **RG-12-4-C** — Do registries hold authority?
- **RG-12-4-D** — How does meaning become canonical?
- **RG-12-4-E** — How does taxonomy relate to authority?
- **RG-12-4-F** — How is F12-RFC-REG-01 dispositioned?
- **RG-12-4-G** — What remains for Federation?

---

## 13. Restrictions

The commission shall not:

- Determine Federation
- Determine Mesh
- Implement RegistryHub
- Implement Registry Families
- Implement Registry Federation
- Implement Discovery Protocols
- Implement Addressing
- Determine Collaboration Boundaries
- Exercise F:13 authority.

Those remain future work.

---

## 14. Success Criteria

The work unit succeeds when:

- Registry Architecture is explicitly determined.
- Registry authority posture is explicit.
- Registry-family status is explicit.
- Inherited contradictions are dispositioned.
- Federation receives a clean architectural input estate.

---

## 15. Successor Direction

**SD-12-4-1** — Successful completion shall permit:

```
AUTHORITY-ECOS-F-12-4-REVIEW-01.
```

**SD-12-4-2** — Subject to review outcome, the next eligible activity shall be:

```
AUTHORITY-ECOS-F-12-5-COMMISSION-01
Collaboration Boundary Determination.
```

---

## Final Determination

The Authority commissions:

```
ECOS-F:12:4
Registry Architecture Review.
```

The work unit shall determine the architectural role of registries, registry families, registry authority, taxonomies and canonical meaning, disposition the inherited registry contradictions, and prepare a clean architectural estate for later federation and mesh determinations.

```
ECOS-F:12:4
OPEN FOR EXECUTION.
```

```
AUTHORITY-ECOS-F-12-4-COMMISSION-01 ISSUED.
```
