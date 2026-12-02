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
