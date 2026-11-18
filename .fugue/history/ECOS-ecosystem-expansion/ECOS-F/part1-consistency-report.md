# ECOS-F Part 1 Consistency Review

## Deliverable 1 — Consistency Report

Status: Authority-Directed Review Output (Identify Only)

This report identifies conflicts, drift, duplication, gaps, ownership issues and
authority issues. It does not close concerns, alter ownership, create findings,
create ADRs or rewrite doctrine.

---

# Review Method

Evidence was gathered across:

```text
PSU-001 through PSU-008

Shared Understanding corpus
(F:1 through F:12, plus N-series service nomenclature)

ADR corpus ADR-0105 through ADR-0144

Concern registers
(Open Questions, Future Concerns, ED-01 through ED-31)

Supporting analysis documents
```

Ratified ADRs are treated as authoritative over Shared Understanding and PSUs.
Shared Understanding documents are treated as evidence, not authority.

Severity scale:

```text
Critical  — contradicts ratified authority or makes the corpus unsafe to build against
Major     — material inconsistency requiring reconciliation before ADR extraction
Minor     — administrative, hygienic or wording-level
```

---

# Issue Index

```text
CR-01  RegistryHub vs Lattice Core ownership        Critical
CR-02  References: pointer vs knowledge artefact      Major
CR-03  Reference Resolution locus (PSU-002 vs 006/007) Major
CR-04  Graceful degradation vs fail-closed discovery  Major
CR-05  Perspective interpretations inside Assertions  Major
CR-06  Archival ownership split                       Major
CR-07  Paradigm definition triple registration        Major
CR-08  Resolved-but-unclosed concerns (F12-OQ2, F3-OQ10) Major (administrative)
CR-09  Visibility locus (boundary vs access)          Minor/Major
CR-10  Lattice Core / Lattice / Mesh terminology      Minor
CR-11  PSU normative language vs advisory status      Minor (systemic)
CR-12  knowledge-foundations filename / F-number      Minor
CR-13  ADR register hygiene                           Minor
CR-14  CAND-0136 triple identity                      Minor (administrative)
CR-15  Stale ECOS consumption index                   Minor (administrative)
CR-16  PSU-004 / PSU-005 near-verbatim duplication    Minor
```

---

# CR-01 — RegistryHub vs Lattice Core Ownership

```text
Category:   Ownership / Authority Conflict
Location:   PSU-001 L141-161; PSU-002 L105-137; PSU-006 L186-202
            vs ADR-0115
Evidence:   PSU-001, PSU-002 and PSU-006 all assign the Contract
            Registry and canonical definitions to the Lattice Core.
            ADR-0115 (Ratified) assigns ownership of canonical
            definitions to RegistryHub. RegistryHub is never mentioned
            in any PSU.
Severity:   Critical
Recommendation: Flag for Authority reconciliation. The ratified ADR
            wins under RP-03 principles; the PSUs require correction
            through an authority act, not editorial change.
```

This is the anchor inconsistency of the review. A consumer building from
the PSUs alone would place a load-bearing subsystem (canonical contract
definitions) in the wrong owner.

---

# CR-02 — References: Pointer vs Knowledge Artefact

```text
Category:   Inter-PSU Contradiction
Location:   PSU-002 L517-526 vs PSU-007 L95-111
Evidence:   PSU-002 states "References provide Identity only" — a
            pointer semantics. PSU-007 states "References are knowledge
            artefacts" — full substrate citizenship, with independent
            lifecycle (PSU-007 relationship mutability findings).
Severity:   Major
Recommendation: Requires a single reconciled reference doctrine before
            ADR extraction. This aligns with open space already surfaced
            by ED-30 (identity/addressability) and PSU-007 residues
            (weak references, reference characteristics) — but the
            contradiction itself must be resolved by authority.
```

---

# CR-03 — Reference Resolution Locus

```text
Category:   Inter-PSU Tension
Location:   PSU-002 (Reference Resolution owned in Core)
            vs PSU-006.18 and PSU-007.3 (resolution routed through discovery)
Evidence:   PSU-002 treats reference resolution as a Core responsibility;
            PSU-006.18 and PSU-007.3 route resolution through the
            discovery layer. Both positions cannot hold without a
            defined split (e.g. local vs remote resolution), which no
            document supplies.
Severity:   Major
Recommendation: Define the resolution boundary explicitly, or route the
            question to the same reconciliation act that resolves CR-02.
```

---

# CR-04 — Graceful Degradation vs Fail-Closed Discovery

```text
Category:   PSU ↔ ADR Tension
Location:   PSU-006.16/17 and PSU-007.15 vs ADR-0126
Evidence:   PSUs prescribe graceful degradation when resolution or
            registry surfaces are unavailable. ADR-0126 establishes
            fail-closed behaviour for discovery. The PSUs do not
            distinguish which surfaces may degrade and which must
            fail closed.
Severity:   Major
Recommendation: The distinction is plausibly reconcilable (discovery
            fail-closed; local persistence degrade-open) but the corpus
            never states it. Requires clarification, not necessarily
            amendment of either side.
```

---

# CR-05 — Perspective Interpretations Inside Assertions

```text
Category:   Containment vs Evaluation / Boundary Drift
Location:   PSU-006.7 vs PSU-005, ADR-0115, ADR-0140 (IR-3)
Evidence:   PSU-006.7 states "Assertions contain associated perspective
            interpretations" — a containment claim that reads as
            embedding perspectives inside knowledge. PSU-005 establishes
            perspectives as evaluators of assertions; ADR-0115 and
            ADR-0140 IR-3 keep interpretations as derived materialised
            views over knowledge, not contained state.
Severity:   Major
Recommendation: Re-word PSU-006.7 through an authority act to align with
            the ratified derived-view doctrine, or explicitly define a
            narrow containment meaning that does not violate IR-3.
```

---

# CR-06 — Archival Ownership Split

```text
Category:   SU ↔ SU Ownership Conflict
Location:   knowledge-foundations.md (F:2, "Lattice owns Archival")
            vs service-nomenclature-and-stewardship-model.md
            ("Iceberg owns Archives, Snapshots, Retention")
Evidence:   Two Shared Understanding documents assign archival to
            different stewards. F:12.2 lifecycle stages are split across
            Lattice, Iceberg and Governance with no owner of the overall
            lifecycle sequence.
Severity:   Major
Recommendation: Record in the Ownership Report (see OR-02) and route to
            a reconciliation act. Note that service-nomenclature uses
            the N-series numbering and has no F number, which complicates
            citation (see CR-12).
```

---

# CR-07 — Paradigm Definition Triple Registration

```text
Category:   Finding Duplication (Problematic)
Location:   F1-FC1; F4-FC1; F4-OQ4 (plus F3-A.8 partial statement)
Evidence:   The same paradigm-definition concern space is registered
            three times across two F-series domains, with a fourth
            partial statement in F:3.
Severity:   Major (duplication risk: divergent resolution)
Recommendation: Listed in Deliverable 4 as a consolidation candidate.
            Not closed here.
```

---

# CR-08 — Resolved-But-Unclosed Concerns

```text
Category:   Register Administration
Location:   F12-OQ2 and F3-OQ10; ECOS-F-01 register at lines 123, 386;
            ADR-0139 disposition; ECOS-F-06 Reconciliation Act (2026-11-13)
Evidence:   ADR-0139's disposition directed the next Register
            Reconciliation Act to record F12-OQ2 as Resolved and Closed.
            ECOS-F-06 contains zero F12-OQ2 mentions. The register still
            routes both F12-OQ2 and F3-OQ10 as Open, despite ratified
            resolutions.
Severity:   Major (administrative — creates false open-concern surface)
Recommendation: A future Register Reconciliation Act should record both
            closures. Not executed under this review.
```

---

# CR-09 — Visibility Locus

```text
Category:   PSU ↔ ADR Tension
Location:   PSU-005 (perspective-boundary visibility permissions)
            vs ADR-0133 (visibility-at-access)
Evidence:   PSU-005 discusses visibility evaluated at boundary
            permissions; ADR-0133 ratified visibility determination at
            access time. The two loci are not reconciled in any document.
Severity:   Minor/Major (boundary-sensitive)
Recommendation: Clarify whether boundary permissions are a coarse
            pre-filter and access-time determination the authoritative
            moment, or whether the PSU statement predates and is
            superseded by ADR-0133.
```

---

# CR-10 — Lattice Core / Lattice / Mesh Terminology

```text
Category:   Terminology Drift
Location:   All PSUs; distributed-fabric-model.md; ADR-0142/0143/0144
Evidence:   "Lattice Core", "Lattice" and "Mesh" are used
            interchangeably across the PSUs without a defined
            distinction, while the ratified distributed fabric ADRs
            draw precise boundaries between node, mesh and placement
            concepts.
Severity:   Minor
Recommendation: A terminology alignment pass, likely consuming the
            ADR-0142/0143/0144 vocabulary as the authoritative set.
```

---

# CR-11 — PSU Normative Language vs Advisory Status

```text
Category:   Authority Framing (Systemic)
Location:   All seven PSU documents
Evidence:   Every PSU is marked "Agreed Working Position" /
            advisory / non-authoritative, yet uses normative
            shall/must language throughout. Readers cannot tell which
            statements bind.
Severity:   Minor (systemic — inflates all PSU↔ADR conflicts above)
Recommendation: Either mark each PSU statement with authority class,
            or add a global preamble stating that ratified ADRs
            supersede PSU normative phrasing.
```

---

# CR-12 — knowledge-foundations Filename / F-Number Mismatch

```text
Category:   Documentary Hygiene
Location:   shared-understanding/knowledge-foundations.md
Evidence:   The file is actually F:2 (Lattice Model) content. There is
            no F:2.1-2.7 numbered subsection structure matching other
            files; open-question status is narrative rather than
            labelled. service-nomenclature uses N:1-N:3 with no F number.
Severity:   Minor
Recommendation: Renumber or rename for citation stability before ADR
            extraction exercises that reference findings by number.
```

---

# CR-13 — ADR Register Hygiene

```text
Category:   Register Hygiene
Location:   ADR corpus
Evidence:   - ADR-0090 through ADR-0104 carry no Status line.
            - ADR-0132 through ADR-0141 title lines still carry
              CAND-xxxx / DF-x candidate identifiers.
            - ADR-0124 through ADR-0130 have empty title lines.
            - Two files claim the identifier "ADR-0064".
Severity:   Minor (no architectural content affected)
Recommendation: Administrative reconciliation pass; identifiers and
            titles only, no content changes.
```

---

# CR-14 — CAND-0136 Triple Identity

```text
Category:   Register Administration
Location:   Candidate register; ADR-0131; ADR-0141 F7-OQ1 routing
Evidence:   CAND-0136 carries three overlapping identity readings:
            (a) ratified as ADR-0131; (b) a stale "uncommissioned"
            label; (c) a never-assigned routing as the venue for
            ADR-0141's F7-OQ1 governance-precedence question.
            programme-mapping-register.md has no entries for CAND-0135,
            CAND-0136, DF-B, DF-C, ADR-0143 or ADR-0144.
Severity:   Minor (administrative)
Recommendation: Future register reconciliation act; map entries for the
            promoted candidates and retire stale labels.
```

---

# CR-15 — Stale ECOS Consumption Index

```text
Category:   Register Administration
Location:   .fugue/future/ecos/future-concerns.md
Evidence:   The consumption index contains 12 of 31 ED entries —
            ED-29, ED-30 and ED-31 (all recently registered) are absent,
            as are 16 others.
Severity:   Minor (administrative)
Recommendation: Reconcile the index to the authoritative register at
            .fugue/future/future-concern-register.md in a future act.
```

---

# CR-16 — PSU-004 / PSU-005 Duplication

```text
Category:   Document Duplication
Location:   PSU-004 (Identity, Authentication, Attribution)
            vs PSU-005 (Governance And Core Boundary)
Evidence:   Trust domains, delegated identity and identity lifecycle
            passages are near-verbatim duplicated between the two PSUs.
Severity:   Minor (duplication risk if either copy is later amended)
Recommendation: Listed in Deliverable 4 as a consolidation candidate.
```

---

# Summary Counts

```text
Critical:        1   (CR-01)
Major:           7   (CR-02, CR-03, CR-04, CR-05, CR-06, CR-07, CR-08)
Minor/Other:     8   (CR-09 through CR-16)
```

No concerns were closed, no ownership was changed and no doctrine was
rewritten in the production of this report.
