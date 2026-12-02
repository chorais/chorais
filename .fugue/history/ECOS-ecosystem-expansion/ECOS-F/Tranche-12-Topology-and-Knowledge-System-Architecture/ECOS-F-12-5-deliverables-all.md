# ECOS-F-12-5-d1 — Collaboration Boundary Model

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consumes:** DT-1 (topology = authority-boundary structure), DT-2 (node = authority domain), DT-6 (single-authority-domain reduction doctrine), N-1/N-2/N-5, TD-1..TD-7R (Annex D v2), AKS-1..AKS-5, VD-1..VD-3, AD-12-3-R5, AD-12-3-R12, REG-4, REG-7, REG-8, REG-10, REG-16, DM-1..DM-10, AM-1..AM-8, AA-1..AA-6; ADR-0133 (D-1..D-12), ADR-0134 (D-1..D-12), ADR-0135 (D-1..D-12), ADR-0155 (D-1..D-10), ADR-0157 (D-1..D-11), ADR-0158 (D-1..D-12), ADR-0159 (D-1..D-14) — all ratified; Knowledge Exchange Model (F:11 estate), Governance Model (F:7 estate), Service Nomenclature and Stewardship Model, Collection Model (F:8 estate), Discovery Model (F:9 estate).
**Decision principles (commission §8A):** DP-12-5-1..DP-12-5-10 are binding evaluation disciplines throughout; the TR-10 four-part axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** the bare word "topology" is qualified throughout — "topology (authority-boundary sense)" where DT-1 applies.

---

## 1. What a Collaboration Boundary Is (CB-1 — answers CQ-1)

```text
CB-1  A COLLABORATION BOUNDARY is the AUTHORITY BOUNDARY ITSELF
      (DT-1), viewed from the RELATIONSHIP PLANE — the recorded,
      governed surface across which independently governed
      Authority Domains interact.

      Determination grounds:

      (1) DT-1 exhausted the topology (authority-boundary
          sense) of Lattice 1.0 at :12:1: topology IS
          authority-boundary structure. There is no second
          boundary kind for collaboration to introduce.
          A "collaboration boundary" is therefore not a new
          boundary — it is a RELATIONSHIP POSTURE across the
          one boundary kind the architecture admits.

      (2) DP-12-5-6 (composition before creation): the estate
          already expresses bounded cross-boundary interaction
          entirely through ratified constructs — visibility
          policy (ADR-0133), authority designation (AM-4,
          ADR-0152 D-D), trust posture records (ADR-0134),
          governance alignment records (ADR-0134 D-6),
          provenance carriage (ADR-0157 D-4/D-5), exchange
          agreements (Knowledge Exchange Model), declared
          family structure (ADR-0159 D-1). No new boundary
          object is required and none is created.

      (3) DP-12-5-5 (collaboration is not federation): the
          collaboration plane is answerable WITHOUT federation
          semantics. Collaboration is the governed relationship
          between independently governed domains; federation is
          one specific capability family across that
          relationship — and remains owned by :12:6.

      Consequently:

      - a Collaboration Boundary has NO authority of its own;
      - it is not a topology node (authority-boundary sense),
        not an Authority Domain, not a federation participant
        (ADR-0159 D-7: only Authority Domains participate);
      - it FAILS nothing because it claims nothing — it is a
        plane of description, not a construct requiring N-2
        admission. Where a candidate COLLISION construct is
        proposed (a named boundary object), it is evaluated
        in d3 under DP-12-5-7 and fails elevation.
```

Basis: DT-1/DT-2/DT-6 (:12:1); AKS-2/AS-4 (composition posture); ADR-0135 D-1/D-2 (bridge = pattern of governance estates, not a new architectural element — the estate's own precedent that cross-boundary venues need not be new primitives); ADR-0155 D-1 ("topology and mechanism do not federate; authority boundaries federate").

**Authority statement (DP-12-5-10):** where authority does not live — in the collaboration boundary, which is a descriptive plane over authority boundaries and holds none. Where authority does live — in the Authority Domains on each side, through recorded acts. What is exercised — each domain's authority over what it admits, publishes, references and accepts across the boundary. What is prohibited — the boundary creating, holding, transferring or implying any authority; any collaboration construct becoming an authority origin.

## 2. What Collaboration Is (CB-2 — completes CQ-1)

```text
CB-2  COLLABORATION is the GOVERNED CROSSING of knowledge,
      meaning and reference between independently governed
      Authority Domains, accomplished through RECORDED
      INSTRUMENTS.

      The governing exchange doctrine is ratified and is
      adopted here unchanged at the collaboration plane:

      "Knowledge Exchange occurs between independent Knowledge
      Fabrics."  … "Knowledge Exchange is governed before it is
      connected."  (Knowledge Exchange Model §2)

      "The existence of connectivity does not imply: Visibility,
      Subscription, Discovery, Exchange, Federation rights."
      (Knowledge Exchange Model §4, Exchange Rule)

      Collaboration therefore has THREE necessary elements:

      (a) TWO INDEPENDENTLY GOVERNED PARTIES — Authority
          Domains (DT-2); a domain cannot collaborate with
          itself, and no third party (bridge, hub, family)
          substitutes for a participant (ADR-0135 D-2/D-8;
          ADR-0159 D-7).

      (b) A RECORDED INSTRUMENT — visibility grants, exchange
          agreements, subscriptions, designations, alignment
          records, trust posture records, provenance carriage.
          Every instrument names its declaring authority
          (AB-4, d2). Unrecorded crossing is not collaboration;
          it is exposure, and the estate's default posture
          toward it is denial:
          "Cross-organisational exchange should be denied unless
          explicitly permitted." (Knowledge Exchange Model §11)

      (c) GOVERNED EVALUATION AT EACH SIDE — visibility is
          evaluated at access (ADR-0133 D-3); trust is
          evaluated at use (ADR-0134 D-4); provenance is
          evaluated, never obeyed (ADR-0157 D-5/D-6).
          Collaboration is REVERSIBLE:
          "Knowledge exchange remains revocable."
          (Knowledge Exchange Model §19)
```

Basis: Knowledge Exchange Model §2/§4/§11/§19; Governance Model F:7.1; ADR-0133 D-3/D-8; ADR-0134 D-4/D-5; ADR-0157 D-5/D-6.

**Authority statement:** collaboration creates no authority; every element (a)–(c) exercises authority that already lives in the participating domains.

## 3. What Collaboration Is Not (CB-3 — completes CQ-1; AC-12-5-10)

| Collaboration is not | Because | Instrument |
|---|---|---|
| **Federation** | Federation is one capability family across the relationship; it is determined at :12:6. Collaboration semantics must stand alone within a single authority domain before projection (DP-12-5-5; AD-12-1-R2 hypothesis refined wording) | CB-5; fence FED-* → :12:6 |
| **A topology construct** | It creates no authority boundary; DT-1/DT-2 exhausted at :12:1; N-2 not sought (CB-1 ground 3) | CB-1 |
| **Trust** | "trust creates, delegates, substitutes or federates no authority" (ADR-0134 D-1); trust is an instrument input, not the relationship itself | CB-4 |
| **Visibility** | "Ownership, Stewardship and Visibility remain independent axes" (ADR-0133 D-2); visibility is one instrument among several | CB-4; DP-12-5-3 |
| **A mechanism or protocol** | "Federation is primarily a governance concern. Federation is secondarily a networking concern." (Knowledge Exchange Model §2) — a fortiori collaboration; mechanics are GOV/F:13 territory | d2; RB-1 lineage |
| **A new record class or primitive** | DP-12-5-6/DP-12-5-7: composition survives; d3 elevation test fails for every candidate | E-1..E-4 (d3) |

**Authority statement:** the negations preserve the apophatic doctrine; no negative here creates positive attribution — positive attribution is handled per-instrument (AB-4).

## 4. Participating Objects and the Instrument Set (CB-4 — answers CQ-2, CQ-4)

```text
CB-4  PARTICIPANTS and INSTRUMENTS of collaboration:

      PARTICIPANTS (who may collaborate):
        P-1  AUTHORITY DOMAINS — the primary and, at the
             federation plane, the sole participants
             (DT-2; ADR-0159 D-7).
        P-2  GOVERNED SURFACES within a domain — Collections
             (governed reference structures, REG-4/SL-6
             lineage), Registries (governed meaning-plane
             surfaces, REG-1), Addressable Knowledge Spaces
             (compositions, AKS-1) — participate as TARGETS
             and SOURCES of instruments, never as parties.
             A surface cannot be a collaborator because it
             holds no authority to collaborate WITH.
        P-3  BRIDGES — a bridge is a venue for collaboration,
             not a participant: "The Bridge Lattice is a
             pattern of governance estates, not a new
             architectural element" (ADR-0135 D-2).

      INSTRUMENTS (how collaboration is recorded):
        I-1  VISIBILITY POLICY / GRANTS (ADR-0133; evaluated
             at access, fail-closed D-9).
        I-2  AUTHORITY DESIGNATION (AM-4; ADR-0152 D-D) —
             reference to authority, never a grant.
        I-3  EXCHANGE AGREEMENTS — import, shared reference,
             subscription, mirror (Knowledge Exchange Model
             exchange modes; Subscription/Mirror Agreements).
             Federation Agreement is reserved to :12:6.
        I-4  TRUST POSTURE RECORDS, fabric plane
             (ADR-0134 D-3) — held by one fabric about
             another; evaluated at use; never transitive.
        I-5  REGISTRY-PLANE TRUST + PROVENANCE CARRIAGE
             (ADR-0157 D-2..D-6) — Layer A gate, provenance
             floor, evidence-not-obedience.
        I-6  GOVERNANCE ALIGNMENT RECORDS (ADR-0134 D-6/D-7)
             — structural relationships between governance
             models, levels 0–3.
        I-7  DECLARED FAMILY STRUCTURE consumed cross-
             boundary (ADR-0159 D-1/D-4) — structural
             consumption, grants nothing.
        I-8  COLLECTION SUBSCRIPTION (Collection Model §14)
             — "Subscription provides awareness. Subscription
             does not necessarily provide knowledge."

      SC-12-5-6 COMPLIANCE MODEL — every instrument carries:
        - AUTHORITY model: the declaring domain's recorded
          act; the instrument exercises that authority and
          creates none (AB-4, d2).
        - OWNERSHIP model: ownership never crosses; source
          knowledge ownership remains with the publishing
          domain (ADR-0135 D-2 Not-A-Knowledge-Owner).
        - VISIBILITY model: visibility is determined by the
          SOURCE's policy; a receiver receives only what the
          source admits (ADR-0133 D-6).
        - GOVERNANCE model: imported artefacts are re-governed
          locally ("an imported reference becomes a local
          governed artefact subject to local governance, local
          visibility and local re-evaluation", ADR-0133 D-6).
```

**Authority statement:** participants are exactly the authority holders; surfaces and venues hold none; each instrument's authority, ownership, visibility and governance model is as stated — no instrument implies an authority the declaring domain did not already hold (DP-12-5-1, DP-12-5-3, DP-12-5-4).

## 5. Collaboration Without Federation (CB-5 — answers CQ-7; RG-12-5-G partially)

```text
CB-5  COLLABORATION CAN OCCUR WITHOUT FEDERATION. Determined:

      (1) SINGLE-DOMAIN COLLABORATION — governed surfaces
          within ONE authority domain collaborate with no
          boundary crossing at all (collections, registries,
          discovery scopes, visibility policy). Under DT-6
          (single-authority-domain reduction), every
          cross-boundary pattern must first be explainable
          here; it is (DP-12-5-5).

      (2) NON-FEDERATED CROSS-BOUNDARY MODES — import, shared
          reference, subscription and mirror are recorded
          exchange modes that do not require the :12:6
          federation determination to be meaningful; their
          governance is already ratified (ADR-0133 visibility
          imports; ADR-0134 alignment; Knowledge Exchange
          Model modes and agreements).

      (3) THE FENCE — whether FEDERATION (as :12:6 will
          determine it) is required for any given
          collaboration pattern is a :12:6 question. This
          work unit determines only that the collaboration
          plane exists, is instrument-complete, and does not
          presuppose federation. No federation semantics are
          introduced (commission §12; REG-9 fence respected).

      Effect: :12:6 receives a collaboration estate in which
      federation is ONE instrument family (I-3's reserved
      Federation Agreement + ADR-0155 D-1 capability set)
      rather than the definition of cross-boundary
      interaction.
```

**Authority statement:** no authority is created by non-federated collaboration; every mode exercises the declaring domain's recorded authority; federation's authority implications remain :12:6's subject.

## 6. Collaboration Without Discovery (CB-6 — answers CQ-8)

```text
CB-6  COLLABORATION CAN OCCUR WITHOUT DISCOVERY. Determined:

      (1) DM-4 (ratified at :12:3): visibility does not
          require discovery. Collaboration instrumented
          purely by visibility grants, subscriptions and
          imports operates with no discovery expression
          exchanged.

      (2) Subscription provides awareness without discovery:
          "Subscription provides awareness. Subscription does
          not necessarily provide knowledge." (Knowledge
          Exchange Model §14)

      (3) DM-1 (fixed chain Governance → Visibility →
          Discovery → Addressing/Resolution) is unchanged:
          where discovery IS used in collaboration, it
          derives from visibility-governed scope (DM-2) and
          never widens it. Discovery's absence removes one
          convenience, not the relationship.
```

**Authority statement:** discovery participates in collaboration as an evaluated, governed capability creating no authority; its absence leaves the instrument set complete.

## 7. Relationship Map: Authority Domain, AKS, Collection, Registry Family (CB-7 — answers CQ-4)

| Relationship | Determination | Instrument |
|---|---|---|
| Authority Domain → AKS | The domain CONTAINS the space; the space is a composition (AKS-1), not a participant | ADR-0152 D-F; AKS-4 |
| Authority Domain → Collection | The domain governs the collection; the collection owns nothing, holds references (SL-6; REG-4) | Collection Model §2/§4 |
| Authority Domain → Registry | The registry is the domain's governed meaning-plane surface (REG-1); an exercise point, not an authority source (REG-10/AD-12-4-R3) | REG-1/REG-10 |
| Authority Domain → Registry Family | The family holds declared structure only; owns nothing (REG-7; ADR-0158 D-5) | ADR-0158 D-5/D-6 |
| Collection → AKS | A collection is one carrier of a space's bound and visibility scope (VD-3); neither subsumes the other | VD-3 |
| Registry Family → Collection | No ownership relationship either way; membership establishes structure only (ADR-0158 D-2) | ADR-0158 D-2 |
| AKS → Collaboration instruments | Spaces may be TARGETS of instruments (a policy may name a namespace scope); targeting is not elevation (E-4, d3) | d3 |

**Authority statement:** every arrow exercises or references the domain's authority; no surface, family, space or collection is an authority origin (REG-10; ADR-0158 D-1; AKS-2).

## 8. Inputs Consumed and Grade Notes

- **Governing determinations:** DT-1/DT-2/DT-6, N-1/N-2/N-5, TD-1..TD-7R, AKS-1..AKS-5, VD-1..VD-3, AD-12-3-R5/R12, REG-4/7/8/10/16, DM-1..DM-10, AM-1..AM-8, AA-1..AA-6.
- **Ratified ADRs:** ADR-0133 (D-1..D-12), ADR-0134 (D-1..D-12), ADR-0135 (D-1..D-12), ADR-0155 (D-1..D-10), ADR-0157 (D-1..D-11), ADR-0158 (D-1..D-12), ADR-0159 (D-1..D-14) — consumed at ratified grade.
- **Shared-understanding estate (consumed as models, not doctrine):** Knowledge Exchange Model (F:11 — exchange modes, governance-first doctrine, agreements, F:11.1 boundary independence), Governance Model (F:7 — F:7.1, F:7.3, delegation-as-permission F:7.5), Service Nomenclature and Stewardship Model (stewardship boundaries; Governance Framework owns Exchange Policies and Federation Policies), Collection Model (F:8 — §2/§4/§9/§11/§14), Discovery Model (F:9 — pipeline, F:9.6/F:9.7).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — every determination section carries the four-part TR-10 statement.

## 9. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the seven ratified ADRs cited, the governing :12:1..:12:4 determination estates, and the shared-understanding models cited above. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
# ECOS-F-12-5-d2 — Authority Boundary Analysis

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consumes:** DT-1/DT-2/DT-6, AM-4 (designation = reference to authority, never a grant), AA-1..AA-6, REG-7/REG-10/REG-11/REG-16, TR-10 (tension register, :12:0-d5 §TR-10) and the TR-10 residual routes (AD-12-3-R12; REG-12; AD-12-4-R9), AC-5 (open-assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9); ADR-0133 (D-2/D-3/D-6/D-8), ADR-0134 (D-1/D-4/D-5/D-9), ADR-0135 (D-2/D-3/D-8), ADR-0155 (D-1/D-2 P-1/P-2), ADR-0157 (D-2..D-7), ADR-0158 (D-5/D-6), ADR-0159 (D-5/D-7) — ratified; Governance Model (F:7.5 delegation), Service Nomenclature and Stewardship Model.
**Decision principles:** DP-12-5-1 (authority before mechanics), DP-12-5-3 (visibility is not authority), DP-12-5-4 (addressability is not authority), DP-12-5-10 (TR-10 first-class) are the governing disciplines of this deliverable.

---

## 1. What Remains Local (AB-1 — answers CQ-9)

```text
AB-1  AUTHORITY THAT REMAINS LOCAL — never crosses a
      collaboration boundary, in any instrument, in any form:

      L-1  DEFINITION AUTHORITY — definition of meaning,
           taxonomy classes and canonical structure
           (REG-14/REG-15/REG-16: canonical meaning becomes
           canonical through governed admission at the OWNING
           registry; taxonomy ownership follows authority).

      L-2  ADMISSION AUTHORITY — the owning domain's admission
           of artefacts, declarations and references
           (REG-2; governed admission lineage).

      L-3  CANONICAL ARBITRATION — the registry remains the
           arbiter of canonical meaning (C-8 disposition
           posture, :12:3; REG-15).

      L-4  OWNERSHIP — of knowledge, meaning, artefacts and
           surfaces: "ownership and stewardship of source
           knowledge remain with the publishing fabric"
           (ADR-0135 D-2); "families own nothing" and domains
           own and resolve (ADR-0158 D-5).

      L-5  TRUST EVALUATION — "each fabric evaluates"
           (ADR-0134 D-1 Not Transferable); "trust is a LOCAL
           evaluation posture" (ADR-0157 D-1); Layer A/Layer B
           evaluations are local acts.

      L-6  VISIBILITY GOVERNANCE — the source domain's
           visibility policy governs what crosses; a receiver
           receives only what the source admits (ADR-0133
           D-6/XB-1); imports are re-governed locally.

      L-7  ACCEPTANCE — acceptance of imported knowledge is a
           local governed act, never inherited from provenance
           (ADR-0134 D-1 Not Acceptance; ADR-0157 D-5).
```

Basis: the ratified never-transfer and local-evaluation doctrine, restated at the collaboration plane. This list is the collaboration-layer concretisation of "where authority does live": exclusively in the participating Authority Domains, via recorded acts.

**Authority statement (DP-12-5-10):** where authority does not live — in instruments, receivers, bridges, families, collections, spaces or registries. Where authority does live — the participating Authority Domains, through recorded acts (L-1..L-7 each names its holder's act). What is exercised — admission, definition, arbitration, evaluation, acceptance, by the domain that holds each. What is prohibited — any instrument transferring, inheriting or implying L-1..L-7 across a boundary.

## 2. What May Be Referenced Across a Boundary (AB-2 — answers CQ-10)

```text
AB-2  WHAT MAY CROSS OR BE REFERENCED — as recorded evidence,
      designation or declared state; NEVER as authority:

      R-1  AUTHORITY DESIGNATIONS (AM-4; ADR-0152 D-D;
           ADR-0155 P-1): "a locator designates authority;
           it never grants it." Designation is the SOLE
           authority-referencing construct of the address
           layer (AD-12-3-R10) and remains so here.

      R-2  PROVENANCE (ADR-0157 D-4..D-6): the six-element
           chain crosses as evidence; "provenance is evidence,
           never obedience; favourable provenance never writes
           a trust outcome." The carriage floor establishes
           EVALUABILITY, never acceptance.

      R-3  DECLARED STATE ON CONSULTATION (ADR-0155 D-1):
           foreign authoritative declared state may be
           consulted; consultation is not adoption — "federation
           changes which authority is consulted, never how much
           authority the consumer holds" (P-2).

      R-4  TRUST POSTURE RECORDS AS FACTS (ADR-0134 D-3/D-4):
           the EXISTENCE of another fabric's posture record is
           observable; its CONTENT binds only its holder.
           Verdicts cross, if at all, "as weighed evidence"
           (ADR-0135 D-8).

      R-5  DECLARED FAMILY STRUCTURE (ADR-0159 D-1/D-4):
           structure crosses as governed declared state;
           authoritative declarations, authority grants, trust
           verdicts and acceptance decisions may never
           replicate as authoritative state.

      R-6  VISIBILITY-ADMITTED ARTEFACTS (ADR-0133 D-6):
           imports carry provenance, never authority; the
           import becomes a local governed artefact.

      R-7  GOVERNANCE ALIGNMENT RECORDS (ADR-0134 D-6/D-7):
           structural relationships between governance models,
           levels 0–3; alignment records structure, never
           harmonises authority.
```

**Authority statement:** every R-item is an evidence, designation or declared-state surface; none grants, carries or implies authority; DP-12-5-3/DP-12-5-4 hold — the ability to see (R-6), reference (R-1) or discover (via DM-2-governed scope) a thing implies no authority over it.

## 3. What May Never Transfer (AB-3 — answers CQ-11)

```text
AB-3  THE NEVER-TRANSFER SET at the collaboration plane —
      the ratified triad plus its collaboration-layer
      extensions:

      N-1  AUTHORITY — never transfers (ADR-0155 D-1 triad;
           ADR-0134 D-5; ADR-0135 D-8).
      N-2  OWNERSHIP — never transfers (triad; ADR-0159 D-4/D-5).
      N-3  TRUST — never transfers (triad; ADR-0157 D-1/D-7).

      Extensions (collaboration-layer concretisation):
      N-4  CANONICAL MEANING — never redefined by crossing;
           "governance decisions — verdicts are provenance,
           never authority … canonical definitions are not
           redefined by crossing" (ADR-0135 D-8; ADR-0115).
      N-5  ACCEPTANCE — never crosses as a decision; only as
           weighed evidence (ADR-0134 D-1; ADR-0135 D-8).
      N-6  VISIBILITY DOCTRINE — the source's visibility
           policy never becomes the receiver's; imported
           artefacts are re-governed locally (ADR-0133 D-6).
      N-7  DELEGATION OF THE PROHIBITED SET — "MAY NEVER BE
           DELEGATED: authority …, authority evaluation
           (Layer A), use evaluation (Layer B), resolution
           authority (RG-1..RG-5 complete; RG-6 rejected),
           ownership" (ADR-0159 D-5). Cross-family delegation
           does not exist (ADR-0159 D-5); a fortiori,
           cross-ESTATE delegation of this set does not exist.

      Corollary (DP-12-5-1): where a proposed instrument could
      be read as transferring any N-item, it is re-read as a
      reference (AB-2) or rejected. No instrument in CB-4
      transfers any N-item.
```

**Authority statement:** the never-transfer set is the negative image of AB-1's local list; its statement is apophatic doctrine and creates no positive attribution — see AB-4.

## 4. TR-10 — Positive Authority Attribution at the Collaboration Layer (AB-4 — answers CQ-12; AC-12-5-5)

```text
AB-4  TR-10 COLLABORATION-LAYER DISPOSITION:

      The gap (as recorded, :12:0-d5): the estate's authority
      doctrine is strong apophatically (where authority does
      NOT live) and weak cataphatically (few positive records
      of where authority DOES live).

      Collaboration-layer determination:

      (1) THE INSTRUMENT-ATTRIBUTION DOCTRINE — every
          collaboration instrument (CB-4 I-1..I-8) is valid
          only as a RECORDED act of a NAMED declaring
          authority. Positive attribution at this plane is
          achieved structurally: the instrument set is
          enumerated, each instrument has exactly one
          declaring authority (a participating Authority
          Domain, DT-2), and an instrument without a
          recorded declaring authority is VOID — it is not
          collaboration, it is exposure (CB-2 (b)).

      (2) WHY THIS NARROWS TR-10 — prior layers narrowed the
          gap by determining where authority does NOT live
          (:12:3 addressing/discovery; :12:4 registry). The
          collaboration layer adds the first PLANE-WIDE
          POSITIVE inventory: for cross-boundary interaction,
          the answer to "who exercised authority?" is always
          "the declaring domain of the instrument". The gap
          narrows from "attribution unclear" to "attribution
          determined per-instrument; DECLARATION MECHANICS
          remain undetermined".

      (3) THE RESIDUAL — what remains open is not WHO holds
          authority (determined per-instrument) but the
          MECHANICS AND DOCTRINE OF DECLARATION: who within
          a domain may declare an instrument; how mandate
          declarations are recorded and verified; how
          declaration authority maps onto governance roles
          (Governance Model F:7.5: delegation is a permission,
          not an independent capability). This residual is
          the mandate-declaration question carried from
          REG-12 and is a GOV-owned mechanics concern, with
          a mesh-plane dimension routed to :12:7.

      (4) AC-5 ASSESSMENT — "Positive authority attribution
          can be expressed consistently without reintroducing
          C-3" (UNPROVEN → :12:5/:12:7). At the collaboration
          layer the assumption is SATISFIED AT THE DOCTRINE
          LEVEL: per-instrument attribution is consistent,
          requires no mesh authority construct, and
          reintroduces no C-3 subject (the Mesh Authority
          Principle, IA-09 §1.4, is not invoked). The
          assumption remains UNPROVEN AS A WHOLE until :12:7
          tests the mesh plane; this work unit records the
          collaboration-layer satisfaction only.
```

**Authority statement (DP-12-5-10, applied to the attribution doctrine itself):** where authority does not live — in the doctrine, the instrument inventory or the attribution record as such. Where authority does live — the declaring Authority Domain of each instrument. What is exercised — declaration, admission and evaluation of instruments by their domains. What is prohibited — instrument mechanics acquiring authority by existence (a recorded instrument without a declaring authority is void, not authority-bearing); declaration mechanics being settled here (GOV/:12:7 residual).

## 5. Delegation and Mandate Posture at the Boundary (AB-5)

```text
AB-5  DELEGATION ACROSS COLLABORATION BOUNDARIES:

      (1) Delegation is a GOVERNANCE capability, not a
          collaboration instrument: "Delegation is a permission
          rather than an independent governance capability"
          (Governance Model F:7.5). It appears in the
          instrument set only as the delegation-context element
          of provenance carriage (ADR-0157 D-4 element six),
          which must be ANSWERABLE, and whose favourable
          carriage never substitutes for evaluation.

      (2) The prohibited delegation set (AB-3 N-7) holds across
          every boundary kind — domain, family, estate.

      (3) NO NEW DELEGATION SURFACE is created by collaboration.
          Cross-estate interaction (d4) expresses authority
          through instruments, never through delegation of the
          prohibited set. Whether any future cross-estate
          delegation capability should exist is a GOV/F:13
          question, fenced.

      (4) MECHANICS RESIDUAL — mandate/declaration mechanics
          (who may declare; how mandates are recorded) route
          to GOV with :12:7 (AB-4 (3); REG-12 lineage;
          AD-12-4-R9).
```

**Authority statement:** delegation mechanics create no authority surface here; prohibited-set delegation is void everywhere; the mandate residual is explicitly fenced to GOV/:12:7.

## 6. Inputs Consumed and Grade Notes

- **Governing determinations:** DT-1/DT-2/DT-6; AM-4; AA-1..AA-6; REG-7/REG-10/REG-11/REG-16; TR-10 routes (AD-12-3-R12, REG-12, AD-12-4-R9); AC-5 (AUTHORITY-ECOS-F-12-1-REVIEW-01 §9).
- **Ratified ADRs:** ADR-0133, ADR-0134, ADR-0135, ADR-0155, ADR-0157, ADR-0158, ADR-0159 — consumed at ratified grade (D-numbers cited per section).
- **Shared-understanding estate:** Governance Model (F:7.5 delegation), Service Nomenclature and Stewardship Model (Governance Framework owns Exchange/Federation Policies — mechanics ownership), Knowledge Exchange Model (§2, §4, §11, §19).
- **Authority-axis test: SATISFIED** — every section carries the four-part statement; AB-1 is itself the collaboration-layer positive inventory.

## 7. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): this record's evidence base was reviewed at full-record grade for the seven ratified ADRs cited, the governing determination estates and the shared-understanding models cited above. Digest enumerations are lossy and never authoritative; no determination relies on digest content.
# ECOS-F-12-5-d3 — Addressable Knowledge Space Evaluation

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consumes:** AKS-1..AKS-5 (ECOS-F-12-3-d3), AD-12-2-R1..R6, AD-12-2-R10, AD-12-3-R5, AD-12-3-R13..R15, VD-1..VD-3 (ECOS-F-12-2-review-addendum-addressable-spaces.md §1, §4), TD-7R, DT-1/DT-2/DT-6, N-1/N-2/N-5, REG-4/REG-7/REG-8, DP-12-5-6/DP-12-5-7/DP-12-5-8; Collection Model (F:8), Discovery Model (F:9), Governance Model (F:7 §6), ADR-0133 (D-1/D-2/D-3), ADR-0152 (D-D/D-F/D-G), ADR-0125 (D-9 lineage as cited in VD-1) — ratified inputs.
**Commission §7 obligation:** this work unit shall explicitly determine whether Addressable Knowledge Space remains a composition or becomes a first-class construct; no assumption is permitted. This deliverable discharges that obligation.

---

## 1. The Composition, Restated at the Collaboration Layer (E-1)

```text
E-1  The Addressable Knowledge Space remains, at the
     collaboration layer, what AKS-1 determined it to be at
     the addressing layer: a COMPOSITION of ratified
     constructs —

       (a) authority designation (ADR-0152 D-D)
       (b) locator-layer scope context (ADR-0152 D-F)
       (c) namespace-path organisation (ADR-0151 D-3;
           ADR-0152 D-G)
       (d) discovery scope bounds (F:9.2; d2 DM-1/DM-6)
       (e) collection-derived visibility filters
           (DM-8; ADR-0125 D-9 lineage)

     The collaboration layer ADDS no missing element: VD-3's
     convergence carriers (Collection as bound + governance
     scope + visibility scope; Authority Domain as containing
     scope; Fabric Scope as locator context; Discovery Scope)
     are exactly AKS-1's composition, confirmed from the
     visibility/governance side.
```

**Authority statement:** the composition references authority by designation only (AKS-1); authority lives solely in the containing Authority Domain; no element creates authority.

## 2. The Explicit Elevation Test (E-2 — discharges commission §7 under DP-12-5-7)

DP-12-5-7 fixes the burden of proof on elevation and requires three questions to be answered. They are answered here explicitly, for the Addressable Knowledge Space and for each sibling candidate construct.

```text
E-2  ELEVATION TEST — "Should the composition be elevated to
     a first-class architectural construct?"

     Q1  WHY DOES THE EXISTING COMPOSITION FAIL?
         It does not fail. Every collaboration-boundary
         behaviour attributable to such a space is delivered
         by the composition:
           - bounded targeting of instruments  → designation +
             namespace scope (E-1 (a)(c); CB-4 instruments
             may name a scope as target)
           - governance scoping                → governance
             policy fields on the governing collection(s)
             (VD-1/VD-3; PSU-005 boundary)
           - visibility scoping                → collection-
             derived visibility, evaluated at access,
             requester-relative (ADR-0133 D-3; VD-1)
           - addressability                    → AKS-4 locator-
             layer scoping composition (:12:3)
           - discovery scoping                 → Discovery
             Scope (E-1 (d); DM-6)
         No collaboration behaviour was identified that the
         composition cannot express. (Evidenced by: the entire
         CB-4 instrument set operates on surfaces the
         composition already names.)

     Q2  WHAT NEW CAPABILITY APPEARS WITH ELEVATION?
         None identified. A first-class construct would add a
         NAMED handle (presentation convenience) — naming is
         presentation-class (N-5; W-1 lineage; AKS-3 derived-
         view disposition). Capability is not conferred by
         naming: under DP-12-5-1 and DP-12-5-8, a named object
         with governance controls around it is not thereby an
         authority, a governance surface or a topology node
         (authority-boundary sense). Record classes, admission
         pathways and authority surfaces would each require
         new determination with no behaviour gain.

     Q3  WHAT CONTRADICTION BECOMES IMPOSSIBLE TO RESOLVE
         WITHOUT ELEVATION?
         None. The owned subjects resolve at the instrument
         layer:
           - C-4 residual (cross-estate taxonomy assignment)
             resolves through recorded cross-estate governance
             instruments (XE-2, d4) — reference and
             designation, not a new construct.
           - VD-1..VD-3 concerns converge on EXISTING objects
             (VD-3) — no contradiction requires a new object.
           - TR-10 narrows through the instrument-attribution
             doctrine (AB-4) — attribution attaches to
             instruments and their declaring domains, not to
             spaces.

     RESULT: the composition posture SURVIVES the elevation
     test on all three questions. The burden of proof is on
     elevation and is not met.
```

**Authority statement:** elevation would create a first-class object whose authority implications could not be discharged (a space exercises no authority — DT-2; a first-class governed object would imply an authority surface REG-10 forbids for its plane); non-elevation preserves the authority-axis discipline.

## 3. Determination (E-3 — answers CQ-3, RG-12-5-B)

```text
E-3  The ADDRESSABLE KNOWLEDGE SPACE REMAINS A COMPOSITION.
     It is NOT elevated to a first-class architectural
     construct.

     Determination grounds: E-2 (all three DP-12-5-7
     questions answered against elevation); AKS-2 (N-2
     admission discipline — a construct whose extent is
     convention-dependent fails admission; unchanged);
     DT-6 (single-authority-domain reduction loses nothing);
     DP-12-5-6 (composition before creation).

     Consistency: E-3 CONFIRMS AKS-2 (:12:3) and AD-12-2-R2;
     it does not overturn them. The elevation question routed
     by AD-12-2-R10 and AD-12-3-R5 is ANSWERED NEGATIVE at
     the recommendation layer, closing the routing on review.
```

**Sibling candidates (same test, same outcome):**

| Candidate construct | Elevation test outcome | Instrument |
|---|---|---|
| Addressable Knowledge Space | **NOT ELEVATED** — remains composition | E-2/E-3 |
| Governed Knowledge Space (the AD-12-2-R5 deferred elevation) | **NOT ELEVATED** — VD-3 convergence already rests on Collection + Authority Domain + Fabric Scope + Discovery Scope; no behaviour requires a merged object; DP-12-5-8 keeps governance layers distinct | E-2 applied; VD-3 |
| Visibility Domain | **NOT ELEVATED** — visibility-only spaces exist through classification and admission groupings already ratified (VD-1: collection-derived visibility per ADR-0125/0126 consumed by ADR-0133); a visibility domain is a policy-application extent, not an object | VD-1/VD-2 |

**Authority statement:** no elevation occurs; therefore no new authority, ownership, visibility or governance surface is created; SC-12-5-6 is satisfied by the existing constructs' already-ratified models (CB-4).

## 4. Targets, Not Objects (E-4)

```text
E-4  COLLABORATION INSTRUMENTS MAY NAME COMPOSITIONS AS
     TARGETS without elevating them.

     A visibility policy may reference a collection; an
     exchange agreement may name a namespace scope; a
     discovery scope may bound a space. In every case the
     TARGET is the composition (E-1), and the INSTRUMENT is
     the operative construct carrying the declaring domain's
     authority (AB-4). Naming a target does not mint a
     construct:

       - it creates no record class;
       - it creates no admission pathway;
       - it creates no authority surface (DP-12-5-4 extends:
         targetability is addressability's collaboration-plane
         form and shall never create authority);
       - the DP-12-5-8 separation is preserved — the
         STRUCTURE (collection as reference structure), the
         VISIBLE SURFACE (visibility policy over it) and the
         AUDITED SURFACE (audit mechanics, GOV-owned, RB-1
         lineage) remain distinct layers over the same
         object; layering controls over a construct does not
         redefine the construct.

     This determination is what allows :12:6 and :12:7 to
     target scoped collaboration patterns without any new
     primitive.
```

**Authority statement:** instruments carry authority; targets do not; naming a target exercises the declaring domain's authority and creates none.

## 5. VD-1..VD-3 Confirmation (E-5 — AC for SD-12-2-R3)

```text
E-5  VD-1, VD-2 and VD-3 are CONFIRMED at the collaboration
     layer, unchanged:

     VD-1  Visibility, addressability and governance are
           separable concerns — confirmed; the collaboration
           layer depends on the separation (DP-12-5-3/4/8;
           CB-3 negations).
     VD-2  Bounded knowledge spaces can exist purely for
           visibility, purely for addressability, and purely
           for governance scope, each on ratified carriers,
           none a topology node — confirmed (E-1; CB-7).
     VD-3  The three concerns converge on EXISTING objects —
           confirmed; and the open question VD-3 carried
           (elevate or remain a composition?) is ANSWERED by
           E-3: REMAIN A COMPOSITION.

     Effect: SD-12-2-R3's consumption obligation is
     discharged; VD-1..VD-3 carry forward to :12:6/:12:7 as
     confirmed findings.
```

**Authority statement:** confirmation creates no authority; the separability discipline is itself an authority-axis safeguard.

## 6. Inputs Consumed and Grade Notes

- **Governing determinations:** AKS-1..AKS-5, AD-12-2-R1..R6/R10, AD-12-3-R5/R13..R15, VD-1..VD-3, TD-7R, DT-1/DT-2/DT-6, N-1/N-2/N-5, REG-4/7/8.
- **Ratified:** ADR-0133 (D-1/D-2/D-3), ADR-0152 (D-D/D-F/D-G), ADR-0151 (D-3), ADR-0125 (D-9 as cited by VD-1).
- **Models (candidate/consumed grade):** Collection Model (F:8 §2/§4/§9), Discovery Model (F:9.2), Governance Model (F:7 §6).
- **Authority-axis test: SATISFIED** — every section carries the statement.

## 7. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): full-record grade was applied to the cited determination records, the :12:2 addendum, and the ratified ADR sections cited. Digest enumerations are lossy and never authoritative; no determination relies on digest content.
# ECOS-F-12-5-d4 — Cross-Estate Ownership Analysis

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consumes:** C-4 residual (cross-estate taxonomy-class assignment; :12:4-d5 §2, AD-12-4-R4/R18), TR-11 (tension register, :12:0-d5 §TR-11 — Lattice↔Chorais publication/authority boundary unknown), TR-10 residual (REG-12; AD-12-3-R12; AD-12-4-R9), F12-RFC-REG-01 capability areas 5 and 7 (:12:4-d5 §6), DT-1/DT-2/DT-6, REG-1/REG-8/REG-14/REG-15/REG-16, AKS-1..AKS-5, VD-1..VD-3, DP-12-5-2 (ownership before representation), DP-12-5-9 (cross-estate questions require boundaries); ADR-0133 (D-6), ADR-0134 (D-6/D-7), ADR-0135 (D-2/D-8), ADR-0155 (D-1/P-2), ADR-0157 (D-5/D-6/D-7), ADR-0158 (D-5), ADR-0159 (D-1/D-4/D-5/D-7) — ratified; Knowledge Exchange Model (§11 cross-organisational exchange; Governance Alignment Levels), Governance Model (F:7-D1 Governance Framework as shared capability), Service Nomenclature and Stewardship Model; PSU-006 (taxonomy authority posture, candidate grade, as consumed by :12:4-d5).
**DP-12-5-9 discipline:** boundary, ownership, authority, visibility and delegation are identified BEFORE any interoperability statement (§1 precedes §2..§5).

---

## 1. The Cross-Estate Boundary (XE-1 — answers DP-12-5-9's first question; TR-11 architectural component)

```text
XE-1  THE LATTICE ↔ CHORAIS BOUNDARY IS AN AUTHORITY BOUNDARY
      (DT-1), AND THE TWO ESTATES ARE INDEPENDENTLY GOVERNED.

      Determination grounds:

      (1) NO SHARED AUTHORITY IS RECORDED. The chorais
          documentation estate already treats Lattice as a
          sibling corpus "whose location does not imply a
          shared deployment or implementation"
          (topology-evidence-report §Purpose, as recorded in
          TR-11). No recorded act establishes a common
          authority over both estates' published surfaces.
          Under the ratified doctrine, authority exists by
          declaration (C-7 disposition posture, :12:3); no
          declaration exists; therefore no shared authority
          exists.

      (2) DT-1 EXHAUSTIVENESS — topology (authority-boundary
          sense) is authority-boundary structure; between two
          independently governed systems, the boundary between
          them is exactly an authority boundary. There is no
          third boundary kind to invoke.

      (3) THE GOVERNANCE-MODEL ALIGNMENT — the Governance
          Framework is determined to be a shared ecosystem
          capability "consumed by both Chorais and Lattice …
          while preserving logical separation between the
          Knowledge Fabric and the wider Chorais runtime"
          (Governance Model F:7-D1, Tentatively Accepted).
          A shared CAPABILITY consumed by two estates
          presupposes two governance authorities consuming it —
          separation with common tooling, not merged authority.

      The five DP-12-5-9 elements, answered:
        BOUNDARY     — an authority boundary between two
                       independently governed estates (this
                       determination).
        OWNERSHIP    — each estate owns its own artefacts and
                       surfaces; ownership never crosses
                       (XE-3).
        AUTHORITY    — resides in each estate's own governance
                       authority; exercised across the boundary
                       only through recorded instruments (AB-2,
                       d2).
        VISIBILITY   — governed by the PUBLISHING estate's
                       policy per instrument; a receiving estate
                       receives only what the source admits
                       (ADR-0133 D-6/XB-1).
        DELEGATION   — the prohibited set (AB-3 N-7) never
                       delegates across estates; no cross-estate
                       delegation surface is created (AB-5).

      Consequence for TR-11: the "publication/authority
      boundary unknown" subject is DETERMINED at the
      architectural plane (XE-5). What remains of TR-11 is a
      documentation-workflow concern, not an architectural one.
```

**Authority statement (DP-12-5-10):** where authority does not live — in the boundary itself, in either estate's claims over the other, or in the shared-capability tooling. Where authority does live — each estate's own governance authority, through its own recorded acts. What is exercised — each estate's authority over what it publishes, admits, references and accepts across the boundary. What is prohibited — either estate exercising the other's authority; the boundary merging, sharing or transferring authority; undocumented crossing treated as collaboration (it is exposure; the deny-by-default posture holds: "Cross-organisational exchange should be denied unless explicitly permitted" — Knowledge Exchange Model §11).

## 2. Cross-Estate Taxonomy-Class Assignment (XE-2 — determines the C-4 residual; AC-12-5-2, AC-12-5-4)

```text
XE-2  CROSS-ESTATE TAXONOMY-CLASS ASSIGNMENT operates by
      RECORDED CROSS-ESTATE GOVERNANCE INSTRUMENT, and never
      by ownership transfer.

      The residual question (:12:4-d5 §2): "who owns taxonomy
      classes across the Lattice ↔ Chorais boundary" — PSU-006's
      authority is self-declared inside its single-instance
      boundary and does not speak with full force at a fenced
      cross-estate edge.

      Determination:

      (1) OWNERSHIP DOES NOT MOVE. A taxonomy class is owned
          by the estate that admitted it, always — canonical
          meaning becomes canonical through governed admission
          at the OWNING registry (REG-15), and taxonomy
          ownership follows authority (REG-16). XE-1 fixes
          which authority that is per estate. No instrument
          transfers class ownership; the never-transfer set
          (AB-3) applies to classes as to everything else.

      (2) ASSIGNMENT IS AN INSTRUMENT, NOT AN OWNERSHIP ACT.
          Where one estate assigns another estate's class to
          its own artefacts, the act is a recorded cross-estate
          governance instrument that:
            a. NAMES THE DECLARING AUTHORITY of the assigning
               estate (AB-4 instrument-attribution doctrine);
            b. REFERENCES the foreign class by designation —
               the referencing estate holds a REFERENCE with
               local verification state, never a local
               canonical claim (the weak-reference doctrine
               already ratified for references, C-8 posture:
               the owning registry remains the arbiter of
               canonical meaning);
            c. PRESERVES THE SOURCE'S CANONICAL STANDING — the
               owning estate's definition, revision and
               retirement of the class remain authoritative
               and are not harmonised away (ADR-0135 D-8:
               canonical definitions are not redefined by
               crossing; ADR-0134 D-6: alignment records
               structure, it does not harmonise authority).

      (3) FAIL-CLOSED ON CONFLICT. Where a foreign class is
          unavailable, unverifiable, or conflicts with a local
          class, the referencing estate treats the foreign
          assignment as UNVERIFIED REFERENCE — fail-closed,
          mirroring the ratified visibility failure semantics
          (ADR-0133 D-9) and trust evaluation-at-use failure
          posture (ADR-0134 D-4; ADR-0157 D-5). Conflict never
          resolves by silent adoption on either side.

      (4) NO HARMONISATION DOCTRINE IS CREATED. Governance
          Alignment (ADR-0134 D-6, levels 0–3) and the
          consumed-by-reference pattern (ADR-0157 D-6 — a
          taxonomy consumed by reference is NOT adopted) are
          the ratified instruments for cross-estate semantic
          structure. This determination applies them; it does
          not unify vocabularies (TR-6 discipline, d5 §5).

      EFFECT ON C-4: the residual is DETERMINED. The question
      "who owns classes across the boundary" has the
      determinate answer: THE OWNING ESTATE, ALWAYS; cross-
      estate expressions are references under recorded
      instruments, never ownership. No new construct is
      required (DP-12-5-6/DP-12-5-7 satisfied — see d3 E-2).
```

**Authority statement:** where authority does not live — in the foreign class reference, the assignment instrument, or either estate's convenience. Where authority does live — the owning estate (class definition, revision, retirement) and the assigning estate (the assignment act over its own artefacts), each via recorded acts. What is exercised — class admission and canonical arbitration by the owner; reference-declaration by the assigner. What is prohibited — ownership transfer; silent adoption; harmonisation by implication; conflict resolution by either side's unilateral local claim.

## 3. Ownership Across Collaboration Boundaries (XE-3 — answers CQ-6 under DP-12-5-2)

```text
XE-3  THE CROSS-BOUNDARY OWNERSHIP MODEL:

      (1) OWNERSHIP BEFORE REPRESENTATION (DP-12-5-2): for
          every cross-boundary construct — collections,
          addressable knowledge spaces, registry families,
          exchange channels, taxonomy assignments — the
          questions are answered in order: WHO OWNS? the
          estate/domain that admitted the thing. WHO GOVERNS?
          the same authority, through recorded acts. WHO
          DECIDES? the owning authority; every other party
          decides only over its OWN artefacts and references.

      (2) DOMAIN-OWNED DEFAULT, EXTENDED CROSS-ESTATE: REG-8's
          ownership model (domain-owned by default; deviations
          only by explicit governance declaration; split
          ownership prohibited) extends across collaboration
          boundaries: a cross-estate deviation from domain-
          owned default would require an explicit governance
          declaration by BOTH estates' authorities — and even
          then it would be a DECLARED ARRANGEMENT, not an
          ownership transfer (AB-3 N-2). Split ownership
          remains prohibited.

      (3) REPRESENTATION DOES NOT CREATE OWNERSHIP: mirrors,
          projections, imported copies, subscriptions and
          held references are REPRESENTATIONS in the receiving
          estate (ADR-0159 D-4 projections; ADR-0133 D-6
          imports; Knowledge Exchange Model Mirror mode).
          "Membership references are authoritative. Knowledge
          Artefacts remain authoritative within the Knowledge
          Fabric itself" (Collection Model, Addendum A) —
          a fortiori across estates: a receiving estate's
          representation never becomes the authoritative
          original.

      (4) STEWARDSHIP MAY BE EXERCISED LOCALLY over local
          representations (stewardship of an exchange estate,
          ADR-0135 D-3: "ownership of a bridge is stewardship
          of an exchange estate, never authority over a
          participant") — stewardship never ripens into
          ownership of, or authority over, the source.
```

**Authority statement:** ownership lives where admission happened; representation, stewardship and mirroring create none; split ownership is prohibited everywhere.

## 4. Cross-Estate Registry Relationships and Lattice↔Chorais Interoperability (XE-4 — determines F12-RFC-REG-01 areas 5 and 7 at the boundary layer; AC-12-5-1/AC-12-5-2 support)

```text
XE-4  CROSS-ESTATE REGISTRY RELATIONSHIPS (area 5):

      Registries remain the governed meaning-plane surfaces of
      their OWN Authority Domains (REG-1) in each estate. A
      registry relationship across estates is a collaboration
      relationship, instrumented exactly as CB-4 provides:

        - by AUTHORITY DESIGNATION (R-1) — a registry may
          designate a foreign authority; designation never
          grants (AM-4);
        - by PROVENANCE CARRIAGE (R-2) — registry-plane
          provenance crosses under ADR-0157 D-5 carriage
          rules; Layer A gates foreign authority claims;
        - by DECLARED STRUCTURE CONSUMPTION (R-5) — family
          structure and declared state cross as read-only
          declared state (ADR-0159 D-1/D-4);
        - by ALIGNMENT RECORDS (R-7) — governance alignment
          between the estates' models may be recorded
          (ADR-0134 D-6/D-7);
        - by EXCHANGE AGREEMENTS (I-3) — where artefacts move,
          import/subscription/mirror agreements apply;
          federation agreement semantics remain :12:6.

      NO cross-estate registry SUPER-REGISTRY, hierarchy or
      authority sub-lattice exists or is created (ADR-0159
      D-2's rejection of authority sub-lattices applies
      across estates a fortiori; DT-2: nodes are authority
      domains — there is no node above an estate's domains).

      LATTICE ↔ CHORAIS REGISTRY INTEROPERABILITY (area 7):

      At the BOUNDARY layer, interoperability is DETERMINED:
      the two estates' registries interoperate through the
      same instrument set, under XE-1's boundary discipline,
      with XE-2 governing any taxonomy-class exchange. No
      merged registry plane, no cross-estate canonical
      arbitration and no unified vocabulary is created.
      Interoperability REALISATION (mechanisms, transports,
      protocol work) is realisation, not architecture, and
      routes to F:13 (the :12:4-d5 routing for area 7 is
      confirmed; the boundary-layer question it deferred is
      now answered here).
```

**Authority statement:** each estate's registry exercises only its own domain's authority; cross-estate relationships are references and declared-state consumptions; no interoperability mechanism creates authority (mechanics/authority split, ADR-0133 D-8 lineage).

## 5. TR-11 Disposition and the Publication Posture (XE-5)

```text
XE-5  TR-11 (Lattice ↔ Chorais publication/authority boundary
      unknown) — COLLABORATION-LAYER DETERMINATION:

      (1) ARCHITECTURAL COMPONENT — DETERMINED by XE-1: the
          estates are independently governed; the boundary
          between their published surfaces is an authority
          boundary; publication across it is an exchange act
          subject to the instrument doctrine (a published
          document is an artefact crossing under an
          instrument — visibility admission, exchange
          agreement — with a recorded declaring authority,
          AB-4). "Location does not imply shared deployment"
          is thereby given its architectural grounding: no
          recorded instrument, no collaboration relationship —
          mere co-location of corpora is exposure, and the
          deny-by-default posture governs.

      (2) DOCUMENTATION-TRACK RESIDUAL — the publication-
          readiness staging (draft-grade publication review
          estates, missing policy inputs G01/P0 recorded in
          TR-11) is a DOCUMENTATION WORKFLOW concern. It is
          not an F:12 architectural subject and does not gate
          any determination here. Residual route: the chorais
          documentation-discovery track (outside F:12), with
          GOV holding the policy-input concern (G01/P0 are
          policy inputs — Governance Framework stewardship,
          per the Service Nomenclature and Stewardship Model).

      (3) F12-RFC-REG-01 ADJACENCY — XE-4 disposes the
          boundary-layer content of area 7; TR-11's route
          ("directly relevant to :12:5 and to the F12-RFC-REG-01
          Lattice↔Chorais interoperability concern") is
          thereby discharged at both destinations.
```

**Authority statement:** the boundary determination assigns no authority to either estate over the other; the documentation residual creates no architectural authority; publication mechanics remain GOV/documentation-track concerns.

## 6. Inputs Consumed and Grade Notes

- **Governing determinations:** C-4 residual (:12:4-d5 §2; AD-12-4-R4/R18), TR-11 (:12:0-d5), TR-10 routes, F12-RFC-REG-01 areas 5/7 (:12:4-d5 §6), DT-1/DT-2/DT-6, REG-1/8/14/15/16, AKS-1..AKS-5, VD-1..VD-3, TD-7R, AM-4, DM-1/DM-2/DM-10, AA-1..AA-6.
- **Ratified ADRs:** ADR-0133 (D-6/D-9), ADR-0134 (D-4/D-6/D-7), ADR-0135 (D-2/D-3/D-8), ADR-0155 (D-1/P-2), ADR-0157 (D-5/D-6/D-7), ADR-0158 (D-5), ADR-0159 (D-1/D-2/D-4/D-5/D-7).
- **Models:** Knowledge Exchange Model (§2, §4, §11, §15, Governance Alignment Levels), Governance Model (F:7-D1, F:7.5), Service Nomenclature and Stewardship Model (stewardship map; Governance Framework owns Exchange/Federation Policies), Collection Model (Addendum A membership principle), Discovery Model (DM-10 lineage).
- **Candidate grade (consumed, not doctrine):** PSU-006 (as consumed by :12:4-d5); topology-evidence-report §Purpose (as recorded in TR-11).
- **Authority-axis test: SATISFIED** — every section carries the four-part statement.

## 7. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): full-record grade was applied to the cited ratified ADRs, the :12:4-d5 residual record, the tension register entries consumed, and the shared-understanding models cited. Digest enumerations are lossy and never authoritative; no determination relies on digest content.
# ECOS-F-12-5-d5 — Contradiction and Tension Disposition

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consumes:** C-4 residual (contradiction register, :12:0-d1 §C-4 as reclassified by :12:4-d5 §2 and AD-12-4-R4/R18), TR-10 (tension register, :12:0-d5 §TR-10; residual routes AD-12-3-R12, REG-12, AD-12-4-R9), TR-2 and TR-6 (tension register, :12:0-d5 §TR-2/§TR-6; commission §6 ownership), TR-11 (tension register, :12:0-d5 §TR-11 — consumed as a routed :12:5 subject), AC-5 (open-assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9), F12-RFC-REG-01 (deferred concern DC-1; :12:4-d5 §6 accounting); determination estates d1 §CB-*, d2 §AB-*, d3 §E-*, d4 §XE-*.
**Closure discipline (AD-12-0-R2):** dispositions recorded here are RECOMMENDATIONS. Contradiction and tension register entries remain active until an Authority act closes, reclassifies, defers or accepts them. Nothing is silently removed.

---

## 1. Disposition Method

Each owned contradiction/tension receives a formal disposition from the commission's closed set — RESOLVED, RESOLVED-BY-*, RECLASSIFIED, DEFERRED, ACCEPTED-AS-TENSION — with the resolution instrument named and the residual (if any) routed. The :12:0 classification set (T-1..T-8) is used to state what kind of non-contradiction an entry proves to be, where applicable.

Non-mandatory subjects dispositioned here because they sit within this unit's ownership perimeter: TR-11 (routed :12:5 by the register), AC-5 (routed :12:5/:12:7), and the F12-RFC-REG-01 residual accounting.

## 2. C-4 Residual — Cross-Estate Taxonomy Assignment (AC-12-5-4)

```text
DISPOSITION (recommended):  RESOLVED
Instrument:                 XE-2 (d4) — recorded cross-estate
                            governance-instrument doctrine; class
                            ownership never crosses; references
                            under instruments; fail-closed on
                            conflict.
Classification:             The T-1 residual is resolved by
                            DETERMINATE ANSWER, not by
                            dissolution: the question "who owns
                            taxonomy classes across the Lattice ↔
                            Chorais boundary" has the answer "the
                            owning estate, always; cross-estate
                            expressions are references".
Residual:                   NONE at the architectural plane.
                            Assignment-mechanics realisation is
                            realisation work → F:13. Inter-estate
                            trust vocabulary mapping (if class
                            exchange is trust-sensitive) follows
                            the C-10 joint mapping → :12:6+:12:7.
```

**Basis.** The residual was a genuine T-1 authority question precisely because no determination fixed whose authority operates at the fenced cross-estate edge. XE-1 determines the edge (two independently governed estates; the boundary is an authority boundary), XE-2 determines the instrument (assignment by recorded instrument; ownership never crosses; fail-closed conflict). Under AD-12-C-4 the question required simultaneous authority determination — supplied by XE-2's authority statement. The registry-plane component was already discharged by REG-8/REG-16 (:12:4).

**Authority statement:** where authority does not live — in assignment instruments, references or receiving-estate convenience. Where authority does live — the owning estate (class canonicality) and the assigning estate (its own assignment act). What is exercised — canonical arbitration by the owner; reference declaration by the assigner. What is prohibited — ownership transfer, silent adoption, harmonisation by implication.

## 3. TR-10 — Positive Authority Attribution Gap (AC-12-5-5)

```text
DISPOSITION:                REMAINS OPEN — MATERIALLY NARROWED
                            AT THE COLLABORATION LAYER.
Instrument:                 AB-4 (d2) — the instrument-attribution
                            doctrine: every collaboration
                            instrument names its declaring
                            Authority Domain; an instrument
                            without a recorded declaring
                            authority is VOID. First plane-wide
                            POSITIVE attribution inventory of the
                            estate (CB-4 I-1..I-8 × declaring
                            domains).
Classification:             The gap's collaboration-layer
                            component is answered; the residual
                            is a DECLARATION-MECHANICS question,
                            not an architectural-attribution
                            question.
Residual routing:           Mandate/declaration mechanics → GOV
                            (mechanics ownership; REG-12 lineage;
                            Governance Model F:7.5) with the
                            mesh-plane dimension → :12:7
                            (REG-5 fence context; AD-12-3-R12
                            and AD-12-4-R9 routes unchanged).
```

**Basis.** :12:3 narrowed TR-10 at the addressing/discovery layer; :12:4 at the registry layer. :12:5 adds the positive inventory: for cross-boundary interaction, "who exercised authority?" is always "the declaring domain of the instrument". What remains open is not who holds authority but how declarations are mandated and recorded — mechanics, not architecture. TR-10 remains a Priority Review Item; every downstream determination continues to carry the four-part axis statement (DP-12-5-10).

**Authority statement:** the doctrine creates no authority; it constrains where authority may be exercised and requires each exercise to be attributed.

## 4. TR-2 — Register/Commission Naming Collision, Recorded (commission §6 obligation)

```text
OBSERVATION (recorded, not resolved here):
  The commission (AUTHORITY-ECOS-F-12-5-COMMISSION-01 §6)
  names the owned subject "TR-2 — Authority Boundary
  Ambiguity". The governing tension register (ECOS-F-12-0-d5,
  accepted by AD-12-0-R6) records TR-2 as "Intra-fabric mesh
  without federation", routed to :12:7 — a mesh subject this
  work unit does not own (commission §12 prohibits mesh
  determination; DP-12-5-5).

  The subject-matter the commission describes — authority
  boundary ambiguity — corresponds to register TR-11
  ("Lattice ↔ Chorais publication/authority boundary unknown"),
  which IS routed to :12:5 and is dispositioned at §6 below.

DISPOSITION (recommended):
  - Register TR-2 (intra-fabric mesh): UNTOUCHED. Remains
    OPEN, routed :12:7. No disposition is made here; making
    one would violate the commission's own restrictions.
  - The commission-named "Authority Boundary Ambiguity"
    subject: DISPOSITIONED via register TR-11 (§6) — the
    boundary is determined (XE-1/XE-5).
  - The Authority is INVITED to confirm the intended mapping
    at review (register TR-2 remains the operative entry for
    mesh; TR-11 carried the boundary-ambiguity subject). No
    register renumbering is proposed; the collision is a
    labelling defect in the commission text, not in the
    register.
```

**Authority statement:** no disposition here creates or moves authority; the collision record preserves the register's integrity under AD-12-0-R2 (nothing silently removed or renumbered).

## 5. TR-6 — Trust Vocabulary Alignment (commission §6 obligation)

```text
DISPOSITION (recommended):  RECLASSIFIED — from open tension to
                            a BINDING LAYER-SEPARATION DISCIPLINE
                            (constraint posture, mirroring the
                            TR-3 adoption pattern of :12:4).
Instrument:                 AB-2/AB-3 (d2) + CB-4 (d1): the two
                            trust vocabularies govern DIFFERENT
                            OBJECTS at DIFFERENT PLANES and the
                            collaboration layer REQUIRES their
                            separation:
                              - fabric-plane trust (ADR-0134):
                                trust posture records, alignment
                                records, agreements — objects are
                                FABRICS.
                              - registry-plane trust (ADR-0157):
                                Layer A authority trust, Layer B
                                use trust, provenance carriage —
                                objects are AUTHORITY CLAIMS and
                                CAPABILITY USE.
                            Binding discipline adopted: every
                            collaboration instrument cites its
                            own plane's vocabulary; NO cross-plane
                            borrowing (a fabric trust posture is
                            never an input to Layer A; registry
                            trust never substitutes for a fabric
                            posture record; ADR-0157 D-6's
                            consumed-by-reference-not-adopted
                            rule is the precedent).
What survives as tension:   The UNIFIED MAPPING of the two
                            vocabularies cannot exist before the
                            planes whose trust postures they
                            govern are determined. That mapping
                            remains the C-10 joint obligation →
                            :12:6 + :12:7 (register route
                            unchanged; TR-6 register entry
                            remains ACTIVE through C-10).
```

**Basis.** TR-6's subject ("the only mature trust records are two ADR vocabularies over different objects, with no unified doctrine available or wanted") is half resolved by this work unit's actual need: collaboration-boundary determination did NOT require a unified trust doctrine — it required the separation discipline above. The remaining tension is genuine but belongs to :12:6/:12:7, whose trust postures the vocabularies serve.

**Authority statement:** trust vocabulary separation creates no authority; it constrains which records may be inputs to which evaluations; the joint mapping remains fenced.

## 6. TR-11 — Lattice↔Chorais Publication/Authority Boundary (routed :12:5 by the register)

```text
DISPOSITION (recommended):  RESOLVED-BY-BOUNDARY-DETERMINATION
                            (architectural component);
                            residual DEFERRED to the
                            documentation track.
Instrument:                 XE-1/XE-5 (d4): the estates are
                            independently governed; the boundary
                            between their published surfaces is
                            an authority boundary (DT-1);
                            publication across it is an
                            instrument-mediated exchange act.
Classification:             The tension was T-8-shaped
                            (insufficient recorded doctrine);
                            the determination supplies the
                            doctrine.
Residual routing:           Publication-readiness staging and
                            policy inputs (G01/P0) → chorais
                            documentation-discovery track
                            (outside F:12) with policy-input
                            ownership → GOV (Governance
                            Framework stewardship).
```

**Basis.** The register's subject was the absence of any recorded authority boundary between the two estates' published surfaces. XE-1 records that determination; XE-4 disposes the interoperability adjacency (F12-RFC-REG-01 area 7 boundary layer).

**Authority statement:** the determination assigns no authority over either estate to the other; it establishes that none is shared.

## 7. AC-5 — Positive Authority Attribution Without Reintroducing C-3 (open-assumption register)

```text
DISPOSITION:                COLLABORATION-LAYER SATISFACTION
                            RECORDED; ASSUMPTION REMAINS OPEN AS
                            A WHOLE → :12:7.
Instrument:                 AB-4 (4) (d2): per-instrument
                            attribution is consistent, requires
                            no mesh authority construct, and
                            invokes no C-3 subject (the Mesh
                            Authority Principle, IA-09 §1.4, is
                            not relied upon anywhere in d1..d4).
Status:                     SATISFIED AT THE COLLABORATION
                            LAYER; UNPROVEN AS A WHOLE until
                            :12:7 tests the mesh plane.
                            Downstream units (:12:6) may rely on
                            the collaboration-layer satisfaction
                            ONLY as accepted upon review
                            (SD-12-1-R3 discipline).
```

## 8. F12-RFC-REG-01 — Residual Accounting Update (RG-12-5-F adjacency)

```text
DISPOSITION (recommended):  REMAINS PARTIALLY DISCHARGED —
                            residual narrowed. NOT closed here;
                            the :12:4 recommendation (final
                            closure at :12:8) is CONFIRMED and
                            restated.
```

Updated capability-area accounting after :12:5 (changes from :12:4-d5 §6 marked):

| # | Capability area | Posture after :12:5 |
|---|---|---|
| 1 | Registry Federation | **Determination estate prepared** — unchanged; :12:6 now also receives the instrument-complete collaboration estate (CB-4/CB-5). |
| 2 | Registry Families | **Determined** — unchanged. |
| 3 | Taxonomy Architecture | **Determined intra-Lattice + cross-estate assignment now DETERMINED** (XE-2) — the :12:4 route of the cross-estate component to :12:5 is discharged. Scheme enumeration remains deferred to F:13. |
| 4 | Cross-Registry Discovery | **Framed, undetermined** — unchanged; :12:6. |
| 5 | Cross-Estate Registry Relationships | **DETERMINED AT THE BOUNDARY LAYER** (XE-4) — relationship posture, instruments and prohibitions determined; federation-layer aspects remain :12:6. |
| 6 | Registry Authority Delegation | **Narrowed further** — the instrument-attribution doctrine (AB-4) determines per-instrument attribution; mandate/declaration mechanics residual → GOV/:12:7 (unchanged route). |
| 7 | Lattice ↔ Chorais Registry Interoperability | **DETERMINED AT THE BOUNDARY LAYER** (XE-4) — boundary, instrument set and prohibitions determined; interoperability REALISATION → F:13 (route confirmed). |

## 9. Contradiction and Tension Register — Projected State After :12:5 (review-ready)

- **Closure-recommended this unit:** C-4 (RESOLVED — the register entry's final active component is determined; closure is an Authority act).
- **Reclassified-recommended:** TR-6 (layer-separation discipline adopted; entry remains active through C-10 → :12:6+:12:7); TR-11 (resolved architecturally; documentation residual deferred).
- **Narrowed, remains OPEN:** TR-10 (Priority Review Item; residual → GOV/:12:7).
- **Untouched (not owned):** TR-2 (→:12:7), TR-3 (standing constraint), TR-1 (→:12:7), TR-7 (Annex D quarantine), TR-8 (dormant), TR-9 (outside F:12), TR-12 (→:12:8), TR-13 (carried obligation — satisfied per-deliverable).
- **Contradiction register after :12:5 (review-ready):** closed C-1, C-2, C-6, C-7, C-8, C-9, C-11; closure-recommended C-4; open C-3 (→:12:7), C-10 (→:12:6+:12:7), C-12 (→:12:8), C-13 (→Annex D/:12:1 posture).

## 10. Inputs Consumed and Grade Notes

- **Register entries consumed at full-record grade:** C-4 residual (via :12:4-d5 §2 and the review act), TR-2, TR-6, TR-10, TR-11 (:12:0-d5); AC-5 (AUTHORITY-ECOS-F-12-1-REVIEW-01 §9); F12-RFC-REG-01 accounting (:12:4-d5 §6).
- **Authority-axis test: SATISFIED** — every dispositioned section carries the four-part statement.

## 11. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): register entries were reviewed at full-record grade from the governing registers; no determination relies on digest content. Digest enumerations are lossy and never authoritative.
# ECOS-F-12-5-d6 — Determination Package

**Work Unit:** ECOS-F:12:5 — Collaboration Boundary Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01 accepts — charter §5.3).
**Consolidates:** d1 (CB-*), d2 (AB-*), d3 (E-*), d4 (XE-*), d5 (dispositions).

---

## 1. Consolidated Determination Register

| ID | Determination | Source | Class |
|---|---|---|---|
| CB-1 | A Collaboration Boundary IS the authority boundary (DT-1) viewed from the relationship plane — a descriptive plane over authority boundaries, not a new boundary or construct | d1 §1 | Determination |
| CB-2 | Collaboration = governed crossing between independently governed Authority Domains via recorded instruments; three necessary elements (parties, instrument, governed evaluation); revocable | d1 §2 | Determination |
| CB-3 | Collaboration is not federation, not a topology construct (authority-boundary sense), not trust, not visibility, not a mechanism, not a new primitive | d1 §3 | Determination |
| CB-4 | Participants (Authority Domains primary; surfaces participate as targets/sources, never parties; bridges are venues) and the eight-instrument set I-1..I-8, each carrying an explicit authority/ownership/visibility/governance model | d1 §4 | Determination |
| CB-5 | Collaboration CAN occur without federation — single-domain collaboration plus non-federated cross-boundary modes; federation semantics fenced to :12:6 | d1 §5 | Determination |
| CB-6 | Collaboration CAN occur without discovery (DM-4; subscription-awareness) | d1 §6 | Determination |
| CB-7 | Relationship map: Authority Domain / AKS / Collection / Registry Family — every relationship exercises or references the domain's authority | d1 §7 | Determination |
| AB-1 | The local-authority inventory L-1..L-7 (definition, admission, canonical arbitration, ownership, trust evaluation, visibility governance, acceptance) — never crosses | d2 §1 | Determination |
| AB-2 | The reference inventory R-1..R-7 (designations, provenance, declared state, posture-record existence, family structure, visibility-admitted imports, alignment records) — evidence and designation, never authority | d2 §2 | Determination |
| AB-3 | The never-transfer set: the ratified triad (authority, ownership, trust) plus N-4..N-7 (canonical meaning, acceptance, visibility doctrine, prohibited-set delegation) | d2 §3 | Determination |
| AB-4 | TR-10 collaboration-layer disposition: instrument-attribution doctrine — every instrument names its declaring Authority Domain; an unattributed instrument is VOID; plane-wide positive attribution achieved; declaration-mechanics residual → GOV/:12:7 | d2 §4 | Determination |
| AB-5 | Delegation posture: delegation is a governance permission, not a collaboration instrument; prohibited-set delegation void across every boundary kind; no new delegation surface | d2 §5 | Determination |
| E-1..E-2 | The elevation test (DP-12-5-7) run explicitly: composition does not fail; no new capability appears; no contradiction requires elevation | d3 §1–2 | Evaluation |
| E-3 | Addressable Knowledge Space REMAINS A COMPOSITION — not elevated to first-class; confirms AKS-2/AD-12-2-R2; answers the AD-12-2-R10/AD-12-3-R5 routed elevation question NEGATIVE | d3 §3 | Determination |
| E-3 (sibling) | Governed Knowledge Space and Visibility Domain: same test, NOT ELEVATED | d3 §3 | Determination |
| E-4 | Instruments may name compositions as TARGETS without elevating them; targetability never creates authority; DP-12-5-8 layer separation preserved (structure vs visible surface vs audited surface) | d3 §4 | Determination |
| E-5 | VD-1..VD-3 confirmed at the collaboration layer; VD-3's open elevation question ANSWERED (remain a composition) | d3 §5 | Confirmation |
| XE-1 | The Lattice ↔ Chorais boundary IS an authority boundary (DT-1); the estates are independently governed; the five DP-12-5-9 elements answered (boundary/ownership/authority/visibility/delegation) | d4 §1 | Determination |
| XE-2 | Cross-estate taxonomy-class assignment operates by recorded cross-estate governance instrument; ownership never crosses; the owning estate's canonical standing is preserved; fail-closed on conflict; no harmonisation doctrine | d4 §2 | Determination |
| XE-3 | Cross-boundary ownership model: ownership-before-representation (DP-12-5-2); domain-owned default extended cross-estate; split ownership prohibited; representations never become authoritative originals; stewardship never ripens into ownership | d4 §3 | Determination |
| XE-4 | Cross-estate registry relationships and Lattice ↔ Chorais registry interoperability DETERMINED at the boundary layer (F12-RFC-REG-01 areas 5/7): instrument-set-mediated; no super-registry, hierarchy or authority sub-lattice; realisation → F:13 | d4 §4 | Determination |
| XE-5 | TR-11 architectural component DETERMINED; documentation-workflow residual deferred (documentation track + GOV policy inputs) | d4 §5 | Determination |

## 2. Acceptance Criteria Compliance (AC-12-5-1 .. AC-12-5-10)

| AC | Requirement | Status | Where |
|---|---|---|---|
| AC-12-5-1 | Collaboration Boundary determined | SATISFIED | CB-1..CB-3 (d1) |
| AC-12-5-2 | Cross-Estate Taxonomy Assignment determined | SATISFIED | XE-2 (d4) |
| AC-12-5-3 | Addressable Knowledge Space dispositioned | SATISFIED | E-1..E-4 (d3) — remains composition, not elevated |
| AC-12-5-4 | C-4 residual dispositioned | SATISFIED | d5 §2 — RESOLVED (recommended) |
| AC-12-5-5 | TR-10 collaboration-layer disposition | SATISFIED | AB-4 (d2); d5 §3 — narrowed, OPEN residual |
| AC-12-5-6 | TR-2 dispositioned | SATISFIED WITH RECORDED COLLISION | d5 §4 — commission-named subject dispositioned via TR-11; register TR-2 untouched (→:12:7); mapping confirmation invited |
| AC-12-5-7 | TR-6 dispositioned | SATISFIED | d5 §5 — RECLASSIFIED as binding layer-separation discipline; joint mapping unchanged → :12:6+:12:7 |
| AC-12-5-8 | Authority-axis completeness | SATISFIED | four-part statement in every determination section (d1..d5) |
| AC-12-5-9 | No violation of DT-1/DT-2/DT-6 | SATISFIED | CB-1 ground 1; E-3 consistency; XE-1 ground 2 — the accepted :12:1 estate is unviolated and reinforced |
| AC-12-5-10 | Collaboration distinguishable from federation | SATISFIED | CB-3/CB-5 (d1); fences in d6 §5 |

## 3. Review-Gate Answers (RG-12-5-A .. RG-12-5-G)

| Gate | Answer |
|---|---|
| RG-12-5-A — What is a Collaboration Boundary? | The authority boundary itself, viewed from the relationship plane; a descriptive plane, not a construct (CB-1) |
| RG-12-5-B — Can Addressable Knowledge Space become first-class? | NO — the DP-12-5-7 elevation test fails for elevation on all three questions; composition posture retained (E-2/E-3) |
| RG-12-5-C — How is ownership expressed across boundaries? | Ownership never crosses; instruments reference; representations never become authoritative originals; domain-owned default extended; split ownership prohibited (XE-2/XE-3; AB-3) |
| RG-12-5-D — What authority remains local? | L-1..L-7: definition, admission, canonical arbitration, ownership, trust evaluation, visibility governance, acceptance (AB-1) |
| RG-12-5-E — What authority may be referenced? | Designations, provenance, declared state on consultation, posture-record existence, declared structure, alignment records — always as evidence/designation (AB-2 R-1..R-7) |
| RG-12-5-F — What authority may never transfer? | The ratified triad plus canonical meaning, acceptance, visibility doctrine and the prohibited delegation set (AB-3 N-1..N-7) |
| RG-12-5-G — What remains for Federation? | The federation capability family itself: ADR-0155 D-1 capability set, federation agreements, cross-fabric discovery protocols, trust-vocabulary joint mapping (C-10/TR-6), MeshPreferred/MeshRequired entrypoint postures (REG-5), mesh participation — all :12:6/:12:7 (§5 below) |

## 4. SC-12-5-6 Compliance

Every accepted collaboration construct possesses an explicit authority, ownership, visibility and governance model, or is explicitly determined not to require one:

| Construct | Authority | Ownership | Visibility | Governance |
|---|---|---|---|---|
| Collaboration Boundary (plane) | holds none — DT-1 plane over authority boundaries | n/a — descriptive | n/a | n/a (plane) |
| Instruments I-1..I-8 (CB-4) | declaring domain's recorded act; create none (AB-4) | ownership never crosses (AB-3 N-2) | source-admits model (ADR-0133 D-6) | local re-governance of imports (ADR-0133 D-6); evaluation at use (ADR-0134 D-4) |
| Addressable Knowledge Space | none — authority-transparent (AKS-1/E-3) | containing domain owns underlying artefacts | collection-derived filters (E-1 (e)) | inherits domain governance flows |
| Collection | none — governed reference structure (SL-6/REG-4) | owns nothing; references authoritative in the fabric (Collection Model §4) | collection-derived visibility (VD-1) | governance policy field (VD-3) |
| Registry Family | TM-1 delegated definition authority only (REG-7; ADR-0158 D-6) | owns nothing (ADR-0158 D-5) | membership does not establish visibility (ADR-0158 D-2) | declared governance grouping (ADR-0158 D-1) |
| Bridge (venue) | acquires none (ADR-0135 D-2) | stewardship of an exchange estate, never authority over a participant (ADR-0135 D-3) | per-leg, gated at each boundary (ADR-0135 D-9 posture) | runs under the Bridge Lattice Agreement |
| Cross-estate assignment instrument | assigning estate's recorded act (XE-2) | owning estate retains class ownership | per source policy (XE-1 visibility element) | fail-closed conflict; no harmonisation (XE-2) |

## 5. Handoffs to Subsequent Work Units

**:12:6 — Federation Determination (consumes):**
- CB-4 (instrument set — federation as one instrument family, I-3's reserved Federation Agreement + ADR-0155 D-1 capability set), CB-5 (collaboration-without-federation posture), CB-3 (federation ≠ collaboration).
- AB-1..AB-3 (local/reference/never-transfer inventories), AB-5 (delegation fences).
- XE-1..XE-4 (the cross-estate boundary estate — federation between estates inherits it).
- E-4 (targeting discipline — federation patterns may target compositions without new primitives).
- TR-6 layer-separation discipline (d5 §5) and the C-10 joint trust-mapping obligation.
- Unchanged prior fences: REG-18 clean input estate; REG-9 (ADR-0159 content is ratified constraint, not determination substitute); REG-5 MeshPreferred/MeshRequired postures remain fenced.

**:12:7 — Mesh Determination (consumes):**
- TR-10 mesh-plane residual (positive attribution at the mesh layer; AB-4 (3)); REG-5 MeshRequired fence; C-3 (IA-09 §1.4) untouched.
- TR-1 remainder (AC-1, UNPROVEN) — unchanged.
- CB-5's single-domain-first doctrine (DP-12-5-5/AD-12-1-R2): mesh semantics must be explainable within one authority domain before cross-boundary projection.
- TR-2 (register) — untouched here, remains :12:7's.

**:12:8 — Lattice 1.0 Completeness and Terminal-State Determination (consumes):**
- F12-RFC-REG-01 final closure recommendation (d5 §8 — areas now 3 determined, 1 boundary-determined with F:13 realisation, 1 prepared, 2 routed + GOV residual).
- The :12:5 estate as the collaboration-boundary component of completeness.

**F:13 (consumes, recommendation-grade):**
- Interoperability realisation for F12-RFC-REG-01 area 7 (XE-4); assignment-mechanics realisation (XE-2 residual).

**GOV (consumes):**
- Mandate/declaration mechanics (AB-4 (3); AB-5 (4); REG-12 lineage).
- TR-11 policy inputs (G01/P0) as Governance Framework stewardship (XE-5).
- TR-5 records-hygiene note (unchanged, :12:4).

**Annex D (terminology):** no new protected-concept claims; "Collaboration Boundary" is used in the CB-1 plane sense; "Sub-Lattice" does not appear except in quoted instruments (TD-7R discipline); bare-word "topology" qualified throughout.

## 6. Deferred Items and Items Requiring Authority Action

- **C-4 closure** — recommended RESOLVED; requires AUTHORITY-ECOS-F-12-5-REVIEW-01 (AD-12-0-R2).
- **TR-6 reclassification** — recommended (layer-separation discipline; entry remains active through C-10); requires the review act.
- **TR-11 disposition** — recommended resolved-by-boundary-determination with documentation residual; requires the review act.
- **TR-2/TR-11 commission naming collision** — the Authority is invited to confirm the intended mapping at review (d5 §4). No register change proposed.
- **AKS elevation question** — answered NEGATIVE at the recommendation layer (E-3); the AD-12-2-R10/AD-12-3-R5 routing closes upon review acceptance.
- **SC-12-5-6 excerpt anomaly** — commission §14 contains an embedded SC-12-5-6 excerpt between SD-12-5-2 and the successor-direction text; treated as a governing success criterion (§4 above) and recorded in the execution record.

## 7. Restriction Compliance (commission §12)

- No federation determination (CB-3/CB-5 fences; REG-9/REG-18 respected; federation named only as a reserved instrument family).
- No mesh determination (TR-2 untouched; mesh participation, C-3, MeshRequired posture all fenced).
- No implementation — documentation-only, zero code, Lattice `56e0536` clean.
- No C-3 resolution (the Mesh Authority Principle is nowhere invoked — verified per AB-4 (4)).
- No mesh participation definition.
- No F:13 authority exercised (realisation routed, not scheduled).
- No implementation of collaboration, discovery or exchange.
- Protected-concept Topology untouched; Annex D v2 discipline observed; no new record class; no pause lifted (thirteen standing pauses UNLIFTED); Register untouched (Revision 14).
- All closures and reclassifications review-ready only (AD-12-0-R2).

## 8. Inputs Consumed and Grade Notes

- **Governing determinations:** DT-1/DT-2/DT-6, N-1/N-2/N-5, TD-1..TD-7R, AKS-1..AKS-5, VD-1..VD-3, AD-12-2-R1..R10, AD-12-3-R5/R12, REG-1/4/7/8/10/11/14/15/16, DM-1..DM-10, AM-1..AM-8, AA-1..AA-6.
- **Ratified ADRs (full-record grade):** ADR-0133, ADR-0134, ADR-0135, ADR-0155, ADR-0157, ADR-0158, ADR-0159.
- **Models (consumed grade):** Knowledge Exchange Model, Governance Model, Service Nomenclature and Stewardship Model, Collection Model, Discovery Model.
- **Registers:** C-4 residual, TR-2/TR-6/TR-10/TR-11, AC-5, F12-RFC-REG-01.
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — consolidated across d1..d5; every determination section carries the four-part statement.

## 9. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): this package consolidates d1..d5, each of which carries its own digest-depth statement. Evidence was reviewed at full-record grade for all ratified ADRs, governing determination estates, register entries and models cited. Digest enumerations are lossy and never authoritative; no determination in the :12:5 estate relies on digest content.
