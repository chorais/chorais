# Architecture Analysis Package — Resolution Overlay Reconciliation
## CAND-0154 Analysis Package (Deliverable D-RES2-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-RES-02 — Resolution Overlay Reconciliation
**Artefact:** CAND-0154-resolution-overlay-reconciliation-analysis-package.md
**Commission Deliverable:** D-RES2-2 (`adr-res-02-analysis.md`) per ADR-RES-02-COMMISSION-01 §6
**Basis:** CAND-0154 Discovery Package (D-RES2-1)
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-RES-02-COMMISSION-01
- Source Refs: CAND-0154 Discovery Package; ADR-RES-02-COMMISSION-01; ADR-0151; ADR-0152; ADR-0153; ADR-0097; ADR-0024; AD-PRR-01-01 §8; ED-33; PRR-01 §5 A-4 / §9 Stream E
- Disposition Authority: external

**Evidence class mapping** (house classes used in the discovery package →
analysis taxonomy of adr-analyse):

```text
House E-1 (code observation)        → Analysis E-1 Observed
House E-2 (ratified ADR doctrine)   → Analysis E-3 Referenced
House E-3 (reconciliation record)   → Analysis E-3 Referenced
House E-4 (programme doctrine)      → Analysis E-3 Referenced
House E-5 (authority instrument)    → Analysis E-3 Referenced
House A-n (assumed)                 → Analysis E-5 Assumed
Future-state projections            → Analysis E-6 Speculative
```

Citations of the form K-n / OB-n / U-n / A-1 refer to the CAND-0154
Discovery Package. New evidence gathered during analysis is added as
K-14 / K-15 below.

---

# 0. New Evidence Recorded During Analysis

```text
K-14   The precedence arbitration engine arbitrates evaluator
       signals, not registry identities
       E-1  chorais/execution/precedence_engine.py —
           PrecedenceResultState (L25–32: dominant / fallback /
           suppressed / ambiguous / escalate); engine ranks
           candidates by evaluator category
           (_CATEGORY_RANK L159–169: governance → security →
           precedence → federation → performance → diagnostic →
           compatibility) and result state
           (_RESULT_STATE_RANK L179–184); arbitrate() (L211+)
           selects a dominant evaluator outcome, names fallback
           candidates, and builds escalation metadata on
           unresolved conflicts (L299–348, L378–401).
           The six-layer registry chain is not consulted for
           identity selection anywhere in the observed engine
           surface; layer values appear only as caller-supplied
           metadata (K-2 L293–304, L390–400).

K-15   ADR-0024 (Canonical Overlay Model) is a thin Proposed
       record whose decision content is the typed overlay model
       now embodied in the contract code
       E-3  docs/adr/0024-canonical-overlay-model.md L1–34 —
           Status: Proposed; decision = typed overlay model
           covering workspace/scena/governance/compatibility/
           provenance/security overlays; validation pointer =
           RegistryOverlay in
           registry_precedence_overlay_contract.py.
           Consistent with OB-3/OB-4 as implemented.
       Partially resolves discovery U-2. ADR-0004/0023/0025–0027
       remain unread (U-2 residual); they are the same X.6.4
       consolidation lineage and are treated as Referenced
       context, not relied upon for any conclusion below.
```

---

# 1. Problem (Bounded)

```text
Can the RegistryHub precedence-overlay machinery
(OB-1 .. OB-10) remain consistent with adopted
Identity (ADR-0151), Addressability (ADR-0152)
and Resolution (ADR-0153) doctrine together with
AP-M, INV-2, CMP-2, FR-CAN-1 and OC-01B?

If yes — in what architectural position does each
overlay behaviour stand?

If no — what must be amended, decommissioned or
routed?

Constraint: no doctrine redefinition; no
implementation authorisation; no silent
preservation of any overlay behaviour; no silent
migration (AD-PRR-01-01 §8).
```

The problem is bounded: the behaviour population is enumerated
(OB-1..OB-10, subject to assumption A-1), the fixed doctrine is
enumerated, and the reconciliation axes are the seven commission
questions R2Q-1..R2Q-7.

---

# 2. Overlay Role Analysis (R2Q-1)

## 2.1 Candidate Roles Evaluated

```text
Role-R   Resolution mechanism
Role-S   Selection mechanism
Role-G   Declarative source-scope admission governance
Role-X   Post-resolution exercise-time mechanism
```

### Role-R — Resolution mechanism (overlay = resolution)

Rejected. ADR-0153 D-1 assigns resolution to the Resolution Layer;
the hub and entrypoints contribute only (K-10, OB-10). ADR-0153 D-3
fixes the canonical regime set RG-1..RG-5; no layer-precedence regime
exists, and none may be introduced without reopening resolution
doctrine — prohibited by commission §8. Observed mechanics also
contradict the role: the accessor gate validates policy only and never
consults authority (K-7); the arbitration engine arbitrates evaluator
signals, not identities (K-14). The overlay performs no authority
consultation and produces no committed resolution result.

### Role-S — Selection mechanism

Rejected. ADR-0097 records the hub's non-selection posture as binding
evidence (F1–F9; Decision 2) (K-10). The overlay neither produces
candidate sets nor freezes selections. What "higher layer overrides
lower" actually resolves is *which declaration of an identity is
admitted* — an admission reconciliation among competing declarations,
upstream of any discovery/resolution/use act.

### Role-X — Post-resolution exercise-time mechanism

Rejected as a primary characterisation. The only exercise-adjacent
overlay surface is the accessor-time policy gate (OB-9, K-7), which is
a pre-invocation admission condition, not an exercise act. Stamping,
ingestion, contract validation, coercion and arbitration (OB-1..OB-8)
all occur at construction/ingress — before Discovery.

### Role-G — Declarative source-scope admission governance (recommended)

Supported by the full observed behaviour set:

```text
Construction phase   layers stamp declarations with
                     source-scope precedence metadata
                     (OB-5, K-6); overlays/overrides are
                     governed, conflict-detected, and
                     admission-validated (OB-3, OB-4, K-8);
                     legacy surfaces are coerced under a
                     deprecated shim lifecycle with
                     arbitration blocking on conflict
                     (OB-7, K-2)

Access phase         the hub validates that a present
                     precedence policy is authoritative,
                     loudly and fail-closed (OB-9, K-7)

Role baseline        the hub never selects, ranks,
                     arbitrates or registers (OB-10, K-10);
                     authority stays in contracts and
                     evaluators
```

This role is declaration-native: it decorates and governs
declarations, reconciles competing declarations at admission, and
validates declared policy at access — exactly the declarative/
evaluative posture AP-M assigns to the Registry (E-3 Referenced:
RA-API:4 canon; discovery §5.1).

## 2.2 Role Determination (Recommended)

```text
Overlay semantic role:

  Declarative source-scope admission governance

  — construction-time declaration decoration,
    admission-time governance arbitration, and
    access-time declared-policy validation —

  NOT resolution
  NOT selection
  NOT an exercise-time mechanism
```

Reasoning chain: OB-10 + K-10 exclude selection; ADR-0153 D-1/D-3 +
K-7 + K-14 exclude resolution; construction/ingress evidence (K-2,
K-6, K-8) excludes post-resolution; the declarative/evaluative
posture of every observed surface (E-1 Observed) matches AP-M
(E-3 Referenced).

---

# 3. Consumption-Ordering Analysis (R2Q-2)

Each overlay behaviour is mapped onto the INV-4 consumption chain
(Discover → Bind → Resolve → Validate → Invoke) and the INV-2
seven-gate chain.

## 3.1 Stage Mapping

```text
Overlay stage                          Consumption position
------------------------------------   ------------------------
OB-5 layer stamping (builder)          pre-Discovery —
                                       construction-time
                                       declaration decoration

OB-6 overlay ingestion + scoped        pre-Discovery —
    defaults                           construction-time

OB-3 / OB-4 contract validation        ingress — declaration
    and governed overrides             admission

OB-7 coercion funnel                   ingress boundary —
                                       construction-time
                                       normalisation under
                                       deprecated shim
                                       lifecycle

OB-8 arbitration engine                ingress — governance
                                       arbitration of
                                       evaluator signals

OB-1 / OB-2 ordering declarations      contract-level
                                       (declaration-time)

OB-9 accessor policy enforcement       Bind/Validate boundary —
                                       pre-invocation admission
                                       condition (INV-2
                                       Participation
                                       precondition)

OB-10 non-selection posture            role invariant across
                                       all stages
```

## 3.2 Ordering Findings

```text
F-1   Every overlay stage operates before or at the
      boundary of Resolution; no stage operates after it.
      (E-1 Observed: K-2, K-6, K-7, K-8, K-14)

F-2   No overlay stage performs authority consultation,
      produces a committed resolution result, re-writes
      identity, or re-resolves to a different identity.
      The RC-05 elimination (ADR-0153) is not contradicted:
      there is no silent fallback anywhere in the funnel —
      every conflict and policy violation terminates loudly.
      (E-1 Observed)

F-3   The funnel is upstream of Discovery, not a competing
      discovery or resolution surface. (E-1 Observed)

F-4   The accessor gate (OB-9) is a condition evaluated
      before invocation, consistent with INV-2's
      conditions-not-records posture; it adds no eighth
      gate — it is a precondition feeding Participation
      (INV-2 gate 1). (E-1 Observed + E-3 Referenced)
```

## 3.3 Ordering Determination (Recommended)

```text
Consumption ordering:

  The overlay is PRE-RESOLUTION infrastructure.

  Declaration admission (construct → ingest →
  validate → arbitrate → coerce) precedes
  Discovery; declared-policy validation occurs
  at the validated-reference boundary.

  No overlay behaviour occupies the Resolution
  or Invocation stages of the consumption chain.
```

---

# 4. AP-M Interaction Analysis (R2Q-3)

## 4.1 Determination (Recommended)

```text
The overlay does NOT modify Identity,
Addressability or Resolution.

It operates only on declarations — decorating,
governing, reconciling and validating them —
before any exercise act.
```

Evidence chain:

```text
- Identity untouched: layer stamps and precedence
  metadata are metadata_extensions on declared
  entries; no identity tuple is read or written by
  any overlay surface (K-6, K-8, E-1 Observed;
  protected-core enforcement is identity-hash
  validation, not identity modification — hub.py
  L469–505, E-1 Observed)

- Resolution untouched: K-7, K-14 (E-1 Observed);
  ADR-0153 D-1/D-3 unchanged (E-3 Referenced)

- The "override" relation reconciles competing
  declarations of one identity at admission —
  which declaration is exercised — consistent with
  AP-M's declarations-are-exercised posture: the
  Registry remains declarative/evaluative; the
  overlay never executes (E-1 Observed + E-3
  Referenced)
```

## 4.2 Residual Tension (Honest Recording)

The recorded ED-33 conflict (K-3) alleged a mismatch between the
funnel and AP-M/INV-2. Under observation, the alleged conflict
dissolves into two real but narrower items:

```text
RT-1   Dual precedence orderings (OB-2, U-1): the X.6.4
       chain and the contract-layer chain coexist without
       a recorded reconciliation between them. This is an
       internal-consistency defect of the overlay estate,
       not a doctrine conflict.

RT-2   Coercion funnel (OB-7): a shim-lifecycle migration
       mechanism, already deprecated-by-contract (K-2).
       Its existence is doctrine-compatible; its
       indefinite persistence is not governed by any
       recorded retirement condition other than the shim
       lifecycle itself.
```

Both are amendable within the recommended option without touching
fixed doctrine.

---

# 5. INV-2 Interaction Analysis (R2Q-4)

```text
Determination (Recommended):

  Overlay mechanics COEXIST with INV-2.

  - Conditions, not records: every overlay failure
    is a raised condition at admission or access
    time (K-2, K-7, K-8 — PermissionError /
    RuntimeError / typed contract errors), never a
    persisted permission record.

  - Fail-closed: non-authoritative precedence
    policy blocked (K-7); non-DOMINANT arbitration
    blocked (K-2); contract violations block
    admission (K-8); ungoverned artefacts are
    admissible only where no policy is declared
    (K-7 G3-R1 comment) — absence of declaration is
    not absence of governance, it is the declared
    compatibility posture for ungoverned inputs.

  - No fabrication: the overlay invents nothing;
    every outcome traces to declared metadata or
    raised conditions.

  - No new gate: overlay validation feeds INV-2
    Participation preconditions; the seven-gate
    chain is neither extended nor pre-empted.
```

Consistency with INV-2, OC-01B and FR-CAN-1 holds at every observed
failure exit (E-1 Observed; failure mapping in §7).

---

# 6. Compatibility Analysis (R2Q-6)

```text
Determination (Recommended):

  Overlay behaviour FOLLOWS and CONSUMES
  compatibility evaluation records.
  It does NOT replace, and does NOT influence,
  the CMP-2 use-time evaluation act.
```

Evidence chain:

```text
- compatibility_validated on overrides is an
  admission precondition flag — a record that
  validation was completed before acceptance
  (K-8, L336–337, E-1 Observed). It is a
  governance record about admission, not a
  compatibility determination.

- CMP-2's evaluation act is use-time,
  reference-context, with typed outcomes
  COMPATIBLE/INCOMPATIBLE/UNKNOWN and P-1..P-3
  precedence (E-3 Referenced: RA-API:4 canon).
  No overlay surface performs that act; the
  hub's pipe-compatibility enforcement (K-7,
  L451–454) is admission-time, a distinct act
  from CMP-2 use-time evaluation.

- ADR-0153's failure-ownership precedent (D-6:
  earliest applicable layer, single
  classification) is the governing pattern:
  admission-time validation records and use-time
  compatibility outcomes occupy different layers
  and must not be conflated. (E-3 Referenced)
```

The one naming hazard: `CompatibilityOverrideViolationError` (K-8)
names an admission deficiency with compatibility vocabulary. Its
correct FF-classification is FF-8 (Governance Failure), not FF-6
(Compatibility Failure) — see §7. A naming amendment is recommended
at implementation-alignment time; doctrine is corrected by
classification, not by code change in this act.

---

# 7. Failure Analysis (R2Q-5)

## 7.1 Determination (Recommended)

```text
The overlay introduces NO new failure classes.

All overlay failure exits classify through
FR-CAN-1, typed and fail-closed, under the
ADR-0153 failure-ownership precedence
(earliest applicable layer, single
classification).
```

## 7.2 Failure-Exit Mapping

```text
Observed exit                          FF classification
------------------------------------   ------------------
Precedence conflict at admission       FF-8 Governance
  (PrecedenceConflictError,            Failure
  overlay duplicate-target conflict,
  K-8)

Arbitration non-DOMINANT at coercion   FF-8 Governance
  (RuntimeError with escalation        Failure
  metadata, K-2 L406–411)

Non-authoritative precedence policy    FF-7 Policy
  at access (PermissionError,          Failure
  K-7 L513–517)

Governance override violation          FF-8 Governance
  (GovernanceOverrideViolationError,   Failure
  K-8)

Provenance override violation          FF-9 Provenance
  (ProvenanceOverrideViolationError,   Failure
  K-8)

Security override violation            FF-10 Trust
  (SecurityOverrideViolationError,     Failure
  K-8)

Compatibility override violation       FF-8 Governance
  (CompatibilityOverrideViolation-     Failure — NOT FF-6
  Error, K-8)                          (see §6: the
                                       missing flag is an
                                       admission
                                       deficiency; no
                                       use-time
                                       compatibility
                                       evaluation has
                                       occurred)
```

Precedence check against ADR-0153 D-6: all mapped failures arise at
admission or access — before Discovery and Resolution — so the
earliest-applicable-layer rule places them at Policy/Governance/
Provenance/Trust layers, and none may be reclassified downstream as
Resolution Failures (FF-4) or Compatibility Failures (FF-6). Single
classification is preserved (E-1 Observed + E-3 Referenced).

---

# 8. Per-Behaviour Disposition Recommendations (R2Q-7)

No silent preservation. Every behaviour in the OB inventory receives a
recommendation; the Authority disposes.

| ID | Behaviour | Recommendation | Basis |
|---|---|---|---|
| OB-1 | Six-layer hierarchy declaration | **RETAIN** — as declaration-admission ordering, reframed in doctrine language as admission governance rather than resolution | §2 Role-G; consistent with ADR-0153 D-1 once role is admission |
| OB-2 | Dual precedence orderings | **AMEND** — reconcile the two orderings into one explicitly declared mapping (doctrine statement now; implementation alignment in future authorised work) | RT-1; internal-consistency defect (U-1) |
| OB-3 | Overlay conflict detection | **RETAIN** — fail-closed, FF-8-classified | OC-01B; §7 |
| OB-4 | Governance-gated overrides | **RETAIN with amendment** — flag semantics clarified as admission preconditions; CompatibilityOverrideViolationError reclassified FF-8 (rename deferred to implementation alignment) | §6, §7; single-classification doctrine |
| OB-5 | Construction-time layer stamping | **RETAIN** — declaration decoration | §2, §3 |
| OB-6 | Overlay ingestion + scoped defaults | **RETAIN** — source-scope posture consistent with layered trust doctrine | K-12; TR-LAYER-1 |
| OB-7 | Coercion funnel | **RETAIN as governed shim, retirement routed** — deprecated lifecycle already declared; retirement belongs to implementation alignment, not this act | RT-2; shim lifecycle lineage |
| OB-8 | Arbitration engine participation | **RETAIN** — ingress governance arbitration of evaluator signals, FF-8-classified | K-14; §7 |
| OB-9 | Accessor policy enforcement | **RETAIN** — pre-invocation admission condition feeding INV-2 Participation; FF-7-classified | §3 F-4, §7 |
| OB-10 | Hub non-selection posture | **RETAIN** — already the ratified role baseline (ADR-0097) and consistent with ADR-0153 D-1 | K-10 |

Aggregate recommendation:

```text
O-RES2-A (recommended):

  RECONCILIATION BY RECLASSIFICATION.

  The overlay is declarative source-scope
  admission governance — pre-resolution,
  declaration-native, fail-closed.

  All ten behaviours survive doctrine contact.
  No behaviour is retired. One behaviour is
  amended (OB-2); one is retained with
  amendment (OB-4); one is retained with its
  retirement routed (OB-7).

  Identity, Addressability and Resolution
  doctrine are untouched.
```

---

# 9. Options Considered

## O-RES2-A — Reconciliation by reclassification (RECOMMENDED)

The overlay is reclassified as admission governance; targeted
amendments (OB-2, OB-4, OB-7 routing); doctrine untouched.
Reasoning chain: §2.2, §3.3, §4.1, §5, §6, §7, §8 — every conclusion
traces to E-1 Observed code evidence and E-3 Referenced doctrine.

## O-RES2-B — Decommission the overlay

Retire OB-1..OB-9; rely on INV-2 gates alone. Rejected: it
surrenders fail-closed declaration-conflict detection, protected-core
posture and governed override semantics that INV-2 gates do not
provide (gates evaluate at use; nothing reconciles competing
declarations at admission); high migration cost; and the observed
mechanics show no doctrine violation that would justify removal
(E-1 Observed).

## O-RES2-C — Promote overlay to a resolution regime (layer-precedence as RG-6)

Rejected: requires reopening ADR-0153 D-3's canonical regime set —
prohibited by commission §8 and inconsistent with D-1 (Resolution
Layer owns). Also contradicted by evidence: the overlay performs no
authority consultation (K-7, K-14).

## O-RES2-D — Status quo (silent preservation)

Rejected: prohibited by AD-PRR-01-01 §8 and commission §8
(no silent preservation, no silent migration). Recorded here because
it is the status quo baseline against which the conflict was
registered (K-3).

---

# 10. Benefits

```text
- Doctrine-compliant migration path for
  RegistryHub (PRR-01 Stream E condition
  satisfied without demolition)
- Identity/Addressability/Resolution doctrine
  untouched — no ripple into ADR-0151/0152/0153
- Failure posture preserved and made explicit:
  every overlay exit FF-classified, typed,
  fail-closed
- Existing contract tests largely survive
  (x64 test encodes retained invariants — K-9,
  body read); rework scope narrows to OB-2/OB-4
  alignment (E-6 Speculative, to be confirmed at
  implementation-authorisation time)
```

# 11. Risks

```text
R-1   A-1 (population completeness) is E-5 Assumed:
      if a second overlay mechanism exists outside the
      RegistryHub estate, the reconciliation is
      incomplete. Mitigation: A-1 recorded; inventory
      extensible.

R-2   U-1 (dual ordering) may be a live defect rather
      than a benign duality; if so, OB-2's amendment
      is larger than a doctrine statement. Mitigation:
      amendment routed through explicit alignment work.

R-3   U-3 (scena overlay stamping site unverified) and
      U-5 (Chord stdlib governed-handoff reading) are
      open; both are named Stream E friction points.
      Mitigation: routed to the ADR's open questions /
      implementation alignment; neither blocks the
      role determination, which rests on observed
      mechanics.

R-4   Reclassification could be read as licensing
      implementation change. Mitigation: this ADR
      authorises no implementation; alignment work
      requires future authority act.
```

# 12. Consequences

```text
- ED-33 becomes dischargeable by ADR-RES-02 (AC-RES2-9)
  via adoption of the role determination and per-
  behaviour dispositions
- The doctrine vocabulary gains "declaration admission"
  as the overlay's architectural position (advisory
  language in the ADR; doctrine adoption is the
  Authority's act)
- Implementation alignment work is identifiable but
  unauthorised: OB-2 mapping, OB-4 classification note
  and rename, OB-7 retirement condition
- No runtime change occurs by this ADR
```

# 13. Dependencies

```text
Fixed doctrine: ADR-0151, ADR-0152, ADR-0153 (D-1, D-3, D-6)
RA-API:4 canon: AP-M, INV-2, INV-4, CMP-2
Failure doctrine: FR-CAN-1, OC-01B
Role baseline: ADR-0097 (H6, Decision 2, Decision 3)
Historical lineage: ADR-0023/0024/0025–0027 (context)
Authority instruments: AD-PRR-01-01 §8; ADR-RES-02-COMMISSION-01
```

# 14. Constraints

```text
- No redefinition of Identity, Addressability, Resolution
- No implementation authorisation
- No silent preservation of any overlay behaviour
- No silent migration (AD-PRR-01-01 §8)
- No new failure classes (ADR-0153 D-6)
- Consistency with CON-2, FED-4, TR-LAYER-1
```

---

# 15. Recommendation Statement

```text
RECOMMENDED: O-RES2-A — Reconciliation by
reclassification.

The RegistryHub precedence-overlay machinery is
declarative source-scope admission governance.
It is consistent with Identity, Addressability
and Resolution doctrine as observed, subject to
one amendment (OB-2), one retain-with-amendment
(OB-4), and one routed retirement (OB-7).

ED-33 is dischargeable on this basis.

The recommendation is conditional in scope only:
it covers the enumerated inventory (A-1) and
leaves U-3 / U-5 routed, not resolved.
```
