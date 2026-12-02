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
