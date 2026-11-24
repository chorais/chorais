# AUTHORITY DETERMINATION
## AD-P7-PHASE4-COMPOSITE-01

**Programme:** DEMO-ALIGNMENT  
**Tranche:** DEMO-AL:1  
**Authority Basis:**
- AD-P7-REVIEW-01
- AD-P7-WP7-REVIEW-01
- FM-M7 Fugue-Fast Methodology
- P7-PHASE4-EXECUTION-INSTRUMENT.md

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Authority Intent

This determination adopts the FM-M7 Fugue-Fast model.

The Authority finds that:

- the P6 baseline is frozen and validated;
- the P7 assessment chain is complete;
- P7-WP-7 has resolved the recovery-versus-retirement question;
- remaining work is executional rather than investigative;
- additional determination loops would not materially improve assurance.

Accordingly, execution authority, acceptance criteria, burn-in requirements,
and closure conditions are combined into a single authority act.

---

# 2. Approved Scope

The following activities are authorised.

## Stage 4A — Orphan Estate Cutover

Approved:

- D1 Distributed Execution retirement.
- D8 Simulator retirement.
- Retirement of provider endpoint skins carrying broken-auth patterns.
- Retirement of orphan web/mesh endpoint estates.
- Archive creation for:
  - planner concepts;
  - scheduler concepts;
  - stability-envelope-propagation concepts;
  - provider certification engine.

Not approved:

- recovery of the distributed execution estate;
- mounting any retired distributed execution endpoint;
- recovery of simulator-fed certification.

---

## Stage 4B — Duplicate Surface Cutover

Approved:

- duplicate runtime surface retirement;
- duplicate health surface retirement;
- duplicate auth-session surface retirement;
- duplicate live surface retirement;
- duplicate SPA mount retirement.

Condition:

Origin-served surfaces remain authoritative and verified throughout.

---

## Stage 4C — Inventory Reconciliation

Approved:

- inventory re-run;
- retirement-readiness statement;
- residual estate verification;
- closure evidence generation.

Expected residual estate:

- deferred stress surfaces;
- deferred chaos surfaces;
- associated deferred recovery assets approved under DEMO-AL:4 intake.

---

# 3. Formal Dispositions

| Estate | Disposition |
|----------|-------------|
| Distributed Execution | RETIRE |
| Planner Concepts | ARCHIVE |
| Scheduler Concepts | ARCHIVE |
| Stability Envelope Propagation | ARCHIVE |
| Simulator Estate | RETIRE |
| Provider Certification Engine | ARCHIVE |
| Telemetry | DEFER DEMO-AL:4 |
| Mesh Topology | DEFER DEMO-AL:4 |
| Performance | DEFER DEMO-AL:4 |
| Chaos | DEFER DEMO-AL:4 |
| Stress | DEFER DEMO-AL:4 |
| Governance & Provenance | SEPARATE WORK PACKAGE REQUIRED |

---

# 4. DP-PH4-1 Ruling

The sixteen orphaned runtime-chaos endpoint sites are ruled:

**DEFER**

Basis:

- consistent with D5 disposition;
- consistent with DEMO-AL:4 ownership;
- no retirement activity authorised against them in Phase 4.

---

# 5. Acceptance Criteria

The following criteria are adopted as binding.

## PH4-AC-1

All authorised retirements possess a provenance trail.

## PH4-AC-2

Required archives are created and recorded before retirement.

## PH4-AC-3

No deferred estate is modified outside authorised scope.

## PH4-AC-4

Origin serving remains operational throughout execution.

## PH4-AC-5

WS-1, WS-3 and P6 verification suites remain passing.

## PH4-AC-6

Presence wire contract remains byte-identical.

## PH4-AC-7

Inventory reconciliation produces expected residual scope.

## PH4-AC-8

No truthfulness regression is introduced.

---

# 6. Burn-In Authority

The executor shall perform burn-in after each stage.

Minimum required evidence:

```text
Stage 4A Burn-In
Stage 4B Burn-In
Stage 4C Inventory Reconciliation
```

Burn-in may be combined where practical provided evidence remains attributable
to the changes performed.

All failures shall be recorded.

---

# 7. Authority-by-Exception

Further authority review is NOT required if:

- scope remains unchanged;
- PH4-AC-1 through PH4-AC-8 pass;
- burn-in evidence passes;
- inventory variance is explained;
- no new truthfulness concern is discovered.

Authority review IS required if:

- acceptance criteria fail;
- new routes are proposed;
- recovery work is introduced;
- deferred estates are modified;
- provenance requirements cannot be satisfied.

---

# 8. Automatic Completion Clause

Under FM-M7 authority compression:

IF

- all execution stages complete;
- all burn-in requirements pass;
- all acceptance criteria pass;
- archive obligations are satisfied;

THEN

```text
P7 PHASE 4 = COMPLETE
```

without requiring a successor authority determination.

The executor is authorised to:

- record completion;
- record acceptance;
- record closure evidence;
- update programme state;
- prepare DEMO-AL:1 retirement-readiness outputs.

---

# 9. Closure Conditions

Successful completion shall produce:

- final inventory reconciliation;
- retirement evidence package;
- archive register;
- acceptance record;
- completion record.

The resulting record shall become the authoritative retirement baseline for
all future DEMO-AL activity.

---

# 10. Strategic Direction

The Authority confirms the strategic trajectory established by
AD-P7-WP7-REVIEW-01:

```text
Governance & Provenance
        ↓
Telemetry & Monitoring
        ↓
Mesh / Fabric Visualisation
        ↓
Chaos & Stress Demonstration
        ↓
Performance Evidence
```

Future capability recovery shall prioritise this sequence.

Governance & Provenance remains the highest-value recovery candidate and shall
proceed only through a dedicated authority vehicle.

---

**DETERMINATION:** APPROVED

**EXECUTION AUTHORITY:** GRANTED

**COMPLETION AUTHORITY:** DELEGATED UNDER FM-M7

**NEXT AUTHORITY EVENT:**
DPI-WP-1-COMMISSION-01
(or exception-triggered review)

---
END OF DETERMINATION
