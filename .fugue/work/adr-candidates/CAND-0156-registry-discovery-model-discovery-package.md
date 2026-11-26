# ADR Context Package — Registry Discovery Model
## CAND-0156 Discovery Package (Deliverable D-DISC-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-DISC-01 — Registry Discovery Model
**Artefact:** CAND-0156-registry-discovery-model-discovery-package.md
**Commission Deliverable:** D-DISC-1 (`adr-disc-01-discovery.md`) per ADR-DISC-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0156 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0155 — and the candidate corpus — CAND-0155 packages, with CAND-0151–CAND-0155's candidates consumed by promotion and only their packages retained — is 0155, so next free is 0156, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-DISC-01-COMMISSION-01
- Source Refs: ADR-DISC-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01 (§21 routing of per-relationship visibility); ADR-0151..0155; ADR-0126 (Discovery Model, Ratified); ADR-0129 (Distributed Discovery Model, Ratified); ADR-0130 (Federated Discovery Exchange Model, Ratified); ADR-0133 (Visibility Model, Ratified); RA-FED:5 discovery-model record (D-15: DIS-5..DIS-8); PRR-01 findings; ARM-01; adr-catalogue-01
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
ADR-DISC-01-COMMISSION-01 §12:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Registry Discovery Model,
containing the discovery outputs required by commission §7:

```text
Discovery Doctrine Summary
Discovery Evidence Matrix
Visibility Review
Discovery Surface Inventory
```

The governing question — *how do visible declarations become
discoverable candidates, preserving fail-closed behaviour, equivalent
understanding, authority locality and discovery independence* — is an
analysis and Authority question. This package is read-only with respect
to architecture. Commission §9 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Resolution
The ADR SHALL NOT redefine Federation
The ADR SHALL NOT authorise implementation
```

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
          Locator / Discovery Expression); L4 Discovery Expression
          = candidate-generation constructs owned by the discovery
          layer; Discovery Expression ≠ Locator (determinism of
          intent distinguishes them); authority designation is the
          canonical locator anchor
ADR-0153  Resolution = Authority Consultation under canonical
          regimes RG-1..RG-5; discovery produces candidates;
          resolution consults authority; Failure Ownership
          precedence Discovery → Resolution → Trust →
          Compatibility, earliest applicable layer, exactly one FF
          class per failure; discovery failures are FF-classified
          through FR-CAN-1
ADR-0154  Declaration Admission Governance — pre-resolution
          infrastructure (construct → ingest → validate →
          arbitrate → coerce precedes Discovery); DAG is NOT
          Discovery and SHALL NOT construct candidate sets
ADR-0155  Federation = interaction among independent Authority
          Domains across an authority boundary (FED-4 test);
          visibility federates; authority and trust remain local;
          participation = declared visibility + provenance carriage
          + CL-9..11; participation implies none of trust,
          authority, compatibility; per-relationship visibility
          policy, discovery policy and discovery surfaces ROUTED
          to ADR-DISC-01 (determination §21)
```

## Standing RA-FED:5 Doctrine (E-4)

```text
DIS-5  Authority Visibility Model — a Domain may expose
       Visibility without exposing Authority or transferring
       Authoritative State
DIS-6  Visibility ≠ Discoverability
DIS-7  Discoverable ≠ Resolvable
DIS-8  Federated Discovery chain: Domain advertises →
       Visibility → Discovery → Candidates → Resolution
       consults Authority → Authoritative Declared State
CON-2  Equivalent Understanding = equivalent interpretation,
       resolution, validation and failure outcomes for
       equivalent declared state
INV-4  Discover → Bind → Resolve → Validate → Invoke;
       boundary = the validated reference (RA-API:4 canon)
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

# 3. Discovery Doctrine Summary

## 3.1 The ECOS-F Discovery Corpus (E-2)

Four ratified records form the discovery lineage. None has been
amended or superseded; each carries addendum-only annotations at most.

### ADR-0126 — Discovery Model (Ratified 2026-11-11)

```text
D-1  Discovery = Candidate Knowledge Construction
     (L291–376; L305). "Progressive construction of
     contextual candidate knowledge states through query,
     traversal, activation and context accumulation."
     NOT Search, NOT Understanding, NOT Storage, NOT
     Explanation, NOT Interpretation (L307–314).
     "Discovery finds / Understanding interprets / Persona
     communicates" (L328–332).

D-3  Discovery Results = candidate sets of REFERENCES,
     never Understanding outputs, never value copies
     (L487–488; L520–524). Five provenance classes,
     including the Filter Trail (L531–543).

D-4  Canonical pipeline (L576–594):
       1. Governance Filter — fail-closed, first;
          "never by discovery itself. Discovery cannot
          self-authorise" (L577–579, L599–603)
       2. Collection Filter — narrows, never widens;
          collections do not perform the filtering,
          discovery applies their structure
          (L581–583, L605–610)
       3. Discovery Execution
       4. Candidate Set
       5. Understanding Input (L591–593)
     Monotonic narrowing (L640–647); "Ordering is
     canonical, not optional" (L649–654).

D-6  Visibility is consumed, never owned (L724–799;
     L726). Multi-collection semantics: "scope
     intersects, visibility unions, denial fails closed"
     (L787–788).

Deferred at ratification:
  cross-lattice discovery → exchange foundations
  (F9-FC3, L1067–1069); distributed discovery
  execution → distributed fabric (F9-FC4,
  L1071–1073). Both deferrals were received by
  ADR-0129/ADR-0130.

ABSENT: discovery expressions; per-relationship
visibility; any federated discovery content.

Later annotation: ACA-10 (L1428–1438) composes the
pipeline's fail-closed doctrine with the Resolution
Failure Doctrine — addendum only.
```

### ADR-0129 — Distributed Discovery Model (Ratified 2026-11-12)

```text
D-1  Discovery Partition = Node-Local Execution Scope
     Of One Logical Discovery Concern (L335–346);
     partitions are dynamic, not nameable by domain,
     workload or topic (L358–361); a partition is not a
     data shard, ownership domain, visibility boundary,
     collection or semantic partition (L365–385).

D-2  "Discovery executes where the Discovery capability
     is advertised, and semantics do not move with it"
     (L393–404); canonical pipeline and its disciplines
     hold identically at every contributing node
     (L428–438).

D-4  Candidate Knowledge Construction executes across
     nodes; the candidate set remains ONE logical
     artefact — union of requester-visible node
     contributions under monotonic narrowing (L525–544);
     node contributions are execution intermediates,
     never separate result sets (L554–560).

D-5  Visibility enforced at every contributing node;
     authority consumed, never delegated (L586–599);
     denial fails closed with content-free denial
     records (L596–599); "the same requester and
     artefact yield the same visibility outcome
     wherever evaluated" (L613–616).

D-8  Degradation: provenance-complete subset completion
     or suspension — "never silently widens visibility
     or weakens filters" (L801–838); suspend/resume
     preferred over permanent failure (L851–859).

Explicitly excluded: cross-fabric traversal
     (L515–518) — deferred to the exchange model.
```

### ADR-0130 — Federated Discovery Exchange Model (Ratified 2026-11-12)

```text
D-1  Discovery Exchange = the governed cross-lattice
     discovery capability between independent Knowledge
     Fabrics; "not a new discovery type, not a knowledge
     exchange duplication and not a pipeline stage"
     (L326–333).

D-3  Exchange responses carry candidate REFERENCES with
     governed provenance — "never knowledge content
     copies, knowledge mutations, governance acts,
     interpretations, trust verdicts, acceptance
     decisions, or live context state" (L524–532);
     "Discovery Exchange returns references; how a
     reference is later resolved, imported or shared is
     not discovery's act" (L535–544).

D-4  "Visibility is enforced at the source fabric, under
     source governance, and re-joined at the requesting
     fabric" (L576–597); the two inabilities — a
     requesting fabric "gains no visibility its own
     governance does not grant" nor "the source fabric
     denies" (L599–608).

D-6  Trust is evaluated per fabric; exchange consumes
     governance and trust metadata read-only; "Trust
     never crosses as authority" (L707–724).

Exchange semantics:
  Exchange Request = Ratified Discovery Request +
    Exchange Directive (L397–428); composition at the
    Discovery Execution boundary; local candidates ∪
    admitted remote candidates (L430–443).
  XB-1  a source fabric never answers an exchange
        request outside its own governance filter —
        fail closed (L448–451)
  XB-2  cross-lattice admission is the INTERSECTION of
        the two admissibility decisions — never unioned
        across the boundary (L452–458)
  XB-4  "exchange never widens any filter stage, never
        re-opens a closed local filter" (L463–466)
  three participation gates: Relationship, Alignment
    ("Level 0 (No Trust) denies discovery entirely",
    L485–489), Requester Admissibility (L476–495)

D-5  Provenance is preserved and extended, never
     replaced; a subclass within the five ADR-0126
     classes, not a sixth class (L644–670).

D-7  Failure: "Exchange degrades fail-closed, records
     everything" (L777–786); local primacy — a consumer
     can always distinguish "no local candidates" from
     "local candidates, exchange unavailable" (L787–791);
     participant failure is UNAVAILABILITY, recorded
     distinctly from denial (L792–796); "A response is
     complete per participant or absent: there is no
     silently truncated exchange response" (L795).

D-8  "Distribution is within-lattice; federation is
     cross-lattice" (L856–925).

Per-relationship semantics present but unnamed:
  "an explicit, revocable agreement … an exchange
  relationship never automatically grants visibility"
  (L344–351); "federation establishes governed
  cooperation and never automatically grants visibility
  or discovery" (L371–375); trust/governance "jointly
  determine the effective exchange relationship, per
  relationship" (L1305–1306).

ABSENT: "discoverability" as a term; discovery
expressions; equivalent-understanding doctrine.
```

### ADR-0133 — Visibility Model (Ratified 2026-11-12)

```text
D-1  "Visibility is the governed determination of what
     may be seen — a first-class architectural capability
     that classifies governed artefacts and evaluates
     requester access under governance authority, present
     at every point of access in the fabric" (L409–412);
     three layers: classification / evaluation /
     authority (L417–428).
     Seven negations: Not An Authority, Not Governance,
     Not An Artefact Class, Not A Pipeline Stage, Not
     Trust, Not Acceptance, Not A Permission Mechanism
     (L430–471).

D-4  "Visibility is monotonically narrowing: derivation,
     composition, exchange and traversal may only narrow
     what visibility permits, never widen it" (L644–647).

Composition principle: "Union operates within one
     governance authority's admission decision;
     intersection operates wherever composition crosses
     authorities" (L683–685).

D-9  "Visibility fails closed everywhere: missing,
     ambiguous, contradictory or unevaluable visibility
     denies access" (L940–943); "Unavailable ≠ Denied"
     (L967–973).

Cross-mesh: XB-1 source-enforced visibility; XB-2
     intersection admission — "visibility evaluated per
     fabric and never unioned across the boundary"
     (L786–847; L794–797).

Rejected: federated visibility authority — "a unified
     visibility plane is trust laundering through policy"
     (OC-5 L367–375; AR-5 L1401–1408).

Ratified grain: requester-RELATIVE evaluation at access
     (L283–288; L569–572) — per-relationship visibility
     policy is ABSENT as a concept (closest: per-fabric
     exchange agreements in ADR-0130).

Consumes ADR-0126 unchanged (L1177–1180). No discovery
expressions.
```

## 3.2 The RA-FED:5 Discovery Record (E-4)

```text
DIS-5  Authority Visibility Model (registry-discovery-
       model-v1.md L645–704) — a Domain may expose
       Visibility without exposing Authority or
       transferring Authoritative State.
DIS-6  Visibility ≠ Discoverability (L714–770).
DIS-7  Discoverable ≠ Resolvable (L776–815).
DIS-8  Federated Discovery chain (L824–875): Domain
       advertises → Visibility → Discovery → Candidates
       → Resolution consults Authority → Authoritative
       Declared State.
Routed matters (L1074–1121): CRI-1 interactions.
```

## 3.3 Wave 2 Predecessor (E-5)

AD-ADR-FED-01-SUBMISSION-01 established the federation frame this
ADR operates inside: visibility federates; authority and trust
remain local; participation = declared visibility + provenance
carriage + CL-9..11; participation ≠ acceptance ≠ trust ≠
convergence; the FED-4 test determines engagement; and — material
to this ADR — §21 explicitly routed **per-relationship visibility
policy, discovery policy and discovery surfaces** to ADR-DISC-01.

---

# 4. Discovery Evidence Matrix

Evidence class legend: E-1 code, E-2 ADR, E-3 reconciliation record,
E-4 programme doctrine, E-5 authority instrument.

## Known

```text
K-1   Discovery = Candidate Knowledge Construction;
      results are candidate sets of references, never
      Understanding outputs or value copies; canonical
      non-reorderable pipeline with monotonic narrowing
      and fail-closed discipline
      E-2  docs/adr/ADR-0126-discovery-model.md
           L291–376, L487–488, L520–524, L576–654

K-2   Governance Filter is first and fail-closed;
      discovery cannot self-authorise; Collection Filter
      narrows never widens; collections do not filter,
      discovery applies their structure
      E-2  ADR-0126 L576–616, L605–610, L674–679

K-3   Visibility is consumed, never owned; "scope
      intersects, visibility unions, denial fails closed"
      E-2  ADR-0126 L724–799, L787–788

K-4   Visibility = the governed determination of what may
      be seen; monotonically narrowing; union within one
      authority, intersection across authorities; fails
      closed everywhere; Unavailable ≠ Denied; NOT a
      pipeline stage; unified visibility plane rejected
      ("trust laundering through policy")
      E-2  docs/adr/ADR-0133-visibility-model.md
           L409–471, L644–647, L683–685, L940–973,
           L430–471, L367–375, L1401–1408

K-5   Distributed discovery: one logical concern, node-
      local execution scopes; candidate set remains one
      logical artefact (union of requester-visible node
      contributions under monotonic narrowing); visibility
      enforced at every node; same requester+artefact
      same outcome wherever evaluated; degradation never
      widens visibility or weakens filters
      E-2  docs/adr/ADR-0129-distributed-discovery-model.md
           L335–346, L393–438, L525–560, L586–616,
           L613–616, L801–838

K-6   Federated exchange: governed cross-lattice discovery
      capability; responses carry candidate references
      with governed provenance, never content copies,
      interpretations, trust verdicts or authority;
      visibility enforced at source under source
      governance; intersection admission (XB-2); exchange
      never widens filters (XB-4); trust never crosses as
      authority; provenance preserved and extended never
      replaced; fail-closed degradation with local primacy
      and no silent truncation; distribution within-lattice
      vs federation cross-lattice
      E-2  docs/adr/ADR-0130-federated-discovery-exchange-model.md
           L326–339, L524–544, L576–608, L707–724,
           L397–495, L644–670, L777–814, L856–925

K-7   Per-relationship exchange semantics exist in the
      corpus (unnamed as such): explicit revocable
      agreements; exchange relationships never
      automatically grant visibility or discovery; trust +
      governance jointly determine the effective exchange
      relationship per relationship; Level 0 (No Trust)
      denies discovery entirely
      E-2  ADR-0130 L344–351, L371–375, L476–495,
           L485–489, L1305–1306

K-8   DIS-6/DIS-7/DIS-8 ratified at programme level;
      DIS-8 chain = advertise → visibility → discovery →
      candidates → resolution consults authority
      E-4  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
           registry-discovery-model-v1.md L714–770,
           L776–815, L824–875

K-9   ADR-0155 adopted frame and routing: visibility
      federates; participation model (declared visibility +
      provenance + CL-9..11; implies none of trust/
      authority/compatibility); Not-Federation Clarification
      (aggregators, caches etc. not federation merely by
      existing); per-relationship visibility policy,
      discovery policy and discovery surfaces routed to
      ADR-DISC-01
      E-5  AD-ADR-FED-01-SUBMISSION-01 §§6–11, §21;
      E-2  docs/adr/ADR-0155-federation-architecture-model.md
           D-1, D-3, D-4, D-10

K-10  ADR-0152 L4: Discovery Expression = candidate-
      generation construct owned by the discovery layer;
      Discovery Expression ≠ Locator (determinism of
      intent); resolution begins after candidates commit
      (ADR-0153 discovery/resolution boundary; D-9)
      E-2  docs/adr/ADR-0152-registry-addressability-model.md
           (layer model); docs/adr/ADR-0153-registry-
           resolution-model.md L627–640

K-11  DAG ≠ Discovery: Declaration Admission Governance
      precedes Discovery and SHALL NOT construct candidate
      sets
      E-2  docs/adr/ADR-0154-resolution-overlay-
           reconciliation.md D-1, D-2

K-12  Candidate Set is a ratified architectural concept
      with a three-state lifecycle (Unrealised →
      Realised-Empty → Realised), frozen-at-realisation
      ordering carried as replay input, verbatim reference
      carriage (no identity minting, no resolution),
      loud refusal of fabricated source markers,
      Realised-Empty first-class, and NR-2/NR-8 boundaries
      (never selects, resolves or admits; no trust or
      governance evaluation here)
      E-1  chorais/execution/candidate_set_contract.py
           L1–34 (docstring; NR-1..NR-8), L63–67 (frozen
           ordering note), L70–75 (lifecycle), L90–108
           (Candidate verbatim reference), L110–146
           (CandidateSet invariants), L149–164 (validate:
           carriage only), L167–181 (fabricated markers
           refused)
      Prior art: ADR-0104 §7.3–§7.4 (referenced in code)

K-13  Collections are not Candidate Sets (ADR-0106 P-1);
      projection determines what is exposed, not what
      exists; empty results are first-class and never
      converted into synthetic results or fabricated
      candidates
      E-1  chorais/execution/collection_semantics.py
           L116–120 (COLLECTION_IS_NOT_CANDIDATE_SET_NOTE),
           L133–137 (PROJECTION_EXPOSURE_NOTE),
           L140–145 (EMPTY_SET_RULE_NOTE)

K-14  Observed "registry discovery" in the estate is
      declaration INGESTION, not knowledge discovery:
      entry-point scanning, manifest ingestion, precedence
      evaluation and hub construction
      E-1  chorais/execution/discovery.py L149–256
           (RegistryExtensionLoader: scan_entry_points,
           boundary/precedence/governance/shim/federation
           diagnostics), L683–724 (RegistryCategoryLoader),
           L851–1240 (RuntimeRegistryHubBuilder: with_*,
           _ingest_scena_manifest, _ingest_pipe_manifest,
           _ingest_pipe_chain_manifest), L2048
           (discover()), L2182
           (_evaluate_discovery_precedence_authoritative)

K-15  Corpus prior art consumed as fixed inputs by the
      visibility model: ADR-0124 (governance visibility),
      ADR-0125 (Collection Model), ADR-0126 (pipeline),
      ADR-0127/0128 (discovery context/ranking)
      E-2  docs/adr/ADR-0133 L78–84 (fixed-input list);
           ADR-0133 consumes ADR-0126 unchanged L1177–1180

K-16  PRR-01 posture: discovery federates (DIS-8, INV-4)
      as part of the Single Logical Surface finding;
      Architecture Discovery COMPLETE
      E-3  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
           prr-01-findings-v1.md L751–800
```

## Unknown

```text
U-1   Per-relationship visibility policy SCHEMA — the corpus
      establishes that per-relationship exchange agreements
      exist (K-7) and ADR-0155 routed the policy here, but
      no policy syntax/grammar exists anywhere (ADR-0130
      ratifies no expression language; ADR-0133 declares
      storage/indexing/caching technologies non-goals,
      L1241–1242). Whether grammar is architecture or
      implementation-class is an analysis / Authority
      question.

U-2   Discovery expression grammar — ADR-0152 owns the L4
      layer definition; no expression syntax is ratified
      anywhere (ADR-0126 requests carry "Intent", L387;
      ADR-0130 requests carry identity/intent/scope/
      strategy/perspective, L399–404 — no language).
      Unknown here by design; whether ADR-DISC-01 must
      author grammar or explicitly defer is an analysis /
      Authority question.

U-3   Ranking/analytics surfaces (ADR-0128/0131) — outside
      this ADR's commission; their interaction with
      candidate construction is not re-derived here.

U-4   Empirical federated discovery behaviour — no
      cross-implementation deployment exists; CRI-LT-1
      scope (mirrors K-16 / AD-PRR-01-01 §6 posture).

U-5   Registry-side naming divergence disposition — K-14
      shows the estate's "discovery" module performs
      ingestion; whether the divergence requires any
      future alignment action is an analysis / Authority
      question (no implementation authorised by this ADR
      regardless).
```

## Assumed

```text
A-1   The four ECOS-F discovery records (ADR-0126/0129/
      0130/0133) remain ratified and unamended in substance
      (each self-declares amendment discipline; sub-agent
      full-read verification, see §7 Sources). No
      conflicting record was found.

A-2   The estate's registry-declaration lineage
      (discovery.py) and the knowledge-discovery lineage
      (candidate_set_contract.py, collection_semantics.py)
      are distinct surfaces of the same architectural
      discovery concern as characterised in K-12/K-14 —
      asserted from code reading; the architectural
      classification is an analysis question.
```

---

# 5. Visibility Review

Commission §8 explicit items bearing on visibility, examined:

```text
Visibility Federates   K-9 (ADR-0155 D-3; determination §9)
                       — authority and trust remain local;
                       what becomes visible is what the
                       domain declares visible.
DIS-6                  K-8 — Visibility ≠ Discoverability
                       (E-4; ratified programme doctrine)
DIS-7                  K-8 — Discoverable ≠ Resolvable
Per-Relationship
Visibility             K-7 (corpus: unnamed per-relationship
                       exchange semantics) + K-9 (explicitly
                       routed here by determination §21) +
                       ADR-0133's ratified grain
                       (requester-relative, K-4). The
                       relationship between these two grains
                       is an analysis question (DQ-10).
Visibility vs
Discovery              K-1, K-3, K-4 — visibility is consumed
                       by discovery, never owned by it, and
                       is not a pipeline stage (ADR-0133
                       negation).
```

Open visibility surfaces carried to analysis (not answered here):

```text
V-1  Can something be visible but not discoverable, and
     vice versa, under the ratified DIS-6 distinction —
     with what boundary semantics?
V-2  Per-relationship visibility: can participation and
     discoverability vary by relationship, and how does
     such variation reconcile ADR-0133's requester-relative
     evaluation grain with ADR-0130's per-relationship
     exchange agreements?
V-3  Visibility constraints vs the two canonical filter
     stages: is visibility a third filter, or the consumed
     substrate of all stages?
```

---

# 6. Discovery Surface Inventory

Recorded discovery-surface classes and their evidence posture:

```text
Local Discovery
    The canonical ADR-0126 pipeline executing within one
    governance authority (K-1, K-2, K-3). The estate's
    candidate-set and collection contracts are its
    conformance posture (K-12, K-13).

Distributed Discovery (within one fabric)
    One logical concern executing across node-local
    scopes; candidate set remains one logical artefact;
    visibility enforced at every node (K-5, ADR-0129).

Federated Discovery (cross-authority)
    The Discovery Exchange construct (K-6, ADR-0130) +
    the DIS-8 chain (K-8) + ADR-0155 boundary rules
    (K-9). Engagement determined by the FED-4 test.

Aggregated Discovery
    No dedicated doctrine record. Under the ADR-0155
    Not-Federation Clarification (K-9), aggregation over
    multiple sources within one authority domain is a
    deployment shape of local discovery — and the
    estate's registry-declaration aggregation
    (discovery.py hub construction) is Declaration
    Admission Governance territory (K-14; K-11), not
    ADR-0126 discovery. Classification is an analysis /
    Authority question.

Projected Discovery
    Projection determines what is exposed, not what
    exists (K-13; ADR-0106 §13.3 per code note).
    Whether projection is a surface class or a view
    discipline over results is an analysis / Authority
    question.

Registry-Declaration Ingestion ("discover()" in
    discovery.py)
    Observed as entry-point scanning + manifest
    ingestion + precedence evaluation into hub
    construction (K-14). Under K-11 this is DAG
    territory, not discovery — a recorded naming
    divergence with no disposition (U-5).
```

---

# 7. Sources Examined

```text
Doctrine (E-2)
  docs/adr/ADR-0126-discovery-model.md        (full read,
    sub-agent verified; locators cited)
  docs/adr/ADR-0133-visibility-model.md       (full read,
    sub-agent verified; locators cited)
  docs/adr/ADR-0129-distributed-discovery-model.md
                                              (full read,
    sub-agent verified; locators cited)
  docs/adr/ADR-0130-federated-discovery-exchange-model.md
                                              (full read,
    sub-agent verified; locators cited)
  docs/adr/ADR-0151-registry-identity-model.md
  docs/adr/ADR-0152-registry-addressability-model.md
  docs/adr/ADR-0153-registry-resolution-model.md
  docs/adr/ADR-0154-resolution-overlay-reconciliation.md
  docs/adr/ADR-0155-federation-architecture-model.md

Programme records (E-4 / E-5)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-discovery-model-v1.md            (D-15; cited
    locators carried from CAND-0155 evidence gathering)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
    adr-catalogue-01.md
  ADR-DISC-01-COMMISSION-01 (filed programme-history record)
  AD-ADR-FED-01-SUBMISSION-01 (filed; §21 routing)
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
    prr-01-findings-v1.md                     L751–800

Code (E-1)
  chorais/execution/candidate_set_contract.py (full read)
  chorais/execution/collection_semantics.py   (notes L112–155
    verbatim; structure L155–657)
  chorais/execution/discovery.py              (structure and
    discovery/ingestion surfaces; cited locators)
```

---

# 8. Authority Observation

No position is adopted in this package.

The discovery establishes that the discovery question is
substantively answered by the ratified ECOS-F discovery corpus —
ADR-0126 (candidate construction and pipeline), ADR-0129
(distribution), ADR-0130 (federated exchange), ADR-0133
(visibility) — and by programme doctrine DIS-6/DIS-7/DIS-8 and
ADR-0155. The remaining surfaces are ratification and
classification work: the discovery definition at registry scope,
the visibility/discoverability boundary semantics, the
candidate-construction model, per-relationship visibility policy
(explicitly routed here), the discovery-expression role, the
filter model, and the discovery-surface classification — including
the recorded naming divergence between registry-declaration
ingestion and discovery.

Whether those surfaces receive the determinations recommended by
the analysis package — and what the Authority adopts — is reserved
to D-DISC-2, D-DISC-3 and the Authority's disposition of
ADR-DISC-01.

```text
No position is adopted.
```
