# ADR Context Package — Trust And Provenance Model
## CAND-0157 Discovery Package (Deliverable D-TRUST-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-TRUST-01 — Trust And Provenance Model
**Artefact:** CAND-0157-registry-trust-and-provenance-model-discovery-package.md
**Commission Deliverable:** D-TRUST-1 (`adr-trust-01-discovery.md`) per ADR-TRUST-01-COMMISSION-01 §8
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0157 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0156 — and the candidate corpus — CAND-0156 packages, with CAND-0151–CAND-0156's candidates consumed by promotion and only their packages retained — is 0156, so next free is 0157, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-TRUST-01-COMMISSION-01
- Source Refs: ADR-TRUST-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01 (§21 routing of provenance carriage, discharged for visibility scope by ADR-0156 §23); AD-ADR-DISC-01-SUBMISSION-01 (§23 routing confirmation); ADR-0151..0156; ADR-0134 (Federation Trust And Governance Alignment Model, Ratified — ECOS-F numbering offset: CAND-0140 → ADR-0134); ADR-0135 (Bridge Lattice Pattern, Ratified — CAND-0141 → ADR-0135); ADR-0130 (Federated Discovery Exchange Model, Ratified); ADR-0126 (Discovery Model, Ratified); RA-FED:5 trust record (D-17: registry-trust-model-v1.md — TR-1..TR-5, PR-1..PR-6, CL-9..CL-11, FF-3/FF-9/FF-10 extensions, TM-A..TM-D); AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01 (TR-LAYER-1); PRR-01 findings; ARM-01; adr-catalogue-01
- Disposition Authority: external

**Evidence classes used in this package:**

```text
E-1   Implementation observation (Chorais code) —
      conformance evidence only, never architecture evidence
E-2   Ratified ADR doctrine (docs/adr/)
E-3   Reconciliation / ECOS-F record (historical; consumed
      by reference, not authority)
E-4   Adopted REGISTRY-ARCHITECTURE programme doctrine
E-5   Authority instrument (commission, determination, ruling)
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-TRUST-01-COMMISSION-01 §13:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Trust And Provenance Model,
containing the discovery outputs required by commission §8:

```text
Trust Doctrine Summary
Trust Evidence Matrix
Trust Boundary Review
Provenance Inventory
```

The governing question — *how is trust established, evaluated and
preserved across authority boundaries, preserving Authority Locality,
Equivalent Understanding, Fail-Closed Behaviour and Trust Independence*
— is an analysis and Authority question. This package is read-only with
respect to architecture. Commission §10 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Resolution
The ADR SHALL NOT redefine Federation
The ADR SHALL NOT redefine Discovery
The ADR SHALL NOT authorise implementation
The ADR SHALL NOT select a serialization format
The ADR SHALL NOT select an envelope format
The ADR SHALL NOT select a transport
```

Commission §7 additionally fixes the carriage boundary: ADR-TRUST-01
SHALL determine What Provenance Must Travel and What Provenance May
Travel, and SHALL NOT determine serialization, wire format, exchange
envelope, transport binding — including NATOS envelopes, JSON encodings,
protocol bindings and message containers, which are explicitly deferred
(AC-TRUST-10).

Classification follows the discovery discipline: Known claims carry
path + locator citations; Unknown is preferred over invention; Assumed
claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened. All are binding inputs per commission §5.

## Fixed Wave 1 / Wave 2 Doctrine (E-2 / E-4)

```text
ADR-0151  Identity = { namespace, name, version }; canonical form
          namespace/name@version; identity preserved across
          federation boundaries
ADR-0152  Four-layer addressability (Identity / Reference /
          Locator / Discovery Expression); authority designation
          is the canonical locator anchor; designation-not-grant;
          addressing across authority boundaries is Federation
          Boundary Crossing under FED-4 and never transfers
          authority, trust or ownership
ADR-0153  Resolution = Authority Consultation under canonical
          regimes RG-1..RG-5; RG-5 federated resolution =
          Verify Provenance → Authority Trust → Regime
          Evaluation → Committed Result; authority scope SHALL
          NOT widen during resolution; Failure Ownership
          precedence Discovery → Resolution → Trust →
          Compatibility, earliest applicable layer, exactly one
          FF class per failure; RC-05 silent fallback ELIMINATED
ADR-0154  Declaration Admission Governance — pre-resolution
          infrastructure; governance concern operating upon
          declarations; not discovery, selection, resolution
          or compatibility
ADR-0155  Federation = interaction among independent Authority
          Domains across an authority boundary (FED-4 test);
          visibility federates while authority and trust remain
          local; participation = declared visibility + provenance
          carriage + CL-9..11 conformance obligations;
          participation implies none of trust, authority,
          compatibility; TR-LAYER-1 ratified at federation scope
          (Layer A gates federated acceptance; Layer B local,
          sovereign, independent); Boundary-Constructs
          Clarification (FF-8 Governance Failure precedes
          boundary evaluation); topology = Multi-Authority Peer
          architectural, Hub/Mesh/Bridge/Proxy
          implementation-class
ADR-0156  Discovery = Candidate Knowledge Construction; governed
          transformation of visible declared state into candidate
          sets of references; federated discovery exchange
          carries candidate references + governed provenance
          (preserved and extended, never replaced); never
          carries authority, trust verdicts, interpretations or
          content copies; per-relationship visibility DETERMINED
          (declaration plane / evaluation plane)
```

## Trust Doctrine (E-4)

```text
TR-1     Trust Requires Provenance — trust depends upon
         provenance; origin explained before acceptance
TR-2     Authority Provenance Model — the minimum explanatory
         chain required to establish trust: Authority Origin,
         Authority Domain, Lineage, Evidence, Delegation
         (SUPPORTED)
TR-3     Trust Is Evaluated Not Propagated — trust may be
         informed by federation; trust itself remains a local
         act; a participant may receive Authority Provenance
         and still determine Trust Refused
TR-4     Federated Trust Chain — Advertise → Visible →
         Discover → Resolve → Verify Provenance → Establish
         Trust → Validate → Invoke (extends DIS-4 without
         altering it)
TR-5     Equivalent Understanding Requires Trust Evaluation —
         equivalent understanding is only possible when
         participants can evaluate the provenance of authority
         claims; equivalent trust OUTCOMES are not required;
         equivalent trust EVALUATION capability is required
PR-1..PR-6  Provenance Requirements — Authority Origin ("Who
         asserts this?"), Authority Domain ("Which Domain
         stands behind the claim?"), Lineage ("How did the
         declaration reach its present state?"), Evidence
         ("What supports the claim?"), Delegation ("Is
         authority direct or delegated?"), Integrity Context
         ("Can participants determine whether the declaration
         has changed?") — the architecture specifies the
         Integrity Requirement, not the Integrity Mechanism
FF-9     Provenance Failure — required provenance unavailable
         or cannot be evaluated → Typed Failure, Fail Closed
FF-10    Trust Failure — trust evaluation returns refusal →
         Typed Failure, Fail Closed
FF-3     Authority Failure (expanded) — authority origin cannot
         be established, or authority claims contradict
CL-9..CL-11  Conformance — Equivalent Provenance Context;
         Equivalent Authority Reading (equivalent provenance
         inputs → equivalent authority evaluation even if
         trust decisions differ); Equivalent Failure
         Classification
TM-A..TM-D  Candidate trust models evaluated in the RA-FED:5
         record — Visibility Implies Trust REJECTED (violates
         FG-4); Resolution Implies Trust REJECTED; Authority
         Provenance Model SUPPORTED; Local Trust Model
         PARTIALLY SUPPORTED (trust determination is local)
```

## Trust Layering (E-5)

```text
TR-LAYER-1  Trust Is Layered (RA-FED:5-RF-1-RF-2-
         RECONCILIATION-01, PART II):
         Layer A — Authority Trust: "May This Authority Be
           Accepted?" Inputs: Authority Origin, Authority
           Domain, Lineage, Evidence, Delegation, Integrity
           Context. Established through TR-1..TR-4. Output:
           Authority Accepted or Authority Rejected.
         Layer B — Use Trust: "May This Capability Be Used?"
           Inputs: Current Context, Policy, Access,
           Compatibility, Authority Trust. Established through
           INV-2. Output: Exercise Permitted or Exercise
           Refused.
         Integrated flow: Advertise → Visible → Discover →
         Resolve → Verify Provenance → Authority Trust → Type
         Match → Capability → Compatibility → Use Trust →
         Access → Invoke.
         Interpretation rule: TR-4 does not replace INV-2; it
         extends federation architecture upstream of INV-2.
         Consequences: equivalent understanding requires
         equivalent authority trust evaluation, not equivalent
         use decisions; local policy remains sovereign.
         RF-2 RESOLVED.
```

## Failure Doctrine (E-4)

```text
FR-CAN-1  Canonical Failure Registry FF-1..FF-10 (FF-1
          Advertisement, FF-2 Discovery, FF-3 Authority, FF-4
          Resolution, FF-5 Convergence, FF-6 Compatibility,
          FF-7 Policy, FF-8 Governance, FF-9 Provenance,
          FF-10 Trust)
OC-01B    Fail-closed operation class
CON-5     Failures are conditions, not records
```

---

# 3. Trust Doctrine Summary

## 3.1 The RA-FED:5 Trust Record (E-4)

`.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-trust-model-v1.md`
(D-17, SUBMITTED 2026-11-25) is the programme's governing trust record.

```text
Problem frame (L163–213): within a single Domain, Authority,
Evidence and Lineage are locally defined. Federation introduces
"How does a Domain evaluate authority claims made by another
Domain?" — a concern that cannot be answered by Visibility,
Discovery or Resolution, because each answers "What Exists?" and
not "Why Should It Be Trusted?" (L190–212).

Candidate trust models (L215–341):
  TM-A Visibility Implies Trust      REJECTED — violates FG-4
                                     (Participation Does Not
                                     Imply Trust)
  TM-B Resolution Implies Trust      REJECTED — resolution
                                     establishes access, not
                                     legitimacy
  TM-C Authority Provenance Model    SUPPORTED — trust derived
                                     from authority provenance
  TM-D Local Trust Model             PARTIALLY SUPPORTED — trust
                                     determination is local
  (TM-C and TM-D compose into the adopted posture: trust is
  evaluated locally from federated provenance.)

TR-1 Trust Requires Provenance (L350–380): equivalent
understanding of authority requires explanation of Origin
before Acceptance; trust depends upon provenance.

PR-1..PR-6 (L391–491): the six provenance requirements, each
phrased as a question the provenance must answer (see §6
Provenance Inventory). The architecture specifies the Integrity
Requirement and not the Integrity Mechanism (L481–491).

TR-2 Authority Provenance Model (L499–535): authority provenance
is the minimum explanatory chain required to establish trust;
the record enumerates five elements (Authority Origin, Authority
Domain, Lineage, Evidence, Delegation); Integrity Context is
carried by PR-6 and by TR-LAYER-1's Layer A input list (see U-1).

TR-3 Trust Is Evaluated Not Propagated (L541–583): trust may be
informed by federation; trust itself remains a local act; a
federation participant may receive Authority Provenance and
still determine Trust Refused. Determination: Trust is local;
Provenance is federated.

TR-4 Federated Trust Chain (L587–641): Advertise → Visible →
Discover → Resolve → Verify Provenance → Establish Trust →
Validate → Invoke; extends DIS-4 Visibility Chain without
altering it.

TR-5 Equivalent Understanding Requires Trust Evaluation
(L643–694): equivalent understanding is only possible when
participants can evaluate the provenance of authority claims.
Equivalent trust outcomes are NOT required; equivalent trust
evaluation capability IS required. Domain A may trust a claim
and Domain B reject it, provided both examined equivalent
provenance.

Failure extensions (L697–777): FF-3 Authority Failure expanded
(authority origin cannot be established, or authority claims
contradict); FF-9 Provenance Failure (required provenance
unavailable or cannot be evaluated → Typed Failure, Fail
Closed); FF-10 Trust Failure (trust evaluation returns refusal
→ Typed Failure, Fail Closed).

Cross-language evaluation (L779–824): Authority Provenance
survives language boundaries; Trust Evaluation survives language
boundaries; Language-Specific Trust fails neutrality
requirements.

CL-9..CL-11 (L826–882): Equivalent Provenance Context (equivalent
declarations → equivalent provenance context regardless of
language); Equivalent Authority Reading (equivalent provenance
inputs → equivalent authority evaluation even if trust decisions
differ); Equivalent Failure Classification (equivalent
provenance failures → Authority Failure or Provenance Failure
consistently).

Interim determinations (L885–938): TR-1..TR-5 all SUPPORTED.

Routed matters (§16, L979–1018): future security evaluation
routed (TLS/certificates/JWT/OAuth/crypto/identity providers
remain implementation concerns — L60–76); FF-1..FF-10 canonical
numbering confirmed by the RF-1 reconciliation (E-5).
```

## 3.2 TR-LAYER-1 — The Trust Layering Reconciliation (E-5)

`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md`,
PART II (L275–633), reconciles the apparent tension between INV-2
(Trust At Use) and TR-4 (Verify Provenance → Establish Trust):

```text
Finding (§5, L280–303): INV-2 and TR-4 appear to conflict.

Analysis (§6, L305–332): the concerns operate at different
architectural layers. TR-4 addresses Federated Authority Trust;
INV-2 addresses Use-Time Exercise Trust. Related, not equivalent.

Reconciliation principle (§7, L334–356): TR-LAYER-1 — Trust Is
Layered. Federation trust establishes whether external authority
claims may be accepted; use-time trust establishes whether a
capability will be exercised in the present context.

Layer definitions (§8, L358–467): Layer A / Layer B as recorded
in §2 Settled Inputs above. Note Layer A's input list carries
SIX elements — Authority Origin, Authority Domain, Lineage,
Evidence, Delegation, Integrity Context — while the trust
record's TR-2 chain enumerates five (Integrity Context carried
by PR-6 separately). See U-1.

Integrated validation flow (§9, L470–547): Advertise → Visible →
Discover → Resolve → Verify Provenance → Authority Trust → Type
Match → Capability → Compatibility → Use Trust → Access → Invoke.

Interpretation rule (§10, L549–578): TR-4 does not replace
INV-2; it extends federation architecture upstream of INV-2.

Consequences (§11, L580–604): equivalent understanding requires
Equivalent Authority Trust Evaluation; equivalent understanding
does not require Equivalent Use Decisions; local policy remains
sovereign.

Disposition (§12, L605–633): TR-4 and INV-2 are compatible; the
apparent conflict is resolved through layered trust; RF-2
RESOLVED.
```

TR-LAYER-1 was ratified at federation scope by ADR-0155
(AD-ADR-FED-01-SUBMISSION-01 §18: Layer A asks "May This Authority
Be Accepted?"; Layer B asks "May This Capability Be Used?" and
remains Local, Sovereign, Independent of federation arrangements).

## 3.3 The ECOS-F Trust Corpus (E-2)

Two ratified ECOS-F records carry trust representation and evaluation
prior art consumed as fixed inputs (numbering offset: CAND-0140 →
ADR-0134; CAND-0141 → ADR-0135).

### ADR-0134 — Federation Trust And Governance Alignment Model (Ratified)

```text
D-2  Trust Taxonomy (L412–476): trust posture expressed on a
     five-level directed scale — None / Limited / Moderate /
     Strong / Equivalent. Properties: directed (no symmetry),
     ordinal (capability ordering, not numeric scores),
     bounded (posture never enlarges an agreement), per-fabric
     (different levels in each direction permitted), NOT
     transitive (A→B and B→C never imply A→C; trust never
     derived through chains of other fabrics' trust
     relationships).
D-3  Trust Posture Record (L478–531): trust is recorded state,
     changing only through governed events; confidence derived
     from recorded evidence, never silent decay.
D-4  Trust Evaluation (L532–595): evaluation consumes recorded
     posture plus provenance evidence.
D-5  Trust ≠ Authority (L596–643): even Equivalent posture is
     never merged authority.
D-8  Trust Evolution (L762–869): governed Trust Event taxonomy;
     no event family outside governance moves posture.
D-11 Provenance And Trust (L975–1027): trust survives exchange
     through provenance preservation; trust evaluation consumes
     provenance READ-ONLY, never obeyed; provenance never
     becomes trust — "no quantity of favourable provenance
     writes a posture record". F11-OQ2 (provenance exchange
     boundary rules: mandatory, optional, restricted, private
     provenance) was left jointly Open — the provenance-exchange
     boundary side remains an exchange-agreement matter, NOT
     discharged by ADR-0134.
D-12 Boundary preservation (L1029–1121): consumed unchanged —
     ADR-0124 authority classes (Admissibility ≠ Acceptance);
     ADR-0130 XB-1..XB-6, per-fabric trust, provenance floor
     and minimisation, D-6 trust boundary, D-8 topology
     neutrality; ADR-0133 seven negations; topology never
     implies trust (F:11.23).
```

### ADR-0135 — Bridge Lattice Pattern (Ratified)

```text
Per-leg posture records with no bridge-level aggregation;
bridge governance and lifecycle records; four ownership
postures as a closed set. A Bridge is a deployment shape
(implementation-class under ADR-0155 topology doctrine)
participating in federation only when an interaction crosses
an authority boundary.
```

### ADR-0130 — Federated Discovery Exchange Model (Ratified)

```text
D-6  Trust evaluated per fabric; exchange consumes governance
     and trust metadata read-only; "Trust never crosses as
     authority" (L707–724).
D-5  Provenance preserved and extended, never replaced; the
     provenance floor and minimisation discipline (L644–670).
```

---

# 4. Trust Evidence Matrix

Evidence class legend: E-1 code, E-2 ADR, E-3 reconciliation record,
E-4 programme doctrine, E-5 authority instrument.

## Known

```text
K-1   TR-1: Trust Requires Provenance — trust depends upon
      provenance; origin explained before acceptance
      E-4  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
           registry-trust-model-v1.md L350–380;
           interim determination L889–897

K-2   TR-2: Authority Provenance Model — the minimum
      explanatory chain required to establish trust; the
      record enumerates five elements (Authority Origin,
      Authority Domain, Lineage, Evidence, Delegation)
      E-4  registry-trust-model-v1.md L499–535

K-3   PR-1..PR-6: the six provenance requirements — Authority
      Origin, Authority Domain, Lineage, Evidence, Delegation,
      Integrity Context — each phrased as a question; the
      architecture specifies the Integrity Requirement, not
      the Integrity Mechanism
      E-4  registry-trust-model-v1.md L391–491

K-4   TR-3: Trust Is Evaluated Not Propagated — trust may be
      informed by federation; trust itself remains a local
      act; a participant may receive Authority Provenance and
      still determine Trust Refused. Trust is local;
      provenance is federated
      E-4  registry-trust-model-v1.md L541–583, L909–917

K-5   TR-4: Federated Trust Chain — Advertise → Visible →
      Discover → Resolve → Verify Provenance → Establish
      Trust → Validate → Invoke; extends DIS-4 without
      altering it
      E-4  registry-trust-model-v1.md L587–641, L920–927

K-6   TR-5: Equivalent Understanding Requires Trust Evaluation —
      equivalent trust outcomes NOT required; equivalent
      trust evaluation capability IS required; Domain A may
      trust and Domain B reject provided both examined
      equivalent provenance
      E-4  registry-trust-model-v1.md L643–694, L930–938

K-7   FF-9 Provenance Failure and FF-10 Trust Failure: typed,
      fail closed; FF-3 Authority Failure expanded (origin
      cannot be established, or claims contradict)
      E-4  registry-trust-model-v1.md L697–777; E-5
           RF-1-RF-2-RECONCILIATION-01 PART I §3 (canonical
           FF registry)

K-8   CL-9..CL-11 conformance obligations: Equivalent
      Provenance Context; Equivalent Authority Reading (even
      if trust decisions differ); Equivalent Failure
      Classification
      E-4  registry-trust-model-v1.md L826–882

K-9   Cross-language neutrality: authority provenance and
      trust evaluation survive language boundaries;
      language-specific trust fails neutrality
      E-4  registry-trust-model-v1.md L779–824

K-10  TR-LAYER-1: Trust Is Layered — Layer A Authority Trust
      ("May This Authority Be Accepted?"; inputs include
      Integrity Context; established through TR-1..TR-4;
      output Authority Accepted/Rejected) vs Layer B Use Trust
      ("May This Capability Be Used?"; inputs Current Context,
      Policy, Access, Compatibility, Authority Trust;
      established through INV-2; output Exercise
      Permitted/Refused); TR-4 extends federation upstream of
      INV-2, does not replace it; equivalent understanding
      requires equivalent authority trust evaluation, not
      equivalent use decisions; local policy remains sovereign;
      RF-2 RESOLVED
      E-5  AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01
           §5–§13 (L275–633)

K-11  ADR-0155 adoption: TR-LAYER-1 ratified at federation
      scope (Layer A gates federated acceptance; Layer B
      local, sovereign, independent); participation = declared
      visibility + provenance carriage + CL-9..11 obligations;
      participation implies none of trust, authority,
      compatibility; provenance carriage routed to
      ADR-TRUST-01 (determination §21; discharged for the
      visibility-policy scope by ADR-0156 §23 — the carriage
      determination itself remains owed here)
      E-5  AD-ADR-FED-01-SUBMISSION-01 §§9–11, §18, §21;
      E-2  docs/adr/ADR-0155-federation-architecture-model.md
           D-4, D-9; E-5  AD-ADR-DISC-01-SUBMISSION-01 §23

K-12  ADR-0156: federated discovery exchange carries candidate
      references + governed provenance — preserved and
      extended, never replaced; exchange never carries
      authority, trust verdicts, interpretations or content
      copies; discovery failures classify at the boundary with
      FF-8 Governance Failure precedence (Boundary-Constructs
      Clarification)
      E-2  docs/adr/ADR-0156-registry-discovery-model.md
           D-4, D-7 (failure semantics); E-5
           AD-ADR-DISC-01-SUBMISSION-01 §§11, 14

K-13  ADR-0153: failure ownership precedence Discovery →
      Resolution → Trust → Compatibility, classified at the
      earliest applicable layer, exactly once; RG-5 federated
      resolution = Verify Provenance → Authority Trust →
      Regime Evaluation → Committed Result; authority scope
      SHALL NOT widen during resolution; RC-05 silent
      fallback ELIMINATED
      E-2  docs/adr/ADR-0153-registry-resolution-model.md
           (failure ownership; RG-5); E-5
           AD-ADR-RES-01-SUBMISSION-01 §§10, 15, 16, 17

K-14  ADR-0152: authority designation is the canonical locator
      anchor; designation-not-grant; addressing across
      authority boundaries is Federation Boundary Crossing and
      never transfers authority, trust or ownership
      E-2  docs/adr/ADR-0152-registry-addressability-model.md
           (locator model, federated addressability); E-5
           AD-ADR-ADDR-01-SUBMISSION-01 §§10, 13

K-15  ADR-0155 Boundary-Constructs Clarification: boundary
      construct failure precedes boundary evaluation — FF-8
      Governance Failure takes precedence where an interaction
      is constructed outside federation doctrine; a malformed
      federation boundary invalidates every downstream
      evaluation that depends upon it (extends ADR-0153
      failure ownership precedence without a new class)
      E-5  AD-ADR-FED-01-SUBMISSION-01 §15

K-16  ADR-0134 prior art (consumed as fixed inputs): five-level
      directed, non-transitive trust taxonomy (None/Limited/
      Moderate/Strong/Equivalent); Trust Posture Record as
      recorded state changed only through governed events;
      trust evaluation consumes provenance read-only;
      provenance never becomes trust; trust ≠ authority; F11-OQ2
      provenance-exchange boundary rules (mandatory, optional,
      restricted, private provenance) left jointly Open by
      ADR-0134 — an open lineage item this ADR's MUST/MAY
      determination touches
      E-2  docs/adr/ADR-0134-federation-trust-and-governance-
           alignment-model.md L412–476, L478–531, L532–595,
           L596–643, L762–869, L975–1027

K-17  ADR-0130/ADR-0135 prior art: trust evaluated per fabric;
      exchange consumes trust metadata read-only; trust never
      crosses as authority; provenance floor and minimisation;
      bridge per-leg posture records, no bridge-level
      aggregation; topology never implies trust
      E-2  docs/adr/ADR-0130-federated-discovery-exchange-
           model.md L644–670, L707–724;
           docs/adr/ADR-0135-bridge-lattice-pattern.md
           (posture records, ownership postures); ADR-0134
           L1108–1110 (boundary preservation verbatim)

K-18  Code conformance posture: the estate's federation
      readiness contract carries source/trust/conflict
      taxonomies with deterministic replay; the federation
      metadata bridge carries metadata carriage and
      distributed trust validation surfaces
      E-1  chorais/execution/registry_federation_readiness_
           contract.py L19–78 (taxonomies), L87
           (deterministic replay flag);
           chorais/execution/federation_metadata_bridge.py
           L239+ (metadata carriage), L416+ (distributed
           trust validation)

K-19  TR-LAYER-1 Layer A input list carries SIX elements
      (Authority Origin, Authority Domain, Lineage, Evidence,
      Delegation, Integrity Context — reconciliation act
      §8 L379–390) while the trust record's TR-2 chain
      enumerates FIVE (Integrity Context carried by PR-6
      separately — K-3). The six-element chain is the form
      restated by ADR-0155 D-4. The reconciliation posture
      (analysis / Authority question) is carried to D-TRUST-2.
      E-5  RECONCILIATION-01 §8 L379–390; E-4
           registry-trust-model-v1.md L499–535, L465–491;
           E-2  ADR-0155 D-4
```

## Unknown

```text
U-1   Provenance carriage MUST/MAY boundary at registry scope —
      the ratified doctrine establishes THAT provenance
      federates and that CL-9 requires equivalent provenance
      context, but no record determines the registry-scoped
      set of provenance elements that MUST travel (for
      equivalent trust evaluation, TR-5) versus MAY travel
      (advisory enrichment). ADR-0134's F11-OQ2 four-question
      boundary (mandatory/optional/restricted/private
      provenance) is Open lineage (K-16). Whether ADR-TRUST-01
      determines the carriage floor directly, adopts the
      six-element TR-2 chain as the floor, or routes
      enrichment to a future exchange-agreement act, is an
      analysis / Authority question (TQ-5).

U-2   Serialization, envelope, transport — explicitly out of
      scope by commission §7 (NATOS envelopes, JSON encodings,
      protocol bindings, message containers named and
      excluded; AC-TRUST-10 requires explicit deferral). Not
      an open architectural surface here; recorded so no
      downstream record treats carriage determination as
      format selection.

U-3   Trust Posture Record instantiation at registry scope —
      ADR-0134 owns posture records for the ECOS-F fabric
      estate (K-16); the registry programme owns TR-LAYER-1
      and TR-1..TR-5 (K-1..K-6). Whether registry-scope trust
      evaluation requires recorded posture state, or whether
      the Layer A gate evaluated from carried provenance
      suffices, is an analysis / Authority question (TQ-6,
      TQ-10).

U-4   Interaction with the ADR-0134 trust-level taxonomy —
      whether the five-level scale (None..Equivalent) is
      consumed, adapted or out of scope at registry scope is
      an analysis / Authority question (TQ-1, TQ-6).

U-5   Empirical cross-domain trust behaviour — no
      cross-implementation deployment exists; CRI-LT-1 scope
      (mirrors AD-PRR-01-01 §6 posture).
```

## Assumed

```text
A-1   The RA-FED:5 trust record (D-17) and the
      RF-1/RF-2 reconciliation act remain standing programme
      doctrine, unamended in substance (both consumed by
      ADR-0155 and ratified doctrine since; no conflicting
      record found in this discovery pass).

A-2   ADR-0134 and ADR-0135 remain ratified and unamended in
      substance (each self-declares amendment discipline; the
      boundary-preservation record K-17 confirms the consumed
      posture; no conflicting record was found).
```

---

# 5. Trust Boundary Review

Commission §8 explicit items, examined:

```text
TR-1 .. TR-5             K-1..K-6 (trust record; all interim
                         determinations SUPPORTED)
TR-LAYER-1               K-10 (reconciliation act §5–§13) and
                         K-11 (ratified at federation scope by
                         ADR-0155 determination §18)
PR-1 .. PR-6             K-3 (six provenance requirements, each
                         a question; Integrity Requirement not
                         Integrity Mechanism)
CL-9 .. CL-11            K-8 (equivalent provenance context /
                         authority reading / failure
                         classification)
FF-9, FF-10              K-7 (typed, fail closed); failure
                         ownership per K-13 (ADR-0153
                         precedence) with FF-8 boundary
                         precedence per K-15
Authority Trust          K-10, K-11 (Layer A) + K-13 (RG-5:
                         Authority Trust gate in federated
                         resolution) + K-4 (TR-3: evaluated,
                         never propagated)
Equivalent Trust
Evaluation               K-6 (TR-5), K-8 (CL-9..CL-11), K-10
                         (reconciliation §11: equivalent
                         authority trust evaluation required;
                         equivalent use decisions not)
Provenance Carriage      K-3, K-11 (routed here), K-12
                         (discovery-exchange provenance
                         carriage already determined),
                         K-16 (F11-OQ2 Open lineage); the
                         registry-scope MUST/MAY boundary is
                         Unknown U-1
```

Open trust surfaces carried to analysis (not answered here):

```text
T-1  What provenance MUST travel vs MAY travel across an
     authority boundary at registry scope (U-1; TQ-5) — and
     how the determination relates to F11-OQ2's Open
     four-question boundary (K-16).
T-2  Whether the TR-2 five-element chain and the
     TR-LAYER-1/ADR-0155 six-element chain reconcile into one
     canonical chain, and on what standing Integrity Context
     enters it (K-19; TQ-4).
T-3  Whether registry-scope trust evaluation requires recorded
     posture state (ADR-0134 Trust Posture Record lineage) or
     is a Layer A evaluation from carried provenance (U-3;
     TQ-6, TQ-10).
T-4  Failure-ownership placement of provenance and trust
     failures within the ADR-0153 precedence with the
     ADR-0155 FF-8 boundary-constructs clarification (K-7,
     K-13, K-15; TQ-8).
T-5  Cross-domain trust mechanics: what federates (provenance,
     per TR-3) vs what remains local (trust determination,
     trust refusal, use trust, policy — K-4, K-10, K-13, K-17).
```

---

# 6. Provenance Inventory

The six-element provenance chain (PR-1..PR-6; K-3, K-19), with each
element's ratified standing and its carriage posture as observed —
carriage DISPOSITION is an analysis / Authority question (U-1), not
answered here:

```text
PR-1  Authority Origin
      Question: "Who asserts this?" (L397–401)
      Standing: ratified provenance requirement; first element
      of the TR-2 chain (K-2) and Layer A input (K-19)
      Observed carriage posture: never stripped across
      boundaries (TR-3's participant "receives Authority
      Provenance"; CL-9 requires equivalent provenance
      context)

PR-2  Authority Domain
      Question: "Which Domain stands behind the claim?"
      (L409–417)
      Standing: ratified; ties provenance to the authority
      boundary model (ADR-0152 authority designation; ADR-0155
      Authority Domains as federation participants)

PR-3  Lineage
      Question: "How did the declaration reach its present
      state?" (L424–431)
      Standing: ratified; the declaration's path to present
      state; consumed with the ADR-0130 D-5 / ADR-0156 D-4
      floor (provenance preserved and extended, never
      replaced)

PR-4  Evidence
      Question: "What supports the claim?" (L439–445)
      Standing: ratified; supports the claim; read-only
      consumption per ADR-0134 D-11 (provenance weighed as
      evidence, never obeyed, never becoming trust)

PR-5  Delegation
      Question: "Is authority direct or delegated?" (L453–460)
      Standing: ratified; interacts with ADR-0152
      designation-not-grant and ADR-0153 authority-scope
      non-widening — delegation evidence must be evaluable
      without widening scope

PR-6  Integrity Context
      Question: "Can federation participants determine whether
      the declaration has changed?" (L469–477)
      Standing: ratified as the Integrity REQUIREMENT, not the
      Integrity Mechanism (L481–491); sixth element of Layer A's
      input list (K-19); carried by the trust record outside the
      TR-2 five-element enumeration — the reconciliation posture
      is carried to analysis (T-2)

Cross-doctrine floors already ratified (consumed, not re-derived):
      ADR-0130 D-5 provenance floor and minimisation; ADR-0156
      D-4 exchange carries governed provenance preserved and
      extended, never replaced; ADR-0134 D-11 trust evaluation
      consumes provenance read-only and provenance never
      becomes trust; CON-2/CL-9 equivalence applies to
      provenance context, not to provenance encoding
      (encoding/serialization is commission-out-of-scope, U-2)
```

---

# 7. Sources Examined

```text
Doctrine (E-2)
  docs/adr/ADR-0134-federation-trust-and-governance-
    alignment-model.md                       (key determinations
    read: D-2, D-3, D-4, D-5, D-8, D-11, D-12 with locators)
  docs/adr/ADR-0130-federated-discovery-exchange-model.md
                                             (D-5, D-6 locators
    carried from CAND-0155/0156 evidence)
  docs/adr/ADR-0151-registry-identity-model.md
  docs/adr/ADR-0152-registry-addressability-model.md
  docs/adr/ADR-0153-registry-resolution-model.md
  docs/adr/ADR-0154-resolution-overlay-reconciliation.md
  docs/adr/ADR-0155-federation-architecture-model.md
  docs/adr/ADR-0156-registry-discovery-model.md

Programme records (E-4 / E-5)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-trust-model-v1.md               (D-17; sections 1–17
    read this cycle with locators: problem frame, TM-A..TM-D,
    TR-1..TR-5, PR-1..PR-6, FF-3/FF-9/FF-10, CL-9..CL-11,
    interim determinations, routed matters)
  .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
    AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md
                                             (PART II §5–§13 read
    this cycle with locators)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-federation-model-v1.md          (FED-1..FED-4,
    payload posture; locators carried from CAND-0155 evidence)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-convergence-model-v1.md         (CON-1..CON-7, FF
    framework; locators carried from CAND-0155 evidence)
  ADR-TRUST-01-COMMISSION-01                 (filed
    programme-history record; verified intact)
  AD-ADR-FED-01-SUBMISSION-01                (filed; §§9–11, §18,
    §21)
  AD-ADR-DISC-01-SUBMISSION-01               (filed; §23)
  AD-ADR-RES-01-SUBMISSION-01                (filed; §§10, 15–17)
  AD-ADR-ADDR-01-SUBMISSION-01               (filed; §§10, 13)
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
    prr-01-findings-v1.md                    L751–800
  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
    adr-catalogue-01.md

Code (E-1)
  chorais/execution/registry_federation_readiness_contract.py
                                             (taxonomies L19–78,
    replay flag L87; locators carried from session-log §12)
  chorais/execution/federation_metadata_bridge.py
                                             (carriage L239+,
    trust validation L416+; locators carried from §12/§14)
```

---

# 8. Authority Observation

No position is adopted in this package.

The discovery establishes that the trust question is substantively
answered by ratified doctrine — TR-1..TR-5 (trust requires provenance;
trust is local and evaluated, never propagated; the federated trust
chain; equivalent trust evaluation capability), PR-1..PR-6 (the six
provenance requirements), TR-LAYER-1 (Layer A authority trust / Layer B
use trust, ratified at federation scope), CL-9..CL-11, and the failure
classes FF-3/FF-9/FF-10 — with ECOS-F prior art (ADR-0134's trust
taxonomy, posture records and provenance-never-becomes-trust rule;
ADR-0130's per-fabric evaluation and provenance floor) consumed as
fixed inputs. The remaining surfaces are determination and
classification work: the registry-scoped provenance-carriage
MUST/MAY boundary (touching ADR-0134's Open F11-OQ2 lineage), the
five-vs-six-element chain reconciliation, the trust-evaluation surface
model, failure-ownership placement under the ADR-0153 precedence with
the FF-8 clarification, and the explicit deferral of serialization,
envelope and transport selection required by AC-TRUST-10.

Whether those surfaces receive the determinations recommended by the
analysis package — and what the Authority adopts — is reserved to
D-TRUST-2, D-TRUST-3 and the Authority's disposition of ADR-TRUST-01.

```text
No position is adopted.
```
