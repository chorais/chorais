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
