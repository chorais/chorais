# ADR-0157: Registry Trust And Provenance Model — Ratified Trust Doctrine for Registry Architecture

**Status:** Accepted — AD-ADR-TRUST-01-SUBMISSION-01 (2026-11-26; AC-TRUST-1..11 all SATISFIED; O-TRUST-1 Ratification And Reconciliation ADR ADOPTED; Trust ESTABLISHED; Provenance Carriage DETERMINED; Five/Six Element, Provenance Sufficiency and Evaluation Surface Clarifications ADOPTED; ADR-0155 provenance-carriage routing DISCHARGED; Serialization/Envelope/Transport Selection DEFERRED; No New Failure Classes CONFIRMED; Wave 2 IN PROGRESS)
**Date:** 2026-11-26
**Category:** Registry Architecture — Trust and Provenance
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Resolution Overlay Reconciliation · ADR-0155 Federation Architecture Model · ADR-0156 Registry Discovery Model · RA-FED:5 trust doctrine (TR-1..TR-5, PR-1..PR-6, CL-9..CL-11, FF-3/FF-9/FF-10) · TR-LAYER-1 · ADR-0134 (consumed by reference) · ADR-0135 (consumed by reference) · ADR-0130 · FR-CAN-1 · OC-01B
**Blocks:** None directly; precondition for — ADR-FAM-01 (family governance), ADR-FAM-02 (family federation), ADR-MESH-01 (mesh participation), the Future Exchange Agreement Act (F11-OQ2 boundary classes), the Future Interchange/Envelope ADR (serialization, envelope and transport selection), CRI-LT-1 empirical validation
**Supersedes:** None (ratification and reconciliation ADR; no adopted doctrine reopened — ADR-0151..0156, the RA-FED:5 trust record, TR-LAYER-1, and ADR-0134/0135 are consumed unchanged; no source record is amended)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — Wave 2 — ADR-TRUST-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-TRUST-01-SUBMISSION-01 — Authority Determination "Registry Trust And Provenance Model Submission Review" (Tech Lead, 2026-11-26): disposition ACCEPTED; promoted from candidate CAND-0157. O-TRUST-1 Ratification And Reconciliation ADR adopted as standing architecture; the trust definition adopted (§6) with six ratified negations; the Authority Trust model adopted (§7); the Use Trust model adopted (§8); the six-element canonical provenance chain adopted (§9) with the Five/Six Element Reconciliation adopted — the TR-2 enumeration retained as a Claim-Explanation Projection, Integrity Context a Requirement Not Mechanism, and no source record amended (§10); the provenance-carriage model adopted — MUST/MAY/MUST NOT in requirement form, FF-9 on carriage-floor failure (§11) with the Provenance Sufficiency Clarification adopted and incorporated at D-5 (§12); trust evaluation adopted as local, read-only, evidence-based with no registry-scope posture record and the ADR-0134 taxonomy consumed by reference, not adopted (§13); the cross-domain model adopted — Provenance Federates, Trust Remains Local, RG-5 unchanged (§14); trust failure semantics adopted through FF-3/FF-8/FF-9/FF-10 with no new classes (§15); equivalent trust evaluation adopted (§16); the trust-surface model adopted — three architectural surfaces, Cross-Domain Evaluation not a fourth (§17) with the Evaluation Surface Clarification adopted and incorporated at D-10 (§18); the format boundary adopted — no serialization, envelope or transport selected, all explicitly deferred (§19). Deliverables D-TRUST-1/D-TRUST-2/D-TRUST-3 RECEIVED; ADR-TRUST-01 ACCEPTED (§20). Trust ESTABLISHED and Provenance Carriage DETERMINED (§21). The ADR-0155 provenance-carriage routing DISCHARGED (§22). Wave 2 IN PROGRESS.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-TRUST-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0157-registry-trust-and-provenance-model-discovery-package.md` (D-TRUST-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0157-registry-trust-and-provenance-model-analysis-package.md` (D-TRUST-2)
  - Fixed registry doctrine (Wave 1/2): `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md` (authority designation as locator anchor; designation-not-grant); `docs/adr/ADR-0153-registry-resolution-model.md` (RG-5 federated resolution; failure-ownership precedence; RC-05); `docs/adr/ADR-0154-resolution-overlay-reconciliation.md`; `docs/adr/ADR-0155-federation-architecture-model.md` (visibility federates; trust remains local; participation model; TR-LAYER-1 ratified at federation scope; Boundary-Constructs Clarification; §21 provenance-carriage routing); `docs/adr/ADR-0156-registry-discovery-model.md` (exchange carries governed provenance preserved and extended, never replaced)
  - Programme doctrine: RA-FED:5 trust record — `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-trust-model-v1.md` (D-17 — TM-A..TM-D L215–341; TR-1 L350–380; PR-1..PR-6 L391–491; TR-2 L499–535; TR-3 L541–583; TR-4 L587–641; TR-5 L643–694; FF-3/FF-9/FF-10 L697–777; CL-9..CL-11 L826–882)
  - Reconciliation act: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md` (TR-LAYER-1 — Trust Is Layered; Layer A/Layer B; integrated validation flow; RF-2 RESOLVED)
  - ECOS-F corpus (fixed inputs, consumed by reference): `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` (trust taxonomy; Trust Posture Records; provenance evaluated read-only, never becomes trust; F11-OQ2 Open lineage); `docs/adr/ADR-0135-bridge-lattice-pattern.md` (per-leg posture records); `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (trust never crosses as authority; provenance floor and minimisation)
  - Authority instruments: ADR-TRUST-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01 (provenance-carriage routing); AD-ADR-DISC-01-SUBMISSION-01 (candidate provenance crosses boundaries)
  - Disposition: AD-ADR-TRUST-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-TRUST-01-SUBMISSION-01.md`)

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

Accepted (Ratified) — AD-ADR-TRUST-01-SUBMISSION-01, 2026-11-26.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-TRUST-01-COMMISSION-01 §13), submitted as
D-TRUST-1/D-TRUST-2/D-TRUST-3, reviewed and ACCEPTED by
AD-ADR-TRUST-01-SUBMISSION-01. All eleven acceptance criteria
(AC-TRUST-1..AC-TRUST-11) were determined SATISFIED. The Authority
adopted O-TRUST-1 Ratification And Reconciliation ADR as standing
architecture and determined Trust ESTABLISHED and Provenance
Carriage DETERMINED — Registry Architecture now possesses ratified
doctrine for Identity, Addressability, Resolution, Declaration
Admission Governance, Federation, Discovery, Trust and Provenance.

Three clarifications/reconciliations were adopted by the ratifying
act and are incorporated at their determinations: the Five/Six
Element Reconciliation (the six-element chain is canonical; the TR-2
enumeration is retained as a Claim-Explanation Projection; Integrity
Context is a Requirement, never the mechanism; no source record is
amended — incorporated at D-4); the Provenance Sufficiency
Clarification (carried provenance is not trusted provenance; the
carriage floor establishes evaluability, not acceptance, authority
or trust; a provenance set may satisfy the complete floor and still
result in Authority Rejected — incorporated at D-5); and the
Evaluation Surface Clarification (an evaluation surface is an
evaluation concern, not a security product, protocol, persistence
mechanism or deployment construct; TLS, certificates, JWT, OAuth and
identity providers remain implementation-class — incorporated at
D-10). Serialization, envelope and transport selection are
explicitly DEFERRED (§19). The ADR-0155 provenance-carriage routing
is DISCHARGED (§22). No new failure classes are established. Wave 2
is IN PROGRESS. No implementation is authorised; no doctrine was
reopened; no silent migration is authorised.

---

# 1. Title

```text
ADR-0157 — Registry Trust And Provenance Model

Trust is the local evaluation posture by which a domain
determines whether an authority claim may be accepted
(Layer A) and whether a capability may be exercised
(Layer B). Trust is evaluated, never propagated.
Provenance is the six-element canonical chain — authority
origin, authority domain, lineage, evidence, delegation,
integrity context — that federates across authority
boundaries under a requirement-form carriage floor while
trust, verdicts and acceptance decisions never travel as
provenance. Provenance federates; trust remains local.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-TRUST-01-SUBMISSION-01,
2026-11-26.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-TRUST-1, D-TRUST-2,
D-TRUST-3); reviewed and ACCEPTED; O-TRUST-1 ADOPTED
(Ratification And Reconciliation ADR); Trust
ESTABLISHED; Provenance Carriage DETERMINED;
Five/Six Element Reconciliation ADOPTED;
Provenance Sufficiency Clarification ADOPTED;
Evaluation Surface Clarification ADOPTED;
Serialization/Envelope/Transport Selection DEFERRED;
ADR-0155 Provenance-Carriage Routing DISCHARGED;
No New Failure Classes CONFIRMED.

Wave 2 IN PROGRESS. No implementation authorised.
No doctrine reopened. No silent migration
authorised.
```

---

# 3. Context

Wave 1 established Identity (ADR-0151), Addressability (ADR-0152),
Resolution (ADR-0153) and Declaration Admission Governance
(ADR-0154). Wave 2 established Federation (ADR-0155) and Discovery
(ADR-0156). Both federation and discovery depend upon Trust,
Provenance and Authority Evaluation: ADR-0155 ratified TR-LAYER-1
at federation scope and routed provenance carriage to this ADR;
ADR-0156 determined that discovery exchange carries governed
provenance. Neither record, however, fully adopts a registry-scoped
trust model.

The RA-FED:5 trust record (TR-1..TR-5, PR-1..PR-6, CL-9..CL-11) and
the TR-LAYER-1 reconciliation act answer most of the trust question.
The commission's Authority Observation (§12) bounded the task:
ADR-0155 established that Visibility Federates and Trust Remains
Local; ADR-0156 established that Candidate Provenance Crosses
Boundaries. ADR-TRUST-01 determines What Trust Requires, What
Provenance Carries and What Evaluation Means — without deciding How
Those Things Are Serialized. The ratified work is therefore
ratification at registry scope and reconciliation — not new
doctrine.

---

# 4. Problem Statement

The governing question (commission §4):

```text
How is trust established, evaluated and
preserved across authority boundaries?
```

while preserving:

```text
Authority Locality
Equivalent Understanding
Fail-Closed Behaviour
Trust Independence
```

The problem decomposed into the ten mandatory questions TQ-1..TQ-10
(commission §6), addressed by determinations D-1..D-11 below.

---

# 5. Decision Drivers

```text
DD-1  TR-1..TR-5, TR-LAYER-1, PR-1..PR-6 and CL-9..CL-11
      are standing programme doctrine — ratified by
      consumption through ADR-0155 — and cannot be reopened;
      the ADR ratifies and reconciles them at registry scope.
DD-2  TR-3 fixes the fundamental posture: trust is local and
      evaluated, never propagated; provenance is federated.
DD-3  TR-5 and CL-9..CL-11 fix the equivalence requirement:
      equivalent trust EVALUATION capability, not equivalent
      trust outcomes or use decisions.
DD-4  Commission §7 and AC-TRUST-10 fix the carriage
      boundary: MUST/MAY determination in requirement form;
      no serialization, envelope or transport selection.
DD-5  ADR-0153's failure ownership precedence and ADR-0155's
      Boundary-Constructs Clarification must be preserved
      without new failure classes (FR-CAN-1 closed).
DD-6  ADR-0134's trust taxonomy and posture records are
      ECOS-F prior art consumed by reference; adopting them
      at registry scope would create unconsumed doctrine.
DD-7  ADR-0134's F11-OQ2 provenance-exchange boundary rules
      are Open lineage; the registry-scope floor must not
      silently discharge them.
DD-8  INV-2 (Trust At Use) and TR-4 (Verify Provenance →
      Establish Trust) are reconciled by TR-LAYER-1 (RF-2
      RESOLVED); the reconciliation must be preserved.
DD-9  Cross-language neutrality: authority provenance and
      trust evaluation survive language boundaries;
      language-specific trust fails neutrality.
```

---

# 6. Options Considered

```text
O-TRUST-1  Ratification and reconciliation ADR — ADOPTED.
O-TRUST-2  Carriage-floor-only ADR — rejected (leaves
           AC-TRUST-1, 2, 3, 6, 9 unsatisfiable; splits a
           single doctrine across future commissions).
O-TRUST-3  ECOS-F posture adoption — rejected (imports
           recorded-posture doctrine no registry requirement
           consumes; conflicts with TR-3 and CON-5; exceeds
           the commission).
O-TRUST-4  Envelope specification — rejected (violates
           commission §7 and AC-TRUST-10).

(Detail: analysis package §13.)
```

---

# 7. Decision

The Authority adopted determinations D-1 through D-11 as standing
architecture (AD-ADR-TRUST-01-SUBMISSION-01 §§5–19).

## D-1 — Trust Definition (TQ-1; AC-TRUST-1) — ADOPTED

```text
Trust (at registry scope) is the LOCAL, use-context
evaluation posture by which a domain determines:

  Layer A  whether an authority claim may be accepted
  Layer B  whether a capability may be exercised

Trust is: evaluated, never propagated; informed by
provenance, never derived mechanically from it; a
determination producing Accepted/Refused (or
Permitted/Refused) conditions, not records.

Trust is NOT: visibility, resolution, participation,
authority, provenance or topology. None of these imply
trust; each is a ratified negation consumed unchanged
(TM-A and TM-B rejected; FG-4; ADR-0155 §11; ADR-0134
D-5 and D-11; F:11.23).
```

## D-2 — Authority Trust Model (TQ-2; AC-TRUST-2) — ADOPTED

```text
Authority Trust is the Layer A gate defined by
TR-LAYER-1: the receiving domain's determination of
whether an authority claim arriving across an authority
boundary may be accepted.

  Purpose:    "May This Authority Be Accepted?"
  Inputs:     the six-element provenance chain (D-4)
  Established through: TR-1, TR-2, TR-3, TR-4
  Output:     Authority Accepted or Authority Rejected

Bounded by designation-not-grant (ADR-0152), scope
non-widening (ADR-0153 §16) and fail-closed
classification (FF-3/FF-9/FF-10). No new
authority-trust mechanism is created. TR-4 extends
federation architecture upstream of INV-2 and does not
replace it (RF-2 RESOLVED, preserved).
```

## D-3 — Use Trust Model (TQ-3; AC-TRUST-3) — ADOPTED

```text
Use Trust is the Layer B gate: the local determination of
whether a capability may be exercised in the present
context.

  Purpose:    "May This Capability Be Used?"
  Inputs:     Current Context, Policy, Access,
              Compatibility, Authority Trust
  Established through: INV-2
  Output:     Exercise Permitted or Exercise Refused

Use Trust is local, sovereign and independent of
federation arrangements. Federation never evaluates,
carries or harmonises Use Trust. No equivalent-use
obligation exists; only equivalent authority trust
EVALUATION capability (D-9). Use Trust outputs are
conditions, not records.
```

## D-4 — Provenance Model (Canonical Chain) (TQ-4; AC-TRUST-4) — ADOPTED

```text
The canonical registry provenance chain comprises SIX
elements:

  PR-1  Authority Origin     "Who asserts this?"
  PR-2  Authority Domain    "Which Domain stands behind
                             the claim?"
  PR-3  Lineage             "How did the declaration reach
                             its present state?"
  PR-4  Evidence            "What supports the claim?"
  PR-5  Delegation          "Is authority direct or
                             delegated?"
  PR-6  Integrity Context   "Can participants determine
                             whether the declaration has
                             changed?"

FIVE/SIX ELEMENT RECONCILIATION (adopted, determination
§10; incorporated here): the trust record's five-element
TR-2 enumeration is the claim-explanation projection of
the chain; Integrity Context participates as the
change-detectability REQUIREMENT (never the mechanism) at
Layer A evaluation. The six-element chain (as restated by
ADR-0155 D-4) is canonical. No source record is amended.

Provenance is federated; trust is local (TR-3). Provenance
is evaluated read-only and never becomes trust (ADR-0134
D-11, consumed). Provenance is preserved and extended,
never replaced (ADR-0130 D-5; ADR-0156 D-4, consumed).
```

## D-5 — Provenance Carriage Model (TQ-5; AC-TRUST-5) — ADOPTED

```text
Provenance carriage across an authority boundary is
determined in REQUIREMENT form (determination §11):

  MUST travel   the six-element chain (D-4) such that every
                element's question is answerable at the
                receiving domain — the TR-5/CL-9 floor for
                equivalent trust evaluation. Where the floor
                cannot be met, the condition is FF-9 — Typed
                Failure, Fail Closed.

  MAY travel    advisory provenance enrichment beyond the
                floor (deeper lineage, supplementary
                evidence, governance metadata context);
                preserved and extended, never replacing floor
                elements; consumed read-only; never a
                substitute for trust evaluation.

  MUST NOT      trust verdicts, authority grants,
  travel as     interpretations or acceptance decisions
  provenance    masquerading as provenance (extending
                ADR-0156 D-4 and ADR-0130 D-3 to provenance
                carriage generally).

PROVENANCE SUFFICIENCY CLARIFICATION (adopted, determination
§12; incorporated here):
  Carried provenance is NOT trusted provenance.
  The carriage floor establishes EVALUABILITY.
  It does not establish acceptance, authority or trust.
  A provenance set may satisfy the complete carriage floor
    and still result in Authority Rejected.
  This reinforces TR-3: trust is evaluated, not
    propagated.

This determination authors the registry-scope floor.
ADR-0134's F11-OQ2 four-question provenance-exchange
boundary (mandatory, optional, restricted, private
provenance) remains Open exchange-agreement lineage and is
NOT discharged here; a future exchange-agreement authority
act may refine the floor into boundary classes without
conflict.

No serialization format, envelope format or transport is
selected (D-11).
```

## D-6 — Trust Evaluation Model (TQ-6; AC-TRUST-2 context; determination §13) — ADOPTED

```text
Trust evaluation at registry scope is the Layer A
evaluation performed by the receiving domain, consuming
carried provenance (D-4, D-5) READ-ONLY:

  - provenance is evidence, never obedience; favourable
    provenance never writes a trust outcome (ADR-0134
    D-11, consumed)
  - evaluation output is Authority Accepted or Authority
    Rejected — conditions, not records (CON-5)
  - evaluation is local (TR-3); refusal is lawful despite
    complete provenance

No registry-scope Trust Posture Record is required by this
doctrine; evaluation-from-carried-provenance is the
architectural model, and posture persistence is
implementation/governance-class if ever adopted.

The ADR-0134 five-level trust taxonomy (None/Limited/
Moderate/Strong/Equivalent) is consumed by reference as
ECOS-F prior art and is NOT adopted at registry scope. A
future authority act may commission posture gradation;
nothing here precludes it.
```

## D-7 — Cross-Domain Trust Model (TQ-7; AC-TRUST-6) — ADOPTED

```text
Cross-domain trust behaviour (determination §14):

  - Provenance federates; trust remains local (TR-3).
  - Trust never crosses as authority (ADR-0130 D-6;
    ADR-0134 D-12, consumed).
  - Authority Trust is evaluated by the receiving domain
    at the boundary; the evaluation act is local even when
    its inputs cross.
  - Use Trust never federates; local policy remains
    sovereign (reconciliation §11).
  - Accepting a federated authority claim never transfers
    authority, trust or ownership (ADR-0152; ADR-0155 §6;
    ADR-0153 §16 scope non-widening).

RG-5 remains the complete federated-resolution sequence;
no additional cross-domain trust semantics are created
beyond the carriage floor (D-5).

FEDERATES:  provenance (D-5); visibility (ADR-0155 §9);
            candidate references with governed provenance
            (ADR-0156 D-4); authoritative declared state on
            consultation.
LOCAL:      trust determination and refusal (TR-3);
            Authority Trust evaluation act; Use Trust;
            policy sovereignty; trust verdicts (never
            carried as provenance).
```

## D-8 — Trust Failure Semantics (TQ-8; AC-TRUST-7) — ADOPTED

```text
Trust and provenance failures classify through the
canonical registry, FR-CAN-1, with NO NEW CLASSES
(determination §15):

  FF-8    malformed boundary/carriage construct —
          precedence per ADR-0155 §15 (Boundary-Constructs
          Clarification): boundary-construct failure
          precedes boundary evaluation; a malformed
          federation boundary invalidates every downstream
          evaluation that depends upon it
  FF-9    required provenance unavailable or cannot be
          evaluated (including any unanswerable
          carriage-floor element per D-5)
  FF-3    authority origin cannot be established, or
          authority claims contradict
  FF-10   trust evaluation returns refusal

All remain Typed, Fail Closed, Conditions-Not-Records
(OC-01B, CON-5). Ownership follows ADR-0153 failure
ownership precedence — Discovery → Resolution → Trust →
Compatibility; classified at the earliest applicable
layer; the same condition classified exactly once. CL-11
equivalent failure classification applies across
implementations.
```

## D-9 — Equivalent Trust Evaluation Model (TQ-9; AC-TRUST-8) — ADOPTED

```text
Equivalent understanding at trust scope is EQUIVALENT
TRUST EVALUATION (TR-5) (determination §16):

  Equivalent declared state
  + equivalent provenance context (CL-9)
  + equivalent evaluation capability
  → equivalent authority-evaluation outcomes
  + equivalent failure classification (CL-11)

Equivalent trust OUTCOMES are NOT required; equivalent use
decisions are NOT required (reconciliation §11). Domain A
may trust a claim and Domain B reject it, provided both
examined equivalent provenance. Local policy remains
sovereign. CON-2 is satisfied at trust scope by
evaluation-capability equivalence, not decision
equivalence.
```

## D-10 — Trust Surface Model (TQ-10; AC-TRUST-9) — ADOPTED

```text
The trust surface model comprises three architectural
surfaces (determination §17):

  Authority Evaluation    the Layer A gate (architectural;
                          ratified at federation scope by
                          ADR-0155 §18; located in the TR-4
                          chain after Verify Provenance)
  Provenance Evaluation   the evaluation of the six-element
                          chain feeding Layer A
                          (architectural as the evaluation;
                          mechanics implementation-class)
  Use Evaluation          the Layer B gate, INV-2-owned
                          (architectural; local, sovereign,
                          independent)

Cross-Domain Evaluation is NOT a fourth surface class: it
is the Layer A gate exercised at an authority boundary,
subject to the FED-4 per-interaction test. There is no
separate cross-domain trust mechanism (D-7).

EVALUATION SURFACE CLARIFICATION (adopted, determination
§18; incorporated here):
  An evaluation surface = EVALUATION CONCERN — and not a
  security product, security protocol, persistence
  mechanism or deployment construct.

  TLS, certificates, JWT, OAuth and identity providers
  remain IMPLEMENTATION-CLASS, regardless of whether they
  participate in Authority Evaluation, Provenance
  Evaluation or Use Evaluation.

Implementation-class throughout: evaluation mechanics,
posture persistence, and all security mechanisms
(cryptographic algorithms included — per the trust
record's routing, consumed unchanged).
```

## D-11 — Explicit Format Deferral (AC-TRUST-10) — ADOPTED

```text
No serialization format, envelope format or transport is
selected, adopted or recommended (determination §19). The
commission's named exclusions — NATOS envelopes, JSON
encodings, protocol bindings, message containers — are
confirmed excluded, as are all wire formats and transport
bindings.

The carriage determination (D-5) is requirement-form only:
what must be answerable at the receiving domain, not how
it is encoded or carried. Every downstream implementation,
exchange envelope or protocol act remains subject to
separate authority approval.

This deferral is explicit and permanent for this ADR; no
silent migration or de facto format adoption is authorised
by ADR-TRUST-01.
```

---

# 8. Consequences

```text
Positive:
  - Registry scope possesses a single, ratified trust and
    provenance doctrine completing the Wave 2 trust
    concern: what trust is, how it layers, what provenance
    carries, how evaluation behaves across boundaries.
    Registry Architecture now possesses ratified doctrine
    for Identity, Addressability, Resolution, Declaration
    Admission Governance, Federation, Discovery, Trust and
    Provenance.
  - The five-vs-six-element divergence between the trust
    record and TR-LAYER-1/ADR-0155 is reconciled (D-4)
    without amending either record.
  - ADR-0155's §21 provenance-carriage routing is
    discharged by adoption of D-5.
  - The carriage floor gives implementations a concrete,
    language-neutral conformance target (TR-5/CL-9 floor;
    D-9) while leaving representation free (D-11).
  - Failure semantics remain closed: no new classes, full
    FR-CAN-1 coverage, ownership precedence preserved with
    the boundary-constructs clarification.

Carried:
  - The carriage floor is requirement-form: implementers
    receive no envelope or wire guidance and remain
    dependent on a future authority act for exchange
    formats (deliberate, per commission §7).
  - No registry-scope posture record or trust-level scale
    is adopted; governance desiring gradation must seek a
    future authority act (deliberate, per DD-6).
  - F11-OQ2 remains Open; registry doctrine does not
    resolve the ECOS-F exchange-boundary classification
    (deliberate — no silent discharge).
  - Empirical cross-domain trust behaviour remains
    outstanding (CRI-LT-1).
```

---

# 9. Risks

```text
R-1  Envelope proliferation — multiple implementations may
     encode the floor differently; equivalent trust
     evaluation (D-9) constrains outcomes, not encodings.
     Mitigation: D-9's equivalence obligations and CL-9..11
     conformance; a future exchange-agreement act may
     standardise encodings.
R-2  Floor under-specification — a receiving domain might
     claim floor satisfaction without genuinely answerable
     elements. Mitigation: FF-9 fail-closed classification
     of unanswerable elements (D-5); CL-11 equivalent
     failure classification.
R-3  Layer conflation in implementations — Authority Trust
     and Use Trust may be merged in code. Mitigation:
     TR-LAYER-1's layer definitions consumed unchanged
     (D-2, D-3); the reconciliation act's interpretation
     rule (TR-4 does not replace INV-2).
R-4  Silent format adoption — an implementation may de
     facto standardise an envelope. Mitigation: D-11's
     explicit deferral is recorded; no silent migration is
     authorised; format selection remains an authority act.
R-5  Provenance as persuasion — favourable provenance may
     be treated as trust by downstream consumers.
     Mitigation: read-only consumption and
     provenance-never-becomes-trust (D-6; ADR-0134 D-11),
     reinforced by the Provenance Sufficiency Clarification
     (D-5).
```

---

# 10. Alternatives Rejected

```text
O-TRUST-2  Carriage-Floor-Only — rejected: incomplete
           against the commission's mandatory questions;
           leaves AC-TRUST-1, 2, 3, 6, 9 unsatisfiable and
           splits a single doctrine across future
           commissions.
O-TRUST-3  ECOS-F Posture Adoption — rejected: imports
           recorded-posture doctrine no registry requirement
           consumes; conflicts with TR-3's
           evaluated-not-propagated posture and CON-5;
           exceeds the commission.
O-TRUST-4  Envelope Specification — rejected: violates
           commission §7 and AC-TRUST-10.
Visibility-implies-trust and resolution-implies-trust
postures — already rejected by ratified doctrine (TM-A,
TM-B) and consumed unchanged.
A fourth cross-domain trust surface class — rejected:
duplicative of the Layer A gate at boundaries (D-10).
A registry trust-level scale — rejected: new unconsumed
doctrine (D-6).

(Detail: analysis package §13.)
```

---

# 11. Follow-On Considerations

```text
- ADR-FAM-01 / ADR-FAM-02 (family governance and family
  federation) — consume the trust model for family-scope
  authority relationships.
- ADR-MESH-01 (mesh participation) — consumes the
  cross-domain trust model for participation semantics.
- Future exchange-agreement authority act — may refine the
  D-5 floor into F11-OQ2 boundary classes; separate
  authority approval required. F11-OQ2 remains Open.
- Future Interchange/Envelope ADR — serialization, envelope
  and transport selection (D-11); separate authority
  approval required.
- Future authority act on posture gradation — may adopt a
  trust-level scale or posture records at registry scope;
  nothing here precludes it (D-6).
- Implementation alignment — evaluation mechanics, carriage
  encoding, posture persistence: all subject to separate
  authority approval; no silent migration.
- CRI-LT-1 — empirical validation of cross-domain trust
  behaviour remains outstanding (no deployment exists).
```

---

# 12. Acceptance Criteria Assessment

All determined SATISFIED by AD-ADR-TRUST-01-SUBMISSION-01 §4.

```text
AC-TRUST-1   Trust definition determined .............. D-1
AC-TRUST-2   Authority-trust model defined ............ D-2
AC-TRUST-3   Use-trust model defined .................. D-3
AC-TRUST-4   Provenance model defined ................. D-4
AC-TRUST-5   Provenance-carriage model defined ........ D-5
AC-TRUST-6   Cross-domain trust model defined ......... D-7
AC-TRUST-7   Trust failure semantics defined .......... D-8
AC-TRUST-8   Equivalent-trust-evaluation
             model defined ............................ D-9
AC-TRUST-9   Trust-surface model defined .............. D-10
AC-TRUST-10  Envelope-format and transport
             selection explicitly deferred ............ D-11
AC-TRUST-11  No doctrine reopened ..................... determination §3
```

---

# 13. Governance Independence Note

```text
This ADR was produced under ADR-TRUST-01-COMMISSION-01 by
the Discover → Analyse → Draft sequence and ratified by
AD-ADR-TRUST-01-SUBMISSION-01. It does not redefine
identity, addressability, resolution, federation or
discovery; it does not authorise implementation; it does
not reopen doctrine; it selects no serialization format,
envelope format or transport. ADR-0134's Open F11-OQ2
posture and all routed open items remain exactly where
their sources left them. No implementation change, no test
change, and no doctrine change accompanied promotion.
```

```text
END OF ADR-0157
```
