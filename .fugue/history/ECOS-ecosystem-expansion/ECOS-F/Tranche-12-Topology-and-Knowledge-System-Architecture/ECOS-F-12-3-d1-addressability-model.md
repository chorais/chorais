# ECOS-F-12-3-d1 — Addressability Model

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to all contradiction dispositions herein).
**Consumes:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, AS-1..AS-4, AD-12-2-R1..R3/R9; ADR-0151, ADR-0152 (D-A..D-K), IA-02, IA-03 (candidate grade); RIA-03/04/05/07/08/10 baselines; W-1.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.

---

## 1. Addressability Layer Model (AM-1)

```text
AM-1  The four-layer addressability model (ADR-0152 D-A) is the
      addressability architecture of Lattice 1.0:

      L1  IDENTITY (architectural)
          namespace/name@version — ratified and fixed by ADR-0151.
          The sole semantic conformance target.

      L2  REFERENCE (architectural)
          The deterministic, persistable expression of identity in
          context. Resolves to zero or one artefact. Admits
          context-dependent renderings, including the classified
          reference rendering (ADR-0152 D-B). Rendering diversity is
          permitted; semantic equivalence is mandatory.

      L3  LOCATOR (architectural)
          The operational construct that says where/how an identity is
          currently reachable: reference-class routing + authority
          designation + identity path + optional operational context.
          Operational and mutable by nature; never persisted where
          deterministic references are required.

      L4  DISCOVERY EXPRESSION (discovery-layer construct)
          Query/filter/expansion forms evaluated to 0..n candidates.
          Owned by the discovery layer; never persisted as references;
          never embedded in locators as identity.
```

Basis: ADR-0152 D-A (ratified, adopted verbatim at architecture grade); ADR-0151 D-1..D-8 (ratified); IA-02 §1.2 ("Identity ≠ Locator ≠ Discovery Expression"; "References identify. Locators locate. Discovery Expressions discover."); IA-03 §1.1 (Record → Reference → Address → Discovery Expression; "not interchangeable"). The candidate-grade IA contracts and the ratified ADR-0152 present the same layer discipline; the ratified instrument governs where wording differs.

**Authority statement (TR-10):** no layer carries authority. Identity confers no authority (ADR-0151 D-2). Locators reference authority by designation, never confer it (ADR-0152 D-D standing boundary). Authority lives solely in authority domains via recorded governance acts.

## 2. What an Address Is (AM-2 — answers AQ-1, RG-12-3-A)

```text
AM-2  An ADDRESS is a locator-plane (L3) construct: an operational,
      human-readable expression by which an identity is currently
      reachable.

      - An address is NOT authoritative (IA-03 §1.4).
      - An address requires resolution before becoming a deterministic
        Reference (IA-03 §1.4; ADR-0152 D-C: request/shorthand forms
        are resolution inputs rendered at L2, loud-failing).
      - An address is never persisted where deterministic references
        are required (IA-03 §3.4/§9.4; ADR-0152 D-A).
      - An address carries no semantic standing: never ownership,
        authority, trust, visibility, jurisdiction or meaning
        (DT-7: ADR-0142 D-4 Location is mechanism-plane and has none;
        ADR-0152 L3 carries only the authority DESIGNATION).
      - An address may change without affecting the validity of a
        Reference that identifies the same artefact (IA-02 §2.4).
```

The canonical persisted form in the architecture is the L2 Reference. "Address" and "Locator" are the same architectural plane seen from the lookup and the operational sides respectively; IA-03's Address (human-readable lookup) and ADR-0152's Locator (operational reachability construct) are unified at L3 under AM-2, with IA-03's "Address → Reference → Record" resolution chain retained as the operational sequence.

**Authority statement:** an address never implies authority except as designation-by-reference (see AM-4). Authority does not live in addresses.

## 3. Determinism-of-Intent Boundary (AM-3 — answers RG-12-3-B/C part)

```text
AM-3  The determinism-of-intent test (ADR-0152 D-I) governs
      classification of scheme-shaped forms:

      A form is a LOCATOR (or reference rendering) only when it is
      DETERMINISTIC IN INTENT — addresses zero-or-one identity under a
      designation.

      A wildcard-bearing scheme-shaped form is a DISCOVERY EXPRESSION
      regardless of its surface.

      Scheme-shaped syntax does not make a form a locator;
      determinism of intent does.

      The boundary is drawn BEFORE any discovery grammar is ratified,
      preventing grammar churn from becoming addressability churn.
```

Consequences: IA-03's wildcard notation (`*`, `**`) and IA-04's FROM patterns (`perspective://customer/*`, `assertion://**`, `chorais://personas/core/*`) are L4 discovery expressions, not addresses; IA-03's deterministic address forms (`perspective://finance`, `engram://security-review`) are L3 lookup constructs. RIA-07 (trichotomy with wildcard=discovery rule) is **confirmed** as the :12:3 confirmation baseline.

**Authority statement:** no authority follows from form classification. Discovery expressions widen candidate sources, never authority scope.

## 4. Authority Designation (AM-4 — answers AQ-11 partially, RG-12-3-B)

```text
AM-4  The authority designation is the locator's ONLY authority-bearing
      component, and it bears authority only as a REFERENCE:

      - The URI authority component designates the Authority Domain —
        "a reference to authority, never a grant" (ADR-0152 D-D).
      - Absent designation → local resolution context only.
      - A locally designated locator addressing a non-local resource is
        an authority-boundary violation — fail closed (ADR-0152 D-D).
      - Identity-first resolution procedure stands (D-D): parse scheme
        → extract designation → extract identity → consult authority →
        classify per D-H.
      - "A locator may not cross an authority boundary without explicit
        authority designation; absent designation = local resolution
        only." (ADR-0152 D-D)
```

RIA-10 is **confirmed**: delegation is an authority act (a governance instrument recorded in lineage/provenance), never implied by namespace syntax; a hierarchical namespace string delegates nothing to its apparent parents (ADR-0152 D-G). RIA-08 (layered resolution responsibility) is **confirmed** as the resolution-layer baseline.

**Authority statement:** where authority does not live: in locator grammar, scheme vocabulary, address depth or naming conventions. Where authority does live: in authority domains via recorded acts; at the address plane, only through explicit designation (reference) and explicit authority acts (delegation).

## 5. Locator Depth, Naming and Runtime-Boundary Discipline (AM-5 — dispositions W-1, RIA-04)

```text
AM-5  Locator depth and naming discipline:

      - Locator nesting/depth carries NO authority-class structure.
        Where depth appears, it is presentation-class and
        organisational only (N-5 nesting discipline; nested authority
        structure is expressed as "a topology node in a recorded
        nesting relation" in the authority-boundary sense, never as
        locator syntax). W-1 is DISPOSITIONED accordingly.
      - Runtime boundaries must never appear in identifiers as if
        structural (RIA-04 confirmed; IA-03 §4.2's node/sub-node
        resolution-space vocabulary is consumed as candidate-grade
        operational vocabulary, not as authority-boundary structure).
      - Namespace hierarchy is a KEY CONVENTION inside the namespace
        string; the registry need not understand namespace semantics;
        hierarchy traversal belongs to discovery, never to registry
        storage (ADR-0152 D-G; IA-03 §5.2/§5.4).
```

**Authority statement:** depth and naming encode nothing authoritative. Authority does not live in namespace strings (D-G).

## 6. Scheme Posture (AM-6)

```text
AM-6  No global locator grammar or scheme vocabulary is adopted by
      :12:3.

      - ADR-0152's ratification adopted "no specific global locator
        grammar"; scheme vocabularies and transport grammar are NOT
        fixed (D-D); scheme enumeration is adoption/alignment work.
      - Scheme families observed in the candidate-grade estate are
        consumed as implementation renderings only:
          - artefact-type schemes (perspective://, engram://,
            lens://, assertion:// — IA-03 §3.1, IA-04 §3.3);
          - registry/system schemes (chorais://, plugins:// — IA-04
            §3.2).
      - No scheme maps to an authority domain by syntax alone;
        authority enters the address only by designation (AM-4).
      - Version-selection remains deferred to ADR-RES-01 (ADR-0152
        deferral, untouched).
```

This determination deliberately leaves registry-side scheme/routing architecture to :12:4 (C-9 registry posture, RegistryHub boundary, family routing). IA-03's RegistryHub-as-Addressability-Boundary position and its resolution-strategy openness (`LocalOnly / LocalPreferred / MeshPreferred / MeshRequired`) are recorded as candidate-grade inputs to :12:4, not determined here.

**Authority statement:** scheme grammar confers nothing; registry architecture ownership is :12:4's.

## 7. C-6 Disposition — Identity Posture (AM-7 — answers AC-12-3-3)

```text
AM-7  C-6 (identity posture: opaque location-independent vs
      ownership-in-address) — disposition: RESOLVED.

      - Identity remains OPAQUE and LOCATION-INDEPENDENT: the declared
        tuple {namespace, name, version} never encodes location,
        ownership or authority (PSU-002/PSU-007.10 ratified;
        ADR-0151 D-2: "Ownership never enters identity"; D-3
        Declared-Tuple Stability Principle).
      - Ownership participates in addressing only as the L3 authority
        DESIGNATION — a reference to the authority domain, never an
        encoding of ownership into identity or address semantics
        (AM-4; ADR-0152 D-D standing boundary: "Addressing never
        transfers authority or trust; designations reference
        authority, never confer it").
      - RIA-05's ownership-in-address reading is NOT adopted as
        doctrine. The :12:0 classification (T-3 primary / T-6
        secondary) is confirmed: the ratified side was a strong
        constraint, not an equal doctrine to adjudicate; the
        design-space tension (T-6) dissolves through the
        designation-reference mechanism.
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure.

**Authority statement:** identity and address syntax never carry authority; authority lives in authority domains.

## 8. Identity–Reference–Locator–Discovery-Expression Relationship (AM-8 — answers AQ-2, RG-12-3-C part)

```text
AM-8  Relationship of the four concepts (all ratified or candidate-
      grade consistent):

      Identity (L1)    — what the thing is: {namespace, name, version};
                         immutable under the Declared-Tuple Stability
                         Principle; never crosses federation
                         boundaries; confers no authority (ADR-0151).
      Reference (L2)   — deterministic, persistable expression of
                         identity in context; resolves 0..1; may always
                         be converted into an address; the canonical
                         persisted form (IA-02/IA-03; ADR-0152 D-A).
      Locator (L3)     — where/how currently reachable; operational,
                         mutable; anchored on the authority designation;
                         no semantic standing; never persisted where
                         deterministic references are required.
      Discovery        — evaluated expansion form; 0..n candidates;
      Expression (L4)    never persisted as a reference; never embedded
                         in a locator; owned by the discovery layer.

      Conversion rules (IA-03 §3.4): Reference → Address always
      possible; Address → unique Reference may fail (loud, typed);
      resolution ambiguity fails closed (IA-03 §7.7).
      Failure classes: FR-CAN-1 only (ADR-0152 D-H) — no new classes.
```

The identity-issuance posture (who/what issues) is determined at d5 (AA-3/AA-4) — it is not an addressability-layer question beyond the opacity and tuple-fixity constraints applied here.

**Authority statement:** identity never confers authority; references and locators carry at most a designation that references authority; discovery expressions carry none.

---

## 9. Inputs Consumed and Grade Notes

- **Ratified:** ADR-0151 (Registry Identity Model, AD-ADR-ID-01-SUBMISSION-01); ADR-0152 (Registry Addressability Model, AD-ADR-ADDR-01-SUBMISSION-01, incl. D-A..D-K, standing boundaries, Fabric Scope Clarification).
- **Candidate-grade (consumed, not doctrine):** IA-02, IA-03 (implementation-architecture candidates; IA-03 O1/O2/O3 route to discovery-language work; O4/O5 route to IA-09 per ACA-07 D-6 — untouched); registry-identity-addressability pre-concern analysis (RIA baselines RIA-03/04/05/07/08/10).
- **Governing instruments:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, AS-1..AS-4, AD-12-2-R1..R3/R9, W-1, TR-10.

## 10. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs and governing determination instruments; candidate-grade estate items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
