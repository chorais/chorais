# ECOS-F-12-2-review-addendum — Addressable Spaces, Visibility Domains and Governed Collection Spaces
## Sub-Lattice Determination Work Unit · ECOS-F:12:2 — Review Addendum

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Basis: **Authority Review Amendment Package — ECOS-F:12:2 Sub-Lattice Determination Review** (supplements AUTHORITY-ECOS-F-12-2-REVIEW-01; introduces SR-12-2-A..D and evaluation questions AQ-1..AQ-5, VQ-1..VQ-4, CQ-1..CQ-4).

Executor: Zed (Fugue executor role) — targeted reassessment at the Authority's request.

Record class: **Review addendum — review-ready.** It does **not** alter the executed deliverables (d1..d6 remain as filed, append-only discipline). It records findings, revised C-1/C-2 analyses, the addressable-space, visibility-domain and RBAC assessments, recommended routing and concluding dispositions. Ineffective until accepted through AUTHORITY-ECOS-F-12-2-REVIEW-01.

Restriction honoured: DT-1, DT-2 and DT-6 are not overturned; their actual logic is re-tested (AS-4) and found sound.

---

## 1. Findings Summary

| ID | Finding | Grade |
|---|---|---|
| AS-1 | The distinction the Authority suspects **is architecturally meaningful**: "Sub-Lattice as topology primitive" = rejected (stands); "Sub-Lattice as logical, addressable, governed knowledge space" = survives — but as a grouping expressible entirely by existing ratified constructs, not as a new architectural object | Finding/Clarification |
| AS-2 | **Scoping gap acknowledged**: the executed determination evaluated three readings (runtime boundary, nested ownership domain, locality partition) and the six-candidate node-test set; the "addressable knowledge space" reading was **not separately evaluated**. SL-1's non-existence claim was and remains a **topology-plane** determination; the addendum draws that boundary explicitly | Finding (self-identification) |
| AS-3 | An addressable, bounded, governed knowledge space inside an Authority Domain is **already expressible** by: Fabric Scope locator context (ADR-0152 D-F, ratified); Collections as governed reference structures with governance policy and collection-derived visibility (ADR-0125/ADR-0126, ratified; consumed by ADR-0133); Discovery Scope as a first-class concern (F:9.2); namespace locator behaviour (IA-03, candidate grade). **No new architectural construct is required to express the Authority's `lattice://finance/supplier-invoicing` example** | Finding |
| AS-4 | DT-1/DT-2/DT-6/N-1/N-2/N-5 logic **re-tested and confirmed sound**; the addressable-space reading violates none of them (§2 AQ-5) | Finding |
| VD-1 | Visibility, addressability and governance are **separable concerns** in the ratified estate — and the estate already separates them by ratification (ADR-0133 seven negations; PSU-004 Authentication/Access-Control/Governance split) | Finding |
| VD-2 | Bounded knowledge spaces can exist purely for visibility, purely for addressability, and purely for governance scope — each already has a ratified or recorded carrier; none becomes a topology node | Finding |
| VD-3 | The three concerns **converge on existing objects, not a new one**: the candidate convergence object is the **Collection** (membership = the bound; governance policy field = the governance scope; collection-derived visibility = the visibility scope; Registry-side discovery per F8-D9), with the **Authority Domain** as containing scope and **Fabric Scope** as locator context. Whether a single named "governed knowledge space" object should be elevated is a **:12:5/:12:3 determination**, not settled here | Finding/Routing |
| CB-1 | Collection = Governed Reference Structure **remains true** (C-R1; ADR-0125 ratified) | Finding |
| CB-2 | Visibility, access, RBAC and audit attach **around** a collection without changing what it is — structure vs governed surface are perspectives on one record class | Finding |
| CB-3 | The original C-2 contradiction is **further explained** by "Collection as Structure" vs "Collection as Governed Surface" — a perspective/scope overlay, not a structural conflict | Finding |
| CB-4 | C-2 **remains RESOLVED-BY-REFERENCE**; the superseded ownership reading stays superseded; the lens adds T-5/T-7 overlay to the T-4 classification, not a true contradiction | Finding |
| RB-1 | RBAC-like concerns reveal **no new architectural construct** — they reveal the governance-mechanics estate already recorded: PSU-004 (agreed working position: identity/authentication/attribution/audit/access control; "The Core enforces access. Governance evaluates authority."), ADR-0133 ("Not A Permission Mechanism"; mechanics/authority separation ratified permanent and structural), governance-model.md (detailed RBAC modelling **deferred to GOV**; RBAC Model, Governance Audit Models etc. recorded as identified requirements, not defined) | Finding |
| TD-7R | TD-7 refinement recommended: the lawful residual senses of "sub-lattice" should be extended to include the organisation/locator-plane sense — "addressable governed knowledge space" — pending :12:3/:12:5 determination (§6) | Recommendation |

---

## 2. SR-12-2-A — Addressable Knowledge Space Evaluation

### AQ-1 — Does the accepted determination only reject Sub-Lattice as Topology Node?

**Yes — as to what was tested.** SL-2/AC-2 rejected nodehood via N-2; SL-1's grounds (d1 §3) are all topology-plane grounds (DT-1/DT-2, N-1/N-2/N-5, ratified negations at the authority plane). However, SL-1 was *worded* as non-existence of "a first-class architectural construct" without an explicit plane qualifier. The addendum makes the scoping explicit: the determination rejects sub-lattices **at the authority-boundary (topology) plane**. AS-2 records this as a scoping gap in the executed wording, not an error in the reasoning.

### AQ-2 — Does the determination also reject Sub-Lattice as Addressable Space?

**No.** The addressable-space reading was not in the evaluated candidate set (d2 §2: runtime boundary, nested ownership domain, locality partition, family, bridge, collection). The reassessment now evaluates it (§3). The Authority's challenge has identified a genuine evaluation gap — correctly.

### AQ-3 — Can an Addressable Knowledge Space exist inside an Authority Domain without becoming Authority Domain, Topology Node or Federation Participant?

**Yes — demonstrated by ratified record.** The Authority's example decomposes into existing constructs, none of which is a topology node:

```text
lattice://finance                        → Authority Domain (DT-2/N-1)
lattice://finance/supplier-invoicing     → a bounded knowledge space:
      locator context   — Fabric Scope / namespace path
                          (ADR-0152 D-F: participates in locator
                          construction as locator context; NEVER
                          authority, authority source or grant)
      governance scope  — governance policy fields on the
                          governing collection(s) (ADR-0125;
                          PSU-005 governance/core boundary)
      visibility scope  — collection-derived visibility
                          (ADR-0125/ADR-0126, consumed by
                          ADR-0133), evaluated at access,
                          requester-relative
      discovery surface — Discovery Scope first-class
                          concern (F:9.2); collection discovery
                          a Registry concern (F8-D9)
assertion://finance/supplier-invoicing/a67be563
                                          → addressable artefact
                                            within that locator
                                            context
```

No element of this decomposition creates authority, claims an authority boundary, or crosses one — so it cannot be a federation participant (ADR-0159 §13: Authority Domains are the only federation participants).

### AQ-4 — Which concern does such a construct belong to?

**A combination — and not topology.** It spans:

- **Addressing** — locator context / namespace behaviour (IA-03 candidate: namespace separators are part of the key; hierarchy exists only until a RegistryHub is reached; object registries shall not require hierarchical storage structures) and ADR-0152 D-F Fabric Scope.
- **Discovery/Visibility** — collection-derived visibility (ADR-0125 D-9: visibility, not collection existence, defines reachability); Discovery Scope (F:9.2).
- **Collaboration Boundaries** — governed surfaces for scoped interaction (:12:5's subject).
- **Registry Architecture** — namespace and registry behaviour (:12:4's subject).

The span itself is diagnostic: a construct whose concerns distribute across addressing/visibility/registry/collaboration planes is **not** a topology construct. Topology (DT-1) is authority-boundary structure; this construct creates none.

### AQ-5 — Does such a construct violate DT-1/DT-2/DT-6/N-1/N-2/N-5?

**No — all six confirmed sound against it:**

| Instrument | Test against the addressable-space reading | Result |
|---|---|---|
| DT-1 (topology = authority-boundary structure) | The space claims no authority boundary; it exists *inside* one | Sound — unviolated |
| DT-2 (node = authority domain) | The space is not an authority domain and claims none | Sound — unviolated |
| DT-6 (single-authority-domain reduction) | The space lives wholly within one domain; the reduction loses nothing | Sound — reinforced |
| N-1 (node = authority domain) | Not sought as a node | Sound |
| N-2 (node test) | Not seeking topology admission, so N-2 is not its admission test; note: the space's locator/organisation semantics are logical-plane and can survive implementation change — but that survivability, had it been claimed at the topology plane, is exactly what the :12:1 node model would then govern. It is not so claimed | Sound |
| N-5 (nesting presents, never invents authority) | Locator nesting (`finance/supplier-invoicing`) is presentation-class; namespace delegation remains an authority act, never implied by syntax (ADR-0152 D-G) | Sound — directly enforced |

---

## 3. Revised C-1 Analysis

The executed resolution (SL-4: RESOLVED — T-2 core retired via TD-7; T-6 residual answered in the negative) **stands**. The reassessment refines it:

```text
C-1 revision (scope note):

  The T-2 collision core was TOPOLOGY-PLANE vocabulary:
  "no ratified structural construct" vs the addressing-
  scope-only adoption. That resolution is unchanged.

  The reassessment adds: the collision never extended to
  the locator/organisation plane. The addressing-scope
  sense that survives (ADR-0152 D-F) and the addressable-
  space grouping this addendum assesses are locator-plane
  and organisation-plane phenomena. C-1's structural
  question was correctly answered NO at the topology
  plane; the locator-plane senses were never denied and
  now have an explicit home (TD-7R, §6).
```

**C-1 disposition recommendation: CLARIFICATION ONLY.** The RESOLVED disposition is unchanged; the addendum's scope note should be recorded alongside it.

---

## 4. SR-12-2-B — Visibility Domain Analysis

### VQ-1 — Can a bounded knowledge space exist purely to support Visibility, without becoming a topology node?

**Yes — already ratified.** Collections are visibility classification sources: collection-derived visibility per ADR-0125/ADR-0126, consumed by ADR-0133 ("Visibility ratified as a first-class cross-cutting architectural concern — the governed determination of what may be seen"). ADR-0125 D-9 is decisive: *"collections are optional accelerators, never mandatory boundaries — visibility, not collection existence, defines reachability"*. A visibility-only space is a classification and admission grouping — governance metadata evaluated at access, requester-relative — never a topology node. ADR-0133's negations bind it: Not Authority, Not Governance, Not A Permission Mechanism.

### VQ-2 — Can a bounded knowledge space exist purely to support Addressability, without becoming a topology node?

**Yes.** Fabric Scope participates in locator construction as locator context across fabric instances — never authority (ADR-0152 D-F, ratified). IA-03 (candidate grade) records namespace locator behaviour: namespace separators are part of the key; hierarchy exists only until a RegistryHub is reached; object registries shall not require hierarchical storage structures. The Authority's `finance/supplier-invoicing` path is exactly this: a locator-space, presentational nesting (N-5), no structure claim. Whether the addressing determination formalises a named "addressable space" construct remains **:12:3's** determination — this addendum only establishes that such a space can exist without topology consequence.

### VQ-3 — Can a bounded knowledge space exist purely to support Governance Scope, without becoming a topology node?

**Yes.** Governance policy attaches to objects under a governance authority's recorded acts (ADR-0124 governance/stewardship model; collection governance policy and stewardship fields, ADR-0125; PSU-005 governance/core boundary). A governance scope is a policy-application extent, not an authority origin: scoping policy to `supplier-invoicing` exercises the domain's existing authority; it does not mint a new authority holder. TR-10 discipline: the space is where policy is *applied*; the authority lives in the governance authority whose recorded acts and policies apply it.

### VQ-4 — Do the three concerns converge into a single architectural object?

**They converge on existing objects — no new object is required, and none is created here.**

```text
VD-3  Convergence analysis:

  Separable (ratified): the estate separates the three
  concerns BY RATIFICATION —
    - visibility ≠ governance ≠ authority
      (ADR-0133 seven negations; mechanics/authority
      separation permanent and structural)
    - access control ≠ governance
      (PSU-004: "Access Control answers: Can you do
      this? Governance answers: Should this happen?")

  Convergent carriers (all existing):
    - Collection     — membership (the bound) +
                       governance policy (the governance
                       scope) + collection-derived
                       visibility (the visibility scope)
                       + Registry-side discovery (F8-D9)
    - Authority      — the containing scope within
      Domain           which every such space lives
    - Fabric Scope   — the locator context (ADR-0152
                       D-F)
    - Discovery      — a first-class concern (F:9.2)
      Scope

  Open question (routed, not determined): whether the
  composed grouping — "a separately addressable, bounded,
  governed knowledge space within an Authority Domain" —
  should be ELEVATED to a single named first-class
  construct (a "governed knowledge space"), or remain a
  composition of Collection + locator context + policy
  scope. This addendum does not elevate it. Route: :12:5
  (collaboration boundaries) with :12:3 (addressing).
```

---

## 5. SR-12-2-C — Collection Contradiction Reassessment (Revised C-2 Analysis)

### CQ-1 — Can Collection = Governed Reference Structure remain true?

**Yes — verbatim ratified.** C-R1 (ACA-07 D-3): "Collections do not own Knowledge. Collections are: Reference Structures." ADR-0125 ratifies the F:8 model. The governance-access lens does not disturb this; it *uses* it.

### CQ-2 — Can Visibility, Access, RBAC and Audit exist around a collection without changing what the collection fundamentally is?

**Yes — demonstrated by ratified consumption chains.** Collection-derived visibility consumes ADR-0125/ADR-0126 semantics (ADR-0133) — the visibility mechanics attach *to* the collection without redefining it. PSU-004 separates access control ("Can you do this?") from governance ("Should this happen?") with the Core enforcing access; ADR-0133 ratifies that policy expression, decision recording and audit are *mechanics terminating in governance-owned authority acts*, never authority and never a redefinition of the governed object. The collection's record class is unchanged; governance attaches as policy and mechanics.

### CQ-3 — Is the original contradiction partially explained by "Collection as Structure" vs "Collection as Governed Surface"?

**Yes.** The two recorded positions in C-2 map cleanly onto two perspectives of one record class:

```text
Collection as Structure        → C-R1 / ADR-0125: reference
                                 structure; organises,
                                 exposes and governs
                                 references; owns no
                                 Knowledge or Understanding

Collection as Governed Surface → F:8.5 / ADR-0125 ratified
                                 wording: governance-aware
                                 views; governance policy +
                                 stewardship fields; visibility
                                 classification source;
                                 pre-understanding filter
                                 (D-9); Registry-side
                                 discovery (F8-D9)
```

These are perspectives on one artefact — the surface perspective is *how the structure is accessed*, not a rival ontology of what it is. The apparent incompatibility ("independently governed body" vs "governance-aware views") reads as a scope/perspective collision once the access lens is applied.

### CQ-4 — Does this reduce C-2 to a Perspective/Lifecycle/Governance-Layer difference, or does a true contradiction remain?

**No true contradiction remains.** The executed disposition already revised C-2 to **T-4 (lifecycle difference)** via the located supersession record (ACA-07 D-3 → §C-R1 → ADR-0125). The governance-access lens adds a **T-5 (perspective difference) / T-7 (scope difference) overlay**: "Collection as Structure" vs "Collection as Governed Surface" is a perspective layering within the ratified lifecycle position. The superseded ownership reading ("independently governed body" read as sovereign ownership) remains superseded — ACA-07 D-3 is unaffected by this lens; the prevalence clause still subordinates the residual phrase; SL-5's re-scope ("governed within its own scope under recorded policy, never sovereign") already expresses the governed-surface sense.

**C-2 disposition recommendation: CLARIFICATION ONLY.** RESOLVED-BY-REFERENCE stands; the T-4 classification is confirmed with the T-5/T-7 overlay recorded.

---

## 6. SR-12-2-D — RBAC and Audit Boundary Assessment

The purpose (per the package) is not to design RBAC but to determine whether RBAC-like concerns reveal an architectural construct already present in the estate. **They do — and it is not new.**

```text
RB-1  What the RBAC lens reveals (all recorded, none new):

  1. The authentication / access-control / governance
     separation is already a recorded platform position:
     PSU-004 (Agreed Working Position) —
       Authentication answers:  Who are you?
       Access Control answers:  Can you do this?
       Governance answers:      Should this happen?
       The Core enforces identity.
       The Core enforces access.
       Governance evaluates authority.

  2. Visibility is already ratified as NOT a permission
     mechanism (ADR-0133 seventh negation) — visibility
     determines what may be seen; access control and
     permission enforcement are separate recorded
     concerns; the mechanics/authority separation is
     ratified permanent and structural (policy expression,
     decision recording, audit tiers terminate in
     governance-owned authority acts).

  3. Detailed RBAC modelling is already DEFERRED BY
     RECORD: governance-model.md — "Authority should be
     granted through roles rather than directly through
     identity. Detailed RBAC modelling is deferred to
     GOV." The requirements list (RBAC Model, Governance
     Policies, Governance Audit Models, Governance
     Visibility Models, delegation models, …) is recorded
     as identified-but-undefined, owned by the future GOV
     work stream — not by F:12.

  4. Readonly/scoped/role-based/audit/operational
     governance attach to EXISTING governed objects
     (artefacts, collections, authority domains) under
     governance-owned policy. The "construct revealed" is
     the governed surface composed of collection +
     visibility classification + policy scope — i.e. the
     VD-3 convergence, expressed through objects the
     estate already possesses.
```

**RBAC boundary conclusion:** no new architectural construct; no F:12 determination required or permitted here. F:12 does not design RBAC. The GOV deferral stands; PSU-004 and ADR-0133 are consumed at their recorded grades. Read-only/scoped visibility postures are already governed by ADR-0133's evaluation discipline (requester-relative, at access, fail-closed, no widening).

---

## 7. Recommended Routing

| Item | Route | Basis |
|---|---|---|
| Formal determination of "addressable knowledge space" as a locator/namespace construct | **:12:3** (Addressing and Discovery Determination) | IA-03 candidate-grade namespace behaviour; ADR-0152 D-F; the AQ-3/AQ-4 decomposition; :12:2 hands a negative topology result + positive locator-plane grouping |
| Whether to elevate "governed knowledge space" (the VQ-4 composed object) to a named first-class construct | **:12:5** (Collaboration Boundary Determination), with :12:3 | Collaboration boundaries are the natural home of governed surfaces; the elevation question is a determination, not a clarification |
| Visibility behaviour of any such space | **No routing needed** — already governed | ADR-0133 ratified (collection-derived visibility; evaluation at access; fail-closed; no widening) |
| RBAC, permission enforcement, audit models | **GOV work stream** (existing recorded deferral) — outside F:12 | governance-model.md RBAC deferral; PSU-004 platform position; ADR-0133 Not A Permission Mechanism |
| TD-7 refinement (§ finding TD-7R) | Authority adoption alongside the d6 §8 action list | Terminology candidates are adopted by Authority act |

## 8. TR-10 Statement

Where authority does **not** live: in addressable knowledge spaces, visibility domains, governance scopes-as-policy-extents, collections, locator paths or namespace nesting. Where authority **does** live: in the authority domain's governance — whose recorded acts establish policy and whose policy mechanics (ADR-0133) govern visibility and access expression — with the Core enforcing access per recorded policy (PSU-004) and governance evaluating authority. Every space in this addendum is governed *by* authority; none *is* authority.

## 9. Concluding Dispositions

```text
C-1                   → CLARIFICATION ONLY
  RESOLVED stands (SL-4). Addendum records the scope
  note: the resolution is a topology-plane resolution;
  locator-plane senses were never denied and are re-homed
  by TD-7R.

C-2                   → CLARIFICATION ONLY
  RESOLVED-BY-REFERENCE stands (SL-5; T-1→T-4). Addendum
  records the T-5/T-7 overlay (structure vs governed
  surface perspectives). No true contradiction remains;
  the superseded ownership reading stays superseded.

Sub-Lattice posture   → CLARIFICATION ONLY
  SL-1/SL-2 stand and are confirmed sound at the topology
  plane (AS-4: DT-1/DT-2/DT-6/N-1/N-2/N-5 all unviolated).
  The determination is re-scoped explicitly: "Sub-Lattices
  DO NOT EXIST" is a TOPOLOGY-PLANE determination. The
  Authority's suspected distinction is architecturally
  meaningful and is adopted as the addendum's central
  finding (AS-1):
    - Sub-Lattice as topology primitive        = rejected
    - Sub-Lattice as logical, addressable,
      governed knowledge space                 = survives
      — as a grouping expressible by existing ratified
      constructs (Fabric Scope locator context +
      Collections + collection-derived visibility +
      governance policy scopes + Discovery Scope), with
      the elevation question routed to :12:3/:12:5.
  TD-7 refinement recommended (TD-7R): extend the lawful
  residual senses of "sub-lattice" to include the
  organisation/locator-plane sense, pending :12:3/:12:5
  determination.
```

No determination is amended; no DT instrument is disturbed; no new construct is created; no contradiction is closed (all closures remain the accepting Authority act's, per AD-12-0-R2).

## 10. State Record

Zero code change; Lattice `56e0536` (clean); Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no Register mutation; no pause lifted; executed deliverables d1..d6 unaltered (append-only discipline); protected concept Topology untouched; C-3 untouched (:12:7). All addendum findings review-ready and ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01.
