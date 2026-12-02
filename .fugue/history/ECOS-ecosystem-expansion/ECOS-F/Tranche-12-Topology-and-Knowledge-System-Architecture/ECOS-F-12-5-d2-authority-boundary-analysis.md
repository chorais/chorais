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
