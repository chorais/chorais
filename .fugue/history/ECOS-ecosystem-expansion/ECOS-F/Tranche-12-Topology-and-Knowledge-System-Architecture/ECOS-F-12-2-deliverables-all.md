# ECOS-F-12-2 — Deliverables (All)
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Consolidated concatenation of D-1..D-6 and the execution record, produced for review convenience. The individual files are the authoritative records.


---

<!-- FILE: ECOS-F-12-2-d1-sub-lattice-definition-review.md -->

# ECOS-F-12-2-d1 — Sub-Lattice Definition Review
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-1 of 7

Record class: **Work-unit determination record — review-ready.** Addresses commission governing questions SQ-1, SQ-2 and SQ-5; consumes the :12:1 estate (DT-1/DT-2/DT-6, N-1/N-2/N-5), C-1, TM-6 and Annex D v2; produces determination SL-1 and the C-1 disposition SL-4. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. Question Restated

SQ-1: **Does a Sub-Lattice exist as a valid architectural construct within Lattice 1.0?**

This question is owned by :12:2 under the binding AD-12-0-R4/R5 (C-1 routed here) and the charter §5.2 :12:2 ownership row. The determination must rest on the accepted :12:1 estate — DT-1 (topology (authority-boundary sense) is the canonical architectural meaning of topology), DT-2 (node = authority domain), DT-6 (single-authority-domain reduction doctrine) — and must not require addressing, registry, federation, mesh or Lattice↔Chorais determinations (commission §9; AC-12-2-8/AC-12-2-9).

---

## 2. The Three Readings

The estate records "sub-lattice" under three candidate readings (nested-lattice analysis, TM-6; per :12:0-d2 census). Each is examined at its actual record class.

| Reading | Claimed nature | Governing evidence at record class |
|---|---|---|
| R-1 Runtime Boundary | A partition of runtime/mechanism structure (separate instance, store, process domain) | ADR-0152 D-F: sub-lattice addressability is **locator-layer only** — Fabric Scope participates in locator construction as locator context across fabric instances; "Fabric Scope ≠ Authority Designation"; "Fabric Scope is NEVER authority, authority source or authority grant" |
| R-2 Nested Ownership Domain | A lattice-in-a-lattice owning its own authority over a subset of the estate | Nested-lattice analysis reading 2 — valid **only under conditions** (single ownership per category; explicit ownership delegation by recorded authority act); ADR-0152 D-G: structural delegation arrives "as an explicit authority act amending this model", never implied by syntax; N-5: topology PRESENTS nesting; it must not INVENT authority by nesting |
| R-3 Locality Partition | A locality/colocation or placement grouping | ADR-0152 D-F locator-layer classification; placement policy (ADR-0144) is placement-layer, not topology-layer |

**Label-collision caution:** the nested-lattice analysis numbers its own adoption conditions C-1/C-2/C-3. Those are analysis-internal condition labels, **not** contradiction-register entries. Throughout this deliverable, bare C-1/C-2 denote contradiction-register entries (Annex C), per the bare-word discipline of Annex D v2 (TD-2 analogue applied to register identifiers).

---

## 3. Determination SL-1 — Sub-Lattices DO NOT EXIST

```text
SL-1  Sub-Lattices DO NOT EXIST as a first-class architectural
      construct in Lattice 1.0.

      The word "sub-lattice" names no construct at the
      authority-boundary plane (DT-1/DT-2). Each recorded
      reading of the word decomposes into a construct that
      already exists at another plane:

        R-1 Runtime boundary      → mechanism-plane fact
        R-2 Nested ownership      → an authority domain that is
          domain                    a topology node under a
                                    recorded authority act
        R-3 Locality partition    → locator/placement-plane fact

      No reading survives as a distinct architectural
      construct requiring new vocabulary, new authority or
      new topology structure.
```

**Grounds:**

1. **The node plane already contains everything R-2 could name.** Under DT-2, a node is an authority domain. A nested ownership domain, where lawfully established by a recorded authority act (nested-lattice condition 2b; ADR-0152 D-G), *is* an authority domain and therefore *is* a topology node. Calling it a "sub-lattice" adds no architectural content beyond the existing node vocabulary plus the recorded nesting relation (N-5). Where no such act exists, the nesting is presentational only and invents no authority (N-5).
2. **R-1 and R-3 fail the node test by construction** (d2 §3): runtime boundaries and locality partitions are mechanism-plane facts that "do not survive any reasonable implementation change" — precisely the criterion N-2 excludes from the topology plane.
3. **The estate's only adopted "sub-lattice model" is addressability-class.** ADR-0152 D-F (ratified, ADDR-01 Fabric Scope Clarification adopted) is the sole sub-lattice model the record adopts — and it is explicitly locator-layer only, never authority. ADR-0159 D-2/§8 (ratified 2026-11-26) then fixes the terminal position:
   > "a family forms neither a lattice nor a sub-lattice in the authority sense, the only adopted sub-lattice model remaining the ADDR-01 Fabric Scope Clarification consumed unchanged, FFM-06 DISCHARGED"
   
   The ratified record therefore already knows of no authority-sense sub-lattice.
4. **The estate's negations corroborate.** ADR-0135 (ratified) negation "Not A Topology Construct" (the bridge is a deployment pattern, not a topology primitive); ADR-0159 §13: Authority Domains are the only federation participants; F8-FC1 records "One Logical Lattice" as the collection model's standing assumption with multi-lattice/federated-collection support explicitly deferred, not established.
5. **The design-concerns corpus contains zero occurrences** of "sub-lattice" or nesting in the entire design-concerns estate (evidence sweep performed during this work unit; execution record §1). No interview candidate, signal or tension entry asserts a sub-lattice construct. The concept has no live constituency in the working estate.

**SQ-1 answer: NO** — as a first-class construct. Sub-lattices do not exist in Lattice 1.0.

**SQ-2 answer:** each reading resolves as per the table in §2: R-1 mechanism-plane, R-2 topology-node-under-recorded-act, R-3 locator/placement-plane. No reading is "a new construct".

**SQ-5 answer:** ADR-0152 D-F addresses **addressability behaviour only**. It does not explain — and does not claim to explain — sub-lattice behaviour as structure, governance or authority. Its Fabric Scope Clarification is a locator-layer device. It is therefore consistent with SL-1: it defines how a locator may name a fabric scope, not what a sub-lattice is.

---

## 4. The C-1 Disposition (SL-4)

C-1 as registered (:12:0-d1 §C-1): *"Sub-lattice has no ratified first-class structural construct"* — classified **T-2 primary** (terminology collision), **T-6 secondary** (architectural tension, "partly — the structural question is genuine"), routed to :12:2. :12:0 pre-stated the rule that if :12:2 locates a supersession record, C-2's classification may be revised; for C-1 itself the register holds the two-position structure: one side records no ratified construct, the other side carries the addressing-scope-only adoption.

```text
SL-4  C-1 disposition: RESOLVED.

      By decomposition and negative determination:

      - The T-2 (terminology collision) core is resolved by
        SL-1 + TD-7: the word "sub-lattice" is retired from
        F:12 architectural usage; the senses it collided
        across are re-homed (mechanism plane, node-under-
        recorded-act, locator plane).

      - The T-6 residual ("the structural question is
        genuine") is answered in the negative: the structural
        question dissolves because the authority-boundary
        plane already expresses every lawful structure the
        word gestured at — as topology nodes in recorded
        nesting relations (N-5), not as sub-lattices.

      Grade: Determination (review-ready; closes via the
      accepting Authority act per AD-12-0-R2).
```

No supersession record was located for C-1 (unlike C-2, d4); the resolution is by determination, not by reference. The register entry closes only through AUTHORITY-ECOS-F-12-2-REVIEW-01.

---

## 5. What a Sub-Lattice Is Not (Commission §11)

```text
A sub-lattice is NOT:
  - an authority domain        (the word names no authority;
                                where nested authority exists
                                lawfully, the construct is a
                                topology node — DT-2/N-1)
  - a topology node            (no candidate reading satisfies
                                N-2 as a sub-lattice — d2)
  - a lattice                  (F8-FC1: one logical lattice is
                                the standing model; ADR-0159 §8:
                                a family forms neither lattice
                                nor sub-lattice)
  - a knowledge owner          (collections own no knowledge —
                                C-R1; nothing downstream owns it
                                either)
  - a registry family          (ADR-0159 §8 negation)
  - a bridge                   (ADR-0135: Not A Topology
                                Construct)
  - an addressing scope        (Fabric Scope is locator context,
                                never authority — ADR-0152 D-F)
  - a federation participant   (ADR-0159 §13: Authority Domains
                                only)
```

---

## 6. TR-10 Statement (Priority Review Item)

Where authority does **not** live under SL-1: in sub-lattices (which do not exist), in runtime boundaries, in locality partitions, in fabric scopes, in the mere presence of nesting. Where authority **does** live: in authority domains — the topology nodes — through governance exercised under recorded acts; nesting presents structure and never invents authority (N-5). No new authority plane is created by this determination; the cataphatic positive-attribution gap (TR-10) is narrowed, not closed, and remains routed to :12:5/:12:7 per the :12:1 assumptions register (AC-5).

---

## 7. Boundaries Observed

- No addressing, discovery, registry-architecture, federation, mesh or Lattice↔Chorais determination performed (commission §9); ADR-0152 D-F is consumed at its recorded grade only.
- No implementation, no runtime topology, no new record classes, no Register mutation (RM-12), no pause lifted.
- Protected concept Topology untouched (TR-7/TD-1); C-3 untouched (:12:7).
- Annex D v2 discipline held: bare-word "topology" always qualified (TD-2); node senses qualified per TD-3.
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.

---

<!-- FILE: ECOS-F-12-2-d2-node-test-assessment.md -->

# ECOS-F-12-2-d2 — Node Test Assessment
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Work-unit determination record — review-ready.** Evaluates every candidate sub-lattice interpretation against the Node Test (N-2), satisfying AC-12-2-4 ("no candidate may bypass the node test") and determining open assumption AC-2. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. The Instrument

N-2 (accepted :12:1), the governing F:12 admission discipline:

```text
Node Test (N-2)

  "Would the construct survive any reasonable
   implementation change?"

A construct enters the topology plane (as a node, per
N-1: node = authority domain) only if it is invariant
across implementation choices. Constructs that depend
on a mechanism, store, runtime shape or placement
belong to the mechanism plane (N-4 layer discipline).
```

AC-12-2-4 requires this test be applied to **every** candidate sub-lattice interpretation. Six candidates exist across the estate. None bypasses the test.

---

## 2. Candidate Evaluation Table

| # | Candidate | Source plane | N-2 outcome | Plane verdict |
|---|---|---|---|---|
| K-1 | Sub-lattice as runtime boundary | Mechanism (instances, stores, process domains) | **FAIL** — a runtime boundary is an implementation fact; a reasonable implementation change (re-sharding, re-hosting, store consolidation) erases or redraws it | Mechanism plane; must not appear in identifiers (RIA-04 posture — locator/naming layer never encodes runtime partitioning as if structural; recorded as :12:3 input, recommendation-grade) |
| K-2 | Sub-lattice as nested ownership domain | Authority plane **iff** recorded act | **PASS — as a topology node, not as a sub-lattice.** It passes *because* it is an authority domain (N-1) established by a recorded authority act (nested-lattice condition 2b; ADR-0152 D-G); without the act it is presentation only and fails N-2 | Topology plane, under existing node vocabulary + N-5 nesting discipline; the "sub-lattice" word is retired (TD-7) |
| K-3 | Sub-lattice as locality partition | Locator/placement plane | **FAIL** — locality is placement- and locator-layer (ADR-0152 D-F; ADR-0144); a reasonable implementation change re-places the data | Locator/placement plane; :12:3 input (W-1, recommendation-grade) |
| K-4 | Registry family as sub-lattice | Record/family plane | **FAIL — by ratified negation.** ADR-0159 §8/D-2: "a family forms neither a lattice nor a sub-lattice in the authority sense"; FFM-06 DISCHARGED | Family structural participation (ADR-0159 §5); outside topology |
| K-5 | Bridge as sub-lattice | Deployment pattern | **FAIL — by ratified negation.** ADR-0135: "Not A Topology Construct"; the bridge is a deployment pattern over the ratified exchange doctrine | Deployment pattern; :12:6/:12:7 handoff estate |
| K-6 | Collection as sub-lattice | Reference-structure plane | **FAIL** — a collection is a governed reference structure (C-R1/ADR-0125), not an authority domain; it holds no authority to be invariant about, and its hierarchy is organisational, never authority structure (d4 §5) | Reference-structure plane; :12:5 collaboration-surface candidate |

---

## 3. Determination SL-2 — No Sub-Lattice Reading Passes N-2 as a Sub-Lattice

```text
SL-2  Node-test evaluation outcome:

      - No candidate sub-lattice interpretation satisfies
        N-2 *as a sub-lattice*.

      - The only candidate that satisfies N-2 at all (K-2)
        does so because it is an authority domain — i.e.
        it enters the topology plane as a topology node
        under a recorded authority act, not as a
        "sub-lattice".

      - K-1, K-3, K-4, K-5, K-6 all FAIL N-2 and are
        re-homed to their own planes (mechanism, locator/
        placement, family, deployment, reference-
        structure respectively).

      Consequence: the topology plane requires no
      "sub-lattice" vocabulary. Existing node vocabulary
      (DT-2, N-1..N-6) plus the recorded-act nesting
      discipline (N-5) is complete.
```

**AC-12-2-4 compliance:** all six candidates evaluated; none bypassed.

---

## 4. Open Assumption AC-2 Determined

AC-2 (:12:1 assumptions register): *"Sub-lattices are valid topology nodes."* Status was UNDETERMINED, routed to :12:2. Per SD-12-1-R3, downstream work may not assume it true; :12:2 must determine it.

```text
AC-2 — DETERMINED: NEGATIVE.

  A sub-lattice is not a topology node.

  No construct named "sub-lattice" qualifies for node
  admission. Where nested authority lawfully exists, the
  construct that is the topology node is the authority
  domain itself (DT-2/N-1) — the "sub-lattice" label
  contributes nothing and is retired (TD-7).

  AC-2 does not remain open. It is discharged by
  determination, review-ready, effective on Authority
  acceptance.
```

This is the strongest form of the challenge the commission demanded (§8, AC-12-2-11): the assumption was not assumed, softened or deferred — it was evaluated against the ratified admission instrument and rejected.

---

## 5. TR-10 Statement

Where authority does **not** live: in any candidate that failed N-2 — none of K-1, K-3, K-4, K-5, K-6 holds authority, and no node admission occurs without it. Where authority **does** live: in the authority domain whose recorded act establishes K-2's nesting — the node plane, through governance. Node admission is an authority phenomenon, never a naming or structural phenomenon.

---

## 6. Boundaries Observed

- No addressing, discovery, registry, federation or mesh determination performed; K-1/K-3 plane verdicts are recorded as :12:3 inputs at recommendation grade only (AC-12-2-9 satisfied).
- No implementation, no new record classes, no Register mutation (RM-12), no pause lifted.
- DT-1/DT-2/DT-6 consistency held (AC-12-2-7): nothing here contradicts the accepted :12:1 estate; SL-2 *operationalises* it.
- Protected concept Topology untouched (TR-7/TD-1); C-3 untouched (:12:7).
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.

---

<!-- FILE: ECOS-F-12-2-d3-authority-analysis.md -->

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

---

<!-- FILE: ECOS-F-12-2-d4-collections-reconciliation.md -->

# ECOS-F-12-2-d4 — Collections Reconciliation
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Work-unit determination record — review-ready.** Dispositions contradiction C-2 (SL-5) by locating and citing the supersession record the commission demanded, answers SQ-6, records the collections posture (SL-6), and records two citation-integrity findings. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. The Contradiction as Registered

C-2 as registered (:12:0-d1 §C-2): *"Collections: independently governed bodies vs governance-aware views"* — classified **T-1 primary** (true contradiction), **T-4 secondary** (lifecycle difference). The :12:0 analysis recorded: two positions assign different governance status to the same named construct; a lifecycle reading (F:8.5 as later refinement superseding F:2.2) was plausible, **but no supersession act between the two positions had been identified**; until such a record was produced, the estate held two live positions of equal recorded grade.

:12:0 pre-stated the rule: **if :12:2 locates a supersession record, revise the classification to T-4 and resolve by reference.**

## 2. The Supersession Record — Located

:12:2 located the supersession record. It is **ACA-07 D-3** (Authority Determination ECOS-F-ACA-07, Part 2 Architecture Closure, Reconciliation & Tranche A Commencement; executed 2026-11-18), recorded as **Addendum C, disposition C-R1** of `knowledge-foundations.md` (§C-R1 — Collections Ownership Correction (D-3)). Verbatim:

> Addendum C — ACA-07 Reconciliation Addendum … Executed 2026-11-18.
> This addendum is appended; the body of this document (F:1–F:2 and Addenda A–B) is preserved unaltered as historical record. **Where this addendum conflicts with the body, this addendum prevails.**
>
> ## C-R1 — Collections Ownership Correction (D-3)
> The Authority has determined (ACA-07 D-3) that:
> ```text
> Collections do not own Knowledge.
> ```
> Collections are: ```Reference Structures``` which organise and expose relationships between artefacts. … Accordingly, the following body statements are **superseded**:
> ```text
> F:2.2 (Knowledge Collections) — where read as assigning ownership of
>       Knowledge to Collections.
> F:2 Closure Summary — the line "Collections / own knowledge".
> ```
> The authoritative position is `collection-model.md` (finding F8-D3), which ACA-07 D-3 declares authoritative where conflict exists.

The chain is completed by **ADR-0125** (Ratified 2026-11-11, collection model), which ratifies the F:8.5 position verbatim — collections as *"hierarchical, purpose-driven, governance-aware knowledge domains"* (§8/F:8.5), first-class logical artefacts that organise, expose and govern **references** without owning Knowledge or Understanding (§2 Collection Principle), with independent identity and lifecycle (§6/F:8.4), visibility as a pre-understanding filter (§9/F:8.6) and collection discovery primarily a Registry concern (§11/F:8.7).

## 3. The C-2 Disposition (SL-5)

The classification is revised per the :12:0 pre-stated rule: **T-1 → T-4** (lifecycle difference). The contradiction is between a superseded lifecycle stage of the collections doctrine and its ratified successor — not between two live positions of equal grade.

```text
SL-5  C-2 disposition: RESOLVED-BY-REFERENCE.

      Supersession chain (verbatim-cited):
        ACA-07 D-3 (2026-11-18)
          → knowledge-foundations.md Addendum C §C-R1
              supersedes "F:2.2 — where read as assigning
              ownership of Knowledge to Collections" and
              the Closure Summary line
              "Collections / own knowledge"
          → declares collection-model.md (F8-D3)
              authoritative where conflict exists
          → ADR-0125 (RATIFIED) ratifies the F:8.5
              position: hierarchical, purpose-driven,
              governance-aware views; collections own
              references, never Knowledge or Understanding.

      Classification revision: C-2  T-1 → T-4
        (lifecycle difference between superseded and
        ratified lifecycle stages of one doctrine).

      Residual: the phrase "independently governed body
      of knowledge" is not named for retirement by C-R1.
      It is governed, not defeated: C-R1's prevalence
      clause ("Where this addendum conflicts with the
      body, this addendum prevails") subordinates it to
      the C-R1 determination wherever it is read as
      assigning ownership or sovereignty.

      Re-scope of the phrase (SL-6): "independently
      governed" is lawful ONLY in the sense
      "governed within its own scope under recorded
      policy" — never in the sense "sovereign". A
      collection is governed; it does not govern
      sovereignly.

      Grade: Determination (review-ready; the register
      entry closes via the accepting Authority act per
      AD-12-0-R2).
```

**SQ-6 answer:** C-2 is resolved through lifecycle distinction **plus located supersession record** — exactly the path :12:0 anticipated. No new determination is required; the architectural content was already determined by ACA-07 D-3 and ratified by ADR-0125. :12:2's contribution is the reference, the classification revision and the residual-phrase re-scope.

## 4. Citation-Integrity Findings (Recorded, Not Actioned)

Per AD-12-0-R2 (no silent register changes) and append-only discipline, :12:2 records two findings about earlier citations **as findings only**; no earlier record is edited.

```text
CF-1  Source-citation correction.
      The commission and the :12:0 estate cite "Source
      F:2.2" and "Source F:8.5" as ECOS-F work units.
      They are not. They are SECTION references:
        "Source F:2.2" = §F:2.2 of
          shared-understanding/knowledge-foundations.md
          (the interview-series foundational document)
        "Source F:8.5" = §F:8.5 of
          shared-understanding/collection-model.md
      The identically-numbered ECOS-F-2-2 (SQLite
      persistence) and ECOS-F-8-5 (deterministic replay)
      work units are unrelated to collections.

CF-2  Supersession-attribution discrepancy.
      Tranche-8 deliverable D-2 (row 26) attributes the
      collections supersession "per POST-7-RESTART estate,
      contact F.10". The POST-7-RESTART estate contains
      zero collection mentions. The operative record is
      ACA-07 D-3 / knowledge-foundations.md Addendum C
      §C-R1 (§2 above).
```

Both findings are informational; neither alters the C-2 disposition, which rests on the verbatim C-R1 text itself.

## 5. The Collections Posture (SL-6)

```text
SL-6  Collections posture (post-reconciliation):

      Collections EXIST as first-class artefacts
      (ADR-0125, F:8 estate) — as governed reference
      structures. They:

        - organise, expose and govern REFERENCES, never
          Knowledge or Understanding (C-R1; Collection
          Principle)
        - hold independent identity and lifecycle
          (F:8.4, F:8.10)
        - carry Governance Policy and Stewardship as
          separate recorded concerns (F:8 estate;
          PSU-005/PSU-006 consumption)
        - act as visibility pre-filters (F:8.6)
        - are NOT authority domains (d2 K-6: fail N-2 —
          they hold no authority to be invariant about)
        - are NOT topology nodes
        - are NOT sub-lattices (SL-1)
        - have organisational hierarchies that are NEVER
          authority structure (One-Parent/Many-Children,
          F8-OQ5 open; new discipline recorded)

      Topology consequence: the collection hierarchy is
      an organisation structure inside an authority
      domain. It never crosses, subdivides or replaces
      the authority-boundary structure (DT-1/DT-2).
```

This posture keeps :12:5's collaboration-boundary work unprejudiced: collections are candidate collaboration surfaces **without authority** (SL-8, d6 §6).

## 6. TR-10 Statement

Where authority does **not** live: in collections — not in their governance policies, not in their hierarchies, not in their stewardship fields. Where authority **does** live: in the authority domain within which collections exist, through governance exercised under recorded policy. Collection governance is governance *of a reference structure*, never governance *of an authority scope*.

## 7. Boundaries Observed

- No addressing, discovery, registry-architecture, federation, mesh or Lattice↔Chorais determination performed. F8-FC1 ("One Logical Lattice" standing assumption; multi-lattice/federated collections deferred) is noted and left to its recorded grade.
- No earlier record silently edited (CF-1/CF-2 are findings only, per AD-12-0-R2 discipline).
- C-1 dispositioned in d1; C-3 untouched (:12:7).
- No implementation, no new record classes, no Register mutation (RM-12), no pause lifted.
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.

---

<!-- FILE: ECOS-F-12-2-d5-addressing-scope-analysis.md -->

# ECOS-F-12-2-d5 — Addressing Scope Analysis
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-5 of 7

Record class: **Work-unit determination record — review-ready.** Records the addressing-scope posture the sub-lattice determination implies (SL-7), demonstrates AC-12-2-9 (addressing independence) and AC-12-2-8 (registry independence), and hands recommendation-grade addressing observations to :12:3. It performs **no** addressing determination. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. Why This Deliverable Exists

The commission (§9) forbids :12:2 from determining addressing or discovery, "except where strictly required to explain Sub-Lattice posture". ADR-0152 D-F is precisely that exception: it is the estate's only adopted "sub-lattice model", and it is addressing-class. This deliverable therefore (a) states what D-F is and is not, at its recorded grade; (b) confirms the sub-lattice determination requires no addressing determination; (c) records the addressing observations generated by :12:2 as :12:3 inputs.

## 2. What ADR-0152 D-F Is — Locator-Layer Only

ADR-0152 (RATIFIED — AD-ADR-ADDR-01-SUBMISSION-01, 2026-11-25; Fabric Scope Clarification ADOPTED) §D-F records the sub-lattice addressability position:

```text
ADR-0152 D-F, at its recorded grade:

  - Sub-lattice addressability is LOCATOR-LAYER ONLY.
  - Fabric Scope may participate in locator construction
    as locator context, locator qualifier — never as
    authority source or authority grant.
  - Fabric Scope ≠ Authority Designation. Where both are
    present, Fabric Scope remains locator-class.
  - Fabric Scope is NEVER authority, authority source or
    authority grant.
  - Namespace delegation (D-G) is an authority act;
    structural delegation arrives only as an explicit
    authority act amending the model — never implied by
    syntax.
```

**SQ-5 consistency:** D-F explains addressability behaviour only (d1 §3). It is the addressability shadow of a construct whose structural body does not exist (SL-1). The ratified record (ADR-0159 §8) confirms this: the Fabric Scope Clarification is the *only* adopted sub-lattice model — i.e. the only sense in which "sub-lattice" survives anywhere in the ratified estate, and it survives as a locator device.

## 3. Determination SL-7 — Addressing-Scope Posture

```text
SL-7  Addressing-scope posture (recommendation-grade;
      determination remains :12:3's):

      No sub-lattice addressable segment exists.
      The addressable estate's structural segments are
      those already ratified by the addressability model
      (ADR-0152). Fabric Scope persists exactly as
      ratified: locator context, never authority.

      Consequence for :12:3: the addressing determination
      inherits a NEGATIVE result from :12:2 — it need not
      design for, reserve, or forbid a sub-lattice
      segment; the construct simply does not exist. The
      only structural nesting the address plane may ever
      express is recorded node nesting (N-5 nesting
      discipline), which follows recorded authority acts.
```

## 4. Addressing Observations Handed to :12:3

All recommendation-grade; none is a determination.

| ID | Observation | Source | :12:3 bearing |
|---|---|---|---|
| W-1 | Address-depth watch-item: deep locator nesting risks re-encoding topology into syntax | Nested-lattice analysis W-1 | :12:3 must decide whether locator depth carries structure — and if so, ensure it is presentation-class (N-5), never authority-class |
| RIA-03 | Registry-identity/addressability pre-concern analysis: addressability layer separation stands | `platform-decisions/registry-identity-addressability-pre-concern-analysis-2026-11.md`; ADR-0152 | :12:3 confirmation baseline |
| RIA-04 | Runtime boundaries must not appear in identifiers as if structural | d2 K-1 | :12:3 naming discipline input |
| RIA-10 | D-G namespace model: delegation is authority, never syntax | ADR-0152 D-G | :12:3 boundary between locator grammar and authority acts |

## 5. Independence Demonstrations

**AC-12-2-9 (addressing independence):** the sub-lattice determination (SL-1, d1) rests on DT-1/DT-2/DT-6, N-1/N-2/N-5, ADR-0159 §8's ratified negation, ADR-0135's ratified negation, the design-concerns zero-occurrence sweep and F8-FC1's recorded posture — **no addressing or discovery determination was required**. SL-7 is a posture statement, not a determination, and is labelled as such.

**AC-12-2-8 (registry independence):** likewise, no registry-architecture determination was required. Family negation (ADR-0159 §8) and bridge negation (ADR-0135) are consumed at their ratified grade; registry-families pre-concern analysis is consumed as candidate-grade evidence only. Registry architecture review remains wholly :12:4's (C-4/C-5/C-9).

## 6. TR-10 Statement

Where authority does **not** live: in locators, addressable segments, Fabric Scope, address depth or naming grammar (ADR-0152 D-F/D-G). Where authority **does** live: in authority domains via recorded acts — and, at the address plane, only through explicit authority acts (D-G), never through syntax.

## 7. Boundaries Observed

- No addressing or discovery determination performed (AC-12-2-9 demonstrated, §5).
- No registry-architecture determination performed (AC-12-2-8 demonstrated, §5).
- No implementation, no new record classes, no Register mutation (RM-12), no pause lifted.
- C-6/C-7/C-8 untouched (:12:3); protected concept Topology untouched (TR-7/TD-1).
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.

---

<!-- FILE: ECOS-F-12-2-d6-determination-package.md -->

# ECOS-F-12-2-d6 — Determination Package
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-6 of 7

Record class: **Consolidated review package for AUTHORITY-ECOS-F-12-2-REVIEW-01.** Contains no new determination content; it consolidates D-1..D-5 for review, maps charter ownership coverage and commission acceptance criteria, answers the review gates, records the future-compatibility map, and lists items requiring Authority action. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| SL-1 | Sub-Lattices DO NOT EXIST as a first-class architectural construct in Lattice 1.0; the three readings decompose to mechanism plane / topology-node-under-recorded-act / locator plane (SQ-1, SQ-2, AC-12-2-1) | d1 §3 | Determination |
| SL-2 | No sub-lattice reading passes N-2 *as a sub-lattice*; K-2 passes as a topology node because it is an authority domain; six candidates evaluated, none bypassed (AC-12-2-4) | d2 §2–§3 | Determination |
| SL-3 | Sub-lattices possess no authority and never did; the only authority-bearing reading exists BY recorded act, not by existence (SQ-7, SQ-8) | d3 §2–§3 | Determination |
| SL-4 | **C-1 RESOLVED** — by decomposition and negative determination; T-2 core retired via TD-7; T-6 residual answered in the negative | d1 §4 | Determination |
| SL-5 | **C-2 RESOLVED-BY-REFERENCE** — supersession located (ACA-07 D-3 → knowledge-foundations.md Addendum C §C-R1 → ADR-0125); classification revised **T-1 → T-4** per the :12:0 pre-stated rule; residual phrase governed by C-R1 prevalence clause and re-scoped (SQ-6, AC-12-2-6) | d4 §2–§3 | Determination |
| SL-6 | Collections exist as governed reference structures (first-class, ADR-0125); never authority domains, topology nodes or sub-lattices; collection hierarchy organisational, never authority structure | d4 §5 | Determination |
| SL-7 | Addressing-scope posture: no sub-lattice addressable segment exists; Fabric Scope persists exactly as ratified (locator context, never authority) — recommendation-grade, determination remains :12:3's | d5 §3 | Posture/Recommendation |
| SL-8 | Future-compatibility map for :12:3/:12:5/:12:6/:12:7 recorded with TR-1 reframe (§6 below) | d6 §6 | Determination/Analysis |
| CF-1/CF-2 | Citation-integrity findings (source-citation correction; supersession-attribution discrepancy) — recorded, not actioned | d4 §4 | Finding |
| TD-7/TD-8 | Annex D v2 additions (§7 below) | d6 §7 | Determination candidates |

**SQ coverage:** SQ-1 → SL-1; SQ-2 → SL-1; SQ-3/SQ-4 → SL-2; SQ-5 → SL-1/d5 §2; SQ-6 → SL-5; SQ-7/SQ-8 → SL-3; SQ-9 → SL-8 (§6); SQ-10 → SL-8/§8. All ten governing questions answered.

---

## 2. Charter §5.2 :12:2 Ownership Coverage

| Charter-owned item | Where determined |
|---|---|
| Whether Sub-Lattices exist; their definition if so | d1 SL-1 |
| Node-test evaluation of every candidate reading | d2 SL-2 |
| Authority model (axis completeness, SQ-7/SQ-8) | d3 SL-3 |
| C-1 disposition | d1 SL-4 |
| C-2 disposition (collections reconciliation) | d4 SL-5 |
| Collections posture | d4 SL-6 |
| Addressing-scope boundary (no determination; posture + handoff) | d5 SL-7 |
| Future-work-unit compatibility | d6 SL-8 |
| Authority-axis completeness test (AD-12-C-4/RF-12-0-6) | d3 §4 — **SATISFIED** |

**Coverage: complete. No charter-owned item is undetermined or deferred by :12:2.**

---

## 3. Acceptance Criteria Compliance (AC-12-2-1 .. AC-12-2-12)

| AC | Requirement | Compliance |
|---|---|---|
| AC-12-2-1 | Sub-lattice status: Exist / Do Not Exist / Deferred — no fourth state | **DO NOT EXIST** (SL-1) — determination, not deferral |
| AC-12-2-2 | If exist, reading determined | Not applicable in the existence sense; all three readings dispositioned per plane (d1 §2) |
| AC-12-2-3 | Authority alignment: where authority does/does not live | d3 §4 — complete axis |
| AC-12-2-4 | Node test against every candidate; no bypass | d2 §2 — six candidates, all tested |
| AC-12-2-5 | C-1 formal disposition | **RESOLVED** (SL-4) |
| AC-12-2-6 | C-2 formal disposition | **RESOLVED-BY-REFERENCE** (SL-5; T-1→T-4) |
| AC-12-2-7 | Consistency with DT-1/DT-2/DT-6 | Held throughout; DT-6 reinforced (d3 RG-12-2-D) |
| AC-12-2-8 | Registry independence demonstrated | d5 §5 |
| AC-12-2-9 | Addressing independence demonstrated | d5 §5 |
| AC-12-2-10 | Future compatibility for :12:3/:12:5/:12:6/:12:7 explicit | d6 §6 |
| AC-12-2-11 | AC-1 (TR-1) and AC-2 challenged, not assumed | AC-2 **determined NEGATIVE** (d2 §4); AC-1 challenged and reframed, remains OPEN for :12:7 (§6) |
| AC-12-2-12 | Charter compliance: Annex D v2, TR-10, C-11 closure posture, authority-axis completeness | Throughout; TR-10 statement in d1 §6, d2 §5, d3 §6, d4 §6, d5 §6; C-11 closure posture untouched |

---

## 4. Review-Gate Answers (RG-12-2-A .. RG-12-2-F)

| Gate | Answer |
|---|---|
| RG-12-2-A — Has a Sub-Lattice been conclusively determined? | **YES** — DOES NOT EXIST as a first-class construct (SL-1); each reading re-homed; ratified estate corroborates (ADR-0159 §8, ADR-0152 D-F, ADR-0135, F8-FC1, design-concerns zero-occurrence sweep) |
| RG-12-2-B — Can a Sub-Lattice be a topology node? | **NO** (AC-2 determined negative) — the only N-2-passing candidate is an authority domain, i.e. a topology node *instead of* a sub-lattice, not as one (d2 §4) |
| RG-12-2-C — Can a Sub-Lattice exist without introducing new authority? | **YES — demonstrated** (d3 §5): authority-free readings are mechanism/locator-plane; the authority-bearing reading records pre-existing authority, never mints it (N-5; ADR-0152 D-G) |
| RG-12-2-D — Does the determination reduce cleanly to the single-authority-domain case? | **YES — trivially** (d3 §5): zero sub-lattices and zero residual vocabulary in the degenerate case; nested nodes under recorded acts in the multi-domain case; DT-6 reinforced |
| RG-12-2-E — Does the determination preserve TR-10 rather than conceal it? | **YES** — TR-10 statement in every determination deliverable (d1 §6, d2 §5, d3 §6, d4 §6, d5 §6); the cataphatic gap explicitly remains OPEN, routed :12:5/:12:7 (AC-5) |
| RG-12-2-F — Have C-1 and C-2 received acceptable dispositions? | **YES** — C-1 RESOLVED (SL-4); C-2 RESOLVED-BY-REFERENCE with located supersession record and T-1→T-4 revision (SL-5); both review-ready, closing only via the accepting act (AD-12-0-R2) |

---

## 5. AD-12-0-R5 Compliance

Both contradictions routed to :12:2 (C-1, C-2) are dispositioned. **No contradiction routed to :12:2 remains undispositioned. The work unit may conclude.** Neither register entry is closed by this unit's own authority; both close via AUTHORITY-ECOS-F-12-2-REVIEW-01.

---

## 6. Future-Compatibility Map (SL-8, AC-12-2-10)

| Work unit | Inherited posture from :12:2 |
|---|---|
| **:12:3 Addressing and Discovery** | Negative result: no sub-lattice addressable segment to design for, reserve or forbid. Inputs handed at recommendation grade: W-1 (address depth), RIA-03/RIA-04/RIA-10 (d5 §4). Fabric Scope persists exactly as ratified. Locator depth must remain presentation-class, never authority-class (N-5) |
| **:12:5 Collaboration Boundaries** | Collections are candidate collaboration surfaces **without authority** (SL-6): governed reference structures, organisational hierarchies never authority structure. AC-5 (positive authority attribution) remains the unit's open challenge |
| **:12:6 Federation** | Unchanged: N-6 stands (crossing a node boundary = federation, :12:6's). No sub-lattice constructs alter the participant model; ADR-0159 §13 (Authority Domains are the only federation participants) reaffirmed by SL-1 |
| **:12:7 Mesh** | **TR-1 reframed, remains OPEN.** The "sub-lattice concerns lifted across trust boundaries" half of the reduction claim dissolves — there are no sub-lattice concerns to lift (SL-1). What remains of TR-1 is the unproven claim that mesh semantics reduce to *node*-concerns lifted across trust boundaries. :12:7 must test that remaining claim against the accepted hypothesis (AD-12-1-R2 refined wording) and the intra-fabric-mesh-without-federation posture (TR-2) |

**AC-1 .. AC-5 status update (successor register):**

| Assumption | Status after :12:2 |
|---|---|
| AC-1 (TR-1 mesh reduction) | OPEN — reframed; route :12:7 (dissolution of the sub-lattice half recorded) |
| AC-2 (sub-lattices are valid topology nodes) | **DETERMINED NEGATIVE** (d2 §4) |
| AC-3 (identity issuance follows authority-boundary structure) | UNDETERMINED — route :12:3 (untouched) |
| AC-4 (registry architecture aligns with authority topology) | UNPROVEN — route :12:4 (untouched) |
| AC-5 (positive authority attribution without re-introducing C-3) | UNPROVEN — route :12:5/:12:7 (untouched; narrowed on the sub-lattice estate only) |

---

## 7. Annex D v2 Additions (TD-7/TD-8)

Proposed extensions to the governing terminology baseline (adoption is an Authority action, §8 item 4):

```text
TD-7  "sub-lattice"
      Retired from F:12 architectural usage.
      Lawful residual senses:
        - historical/quotation (records predating
          :12:2, quoted verbatim)
        - the ADR-0152 D-F addressability sense
          ("sub-lattice addressability" = locator-layer
          Fabric Scope participation; never authority)
      Nested-authority structure shall be expressed as
      "a topology node in a recorded nesting relation"
      (N-5), never as "sub-lattice".

TD-8  "collection"
      A first-class governed REFERENCE STRUCTURE
      (C-R1/ADR-0125): organises, exposes and governs
      references; never owns Knowledge or Understanding;
      never an authority domain; never a topology node;
      never a sub-lattice.
      The collection hierarchy is organisational and is
      NEVER authority structure.
      "Independently governed" (where quoted) is lawful
      only as "governed within its own scope under
      recorded policy" — never "sovereign".
```

---

## 8. Items Requiring Authority Action (for AUTHORITY-ECOS-F-12-2-REVIEW-01)

1. **Accept or amend the determination set** (SL-1..SL-8, CF-1/CF-2) — the core review decision.
2. **Close C-1** by act (RESOLVED, SL-4) — per AD-12-0-R2 discipline.
3. **Close C-2** by act (RESOLVED-BY-REFERENCE, SL-5, T-1→T-4) — per AD-12-0-R2 discipline.
4. **Adopt TD-7/TD-8** as Annex D v2 extensions.
5. **Record AC-2 as determined negative** in the successor assumptions register; note the TR-1 reframe (§6) for :12:7.
6. **Note CF-1/CF-2** as recorded citation-integrity findings (no earlier record edited; routing optional).
7. **Note the :12:3 handoff** — negative sub-lattice result + W-1/RIA inputs at recommendation grade; and the :12:5 handoff (collections as authority-free collaboration surfaces).
8. **Successor direction** — upon acceptance, AUTHORITY-ECOS-F-12-3-COMMISSION-01 (Addressing and Discovery Determination) becomes eligible, consuming C-6/C-7/C-8, DT-7, TD-4, TR-4, TR-13 plus :12:2's addressing inputs.

---

## 9. F:13 Entry-Estate Items Generated by :12:2

- TD-7/TD-8 terminology discipline (if adopted) — carried per charter F12-CR-7.
- The negative sub-lattice determination as a standing F:13 conformance constraint: no F:13 conformance work may introduce a sub-lattice construct.
- The six-candidate node-test table (d2) as a reusable admission precedent.
- CF-1/CF-2 citation-integrity corrections as F:13 documentation-lineage inputs.

---

## 10. State Record

Zero code change; Lattice `56e0536` (clean); Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no Register mutation; no pause lifted; no F:12-exceeding authority exercised. All determinations review-ready and ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts them (charter §5.3).

---

<!-- FILE: ECOS-F-12-2-execution-record.md -->

# ECOS-F-12-2-execution-record
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Commission: AUTHORITY-ECOS-F-12-2-COMMISSION-01 (including the Addendum — Acceptance Criteria and Review Gates)

Executor: Zed (Fugue executor role)

Record class: **Execution record.** Documentation-only work unit; zero code change.

---

## 1. Inputs Consumed

Mandatory inputs per commission:

| Input | Consumption |
|---|---|
| DT-1, DT-2, DT-6 (:12:1 determinations) | Fully consumed; governing frame of d1/d2/d3 |
| N-1, N-2, N-5 (:12:1 node model) | Fully consumed; N-2 applied to six candidates (d2); N-5 nesting discipline operationalised |
| Annex D v2 (TD-1..TD-6) | Consumed; bare-word and node-sense disciplines held; v2 extensions proposed (d6 §7) |
| TM-6 (nested-lattice census entry, :12:0-d2) | Fully consumed; three readings decomposed (d1 §2); label-collision caution recorded |
| C-1 (contradiction register, :12:0-d1 §C-1) | Fully consumed; dispositioned RESOLVED (SL-4, d1 §4) |
| C-2 (contradiction register, :12:0-d1 §C-2) | Fully consumed; supersession record located; dispositioned RESOLVED-BY-REFERENCE with T-1→T-4 revision (SL-5, d4) |
| TR-10 (tension register, :12:0-d5; Priority Review Item) | Consumed; where-authority-does/does-not-live statement delivered in every determination deliverable (TR-10 statement sections) |
| TR-1 (tension register, :12:0-d5) | Consumed; challenged (AC-12-2-11); sub-lattice half dissolved, remainder reframed, remains OPEN for :12:7 (d6 §6) |
| ADR-0152 D-F, D-G | Fully consumed at ratified grade (d1 §3; d5 §2) |
| ADR-0159 (ratified; §8 sub-lattice determination, §7 capability clarification, §11 delegation, §13 participants) | Fully consumed; FFM-06 discharge and terminal sub-lattice position confirmed (d1 §3; d2 K-4) |
| ADR-0135 (ratified; eight negations incl. Not A Topology Construct) | Fully consumed (d2 K-5) |
| ADR-0136 | Consumed — no sub-lattice-specific negations (sweep) |
| Nested-lattice analysis (`platform-decisions/nested-lattice-registry-hierarchy-analysis-2026-11.md`) | Fully consumed; three readings, conditions 2a/2b, watch-items W-1/W-2/W-5/W-6 (d1 §2; d3 §4; d5 §4) |
| Source F:2.2 / Source F:8.5 | Fully consumed — identified as §F:2.2 of knowledge-foundations.md and §F:8.5 of collection-model.md (citation correction CF-1, d4 §4) |
| `collection-model.md` (F:8 estate; F8-D1..D10, F8-OQ1..OQ5, F8-FC1..FC7) | Fully consumed (d4 §5) |
| `knowledge-foundations.md` Addendum C §C-R1 (ACA-07 D-3, executed 2026-11-18) | Fully consumed verbatim; the C-2 supersession record (d4 §2) |
| ADR-0125 (RATIFIED, collection model) | Fully consumed; F:8.5 position verbatim (d4 §2) |
| Design-concerns corpus (`lattice/design-concerns/`, incl. interview sessions and candidate estates) | Evidence sweep performed: **zero occurrences** of "sub-lattice" or nesting across the entire corpus; no collection characterisation; `concept:collection` degree 0; authority-workflow findings Unknown/Unresolved/Deferred (decisive negative finding, d1 §3 ground 5) |
| Website surface | Corroborated via earlier :12:0 records; no re-inspection required |

Supporting estate consumed:

- Commission AUTHORITY-ECOS-F-12-2-COMMISSION-01 + Addendum (AC-12-2-1..12; RG-12-2-A..F) — compliance mapped in d6 §3/§4.
- Charter ECOS-F-12-CHARTER-DRAFT-02 — §5.2 :12:2 ownership row; §5.3 gates; Annex C (C-1/C-2 routing); Annex D.
- :12:0 and :12:1 deliverables and review acts (AD-12-0-R1..R9; AD-12-1-R1..R5; AC-1..AC-5 assumptions register).

---

## 2. Deliverables Produced

| Deliverable | Content |
|---|---|
| ECOS-F-12-2-d1-sub-lattice-definition-review.md | Three readings; SL-1 DOES-NOT-EXIST determination; SQ-1/2/5; C-1 disposition SL-4; estate negations |
| ECOS-F-12-2-d2-node-test-assessment.md | Six-candidate N-2 evaluation; SL-2; AC-2 determined NEGATIVE |
| ECOS-F-12-2-d3-authority-analysis.md | SL-3; complete authority axis; SQ-7/SQ-8; RG-12-2-C/D postures; TR-10 statement |
| ECOS-F-12-2-d4-collections-reconciliation.md | SL-5 C-2 RESOLVED-BY-REFERENCE (ACA-07 D-3/§C-R1/ADR-0125 verbatim chain; T-1→T-4); SL-6 collections posture; CF-1/CF-2 findings |
| ECOS-F-12-2-d5-addressing-scope-analysis.md | SL-7 addressing posture; D-F locator-layer analysis; W-1/RIA inputs for :12:3; AC-12-2-8/9 demonstrations |
| ECOS-F-12-2-d6-determination-package.md | Consolidated review package; ownership coverage; AC compliance; RG answers; future-compatibility map; TR-1 reframe; TD-7/TD-8; Authority action list |
| ECOS-F-12-2-execution-record.md | This record |

Also produced: `ECOS-F-12-2-deliverables-all.md` (concatenation of d1..d6 + this record, per :12:0/:12:1 precedent).

---

## 3. Governing Questions Disposition

SQ-1..SQ-10 all answered (d6 §1 coverage table). All acceptance criteria AC-12-2-1..AC-12-2-12 satisfied (d6 §3). All review gates RG-12-2-A..RG-12-2-F answered (d6 §4). No mandatory question remains unanswered; no mandatory input remains unconsumed.

---

## 4. Restrictions Observed

- No implementation activity — zero code change; Lattice `56e0536` unchanged and clean.
- No addressing determination (C-6/C-7/C-8 → :12:3); no discovery determination; no registry-architecture determination (C-4/C-5/C-9 → :12:4); no collaboration-boundary determination (:12:5); no federation determination (:12:6); no mesh determination and no C-3 adjudication (:12:7); no Lattice↔Chorais boundary determination.
- No specification amendment; no charter amendment (AD-12-0-R9 posture preserved).
- No contradiction closed by this unit's own authority — C-1 and C-2 dispositions are review-ready and close only via the accepting Authority act (AD-12-0-R2).
- No earlier programme record silently edited — CF-1/CF-2 recorded as findings only (d4 §4).
- No Register mutation (RM-12); no pause lifted; no new record classes created; no runtime topology created; no F:13 authority exercised.
- Protected concept Topology never defined or used as doctrine (TR-7/TD-1).

---

## 5. Programme State at Execution

- Lattice: commit `56e0536`, clean working tree.
- Register Revision: 14.
- Standing pauses: thirteen, UNLIFTED.
- Tranche posture: ECOS-F:12 CHARTER RATIFIED · ACTIVE; :12:0 COMPLETE · ACCEPTED; :12:1 COMPLETE · ACCEPTED; :12:2 EXECUTED — review pending.
- Determination effectiveness: all :12:2 outputs are review-ready and ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts them (charter §5.3).

---

## 6. Successor

Upon Authority review and acceptance: AUTHORITY-ECOS-F-12-3-COMMISSION-01 (Addressing and Discovery Determination), consuming C-6/C-7/C-8, DT-7, TD-4, TR-4, TR-13, Annex D v2 (as extended by TD-7/TD-8 if adopted), and :12:2's addressing inputs (W-1, RIA-03/04/10, SL-7 negative result) at recommendation grade.
