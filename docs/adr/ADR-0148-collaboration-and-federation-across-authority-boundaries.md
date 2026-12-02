# ADR-0148: CONV-04 — Collaboration and Federation Across Authority Boundaries

**Status:** Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-7, 2026-12-02); published under AUTHORITY-ADR-CONVERGENCE-01 (convergence publication)
**Ratification:** AUTHORITY-ADR-CONVERGENCE-REVIEW-01 — RATIFIED (2026-12-02)
**Date:** 2026-12-02
**Category:** Architecture Convergence Doctrine — Collaboration and Federation
**Depends On:** ADR-0145 (Authority-Boundary Topology of Lattice 1.0 — convergence predecessor) · ADR-0130 (Federated Discovery Exchange Model) · ADR-0134 (Federation Trust and Governance Alignment Model) · ADR-0135 (Bridge Lattice Pattern) · ADR-0155 (Federation Architecture Model)
**Blocks:** None
**Commission:** AUTHORITY-ADR-CONVERGENCE-01
**Numbering:** ADR-0148 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2)

**Provenance:**
- Origin: authority-act (ECOS — ECOS-ecosystem-expansion)
- Source Refs:
  - AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — reserves ADR-0145..ADR-0150 (AD-NR-2)
  - AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions this ADR with acceptance criteria AC-CONV-04-1..7
  - Review acts accepting the promoted estate (paths under B/, where B = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`):
    - `B/AUTHORITY-ECOS-F-12-5-REVIEW-01.md` — accepts ECOS-F:12:5 COMPLETE/ACCEPTED (CB-1..CB-7, AB-1..AB-5, XE-1..XE-5; AD-12-5-R1 instrument-attribution doctrine)
    - `B/AUTHORITY-ECOS-F-12-6-REVIEW-01.md` — accepts ECOS-F:12:6 COMPLETE/ACCEPTED (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4, M-1..M-4; AD-12-6-R1 boundary-crossing determination)
  - Source deliverables consumed (paths under B/):
    - `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` (CB-1..CB-7; instrument set I-1..I-8)
    - `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` (AB-1..AB-5; inventories L-1..L-7, R-1..R-7, N-1..N-7)
    - `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` (XE-1..XE-5)
    - `B/ECOS-F-12-6-d1-federation-definition.md` (FD-1..FD-4)
    - `B/ECOS-F-12-6-d2-federation-participation-model.md` (FP-1..FP-5)
    - `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` (FE-1..FE-4)
    - `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` (FT-1..FT-4; trust-object mapping M-1..M-4)

---

## 1. Purpose

This ADR converges the accepted collaboration-boundary and federation determination estates of ECOS-F:12:5 and ECOS-F:12:6 into the promoted ADR corpus as CONV-04. It is a convergence record: every determination below is promoted verbatim from an accepted F:12 deliverable, or is a short quote-with-citation from the accepting review acts. No new doctrine, terminology, architecture, authority surface or construct is introduced. The record exists so that the collaboration and federation doctrine determined and accepted in Tranche 12 is addressable as ratified-corpus doctrine at ADR-0148, pending ratification at AUTHORITY-ADR-CONVERGENCE-REVIEW-01.

## 2. Authority Basis

- **Commission:** AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) commissions this ADR under the Architecture Convergence programme, with acceptance criteria AC-CONV-04-1..AC-CONV-04-7.
- **Numbering:** AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2) reserves ADR-0145..ADR-0150 for the Architecture Convergence programme and maps ADR-0148 = CONV-04 Collaboration and Federation Across Authority Boundaries.
- **Accepting review acts:** AUTHORITY-ECOS-F-12-5-REVIEW-01 (Effect: EFFECTUAL UPON ISSUE; final determination "ECOS-F:12:5 COMPLETE ACCEPTED") and AUTHORITY-ECOS-F-12-6-REVIEW-01 (Effect: EFFECTUAL UPON ISSUE; final determination "ECOS-F:12:6 COMPLETE ACCEPTED"; "Federation DETERMINED").
- **Tranche posture:** ECOS-F:12 is CLOSED with work units :12:1..:12:8 COMPLETE and ACCEPTED; the promoted estate below was accepted within that closure.
- **Ratified corpus consumed by the promoted determinations** (cited within them, never reopened here): ADR-0133 (Visibility Model), ADR-0134 (Federation Trust and Governance Alignment Model), ADR-0135 (Bridge Lattice Pattern), ADR-0155 (Federation Architecture Model), ADR-0157 (Registry Trust and Provenance Model), ADR-0158 (Registry Family Governance Model), ADR-0159 (Registry Family Federation Model), ADR-0130 (Federated Discovery Exchange Model).
- **Shared-understanding models consumed by the determinations:** Knowledge Exchange Model (F:11), Governance Model (F:7), Service Nomenclature and Stewardship Model, Collection Model (F:8), Discovery Model (F:9).

## 3. Accepted Inputs

| Input | Path (B = `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`) | Accepted by |
|---|---|---|
| Collaboration Boundary Model | `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` (§1..§9) | AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-3..RF-12-5-7; AD-12-5-R13) |
| Authority Boundary Analysis | `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` (§1..§7) | AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-8..RF-12-5-12; AD-12-5-R14) |
| Cross-Estate Ownership Analysis | `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` (§1..§7) | AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-14..RF-12-5-18; AD-12-5-R15) |
| Federation Definition | `B/ECOS-F-12-6-d1-federation-definition.md` (§1..§6) | AUTHORITY-ECOS-F-12-6-REVIEW-01 (RF-12-6-3..RF-12-6-5; AD-12-6-R9) |
| Federation Participation Model | `B/ECOS-F-12-6-d2-federation-participation-model.md` (§1..§6) | AUTHORITY-ECOS-F-12-6-REVIEW-01 (RF-12-6-6..RF-12-6-9; AD-12-6-R9) |
| Exchange and Registry Federation Analysis | `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` (§1..§5) | AUTHORITY-ECOS-F-12-6-REVIEW-01 (RF-12-6-10..RF-12-6-12; AD-12-6-R9) |
| Trust and Governance Alignment Analysis | `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` (§1..§5) | AUTHORITY-ECOS-F-12-6-REVIEW-01 (RF-12-6-13..RF-12-6-16; AD-12-6-R9) |
| Collaboration Boundary Determination Review | `B/AUTHORITY-ECOS-F-12-5-REVIEW-01.md` | Issued authority act (accepting review) |
| Federation Determination Review | `B/AUTHORITY-ECOS-F-12-6-REVIEW-01.md` | Issued authority act (accepting review) |

## 4. Promoted Determinations

Each determination below is verbatim text from its source deliverable, headed by its ID, followed by a one-line citation. Nothing in this section is new doctrine.

### 4.1 Collaboration Boundary (CB-1..CB-7, instrument set I-1..I-8)

#### CB-1 — What a Collaboration Boundary Is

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

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §1 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-3.*

#### CB-2 — What Collaboration Is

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

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §2 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-4.*

#### CB-3 — What Collaboration Is Not

| Collaboration is not | Because | Instrument |
|---|---|---|
| **Federation** | Federation is one capability family across the relationship; it is determined at :12:6. Collaboration semantics must stand alone within a single authority domain before projection (DP-12-5-5; AD-12-1-R2 hypothesis refined wording) | CB-5; fence FED-* → :12:6 |
| **A topology construct** | It creates no authority boundary; DT-1/DT-2 exhausted at :12:1; N-2 not sought (CB-1 ground 3) | CB-1 |
| **Trust** | "trust creates, delegates, substitutes or federates no authority" (ADR-0134 D-1); trust is an instrument input, not the relationship itself | CB-4 |
| **Visibility** | "Ownership, Stewardship and Visibility remain independent axes" (ADR-0133 D-2); visibility is one instrument among several | CB-4; DP-12-5-3 |
| **A mechanism or protocol** | "Federation is primarily a governance concern. Federation is secondarily a networking concern." (Knowledge Exchange Model §2) — a fortiori collaboration; mechanics are GOV/F:13 territory | d2; RB-1 lineage |
| **A new record class or primitive** | DP-12-5-6/DP-12-5-7: composition survives; d3 elevation test fails for every candidate | E-1..E-4 (d3) |

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §3 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-5.*

#### CB-4 — Participating Objects and the Instrument Set (I-1..I-8)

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

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §4 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-6 ("The collaboration instrument set: I-1 .. I-8 becomes the governing collaboration model").*

#### CB-5 — Collaboration Without Federation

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

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §5 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-7.*

#### CB-6 — Collaboration Without Discovery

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

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §6 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-7.*

#### CB-7 — Relationship Map: Authority Domain, AKS, Collection, Registry Family

| Relationship | Determination | Instrument |
|---|---|---|
| Authority Domain → AKS | The domain CONTAINS the space; the space is a composition (AKS-1), not a participant | ADR-0152 D-F; AKS-4 |
| Authority Domain → Collection | The domain governs the collection; the collection owns nothing, holds references (SL-6; REG-4) | Collection Model §2/§4 |
| Authority Domain → Registry | The registry is the domain's governed meaning-plane surface (REG-1); an exercise point, not an authority source (REG-10/AD-12-4-R3) | REG-1/REG-10 |
| Authority Domain → Registry Family | The family holds declared structure only; owns nothing (REG-7; ADR-0158 D-5) | ADR-0158 D-5/D-6 |
| Collection → AKS | A collection is one carrier of a space's bound and visibility scope (VD-3); neither subsumes the other | VD-3 |
| Registry Family → Collection | No ownership relationship either way; membership establishes structure only (ADR-0158 D-2) | ADR-0158 D-2 |
| AKS → Collaboration instruments | Spaces may be TARGETS of instruments (a policy may name a namespace scope); targeting is not elevation (E-4, d3) | d3 |

*Citation: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §7 — accepted under the AUTHORITY-ECOS-F-12-5-REVIEW-01 §3 RF-12-5-6 collaboration-model acceptance and §9 AD-12-5-R13 estate acceptance.*

#### AD-12-5-R1 — Instrument-Attribution Doctrine (authority determination)

```text
AD-12-5-R1

The Authority determines:

Every Collaboration Instrument

must identify

its Declaring Authority Domain.


An unattributed instrument is architecturally void.
```

*Citation: `B/AUTHORITY-ECOS-F-12-5-REVIEW-01.md` §4 RF-12-5-11 (determination recorded verbatim from the review act); determination grounds at `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §4 (AB-4 (1)).*

### 4.2 Authority-Boundary Crossing Doctrine (AB-1..AB-5; inventories L-1..L-7, R-1..R-7, N-1..N-7)

#### AB-1 — What Remains Local (local-authority inventory L-1..L-7)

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

*Citation: `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §4 RF-12-5-8 ("The local-authority inventory: L-1 .. L-7 is adopted. These authority classes remain local and never cross a collaboration boundary").*

#### AB-2 — What May Be Referenced Across a Boundary (reference inventory R-1..R-7)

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

*Citation: `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §4 RF-12-5-9.*

#### AB-3 — What May Never Transfer (never-transfer set N-1..N-7)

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

*Citation: `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §4 RF-12-5-10.*

#### AB-4 — TR-10: Positive Authority Attribution at the Collaboration Layer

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

*Citation: `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §4 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §4 RF-12-5-11 ("The instrument-attribution doctrine becomes governing programme architecture").*

#### AB-5 — Delegation and Mandate Posture at the Boundary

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

*Citation: `B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §5 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §4 RF-12-5-12 ("Delegation remains a governance permission rather than a collaboration capability").*

### 4.3 Cross-Estate Posture (XE-1..XE-5)

#### XE-1 — The Cross-Estate Boundary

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

*Citation: `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §6 RF-12-5-14.*

#### XE-2 — Cross-Estate Taxonomy-Class Assignment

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

*Citation: `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §6 RF-12-5-15 ("Ownership never crosses. Assignments are references under recorded governance instruments").*

#### XE-3 — Ownership Across Collaboration Boundaries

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

*Citation: `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §6 RF-12-5-16 ("Domain-owned default extends across collaboration boundaries. Split ownership remains prohibited").*

#### XE-4 — Cross-Estate Registry Relationships and Lattice↔Chorais Interoperability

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

*Citation: `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` §4 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §6 RF-12-5-17 ("Realisation remains future work").*

#### XE-5 — TR-11 Disposition and the Publication Posture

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

*Citation: `B/ECOS-F-12-5-d4-cross-estate-ownership-analysis.md` §5 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 §6 RF-12-5-18 ("TR‑11 is resolved at the architectural layer").*

### 4.4 Federation (FD-1..FD-4)

#### FD-1 — What Federation Is

```text
FD-1  FEDERATION IS DETERMINED:

      Federation IS governed interaction among independent
      Authority Domains across an authority boundary (DT-1),
      via recorded instruments, in which:

        (a) every participating domain retains its full
            local-authority inventory (AB-1 L-1..L-7 —
            definition, admission, canonical arbitration,
            ownership, trust evaluation, visibility
            governance, acceptance — none of which ever
            crosses);

        (b) participation is DECLARED and EVALUATED at each
            interaction (FED-4 test, ADR-0155 — ratified):
            if no authority boundary is crossed, federation
            doctrine does not apply;

        (c) what crosses is limited to the reference
            inventory (AB-2 R-1..R-7): visibility per source
            declarations, discovery candidates with governed
            provenance, provenance under the carriage floor
            (ADR-0157), declared state on consultation —
            always as evidence and designation, never as
            authority;

        (d) nothing in the never-transfer set (AB-3 N-1..N-7:
            authority, ownership, trust; canonical meaning,
            acceptance, visibility doctrine, prohibited-set
            delegation) crosses, ever.

      DOCTRINAL PLACEMENT — federation is the authority
      boundary (DT-1) viewed from the PARTICIPATION PLANE,
      as collaboration (CB-1/CB-2) is the authority
      boundary viewed from the RELATIONSHIP PLANE:

        - Collaboration determines THAT a governed crossing
          exists (parties, instrument, governed evaluation).
        - Federation determines the SUSTAINED, DECLARED,
          CAPABILITY-BEARING class of such crossings: where
          participation is itself a recorded instrument
          (the Federation Agreement completing I-3's
          reserved instrument family), each interaction is
          gated (FED-4), and capability is extended only
          per alignment and trust evaluation (d4).

      Federation is therefore NOT a new boundary and NOT a
      new construct class: it is the ratified crossing
      discipline (CB-2) raised to a declared, evaluated,
      revocable participation posture. The ADR-0155
      definition is consumed and confirmed:

        "Federation = interaction among independent
        Authority Domains across an authority boundary"
        (ADR-0155, ratified).

        "Federation never transfers: authority, ownership,
        trust." (ADR-0155; identical to AB-3 N-1..N-3.)
```

*Citation: `B/ECOS-F-12-6-d1-federation-definition.md` §1 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §3 RF-12-6-3 ("Federation is determined to be: Governed interaction among independent Authority Domains across an authority boundary via recorded instruments").*

#### FD-2 — What Federation Is Not

```text
FD-2  FEDERATION IS NOT (ratified negations consumed and
      adopted as the :12:6 determination posture):

      NOT MESH — mesh semantics are :12:7's subject (C-3
        reserved); federation and mesh are distinct planes;
        "distribution is within-lattice; federation is
        cross-lattice" (ADR-0130 D-8) is consumed as the
        boundary sentence; what mesh IS remains undetermined
        here (FQ-11 → d6 §5 fence).

      NOT AUTHORITY TRANSFER — the triad never moves; P-1
        designation-not-grant; participation implies none of
        trust, authority, compatibility (CON-7).

      NOT TRUST FEDERATION — trust verdicts never travel as
        provenance (ADR-0157 MUST-NOT-travel class); trust is
        evaluated locally or not at all.

      NOT REPLICATION, AGGREGATION, CACHING OR MIRRORING —
        "replicas and caches are not federation merely by
        existing" (ADR-0155; ADR-0159 Replication ≠
        Federation); Replica Equality REJECTED at
        ratification; aggregation is local construction,
        not federation (ADR-0155 PRR-01 consumption).

      NOT A TOPOLOGY CONSTRUCT — the topology is the
        Multi-Authority Peer structure (DT-1/DT-2); Hub,
        Mesh, Bridge, Proxy are IMPLEMENTATION-CLASS shapes
        (ADR-0155 topology classification); "topology and
        mechanism do not federate; authority boundaries
        federate."

      NOT VISIBILITY, NOT A MECHANISM, NOT AUTOMATIC RIGHTS
        — federation establishes governed cooperation and
        never automatically grants visibility, discovery or
        acceptance (ADR-0130 D-1 consumption; Level 0
        default-deny, ADR-0134).

      NOT COLLABORATION — collaboration without federation
        is determined (CB-5); federation is one instrument
        family within the collaboration plane (d1 §1), not
        the definition of cross-boundary interaction.
```

*Citation: `B/ECOS-F-12-6-d1-federation-definition.md` §2 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §3 RF-12-6-4.*

#### FD-3 — The Engagement Test (FED-4)

```text
FD-3  THE FED-4 ENGAGEMENT TEST is adopted as the governing
      :12:6 admission discipline:

      An interaction is FEDERATION if and only if it crosses
      an authority boundary (DT-1) between independently
      governed Authority Domains under a recorded instrument
      with governed evaluation at the boundary (CB-2
      elements). If no authority boundary is crossed,
      federation doctrine does not apply — whatever the
      deployment shape.

      SINGLE-DOMAIN GROUNDING (AD-12-1-R2; DT-6; REG-18;
      CB-5 (1)): every element of federation semantics is
      first explainable within ONE Authority Domain —
      agreements are local recorded acts (I-3), designation
      is local (I-2), visibility policy is local (I-1),
      trust evaluation is local (I-4/I-5), alignment records
      are held per party (I-6). Nothing in the federation
      model requires a second domain to be coherent. The
      federation component of the refined hypothesis
      (AD-12-1-R2) is SATISFIED; the mesh component remains
      AC-1 → :12:7.

      EFFECT ON TR-2 (Intra-Fabric Mesh without Federation —
      register): the FED-4 test sharpens the mesh/federation
      boundary to a clean statement — where no authority
      boundary is crossed, ANY remaining semantics are mesh-
      plane semantics and belong to :12:7. :12:6 does not
      determine what those semantics are (see d5 §3).
```

*Citation: `B/ECOS-F-12-6-d1-federation-definition.md` §3 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §3 RF-12-6-5 ("The FED‑4 engagement test becomes the governing federation admission discipline").*

#### FD-4 — Vocabulary Disposition

```text
FD-4  TERMINOLOGY DISCIPLINE (Annex D v2 continuation):

      - "Federation" shall be used only in the FD-1 sense
        (declared, evaluated interaction across an
        authority boundary). Bare uses that could describe
        deployment shape, replication or aggregation are
        prohibited in :12:6+ records.

      - "Registry Federation" (FQ-9) is DISPOSED in d3:
        no registry-federation mechanism exists as a
        separate architectural regime; registry-plane
        cross-domain behaviour is governed by ADR-0157
        carriage + Layer A evaluation and ADR-0159
        structural consumption. The term survives only as
        a label for that composed behaviour.

      - "Federation Trust" (ADR-0134) and "Registry Trust"
        (ADR-0157) are mapped BY TRUST OBJECT in d4 (C-10
        disposition); neither may be used unqualified.

      - "Sub-Lattice" does not appear except in quoted
        instruments (TD-7R). Bare "topology" is qualified
        throughout. "Mesh" is used only as a routed-subject
        label, never with determined semantics.
```

*Citation: `B/ECOS-F-12-6-d1-federation-definition.md` §4 — accepted at estate level by AUTHORITY-ECOS-F-12-6-REVIEW-01 §9 AD-12-6-R9 ("The Federation estate is accepted"); FD-4 is not individually enumerated in the review findings.*

#### AD-12-6-R1 — Federation Applies Only When an Authority Boundary Is Crossed (authority determination)

```text
AD-12-6-R1

The Authority determines:

Federation applies
only when an Authority Boundary
is crossed.


Where no authority boundary is crossed:

Federation doctrine
does not apply.
```

*Citation: `B/AUTHORITY-ECOS-F-12-6-REVIEW-01.md` §3 RF-12-6-5 (determination recorded verbatim from the review act); doctrine grounds at `B/ECOS-F-12-6-d1-federation-definition.md` §3 (FD-3).*

### 4.5 Participation (FP-1..FP-5)

#### FP-1 — Participants

```text
FP-1  PARTICIPANTS ARE AUTHORITY DOMAINS. ONLY. (FED-1,
      ratified; ADR-0159 D-7 — "the only federation
      participants are Authority Domains".)

      PARTIES  — Authority Domains (DT-2 nodes), exactly as
        in the collaboration plane (CB-4 P-1). Each party
        holds its local-authority inventory (AB-1) in full
        before, during and after every interaction.

      SURFACES — collections, Addressable Knowledge Spaces
        (compositions, AKS-1/E-3), registries, registry
        holdings: participate as SOURCES and TARGETS of
        federated interactions, never as parties. A surface
        holds no authority to federate WITH (CB-4 P-2
        continuity; DP-12-5-4).

      FAMILIES — a Registry Family participates STRUCTURALLY
        ONLY: declared family structure crosses as governed
        declared state, consumed by participants (ADR-0159
        D-1 Family Federation = consumption of declared
        family structure); a family is NEVER a federation
        participant, gate or mechanism (ADR-0158/0159
        ratified negations; REG-7 continuity: families own
        nothing, grant nothing, transfer nothing). Family
        membership does NOT imply participation, acceptance
        or trust (ADR-0158 D-7).

      VENUES — a Bridge Lattice is a venue, not a
        participant: a purpose-scoped governance estate
        (ADR-0135) through which a crossing is TWO exchange
        events (publish-into-bridge, consume-from-bridge),
        each governed under the full exchange discipline,
        with per-leg records and no bridge-level aggregate
        (no bridge-wide trust or alignment posture; no
        transitive inference through a bridge — the named
        prohibited evaluation failure).

      ESTATES — the Lattice↔Chorais boundary is an authority
        boundary (XE-1); the two estates participate as
        independent Authority Domains under the same
        participation model, with cross-estate taxonomy
        assignment operating by recorded governance
        instrument (XE-2). No special cross-estate federation
        regime exists.
```

*Citation: `B/ECOS-F-12-6-d2-federation-participation-model.md` §1 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §4 RF-12-6-6 ("Only: Authority Domains participate in Federation").*

#### FP-2 — Participation Gates

```text
FP-2  THREE GATES, ALL REQUIRED, ALL FAIL-CLOSED (ADR-0130
      participation gates consumed; ADR-0134 Level 0
      default-deny):

      G-1  INSTRUMENT GATE — an explicit, revocable,
           recorded instrument authorises the interaction:
           the FEDERATION AGREEMENT (completing I-3's
           reserved instrument family — CB-5 (3) fence
           discharged) and/or the applicable exchange,
           subscription or bridge agreement. Joining and
           leaving federation arrangements is a GOVERNANCE
           ACT, not an architectural state change
           (ADR-0155).

      G-2  ALIGNMENT GATE — governance alignment is
           evaluated per interaction (alignment levels 0–3,
           ADR-0134 D-6/D-7): Level 0 (No Trust) DENIES —
           no exchange, no federation, no subscription
           (F:11.12 ratified at architectural grade);
           alignment is a recorded structural relationship,
           never a merger and never authority.

      G-3  EVALUATION GATE — trust and admissibility are
           evaluated locally at use, per party: the Layer A
           gate (may this authority claim be accepted?)
           under ADR-0157; requester admissibility under the
           source's visibility policy (I-1, ADR-0133);
           cross-fabric admission is the INTERSECTION of the
           two admissibility decisions, never a union
           (XB-2).

      No gate may be waived by topology, family membership,
      deployment shape, prior participation or any other
      interaction (F:11.23; ADR-0158 D-7; ADR-0135 D-9).
```

*Citation: `B/ECOS-F-12-6-d2-federation-participation-model.md` §2 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §4 RF-12-6-7 ("The participation-gate model: Instrument Gate, Alignment Gate, Evaluation Gate becomes governing federation doctrine").*

#### FP-3 — The Crossing Ledger

```text
FP-3  THE CROSSING LEDGER (AB-2/AB-3 applied at the
      federation plane):

      CROSSES (evidence and designation only):
        - visibility ADMITS per source declarations
          (source-enforced, XB-1; never a receiver claim);
        - discovery candidates with governed provenance
          (DM-10; ADR-0130 Exchange Response);
        - provenance under the six-element carriage floor
          (ADR-0157; floor failure = FF-9, fail closed);
        - authoritative declared state ON CONSULTATION —
          the source remains authoritative at source;
          consultation never implies acceptance;
        - declared family structure as governed declared
          state (ADR-0159), carrying standard provenance;
        - trust and governance metadata as READ-ONLY
          weighed evidence (trust posture record existence,
          alignment records — AB-2 R-4/R-7).

      NEVER CROSSES (AB-3 N-1..N-7, unchanged and extended
        to every federation pattern):
        - authority (N-1) — no grant, no widening, no
          aggregation;
        - ownership (N-2) — source knowledge remains the
          publishing domain's; replicas are never
          authoritative;
        - trust (N-3) — verdicts, acceptance decisions and
          posture records as authority never travel;
          Use Trust (Layer B) never federates at all
          (ADR-0157: "local, sovereign and independent of
          federation arrangements");
        - canonical meaning (N-4) — meaning becomes
          canonical only through governed admission at the
          owning registry (REG-15);
        - acceptance (N-5) — imports are re-governed
          locally; an import never carries source
          acceptance;
        - visibility doctrine (N-6) — the receiver's
          doctrine is the receiver's own;
        - prohibited-set delegation (N-7) — cross-family
          and cross-domain delegation of authority,
          authority evaluation, use evaluation, resolution
          or ownership does not exist as an architectural
          regime (ADR-0159).
```

*Citation: `B/ECOS-F-12-6-d2-federation-participation-model.md` §3 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §4 RF-12-6-8 ("The Crossing Ledger and Never-Transfer Set are adopted unchanged at the federation plane").*

#### FP-4 — Participation Postures

```text
FP-4  PARTICIPATION IS NOT ACCEPTANCE, NOT TRUST, NOT
      CONVERGENCE, NOT COMPATIBILITY (CON-7, ratified):

      - Participation ≠ Acceptance: a party may participate
        and refuse an individual claim (refusal is lawful
        despite complete provenance, ADR-0157).
      - Participation ≠ Trust: trust is evaluated per
        interaction, per party; joining does not create a
        posture (postures arise only through governed
        events, ADR-0134 D-8).
      - Participation ≠ Convergence: Equivalent
        Understanding (CON-2) is an evaluation outcome,
        never a participation effect; disagreement is
        information, not error (CON-6).
      - Participation ≠ Compatibility: parties may
        participate while remaining technically or
        semantically incompatible at any layer.

      ENTRYPOINT POSTURES (REG-5 fence addressed at the
      federation layer):
        - LocalOnly / LocalPreferred: intra-domain entrypoint
          postures — CONFIRMED unchanged, exercised entirely
          within one Authority Domain.
        - MeshPreferred / MeshRequired: these name MESH
          semantics; the mesh plane is undetermined (:12:7).
          :12:6 determines only their FEDERATION-PLANE
          component: an entrypoint posture is a DECLARED
          POSTURE of the owning domain about how it presents
          itself to federated interaction — it exercises the
          owning domain's declaration authority, creates
          none, and gates nothing by itself. The mesh-
          dependent component (MeshRequired in particular)
          remains fenced → :12:7.
```

*Citation: `B/ECOS-F-12-6-d2-federation-participation-model.md` §4 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §4 RF-12-6-9.*

#### FP-5 — Failure Posture

```text
FP-5  FEDERATION FAILS CLOSED. The ratified failure
      mapping is consumed unchanged and adopted at :12:6:

        FF-3   gate/evaluation failure — deny, record.
        FF-8   operating outside federation doctrine;
               ungoverned boundary construction; attempted
               authority transfer; family construct used as
               a federation gate.
        FF-9   provenance carriage floor failure — the
               receiving domain cannot answer a floor
               element's question; fail closed.
        FF-10  any consumption of family structure,
               membership or trust metadata as a trust
               verdict or authority grant.

      Violation classification is per-boundary, recorded
      content-free where denial occurs (XB-3); unavailability
      is recorded distinctly from denial (ADR-0135).
```

*Citation: `B/ECOS-F-12-6-d2-federation-participation-model.md` §5 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §4 RF-12-6-9 ("Federation remains fail-closed").*

### 4.6 Exchange and Registry Federation (FE-1..FE-4)

#### FE-1 — Exchange Posture

```text
FE-1  EXCHANGE IS A GOVERNED CROSSING MECHANISM-CLASS
      FAMILY WITHIN FEDERATION — NOT FEDERATION ITSELF.

      Determined:

      (1) Federated Discovery Exchange (ADR-0130, ratified)
          is a BOUNDARY-COMPOSED CONCERN: "the governed
          cross-boundary relationship between independent
          Knowledge Fabrics joined by an explicit exchange
          relationship". It is not a fabric, capability,
          pipeline stage, discovery type, transport or
          federation regime (ADR-0130 D-1). Exchange is one
          of the instrumented ways the FP-2 gates are
          exercised at a boundary; it is not the definition
          of federation.

      (2) Cross-fabric discovery occurs ONLY via Exchange
          (DM-10, ratified at :12:3): participation is
          determined at the LATTICE/ESTATE level, never the
          node level; nodes never join an exchange
          relationship; distribution is within-lattice,
          federation is cross-lattice, and the two compose
          at the boundary with neither subsuming the other
          (ADR-0130 D-8).

      (3) The ratified boundary discipline XB-1..XB-6 is
          CONSUMED UNCHANGED as the governing crossing
          discipline for every federated exchange:
          source-enforced visibility (XB-1), intersection
          admission (XB-2), fail-closed denial recorded
          content-free (XB-3), monotonic narrowing (XB-4),
          ranking-boundary preservation — nine read-only
          surfaces, no tenth (XB-5), and authority-boundary
          preservation — "Discovery cannot self-authorise,
          locally or remotely" (XB-6).

      (4) Exchange composes at the Discovery Execution
          boundary only (ADR-0130 pipeline composition);
          the DM-1 chain (governance ↓ visibility ↓
          discovery ↓ addressing/resolution) is preserved
          per fabric on BOTH sides of every exchange:
          each party runs its own full evaluation chain;
          exchange never widens, re-opens or shortcuts any
          stage (XB-4).

      (5) The non-federated exchange modes (import, shared
          reference, subscription, mirror — Knowledge
          Exchange Model §14; I-3) remain collaboration-
          plane instruments (CB-5 (2)). They do not require
          the federation determination to be meaningful,
          and their use does not constitute federation
          unless the FED-4 test is met (FD-3).

      EXCHANGE ≠ FEDERATION (the determining distinction):
        an exchange relationship can exist without
        federation doctrine applying (no sustained declared
        participation posture); federation can exist with
        minimal exchange (consultation of declared state
        only). FED-4 (FD-3), not exchange presence, decides
        which doctrine governs.
```

*Citation: `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §5 RF-12-6-10 ("Exchange is determined to be: A mechanism-class family within federation, not federation itself").*

#### FE-2 — Registry Federation Posture

```text
FE-2  REGISTRY FEDERATION IS A COMPOSED BEHAVIOUR, NOT A
      MECHANISM. Determined:

      (1) NO registry-federation mechanism, protocol,
          participant class or architectural regime is
          determined to exist. There is no registry that
          federates, no registry-to-registry federation
          relationship class, and no registry federation
          authority (REG-10 continuity: the registry is an
          EXERCISE POINT of the owning domain's authority —
          AD-12-4-R3 — and introduces no new authority
          surface; a fortiori it introduces no federation
          surface).

      (2) What the estate actually exhibits under the name
          "registry federation" is the COMPOSITION of three
          ratified behaviours at the federation plane:

          (a) ADR-0157 registry-plane trust and provenance
              carriage — the six-element chain crosses under
              the carriage floor; the Layer A gate evaluates
              authority claims locally; trust verdicts never
              travel (I-5);

          (b) ADR-0159 Family Structural Participation —
              declared family structure crosses as governed
              declared state, consumed read-only by
              participants; it is "not a federation regime,
              not a federation mechanism, not a participant
              class" (I-7);

          (c) ADR-0155 participation — the AUTHORITIES
              behind the registries (the Authority Domains)
              federate; the registries exercise and exhibit
              the crossing but are never parties (FP-1).

      (3) Cross-registry DISCOVERY (F12-RFC-REG-01 area 4)
          is thereby FRAMED but not protocol-determined:
          cross-registry discovery occurs through the same
          crossing ledger as every federated interaction
          (FP-3) — candidates cross with governed provenance
          (DM-10/FE-1), registry-plane evaluation is local
          (Layer A), and no discovery protocol specification
          is created here (commission §13 restriction).
          Realisation-class questions (envelopes, transports,
          candidate protocols) remain F:13/future-ADR
          subjects.

      (4) RegistryHub federation (F11-FC12) REMAINS A
          DEFERRED FUTURE CONCERN (Knowledge Exchange Model
          register) — consumed, not discharged; no hub
          aggregation behaviour is elevated to federation
          (ADR-0155 PRR-01: same-domain multi-source
          aggregation is Declaration Admission Governance
          territory — "aggregation is local construction,
          not federation").

      (5) FAMILY FEDERATION (the ADR-0159 term) is adopted
          under its ratified meaning ONLY: consumption of
          declared family structure as governed declared
          state within federated interactions — structural
          only, establishes NO capability (ADR-0159
          Capability Clarification). The term shall not be
          used to imply a family-level federation mechanism
          (FD-4 discipline).
```

*Citation: `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §5 RF-12-6-11 and the accompanying authority determination AD-12-6-R2 ("Registry Federation does not constitute a distinct authority surface, participant class, or federation mechanism").*

#### FE-3 — Registry Architecture Independence

```text
FE-3  REG-18 CONFIRMED AT THE FEDERATION PLANE: registry
      architecture (REG-1..REG-16) is COMPLETE and
      evaluable within a single Authority Domain, and
      federation consumes it as declared state without
      altering it (ADR-0159 D-1 consumption; ADR-0155 —
      "authoritative declared state remains authoritative
      at source").

      Effect: no registry determination is reopened by
      :12:6; the federation plane adds no registry
      responsibility, no registry authority and no registry
      artefact class (ADR-0130: no new registry artefact
      class; alignment records are never a registry
      artefact class — ADR-0134).
```

*Citation: `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §5 RF-12-6-12.*

#### FE-4 — Cross-Estate Federation Posture

```text
FE-4  The Lattice↔Chorais boundary (XE-1: an authority
      boundary) participates in federation under the SAME
      model with no special regime:

      - The estates are the parties; their registries,
        collections and composed spaces are surfaces;
      - Cross-estate taxonomy assignment (XE-2) is a
        recorded cross-estate governance instrument — an
        instrument in the CB-4 set, already attributed, and
        fully compatible with federation participation;
      - Cross-estate registry relationships (XE-4) cross as
        FP-3 ledger items; no super-registry, no authority
        sub-lattice (XE-4 prohibition reaffirmed);
      - Interoperability REALISATION remains F:13 (XE-4
        route unchanged).
```

*Citation: `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` §4 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §5 RF-12-6-12 ("the Lattice↔Chorais case requires no special federation regime").*

### 4.7 Trust and Governance Alignment (FT-1..FT-4; trust-object mapping M-1..M-4)

#### FT-1 — The Role of Trust Alignment

```text
FT-1  GOVERNANCE ALIGNMENT IS THE STRUCTURAL PRECONDITION
      OF FEDERATED CAPABILITY. Determined:

      (1) Governance Alignment = the recorded structural
          relationship between two governance models
          (ADR-0134, ratified) — identity, parties, level
          (0–3), basis (equivalence | mapping | negotiation),
          typed scoped directed mappings, agreement
          reference, lineage, status. Consumed unchanged as
          instrument I-6.

      (2) ROLE: alignment is GATE G-2 of the participation
          model (FP-2). It determines WHETHER federated
          capability may be discussed at all between two
          domains — Level 0 denies everything (no exchange,
          no federation, no subscription) — and at what
          mapped depth. It never determines outcomes,
          acceptance, visibility or trust.

      (3) ALIGNMENT IS NOT MERGER (ADR-0134): a Level 2
          mapping is held by each party; there is no
          canonical joint record; mappings are declarations
          relating model elements, never a unification of
          governance, meaning or authority.

      (4) ALIGNMENT IS NOT AUTHORITY: no alignment level
          creates, widens, narrows or transfers any
          authority; the six authority classes remain
          closed (ADR-0124 lineage); "alignment and trust
          remain independent inputs" — Level 1 equivalence
          never automatically implies trust equivalence.

      (5) ALIGNMENT RECORDS CROSS AS EVIDENCE ONLY (AB-2
          R-7): an alignment record held by party A about
          the A–B relationship crosses as read-only weighed
          evidence; party B evaluates it locally at use;
          B's record is B's own act (per-party records, no
          canonical joint record).
```

*Citation: `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 RF-12-6-13 ("Governance Alignment is the structural prerequisite for federated capability").*

#### FT-2 — The Two Trust Vocabularies, Mapped by Trust Object (C-10 disposition)

```text
FT-2  THE C-10 TRUST-OBJECT MAPPING IS DETERMINED. The two
      ratified trust vocabularies are PARALLEL and
      NON-INTERCHANGEABLE, distinguished BY TRUST OBJECT —
      and every F:12 record shall name the plane whenever
      "trust" is used:

      VOCABULARY A — FABRIC-PLANE TRUST (ADR-0134; I-4)
        Trust object: an independent fabric's reliability
        in governed cooperation (capability confidence
        toward another fabric).
        Record class: Trust Posture Record (holder, subject,
        level, confidence, basis, lineage, status).
        Evaluation points: exchange admission, response
        detail, federation behaviour, import weighting.
        Failure classes: stale-posture evaluation,
        symmetric inference, transitive inference (all
        prohibited evaluation failures).
        Adjacency: mesh-participation adjacent (C-10
        registration); gates federated capability.

      VOCABULARY B — REGISTRY-PLANE TRUST (ADR-0157; I-5)
        Trust object: whether an authority claim may be
        accepted (Layer A) and whether a capability may be
        exercised (Layer B) at registry scope.
        Record class: no posture record adopted — trust is
        a LOCAL, use-context evaluation posture producing
        Accepted/Refused conditions, not records; informed
        by the six-element provenance chain, never derived
        mechanically from it.
        Evaluation point: the Layer A gate at a boundary;
        Layer B remains INV-2-owned, local, sovereign,
        independent of federation arrangements.
        Failure classes: FF-3/FF-8/FF-9/FF-10.
        Adjacency: federation-adjacent (C-10 registration);
        gates acceptance of authority claims.

      THE MAPPING DISCIPLINE (binding on :12:6, :12:7 and
      all subsequent F:12 records):

      M-1  Name the plane: "fabric trust" (Vocabulary A) or
           "registry trust" (Vocabulary B). The bare word
           "trust" in a determination without plane
           qualification is a discipline violation (mirrors
           AD-12-1-R5 for "topology").

      M-2  Never merge: no unified trust doctrine, scale,
           gradation or pseudo-record spanning both
           vocabularies is created or assumed (F12-CR-8
           danger honoured; ADR-0157 explicitly adopts no
           trust-level scale; ADR-0134's five-level
           taxonomy is Vocabulary-A-scoped).

      M-3  Map by trust object, never by vocabulary
           borrowing: a fabric-plane posture may be INPUT
           EVIDENCE to a registry-plane Layer A evaluation
           (and vice versa) only as read-only weighed
           evidence under the carriage rules — never as a
           verdict, never as a substitute for local
           evaluation ("provenance is evidence, never
           obedience").

      M-4  Each vocabulary keeps its own: record classes,
           evaluation points, failure classes, and taxonomies.
           Cross-vocabulary equivalence claims are void.

      The mapping is PLANE-INDEPENDENT: it tells every
      downstream unit (including :12:7, whose trust
      postures Vocabulary A serves) HOW to speak about
      trust. No residual DETERMINATION work remains; the
      :12:7 role is application, not determination (d5 §2).
```

*Citation: `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 RF-12-6-14 ("The trust-object mapping is complete").*

#### M-1..M-4 — Trust-Object Mapping Discipline (binding determination)

Verbatim extract of the mapping discipline from FT-2, made binding by authority determination:

```text
M-1  Name the Plane
M-2  Never Merge
M-3  Map by Trust Object
M-4  Preserve Vocabulary Separation.
```

Full text of each rule as quoted verbatim above at FT-2 (M-1: name the plane — "fabric trust" (Vocabulary A) or "registry trust" (Vocabulary B); the bare word "trust" without plane qualification is a discipline violation. M-2: never merge — no unified trust doctrine, scale, gradation or pseudo-record spanning both vocabularies is created or assumed. M-3: map by trust object, never by vocabulary borrowing — cross-vocabulary posture may be input evidence only as read-only weighed evidence under the carriage rules; never as a verdict, never a substitute for local evaluation. M-4: each vocabulary keeps its own record classes, evaluation points, failure classes and taxonomies; cross-vocabulary equivalence claims are void).

*Citation: `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §2 (FT-2 mapping discipline, verbatim) — made binding by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 AD-12-6-R3 ("C-10 RESOLVED-BY-TRUST-OBJECT-MAPPING. The following become binding: M-1 Name the Plane, M-2 Never Merge, M-3 Map by Trust Object, M-4 Preserve Vocabulary Separation").*

#### FT-3 — Trust Alignment at the Federation Plane

```text
FT-3  FEDERATION TRUST POSTURE (Vocabulary A applied):

      (1) A Trust Posture Record is I-4: held by ONE fabric
          about another; agreement-anchored; evolved ONLY
          through governed events (Established, Reassessed,
          Adjusted, Suspended, Terminated — no silent drift,
          no elapsed-time decay, no observation-derived
          adjustment); NOT TRANSITIVE (A→B and B→C never
          imply A→C).

      (2) ROLE AT THE FEDERATION PLANE: trust EXTENDS
          CAPABILITY and never confers access (D-10
          conjunctive asymmetry: the trust gate extends;
          the visibility evaluation admits; both required;
          neither substitutes).

      (3) BRIDGE CASE: the four-leg posture graph (A→bridge,
          bridge→A, B→bridge, bridge→B) — every leg its own
          agreement anchor, its own posture record, its own
          evaluation at use, its own event history; no
          bridge-wide aggregate exists; transitive inference
          through a bridge is the named prohibited
          evaluation failure (ADR-0135).

      (4) TR-10 STATEMENT (Priority Item, AD-12-0-R7 — the
          four-part test at the federation/trust plane):
          WHERE AUTHORITY DOES NOT LIVE — in trust postures,
          alignment records, provenance, federation
          instruments, bridges, families, registries or the
          federation plane itself.
          WHERE AUTHORITY DOES LIVE — in each Authority
          Domain (DT-2); specifically: declaration of
          postures and alignments (each holder's recorded
          act), Layer A acceptance/refusal (evaluating
          domain), visibility admission (source domain).
          WHAT AUTHORITY IS EXERCISED — declaration,
          evaluation, acceptance/refusal, admission — each
          attributed to its declaring domain (AD-12-5-R1
          attribution extended: every federation instrument
          — Federation Agreement, alignment record, trust
          posture record, posture declaration — names its
          declaring Authority Domain; unattributed = VOID).
          WHAT AUTHORITY IS PROHIBITED — transfer, widening,
          aggregation, harmonisation, delegation of the
          prohibited set, and any new authority source
          (REG-10 continuity).
```

*Citation: `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 RF-12-6-15 ("The trust and alignment posture remains locally evaluated and non-transitive").*

#### FT-4 — Governance Model Consumption

> "The Governance Model (F:7, discovery draft) is consumed by reference and never ratified herein. What :12:6 adopts at the determination layer is exactly what the ratified corpus already carries: governance determines acceptance rather than content; delegation is a permission, not a collaboration or federation capability (AB-5); role/permission/RBAC/workflow/policy mechanics remain GOV-owned (F7-OQ1..OQ5 → GOV); cross-lattice/cross-mesh governance authority (F7-FC3/FC5) remains deferred — and nothing in :12:6 presumes it."

*Citation: `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §4 (quoted verbatim) — accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 RF-12-6-16 ("Governance mechanics remain GOV-owned").*

## 5. Superseded Sources

Legacy federation-readiness doctrine is reconciled against the determined collaboration/federation doctrine; it is mapped, not overwritten. No legacy file has been edited by this ADR.

| Legacy source | Relationship to this ADR | Pointer |
|---|---|---|
| ADR-0008 (`docs/adr/0008-federation-readiness-contract.md`, Proposed; "Contract only; implementation deferred to X.7") | **Reconciled, not superseded.** Its readiness-contract posture predates the determined doctrine; under FD-3/AD-12-6-R1 the governing admission discipline is the FED-4 engagement test (an authority boundary crossed under a recorded instrument), not readiness-by-contract. Multi-source registry support mechanics remain implementation-class; its instruments map onto the CB-4 set (I-1..I-8) and the FP-2 gates. Legacy statements that could be read as authority-bearing federation mechanics are constrained by FP-3 (Crossing Ledger) and AB-3 (never-transfer set). | `docs/adr/0008-federation-readiness-contract.md` §Decision |
| ADR-0046 (`docs/adr/0046-federation-readiness-contract.md`) | **Already superseded** (archive ADR, consolidated into ADR-0008 during reintegration). Its content inherits the ADR-0008 reconciliation above; no further disposition here. | `docs/adr/0046-federation-readiness-contract.md` (header note) |
| ADR-0130 (`docs/adr/ADR-0130-federated-discovery-exchange-model.md`, ratified) | **Consumed unchanged; reconciled.** Federated Discovery Exchange is confirmed as a boundary-composed concern, a mechanism-class family within federation, not federation itself (FE-1); its boundary discipline XB-1..XB-6 governs every federated exchange. | FE-1 (this ADR §4.6); `B/ECOS-F-12-6-d3-exchange-and-registry-federation-analysis.md` §1 |
| ADR-0134 (`docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md`, ratified) | **Consumed unchanged; reconciled.** Federation Trust (Vocabulary A) and Governance Alignment are consumed as I-4 and I-6; Level 0 default-deny feeds the Alignment Gate G-2. Its trust vocabulary is now plane-qualified by the binding M-1..M-4 discipline. | FT-1, FT-2, M-1..M-4 (this ADR §4.7); `B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §1..§2 |
| ADR-0135 (`docs/adr/ADR-0135-bridge-lattice-pattern.md`, ratified) | **Consumed unchanged; reconciled.** The Bridge Lattice is a venue, not a participant (FP-1); four-leg per-leg posture records with no bridge-wide aggregate and no transitive inference (FT-3 (3)); stewardship never ripens into ownership or authority (XE-3 (4)). | FP-1, FT-3, XE-3 (this ADR §4.3, §4.5, §4.7); `B/ECOS-F-12-6-d2-federation-participation-model.md` §1 |
| ADR-0155 (`docs/adr/ADR-0155-federation-architecture-model.md`, Accepted/Ratified) | **Consumed and confirmed; not reopened.** The ratified federation definition and never-transfer triad are quoted and confirmed verbatim at FD-1; FED-1/FED-4 participation and engagement tests govern admission (FP-1, FD-3, AD-12-6-R1). What this ADR adds is only the F:12 determination layer ADR-0155's own routing anticipated. | FD-1, FD-3 (this ADR §4.4); `B/ECOS-F-12-6-d1-federation-definition.md` §1, §5 |
| F:12 deliverables (the seven `B/ECOS-F-12-5-*.md`, `B/ECOS-F-12-6-*.md` files listed in §3) | **Promoted into this ADR.** The deliverables remain the originating accepted records; this ADR is their convergence publication in the promoted corpus. | §3, §4 (this ADR) |

## 6. Authority Axis

The four-part authority axis, answered verbatim or quote-with-citation from the promoted determinations. Federation may not introduce a new authority source.

**Where authority does not live.**
Verbatim, FD-1 authority statement (`B/ECOS-F-12-6-d1-federation-definition.md` §1): "authority does NOT live in federation, in the federation relationship, in any federation instrument, or in any participant's participation posture". Verbatim, CB-1 authority statement (`B/ECOS-F-12-5-d1-collaboration-boundary-model.md` §1): "where authority does not live — in the collaboration boundary, which is a descriptive plane over authority boundaries and holds none." Verbatim, AB-1 authority statement (`B/ECOS-F-12-5-d2-authority-boundary-analysis.md` §1): "where authority does not live — in instruments, receivers, bridges, families, collections, spaces or registries." Verbatim, FT-3 (4) (`B/ECOS-F-12-6-d4-trust-and-governance-alignment-analysis.md` §3): "WHERE AUTHORITY DOES NOT LIVE — in trust postures, alignment records, provenance, federation instruments, bridges, families, registries or the federation plane itself."

**Where authority does live.**
Verbatim, CB-1 authority statement: "Where authority does live — in the Authority Domains on each side, through recorded acts." Verbatim, FD-1 authority statement: "authority lives exactly where it lived before the crossing — in each Authority Domain (DT-2, N-1)". Verbatim, FT-3 (4): "WHERE AUTHORITY DOES LIVE — in each Authority Domain (DT-2); specifically: declaration of postures and alignments (each holder's recorded act), Layer A acceptance/refusal (evaluating domain), visibility admission (source domain)." AB-1 (L-1..L-7) is the collaboration-layer positive inventory of which authority remains local.

**What authority is exercised.**
Verbatim, AB-1 authority statement: "What is exercised — admission, definition, arbitration, evaluation, acceptance, by the domain that holds each." Verbatim, FD-1 authority statement: "the authority exercised in any federation interaction is each declaring domain's own recorded authority (AD-12-5-R1 attribution)". Verbatim, FT-3 (4): "WHAT AUTHORITY IS EXERCISED — declaration, evaluation, acceptance/refusal, admission — each attributed to its declaring domain (AD-12-5-R1 attribution extended: every federation instrument — Federation Agreement, alignment record, trust posture record, posture declaration — names its declaring Authority Domain; unattributed = VOID)."

**What authority is prohibited.**
Verbatim, AB-1 authority statement: "What is prohibited — any instrument transferring, inheriting or implying L-1..L-7 across a boundary." Verbatim, FD-1 authority statement: "authority is prohibited from transferring, widening (P-2 scope non-widening), aggregating or originating at the federation plane (REG-10 continuity: no new authority surface)." Verbatim, FT-3 (4): "WHAT AUTHORITY IS PROHIBITED — transfer, widening, aggregation, harmonisation, delegation of the prohibited set, and any new authority source (REG-10 continuity)." AD-12-5-R1 (`B/AUTHORITY-ECOS-F-12-5-REVIEW-01.md` §4): "An unattributed instrument is architecturally void."

## 7. Non-Responsibilities

- **Collaboration ≠ federation.** CB-3 (accepted RF-12-5-5): "Collaboration is distinguished from: Federation, Topology, Trust, Visibility, Mechanism." CB-5: collaboration can occur without federation. FD-2 (accepted RF-12-6-4): federation is "NOT COLLABORATION — collaboration without federation is determined (CB-5); federation is one instrument family within the collaboration plane (d1 §1), not the definition of cross-boundary interaction." FE-1: "EXCHANGE ≠ FEDERATION".
- **No mesh doctrine.** FD-2: "NOT MESH — mesh semantics are :12:7's subject (C-3 reserved); federation and mesh are distinct planes … what mesh IS remains undetermined here." FP-4: MeshPreferred/MeshRequired "name MESH semantics; the mesh plane is undetermined (:12:7)"; only their federation-plane component is determined. Mesh determination consumes this estate per AUTHORITY-ECOS-F-12-6-REVIEW-01 §10 SD-12-6-R2/R3 and is prohibited from reopening collaboration or federation.
- **Delegation is not a collaboration capability.** AB-5 (accepted RF-12-5-12): delegation is a governance permission (Governance Model F:7.5), appears only as the answerable delegation-context element of provenance carriage; the prohibited delegation set (AB-3 N-7) holds across every boundary kind; no new delegation surface is created. FT-4: "delegation is a permission, not a collaboration or federation capability."
- **Realisation remains future work.** XE-4: "Interoperability REALISATION (mechanisms, transports, protocol work) is realisation, not architecture, and routes to F:13." FE-2 (3): "Realisation-class questions (envelopes, transports, candidate protocols) remain F:13/future-ADR subjects." FE-1: "transport, envelope and serialisation remain undetermined and implementation-class … no format adopted or recommended herein." FT-4: role/permission/RBAC/workflow/policy mechanics remain GOV-owned.
- **Declaration mechanics residual.** AB-4 (3)/AB-5 (4): who may declare an instrument and how mandates are recorded and verified remain a GOV-owned mechanics concern (with a mesh-plane dimension routed to :12:7); this ADR settles attribution (AD-12-5-R1), not declaration mechanics.

## 8. Successor Direction

- **Mesh determination (:12:7).** Per AUTHORITY-ECOS-F-12-6-REVIEW-01 §10 SD-12-6-R2, mesh determination shall explicitly consume FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4 (plus TR-2, TR-10, AC-1, C-3); SD-12-6-R3 prohibits the mesh work unit from reopening topology, registry architecture, addressability, discovery, collaboration or federation — "Those are now determined." Where no authority boundary is crossed, remaining semantics are mesh-plane semantics and belong to :12:7 (FD-3).
- **Trust-object mapping application.** FT-2: "The mapping is PLANE-INDEPENDENT: it tells every downstream unit (including :12:7 …) HOW to speak about trust. No residual DETERMINATION work remains; the :12:7 role is application, not determination."
- **GOV residuals.** Mandate/declaration mechanics (AB-4 (3), AB-5 (4), REG-12 lineage, AD-12-4-R9) and role/permission/policy mechanics (FT-4, F7-OQ1..OQ5) remain GOV-owned. Cross-estate delegation capability, if ever proposed, is a fenced GOV/F:13 question (AB-5 (3)).
- **F:13 realisation.** Interoperability realisation (XE-4), cross-registry discovery realisation-class questions (FE-2 (3)), and exchange transports/formats (FE-1) route to F:13/future ADRs. RegistryHub federation remains a deferred future concern (FE-2 (4)).
- **Convergence programme.** Ratification of this ADR occurs at AUTHORITY-ADR-CONVERGENCE-REVIEW-01; successor convergence ADRs within the ADR-0145..ADR-0150 reservation (AUTHORITY-ADR-NUMBERING-RECONCILIATION-01, AD-NR-2) consume this record by reference.

## 9. Acceptance Criteria Self-Check

| Criterion | Result | Evidence |
|---|---|---|
| AC-CONV-04-1 — Collaboration model promoted | **Satisfied.** | CB-1..CB-7 promoted verbatim in §4.1 (source: `B/ECOS-F-12-5-d1-collaboration-boundary-model.md`; accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 RF-12-5-3..RF-12-5-7, RF-12-5-6 confirming I-1..I-8 as "the governing collaboration model"). |
| AC-CONV-04-2 — Federation model promoted | **Satisfied.** | FD-1..FD-4 and FP-1..FP-5 promoted verbatim in §4.4..§4.5 (sources: `B/ECOS-F-12-6-d1-federation-definition.md`, `B/ECOS-F-12-6-d2-federation-participation-model.md`; accepted by AUTHORITY-ECOS-F-12-6-REVIEW-01 RF-12-6-3..RF-12-6-9, AD-12-6-R9 "The Federation estate is accepted"). |
| AC-CONV-04-3 — Instrument doctrine promoted | **Satisfied.** | CB-4 instrument set I-1..I-8 with the SC-12-5-6 compliance model promoted verbatim (§4.1); the instrument-attribution doctrine promoted verbatim as AD-12-5-R1 ("Every Collaboration Instrument must identify its Declaring Authority Domain. An unattributed instrument is architecturally void") with AB-4 (1) determination grounds (§4.2). |
| AC-CONV-04-4 — Authority-boundary doctrine promoted | **Satisfied.** | AB-1..AB-5 with inventories L-1..L-7, R-1..R-7, N-1..N-7 promoted verbatim (§4.2); XE-1..XE-5 cross-estate posture promoted verbatim (§4.3); boundary-crossing determination promoted verbatim as AD-12-6-R1 (§4.4). |
| AC-CONV-04-5 — Trust-object mapping promoted | **Satisfied.** | FT-1..FT-4 promoted verbatim (§4.7); the binding mapping discipline M-1..M-4 promoted verbatim (§4.7, "M-1..M-4"), made binding by AUTHORITY-ECOS-F-12-6-REVIEW-01 §6 AD-12-6-R3 (C-10 RESOLVED-BY-TRUST-OBJECT-MAPPING). |
| AC-CONV-04-6 — Legacy federation-readiness doctrine reconciled | **Satisfied.** | §5 Superseded Sources maps ADR-0008 and ADR-0046 (readiness-contract posture reconciled against FD-3/AD-12-6-R1 admission discipline; not overwritten) and ADR-0130, ADR-0134, ADR-0135, ADR-0155 (ratified doctrine consumed unchanged and confirmed, never reopened). No legacy file edited. |
| AC-CONV-04-7 — No new doctrine introduced | **Satisfied.** | Every determination in §4 is verbatim source text or a verbatim quote with citation to its deliverable section and accepting review-act finding (§4 citations, one per determination). §6 quotes the four-part authority axis verbatim from the promoted determinations; §7 and §8 are pointers and routes already recorded in the sources. No new doctrine, terminology, architecture, authority surface or construct appears in this record. |
