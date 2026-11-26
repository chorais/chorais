# ADR-0156: Registry Discovery Model — Ratified Discovery Doctrine for Registry Architecture

**Status:** Accepted — AD-ADR-DISC-01-SUBMISSION-01 (2026-11-26; AC-DISC-1..10 all SATISFIED; O-DISC-1 Ratification And Reconciliation ADR ADOPTED; Discovery ESTABLISHED; Per-Relationship Visibility DETERMINED; Discovery Boundary and Discovery Surface Clarifications ADOPTED; ADR-0155 §21 Routing DISCHARGED; No New Failure Classes CONFIRMED; Wave 2 IN PROGRESS)
**Date:** 2026-11-26
**Category:** Registry Architecture — Discovery
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Resolution Overlay Reconciliation · ADR-0155 Federation Architecture Model · ADR-0126 Discovery Model · ADR-0129 Distributed Discovery Model · ADR-0130 Federated Discovery Exchange Model · ADR-0133 Visibility Model · RA-FED:5 doctrine (DIS-5..DIS-8, CON-2, INV-4)
**Blocks:** None directly; precondition for — ADR-TRUST-01 (provenance carriage at exchange scope), ADR-FAM-01/ADR-FAM-02 (family governance and family federation, Wave 3), ADR-MESH-01 (mesh participation, Wave 3), CRI-LT-1 empirical validation
**Supersedes:** None (ratification and reconciliation ADR; no adopted doctrine reopened — ADR-0126/0129/0130/0133 and the Wave 1/2 registry ADRs are consumed unchanged)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — Wave 2 — ADR-DISC-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-DISC-01-SUBMISSION-01 — Authority Determination "Registry Discovery Model Submission Review" (Tech Lead, 2026-11-26): disposition ACCEPTED; promoted from candidate CAND-0156. O-DISC-1 Ratification And Reconciliation ADR adopted as standing architecture; the discovery definition adopted (§6); the discovery boundary adopted — Discovery, Declaration Admission Governance, Resolution, Visibility and Federation remain distinct (§7); the visibility/discoverability relationship adopted (§8) with the Discovery Boundary Clarification adopted and incorporated at D-2 (§9); candidate construction adopted (§10); federated discovery adopted (§11); discovery-expression role adopted with no grammar adopted (§12); the filter model adopted (§13); failure semantics adopted — all discovery failures through FR-CAN-1, no new classes (§14); the equivalent-understanding expression adopted (§15); the discovery-surface model adopted (§16) with the Discovery Surface Clarification adopted and incorporated at D-9 (§17); the registry naming divergence recorded as a Conformance Observation only (§18); per-relationship visibility DETERMINED with the declaration-plane/evaluation-plane reconciliation adopted and neither ADR-0130 nor ADR-0133 amended (§19); expression and policy grammar ROUTED (§20); ADR-0155 §21 routing DISCHARGED (§23). Discovery ESTABLISHED (§22). Wave 2 IN PROGRESS.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-DISC-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0156-registry-discovery-model-discovery-package.md` (D-DISC-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0156-registry-discovery-model-analysis-package.md` (D-DISC-2)
  - Fixed registry doctrine (Wave 1/2): `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md` (L4 Discovery Expression; discovery-expression ≠ locator); `docs/adr/ADR-0153-registry-resolution-model.md` (discovery/resolution boundary; failure-ownership precedence); `docs/adr/ADR-0154-resolution-overlay-reconciliation.md` (DAG ≠ Discovery); `docs/adr/ADR-0155-federation-architecture-model.md` (§21 routing of per-relationship visibility, discovery policy and discovery surfaces)
  - ECOS-F discovery corpus (fixed inputs): `docs/adr/ADR-0126-discovery-model.md` (Discovery = Candidate Knowledge Construction; canonical pipeline; monotonic narrowing; visibility consumed never owned); `docs/adr/ADR-0129-distributed-discovery-model.md` (node-local execution scopes; one logical candidate artefact; same requester+artefact same outcome); `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (exchange construct; XB-1/XB-2/XB-4; provenance preserved/extended; participation gates; unavailability ≠ denial; NQ1/NQ2 remain open); `docs/adr/ADR-0133-visibility-model.md` (requester-relative evaluation at access; Not A Pipeline Stage; fail-closed; Unavailable ≠ Denied)
  - Programme doctrine: RA-FED:5 record — `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-discovery-model-v1.md` (DIS-5 L645–704; DIS-6 L714–770; DIS-7 L776–815; DIS-8 L824–875)
  - Authority instruments: ADR-DISC-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01 (§21 routing); AD-PRR-01-01 (CRI-1 posture; Single Logical Surface)
  - Reconciliation corpus: PRR-01 findings (`.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md` — Stream G L751–800)
  - Catalogue posture: `.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md`
  - Code evidence (conformance posture, never justification): `chorais/execution/candidate_set_contract.py` (lifecycle, frozen ordering, verbatim carriage, fabricated-marker refusal L1–181); `chorais/execution/collection_semantics.py` (collections ≠ candidate sets, projection exposure, empty-set rule notes L112–155); `chorais/execution/discovery.py` (registry declaration ingestion — DAG territory, naming divergence)
  - Disposition: AD-ADR-DISC-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-DISC-01-SUBMISSION-01.md`)

**Evidence classes used in this ADR:**

```text
E-1  implementation evidence (conformance posture, never justification)
E-2  measured evidence
E-3  ratified doctrine (docs/adr/ and adopted programme determinations)
E-4  experienced judgement (declared where used)
E-5  authority determinations
E-6  informative/illustrative material (never evidence)
```

---

## Status

Accepted (Ratified) — AD-ADR-DISC-01-SUBMISSION-01, 2026-11-26.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-DISC-01-COMMISSION-01 §12), submitted as
D-DISC-1/D-DISC-2/D-DISC-3, reviewed and ACCEPTED by
AD-ADR-DISC-01-SUBMISSION-01. All ten acceptance criteria
(AC-DISC-1..AC-DISC-10) were determined SATISFIED. The Authority
adopted O-DISC-1 Ratification And Reconciliation ADR as standing
architecture and determined Discovery ESTABLISHED — Registry
Architecture now possesses ratified doctrine for Identity,
Addressability, Resolution, Declaration Admission Governance,
Federation and Discovery.

Two clarifications were adopted by the ratifying act and are
incorporated at their determinations: the Discovery Boundary
Clarification (visibility precedes discoverability; visibility is
necessary but not sufficient for discoverability; a discoverability
determination SHALL consume a visibility determination, and a
visibility determination SHALL NOT be interpreted as a
discoverability determination — incorporated at D-2); and the
Discovery Surface Clarification (a discovery surface is an execution
scope, not a storage, deployment, topology or ownership scope;
equivalent visible state, filters and discovery expressions within
equivalent execution scopes SHALL produce equivalent candidate sets
consistent with CON-2 — incorporated at D-9). Per-Relationship
Visibility is DETERMINED (D-10); the ADR-0155 §21 routing is
DISCHARGED (§23). The registry naming divergence (registry
"discovery" = declaration ingestion) is recorded as a Conformance
Observation only (§18). Expression grammar and visibility-policy
grammar are ROUTED — no grammar is adopted by this ADR (§20). No new
failure classes are established. Wave 2 is IN PROGRESS. No
implementation is authorised; no doctrine was reopened.

---

# 1. Title

```text
ADR-0156 — Registry Discovery Model

Discovery is candidate knowledge construction: the
governed transformation of visible declared state into
candidate sets of references under the canonical
pipeline — governance filter first and fail-closed,
collection filter narrowing never widening, monotonic
narrowing throughout, fail-closed on every surface.
Discoverability requires visibility and operation scope;
visible-but-not-discoverable is permitted;
discoverable-but-not-visible is prohibited.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-DISC-01-SUBMISSION-01,
2026-11-26.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-DISC-1, D-DISC-2,
D-DISC-3); reviewed and ACCEPTED; O-DISC-1 ADOPTED
(Ratification And Reconciliation ADR); Discovery
ESTABLISHED; Per-Relationship Visibility DETERMINED;
Discovery Boundary Clarification ADOPTED;
Discovery Surface Clarification ADOPTED;
ADR-0155 §21 Routing DISCHARGED; No New Failure
Classes CONFIRMED.

Wave 2 IN PROGRESS. No implementation authorised.
No doctrine reopened. No silent migration
authorised.
```

---

# 3. Context

Wave 1 of the Registry Architecture programme established ratified
doctrine for Identity (ADR-0151), Addressability (ADR-0152),
Resolution (ADR-0153) and Declaration Admission Governance
(ADR-0154). Wave 2 opened with Federation (ADR-0155), which
established that visibility federates while authority and trust
remain local — and explicitly routed per-relationship visibility
policy, discovery policy and discovery surfaces to this ADR
(determination §21).

The Registry Architecture estate already possesses a ratified
discovery corpus: ADR-0126 (candidate knowledge construction and the
canonical pipeline), ADR-0129 (distribution within a fabric), ADR-0130
(federated exchange across lattices) and ADR-0133 (visibility), plus
programme doctrine DIS-5..DIS-8. The commission's Authority
Observation (§11) framed the task: the central concern is Candidate
Construction, not Authority. The ratified work is therefore
ratification at registry scope and classification — not new doctrine.

---

# 4. Problem Statement

The governing question (commission §4):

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

The problem decomposed into the ten mandatory questions DQ-1..DQ-10
(commission §6), addressed by determinations D-1..D-10 below.

---

# 5. Decision Drivers

```text
DD-1  The ratified corpus already answered the discovery
      question substantively; the ADR ratifies and
      reconciles, it does not invent.
DD-2  ADR-0155 §21 routed per-relationship visibility here;
      AC-DISC-9 required determination or explicit
      re-routing.
DD-3  DIS-6/DIS-7 are ratified programme doctrine; the
      boundary semantics are fixed without reopening them.
DD-4  ADR-0133's Not-A-Pipeline-Stage negation and
      requester-relative evaluation grain are fixed
      constraints on any filter or per-relationship model.
DD-5  ADR-0154 fixes DAG ≠ Discovery; the estate's
      ingestion-named-"discovery" divergence is recorded
      without authorising change.
DD-6  FR-CAN-1 failure registry is closed; no new classes.
DD-7  No expression or policy grammar is ratified anywhere;
      grammar decisions are implementation-adjacent and
      out of scope under commission §9.
DD-8  ADR-0130's amendment paths (NQ1, NQ2) are not assumed
      resolved by anything this ADR determines.
```

---

# 6. Options Considered

```text
O-DISC-1  Ratification and reconciliation ADR — ADOPTED.
O-DISC-2  Visibility as a third canonical filter stage —
          rejected (contradicts ADR-0133's Not A Pipeline
          Stage negation; reopens ratified doctrine).
O-DISC-3  Author discovery-expression and visibility-policy
          grammar here — rejected (no grammar exists in the
          corpus; implementation-adjacent commitment outside
          commission §9).
O-DISC-4  Conflate registry ingestion with discovery —
          rejected (ADR-0154 fixes DAG ≠ Discovery).

(Detail: analysis package §13.)
```

---

# 7. Decision

The Authority adopted determinations D-1 through D-10 as standing
architecture (AD-ADR-DISC-01-SUBMISSION-01 §§5–20).

## D-1 — Discovery Definition (DQ-1; AC-DISC-1) — ADOPTED

```text
Discovery = candidate knowledge construction — the
governed transformation of visible declared state into
candidate sets of references under the canonical
pipeline, fail-closed.

Discovery produces: candidate sets.
Discovery never produces: interpretations, value
copies, resolution outcomes (ADR-0126 unchanged).

Not-discovery at registry scope — the following remain
distinct and none are redefined by this ADR
(determination §7):
  Declaration Admission Governance (ADR-0154)
  Resolution (ADR-0153)
  Visibility (ADR-0133)
  Federation (ADR-0155)
```

## D-2 — Visibility / Discoverability Boundary (DQ-2; AC-DISC-2) — ADOPTED

```text
DIS-6 and DIS-7 ratified with explicit boundary
semantics:

  discoverable ⊆ visible ∩ operation scope

Visible-but-not-discoverable: PERMITTED — discovery
execution narrows by operation intent and scope
(monotonic narrowing is the pipeline's purpose).

Discoverable-but-not-visible: PROHIBITED — fail-closed
everywhere (local, distributed, federated); candidates
only from requester-visible contributions; denial fails
closed; Unavailable ≠ Denied.

DISCOVERY BOUNDARY CLARIFICATION (adopted, determination
§9; incorporated here):
  Visibility PRECEDES discoverability.
  Visibility is NECESSARY for discoverability.
  Visibility is NOT SUFFICIENT for discoverability.
  A discoverability determination SHALL consume a
    visibility determination.
  A visibility determination SHALL NOT be interpreted
    as a discoverability determination.
```

## D-3 — Candidate Construction (DQ-3; AC-DISC-3) — ADOPTED

```text
The canonical pipeline is ratified at registry scope
(determination §10):

  Governance Filter
      ↓
  Collection Filter
      ↓
  Discovery Execution
      ↓
  Candidate Set

Governance remains: first, fail-closed (discovery cannot
self-authorise).
Collection filtering: narrows, never widens (collections
do not filter — discovery applies their structure).
Monotonic narrowing is preserved throughout; Filter
Trail provenance is carried.

Candidate discipline: verbatim reference carriage (no
identity minting, no resolution); three-state lifecycle
with Realised-Empty first-class; frozen ordering carried
as replay input; fabricated source markers refused
loudly; never selects, resolves or admits; no trust or
governance evaluation. The estate's candidate-set
contract is the recorded conformance posture (E-1); no
change is authorised.
```

## D-4 — Federated Discovery (DQ-4; AC-DISC-4) — ADOPTED

```text
Federated discovery comprises (determination §11):

  DIS-8 (the ratified chain)
  + ADR-0130 Discovery Exchange
  + ADR-0155 Boundary Rules

Engagement is determined by the FED-4 authority-boundary
test. Distribution remains within-lattice (ADR-0129);
federation is cross-lattice (ADR-0130).

Exchange carries: candidate references, governed
provenance.
Exchange never carries: authority, trust verdicts,
interpretations, content copies.

Visibility is enforced at source under source
governance; admission is intersection at the boundary
(XB-2); exchange never widens any filter stage (XB-4);
a source never answers outside its own governance filter
(XB-1). Trust never crosses as authority. Provenance is
preserved and extended, never replaced. ADR-0153 RG-5
stands unchanged; nothing beyond ratified doctrine is
required.
```

## D-5 — Discovery Expression (DQ-5; AC-DISC-5) — ADOPTED

```text
The discovery expression (ADR-0152 layer L4) is a
candidate-generation construct owned by the discovery
layer (determination §12). It remains distinct from:

  references (the output-class payload of candidate
    sets)
  locators (deterministic operational reachability —
    determinism of intent distinguishes them)
  resolution (begins after candidates commit —
    ADR-0153 boundary)

NO EXPRESSION GRAMMAR IS ADOPTED (determination §20).
The grammar question is ROUTED to a future authority
act, consistent with the corpus ratifying no expression
language.
```

## D-6 — Filter Model (DQ-6; AC-DISC-6) — ADOPTED

```text
Two canonical discovery filters are established
(determination §13):

  Governance Filter — fail-closed first stage
  Collection Filter — narrows never widens

Visibility is the CONSUMED SUBSTRATE of every stage —
NOT a discovery filter (ADR-0133: Not A Pipeline Stage;
visibility is consumed, never owned).

Participation is a FEDERATION BOUNDARY GATE — NOT a
discovery filter (ADR-0130 gates govern whether an
exchange interaction engages at all; Level 0 denies
entirely, before any pipeline stage executes).

Filter widening is prohibited (XB-4). No further filter
classes are established.
```

## D-7 — Failure Semantics (DQ-7; AC-DISC-7) — ADOPTED

```text
Discovery failures classify through FR-CAN-1 (FF-1
Advertisement, FF-2 Discovery as applicable); typed,
fail-closed, conditions-not-records. NO NEW FAILURE
CLASSES (determination §14; CONFIRMED at §24).

Ratified behaviour preserved: local primacy in federated
degradation; participant unavailability is UNAVAILABILITY,
distinct from denial; complete per participant or absent
— no silently truncated exchange responses; degradation
never widens visibility or weakens filters; Realised-Empty
first-class, never synthetic.

Ownership precedence per ADR-0153 remains unchanged
(determination §14): Discovery → Resolution → Trust →
Compatibility; earliest applicable layer; exactly one FF
class. Boundary-gate denials and malformed boundary
constructs classify at the boundary per ADR-0155
(FF-8 precedence) with discovery failing closed WITHOUT
engaging — never reclassified as discovery failure.
```

## D-8 — Equivalent Understanding (DQ-8; AC-DISC-6 context; determination §15) — ADOPTED

```text
The CON-2 expression at discovery scope (determination
§15):

  equivalent declared state
  + equivalent visibility
  + equivalent filters
      ↓
  equivalent candidate sets
  equivalent provenance
  equivalent failure outcomes

Provenance remains preserved and extended, never
replaced (ADR-0130). The strongest form is already
ratified (ADR-0129): the same requester and artefact
yield the same visibility outcome wherever evaluated.
CL-9..11 conformance obligations apply at federated
surfaces (ADR-0155).
```

## D-9 — Discovery Surface Model (DQ-9; AC-DISC-8) — ADOPTED

```text
A discovery surface is a governed execution scope within
which the canonical pipeline executes against visible
declared state (determination §16).

Architectural discovery surfaces:
  Local        one authority, one pipeline execution
  Distributed  node-local execution scopes of ONE logical
               concern within a fabric (candidate set
               remains one logical artefact)
  Federated    the exchange construct across authority
               boundaries, engaged by the FED-4 test

Implementation-class constructs:
  Aggregated   deployment shape of local discovery
               (ADR-0155 Not-Federation Clarification)

Not a surface class:
  Projected    view discipline over results — projection
               determines what is exposed, not what
               exists

DISCOVERY SURFACE CLARIFICATION (adopted, determination
§17; incorporated here):
  A discovery surface = EXECUTION SCOPE — and not a
  storage scope, deployment scope, topology scope or
  ownership scope.

  Equivalent visible state, filters and discovery
  expressions within equivalent execution scopes SHALL
  produce equivalent candidate sets, consistent with
  CON-2.

NAMING DIVERGENCE (Conformance Observation, determination
§18): the estate's registry "discovery" module performs
declaration ingestion (entry-point scanning, manifest
ingestion, precedence evaluation, hub construction) —
Declaration Admission Governance territory (ADR-0154),
not ADR-0126 discovery. Recorded as a conformance
observation only; NO implementation change is authorised.
```

## D-10 — Per-Relationship Visibility (DQ-10; AC-DISC-9) — ADOPTED

```text
DETERMINED (determination §19).

Visibility participation and discoverability MAY vary by
relationship, when declared through source-side
governance policy.

The adopted reconciliation (neither ADR-0130 nor
ADR-0133 amended):

  Declaration plane (policy)
      WHAT is declared visible — owns relationship
      variation; declared, governance-owned, source-side
  Evaluation plane (mechanics)
      HOW visibility is evaluated — requester-relative,
      at access, against the declared substrate for that
      relationship (ADR-0133, preserved unchanged)

Constraints:
  - declared only, never inferred (AD-1)
  - fail-closed absence: no declaration for a
    relationship → no visibility → not discoverable on
    that relationship
  - monotonic narrowing preserved end to end
  - intersection admission at boundaries (XB-2); never
    unioned across an authority boundary
  - revocable agreements never automatically grant
    visibility or discovery (ADR-0130)
  - ADR-0130 amendment paths NQ1/NQ2 are NOT assumed
    resolved

VISIBILITY POLICY GRAMMAR: ROUTED (determination §20) —
no grammar is adopted by this ADR; grammar authoring is
implementation-class pending a future authority act.
```

---

# 8. Consequences

```text
Positive:
  - Registry Architecture possesses ratified doctrine for
    Discovery, completing the Wave 2 mid-sequence:
    Identity → Addressability → Resolution → DAG →
    Federation → Discovery.
  - The ADR-0155 §21 routing is discharged: per-relationship
    visibility is determined, not re-routed.
  - The two visibility grains (ADR-0133 evaluation, ADR-0130
    agreements) are reconciled without amending either
    record.
  - The discovery-surface model gives implementation
    alignment work a stable classification target.
  - ADR-TRUST-01 (provenance carriage) proceeds against a
    ratified discovery and exchange model.

Carried:
  - No expression or policy grammar is ratified (routed).
  - The registry naming divergence remains in the estate
    (recorded as a conformance observation only).
  - Empirical federated discovery behaviour remains
    outstanding (CRI-LT-1).
```

---

# 9. Risks

```text
R-1  Ratification posture can read as "nothing new" —
     mitigated: the boundary semantics (D-2), filter
     classification (D-6), surface classification (D-9)
     and per-relationship determination (D-10) are genuine
     adopted determinations; the naming-divergence record
     is load-bearing for future conformance work.
R-2  D-10 could be over-read as amending ADR-0133 —
     mitigated: the determination is explicitly two-plane
     and preserves the requester-relative evaluation grain
     unchanged.
R-3  Grammar routing could be read as an open hole —
     mitigated: routing is explicit with a named venue
     (future authority act), mirroring the corpus's
     deliberate non-ratification of expression languages.
R-4  Empirical federated discovery remains unproven —
     carried openly: scoped to CRI-LT-1, mirroring
     AD-PRR-01-01.
R-5  The naming divergence could resurface as an
     implementation demand — mitigated: recorded as a
     conformance observation only; no change authorised,
     none implied.
```

---

# 10. Alternatives Rejected

```text
O-DISC-2  Visibility as a third filter stage — contradicts
          ADR-0133's explicit negation (Not A Pipeline
          Stage) and "consumed, never owned"; would reopen
          ratified doctrine (AC-DISC-10 violation).
O-DISC-3  Authoring grammar here — no grammar exists in the
          corpus; an implementation-adjacent commitment
          outside commission §9; would touch ADR-0130's
          open amendment paths.
O-DISC-4  Conflating ingestion with discovery — ADR-0154
          fixes DAG ≠ Discovery and prohibits DAG
          constructing candidate sets; redefinition would
          reopen Wave 1 doctrine.

(Detail: analysis package §13.)
```

---

# 11. Follow-On Considerations

```text
- ADR-TRUST-01 (Wave 2): provenance carriage at exchange
  scope consumes D-4/D-8; trust detail remains with the
  trust ADR.
- ADR-FAM-01 / ADR-FAM-02 (Wave 3): family governance and
  family federation consume the discovery-surface and
  per-relationship models.
- ADR-MESH-01 (Wave 3): mesh participation consumes the
  surface classification and boundary rules.
- CRI-LT-1: empirical validation of federated discovery
  behaviour.
- Future authority act: expression grammar and
  per-relationship policy grammar, if ever commissioned;
  implementation alignment on the naming divergence, if
  ever ordered. None implied by this record.
```

---

# 12. Acceptance Criteria Assessment

All determined SATISFIED by AD-ADR-DISC-01-SUBMISSION-01 §4.

```text
AC-DISC-1   Discovery definition determined ......... D-1
AC-DISC-2   Visibility/discoverability
            relationship defined ..................... D-2
AC-DISC-3   Candidate-construction model defined ..... D-3
AC-DISC-4   Federated-discovery model defined ........ D-4
AC-DISC-5   Discovery-expression role defined ........ D-5
AC-DISC-6   Discovery-filter model defined ........... D-6
AC-DISC-7   Discovery-failure semantics defined ...... D-7
AC-DISC-8   Discovery-surface model defined .......... D-9
AC-DISC-9   Per-relationship visibility
            determined ............................... D-10
AC-DISC-10  No doctrine reopened ..................... determination §4
```

---

# 13. Governance Independence Note

```text
This ADR was produced under ADR-DISC-01-COMMISSION-01 by
the Discover → Analyse → Draft sequence and ratified by
AD-ADR-DISC-01-SUBMISSION-01. It does not redefine
identity, addressability, resolution, federation or
visibility; it does not authorise implementation; it does
not reopen doctrine; ADR-0130's amendment paths (NQ1/NQ2)
and all routed open items remain exactly where their
sources left them. No implementation change, no test
change, and no doctrine change accompanied promotion.
```

```text
END OF ADR-0156
```
