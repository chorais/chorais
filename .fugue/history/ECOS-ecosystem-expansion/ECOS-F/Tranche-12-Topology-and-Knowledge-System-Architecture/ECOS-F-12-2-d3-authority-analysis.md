# ECOS-F-12-2-d3 — Authority Analysis
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Work-unit determination record — review-ready.** Delivers the complete authority axis for the sub-lattice determination (AC-12-2-3; AD-12-C-4; RF-12-0-6), answers SQ-7/SQ-8, and demonstrates the review-gate postures RG-12-2-C and RG-12-2-D. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. The Binding

Per AD-12-C-4 and RF-12-0-6, no topology determination is complete unless its authority implications are simultaneously determined. Per TR-10 (Priority Review Item, AD-12-0-R7), every F:12 determination shall explicitly state **where authority does not live** and **where authority does live** where applicable. This deliverable is that statement for :12:2.

---

## 2. SQ-7 — What Authority Does a Sub-Lattice Possess? What Authority Does It Never Possess?

```text
SL-3  Authority answer (SQ-7):

      A sub-lattice possesses NO authority — because a
      sub-lattice does not exist (SL-1). The word names
      no authority holder, no authority source and no
      authority plane.

      The readings that were examined never possessed
      authority either:

        Runtime boundary (K-1)   — mechanism fact; holds
                                   no authority, ever
        Locality partition (K-3) — locator/placement
                                   fact; holds no authority
        Fabric Scope             — locator context, NEVER
                                   authority, authority
                                   source or authority grant
                                   (ADR-0152 D-F, ratified)
        Collection (K-6)         — governed reference
                                   structure; owns no
                                   knowledge (C-R1) and no
                                   authority
        Family (K-4)             — structural participation
                                   only; establishes NO
                                   capability (ADR-0159 §7);
                                   forms neither lattice nor
                                   sub-lattice in the
                                   authority sense (§8)
        Bridge (K-5)             — Not An Authority Holder,
                                   Not A Federated Authority
                                   (ADR-0135 ratified
                                   negations)

      What a sub-lattice NEVER possesses, by ratification
      and by SL-1: authority over knowledge, authority
      over artefacts, resolution authority, trust
      evaluation, visibility regimes, ownership,
      participation rights, federation engagement.
```

## 3. SQ-8 — Can a Sub-Lattice Exist Without Creating New Authority?

```text
SQ-8 answer: YES — trivially, and that is the finding.

  Every reading that survives at all exists without
  creating authority:

    - Runtime boundaries and locality partitions exist
      as mechanism/locator facts and create no authority
      (and therefore fail N-2 — they are not topology).

    - Nesting *presents* without any authority act
      (N-5: topology PRESENTS nesting; it must not
      INVENT authority by nesting).

  Conversely, the only reading that carries authority
  (K-2, nested ownership domain) exists only BY an
  authority act — it does not create authority by
  existing; it records authority already exercised
  (nested-lattice condition 2b; ADR-0152 D-G: structural
  delegation arrives as an explicit authority act, never
  implied by syntax).

  There is no middle case: no construct that is
  "sub-lattice-shaped" both exists and generates
  authority.
```

---

## 4. Complete Authority Axis (AC-12-2-3)

```text
Where authority does NOT live (in the sub-lattice estate):

  - In sub-lattices            — none exist (SL-1)
  - In runtime boundaries      — mechanism plane
  - In locality partitions     — locator/placement plane
  - In Fabric Scope            — locator context only
                                 (ADR-0152 D-F)
  - In collections             — reference structures;
                                 own no knowledge (C-R1);
                                 hierarchy is organisational,
                                 never authority structure
                                 (SL-6, d4)
  - In families                — structural only
                                 (ADR-0159 §7/§8)
  - In bridges                 — Not An Authority Holder
                                 (ADR-0135)
  - In the mere presence of
    nesting                    — N-5

Where authority DOES live:

  - In authority domains       — the topology nodes
                                 (DT-2/N-1), exercising
                                 governance under recorded
                                 acts
  - In recorded authority acts — the only lawful origin of
                                 nested ownership structure
                                 (nested-lattice condition
                                 2b; ADR-0152 D-G)

Authority exercised by :12:2 itself: none. This unit
determines vocabulary and posture only.

Authority prohibited going forward:
  - Structural or namespace delegation implied by naming
    or nesting syntax (ADR-0152 D-G; ADR-0159 §11:
    authority, authority evaluation, resolution authority
    and ownership may never be delegated)
  - Registry-ownership by nesting default (nested-lattice
    watch-item W-6)
  - Collection hierarchy read as authority hierarchy
    (SL-6)
  - Topology determinations without simultaneous
    authority determination (AD-12-C-4)
```

---

## 5. Review-Gate Postures

**RG-12-2-C — Can a Sub-Lattice exist without introducing new authority?**

```text
RG-12-2-C: YES — demonstrated in §3. The readings that
exist without authority are mechanism/locator-plane and
never enter topology (N-2 failure). The reading that
enters topology (K-2) is a topology node whose authority
pre-exists it as a recorded act. No sub-lattice reading
introduces new authority by existing. The temptation the
gate probes — nesting silently minting a new authority
plane — is foreclosed by N-5 and ADR-0152 D-G.
```

**RG-12-2-D — Does the determination reduce cleanly to the single-authority-domain case?**

```text
RG-12-2-D: YES — trivially clean.

  Single authority domain (DT-6 degenerate case): zero
  sub-lattices, zero nesting; the topology model is one
  node. Nothing is lost.

  Multiple authority domains: nested nodes, each an
  authority domain, each related by recorded acts (N-5).
  The word "sub-lattice" contributes nothing in either
  case.

  DT-6 (single-authority-domain reduction doctrine) is
  therefore reinforced, not strained: the doctrine now
  holds with zero residual vocabulary to carry across
  the reduction.
```

---

## 6. TR-10 Posture (Standing)

TR-10 (positive authority-attribution gap) is narrowed by this unit: the negative axis is now complete for the entire sub-lattice estate (§4), and the positive axis is stated (authority lives in authority domains via recorded governance acts). The gap that remains — consistent positive (cataphatic) attribution language across the wider estate — is untouched and remains routed to :12:5/:12:7 (AC-5, :12:1 assumptions register). Nothing here re-opens C-3 (authority locus), which remains :12:7's.

---

## 7. Boundaries Observed

- No federation, mesh, registry-architecture, addressing or discovery determination performed; citations of ADR-0152/ADR-0159/ADR-0135 are consumed at their recorded, ratified grade.
- C-3 untouched (:12:7); AC-1 (TR-1) untouched and challenged only via the reframe recorded in d6 §6 (:12:7 route preserved).
- No implementation, no new record classes, no Register mutation (RM-12), no pause lifted.
- Annex D v2 discipline held (bare-word "topology" qualified per TD-2; node senses per TD-3).
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.
