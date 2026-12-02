# ECOS-F-12-1-d3 — Authority-Topology Analysis
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-3 and TQ-4. Consumes :12:0-d3 (authority-boundary analysis) and carries its findings forward at determination grade where :12:1 owns them. No authority is assigned, delegated or amended; the C-3 adjudication remains :12:7's.

---

## 1. The Two Questions

- **TQ-3.** What relationship exists between topology and authority?
- **TQ-4.** Can topology be determined without simultaneously determining authority?

AD-12-C-4 pre-commits the answer to TQ-4 (*no topology determination shall be considered complete unless its authority implications are simultaneously determined*), and RF-12-0-6 reaffirms it as a :12:0 review finding. The analysis below establishes *why* the constraint is correct on the estate's own evidence, and then performs the simultaneous determination (D-1 deliverable §7).

---

## 2. Why Topology and Authority Are One Question (TQ-3)

The census (TM-1..TM-9) shows that every topology model in the estate is implicitly an authority model:

- **TM-2 (ADR-0155)** states the relationship affirmatively: authority boundaries *are* the architectural topology. Its topology classes are classes of authority arrangement (Multi-Authority Peer has doctrinal content; the others are explicitly implementation-class because they arrange no authority).
- **TM-1 (ADR-0142)** demonstrates the negative case: the infrastructure record rigorously avoids topology doctrine (AB-03/AB-04; "No topology selection is ratified") precisely because topology selection in *its* plane would silently arrange nothing authoritative — its constructs (Fabric Id, Node Id, Mesh, Location) are defined with *no semantic standing* (D-4). The mechanism plane can state topology only as operational shape.
- **TM-6 (nested-lattice)**: "the topology PRESENTS the nesting; it must not INVENT authority by nesting" — nesting is authority presentation, never authority origination.
- **TM-7 (RegistryHub/RA)**: the node test separates constructs by whether they survive implementation change — which is a test of whether they carry authority structure. RegistryHub fails it because it is an ownership *implementation* within a domain.
- **TM-8 (IA-09)** is the counter-case: the one record asserting topology-plane authority ("Authority belongs to the Fabric… The Mesh remains authoritative") is precisely the estate's one authority conflict (C-3). A topology model that asserts authority is either a genuine authority model (needing adjudication) or an error. Either way the relationship is confirmed: topology claims and authority claims are inseparable.

**Finding (AT-1):** topology (authority-boundary sense) and authority are not related subjects; they are the same subject stated twice. A topology determination is an authority determination wearing geometric vocabulary. This is why AD-12-C-4's constraint is correct rather than merely procedural.

---

## 3. TQ-4 — Impossibility of Separation, Demonstrated

Determining topology without determining authority would leave one of three incoherencies:

1. **Vocabulary without referent** — "node", "boundary", "peer" would have no admission test (nothing to be a node *of*), collapsing into deployment-shape description, i.e. TM-1's plane, which ADR-0142 itself declines to call architectural.
2. **Hidden authority origination** — any structure presented as topology silently suggests containment, precedence or reach (TM-6's exact hazard). The negative doctrine (RM-5, ADR-0141 AF-04, C-3) exists because the estate has already observed this failure mode.
3. **Unadjudicated conflict** — the C-3 contradiction cannot even be *framed* without an authority-stated topology; :12:7's adjudication consumes :12:1's frame (AD-12-0-R4: C-3 → :12:7, with :12:1 supplying the topology frame per :12:0-d3 AF-2).

**Conclusion (AT-2, determination-grade):** TQ-4 answered *no* — topology cannot be determined without simultaneously determining authority. Compliance is demonstrated in D-1 §7, where every determination (DT-1..DT-8) carries its authority implication in the same record.

---

## 4. The Apophatic Chain — What This Determination Stands On

:12:0-d3 AF-1 (accepted, RF-12-0-5): the estate's authority doctrine is **strong apophatically** ("X never confers authority") and **weak cataphatically** (few positive attributions, conflicting at the distributed boundary). :12:1's topology determination is built deliberately on the apophatic chain, which is ratified, consistent and strong:

| Apophatic record | Content |
|---|---|
| RM-5 | Registry posture never grants authority |
| ADR-0141 AF-04 | Records carry state. Records never confer authority |
| ADR-0155 clarification | No topology element grants authority |
| ADR-0151 D-2 | Ownership never enters identity |
| ADR-0152 D-D | A locator designation references authority; it never confers it |
| ADR-0143 D-1 | Membership ≠ Authority, ≠ Trust, ≠ Visibility, ≠ Placement, ≠ Capability, ≠ Health |
| ADR-0142 D-4 | Location has no semantic standing |
| Nested-lattice C-3 | Topology presents; it does not invent authority by nesting |
| ADR-0133 | Visibility is not an authority |
| ADR-0129 | Absence is safe; presence grants nothing |

**Finding (AT-3):** the apophatic chain is sufficient to determine the topology model's *authority posture* completely (where authority does not live; what topology cannot do) without resolving the cataphatic question (the positive attribution conflict C-3). This is exactly the division of labour :12:0-d3 AF-2 anticipated: :12:1 supplies the frame; :12:7 adjudicates.

---

## 5. TR-10 Priority-Review Statements (AD-12-0-R7)

As a Priority Review Item, every F:12 determination shall explicitly state where authority does not live and where authority does live, where applicable. :12:1's consolidated statement:

```text
WHERE AUTHORITY DOES NOT LIVE (determination-grade, this unit):
  - in topology elements, shapes, structures or relations (ADR-0155);
  - in deployment, placement, transport or storage arrangement
    (ADR-0142 AB-03/AB-04; DT-3);
  - in identity constructs — Fabric Id, Node Id, Lattice Identifier —
    (DT-5; ADR-0151 D-2; issuance deferred, :12:3's OQ-4);
  - in locators and location (DT-7; ADR-0142 D-4; ADR-0152 D-D);
  - in membership standing, participation, lifecycle state
    (ADR-0143 D-1);
  - in meshes and operational coordination contexts (ADR-0142 D-4);
  - in registry posture (RM-5); in visibility (ADR-0133);
  - in records of any class (ADR-0141 AF-04).

WHERE AUTHORITY DOES LIVE (stated at the frame grade this unit owns):
  - in authority domains — meaning and authority are held locally
    within a bounded domain (RA-06; ADR-0155 participant model);
  - exercised through governance under the ratified corpus
    (ADR-0124/ADR-0141), recorded in records (which carry state,
    never confer it).

REMAINING OPEN (not this unit's):
  - the positive platform-authority attribution conflict C-3
    (IA-01 record-authoritative vs IA-09 mesh-authoritative) — :12:7;
  - positive attribution for specific actors/surfaces (auth-01 hold;
    Host/Boundary/Engine candidate lineage) — TR-10 gap, :12:5/:12:3
    routes, potentially requiring layer-2 Authority acts
    (:12:0-d3 AF-7).
```

---

## 6. Programme-Layer Note (layer separation)

Per :12:0-d3 §6, platform authority (layer 1) and programme governance authority (layer 2) are distinct and must not be conflated. :12:1's determinations are layer-2 records (executor determinations awaiting Authority acceptance); they determine layer-1 architecture. No layer-2 authority act occurs in this unit; no pause is lifted; no F:12-exceeding authority is exercised (commission §7 restrictions observed).

---

## 7. Consistency Statement for :12:7

The topology model stated in this unit is **consistent with the negative doctrine and agnostic between IA-01 and IA-09**: it fixes that authority lives in authority domains and never in topology elements, without determining whether the mesh plane holds authority. Both C-3 outcomes (record-authoritative reaffirmed; mesh-authoritative rejected or degenerated) are expressible within the DT-1 model. :12:7 therefore inherits a frame that does not pre-judge its adjudication — the correct handoff shape per AD-12-0-R4.

---

## 8. Findings Register

| ID | Finding | Grade |
|---|---|---|
| AT-1 | Topology (authority-boundary sense) and authority are the same subject stated twice; every census model is implicitly an authority model | Analysis |
| AT-2 | TQ-4 answered NO — separation is impossible for the three reasons in §3; compliance demonstrated per-determination | Determination |
| AT-3 | The apophatic chain fully determines the topology model's authority posture without resolving C-3 | Determination |
| AT-4 | The :12:1 frame is C-3-agnostic by construction; :12:7 inherits a non-prejudicial frame | Determination |
| AT-5 | TR-10 consolidated statement delivered (§5); the cataphatic gap remains open and routed | Scope record |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
