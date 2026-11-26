# ADR-0154: Resolution Overlay Reconciliation — Declaration Admission Governance for the Registry Precedence-Overlay Estate

**Status:** Accepted — AD-ADR-RES-02-SUBMISSION-01 (2026-11-25; AC-RES2-1..10 all SATISFIED; O-RES2-A Reconciliation By Reclassification ADOPTED; Declaration Admission Governance ESTABLISHED; ED-33 DISCHARGED; OB-1..OB-10 DISPOSITIONED; DAG Clarification ADOPTED; Ordering Clarification ADOPTED; Wave 1 COMPLETE)
**Date:** 2026-11-25
**Category:** Registry Architecture — Resolution / Declaration Admission Governance
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0097 RegistryHub Architectural Role
**Blocks:** None directly; consumes as precondition — RegistryHub conformance alignment and CRI-LT-1 validation (PRR-01 Stream E dependency)
**Supersedes:** None (performs the explicit reconciliation ordered by AD-PRR-01-01 §8 and registered as ED-33, without amending settled doctrine; ADR-0151/0152/0153, AP-M, INV-2 and CMP-2 are consumed as fixed inputs, layered, not amended)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-RES-02-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-RES-02-SUBMISSION-01 — Authority Determination "Resolution Overlay Reconciliation Submission Review" (Tech Lead, 2026-11-25): disposition ACCEPTED; promoted from candidate CAND-0154. O-RES2-A adopted as standing architecture; RegistryHub overlay mechanics determined to be Declaration Admission Governance (§6–§7); Declaration Admission Governance Clarification adopted and incorporated at D-1 (§8); Consumption Ordering adopted (§9); AP-M, INV-2 and CMP-2 interactions adopted (§10–§12); Failure Ownership adopted — no new classes, FR-CAN-1, earliest-applicable-layer (§13); OB-1..OB-10 dispositions ADOPTED (§14); Ordering Clarification adopted and incorporated at D-8 (§15–§16); ED-33 DISCHARGED (§17); migration boundary adopted — no implementation change (§18). Wave 1 declared COMPLETE.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-RES-02-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0154-resolution-overlay-reconciliation-discovery-package.md` (D-RES2-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0154-resolution-overlay-reconciliation-analysis-package.md` (D-RES2-2)
  - Fixed inputs: `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md`; `docs/adr/ADR-0153-registry-resolution-model.md` (RG-1..RG-5; resolution context; failure-ownership precedence)
  - Role baseline: `docs/adr/ADR-0097-registryhub-architectural-role.md`
  - Conflict record: ED-33 (`.fugue/future/future-concern-register.md`, retired on discharge); PRR-01 findings §5 A-4, §9 Stream E (`.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md` L420–439, L637–674)
  - Reconciliation mandate: AD-PRR-01-01 §8 — explicit reconciliation required; no silent migration
  - Code evidence (conformance posture, never justification): `chorais/execution/registry_precedence_overlay_contract.py` (six-layer chain L17–25; validation L297–343; typed errors L149–215); `chorais/execution/hub.py` L440–560 (enforcement chain L446–454; accessor gate L507–517); `chorais/execution/discovery.py` L1267–2156 (layer stamping L2115–2156); `chorais/execution/compat/provider_registry_shim.py` L279–411 (coercion funnel); `chorais/execution/precedence_engine.py` (arbitrates evaluator signals, not identities); `tests/unit/test_registry_precedence_overlay_contract_x64.py`
  - Disposition: AD-ADR-RES-02-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-RES-02-SUBMISSION-01.md`)
- Disposition Authority: external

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

Accepted (Ratified) — AD-ADR-RES-02-SUBMISSION-01, 2026-11-25.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-RES-02-COMMISSION-01 §6/§11), submitted as
D-RES2-1/D-RES2-2/D-RES2-3, reviewed and ACCEPTED by
AD-ADR-RES-02-SUBMISSION-01. All ten acceptance criteria
(AC-RES2-1..AC-RES2-10) were determined SATISFIED. The Authority
adopted O-RES2-A Reconciliation By Reclassification as standing
architecture, established Declaration Admission Governance as a
standing architectural concern, and DISCHARGED ED-33 — the
reconciliation ordered by AD-PRR-01-01 §8 is satisfied by this ADR.
Two clarifications were adopted by the ratifying act and are
incorporated at their determinations: the Declaration Admission
Governance Clarification (DAG is not Discovery, Selection,
Resolution or Compatibility, and SHALL NOT construct candidate
sets, select candidates, consult authority, evaluate compatibility
or invoke capability; incorporated at D-1) and the Ordering
Clarification (Semantic Ordering > Representational Ordering — the
OB-2 objective is Equivalent Admission Outcome consistent with
CON-2, not identical enumeration, encoding or syntax; incorporated
at D-8). Wave 1 is COMPLETE. No implementation is authorised; no
doctrine was reopened.

---

# 1. Title

```text
ADR-0154 — Resolution Overlay Reconciliation

The RegistryHub precedence-overlay machinery is
Declaration Admission Governance: construction-time
declaration decoration, admission-time governance
arbitration, and access-time declared-policy
validation — pre-resolution infrastructure, not
resolution, not selection, not an exercise-time
mechanism.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-RES-02-SUBMISSION-01,
2026-11-25.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-RES2-1, D-RES2-2,
D-RES2-3); reviewed and ACCEPTED; O-RES2-A ADOPTED
(Reconciliation By Reclassification); Declaration
Admission Governance ESTABLISHED; ED-33 DISCHARGED;
OB-1..OB-10 DISPOSITIONED; DAG Clarification ADOPTED;
Ordering Clarification ADOPTED.

Wave 1 COMPLETE. No implementation authorised.
No doctrine reopened. No silent migration
authorised.
```

---

# 3. Context

The Registry Architecture programme (ADR-0151, ADR-0152, ADR-0153) has
established ratified doctrine for registry identity, addressability and
resolution. Separately, the Chorais estate operates a RegistryHub
precedence-overlay machinery: a declared six-layer chain

```text
runtime_registry_hub > workspace_overlay > scena_overlay >
plugin_override > loader_discovery > stdlib_default
```

governing how competing declarations of a registry entry are admitted,
with a governed coercion funnel that normalises legacy surfaces into
hub construction.

The programme's reconciliation review (PRR-01 §5 A-4) recorded this
machinery as unreconciled against adopted doctrine AP-M (*declarations
are exercised*) and INV-2 (*seven-gate exercise chain; failures are
conditions, not records; fail-closed*), registered the conflict as
future concern ED-33, and the Authority determined (AD-PRR-01-01 §8)
that reconciliation requires an explicit act — no silent migration.

This ADR performs that reconciliation. Its inputs are fixed: identity,
addressability and resolution doctrine are not reopened, and no
implementation is authorised.

---

# 4. Problem Statement

```text
Can the RegistryHub precedence-overlay machinery
be reconciled with Identity, Addressability and
Resolution doctrine and with AP-M, INV-2, CMP-2,
FR-CAN-1 and OC-01B?

If yes — in what architectural position does each
identified overlay behaviour stand?

If no — what must be amended, decommissioned or
routed?
```

Bounded by the ten-behaviour inventory (OB-1..OB-10) established in the
discovery package and the seven mandatory commission questions
(R2Q-1..R2Q-7).

---

# 5. Decision Drivers

```text
DD-1  ADR-0153 D-1 — the Resolution Layer owns resolution;
      authority domains, discovery surfaces, entrypoints and
      selection surfaces contribute only
DD-2  ADR-0153 D-3 — canonical regimes RG-1..RG-5 are closed;
      no new regime may be introduced
DD-3  ADR-0153 D-6 — failure-ownership precedence
      (Discovery → Resolution → Trust → Compatibility),
      earliest applicable layer, single classification,
      no new failure classes
DD-4  AP-M — declarations are exercised; the Registry is
      declarative/evaluative; execution is implementation
DD-5  INV-2 — invocation permitted exactly when all seven
      gates pass at the moment of use; conditions, not
      records; fail-closed
DD-6  CMP-2 — compatibility evaluation is use-time,
      reference-context, typed, fail-closed
DD-7  FR-CAN-1 / OC-01B — typed failure registry; fail-closed
DD-8  ADR-0097 — RegistryHub's ratified role baseline:
      composite resolution substrate; not a selector,
      ranker, arbitrator or registration host; authority
      resides in contracts and evaluators
DD-9  AD-PRR-01-01 §8 — explicit reconciliation required;
      no silent migration
```

---

# 6. Options Considered

```text
O-RES2-A  Reconciliation by reclassification —
          the overlay is admission governance;
          targeted amendments; doctrine untouched
          [ADOPTED]
O-RES2-B  Decommission the overlay; rely on INV-2
          gates alone [REJECTED]
O-RES2-C  Promote the overlay to a resolution
          regime (layer-precedence as RG-6)
          [REJECTED]
O-RES2-D  Status quo — preserve silently [REJECTED]
```

Full evaluation, trade-offs and risks: Analysis Package §9–§14.

---

# 7. Decision

## D-1 — Overlay Semantic Role (R2Q-1)

```text
The RegistryHub precedence-overlay machinery is

  DECLARATIVE SOURCE-SCOPE ADMISSION GOVERNANCE

  — construction-time declaration decoration,
    admission-time governance arbitration, and
    access-time declared-policy validation —

NOT resolution. NOT selection. NOT an
exercise-time mechanism.
```

Basis: the hub never selects, ranks or registers (ADR-0097 Decision 2);
no overlay surface consults authority or produces a committed
resolution result (accessor gate validates policy only; arbitration
engine arbitrates evaluator signals); all stamping, ingestion,
validation, coercion and arbitration occur at construction/ingress.
The role matches AP-M's declarative/evaluative posture for the
Registry.

The ratifying determination (§7–§8) establishes **Declaration
Admission Governance** as a standing architectural concern: its purpose
is the decoration, admission, validation, arbitration and governed
reconciliation of declarations prior to exercise. It determines whether
competing declarations may enter the exercise estate. It does not
determine identity, addressability, resolution or invocation.

**Declaration Admission Governance Clarification**
(incorporated per determination §8): Declaration Admission Governance
is not Discovery, not Selection, not Resolution and not Compatibility,
and SHALL NOT be used as a substitute for any of those architectural
concerns. Specifically it SHALL NOT construct candidate sets, select
candidates, consult authority, evaluate compatibility or invoke
capability.

## D-2 — Consumption Ordering (R2Q-2)

```text
The overlay is PRE-RESOLUTION infrastructure.

Declaration admission (construct → ingest →
validate → arbitrate → coerce) precedes
Discovery. Declared-policy validation occurs at
the validated-reference boundary, as a
pre-invocation admission condition feeding the
INV-2 Participation gate.

No overlay behaviour occupies the Resolution or
Invocation stages of the consumption chain.
```

## D-3 — AP-M Interaction (R2Q-3)

```text
The overlay does NOT modify Identity,
Addressability or Resolution. It operates only
on declarations — decorating, governing,
reconciling and validating them — before any
exercise act.

The "override" relation reconciles competing
declarations of one identity at admission:
which declaration is admitted for exercise.
This is governance over declarations, exactly
the posture AP-M assigns to the Registry.
```

The recorded ED-33 conflict thereby resolves into two narrower,
amendable items: (i) the dual precedence orderings inside the overlay
estate (D-8), and (ii) the coercion funnel's persistence as a shim
(D-7, OB-7). Neither is a doctrine conflict.

## D-4 — INV-2 Interaction (R2Q-4)

```text
Overlay mechanics COEXIST with INV-2.

Every overlay failure is a raised condition at
admission or access time, never a persisted
permission record. Every exit is fail-closed:
non-authoritative precedence policy is blocked;
arbitration blocks on any non-dominant outcome;
contract violations block admission.

The overlay adds no eighth gate; its validation
feeds the existing Participation gate as
preconditions.
```

## D-5 — CMP-2 Interaction (R2Q-6)

```text
Overlay behaviour FOLLOWS and CONSUMES
compatibility evaluation records. It does NOT
replace, and does NOT influence, the CMP-2
use-time evaluation act.

compatibility_validated on overrides is an
admission precondition record — governance about
admission, not a compatibility determination.
The CMP-2 gate remains use-time, reference-
context, typed and fail-closed.
```

## D-6 — Failure Ownership (R2Q-5)

```text
The overlay introduces NO new failure classes.
All overlay failure exits classify through
FR-CAN-1, typed and fail-closed, under the
ADR-0153 failure-ownership precedence.
```

Classification map:

```text
Precedence / overlay conflicts at admission     FF-8 Governance Failure
Arbitration non-dominant at coercion            FF-8 Governance Failure
Non-authoritative precedence policy at access   FF-7 Policy Failure
Governance override violation                   FF-8 Governance Failure
Provenance override violation                   FF-9 Provenance Failure
Security override violation                     FF-10 Trust Failure
Compatibility override violation                FF-8 Governance Failure
                                                (NOT FF-6: no use-time
                                                compatibility evaluation
                                                has occurred; the missing
                                                flag is an admission
                                                deficiency)
```

All mapped failures arise before Discovery and Resolution, so the
earliest-applicable-layer rule places them at Policy / Governance /
Provenance / Trust layers; none may be reclassified downstream as
Resolution (FF-4) or Compatibility (FF-6) failures. Single
classification is preserved.

## D-7 — Per-Behaviour Dispositions (R2Q-7)

ADOPTED dispositions (AD-ADR-RES-02-SUBMISSION-01 §14). No silent
preservation; every behaviour of the inventory is explicitly
dispositioned.

```text
OB-1  Six-layer hierarchy declaration
      → RETAIN, as declaration-admission ordering
        (doctrine language reframed; no code change)

OB-2  Dual precedence orderings
      → AMEND: reconcile the X.6.4 chain and the
        contract-layer chain into one explicitly
        declared mapping

OB-3  Overlay conflict detection
      → RETAIN (fail-closed, FF-8-classified)

OB-4  Governance-gated overrides
      → RETAIN WITH AMENDMENT: override validation
        flags clarified as admission preconditions;
        CompatibilityOverrideViolationError
        reclassified FF-8 (rename deferred to
        implementation alignment)

OB-5  Construction-time layer stamping
      → RETAIN (declaration decoration)

OB-6  Overlay ingestion + scoped defaults
      → RETAIN (source-scope posture consistent
        with layered trust doctrine)

OB-7  Coercion funnel
      → RETAIN AS GOVERNED SHIM, RETIREMENT ROUTED:
        deprecated-by-contract lifecycle already
        declared; retirement belongs to future
        implementation-alignment authority work

OB-8  Arbitration engine participation
      → RETAIN (ingress governance arbitration,
        FF-8-classified)

OB-9  Accessor policy enforcement
      → RETAIN (pre-invocation admission condition;
        FF-7-classified)

OB-10 Hub non-selection posture
      → RETAIN (already the ratified role baseline;
        consistent with ADR-0153 D-1)
```

Aggregate: reconciliation by reclassification (O-RES2-A). All ten
behaviours survive doctrine contact; nothing is retired; two targeted
amendments; one routed retirement.

## D-8 — Dual-Ordering Amendment (OB-2)

```text
The estate carries two declared orderings:

  X.6.4 chain    runtime_hub > workspace > scena >
                 plugin > loader > stdlib
                 (first element highest)

  Contract-layer chain
                 stdlib → plugins → workspace → scena
                 (later element overrides earlier)

Adopted amendment: a single declared mapping
relating the two orderings, adopted as doctrine
here and applied in code only through future
authorised implementation-alignment work.
```

**Ordering Clarification** (incorporated per determination §15):
Semantic Ordering > Representational Ordering. The objective of the
OB-2 reconciliation is Equivalent Admission Outcome — not identical
enumeration, encoding or syntax. Two ordering systems SHALL be treated
as equivalent where they produce equivalent admission outcomes
consistent with CON-2 (§16). The estate SHALL maintain one declared
semantic mapping between the X.6.4 ordering and the contract-layer
ordering; implementation alignment remains subject to future authority
approval.

## D-9 — ED-33 Disposition (AC-RES2-9)

```text
ED-33

  DISCHARGED

The reconciliation ordered by AD-PRR-01-01 §8 is
satisfied by this ADR (AD-ADR-RES-02-SUBMISSION-01
§17). The register entry is retired; the discharge
is recorded there.
```

## D-10 — Migration Boundary

```text
This ADR authorises NO implementation change.

Implementation-alignment items identified but
NOT authorised:
  - OB-2 ordering mapping in code
  - OB-4 error-class rename
  - OB-7 retirement condition and removal
  - test rework scope for the above

No silent migration. Each item requires a future
explicit authority act.
```

---

# 8. Consequences

```text
Positive
- RegistryHub migration readiness (PRR-01 Stream E
  condition) is satisfied without demolition of the
  overlay estate
- Identity, Addressability and Resolution doctrine are
  untouched — no ripple into ADR-0151/0152/0153
- The failure posture becomes explicit: every overlay
  exit is FF-classified, typed, fail-closed
- Existing contract tests largely survive; rework scope
  narrows to OB-2/OB-4 alignment and OB-7 retirement
  (speculative until implementation is authorised)

Costs and trade-offs
- The doctrine vocabulary must carry "declaration
  admission" as the overlay's architectural position —
  a standing conceptual addition alongside Resolution
- The dual-ordering amendment (D-8) is real work,
  deferred but not avoided
- The coercion funnel persists until an explicit
  retirement act; the shim debt remains visible and
  governed rather than removed
- CompatibilityOverrideViolationError retains a
  misleading name until the deferred rename
```

---

# 9. Risks

```text
R-1  Inventory completeness is assumed (A-1, E-5):
     a second overlay mechanism outside the RegistryHub
     estate would leave the reconciliation incomplete.
R-2  The dual ordering (U-1) may be a live defect rather
     than a benign duality, enlarging the OB-2 amendment.
R-3  Scena overlay stamping site (U-3) and the Chord
     stdlib governed-handoff reading (U-5) remain open;
     both are named Stream E friction points and are
     routed, not resolved, by this ADR.
R-4  Reclassification could be misread as licensing
     implementation change; D-10 states the boundary
     explicitly.
```

---

# 10. Alternatives Rejected

O-RES2-B (decommission), O-RES2-C (resolution-regime promotion) and
O-RES2-D (silent status quo) are REJECTED.

**O-RES2-B — Decommission.** The overlay provides fail-closed
declaration-conflict detection, protected-core posture and governed
override semantics that the INV-2 gates do not supply: INV-2 evaluates
at the moment of use, whereas competing declarations must be reconciled
before any use act exists to evaluate. Observed mechanics show no
doctrine violation that would justify removal, and the migration cost
would be high with no architectural gain (Analysis Package §9,
E-1 Observed).

**O-RES2-C — Promote to resolution regime.** Rejected on two
independent grounds. Doctrinally, it would reopen ADR-0153 D-3's closed
regime set and contradict D-1 — both prohibited by the commission.
Evidentially, the overlay performs no authority consultation and
produces no committed resolution result: the accessor gate validates
declared policy only, and the arbitration engine arbitrates evaluator
signals, not identities (Analysis Package §2.1, E-1 Observed).

**O-RES2-D — Status quo.** Prohibited by AD-PRR-01-01 §8 and by the
commission's no-silent-preservation constraint. Recorded because it is
the baseline against which ED-33 was registered.

---

# 11. Follow-On Considerations

```text
F-1  ED-33 register closure — EXECUTED: retired as
     DISCHARGED by AD-ADR-RES-02-SUBMISSION-01 §17
F-2  Implementation-alignment authority act for OB-2,
     OB-4 rename, OB-7 retirement and test rework (D-10)
F-3  U-3 / U-5 resolution within implementation alignment
     or a successor ADR
F-4  RegistryHub conformance and CRI-LT-1 validation
     consume this reconciliation as a precondition
     (PRR-01 Stream E dependency)
F-5  Wave 1 is COMPLETE; Wave 2 (Federation, Discovery,
     Trust) follows per the adopted catalogue
```

---

# 12. Acceptance Criteria Self-Assessment

Determined SATISFIED by AD-ADR-RES-02-SUBMISSION-01 §4.

```text
AC-RES2-1  Overlay behaviour inventory completed
           SATISFIED — OB-1..OB-10 (discovery §7)

AC-RES2-2  Overlay role defined
           SATISFIED — D-1

AC-RES2-3  Consumption ordering reconciled
           SATISFIED — D-2

AC-RES2-4  AP-M interaction reconciled
           SATISFIED — D-3

AC-RES2-5  INV-2 interaction reconciled
           SATISFIED — D-4

AC-RES2-6  CMP-2 interaction reconciled
           SATISFIED — D-5

AC-RES2-7  Failure ownership determined
           SATISFIED — D-6

AC-RES2-8  Every identified overlay behaviour
           dispositioned
           SATISFIED — D-7 (ten of ten; ADOPTED
           dispositions, no silent preservation)

AC-RES2-9  ED-33 dispositioned
           SATISFIED — D-9 (DISCHARGED, §17)

AC-RES2-10 No doctrine reopened
           SATISFIED — ADR-0151/0152/0153 consumed
           as fixed inputs throughout; commission
           §8 constraints honoured
```

---

# 13. Governance Independence Note

This ADR performs the explicit reconciliation ordered by
AD-PRR-01-01 §8. It was recommended by the Architecture Adoption
activity and effected only by the external Authority determination
AD-ADR-RES-02-SUBMISSION-01. It redefines no identity, addressability,
resolution or discovery doctrine; it authorises no implementation
change; and no overlay behaviour is preserved silently — every
behaviour of the inventory carries an explicit adopted disposition
(D-7) and every deferred item (D-10) awaits separate authority action.

---

*End of ADR-0154.*
