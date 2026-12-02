# ADR-0145: Authority-Boundary Topology of Lattice 1.0 — CONV-01

**Status:** Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-4, 2026-12-02); published under AUTHORITY-ADR-CONVERGENCE-01 (convergence publication)
**Ratification:** AUTHORITY-ADR-CONVERGENCE-REVIEW-01 — RATIFIED (2026-12-02)
**Date:** 2026-12-02
**Category:** Architecture Convergence Doctrine — Authority-Boundary Topology
**Depends On:** ADR-0155 Federation Architecture Model · ADR-0142 Distributed Fabric Foundations · ADR-0143 Node and Mesh Membership Model · ADR-0152 Registry Addressability Model · ADR-0129 Distributed Discovery Model · ADR-0159 Registry Family Federation Model · ADR-0135 Bridge Lattice Pattern · ADR-0133 Visibility Model · ADR-0125 Collection Model
**Blocks:** None
**Commission:** AUTHORITY-ADR-CONVERGENCE-01
**Numbering:** ADR-0145 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2)

**Provenance:**
- Origin: authority-act (ECOS — ECOS-ecosystem-expansion)
- Source Refs:
  - AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — reserves ADR-0145..ADR-0150 for the Architecture Convergence programme (AD-NR-2)
  - AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions this ADR with acceptance criteria AC-CONV-01-1..7
  - AUTHORITY-ECOS-F-12-1-REVIEW-01 — `B/AUTHORITY-ECOS-F-12-1-REVIEW-01.md` — review act accepting the topology estate (DT-1, DT-3, N-1, N-2, AT-1..AT-3, C-11 resolution, Annex D v2 adoption, AD-12-1-R1..R11); ECOS-F:12:1 COMPLETE · ACCEPTED
  - AUTHORITY-ECOS-F-12-2-REVIEW-01 — `B/AUTHORITY-ECOS-F-12-2-REVIEW-01.md` — review act accepting the sub-lattice/node-test estate (RF-12-2-1..RF-12-2-6, SL-1..SL-8, TD-7R adoption AD-12-2-R7/R8, AC-2 DETERMINED NEGATIVE AD-12-2-R13, AD-12-2-R15..R18); ECOS-F:12:2 COMPLETE · ACCEPTED
  - `B/ECOS-F-12-1-d1-topology-determination.md` — DT-1 (§2), DT-6 (§8), authority-axis statement (§7), scope fences (§11)
  - `B/ECOS-F-12-1-d2-topology-node-model.md` — N-1 (§2), N-2 (§3), N-3 (§4), N-5 (§6), degenerate case (§8)
  - `B/ECOS-F-12-1-d6-determination-package.md` — DT-ID register (§1), DT-2 citation basis
  - `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md` — SL-1 (§3), sub-lattice negations (§5), TR-10 statement (§6)
  - `B/ECOS-F-12-2-d2-node-test-assessment.md` — Node Test instrument (§1), SL-2 (§3), AC-2 negative determination (§4)
  - `B/ECOS-F-12-2-d3-authority-analysis.md` — SL-3 (§2), complete authority axis (§4)
  - `B/ECOS-F-12-2-d6-determination-package.md` — TD-7 base text (§7), sub-lattice posture summary and successor assumptions register (§6)
  - `B/ECOS-F-12-2-review-addendum-addressable-spaces.md` — TD-7R refinement (§1 finding; §9 concluding disposition)

where `B` = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`.

---

## 1. Purpose

This ADR publishes, as convergence doctrine, the accepted topology determinations of ECOS-F:12 work units :12:1 (Topology Determination) and :12:2 (Sub-Lattice Determination). It is a convergence publication: every determination herein is promoted verbatim, or quoted with citation, from the reviewed and accepted ECOS-F:12 deliverable estate. This ADR introduces no new doctrine, terminology, architecture, authority surface or construct; its only act is promotion into the promoted ADR corpus.

The determination promoted at its core: **Topology (authority-boundary sense) is the canonical architectural meaning of topology for Lattice 1.0** — the topology of Lattice 1.0 is the structure of authority domains and their boundaries, not the shape of deployments, runtimes or networks — together with the node vocabulary (node = authority domain), the governing Node Test, the single-authority-domain reduction doctrine, the nesting discipline, and the negative determination that Sub-Lattices do not exist as first-class topology primitives.

## 2. Authority Basis

- ECOS-F:12 is CLOSED; work units :12:1..:12:8 are COMPLETE and ACCEPTED (per the tranche record).
- AUTHORITY-ECOS-F-12-1-REVIEW-01 (Programme Authority; EFFECTUAL UPON ISSUE) accepted the topology determination estate: "The topology determination estate is accepted" (AD-12-1-R6); "The node model is accepted" (AD-12-1-R7); status ECOS-F:12:1 COMPLETE · ACCEPTED (AD-12-1-R11).
- AUTHORITY-ECOS-F-12-2-REVIEW-01 (Programme Authority; EFFECTUAL UPON ISSUE) accepted the sub-lattice determination estate: "The determination estate is accepted" (AD-12-2-R15); status ECOS-F:12:2 COMPLETE · ACCEPTED (AD-12-2-R16).
- AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 reserved ADR-0145..ADR-0150 for the Architecture Convergence programme (AD-NR-2), mapping ADR-0145 = CONV-01.
- AUTHORITY-ADR-CONVERGENCE-01 commissions this convergence publication under acceptance criteria AC-CONV-01-1..7.
- This ADR was published Proposed; it was **RATIFIED by AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-4, 2026-12-02)**. Ratification of the F:12 determinations promoted herein remains with the original F:12 review acts.

## 3. Accepted Inputs

| ID | Content (as registered in the accepted estate) | Accepted by | Originating deliverable |
|---|---|---|---|
| DT-1 | Topology (authority-boundary sense) is the canonical architectural meaning; ADR-0155 D-8 confirmed and extended | AUTHORITY-ECOS-F-12-1-REVIEW-01 (RF-12-1-4) | `B/ECOS-F-12-1-d1-topology-determination.md` §2 |
| DT-2 | Topology node = authority domain; admission by node test | AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R6/R7; SD-12-1-R2 names DT-2 in the accepted estate) | `B/ECOS-F-12-1-d6-determination-package.md` §1 (row DT-2); basis d1 §2 + d2 N-1/N-2 |
| DT-6 | Single-authority-domain reduction doctrine binding :12:2..:12:7 | AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R6; item 5 of the §5 action list) | `B/ECOS-F-12-1-d1-topology-determination.md` §8; `B/ECOS-F-12-1-d2-topology-node-model.md` §8 |
| N-1 | Topology node is an Authority Domain | AUTHORITY-ECOS-F-12-1-REVIEW-01 (RF-12-1-5) | `B/ECOS-F-12-1-d2-topology-node-model.md` §2 |
| N-2 | Node Test adopted as the governing F:12 admission discipline | AUTHORITY-ECOS-F-12-1-REVIEW-01 (RF-12-1-6) | `B/ECOS-F-12-1-d2-topology-node-model.md` §3 |
| N-5 | Nesting discipline (topology presents nesting; never invents authority by nesting) | AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R7 node model accepted; SD-12-1-R2 names N-5) | `B/ECOS-F-12-1-d2-topology-node-model.md` §6 |
| TD-7R | Sub-Lattice lawful residual sense refinement (Addressable Governed Knowledge Space, plane-qualified) | AUTHORITY-ECOS-F-12-2-REVIEW-01 (AD-12-2-R7 adopts TD-7R; AD-12-2-R8 records the restricted sense) | `B/ECOS-F-12-2-review-addendum-addressable-spaces.md` §1, §9; base TD-7 in `B/ECOS-F-12-2-d6-determination-package.md` §7 |
| SL-1..SL-8 | Sub-lattice determination estate (incl. negative determination and authority posture) | AUTHORITY-ECOS-F-12-2-REVIEW-01 (RF-12-2-1..3, AD-12-2-R15) | `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md`, `B/ECOS-F-12-2-d2-node-test-assessment.md`, `B/ECOS-F-12-2-d3-authority-analysis.md`, `B/ECOS-F-12-2-d6-determination-package.md` |
| AC-2 | "Sub-lattices are valid topology nodes" — DETERMINED NEGATIVE | AUTHORITY-ECOS-F-12-2-REVIEW-01 (AD-12-2-R13) | `B/ECOS-F-12-2-d2-node-test-assessment.md` §4 |

Other accepted IDs referenced below by pointer only: DT-3..DT-5, DT-7, DT-8, N-3, N-4, N-6, AT-1..AT-5, TD-1..TD-6 (Annex D v2), TD-8, AS-1..AS-4, VD-1..VD-3, RB-1, C-11, C-1, C-2 dispositions.

## 4. Promoted Determinations

### DT-1 — The Authoritative Architectural Meaning of Topology

```text
DT-1  Topology (authority-boundary sense) is the canonical architectural
      meaning of topology for Lattice 1.0.

      Topology is the structure of independently governed authority
      domains and their relations. It is determined by where authority
      boundaries lie — not by how execution is placed, how runtimes are
      shaped, or how instances are networked.
```

Citation: promoted verbatim from `B/ECOS-F-12-1-d1-topology-determination.md` §2; accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 RF-12-1-4 ("The Authority accepts: DT-1").

### DT-2 — The Topology Node and Its Admission

```text
DT-2 | Topology node = authority domain; admission by node test
```

Citation: DT-2 has no standalone fenced block in the originating deliverables; the text above is the verbatim determinations-register entry from `B/ECOS-F-12-1-d6-determination-package.md` §1 (row DT-2), which cites its determination basis as d1 §2 and d2 N-1/N-2 (both promoted verbatim below and above in this section). Accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R6/R7; estate inheritance confirmed in AUTHORITY-ECOS-F-12-2-REVIEW-01 §1: "governing inheritance from AUTHORITY-ECOS-F-12-1-REVIEW-01 — DT-1, DT-2, DT-6, N-1, N-2, N-5, Annex D v2").

### DT-6 — Single-Node (Single-Authority-Domain) Reduction Doctrine

```text
DT-6  F:12 reduction discipline: every topology, boundary, discovery,
      federation or mesh construct determined in F:12 must reduce
      cleanly to the single-authority-domain case — one authority
      domain governing the whole estate — mirroring ADR-0129's
      requirement that distributed models reduce to the ratified
      single-node case.

      The single-authority-domain case is the current realised posture
      (Lattice at 56e0536) and is the F:12 analogue of ADR-0126's
      single-logical-Lattice assumption.

      Constructs that cannot state their single-domain degenerate case
      are not determination-ready. This doctrine binds :12:2..:12:7 and
      is the mechanism by which the AD-12-OPEN-3 hypothesis (D-8)
      becomes enforceable rather than aspirational.
```

Citation: promoted verbatim from `B/ECOS-F-12-1-d1-topology-determination.md` §8 (D-6); accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R6; §5 item 5: "Note the DT-6 reduction doctrine as binding on :12:2..:12:7 commissions").

### N-1 — The Topology Node

```text
N-1  A topology node (authority-boundary sense) is an AUTHORITY DOMAIN:
     a bounded space within which meaning and authority are held
     locally, whose boundary marks where one governance context ends
     and another begins, and across which nothing — semantics, trust,
     acceptance, authority — crosses by default.
```

Citation: promoted verbatim from `B/ECOS-F-12-1-d2-topology-node-model.md` §2; accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 RF-12-1-5 ("The Authority accepts: N-1 — A topology node is an: Authority Domain.").

### N-2 — The Node Test

```text
N-2  NODE TEST: a candidate node construct qualifies as a topology node
     if and only if it would still exist after any reasonable change of
     implementation.

     Application discipline:
       - "Implementation" includes runtime, deployment shape, storage
         arrangement, transport, provider selection and networking.
       - "Reasonable change" includes any change not itself an
         authority act (a change of authority boundaries is not an
         implementation change — it is an architectural one).
       - A construct that fails the test is implementation-class or
         operational, and may never be stated as a topology node.
```

Citation: promoted verbatim from `B/ECOS-F-12-1-d2-topology-node-model.md` §3; accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 RF-12-1-6 ("The Node Test becomes the governing F:12 admission discipline. Would the construct survive any reasonable implementation change? is hereby accepted as the topology-admission criterion.").

### N-5 — Nesting Discipline

```text
N-5  TM-6's ratified discipline is adopted as a standing constraint:

       "The topology PRESENTS the nesting; it must not INVENT authority
        by nesting."

     Consequence for :12:2: any sub-lattice construct must present an
     authority structure that already exists in the governance estate;
     it may not manufacture authority by structural containment. The
     node test (N-2) applies: a sub-lattice construct qualifies as
     topology only if it denotes an authority structure that survives
     implementation change. No sub-lattice reading is selected here.
```

Citation: promoted verbatim from `B/ECOS-F-12-1-d2-topology-node-model.md` §6; accepted by AUTHORITY-ECOS-F-12-1-REVIEW-01 (AD-12-1-R7 node model accepted; SD-12-1-R2 names N-5 in the estate inherited by :12:2).

### TD-7R — Sub-Lattice Terminology Discipline (Adopted)

Base text (as consolidated for review):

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
```

Refinement adopted by the review act (verbatim from AUTHORITY-ECOS-F-12-2-REVIEW-01 §8):

```text
The term:

Sub-Lattice

may continue to be used in the following restricted sense:

Addressable Governed
Knowledge Space

provided it is explicitly identified as:

- Locator-plane
- Organisation-plane
- Visibility-plane

usage.

It shall not be used to imply:

- Authority Domain
- Topology Node
- Federation Participant.
```

Citation: TD-7 base text promoted verbatim from `B/ECOS-F-12-2-d6-determination-package.md` §7; the TD-7R refinement is recorded in `B/ECOS-F-12-2-review-addendum-addressable-spaces.md` §1 ("TD-7R | TD-7 refinement recommended: the lawful residual senses of 'sub-lattice' should be extended to include the organisation/locator-plane sense — 'addressable governed knowledge space' — pending :12:3/:12:5 determination") and §9; adopted by AUTHORITY-ECOS-F-12-2-REVIEW-01 (AD-12-2-R7: "The Authority adopts: TD-7R"; AD-12-2-R8 quoted above; AD-12-2-R17 closes C-1 and C-2).

### Sub-Lattice Topology Posture (negative determination, quoted with citation)

The following verbatim blocks capture the accepted Sub-Lattice posture of :12:2, including the negative determination on sub-lattice elevation to the topology plane.

From `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md` §3:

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

From `B/ECOS-F-12-2-d2-node-test-assessment.md` §3:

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

From `B/ECOS-F-12-2-d2-node-test-assessment.md` §4:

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

The review act's determination of the negative (verbatim from AUTHORITY-ECOS-F-12-2-REVIEW-01 §10, AD-12-2-R13): "The Authority determines: AC-2 / Sub-Lattice Nodehood / is: DETERMINED NEGATIVE."

Scope clarification carried with the posture (verbatim from AUTHORITY-ECOS-F-12-2-REVIEW-01 §4, SL-1 disposition): "The Authority determines that: SL-1 is a topology-plane determination only. It shall not be interpreted as a determination regarding: Addressable Knowledge Spaces, Visibility Domains, Governed Knowledge Spaces, Collaboration Scopes. Those remain open subjects."

## 5. Superseded Sources

Pointer table only — no legacy file is edited by this ADR.

| Legacy source | Relationship | Pointer |
|---|---|---|
| ADR-0142 Distributed Fabric Foundations — fabric/infrastructure topology vocabulary (`docs/adr/ADR-0142-distributed-fabric-foundations.md`, D-4: "No topology selection is ratified (operational; AB-04)") | superseded-in-part — the infrastructure reading of "topology" is subordinated and renamed-scoped ("fabric/infrastructure topology" / "deployment topology"); the architectural question ADR-0142 reserved is answered by DT-1 | `B/ECOS-F-12-1-d1-topology-determination.md` §2, §4 (DT-4); `B/ECOS-F-12-1-d6-determination-package.md` §1 row DT-4 |
| "Topology-agnostic" as an architectural claim (F:10.10 lineage; ADR-0129 D-2 discipline) | superseded-in-part — retained as a mechanism-plane discipline only; "Lattice is NOT authority-agnostic" (DT-3) | `B/ECOS-F-12-1-d1-topology-determination.md` §3 (DT-3); accepted AUTHORITY-ECOS-F-12-1-REVIEW-01 RF-12-1-7 |
| Bare unqualified word "topology" in determinations | superseded — mandatory two-sense qualification discipline (authority-boundary sense vs infrastructure sense) | AUTHORITY-ECOS-F-12-1-REVIEW-01 §8 (AD-12-1-R4/R5; Annex D v2 TD-1..TD-6) |
| Nested-lattice analysis (TM-6) sub-lattice readings and conditions (C-1/C-2/C-3 analysis-internal labels) | superseded-by-determination — the sub-lattice construct is retired from architectural usage (SL-1; TD-7/TD-7R); nested authority is expressed only as "a topology node in a recorded nesting relation" (N-5) | `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md` §3–§4; `B/ECOS-F-12-2-d6-determination-package.md` §7 |
| ADR-0152 Registry Addressability Model — D-F "sub-lattice addressability" (Fabric Scope) | mapped — locator-layer only, consumed unchanged; lawful residual sense under TD-7/TD-7R ("Addressable Governed Knowledge Space", plane-qualified); never authority | `B/ECOS-F-12-2-d6-determination-package.md` §7; `B/ECOS-F-12-2-review-addendum-addressable-spaces.md` §1, §9 |
| ADR-0159 Registry Family Federation Model — §8/D-2 "a family forms neither a lattice nor a sub-lattice in the authority sense" | consumed — corroborating ratified negation, unchanged | `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md` §3 Grounds 3 |
| ADR-0135 Bridge Lattice Pattern — "Not A Topology Construct" | consumed — ratified negation, unchanged (bridge fails N-2 as a deployment pattern) | `B/ECOS-F-12-1-d2-topology-node-model.md` §4 (N-3 candidate table) |
| ADR-0142/ADR-0143 "node" (fabric/runtime/membership sense) | mapped — layer-disciplined: runtime node ≠ topology node; the two node words must never be conflated (N-4 layer discipline) | `B/ECOS-F-12-1-d2-topology-node-model.md` §5 (N-4) |

## 6. Authority Axis

Four answers, quoted verbatim from the accepted estate.

**Where authority does NOT live** — from `B/ECOS-F-12-1-d1-topology-determination.md` §7 (TR-10 priority-review statement):

```text
Where authority does NOT live (per this determination):
  - in topology elements or deployment shapes (ADR-0155 clarification;
    AR-7 of ADR-0142);
  - in fabric, node or location identity constructs (DT-5; ADR-0142 D-4;
    ADR-0152 D-D);
  - in membership standing, participation or lifecycle state
    (ADR-0143 D-1 verified negations);
  - in meshes, which are operational coordination contexts
    (ADR-0142 D-4);
  - in registry posture (RM-5);
  - in records (ADR-0141 AF-04).
```

Extended to the sub-lattice estate — from `B/ECOS-F-12-2-d3-authority-analysis.md` §4 (complete authority axis, AC-12-2-3):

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
```

**Where authority DOES live** — from `B/ECOS-F-12-1-d1-topology-determination.md` §7:

```text
Where authority DOES live (per the ratified negative doctrine, stated
consistently for :12:7's consumption):
  - in authority domains themselves — meaning and authority are held
    locally within a bounded domain (RA-06; ADR-0155 participant model);
  - exercised through governance under the ratified corpus
    (ADR-0124/0141), recorded in records that carry state and never
    confer authority.
```

And from `B/ECOS-F-12-2-d3-authority-analysis.md` §4:

```text
Where authority DOES live:

  - In authority domains       — the topology nodes
                                 (DT-2/N-1), exercising
                                 governance under recorded
                                 acts
  - In recorded authority acts — the only lawful origin of
                                 nested ownership structure
                                 (nested-lattice condition
                                 2b; ADR-0152 D-G)
```

**What authority is exercised** — the authority that lives in an authority domain is "exercised through governance under the ratified corpus (ADR-0124/0141), recorded in records that carry state and never confer authority" (`B/ECOS-F-12-1-d1-topology-determination.md` §7). Nested ownership structure originates only "as an explicit authority act amending this model" (ADR-0152 D-G, quoted in `B/ECOS-F-12-2-d1-sub-lattice-definition-review.md` §2). No authority is exercised by topology structure itself: authority does not live "in the node's name, address, identity, shape, size or runtime; it lives in the domain the node denotes" (`B/ECOS-F-12-1-d2-topology-node-model.md` §2, TR-10 statement). The cataphatic positive platform-authority attribution remains the open TR-10 gap (`B/ECOS-F-12-1-d1-topology-determination.md` §7: "Positive platform-authority attribution (the cataphatic posture) remains the open TR-10 gap").

**What authority is prohibited** — from `B/ECOS-F-12-2-d3-authority-analysis.md` §4:

```text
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

And from DT-3 (verbatim, `B/ECOS-F-12-1-d1-topology-determination.md` §3, accepted AUTHORITY-ECOS-F-12-1-REVIEW-01 RF-12-1-7): "A deployment may reshape itself freely; it may not reshape authority."

## 7. Non-Responsibilities

This ADR promotes the accepted :12:1/:12:2 topology estate only. Per the scope fences of the accepted estate (`B/ECOS-F-12-1-d1-topology-determination.md` §11; `B/ECOS-F-12-2-*` boundaries-observed sections), it does NOT determine:

- **Sub-lattice addressing** or any addressable segment — addressing and discovery are :12:3's (SL-7: "Addressability remains the responsibility of :12:3").
- **Registry architecture** (:12:4) — no registry posture is determined; the TR-3 alignment discipline (registry aligns with topology, never derives from it) stands unconsumed here.
- **Collaboration boundaries** (:12:5) — including any elevation of "Governed Knowledge Space" to a first-class construct (AUTHORITY-ECOS-F-12-2-REVIEW-01 AD-12-2-R5: "any elevation of Governed Knowledge Space to a first-class architectural construct remains future work").
- **Federation** (:12:6) — the authority-boundary-crossing definition is consumed as ratified posture, not re-determined.
- **Mesh** (:12:7) — C-3 and TR-1 are not adjudicated here (see §8).
- **Addressable Knowledge Space elevation** — AD-12-2-R1/R2 establish only that it "is a legitimate architectural concern" and that "Addressable Knowledge Space ≠ Topology Node"; the elevation question routes to :12:3/:12:5 (AD-12-2-R9/R10).
- **RBAC, permission models, audit models** — remain GOV-owned concerns; no F:12 ownership is created (AD-12-2-R6).
- **Protected concept Topology** (TR-7) — quarantined; tranche authority does not extend to concept-canonicalisation (RF-12-1-12; TD-1).
- **Implementation** — none; the realised estate at Lattice `56e0536` is untouched.

## 8. Successor Direction

- **Ratification.** This ADR was ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-4, 2026-12-02).
- **Convergence corpus.** ADR-0146..ADR-0150 remain reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2) for the remaining Architecture Convergence publications; this ADR claims no mapping beyond ADR-0145 = CONV-01.
- **Mesh and the open hypothesis.** The adopted refined hypothesis (AUTHORITY-ECOS-F-12-1-REVIEW-01 §7, AD-12-1-R2, verbatim): "Mesh and federation semantics shall first be explainable within a single authority domain before being projected across authority boundaries." TR-1 remains OPEN and reframed after :12:2 — "the sub-lattice component of TR-1 is dissolved. The remaining component: Node concerns lifted across trust boundaries remains open and routes to :12:7 Mesh Determination" (AUTHORITY-ECOS-F-12-2-REVIEW-01 §4, SL-8).
- **Successor assumptions register** (verbatim, `B/ECOS-F-12-2-d6-determination-package.md` §6, status after :12:2):

| Assumption | Status after :12:2 |
|---|---|
| AC-1 (TR-1 mesh reduction) | OPEN — reframed; route :12:7 (dissolution of the sub-lattice half recorded) |
| AC-2 (sub-lattices are valid topology nodes) | **DETERMINED NEGATIVE** (d2 §4) |
| AC-3 (identity issuance follows authority-boundary structure) | UNDETERMINED — route :12:3 (untouched) |
| AC-4 (registry architecture aligns with authority topology) | UNPROVEN — route :12:4 (untouched) |
| AC-5 (positive authority attribution without re-introducing C-3) | UNPROVEN — route :12:5/:12:7 (untouched; narrowed on the sub-lattice estate only) |

- **Standing disciplines inheritable downstream.** The Node Test (N-2) and the single-authority-domain reduction doctrine (DT-6) are standing F:12 disciplines, recorded in the F:13 entry-estate (`B/ECOS-F-12-1-d6-determination-package.md` §6); the negative sub-lattice determination is a standing conformance constraint: "no F:13 conformance work may introduce a sub-lattice construct" (`B/ECOS-F-12-2-d6-determination-package.md` §9).

## 9. Acceptance Criteria Self-Check

| Criterion | Result | Evidence |
|---|---|---|
| AC-CONV-01-1 — DT-1 promoted verbatim | **Satisfied** | §4, DT-1 block reproduced character-for-character from `B/ECOS-F-12-1-d1-topology-determination.md` §2; acceptance cited (RF-12-1-4) |
| AC-CONV-01-2 — DT-2 promoted verbatim | **Satisfied** | §4, DT-2 entry: the DT-2 register row text is reproduced verbatim from `B/ECOS-F-12-1-d6-determination-package.md` §1; its determination basis (d1 §2; d2 N-1/N-2) is present verbatim in this ADR (N-1, N-2 blocks) and cited. The register row is quoted as a verbatim short text with full citation; no paraphrase into new claims was performed |
| AC-CONV-01-3 — Node Test included | **Satisfied** | §4, N-2 block reproduced verbatim from `B/ECOS-F-12-1-d2-topology-node-model.md` §3, with the review act's acceptance of the test as the topology-admission criterion (RF-12-1-6) |
| AC-CONV-01-4 — Authority-boundary topology explicitly defined | **Satisfied** | §4, DT-1 block: "Topology is the structure of independently governed authority domains and their relations…" — the explicit definition; reinforced by N-1 (node = authority domain) and §6 authority axis |
| AC-CONV-01-5 — Sub-Lattice topology posture captured | **Satisfied** | §4, "Sub-Lattice Topology Posture": SL-1, SL-2 and the AC-2 negative determination quoted verbatim with citations; the review act's AD-12-2-R13 determination (DETERMINED NEGATIVE) and the SL-1 topology-plane-only clarification are quoted verbatim |
| AC-CONV-01-6 — Superseded vocabulary cross-referenced | **Satisfied** | §5 pointer table cross-references the superseded physical/infrastructural topology readings (ADR-0142 lineage; topology-agnosticism as architectural claim; bare-word discipline; sub-lattice readings; runtime-node conflation) by pointer to the accepted estate — no legacy file edited |
| AC-CONV-01-7 — No new doctrine introduced | **Satisfied** | Every determination in §4 is verbatim source text or a verbatim quote with citation; §5/§6/§7/§8 are pointers and verbatim quotes from the accepted estate; the only editorial content is compile/connective prose and citation lines. Status was Proposed at publication; no ratification act was claimed by this record — ratification was subsequently issued by AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-4, 2026-12-02) |

---

*Compilation note:* this ADR was produced under commission AUTHORITY-ADR-CONVERGENCE-01 as a verbatim promotion of the accepted ECOS-F:12:1/:12:2 topology estate into the promoted corpus. It contains no new determination content. Any divergence between this text and the source deliverables at `B/` is a compilation defect; the source deliverables and their accepting review acts remain authoritative.
