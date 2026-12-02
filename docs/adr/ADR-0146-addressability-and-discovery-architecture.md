# CONV-02: Addressability and Discovery Architecture

**ADR-0146**

**Status:** Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-5, 2026-12-02); published under AUTHORITY-ADR-CONVERGENCE-01 (convergence publication)
**Ratification:** AUTHORITY-ADR-CONVERGENCE-REVIEW-01 — RATIFIED (2026-12-02)
**Date:** 2026-12-02
**Category:** Architecture Convergence Doctrine — Addressability and Discovery
**Depends On:** ADR-0145 (Authority-Boundary Topology of Lattice 1.0 — convergence predecessor) · ADR-0125 Collection Model · ADR-0126 Discovery Model · ADR-0129 Distributed Discovery Model · ADR-0130 Federated Discovery Exchange Model · ADR-0131 Discovery Analytics Model · ADR-0133 Visibility Model · ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model
**Blocks:** None
**Commission:** AUTHORITY-ADR-CONVERGENCE-01
**Numbering:** ADR-0146 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2)

**Provenance:**
- Origin: authority-act (ECOS — ECOS-ecosystem-expansion)
- Source Refs:
  - AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — reserves ADR-0145..ADR-0150 (AD-NR-2)
  - AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions this ADR with acceptance criteria AC-CONV-02-1..7
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-3-REVIEW-01.md` — review act accepting the ECOS-F:12:3 addressability and discovery determination estate (COMPLETE, ACCEPTED)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-5-REVIEW-01.md` — review act accepting the ECOS-F:12:5 collaboration boundary estate, including the Addressable Knowledge Space non-elevation (AD-12-5-R2/R3/R4)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-3-d1-addressability-model.md` — AM-1..AM-8 (four-layer addressability model)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-3-d2-discovery-model-determination.md` — DM-1..DM-10 (discovery model)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` — AKS-1..AKS-6 (Addressable Knowledge Space assessment)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-3-d4-visibility-and-governance-analysis.md` — VG-1..VG-5 (governance → visibility → discovery chain)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-3-d5-authority-and-addressability-analysis.md` — AA-1..AA-6 (authority and addressability)
  - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` — E-1..E-3 (elevation-test execution; AKS non-elevation)

---

## 1. Purpose

This ADR is a **convergence publication** issued under commission
AUTHORITY-ADR-CONVERGENCE-01 (CONV-02 of the ECOS Architecture Convergence
programme, ADR-0145..ADR-0150 reserved by
AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 under AD-NR-2).

Its sole function is to promote, **verbatim**, the addressability and
discovery determinations accepted by
AUTHORITY-ECOS-F-12-3-REVIEW-01 (ECOS-F:12:3 — COMPLETE, ACCEPTED) and the
Addressable Knowledge Space non-elevation determinations accepted by
AUTHORITY-ECOS-F-12-5-REVIEW-01 (ECOS-F:12:5 — COMPLETE, ACCEPTED) from the
ECOS-F Tranche 12 history record into the promoted ADR corpus.

This record introduces **no new doctrine, terminology, architecture,
authority surface or construct**. Every determination below is either
verbatim text from an accepted F:12 deliverable or a short quote-with-citation
from an accepting review act. Where a determination ID could not be carried
verbatim, this record provides a pointer to its source deliverable section
and never paraphrases into new claims. Tranche ECOS-F:12 is CLOSED with work
units :12:1..:12:8 all COMPLETE and ACCEPTED; nothing here reopens it.

## 2. Authority Basis

- **Commission:** AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority,
  2026-12-02) commissions this ADR with acceptance criteria
  AC-CONV-02-1..AC-CONV-02-7.
- **Numbering:** ADR-0146 is reserved for CONV-02 by
  AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2), which reserved
  ADR-0145..ADR-0150 for the Architecture Convergence programme.
- **Substantive acceptance:** the promoted estate was accepted by
  AUTHORITY-ECOS-F-12-3-REVIEW-01 ("ECOS-F:12:3 COMPLETE ACCEPTED";
  RF-12-3-3..RF-12-3-17; AD-12-3-R1..AD-12-3-R19) and
  AUTHORITY-ECOS-F-12-5-REVIEW-01 ("ECOS-F:12:5 COMPLETE ACCEPTED";
  RF-12-5-13; AD-12-5-R2..AD-12-5-R5). The determinations were already
  effective upon those acts; this ADR publishes them, it does not create
  them.
- **Publication status:** this ADR was published Proposed and was **RATIFIED by
  AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-5, 2026-12-02)**. This record
  performs no authority act beyond commissioned publication; the architectural
  authority it publishes remains with the F:12 review acts.

## 3. Accepted Inputs

The determination estate consumed and accepted, by originating deliverable
(all paths under
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`):

| Deliverable | Determinations | Accepting review act |
|---|---|---|
| `ECOS-F-12-3-d1-addressability-model.md` | AM-1..AM-8 | AUTHORITY-ECOS-F-12-3-REVIEW-01 |
| `ECOS-F-12-3-d2-discovery-model-determination.md` | DM-1..DM-10 | AUTHORITY-ECOS-F-12-3-REVIEW-01 |
| `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` | AKS-1..AKS-6 | AUTHORITY-ECOS-F-12-3-REVIEW-01 |
| `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` | VG-1..VG-5 | AUTHORITY-ECOS-F-12-3-REVIEW-01 |
| `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` | AA-1..AA-6 | AUTHORITY-ECOS-F-12-3-REVIEW-01 |
| `ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` | E-1..E-3 (elevation test; non-elevation) | AUTHORITY-ECOS-F-12-5-REVIEW-01 |

Ratified doctrine consumed within the promoted blocks (quoted inside them,
untouched in the corpus): ADR-0151 Registry Identity Model, ADR-0152
Registry Addressability Model, ADR-0129, ADR-0130, ADR-0133, ADR-0125,
ADR-0142 D-4, ADR-0131-class analytics posture, and the F:8/F:9
prior-estate baselines (Collection Model, Discovery Model) as cited inside
the blocks.

## 4. Promoted Determinations

Each determination below is reproduced **verbatim** from its originating
deliverable (including its embedded authority statement). The citation line
under each gives the deliverable path (base
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`), the
source section, and the review act that accepted it.

### 4.1 The Four-Layer Addressability Model (AM-1..AM-8)

#### AM-1 — Addressability Layer Model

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

Basis (verbatim from source): ADR-0152 D-A (ratified, adopted verbatim at
architecture grade); ADR-0151 D-1..D-8 (ratified); IA-02 §1.2 ("Identity ≠
Locator ≠ Discovery Expression"; "References identify. Locators locate.
Discovery Expressions discover."); IA-03 §1.1 (Record → Reference → Address
→ Discovery Expression; "not interchangeable"). The candidate-grade IA
contracts and the ratified ADR-0152 present the same layer discipline; the
ratified instrument governs where wording differs.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §1 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-3: "The four-layer model: L1 Identity, L2 Reference, L3 Locator, L4 Discovery Expression becomes the governing addressability architecture of Lattice 1.0").*

#### AM-2 — What an Address Is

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

The canonical persisted form in the architecture is the L2 Reference.
"Address" and "Locator" are the same architectural plane seen from the
lookup and the operational sides respectively; IA-03's Address
(human-readable lookup) and ADR-0152's Locator (operational reachability
construct) are unified at L3 under AM-2, with IA-03's "Address → Reference
→ Record" resolution chain retained as the operational sequence.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §2 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-4: "An Address is an L3 locator-plane construct and possesses no semantic or authority-bearing standing").*

#### AM-3 — Determinism-of-Intent Boundary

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

Consequences (verbatim from source): IA-03's wildcard notation (`*`, `**`)
and IA-04's FROM patterns (`perspective://customer/*`, `assertion://**`,
`chorais://personas/core/*`) are L4 discovery expressions, not addresses;
IA-03's deterministic address forms (`perspective://finance`,
`engram://security-review`) are L3 lookup constructs. RIA-07 (trichotomy
with wildcard=discovery rule) is **confirmed** as the :12:3 confirmation
baseline.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §3 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-5: "Classification of scheme-shaped forms shall be governed by Determinism of Intent. Wildcard-bearing expressions are Discovery Expressions regardless of surface syntax").*

#### AM-4 — Authority Designation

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

RIA-10 is **confirmed**: delegation is an authority act (a governance
instrument recorded in lineage/provenance), never implied by namespace
syntax; a hierarchical namespace string delegates nothing to its apparent
parents (ADR-0152 D-G). RIA-08 (layered resolution responsibility) is
**confirmed** as the resolution-layer baseline.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §4 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-6: "Authority designation remains: Reference to authority, never a grant of authority").*

#### AM-5 — Locator Depth, Naming and Runtime-Boundary Discipline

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

*Source: `ECOS-F-12-3-d1-addressability-model.md` §5 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (determination estate accepted, AD-12-3-R16).*

#### AM-6 — Scheme Posture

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

This determination deliberately leaves registry-side scheme/routing
architecture to :12:4 (C-9 registry posture, RegistryHub boundary, family
routing). IA-03's RegistryHub-as-Addressability-Boundary position and its
resolution-strategy openness (`LocalOnly / LocalPreferred / MeshPreferred /
MeshRequired`) are recorded as candidate-grade inputs to :12:4, not
determined here.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §6 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (determination estate accepted, AD-12-3-R16; successor consumption obligation SD-12-3-R2).*

#### AM-7 — C-6 Disposition: Identity Posture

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

Register note (verbatim from source): the entry closes only via the
accepting review act (AD-12-0-R2); this record recommends closure. Closure
was recorded: AD-12-3-R6 ("C-6 RESOLVED") and AD-12-3-R18 ("C-6 CLOSED").

*Source: `ECOS-F-12-3-d1-addressability-model.md` §7 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (AD-12-3-R6; AD-12-3-R18).*

#### AM-8 — Identity–Reference–Locator–Discovery-Expression Relationship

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

The identity-issuance posture (who/what issues) is determined at d5
(AA-3/AA-4) — it is not an addressability-layer question beyond the opacity
and tuple-fixity constraints applied here.

*Source: `ECOS-F-12-3-d1-addressability-model.md` §8 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (determination estate accepted, AD-12-3-R16).*

### 4.2 The Governance → Visibility → Discovery Chain (VG-1..VG-5)

#### VG-1 — Three Separate Concerns

```text
VG-1  VISIBILITY, ADDRESSABILITY and GOVERNANCE remain SEPARATE
      CONCERNS. No merged architectural construct is created
      (VD-3; AD-12-2-R4 — reaffirmed at the addressing layer).

      - VISIBILITY: the governance evaluation determining what
        may be seen (ADR-0133). Governed by the ratified
        visibility model; not a permission mechanism, not a
        pipeline stage (ADR-0133 negations).
      - ADDRESSABILITY: the ability to name and reach an
        artefact (L1..L3 layers; d1 AM-1..AM-8). Governed by
        ADR-0152. Visibility ≠ addressability (ADR-0152 D-J):
        an artefact may be addressable in principle while not
        visible to a given evaluator, and visible without ever
        being addressed.
      - GOVERNANCE: the recorded-act estate by which authority
        is exercised in authority domains. Visibility and
        addressability EXECUTE governance; neither HOLDS it.

      Where they interact, the interaction is governed by the
      ratified instruments (DM-1 chain; ADR-0152 D-J handoff) —
      not by a merged object.
```

*Source: `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-14: "Visibility, addressability and governance remain separate concerns").*

#### VG-2 — Ordering and Failure Posture

```text
VG-2  The governing ORDER of evaluation is:

      GOVERNANCE (recorded acts)
        → VISIBILITY (ADR-0133 evaluation; fail-closed)
          → DISCOVERY (within Discovery Scopes; d2 DM-1)
            → ADDRESSING / RESOLUTION (L3 → L2; ADR-0152 D-D
              identity-first procedure)
              → RETRIEVAL / MATERIALISATION

      Failure posture follows the ACA-10 plane split
      (ADR-0133 D-5/D-6, ratified):

      FAIL-CLOSED plane     — authority, visibility,
                              discovery-scope, governance,
                              access, authorisation failures.
                              No candidate, no degraded answer.
      GRACEFUL-DEGRADATION  — resolution, retrieval, location,
      plane                   materialisation, availability
                              failures; degrade per contract.
      Degradation NEVER implies visibility admission
      (ADR-0133 D-6).

      A reference that resolves to an artefact the evaluator
      cannot see fails CLOSED at the visibility/authority
      evaluation — IA-02's AccessDenied-at-resolution behaviour
      is the candidate-grade expression of this ratified posture.
```

*Source: `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-15: "The governance-first evaluation order becomes governing programme posture").*

#### VG-3 — C-8 Disposition: Weak References and Canonical Meaning

```text
VG-3  C-8 (weak references vs one-canonical-entry-per-meaning) —
      disposition: RESOLVED-BY-LAYER-SEPARATION.

      - A WEAK REFERENCE is a VERIFICATION-STATE ATTRIBUTE of an
        L2 REFERENCE, not a second class of reference and not a
        second meaning. IA-02/IA-03 already define the reference
        resolution outcomes (Unresolved / Ambiguous): a weak
        reference is a reference whose verification state records
        that resolution has not (yet) succeeded confidently. Its
        IDENTITY is unchanged (ADR-0151 D-3 Declared-Tuple
        Stability); only its verification posture differs.

      - MEANING MULTIPlicity never arises: the REGISTRY remains
        the ARBITER OF CANONICAL MEANING with ONE CANONICAL ENTRY
        PER MEANING (Registry-Owns-Meaning doctrine; PSU-007.2).
        A weak reference resolves THROUGH the registry; it never
        bypasses it and never introduces a competing meaning.

      - CANDIDATE SETS (L4, d2 DM-7) are evaluation outcomes,
        never persisted references and never meanings. A weak
        reference pointing into a candidate set is a locator-layer
        operational state, dissolving on resolution.

      - FAILURE POSTURE: a weak reference that fails resolution
        fails LOUD, per the ratified typed failure classes
        (FR-CAN-1 family; ADR-0152 D-H). FF/OC-class loud-failing
        behaviour applies; silent degradation of meaning is
        prohibited.

      :12:0 classification check: the T-5 component (perspective
      difference — different estates describing the same reference
      lifecycle from verification-state vs registry-curation
      perspectives) DISSOLVES under this separation. The T-6
      residual (design tension: how verification-state semantics
      coexist with canonical-meaning arbitration) is ANSWERED by
      the explicit resolution-semantics statement above: weak
      references carry verification state; the registry carries
      meaning; the two never compete.
```

Closure recorded: AD-12-3-R8 ("C-8 RESOLVED-BY-LAYER-SEPARATION") and
AD-12-3-R18 ("C-8 CLOSED").

*Source: `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (AD-12-3-R8; AD-12-3-R18).*

#### VG-4 — VD Convergence and Elevation

```text
VG-4  VD-1..VD-3 (the :12:2 addendum's visibility-domain findings)
      are CONSUMED and CONFIRMED at the addressing layer:

      - VD-1: bounded knowledge spaces can support VISIBILITY
        without becoming topology nodes (authority-boundary
        sense) — realised by collection-derived visibility
        filters within a space (AKS-1 (e); ADR-0125 D-9).
      - VD-2: bounded knowledge spaces can support
        ADDRESSABILITY without becoming topology nodes —
        realised by designation + namespace-path composition
        (AKS-1 (a)+(c); ADR-0152 D-F).
      - VD-3: bounded knowledge spaces can support GOVERNANCE
        SCOPE without becoming topology nodes — realised by the
        containing Authority Domain's recorded acts applying
        within the space's naming context (VG-1); the space
        exercises no authority of its own.

      CONVERGENCE: the three concerns converge on EXISTING
      objects — the Authority Domain (governance), the locator
      composition (addressability) and the ratified visibility
      mechanisms (visibility). No new construct is required at
      the :12:3 layer.

      ELEVATION of a "Governed Knowledge Space" to a first-class
      construct remains FUTURE WORK routed to :12:5
      (AD-12-2-R5; AD-12-2-R10; AKS-5) — :12:3 records no
      addressing need requiring elevation.
```

*Source: `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` §4 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-16: "VD-1, VD-2 and VD-3 remain valid and are carried forward unchanged").*

#### VG-5 — TR-13 Carried Obligation

```text
VG-5  TR-13 (digest-depth obligation, FL-C-1) is CARRIED and
      DISCHARGED for this record:

      Evidence was reviewed at full-record grade for all ratified
      instruments and governing determinations cited; candidate-
      grade items were reviewed at full-record grade where cited.
      Digest enumerations anywhere in the programme record are
      lossy summaries, never authoritative evidence. No
      determination in this record relies on digest content.

      The obligation remains a standing discipline for :12:4
      onward; it is not closed by :12:3.
```

*Source: `ECOS-F-12-3-d4-visibility-and-governance-analysis.md` §5 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (determination estate accepted, AD-12-3-R16).*

### 4.3 The Discovery Model (DM-1..DM-10)

#### DM-1 — The Discovery Chain

```text
DM-1  The discovery chain of Lattice 1.0 is FIXED and NON-REORDERABLE:

      Step 1  GOVERNANCE FILTER
              Visibility evaluation (ADR-0133). ADR-0133 Det.7:
              the governance filter precedes discovery and the
              ordering is non-reorderable.

      Step 2  COLLECTION FILTER
              Collections operate as an optional pre-discovery
              filter on the candidate source estate (F8-D7,
              ACCEPTED). Optional: see DM-8.

      Step 3  DISCOVERY EXECUTION
              Discovery expressions (L4) are evaluated WITHIN
              DISCOVERY SCOPES (F:9.2 — first-class; values
              include "Everything") against the fabric (F:9 §18:
              discovery must operate directly against the fabric).

      Step 4  RANKED CANDIDATE SET
              The output is ONE LOGICAL ARTEFACT — the ranked
              candidate set — with MONOTONIC NARROWING: every
              stage may remove candidates, none may re-admit a
              removed candidate (ADR-0129 ratified posture).

      Step 5  CANDIDATE → RESOLUTION HANDOFF
              Candidate provenance is converted into LOCATOR
              AUTHORITY DESIGNATION at resolution entry
              (ADR-0152 D-J: visibility is not addressability;
              the handoff converts provenance into designation).

      Step 6  REFERENCE RESOLUTION
              Resolution consults authority per ADR-0152 D-D
              (identity-first procedure; classification per D-H;
              failure classes FR-CAN-1 only).

      Discovery widens candidate SOURCES. Resolution consults
      authority. Visibility is enforced at every contributing
      node, fail-closed, never delegated (ADR-0129; ADR-0133).
```

The chain is layer-consistent with ADR-0152 D-A: Steps 1–4 operate at the
L4/discovery layer plus the governance plane; Steps 5–6 hand off into the
L3/L2 planes. No step creates a new construct class.

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §1 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-7: "The discovery chain is fixed and non-reorderable: Governance ↓ Visibility ↓ Discovery ↓ Addressing / Resolution").*

#### DM-2 — TR-4 Disposition: Visibility-First Sequencing

```text
DM-2  TR-4 (visibility-first vs addressing-derived discovery) —
      disposition: RESOLVED (review-ready).

      The visibility-first sequencing is ADOPTED:

      - ADR-0133 Det.7 is ratified: the governance filter
        precedes discovery; the ordering is non-reorderable.
      - ADR-0152 D-J is ratified: visibility is not
        addressability; discovery widens candidate sources and
        the resolution handoff converts provenance into
        designation downstream.
      - Therefore locators are CONSTRUCTED AT RESOLUTION, not
        derived at discovery time; discovery never requires an
        address in order to admit a candidate.

      Charter working assumption "discovery derives from
      addressing" is AMENDED to: discovery derives from
      VISIBILITY-GOVERNED SCOPE; locators are constructed at
      resolution, downstream of the candidate→resolution
      handoff (ADR-0152 D-J).
```

The review act determined: AD-12-3-R1 — "TR-4 RESOLVED. The governing
discovery posture becomes: Discovery derives from visibility-governed
scope. Locators are constructed at resolution. The earlier assumption that
discovery derives from addressing is superseded."

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §2 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-8; AD-12-3-R1).*

#### DM-3 — Discovery Requires Visibility

```text
DM-3  Discovery CANNOT occur without visibility evaluation.

      - Visibility is enforced at EVERY CONTRIBUTING NODE,
        fail-closed, and is NEVER DELEGATED (ADR-0129 ratified;
        ADR-0133 ratified).
      - ADR-0152 D-5: "Discovery can widen candidate SOURCES;
        resolution cannot widen authority SCOPE — visibility
        federates, resolution consults authority." Widening
        sources therefore still evaluates visibility per source.
      - Scope values (F:9.2), including "Everything", are
        evaluated under the governance filter; no scope value
        bypasses visibility (DM-6).
      - Failure is fail-closed on the ACA-10 fail-closed plane
        (authority / visibility / discovery-scope) — a visibility
        failure yields no candidate, never a degraded answer.
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §3 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-9: "Discovery requires visibility evaluation").*

#### DM-4 — Visibility Exists Without Discovery

```text
DM-4  Visibility exists WITHOUT discovery.

      - Visibility is not a pipeline stage (ADR-0133 negations:
        "Not A Pipeline Stage"). It is a governance evaluation
        that stands whether or not discovery ever executes.
      - Reference resolution (L2/L3 planes) evaluates visibility
        and authority independently of discovery; the resolution
        path never requires a prior discovery event.
      - Consequently the reverse dependency (discovery ⇒
        visibility) holds, but (visibility ⇒ discovery) does not.
```

DM-3 and DM-4 jointly fix the dependency direction: visibility governs
discovery; discovery never governs visibility.

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §4 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-9: "Visibility does not require discovery").*

#### DM-5 — Discovery-Expression Boundary

```text
DM-5  A DISCOVERY EXPRESSION (L4):

      - is evaluated to 0..n candidates;
      - is never persisted as a reference;
      - is never embedded in a locator as identity;
      - carries no authority and no designation semantics
        (designation enters at the resolution handoff, ADR-0152
        D-J);
      - admits NO ADOPTED GRAMMAR at :12:3 — the discovery-
        language venue remains ADR-DISC-01 (deferral stands);
        IA-04's "Discovery is Query" YAML form (conjunctive-only,
        four field classes, seven output scopes, `as: references`
        → Reference collection) is consumed as candidate-grade
        implementation rendering, not doctrine.

      Classification of any scheme-shaped form remains governed
      by the determinism-of-intent test (d1 AM-3): a wildcard-
      bearing form is an L4 discovery expression regardless of
      surface.
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §5 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

#### DM-6 — Discovery Scopes and Failure Posture

```text
DM-6  The DISCOVERY SCOPE is a first-class construct (F:9.2,
      governing baseline of the F:9 estate).

      - Scopes bound the source estate a discovery expression
        may evaluate; they are evaluated UNDER the governance
        filter, never instead of it (DM-3).
      - No scope value (including "Everything") bypasses
        visibility evaluation.
      - Failure posture follows the ACA-10 plane split
        (ADR-0133 D-5/D-6, ratified):
          FAIL-CLOSED plane:    authority, visibility,
                                discovery-scope, governance,
                                access, authorisation failures —
                                no candidates, no degraded answer.
          GRACEFUL-DEGRADATION plane: resolution, retrieval,
                                location, materialisation,
                                availability failures — degrade
                                per contract.
        Degradation NEVER implies visibility admission
        (ADR-0133 D-6).
```

Fabric Scope (ADR-0152 clarification) participates here strictly as
locator-layer context (d1 AM-1/AM-5 posture); it is not a discovery scope
and grants no visibility.

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §6 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

#### DM-7 — Candidate-Set Rules and Exchange Provenance

```text
DM-7  Candidate-set discipline:

      - The ranked candidate set is ONE logical artefact with
        monotonic narrowing (ADR-0129); ranking occurs AFTER
        construction of the candidate set, never as a visibility
        or authority mechanism.
      - Cross-fabric candidate provenance carries SOURCE
        AUTHORITY provenance: the source lattice identity and
        the exchange relationship reference (ADR-0130 D-5,
        ratified).
      - The candidate set is an L4-layer outcome; it is never a
        persisted reference and never a tenth surface — no new
        architectural surface class is created by :12:3.
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §7 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

#### DM-8 — Collections and Discovery

```text
DM-8  Collection-derived visibility interacts with discovery as
      an OPTIONAL ACCELERATOR, never a MANDATORY BOUNDARY:

      - F:9.6 (governing F:9 baseline): collections are optional
        accelerators for discovery, never mandatory boundaries.
      - ADR-0125 D-9 (ratified): VISIBILITY, not collection
        existence, defines reachability.
      - F8-D7 (ACCEPTED): collections operate as a pre-
        understanding/discovery filter — retained as DM-1
        Step 2, optional by the above.
      - F:9 §18: discovery must operate DIRECTLY against the
        fabric; the fabric is always a valid discovery source
        with or without collections.
      - Collection discovery (discovering collections themselves)
        is a REGISTRY CONCERN (F8-D9, ACCEPTED) — routed to
        :12:4 Registry Architecture Review as a mandatory
        handoff item.
      - The collection-model §9 strong reading ("only access
        artefacts visible through Collections") is NOT ADOPTED:
        it is a candidate-grade draft superseded by the ratified
        ADR-0125/ADR-0126 posture and the knowledge-foundations
        Addendum C §C-R1 supersession chain (consumed at
        :12:2 SL-5). The governing rule is ADR-0125 D-9.
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §8 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

#### DM-9 — Discovery-Time Access Control: IA Alignment Observation

```text
DM-9  Observation (not a :12:3 gap): the candidate-grade IA
      estate records NO discovery-time access-control mechanism
      (IA-04), while the ratified visibility model (ADR-0133)
      already governs discovery-time admission through the
      governance filter.

      The ratified posture governs; the IA contracts are
      candidate grade and remain subordinate. The observation is
      recorded as an ALIGNMENT item for F:13 conformance work —
      the implementation contracts must be brought into
      conformance with the ratified governance-first chain.

      This is NOT an authority gap: the governance filter is
      ratified and governing (DM-1 Step 1).
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §9 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

#### DM-10 — Cross-Fabric Discovery

```text
DM-10 Cross-fabric discovery occurs ONLY via Exchange (ADR-0130,
      ratified):

      - Participation is determined at the LATTICE level, never
        the node level; nodes never join an exchange
        relationship (ADR-0130 XB rules).
      - Distribution is WITHIN-lattice; federation is CROSS-
        lattice (ADR-0130 D-8) — the two are distinct subjects.
      - Exchange carries provenance (DM-7); connectivity never
        implies an exchange relationship, and an exchange
        relationship never automatically grants visibility
        (ADR-0130 D-1).
      - No federation semantics are determined by :12:3.
        Federation routes to :12:6; mesh routes to :12:7 —
        consistent with DT-6 (single-authority-domain reduction
        doctrine) and DT-8 (:12:1).
```

*Source: `ECOS-F-12-3-d2-discovery-model-determination.md` §10 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-10).*

### 4.4 Addressability ≠ Authority (AA-1..AA-6)

#### AA-1 — Authority Implications of Addressing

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

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §1 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-17; AD-12-3-R9: "Addressing creates no authority"; AD-12-3-R10).*

#### AA-2 — Authority Implications of Discovery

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

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §2 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-17; AD-12-3-R9: "Discovery creates no authority").*

#### AA-3 — Identity-Issuance Posture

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

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §3 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-17).*

#### AA-4 — C-7 Disposition: Issuance Reserved vs Required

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

Closure recorded: AD-12-3-R7 ("C-7 RESOLVED-BY-RECONCILIATION") and
AD-12-3-R18 ("C-7 CLOSED").

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §4 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (AD-12-3-R7; AD-12-3-R18).*

#### AA-5 — TR-10 Addressability-Layer Disposition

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

      WHERE AUTHORITY DOES LIVE (addressability and
      discovery layers — determined):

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
        posture (executed throughout d1..d4).

      TR-10 remains OPEN as a tranche-level tension, owned by
      :12:5 and :12:7 for their layers, with the positive-
      attribution doctrine owned by GOV.
```

The review act determined: AD-12-3-R11 ("TR-10 has been materially
narrowed at the addressing and discovery layer") and AD-12-3-R12 ("TR-10
REMAINS OPEN. It routes to: :12:5, :12:7 and GOV. The positive
authority-attribution problem remains unresolved.").

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §5 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-17; AD-12-3-R11; AD-12-3-R12).*

#### AA-6 — Cross-Reference: C-6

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

*Source: `ECOS-F-12-3-d5-authority-and-addressability-analysis.md` §6 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-17).*

### 4.5 The Addressable Knowledge Space Posture and Non-Elevation (AKS; :12:5)

#### AKS-1 — What an Addressable Knowledge Space Is

```text
AKS-1  An ADDRESSABLE KNOWLEDGE SPACE is a COMPOSITION of existing
       ratified constructs, presenting as a named, bounded, governed
       view over knowledge within a single Authority Domain. It is
       composed of:

       (a) AUTHORITY DESIGNATION — an explicit locator authority
           designation referencing the containing Authority Domain
           (ADR-0152 D-D). The space exists INSIDE one authority
           domain; it never spans one.

       (b) LOCATOR-LAYER SCOPE CONTEXT — Fabric Scope where the
           space is addressed cross-fabric; implicit local context
           otherwise (ADR-0152 Fabric Scope Clarification; d1 AM-1/
           AM-5). Scope context is locator context, never authority.

       (c) NAMESPACE-PATH ORGANISATION — the namespace hierarchy as
           a KEY CONVENTION inside the namespace string (ADR-0151
           D-3; ADR-0152 D-G). The path segments that name a space
           are organisational; traversal of the hierarchy belongs
           to discovery, never to registry storage.

       (d) DISCOVERY SCOPE BOUNDS — the space's artefacts are
           discoverable within Discovery Scopes (F:9.2), evaluated
           under the governance filter (d2 DM-1/DM-6).

       (e) COLLECTION-DERIVED VISIBILITY FILTERS — where collections
           exist over the space's artefacts, they operate as
           optional accelerators, never boundaries (d2 DM-8;
           ADR-0125 D-9).

       The space is BOUNDED (its artefacts share designation and
       namespace path), GOVERNED (visibility and authority flows
       apply per the ratified instruments) and ADDRESSABLE (its
       artefacts are individually addressable; the space itself is
       named by convention, not by a record).
```

Basis (verbatim from source): AS-1..AS-4 (the :12:2 addendum established
that the logical, addressable, governed knowledge space is expressible
entirely by existing ratified constructs); AD-12-2-R1/R3; ADR-0152
D-F/D-G; IA-03 §5 namespace behaviour.

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §1 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-11: "Addressable Knowledge Space exists as a composition of ratified constructs"; AD-12-3-R2/R4).*

#### AKS-2 — Not First-Class

```text
AKS-2  The Addressable Knowledge Space is NOT A FIRST-CLASS
       ARCHITECTURAL CONSTRUCT.

       Determination grounds:

       (1) N-2 NODE TEST — "Would the construct survive any
           reasonable implementation change?" A space's bounds
           are naming/organisation conventions (namespace path,
           collection membership, discovery scope values); these
           vary with reasonable implementation and organisation
           choices. A construct whose extent is convention-
           dependent fails the admission discipline. (First-class
           status was also pre-signalled by AD-12-2-R2: an
           Addressable Knowledge Space ≠ Topology Node — and
           under DT-1/DT-2, nodes are authority domains; the
           space exercises no authority and so cannot be a node.)

       (2) DT-6 SINGLE-AUTHORITY-DOMAIN REDUCTION — every
           observation attributable to an Addressable Knowledge
           Space reduces to a construct already definable within
           a single authority domain (AKS-1 (a)–(e)); nothing
           requires a new ontological primitive.

       (3) DT-1/DT-2 — topology (authority-boundary sense) is
           exhausted by authority domains; the space introduces
           no authority boundary.

       Consequently:

       - the space is a COMPOSITION of ratified constructs (AKS-1);
       - it presents as a DERIVED NAMED VIEW at the locator plane
         (organisational naming), organisation plane (namespace
         path) and visibility plane (collection-derived filters) —
         the three TD-7R lawful senses;
       - it creates NO NEW RECORD CLASS and NO NEW AUTHORITY.
```

This answers RG-12-3-D (YES — in the restricted composition sense of
AKS-1) and RG-12-3-E (NO — not first-class) explicitly and separately.

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §2 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-12; AD-12-3-R3: "Addressable Knowledge Space ≠ Topology Node").*

#### AKS-3 — Commission §6 Alternative Evaluation

| Alternative | Disposition | Rationale |
|---|---|---|
| First-class construct | **REJECTED** | Fails N-2 admission discipline (AKS-2 ground 1); fails DT-6 reduction; AD-12-2-R2 excludes node standing and the space exercises no authority (DT-2) |
| Composition of existing constructs | **ADOPTED** | AKS-1 (a)–(e) are each ratified or governing; AS-4 (the space is expressible entirely by existing ratified constructs) |
| Derived view | **ADOPTED** — presentation sense | The space presents as a named view over the composition; the view has no independent ontological standing (N-5/W-1: naming is presentation-class) |
| Governance surface | **NO** | Governance lives in authority domains via recorded acts; visibility flows are ratified mechanisms (ADR-0133), not surfaces of a new object; RBAC/permission/audit remain GOV-owned (AD-12-2-R6) |
| Addressing surface | **YES** — primary architectural identity | The concept's architectural value is at the locator/organisation planes: it names a bounded addressing context (d1 AM-2/AM-5). This is the sense in which the concept survives |
| Something else | No further category identified | — |

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §3 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-13: "Addressable Knowledge Spaces survive as: Locator-plane, Organisation-plane, Visibility-plane groupings without topology-node standing").*

#### AKS-4 — Representation Without Violating the Topology Model

```text
AKS-4  An Addressable Knowledge Space is represented WITHOUT
       violating DT-1, DT-2 or DT-6 by LOCATOR-LAYER SCOPING
       COMPOSITION (ADR-0152 D-F), never as an authority domain or
       topology node (authority-boundary sense).

       Decomposition of the review examples (SR-12-2-A):

       lattice://finance/supplier-invoicing
         scheme       lattice        — system scheme family
                                     (rendering; AM-6: no scheme
                                     maps to authority by syntax)
         authority    finance        — AUTHORITY DESIGNATION
                                     (ADR-0152 D-D): references
                                     the Authority Domain, never
                                     a grant
         path         supplier-invoicing
                                     — NAMESPACE PATH (key
                                     convention; organisational;
                                     traversal → discovery)

       assertion://finance/supplier-invoicing/a67be563
         scheme       assertion      — artefact-type scheme
                                     family (IA-03 §3.1; AM-6)
         authority    finance        — authority designation
         path         supplier-invoicing/a67be563
                                     — namespace path + identity
                                     name; a version-omitted
                                     shorthand is a request form
                                     (ADR-0152 D-C: resolution
                                     input, loud-failing); full
                                     identity is
                                     namespace/name@version
                                     (ADR-0151 D-1)

       In both forms the "space" is the naming context formed by
       designation + namespace path. The space name is
       ORGANISATIONAL PRESENTATION (N-5; W-1 disposition: locator
       depth is presentation-class, never authority-class). No
       element of either form is an authority domain, topology
       node (authority-boundary sense) or federation participant.
```

The decomposition demonstrates AQ-10 compliance: each surface element maps
onto a ratified layer (L1 identity / L2 reference / L3 locator with
designation / L4 discovery), and the space emerges from the composition
rather than being a new element.

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §4 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (RF-12-3-13).*

#### AKS-5 — Elevation Question (as recorded at :12:3; answered at :12:5)

```text
AKS-5  Whether an Addressable Knowledge Space should be ELEVATED
       into a first-class architectural construct remains ROUTED
       TO :12:5 Collaboration Boundary Determination
       (AD-12-2-R10 — unchanged by :12:3).

       :12:3 records the addressing-layer finding: NO ADDRESSING
       NEED REQUIRES ELEVATION. All addressing behaviour
       attributable to such spaces is delivered by the AKS-1
       composition (determinism-of-intent classification, d1
       AM-3; designation, d1 AM-4; namespace convention, d1 AM-5;
       discovery scoping, d2 DM-6; collection filters, d2 DM-8).

       :12:5 may weigh collaboration-boundary grounds (visibility
       scoping, governed surfaces, VD-1..VD-3 convergence) for
       elevation independently of this finding.
```

The elevation question recorded OPEN here (AD-12-3-R5) was answered
NEGATIVE at :12:5 (E-3; AD-12-5-R2) — see §4.5.2 below.

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §5 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (AD-12-3-R5: "Elevation Question OPEN... routed to :12:5").*

#### AKS-6 — Terminology Disposition

```text
AKS-6  TD-7R applied:

       - "ADDRESSABLE KNOWLEDGE SPACE" is the canonical name of
         the concept in all F:12 records from this deliverable
         forward.
       - "SUB-LATTICE" is RETIRED in new records. Where it must
         appear (quoting prior instruments), it is lawful only in
         the TD-7R restricted sense — an explicitly-identified
         locator-plane, organisation-plane or visibility-plane
         usage — and never implies Authority Domain, topology
         node (authority-boundary sense) or federation
         participant.
       - No re-definition of the concept is adopted beyond AKS-1;
         terminology drift is prevented by citing this record.
```

The review act adopted: AD-12-3-R13 ("The Authority adopts: AKS-6"),
AD-12-3-R14 ("The preferred term becomes: Addressable Knowledge Space"),
AD-12-3-R15 ("Sub-Lattice remains retired in new records except where
explicitly scoped as Locator-plane / Organisation-plane / Visibility-plane
usage under TD-7R").

*Source: `ECOS-F-12-3-d3-addressable-knowledge-space-assessment.md` §6 — accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 (AD-12-3-R13/R14/R15).*

#### 4.5.2 The :12:5 Elevation-Test Execution and Non-Elevation

#### E-1 — The Composition, Restated at the Collaboration Layer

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

*Source: `ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` §1 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-13: "The elevation test has been properly executed").*

#### E-2 — The Explicit Elevation Test

DP-12-5-7 fixes the burden of proof on elevation and requires three
questions to be answered. They are answered explicitly, for the
Addressable Knowledge Space and for each sibling candidate construct:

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

*Source: `ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` §2 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-13).*

#### E-3 — Determination: The AKS Remains a Composition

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

Sibling candidates (verbatim from source):

| Candidate construct | Elevation test outcome | Instrument |
|---|---|---|
| Addressable Knowledge Space | **NOT ELEVATED** — remains composition | E-2/E-3 |
| Governed Knowledge Space (the AD-12-2-R5 deferred elevation) | **NOT ELEVATED** — VD-3 convergence already rests on Collection + Authority Domain + Fabric Scope + Discovery Scope; no behaviour requires a merged object; DP-12-5-8 keeps governance layers distinct | E-2 applied; VD-3 |
| Visibility Domain | **NOT ELEVATED** — visibility-only spaces exist through classification and admission groupings already ratified (VD-1: collection-derived visibility per ADR-0125/0126 consumed by ADR-0133); a visibility domain is a policy-application extent, not an object | VD-1/VD-2 |

The review act determined: **AD-12-5-R2** — "Addressable Knowledge Space
REMAINS A COMPOSITION"; **AD-12-5-R3** — "Governed Knowledge Space NOT
ELEVATED"; **AD-12-5-R4** — "Visibility Domain NOT ELEVATED";
**AD-12-5-R5** — the routing obligations AD-12-2-R10 and AD-12-3-R5 are
satisfied and closed.

*Source: `ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` §3 — accepted by AUTHORITY-ECOS-F-12-5-REVIEW-01 (RF-12-5-13; AD-12-5-R2/R3/R4/R5).*

## 5. Superseded Sources

No legacy file is edited by this ADR. Relationships are recorded as
**mapped** (legacy doctrine remains ratified at its own scope and is
referenced by the promoted determinations), **consumed** (ratified
doctrine carried forward intact inside the promoted blocks), or
**superseded-in-part** (the convergence publication republishes the F:12
determination text into the promoted corpus; the history records remain
the authoritative acceptance record).

| Legacy source | Relationship | Pointer |
|---|---|---|
| `docs/adr/ADR-0126-discovery-model.md` (Discovery Model) | mapped — legacy discovery doctrine remains ratified at its own scope; its pipeline/candidate posture is consolidated here without amendment | DM-1, DM-7; §4.3 |
| `docs/adr/ADR-0129-distributed-discovery-model.md` (Distributed Discovery Model) | mapped — single logical fabric, monotonic narrowing and fail-closed per-node visibility carried verbatim into the promoted chain | DM-1 Step 4, DM-3; §4.3 |
| `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (Federated Discovery Exchange Model) | consumed — exchange participation, provenance and D-1/D-5/D-8 posture carried intact | DM-7, DM-10, AA-2; §4.3, §4.4 |
| `docs/adr/ADR-0131-discovery-analytics-model.md` (Discovery Analytics Model) | mapped — analytics observations named as authority-transparent derivatives; no analytics doctrine changed | AA-5; §4.4 |
| `docs/adr/ADR-0133-visibility-model.md` (Visibility Model) | consumed — Det.7 governance-first ordering and the ACA-10 D-5/D-6 plane split carried intact | VG-1, VG-2, DM-3, DM-4, DM-6; §4.2, §4.3 |
| `docs/adr/ADR-0125-collection-model.md` (Collection Model) | consumed — D-9 posture (visibility, not collection existence, defines reachability) carried intact | DM-8, AKS-1 (e); §4.3, §4.5 |
| `docs/adr/ADR-0151-registry-identity-model.md` and `docs/adr/ADR-0152-registry-addressability-model.md` | consumed — ratified doctrine quoted within the promoted AM/AA/AKS blocks; untouched and supreme where wording differs | AM-1..AM-8, AA-1, AKS-1, AKS-4 |
| `ECOS-F-12-3-d1..d5` deliverables (history record) | superseded-in-part as a convergence publication — the accepted determination text is republished here into the promoted corpus; the history files remain the authoritative record of acceptance and are not edited | §4.1–§4.5; `ECOS-F-12-3-*` under B |
| `ECOS-F-12-5-d3-addressable-knowledge-space-evaluation.md` (history record) | superseded-in-part as a convergence publication — same posture as above | §4.5.2 |
| Charter working assumption "discovery derives from addressing" (ECOS-F:12 charter) | superseded — amended by DM-2 and recorded by the review act | DM-2; AD-12-3-R1 |

## 6. Authority Axis

**Addressability ≠ Authority is explicit doctrine.** It is carried by
VG-1 ("Visibility ≠ addressability (ADR-0152 D-J): an artefact may be
addressable in principle while not visible to a given evaluator, and
visible without ever being addressed"), by AA-1 ("ADDRESSING IMPLIES NO
AUTHORITY beyond designation-by-reference"; ADR-0152 D-D: "Addressing
never transfers authority or trust; designations reference authority,
never confer it"), by AA-2 ("DISCOVERY IMPLIES NO AUTHORITY"), and by the
review determinations AD-12-3-R9 ("Addressing creates no authority.
Discovery creates no authority") and AD-12-3-R10 ("Authority Designation
is the sole authority-referencing construct of the address layer.
Designation references authority. It never grants authority.").

**Where authority does not live** (verbatim, AA-5):

> WHERE AUTHORITY DOES NOT LIVE (addressability and discovery layers —
> determined): identity tuples {namespace, name, version}; references and
> their renderings; locators and addresses (including depth and naming);
> addressable-space composition elements (designation-anchored paths,
> Fabric Scope context, namespace syntax); discovery expressions, scopes,
> candidate sets, ranking; analytics observations (ADR-0131-class
> derivatives); verification states (weak references).

**Where authority does live** (verbatim, AA-5):

> WHERE AUTHORITY DOES LIVE (addressability and discovery layers —
> determined): in AUTHORITY DOMAINS, via RECORDED ACTS (DT-1/DT-2
> posture); :12:3 adds no new authority locus; at the address plane, ONLY
> VIA EXPLICIT DESIGNATION — a reference to authority, never a grant
> (ADR-0152 D-D) — and via EXPLICIT AUTHORITY ACTS (namespace delegation,
> RIA-10 / ADR-0152 D-G); at the discovery plane, ONLY VIA RECORDED
> GOVERNANCE DECISIONS — visibility grants, exchange relationships and
> participation (ADR-0130 D-1/D-5) — never via connectivity, reach or
> provenance.

**What authority is exercised** (quote-with-citation):

- At the address plane: explicit designation (a reference to authority,
  ADR-0152 D-D) and explicit authority acts (namespace delegation, RIA-10
  / ADR-0152 D-G) — AA-5, quoted above.
- At the discovery plane: recorded governance decisions — visibility
  grants, exchange relationships and participation (ADR-0130 D-1/D-5) —
  AA-5, quoted above.
- Governance itself is "the recorded-act estate by which authority is
  exercised in authority domains. Visibility and addressability EXECUTE
  governance; neither HOLDS it" (VG-1).
- Identity issuance: any issuance/reservation/allocation mechanic "enter
  only by separate authority act" (ADR-0151 D-5, quoted in AA-3/AA-4);
  no issuance authority exists at the addressability layer.

**What authority is prohibited** (quote-with-citation):

- "Addressing creates no authority. Discovery creates no authority."
  (AD-12-3-R9, AUTHORITY-ECOS-F-12-3-REVIEW-01.)
- "Addressing never transfers authority or trust; designations reference
  authority, never confer it." (ADR-0152 D-D, quoted in AA-1/AM-7.)
- "Discovery cannot self-authorise: widening candidate SOURCES never
  widens authority SCOPE (ADR-0152 D-5)." (AA-2.) Discovery expressions
  "widen candidate sources, never authority scope" (AM-3 authority
  statement).
- Namespace syntax delegates nothing: "a hierarchical namespace string
  delegates nothing to its apparent parents (ADR-0152 D-G)" (AA-1); "no
  scheme maps to an authority domain by syntax alone" (AM-6); "depth and
  naming encode nothing authoritative" (AM-5 authority statement).
- Scopes bind evaluation, not authority (DM-6): "no scope value
  (including 'Everything') bypasses visibility evaluation"; degradation
  "NEVER implies visibility admission (ADR-0133 D-6)".
- Connectivity never implies an exchange relationship, and an exchange
  relationship never automatically grants visibility (ADR-0130 D-1,
  quoted in DM-10/AA-2).
- The Addressable Knowledge Space creates no authority: "it creates NO
  NEW RECORD CLASS and NO NEW AUTHORITY" (AKS-2); no elevation occurs,
  "therefore no new authority, ownership, visibility or governance
  surface is created" (E-3 sibling table authority statement, §4.5.2).

## 7. Non-Responsibilities

This ADR does **not** determine, decide or reopen any of the following
(each carried from the accepted estate as a recorded non-responsibility):

- **Global locator grammar / scheme vocabulary** — not adopted; scheme
  enumeration is adoption/alignment work (AM-6).
- **Discovery grammar** — no grammar is adopted; the discovery-language
  venue remains ADR-DISC-01 and that deferral stands (DM-5).
- **Version-selection** — deferred to ADR-RES-01; ADR-0152's deferral is
  untouched (AM-6).
- **Registry-side scheme/routing architecture** — owned by :12:4 Registry
  Architecture Review, not by the addressability layer (AM-6); collection
  discovery as a registry concern likewise routes to :12:4 (DM-8).
- **Federation semantics** — no federation semantics determined;
  federation routes to :12:6 and mesh routes to :12:7 (DM-10).
- **Identity issuance mechanics** — the positive question (who issues, by
  what mechanism) is recorded, not dissolved; it is deferred to GOV /
  F10-OQ1 with recorded deferrals to :12:8 (AA-3, AA-4).
- **Positive authority attribution doctrine (TR-10)** — narrowed at this
  layer, REMAINS OPEN; owned by :12:7 and GOV (AA-5; AD-12-3-R12;
  AD-12-5-R9).
- **Implementation-contract conformance (IA estate)** — DM-9 is an
  observation and an F:13 conformance alignment item, not an
  architectural determination (DM-9).
- **No new architectural surface class** — the candidate set is never a
  persisted reference and never a tenth surface (DM-7); no merged
  visibility/addressability/governance construct is created (VG-1); no
  elevation of the Addressable Knowledge Space, Governed Knowledge Space
  or Visibility Domain occurs (E-3; AD-12-5-R2/R3/R4).
- **TR-13 digest-depth discipline** — a standing procedural obligation,
  discharged within the source records and not closed by them (VG-5).

## 8. Successor Direction

- **Ratification.** This ADR was ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01
  (AD-CONV-5, 2026-12-02). No implementation is authorised by this publication.
- **Convergence corpus.** ADR-0145 (Authority-Boundary Topology of
  Lattice 1.0) is the convergence predecessor this ADR depends on;
  ADR-0147..ADR-0150 are reserved by AD-NR-2 for the remaining
  convergence publications of the Architecture Convergence programme.
- **Carried open items** (recorded, not resolved here): TR-10 positive
  authority attribution remains open with residual ownership :12:7 and
  GOV (AD-12-3-R12; AD-12-5-R9); identity issuance mechanics remain
  deferred (AA-3/AA-4); discovery grammar remains deferred to
  ADR-DISC-01 (DM-5); version-selection remains deferred to ADR-RES-01
  (AM-6); IA-estate discovery-time access-control alignment routes to
  F:13 conformance work (DM-9).
- **Downstream consumption obligations from the accepting review acts**
  (quoted from AUTHORITY-ECOS-F-12-3-REVIEW-01, SD-12-3-R2): Registry
  Architecture Review shall explicitly consume AM-6, DM-8, DM-10, AA-5
  and AKS-1..AKS-5. Those obligations were discharged within the tranche
  (:12:4..:12:8 all COMPLETE and ACCEPTED) and stand as historical
  context for successors of the convergence corpus.

## 9. Acceptance Criteria Self-Check

Self-check against the commission acceptance criteria of
AUTHORITY-ADR-CONVERGENCE-01:

| Criterion | Result | Evidence |
|---|---|---|
| AC-CONV-02-1 — Four-layer addressability model defined | **Satisfied** | AM-1..AM-8 promoted verbatim in §4.1 (L1 Identity / L2 Reference / L3 Locator / L4 Discovery Expression), accepted by AUTHORITY-ECOS-F-12-3-REVIEW-01 RF-12-3-3..RF-12-3-6 |
| AC-CONV-02-2 — Governance → Visibility → Discovery chain defined | **Satisfied** | VG-1..VG-5 promoted verbatim in §4.2 (governing evaluation order and failure posture); DM-1 fixed non-reorderable six-step chain in §4.3; accepted by RF-12-3-7 and RF-12-3-14/15 |
| AC-CONV-02-3 — Addressability ≠ Authority explicit | **Satisfied** | §6 states the separation explicitly with verbatim VG-1, AA-1, AA-2 and review determinations AD-12-3-R9/R10; AA-1..AA-6 promoted verbatim in §4.4 |
| AC-CONV-02-4 — Addressable Knowledge Space posture included | **Satisfied** | AKS-1..AKS-6 promoted verbatim in §4.5 (composition of ratified constructs; not first-class; locator/organisation/visibility-plane presentation) |
| AC-CONV-02-5 — AKS non-elevation recorded | **Satisfied** | E-1, E-2, E-3 and the sibling-candidate table promoted verbatim in §4.5.2; review determinations AD-12-5-R2 (AKS REMAINS A COMPOSITION), AD-12-5-R3 (Governed Knowledge Space NOT ELEVATED), AD-12-5-R4 (Visibility Domain NOT ELEVATED) quoted from AUTHORITY-ECOS-F-12-5-REVIEW-01 |
| AC-CONV-02-6 — Legacy discovery doctrine mapped | **Satisfied** | §5 Superseded Sources table maps ADR-0126, ADR-0129, ADR-0131 as mapped (not overwritten), consumes ADR-0130, ADR-0133, ADR-0125, ADR-0151/ADR-0152 intact, and records the F:12 deliverables as superseded-in-part convergence publications; no legacy file is edited |
| AC-CONV-02-7 — No new doctrine introduced | **Satisfied** | Every determination in §4 is verbatim text from `ECOS-F-12-3-d1..d5` or `ECOS-F-12-5-d3`, or a short quote-with-citation from AUTHORITY-ECOS-F-12-3-REVIEW-01 / AUTHORITY-ECOS-F-12-5-REVIEW-01. Sections 1–3, 5–9 contain only provenance, citation, mapping, pointer and self-check material. No new doctrine, terminology, architecture, authority surface or construct is created |

All seven criteria are marked Satisfied on the evidence above, subject to
confirmation at AUTHORITY-ADR-CONVERGENCE-REVIEW-01.
