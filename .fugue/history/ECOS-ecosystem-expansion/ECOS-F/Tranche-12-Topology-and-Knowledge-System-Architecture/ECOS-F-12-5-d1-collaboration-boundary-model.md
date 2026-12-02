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
