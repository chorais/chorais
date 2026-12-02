# ECOS-F-12-3-d5 — Authority and Addressability Analysis

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to the C-7 disposition herein).
**Consumes:** C-7 (contradiction register, :12:0-d1 §C-7), TR-10 (Priority Review Item, AD-12-0-R7), TR-13, C-6 (via d1 AM-7), DT-1..DT-7, TD-1..TD-7R; ADR-0151 (ratified; D-2, D-5, D-7, IP-5/IP-6), ADR-0152 (ratified; D-D, D-G, D-J), ADR-0142 D-4 (reservation), ADR-0130 (D-1, D-5), PSU-004, PSU-007.10, F10-OQ1 / F10-FC8, IA-02/IA-03 (candidate grade), RIA-10.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** this deliverable is the tranche's dedicated authority-axis analysis for the addressing and discovery layers; every section carries explicit where-authority-lives / where-authority-does-not-live statements.

---

## 1. Authority Implications of Addressing (AA-1 — answers AQ-11)

```text
AA-1  ADDRESSING IMPLIES NO AUTHORITY beyond designation-by-
      reference.

      - An identity confers no authority (ADR-0151 D-2: ownership
        never enters identity; ownership confers no authority).
      - A locator's ONLY authority-bearing component is the
        authority DESIGNATION, which references authority and
        never grants it (ADR-0152 D-D standing boundary; d1
        AM-4). "Addressing never transfers authority or trust;
        designations reference authority, never confer it."
      - Namespace delegation is an AUTHORITY ACT — a governance
        instrument recorded in lineage/provenance — never
        implied by namespace syntax (RIA-10 confirmed; ADR-0152
        D-G). A hierarchical namespace string delegates nothing
        to its apparent parents.
      - Absent designation, a locator resolves locally only; a
        locally designated locator addressing a non-local
        resource is an authority-boundary violation, fail-closed
        (ADR-0152 D-D).

      Standing boundaries (ADR-0152) are therefore REAFFIRMED as
      the :12:3 authority posture for the address plane. :12:3
      CREATES NO NEW AUTHORITY.
```

**Authority statement (TR-10):** where authority does not live: in identities, references, locators, addresses, scheme vocabularies, namespace paths or space names. Where authority does live: in authority domains via recorded acts; at the address plane, only through explicit designation (reference to authority) and explicit authority acts (delegation).

## 2. Authority Implications of Discovery (AA-2 — answers AQ-12)

```text
AA-2  DISCOVERY IMPLIES NO AUTHORITY.

      - Discovery cannot self-authorise: widening candidate
        SOURCES never widens authority SCOPE (ADR-0152 D-5;
        d2 DM-1 Step 5/DM-3).
      - An exchange relationship never automatically grants
        visibility, and connectivity never implies a relationship
        (ADR-0130 D-1); visibility grants remain recorded
        governance decisions (d2 DM-10).
      - Discovery expressions carry no designation semantics;
        designation enters only at the resolution handoff
        (ADR-0152 D-J; d2 DM-5).
      - Discovery scopes bind evaluation, not authority (d2
        DM-6).

      :12:3 CREATES NO NEW AUTHORITY through discovery
      determinations.
```

**Authority statement (TR-10):** where authority does not live: in discovery expressions, candidate sets, scopes, ranking, exchange connectivity or provenance chains. Where authority does live: in authority domains via recorded acts; discovery is a governed evaluation surface that consults authority downstream.

## 3. Identity-Issuance Posture (AA-3 — answers AQ-13)

```text
AA-3  The estate DOES provide sufficient information to answer
      the ISSUANCE POSTURE — but only its apophatic half; the
      positive mechanics are DEFERRED by standing authority
      instruments.

      DETERMINED (negative/attribution posture):

      - IDENTITY EXISTS BY DECLARATION; NO ISSUER IS
        ARCHITECTURALLY REQUIRED (ADR-0151 D-5, ratified):
        "Identity exists by declaration; no issuer is
        architecturally required ... issuance/reservation/
        allocation out of scope ... must preserve IP-5 (locally
        generatable) and IP-6 (centrally unallocated), enter only
        by separate authority act."
      - Identity never crosses federation boundaries; "Visibility
        may federate while authority remains local" (ADR-0151
        D-7).

      DEFERRED (positive mechanics):

      - WHO issues identities, and by what mechanism, remains
        deferred by the standing instruments: ADR-0151 D-5 (out
        of scope), F10-OQ1 / F10-FC8 (F:10 open question and
        finding), and the TR-10 cataphatic gap. The positive
        question routes forward: recorded deferrals to :12:8
        (Lattice 1.0 Completeness) for alignment, with the
        positive-attribution doctrine owned by GOV — no :12:3
        determination is made and none is permitted by the
        commission restrictions.
```

**Authority statement (TR-10):** where authority does not live: in identity tuples and in the act of declaration itself (declaration creates no authority). Where authority does live: in authority domains via recorded acts; any future issuance/reservation/allocation mechanism can enter only by separate authority act (ADR-0151 D-5 posture).

## 4. C-7 Disposition — Issuance Reserved vs Required (AA-4 — answers AC-12-3-4)

```text
AA-4  C-7 (issuance reserved vs issuance required) — disposition:
      RESOLVED-BY-RECONCILIATION.

      - The :12:0 classification for C-7 was T-4 (lifecycle
        difference), provisional, with a T-1 residual (true
        contradiction) to be confirmed or dissolved by locating
        a later ratified reconciliation record.

      - THE RECONCILIATION RECORD IS LOCATED: ADR-0151 D-5
        (ratified) is the later ratified instrument that
        reconciles the two positions:

          ADR-0142 D-4 RESERVATION ("issuance out of scope")
          and PSU-004's EXISTENCE REQUIREMENT (an identity
          system must exist) are both honoured: identity
          EXISTS — by declaration, with no issuer
          architecturally required, preserving IP-5/IP-6 —
          while issuance/reservation/allocation MECHANICS are
          reserved out of architectural scope, enterable only
          by separate authority act.

      - The reservation is thereby NARROWED, not overturned:
        ADR-0142 D-4's reservation is confirmed for mechanics;
        the existence posture is determined by ADR-0151 D-5.

      - RESIDUAL: the positive question (who issues, by what
        mechanism) is RECORDED, NOT DISSOLVED — it routes to
        GOV / F10-OQ1 and stands as the TR-10 cataphatic gap.
        TR-10 is NOT closed by this disposition.

      :12:0 classification confirmed: T-4 primary; the T-1
      residual dissolves to a recorded deferral (a scoped open
      question, not a contradiction between ratified
      instruments).
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure as RESOLVED-BY-RECONCILIATION.

**Authority statement (TR-10):** where authority does not live: in identity existence-by-declaration and identity tuples. Where authority does live: in authority domains via recorded acts; any issuance mechanic requires a future recorded authority act (ADR-0151 D-5 entry condition).

## 5. TR-10 Addressability-Layer Disposition (AA-5 — answers AC-12-3-7)

```text
AA-5  TR-10 (Positive Authority Attribution Gap — Priority Review
      Item, AD-12-0-R7) receives its :12:3 ADDRESSABILITY-LAYER
      disposition. The gap is narrowed at this layer; it is NOT
      closed (the positive-attribution doctrine remains GOV/GOV-
      owned work).

      WHERE AUTHORITY DOES NOT LIVE (addressability and
      discovery layers — determined):

      - identity tuples {namespace, name, version}
      - references and their renderings
      - locators and addresses (including depth and naming)
      - addressable-space composition elements (designation-
        anchored paths, Fabric Scope context, namespace syntax)
      - discovery expressions, scopes, candidate sets, ranking
      - analytics observations (ADR-0131-class derivatives)
      - verification states (weak references)

      WHERE AUTHORITY DOES LIVE (addressability and discovery
      layers — determined):

      - in AUTHORITY DOMAINS, via RECORDED ACTS (DT-1/DT-2
        posture); :12:3 adds no new authority locus;
      - at the address plane, ONLY VIA EXPLICIT DESIGNATION —
        a reference to authority, never a grant (ADR-0152 D-D) —
        and via EXPLICIT AUTHORITY ACTS (namespace delegation,
        RIA-10 / ADR-0152 D-G);
      - at the discovery plane, ONLY VIA RECORDED GOVERNANCE
        DECISIONS — visibility grants, exchange relationships
        and participation (ADR-0130 D-1/D-5) — never via
        connectivity, reach or provenance.

      POSITIVE ATTRIBUTION STATUS AT THIS LAYER:

      - designation semantics: RATIFIED (ADR-0152);
      - issuance mechanics: UNDEFINED — DEFERRED (AA-3/AA-4;
        GOV / F10-OQ1; recorded, not dissolved);
      - every :12:3 determination states both halves of this
        posture (executed throughout d1..d5).

      TR-10 remains OPEN as a tranche-level tension, owned by
      :12:5 and :12:7 for their layers, with the positive-
      attribution doctrine owned by GOV.
```

**Authority statement:** this section IS the TR-10 statement for the addressing and discovery layers; it is binding on the interpretation of d1..d4.

## 6. Cross-Reference: C-6 (AA-6)

```text
AA-6  C-6 (identity posture: opaque vs ownership-in-address) is
      dispositioned at d1 AM-7 (RESOLVED — identity remains
      opaque and location-independent; ownership participates in
      addressing only as the L3 authority designation). This
      record adopts AM-7 without modification; the AA-1
      designation boundary and AM-7 are the same standing
      boundary seen from the authority and identity sides
      respectively.
```

**Authority statement:** as d1 AM-7 — identity and address syntax never carry authority; authority lives in authority domains.

---

## 7. Inputs Consumed and Grade Notes

- **Governing determinations:** C-6 (via d1 AM-7), C-7, C-8 (via d4 VG-3), TR-10, TR-13, DT-1..DT-7, TD-1..TD-7R, RIA-10.
- **Ratified:** ADR-0151 (D-2, D-5, D-7; IP-5/IP-6), ADR-0152 (D-D, D-G, D-J), ADR-0130 (D-1, D-5), ADR-0142 D-4 (reservation, narrowed), PSU-004 (ratified platform decision), PSU-007.10.
- **Prior-estate instruments:** F10-OQ1 / F10-FC8 (F:10 open question and finding — recorded deferrals), :12:0-d1 §C-7 classification (T-4 primary / T-1 residual).
- **Candidate-grade (consumed, not doctrine):** IA-02, IA-03 (reference and resolution semantics).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — AA-5 is the layer's consolidated TR-10 disposition; AA-1..AA-4 and AA-6 each carry statements.

## 8. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs, the governing determination instruments and the prior-estate deferral instruments cited above; candidate-grade items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
