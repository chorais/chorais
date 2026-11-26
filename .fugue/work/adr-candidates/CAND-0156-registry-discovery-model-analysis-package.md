# Architecture Analysis Package — Registry Discovery Model
## CAND-0156 Analysis Package (Deliverable D-DISC-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-DISC-01 — Registry Discovery Model
**Artefact:** CAND-0156-registry-discovery-model-analysis-package.md
**Commission Deliverable:** D-DISC-2 (`adr-disc-01-analysis.md`) per ADR-DISC-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-DISC-01-COMMISSION-01
- Inputs: CAND-0156 Discovery Package (D-DISC-1); ADR-DISC-01-COMMISSION-01 §6 mandatory questions DQ-1..DQ-10; §8 explicit review items
- Disposition Authority: external

---

# 1. Problem (Bounded)

The commission governing question (ADR-DISC-01-COMMISSION-01 §4):

```text
How do visible declarations become discoverable candidates?
```

while preserving:

```text
Fail-Closed Behaviour
Equivalent Understanding
Authority Locality
Discovery Independence
```

The commission's Authority Observation (§11) bounds the problem
precisely: the central concern is **Candidate Construction**, not
Authority. The discovery package (D-DISC-1 §8) established that the
discovery question is substantively answered by the ratified ECOS-F
discovery corpus (ADR-0126/0129/0130/0133), programme doctrine
DIS-6/DIS-7/DIS-8, and ADR-0155. The bounded problem is therefore
ratification and classification:

```text
1.  Determine what discovery IS and IS NOT at registry
    scope (DQ-1).
2.  Determine the visibility / discoverability boundary in
    both directions (DQ-2).
3.  Determine the candidate-construction model (DQ-3).
4.  Determine the federated-discovery model (DQ-4).
5.  Determine the discovery-expression role relative to
    references, locators and resolution (DQ-5).
6.  Determine the filter model — governance, collection,
    visibility, participation (DQ-6).
7.  Map discovery failures onto FR-CAN-1 without new
    classes (DQ-7).
8.  Determine the equivalent-understanding model across
    discovery surfaces (DQ-8).
9.  Classify discovery surfaces: architectural vs
    implementation-class (DQ-9).
10. Determine per-relationship visibility policy —
    explicitly routed here by AD-ADR-FED-01-SUBMISSION-01
    §21 (DQ-10) — or route it explicitly onward.
```

Constraints honoured throughout (commission §9): no redefinition of
Identity, Addressability, Resolution or Federation; no implementation
authorised.

---

# 2. Discovery Definition Analysis (DQ-1)

## 2.1 The Ratified Core

ADR-0126 fixes the definition (D-DISC-1 K-1):

```text
Discovery = Candidate Knowledge Construction

A governed transformation of visible declared state into
candidate sets of REFERENCES, never Understanding outputs
or value copies; a canonical non-reorderable pipeline with
monotonic narrowing and fail-closed discipline.
```

The ADR-0126 negations (L307–314) are carried unchanged: discovery is
not Search, not Understanding, not Storage, not Explanation, not
Interpretation. The canonical division of labour (L328–332) stands:

```text
Discovery finds.
Understanding interprets.
Persona communicates.
```

## 2.2 What Is NOT Discovery At Registry Scope

Applying the ratified core against the fixed Wave 1 / Wave 2 doctrine:

```text
NOT discovery:
  Declaration Admission Governance (DAG)
      ADR-0154 (K-11): DAG is pre-resolution infrastructure
      (construct → ingest → validate → arbitrate → coerce)
      that precedes Discovery and SHALL NOT construct
      candidate sets. The estate's registry "discover()"
      module performs ingestion, precedence evaluation and
      hub construction (K-14) — DAG territory, not ADR-0126
      discovery. See §10.2.
  Resolution
      ADR-0153 (K-10): discovery produces candidates;
      resolution consults authority and produces committed
      results. The discovery/resolution boundary is the
      candidate set (ADR-0153 D-9).
  Visibility
      ADR-0133 (K-4): visibility is the governed
      determination of what may be seen; discovery consumes
      it, never owns it; it is NOT a pipeline stage.
  Federation
      ADR-0155 (K-9): federation is authority-boundary
      interaction; federated discovery is a consumer of
      federation doctrine, not a definition of it.
```

## 2.3 Determination (Recommended)

```text
D-1 (recommended):
  Discovery = candidate knowledge construction — the
  governed transformation of visible declared state into
  candidate sets of references under the canonical
  pipeline, fail-closed. Discovery produces candidate sets
  of references, never interpretations or value copies.
  Not-discovery list at registry scope: Declaration
  Admission Governance, Resolution, Visibility,
  Federation.
```

---

# 3. Visibility And Discoverability Analysis (DQ-2)

## 3.1 The Ratified Distinction

DIS-6 (Visibility ≠ Discoverability) and DIS-7 (Discoverable ≠
Resolvable) are ratified programme doctrine (K-8). The corpus fixes the
mechanics: visibility is consumed by discovery, never owned (K-3);
visibility is requester-relative, evaluated at access (K-4); denial
fails closed; Unavailable ≠ Denied (K-4).

## 3.2 Visible But Not Discoverable — YES

Discovery execution narrows by operation intent and scope (K-1:
monotonic narrowing; ADR-0126 requests carry Intent, L387). A visible
declaration that falls outside the operation's declared scope is
visible but not discoverable *in that operation*:

```text
Visibility is a property of the declared state relative
to the requester.
Discoverability is a property of a specific discovery
operation: visible state ∩ operation scope.
```

This is permitted by design — narrowing is the purpose of the
pipeline (K-1, K-2).

## 3.3 Discoverable But Not Visible — NO

Fail-closed doctrine prohibits it in every ratified surface:

```text
Local         candidates only from requester-visible
              contributions; denial fails closed (K-3, K-4)
Distributed   visibility enforced at every node; same
              requester + artefact = same outcome wherever
              evaluated (K-5)
Federated     visibility enforced at source under source
              governance; exchange never widens filters
              (XB-4); intersection admission only (XB-2);
              trust never crosses as authority (K-6)
```

A candidate cannot exist whose visibility determination failed.
Unavailability is distinct from denial and never converts into
candidate access (K-4: Unavailable ≠ Denied; K-6: participant failure
= UNAVAILABILITY).

## 3.4 Determination (Recommended)

```text
D-2 (recommended):
  Ratify DIS-6/DIS-7 with explicit boundary semantics:
  discoverable candidates ⊆ visible declared state ∩
  operation scope. Visible-but-not-discoverable is
  permitted (scope narrowing). Discoverable-but-not-visible
  is prohibited (fail-closed everywhere; Unavailable ≠
  Denied).
```

---

# 4. Candidate Construction Analysis (DQ-3)

## 4.1 The Canonical Pipeline

The ADR-0126 pipeline is ratified unchanged (K-1, K-2):

```text
Governance Filter
    first and fail-closed; discovery cannot self-authorise
Collection Filter
    narrows never widens; collections do not filter —
    discovery applies their structure
Discovery Execution
    candidate generation against visible declared state
Candidate Set
    the committed discovery output
Understanding Input
    downstream consumption (out of scope here)
```

## 4.2 Candidate Discipline

The candidate-set contract is the estate's conformance posture (K-12,
K-13, E-1):

```text
Three-state lifecycle      Unrealised → Realised-Empty →
                           Realised; Realised-Empty is
                           first-class, never synthetic
Frozen ordering            realised sequence carried as
                           replay input
Verbatim carriage          candidate references carried
                           verbatim; no identity minting;
                           no resolution
Fabricated markers         refused loudly
Boundaries (NR-2/NR-8)     never selects, resolves or
                           admits; no trust or governance
                           evaluation here
```

## 4.3 Determination (Recommended)

```text
D-3 (recommended):
  Ratify the canonical pipeline at registry scope with
  monotonic narrowing and Filter Trail provenance. Ratify
  candidate discipline: verbatim reference carriage, no
  resolution or selection, Realised-Empty first-class,
  fabricated markers refused loudly. The estate's
  candidate-set contract is the recorded conformance
  posture (E-1); no change is authorised by this ADR.
```

---

# 5. Federated Discovery Analysis (DQ-4)

## 5.1 Engagement: Distribution vs Federation

The corpus separates the two (K-6, ADR-0130 L856–925):

```text
Distribution is within-lattice:
  ADR-0129 — one logical discovery concern executing
  across node-local scopes; candidate set remains ONE
  logical artefact (union of requester-visible node
  contributions under monotonic narrowing); visibility
  enforced at every node; degradation never widens
  visibility or weakens filters (K-5).

Federation is cross-lattice:
  ADR-0130 — the Discovery Exchange, a governed
  cross-lattice capability; engagement determined by the
  FED-4 authority-boundary test under ADR-0155 (K-9).
```

## 5.2 What Crosses And What Remains Local

```text
Crosses:   candidate REFERENCES with governed provenance
           (preserved/extended, never replaced — K-6
           L644–670)
Enforced:  visibility at source, under source governance;
           re-joined at requesting fabric (K-6 L576–597)
Admission: intersection at the boundary (XB-2); exchange
           never widens any filter stage (XB-4); source
           never answers outside its own governance filter
           (XB-1)
Local:     authority, trust, authoritative declared state,
           resolution — none cross (K-6; K-9; ADR-0155)
```

## 5.3 Determination (Recommended)

```text
D-4 (recommended):
  Ratify federated discovery as the composition of the
  DIS-8 chain (K-8), the ADR-0130 exchange construct (K-6)
  and the ADR-0155 boundary rules (K-9). Exchange carries
  candidate references and governed provenance; never
  content, interpretations, trust verdicts or authority;
  visibility enforced at source; intersection admission;
  no filter widening. Distribution remains within-lattice
  execution-scope mechanics. Nothing beyond ratified
  doctrine is required; ADR-0153 RG-5 stands unchanged.
```

---

# 6. Discovery Expression Analysis (DQ-5)

## 6.1 The Ratified Role

ADR-0152's addressability layer model fixes the role (K-10): the
Discovery Expression is layer L4 — a candidate-generation construct
owned by the discovery layer. The determinism-of-intent boundary
distinguishes it from a locator: a locator answers "where and how is
it currently reachable" with deterministic intent; a discovery
expression answers "generate candidates matching declared intent".

## 6.2 Relationship To References And Resolution

```text
Discovery Expression   drives the operation's narrowing;
                       input-class construct
References             the output-class payload of
                       candidate sets (K-1)
Locators               operational reachability (ADR-0152
                       L3) — not produced by discovery
Resolution             begins after candidates commit
                       (ADR-0153 D-9)
```

No expression grammar is ratified anywhere in the corpus: ADR-0126
requests carry "Intent" (K-1, L387); ADR-0130 exchange requests carry
identity/intent/scope/strategy/perspective fields, not a language
(K-6, L397–428). This is recorded as U-2 in the discovery package.

## 6.3 Determination (Recommended)

```text
D-5 (recommended):
  Ratify the discovery-expression role: a candidate-
  generation construct owned by the discovery layer;
  distinct from references (outputs) and locators
  (deterministic reachability); resolution begins after
  candidates commit. NO expression grammar is authored by
  this ADR (U-2 explicitly routed — grammar authoring is
  an implementation-adjacent commitment requiring its own
  authority act; consistent with the corpus, which
  ratifies no expression language).
```

---

# 7. Filter Model Analysis (DQ-6)

## 7.1 Governance And Collection Filters

Two canonical filter stages are ratified (K-2):

```text
Governance Filter    fail-closed first stage; discovery
                     cannot self-authorise
Collection Filter    narrows never widens; applies
                     collection structure
```

## 7.2 Visibility Is NOT A Third Filter

ADR-0133 negates this directly (K-4): visibility is **Not A Pipeline
Stage** (L430–471). Visibility is the consumed substrate at every
stage — governance filtering, collection narrowing and discovery
execution all operate over what is visible to the requester. Making
visibility a filter stage would relocate a governance determination
into the discovery pipeline, contradicting "visibility is consumed,
never owned" (K-3). V-3 is answered: substrate, not stage.

## 7.3 Participation Is NOT A Discovery Filter

The ADR-0130 participation gates (Relationship, Alignment, Requester
Admissibility) are federation-boundary constructs (K-6, K-9): they
govern whether an exchange interaction may engage at all, under
authority-trust and governance rules at the boundary. Level 0 (No
Trust) denies discovery entirely — before any discovery pipeline
stage executes. They are not filters within the pipeline.

## 7.4 Determination (Recommended)

```text
D-6 (recommended):
  Two canonical filter stages ratified (Governance fail-
  closed first; Collection narrows). Visibility is the
  consumed substrate of every stage — NOT a third filter
  (ADR-0133 negation preserved). Participation is a
  federation-boundary gate — NOT a discovery-layer filter.
  Filter widening is prohibited (XB-4); no additional
  filter classes are established.
```

---

# 8. Failure Analysis (DQ-7)

## 8.1 Discovery Failure Classes

All discovery failures classify through FR-CAN-1 (K-1, K-16; §2
failure doctrine). The relevant canonical classes:

```text
FF-1  Advertisement (a domain that cannot be engaged
      because its advertisement is absent or malformed)
FF-2  Discovery (the discovery operation itself)
```

No new classes are created. All failures remain typed, fail-closed,
conditions-not-records (OC-01B, CON-5).

## 8.2 Ratified Failure Behaviour

```text
Local primacy          distinguishable in federated
                       degradation (K-6 L787–791)
Unavailability ≠       participant failure is UNAVAILABILITY,
Denial                 distinct from denial (K-6 L792–796)
Completeness           complete per participant or absent —
                       no silently truncated exchange
                       response (K-6 L795)
Degradation            provenance-complete subset completion
                       or suspension; never widens visibility
                       or weakens filters (K-5 L801–838)
Empty results          Realised-Empty is first-class, never
                       synthetic (K-13)
```

## 8.3 Ownership Precedence And Boundary Engagement

ADR-0153 failure ownership precedence applies unchanged (K-10;
§2 settled inputs): Discovery → Resolution → Trust → Compatibility;
classified at the earliest applicable layer; exactly one FF class per
condition.

At the federation boundary, ADR-0155's boundary-constructs
clarification governs (K-9): where the interaction itself is
malformed or a participation gate denies (e.g. Level 0), the failure
classifies at the boundary (FF-8/FF-10 territory) and discovery fails
closed **without engaging** — it is not reclassified as a discovery
failure, and no double classification occurs.

## 8.4 Determination (Recommended)

```text
D-7 (recommended):
  Discovery failures classify through FR-CAN-1 (FF-1/FF-2
  as applicable); typed, fail-closed, conditions-not-
  records. Ratified behaviour preserved: local primacy,
  Unavailability ≠ Denial, complete-per-participant-or-
  absent, degradation never weakens filters, empty sets
  first-class. Ownership precedence per ADR-0153;
  boundary-gate and boundary-construction failures classify
  at the boundary per ADR-0155 (FF-8 precedence) with
  discovery failing closed without engagement. No new
  failure classes.
```

---

# 9. Equivalent Understanding Analysis (DQ-8)

## 9.1 CON-2 At Discovery Scope

CON-2 (equivalent understanding = equivalent interpretation,
resolution, validation and failure outcomes for equivalent declared
state) expresses at the discovery layer as:

```text
Equivalent declared state
  + equivalent visibility
  + equivalent filters
  → equivalent candidate-construction outcomes:
      equivalent candidate sets, equivalent provenance
      (Filter Trail; preserved/extended never replaced),
      equivalent failure outcomes.
```

The distributed model already fixes the strongest form (K-5): the
same requester and artefact yield the same visibility outcome
wherever evaluated. Provenance discipline (K-6 L644–670) guarantees
the audit chain survives composition. Cross-domain conformance
obligations (CL-9..11) ride with participation (K-9).

## 9.2 Determination (Recommended)

```text
D-8 (recommended):
  Ratify equivalent-candidate-construction as the CON-2
  expression at discovery scope: equivalent declared state,
  visibility and filters produce equivalent candidate sets,
  provenance and failure outcomes across all discovery
  surfaces. Provenance is preserved and extended, never
  replaced. CL-9..11 conformance obligations apply at
  federated surfaces.
```

---

# 10. Discovery Surface Model (DQ-9)

## 10.1 The Surface Definition And Classification

```text
Discovery Surface (recommended definition)
    A governed execution scope in which the canonical
    pipeline executes against visible declared state.
```

Applying the ADR-0155 not-federation discipline (topology ≠
architecture; K-9) and the corpus:

```text
Local         ARCHITECTURAL   one authority, one pipeline
                             execution (K-1..K-3)
Distributed   ARCHITECTURAL   execution scopes of ONE
                             logical concern within a
                             fabric; candidate set remains
                             one logical artefact (K-5)
Federated     ARCHITECTURAL   the exchange construct
                             across authority boundaries,
                             engaged by the FED-4 test
                             (K-6, K-9)
Aggregated    IMPLEMENTATION-CLASS
              aggregation over multiple sources within
              one authority domain is a deployment shape
              of local discovery (ADR-0155 Not-Federation
              Clarification; K-9)
Projected     NOT A SURFACE CLASS
              projection determines what is exposed, not
              what exists (K-13) — a view discipline over
              results, not an execution-scope class
```

## 10.2 The Recorded Naming Divergence

The estate's `discovery.py` performs declaration INGESTION —
entry-point scanning, manifest ingestion, precedence evaluation and
hub construction (K-14). Under ADR-0154 (K-11) this is DAG territory,
not ADR-0126 discovery. The analysis records this as a **naming
divergence** between module naming and architectural concern (U-5):

```text
The divergence is recorded, not dispositioned into change.
No implementation is authorised by this ADR. Whether any
future alignment action is warranted is a separate
authority matter; doctrine is unaffected (DAG ≠ Discovery
is already adopted).
```

## 10.3 Determination (Recommended)

```text
D-9 (recommended):
  Discovery surface = governed execution scope of the
  canonical pipeline. Architectural surface classes:
  Local, Distributed, Federated. Aggregated is an
  implementation-class deployment shape; Projected is a
  view discipline, not a surface class. The registry
  naming divergence (ingestion named "discovery") is
  recorded as a conformance-posture observation (U-5)
  with no change authorised.
```

---

# 11. Per-Relationship Visibility Analysis (DQ-10)

## 11.1 The Routed Question

AD-ADR-FED-01-SUBMISSION-01 §21 routed per-relationship visibility
policy to this ADR (K-9). The corpus already carries per-relationship
semantics, unnamed (K-7):

```text
Explicit, revocable exchange agreements
Exchange relationships never automatically grant
  visibility or discovery
Trust + governance jointly determine the effective
  exchange relationship per relationship
Level 0 (No Trust) denies discovery entirely
```

## 11.2 Reconciling Two Ratified Grains

The apparent tension (V-2):

```text
ADR-0133   visibility is requester-relative, evaluated at
           access (K-4)
ADR-0130   exchange agreements vary per relationship (K-7)
```

The reconciliation is a two-plane separation that amends neither
record:

```text
Declaration plane (policy)
    WHAT the source declares visible per peer
    relationship — a declared, governance-owned,
    source-side determination. This is where
    per-relationship variation lives.
Evaluation plane (mechanics)
    HOW visibility is evaluated — requester-relative,
    at access, against what the source declared visible
    for that relationship. This is ADR-0133, preserved
    unchanged.
```

Per-relationship visibility is therefore **determined**: visibility
participation and discoverability CAN vary by relationship, as
declared source-side policy. The variation constrains the declared
substrate per relationship; evaluation mechanics remain
requester-relative and unchanged.

## 11.3 Constraints On The Determination

```text
Declared only (AD-1)        per-relationship visibility is
                            declaration, never inference
Fail-closed absence         no declaration for a relationship
                            → no visibility → not
                            discoverable on that relationship
Monotonic narrowing         preserved end to end (K-1)
Intersection admission      XB-2 at boundaries; never unioned
                            across an authority boundary (K-6)
Never auto-granted          revocable agreements never
                            automatically grant visibility
                            or discovery (K-7)
Corpus amendment paths      ADR-0130 NQ1 (sixth provenance
                            class) and NQ2 (mesh snapshot)
                            are NOT assumed resolved by this
                            determination
```

## 11.4 Grammar Routing

No policy syntax exists anywhere (U-1). Authoring a per-relationship
policy grammar would be an implementation-adjacent commitment
outside this ADR's constraints. The grammar question is explicitly
routed: **implementation-class until an authority act commissions
it** — consistent with ADR-0133's non-goals (storage/indexing/
caching, K-4 L1241–1242) and with the corpus ratifying no expression
language.

## 11.5 Determination (Recommended)

```text
D-10 (recommended):
  Per-relationship visibility DETERMINED (AC-DISC-9):
  visibility participation and discoverability CAN vary by
  relationship, as declared, governance-owned, source-side
  policy of what is declared visible per peer
  relationship. ADR-0133's requester-relative evaluation
  grain is preserved unchanged; ADR-0130's per-relationship
  agreement semantics are consumed unchanged; NQ1/NQ2 are
  not assumed resolved. Constraints: declared only,
  fail-closed absence, monotonic narrowing, intersection
  admission, never auto-granted. Policy grammar routes as
  implementation-class pending a future authority act.
```

---

# 12. Acceptance Criteria Coverage

```text
AC-DISC-1  Discovery definition determined          D-1
AC-DISC-2  Visibility/discoverability relationship  D-2
AC-DISC-3  Candidate-construction model defined     D-3
AC-DISC-4  Federated-discovery model defined        D-4
AC-DISC-5  Discovery-expression role defined        D-5
AC-DISC-6  Discovery-filter model defined           D-6
AC-DISC-7  Discovery-failure semantics defined      D-7
AC-DISC-8  Discovery-surface model defined          D-9
AC-DISC-9  Per-relationship visibility determined   D-10
AC-DISC-10 No doctrine reopened                     throughout
```

Equivalent-understanding (commission AC-DISC-8 references the
discovery-surface model; CON-2 across surfaces is determined at D-8
and consumed by D-9's surface model). All explicit review items of
commission §8 are addressed: ADR-0126 (§2, §4), DIS-6/DIS-7 (§3),
DIS-8 (§5), CON-2 (§9), Visibility Federates (§5, §11), Candidate
Knowledge Construction (§2, §4), Per-Relationship Visibility (§11).

---

# 13. Options Considered

## O-DISC-1 — Ratification And Reconciliation ADR (RECOMMENDED)

Ratify the discovery definition, visibility/discoverability boundary,
pipeline and candidate discipline, federated-discovery model, filter
model, failure semantics, equivalent-candidate-construction and the
surface classification; determine per-relationship visibility as
declared source-side policy with grammar routed; record the naming
divergence without authorising change.

```text
Supported by: the discovery question being substantively
answered by the ratified corpus (D-DISC-1 §8); ADR-0155's
explicit §21 routing of per-relationship visibility here;
no-evidence-need for new doctrine; the commission's
Candidate Construction focus (§11).
```

## O-DISC-2 — Adopt visibility as a third canonical filter stage

Make visibility a filter stage alongside governance and collection
filters.

```text
Rejected: contradicts ADR-0133's explicit negation (Not A
Pipeline Stage, K-4 L430–471) and "visibility is consumed,
never owned" (K-3). Would relocate a governance
determination into the discovery pipeline and re-open
ratified doctrine (AC-DISC-10).
```

## O-DISC-3 — Author discovery-expression and visibility-policy grammar here

Ratify syntax for discovery expressions (L4) and per-relationship
visibility policy in this ADR.

```text
Rejected: no grammar exists anywhere in the corpus (U-1,
U-2); the corpus deliberately ratifies no expression
language (ADR-0126 Intent, ADR-0130 fielded requests);
grammar is an implementation-adjacent commitment outside
this ADR's no-implementation constraint. Routing keeps
ADR-0130's amendment paths (NQ1/NQ2) untouched.
```

## O-DISC-4 — Conflate registry ingestion with discovery

Treat the estate's registry declaration ingestion (`discovery.py`
hub construction) as ADR-0126 discovery, or redefine discovery to
include admission.

```text
Rejected: ADR-0154 fixes DAG ≠ Discovery and prohibits DAG
constructing candidate sets (K-11); redefinition would
reopen Wave 1 doctrine. The divergence is recorded as a
naming observation (U-5) with no change authorised.
```

---

# 14. Benefits

```text
- Establishes the ratified discovery model that
  ADR-TRUST-01 (provenance carriage at exchange scope) and
  the Wave 3 concerns consume.
- Dispositions the ADR-0155 §21 routing (per-relationship
  visibility) with an explicit determination and an
  explicit grammar route.
- Closes the open visibility surfaces V-1..V-3 and the
  analysis questions U-1/U-2/U-5 with explicit routing
  where determination is out of scope.
- Keeps the failure registry closed (no new classes) while
  making boundary-gate engagement failure-free by
  construction (discovery fails closed without engaging).
- Leaves implementation untouched — the naming divergence
  is recorded, not migrated; consistent with B1 and the
  no-implementation constraint.
```

---

# 15. Risks

```text
R-1  Ratification ADRs can read as "nothing new" —
     mitigated: the visibility/discoverability boundary
     semantics (D-2), the filter-model classification
     (D-6), the surface classification (D-9) and the
     per-relationship determination (D-10) are genuine
     determinations, and the naming-divergence record
     (D-9) is load-bearing for future conformance work.
R-2  The per-relationship determination could be over-read
     as amending ADR-0133 — mitigated: D-10 is explicitly
     two-plane (declaration vs evaluation) and preserves
     the requester-relative grain unchanged.
R-3  Grammar deferral could be read as an open hole —
     mitigated: U-1/U-2 are explicitly routed with a named
     venue (future authority act), mirroring the corpus's
     own deliberate non-ratification of expression
     languages.
R-4  Empirical federated discovery behaviour remains
     unproven (U-4) — carried, not hidden: scoped to
     CRI-LT-1, mirroring the AD-PRR-01-01 posture.
R-5  The naming divergence could resurface as an
     implementation demand — mitigated: D-9 records it as
     a conformance-posture observation; no change is
     authorised and none is implied.
```

---

# 16. Consequences

```text
Positive:
  - Wave 2 discovery is established; ADR-TRUST-01 (trust
    and provenance carriage) can proceed against a
    ratified discovery and exchange model.
  - Per-relationship visibility ceases to be a routed
    open item between ADR-0133 and ADR-0130; the two
    grains are reconciled without amendment.
  - The discovery-surface model gives implementation
    alignment work a stable classification target
    (architectural vs implementation-class).

Negative / carried:
  - No expression or policy grammar is ratified (routed).
  - The registry naming divergence remains in the estate
    (recorded only).
  - Empirical federated discovery validation remains
    outstanding (CRI-LT-1).
```

---

# 17. Dependencies

```text
Consumes (fixed):
  ADR-0151, ADR-0152, ADR-0153, ADR-0154, ADR-0155
  ADR-0126, ADR-0129, ADR-0130, ADR-0133 (ECOS-F corpus)
  DIS-5..DIS-8, CON-2, INV-4, TR-LAYER-1, FR-CAN-1,
    OC-01B, CON-5, AD-1
  AD-PRR-01-01 (CRI-1 posture; Single Logical Surface)
  ADR-DISC-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01
    §21 routing

Consumed by (projected):
  ADR-TRUST-01 (provenance carriage at exchange scope)
  ADR-FAM-01/ADR-FAM-02 (family governance and federation,
    Wave 3)
  ADR-MESH-01 (mesh participation, Wave 3)
  CRI-LT-1 (empirical validation of federated discovery)
  Future authority act (expression / policy grammar,
    if commissioned)
```

---

# 18. Constraints

```text
- No redefinition of Identity (ADR-0151), Addressability
  (ADR-0152), Resolution (ADR-0153) or Federation
  (ADR-0155).
- No implementation authorised; code is E-1 conformance-
  posture evidence only.
- No new failure classes (FR-CAN-1 closed under DQ-7).
- No doctrine reopened, including ADR-0133's evaluation
  grain and ADR-0130's amendment paths (AC-DISC-10).
- Authority disposes; every determination in the candidate
  ADR is a recommendation.
```

---

# 19. Recommendation Statement

The analysis recommends **O-DISC-1**: a ratification and
reconciliation ADR that adopts the discovery definition at registry
scope (D-1), fixes the visibility/discoverability boundary semantics
in both directions (D-2), ratifies the canonical pipeline and
candidate discipline (D-3), ratifies the federated-discovery model as
exchange + DIS-8 + ADR-0155 boundary rules (D-4), fixes the
discovery-expression role with grammar routed (D-5), adopts the
two-stage filter model with visibility as consumed substrate and
participation as boundary gate (D-6), maps all discovery failures
onto FR-CAN-1 with no new classes (D-7), ratifies
equivalent-candidate-construction as CON-2 at discovery scope (D-8),
classifies discovery surfaces with Local/Distributed/Federated as
architectural and records the registry naming divergence (D-9), and
determines per-relationship visibility as declared source-side policy
with grammar routed as implementation-class (D-10).

```text
No position is adopted. The Authority disposes.
```
