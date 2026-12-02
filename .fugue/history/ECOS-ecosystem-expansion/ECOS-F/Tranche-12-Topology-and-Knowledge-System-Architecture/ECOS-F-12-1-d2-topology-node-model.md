# ECOS-F-12-1-d2 — Topology Node Model
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Work-unit determination record — review-ready.** Effective upon Authority acceptance only. Determines the topology node vocabulary and node test (charter §5.2 :12:1 ownership item 1). Does not determine sub-lattices (:12:2), addressing (:12:3), registry architecture (:12:4), federation (:12:6) or mesh (:12:7).

---

## 1. Mandate

TQ-2: *What constitutes a valid topology node?* This deliverable answers it under the canonical authority-boundary model (D-1 deliverable DT-1) and reconciles the node concept with the ADR-0142/ADR-0143 mechanism plane.

Inputs consumed: TM-2 (ADR-0155 participant model), TM-6 (nested-lattice analysis), TM-7 (RegistryHub/RA analyses and node test), TM-1/TM-3/TM-4 (ADR-0142/0129/0143 mechanism plane), Annex D, RF-12-0-7 (protected concept Topology ≠ architectural topology).

---

## 2. Determination N-1 — The Topology Node

```text
N-1  A topology node (authority-boundary sense) is an AUTHORITY DOMAIN:
     a bounded space within which meaning and authority are held
     locally, whose boundary marks where one governance context ends
     and another begins, and across which nothing — semantics, trust,
     acceptance, authority — crosses by default.
```

Basis:

- ADR-0155 D-8: the Multi-Authority Peer model's participants are **Authority Domains**; authority boundaries are the only architectural topology.
- ADR-0155 D-4 (consumed in :12:0): participants are authority domains; **participation ≠ trust ≠ acceptance ≠ convergence** — the participant relation carries none of these by construction.
- RA-06 (TM-7): "what is federated is exactly 'where', what is local is exactly 'meaning and authority'" — the node is exactly that which holds meaning and authority locally.
- The negative doctrine (RM-5; ADR-0141 AF-04; nested-lattice C-3): nothing inside or about a node confers authority; the node is *where authority lives*, not *what grants it*.

**TR-10 statement (AD-12-0-R7):** authority does not live in the node's name, address, identity, shape, size or runtime; it lives in the domain the node denotes, exercised through governance and recorded in records that carry state and never confer authority.

---

## 3. Determination N-2 — The Node Test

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

Provenance: the node test is the estate's own surviving discipline from the RegistryHub topology analyses (TM-7), where it excluded RegistryHub from nodehood. This determination adopts it as the general node-admission test for F:12, applied to every candidate construct in :12:2..:12:7.

---

## 4. Determination N-3 — Candidate Constructs Evaluated

| Candidate construct | Node test result | Disposition |
|---|---|---|
| Authority domain (ownership domain) | **PASS** — survives any implementation change; an authority act is required to create or dissolve one | **TOPOLOGY NODE** (N-1) |
| Fabric instance (ADR-0142) | FAIL — exists only as a runtime deployment of the mechanism plane; reshaping deployment dissolves and re-creates instances freely (F:10.26 topology change as expected operational condition) | Mechanism-plane construct; identities instances (DT-5), never nodes |
| Runtime node (ADR-0143 member) | FAIL — join, lease, lifecycle and retirement are operational (ADR-0142 D-4 deferral → ADR-0143 D-2) | Mechanism-plane participant; nodehood of the *authority* kind is not node membership |
| Mesh (ADR-0142 D-4) | FAIL — "the operational coordination context within which nodes participate" | Operational context, never a topology node |
| RegistryHub (TM-7) | FAIL — recorded in the source analysis: fails the node test; fenced | Implementation/ownership construct **within** an authority domain |
| Bridge (ADR-0135) | FAIL — "the bridge is Not A Topology Construct" (ratified); a deployment pattern over exchange doctrine | Implementation-class shape (ADR-0155) |
| Sub-lattice (candidate) | UNDETERMINED — deliberately not evaluated to determination grade here | Routed :12:2; must be evaluated against N-1/N-2 when :12:2 executes |
| Family (ADR-0158/0159) | N/A — "a Family forms NEITHER a lattice NOR a sub-lattice" (ADR-0159 D-2); governance construct, not topology construct | Outside topology entirely |

---

## 5. Determination N-4 — Reconciliation With the Mechanism Plane

The estate's two "node" words must never be conflated (F12-CR-7 discipline; Annex D v2):

```text
N-4  LAYER DISCIPLINE:

     Topology node   = authority domain (N-1). Architectural. Stated in
                       authority-boundary vocabulary.
     Runtime node    = an ADR-0143 membership subject: an identity
                       (Node Id) holding membership standing,
                       participating through advertisement + lease +
                       reachability, within a fabric instance.
                       Mechanism plane.

     Composition: runtime nodes are participants *within* fabric
     instances operated *under* an authority domain. The chain is:

       authority domain  (topology node — architectural)
         └─ operates fabric instance(s)  (mechanism plane; Fabric Id)
              └─ holds runtime nodes      (membership; Node Id)
                   └─ participate in mesh(es)  (operational context)

     Authority implications at every link (TR-10 statement):
       - domain → instance: operating a fabric instance confers no
         authority beyond what governance records already grant
         (ADR-0141 S-2 consumed read-only);
       - instance → runtime node: membership standing confers nothing
         (ADR-0143 D-1 verified negations: Membership ≠ Authority,
         ≠ Trust, ≠ Visibility, ≠ Placement, ≠ Capability, ≠ Health);
       - node → mesh: participation confers nothing (ADR-0129: absence
         is safe; presence grants nothing).

     The ADR-0143 four-concept model (Identity / Membership /
     Participation / Authority-never-conferred) is thereby confirmed as
     the mechanism-plane decomposition that composes correctly with the
     authority-boundary topology: it explains how a runtime node
     relates to a fabric instance without ever touching the authority
     question, which is answered one layer up.
```

---

## 6. Determination N-5 — Nesting Discipline (inherited constraint for :12:2)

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

---

## 7. Determination N-6 — Node Boundary Semantics

```text
N-6  An authority boundary is the edge of an authority domain. Across
     it, by default and by construction:

       - semantics do not flow (meaning is local — RA-06);
       - authority does not flow (no topology element grants authority);
       - trust does not flow (trust is a separate, recorded, evaluated
         posture — ADR-0134/0157 vocabularies, mapped :12:6/:12:7);
       - acceptance does not flow (Governance determines acceptance —
         ADR-0115 lineage; ADR-0155 D-4).

     What crossing a boundary IS: federation, by the ratified ADR-0155
     Not-Federation Clarification (authority-boundary crossing, not
     topology, transport, runtime shape or storage arrangement). The
     definition is consumed as ratified posture; its working-through
     is :12:6's.
```

---

## 8. Degenerate Case (DT-6 application)

The single-authority-domain case: one authority domain governing the whole estate, operating the fabric instance(s) it requires. This is the current realised posture (Lattice `56e0536`) and satisfies N-1 trivially — it is the F:12 reduction anchor (D-1 deliverable DT-6). Every multi-node construct must state this case and reduce to it.

---

## 9. Findings Register

| ID | Finding | Grade |
|---|---|---|
| NF-1 | The node vocabulary admits exactly one construct class: the authority domain. All other candidate constructs fail the node test or lie outside topology | Determination |
| NF-2 | The node test is adopted as F:12's general node-admission discipline, binding :12:2..:12:7 | Determination |
| NF-3 | The ADR-0143 four-concept model composes cleanly under the authority topology — no reconciliation conflict exists between the two planes | Determination |
| NF-4 | RegistryHub nodehood is finally and negatively settled by adoption of the node test (TM-7's finding becomes doctrine) | Determination |
| NF-5 | Sub-lattice nodehood is *not* determined; :12:2 owns it under N-1/N-2/N-5 | Scope record |
| NF-6 | Protected concept Topology (TR-7) is untouched; the node model defines architectural topology only, never the protected concept | Scope record |

---

## 10. Boundaries Observed

No implementation change (Lattice `56e0536` unchanged, clean). No Register mutation (RM-12). No sub-lattice, addressing, registry, federation or mesh determination. Register Revision 14; thirteen standing pauses UNLIFTED.
