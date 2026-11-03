# ADR-GOV Programme Record
## Governance Methodology Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | None (Programme-Level) |
| Document Type | Programme Record |
| Subject | Governance Methodology Formalisation |
| Status | OPEN |
| Record Class | Programme Constitutional Record |
| Stage | Programme Open |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Programme Statement

ADR-GOV is opened to formally govern the governance methodology identified by the closed FM-M4 tranche.

FM-M4 determined, and authority accepted (FM-M4-D11-AUTHORITY-01), that a repeatable, coherent governance methodology was observed across the ADR-0101 through ADR-0106 population and that this methodology justifies formal governance review through a dedicated ADR-GOV programme.

ADR-GOV shall subject that methodology — expressed as six candidate ADRs — to formal:

```text
Draft Review
Amendment Review
Ratification Review
Authority Decision
```

ADR-GOV treats FM-M4 outputs as evidence, not authority.

---

# 2. Constitutional Context

ADR-GOV is the successor programme to FM-M4 under the relationship recorded in FM-M4-CLOSURE-01 §7:

```text
FM-M4
  ↓
Produces Evidence

ADR-GOV
  ↓
Produces Governance
```

FM-M4 shall not be treated as governance authority.

FM-M4 shall be treated as governance evidence.

FM-M4 is CLOSED and shall not be reopened.

---

# 3. Authority References

```text
FM-M4-D11-AUTHORITY-01
    Programme establishment
    Candidate scope approval (§6)
    Boundary conditions BC-01 through BC-05 (§7)
    Skill sequencing determination (§8)
    Template disposition (§9)

FM-M4-CLOSURE-01
    Tranche closure (§8)
    Successor direction (§9)
    Closure declaration (§10)

ADR-GOV Programme Opening Commission
    Opening authorisation
    State and history domain assignment
    Constitutional separation principles SP-01 through SP-03
```

---

# 4. Programme Independence

## 4.1 Independence Principle

```text
ADR-GOV ≠ ECOS
ADR-GOV ≠ FM-M4
```

Neither programme governs the other.

## 4.2 Zero-Contamination Rules

- No ECOS tranche shall be opened under ADR-GOV.
- No ADR-GOV tranche shall be recorded under ECOS.
- No ECOS governance artefact shall be amended by ADR-GOV.
- No FM-M4 historical record shall be amended by ADR-GOV.
- All authority remains programme-local.
- All governance records remain programme-local.

## 4.3 Evidence Relationship

ECOS provides evidence (the ADR-0101 through ADR-0106 corpus, consumed via FM-M4 analysis).

FM-M4 provides evidence (the discovery population).

ADR-GOV performs governance.

Evidence may flow inward.

Authority does not flow.

---

# 5. State Domains

## Working State

```text
.fugue/state/adr-gov
```

Exclusive working-state domain. ADR-GOV shall not record active state within `.fugue/state/` root or any other state domain. The `.fugue/state/fm-m4` domain is deleted and its override expired; it shall not be recreated.

## Historical Record

```text
.fugue/history/governance/ADR-GOV
```

Constitutional record location.

## Historical Boundaries

FM-M4 historical records (`.fugue/history/governance/FM-M4/`) are immutable evidence: citable, never amendable.

---

# 6. Programme Objectives

| ID | Objective |
|---------|---------|
| GO-1 | Establish programme constitution with independent state and historical domains |
| GO-2 | Carry the six candidate ADRs into governed drafting and review |
| GO-3 | Draft evidence-faithfully: observed ≠ inferred, gaps visible |
| GO-4 | Comply with Authority Conditions, Boundary Conditions and Institutionalisation Conditions |
| GO-5 | Maintain D6 gap and D8 risk visibility throughout drafting and review |
| GO-6 | Keep skills and templates downstream of ratification; record implications only |

---

# 7. Candidate ADR Set

All six candidates are authority-approved for initiation (FM-M4-D11-AUTHORITY-01 §6). No ADR is considered approved for governance. All remain candidates subject to the full review lifecycle.

| Candidate | Title | Initiation Disposition | Conditions |
|---------|---------|---------|---------|
| ADR-GOV-0101 | Fugue Governance Lifecycle | Approved for drafting | — |
| ADR-GOV-0102 | Governance Artefact Model | Approved for drafting | — |
| ADR-GOV-0103 | Review and Challenge Process | Approved for drafting | — |
| ADR-GOV-0104 | Ratification and Authority Model | Conditionally approved | Single-authority population, continuity and variation gaps must be explicitly acknowledged; unobserved authority structures shall not be assumed |
| ADR-GOV-0105 | Open Question Governance | Approved for drafting | Destination governance and execution responsibilities shall be explicitly reviewed |
| ADR-GOV-0106 | Programme Governance and Closure | Conditionally approved | Observed vs inferred programme governance/closure distinguished; closure mechanisms not generalised beyond evidence |

---

# 8. Deliverables

## Constitutional Deliverables (Complete)

| ID | Deliverable | Status |
|---------|---------|---------|
| C1 | ADR-GOV Charter | COMPLETE |
| C2 | ADR-GOV Programme Record | COMPLETE |
| C3 | ADR-GOV Shared Understanding | COMPLETE |

## Programme Deliverables (Pending Tranche Work)

| ID | Deliverable | Status |
|---------|---------|---------|
| P1 | ADR-GOV-0101 through ADR-GOV-0106 draft populations | IN PROGRESS — 0101, 0102, 0103 ACCEPTED GOVERNANCE (ADR-GOV-T1, CLOSED per ADR-GOV-T1-CLOSURE-01); 0104, 0105, 0106 candidates pending successor tranches |
| P2 | Review, amendment and ratification records per ADR | PARTIAL — complete for 0101, 0102, 0103 (three full lifecycle cycles in ADR-GOV-T1 records); pending for 0104, 0105, 0106 |
| P3 | Authority determinations per ADR | PARTIAL — enacted for 0101, 0102, 0103; pending for 0104, 0105, 0106 |
| P4 | Programme determination | PENDING |

---

# 9. Evidence Baseline

The following FM-M4 historical artefacts are authorised evidence. All are located under `.fugue/history/governance/FM-M4/` and are immutable.

## Discovery Evidence

| Artefact | Role |
|---------|---------|
| FM-M4-shared-understanding.md | Methodology framing |
| FM-M4-evidence-catalogue.md | Evidence population definition |
| fm-m4-governance-pattern-analysis.md (D3) | Observed governance patterns |
| fm-m4-governance-primitives-analysis.md (D4) | 44 candidate primitives |
| fm-m4-governance-model-analysis.md (D5) | Single coherent composition; 4 binding variants; 2 object scales |
| fm-m4-governance-gap-analysis.md (D6) | 32 gaps |
| fm-m4-governance-skill-opportunities.md (D7) | Capability structures |
| fm-m4-governance-risk-analysis.md (D8) | Structural singularity and failure modes |
| fm-m4-governance-institutionalisation-assessment.md (D9) | INSTITUTIONALISE WITH CONDITIONS; IC-01 through IC-06 |
| fm-m4-governance-adr-programme-recommendation.md (D10) | RECOMMEND WITH CONDITIONS; staged sequencing |

## Trail Evidence

```text
archive/fm-m4-evidence-review-adr-0101.md
archive/fm-m4-evidence-review-adr-0102.md
archive/fm-m4-evidence-review-adr-0103.md
archive/fm-m4-evidence-review-adr-0104.md
archive/fm-m4-evidence-review-adr-0105.md
archive/fm-m4-evidence-review-adr-0106.md
```

Six chronological reconstructions forming the primary citation base (358 GB-IDs).

## Authority Evidence

```text
FM-M4-D11-AUTHORITY-01.md
FM-M4-RECONCILIATION-01.md
FM-M4-CLOSURE-01.md
```

## Evidence Constraint

Evidence shall be cited by path and locator.

Evidence shall not be revised, amended or reinterpreted as governance without governed review.

---

# 10. Programme Lifecycle

```text
Programme Open
        ↓
Tranche Opening
        ↓
Shared Understanding Formation (tranche)
        ↓
Candidate ADR Drafting
        ↓
Draft Review
        ↓
Amendment Review
        ↓
Ratification Review
        ↓
Authority Decision (per ADR)
        ↓
Programme Reconciliation
        ↓
Programme Closure
```

---

# 11. Active Constraints

## 11.1 Weakly-Evidenced Concerns

The following remain active constraints and shall remain visible throughout execution:

```text
IC-A  Authority continuity
IC-B  Authority variation
IC-C  Binding-selection behaviour
IC-D  Between-cycle governance
IC-E  Governance measurement
```

## 11.2 Boundary Conditions (FM-M4-D11-AUTHORITY-01 §7)

```text
BC-01  FM-M4 outputs remain evidence; they do not become
       governance automatically.
BC-02  All ADR-GOV artefacts remain subject to draft,
       amendment and ratification review and authority decision.
BC-03  D6 gaps and D8 risks remain visible; never silently
       resolved through assumption.
BC-04  Areas lacking evidence are identified as such.
BC-05  Codification shall not exceed evidence.
```

## 11.3 Institutionalisation Conditions (D9 §6)

```text
IC-01  Observed behaviour remains distinguishable from
       inferred behaviour.
IC-02  Unexercised authority structures shall not be assumed.
IC-03  Single-authority evidence limitations remain visible.
IC-04  Variant bindings remain explicitly identified.
IC-05  Governance gaps are carried forward, not silently resolved.
IC-06  Future governance shall not exceed available evidence.
```

---

# 12. Risks

| ID | Risk | Source |
|---------|---------|---------|
| R1 | Codification exceeds evidence (over-formalisation) | D8, BC-05 |
| R2 | Governance inflation without proportional benefit | D8 |
| R3 | Structural singularity normalised into multi-authority assumptions | D8, IC-02 |
| R4 | Gaps resolved by drafting convenience rather than governed review | D6, BC-03 |
| R5 | Evidence reinterpretation during drafting drifts from FM-M4 record | IC-01 |

---

# 13. Success Criteria

- SC1 — Each candidate ADR completes the review lifecycle or carries an explicit, evidence-justified deferral.
- SC2 — Each ratified ADR carries a ratification record and authority decision.
- SC3 — Observed, inferred and unobserved behaviour remain explicitly distinguished in every ADR.
- SC4 — The five weakly-evidenced concerns remain explicitly treated in every affected ADR.
- SC5 — A programme determination can describe what became governance, what did not, and why.

---

# 14. Boundary Compliance

- Working state: `.fugue/state/adr-gov/` only. No files written to `.fugue/state/` root or any other state domain.
- Historical records: written only to `.fugue/history/governance/ADR-GOV/`.
- FM-M4 historical records: read-only; cited by path.
- ECOS: untouched.
- No ADR drafting, standards, skills or templates performed at programme opening.

---

# Opening Declaration

ADR-GOV is hereby opened as an independent governance programme, the constitutional successor to FM-M4 evidence, operating under the authority established by FM-M4-D11-AUTHORITY-01 and directed by FM-M4-CLOSURE-01.

```text
ADR-GOV
STATE = OPEN

Current Stage:
Active tranche ADR-GOV-T4 — Programme Governance Evidence Acquisition
(OPENED 2026-11-03 under the ADR-GOV-T4 Opening Commission;
 DECOR-ADR-GOV.T4; TIER-3 charter provenance, confidence 50 LOW)

Tranche Status:
ADR-GOV-T1  CLOSED 2026-11-02 (ADR-GOV-T1-CLOSURE-01, ENACTED)
            Charter complete — 0101, 0102, 0103 ACCEPTED GOVERNANCE
ADR-GOV-T2  CLOSED 2026-11-03 (ADR-GOV-T2-CLOSURE-01, ENACTED)
            Charter complete — 0105 ACCEPTED GOVERNANCE
            34 active open questions carried forward unchanged
ADR-GOV-T3  CLOSED 2026-11-03 (ADR-GOV-T3-CLOSURE-01, ENACTED)
            Charter complete — 0104 ACCEPTED GOVERNANCE (DG-02 consumed via
            T3-D4; authority mechanics adopted AD-01…AD-11, authority
            structure explicitly non-adopted NA-01…NA-12)
            39 active open questions carried forward unchanged
            Successor recommendation: ADR-GOV-0106 REQUIRE ADDITIONAL
            EVIDENCE (scope-free, non-authorising)
ADR-GOV-T4  OPENED 2026-11-03 (DECOR-ADR-GOV.T4)
            Theme: Programme Governance Evidence Acquisition
            T4-D1…D3 COMPLETE at opening; T4-D4 COMPLETE — Decision Gate
            DG-04 rendered (REQUIRE ADDITIONAL EVIDENCE; ADR-GOV-0106
            position unchanged); T4-D5 NOT AUTHORED (valid absence)
ADR-GOV-T4  CLOSED 2026-11-03 (ADR-GOV-T4-CLOSURE-01, ENACTED)
            Charter complete — evidence-acquisition objective discharged
            honestly (expansion narrow, instance accumulation rejected);
            DG-04 preserved; carry-forwards transferred unchanged
            (CF-A…CF-F); successor recommendation: ADR-GOV-0106 REQUIRE
            ADDITIONAL EVIDENCE (scope-free, non-authorising)

Programme State:
ADR-GOV
STATUS = OPEN
STATE  = INTER-TRANCHE
(entered for the fourth time — post-T1, post-T2, post-T3, post-T4)
Next constitutional decision: consideration of future ADR-GOV activity,
 including whether any successor tranche is warranted against the
 T4-CLOSURE-01 CF-A…CF-F populations — reserved to the programme
 authority. No successor tranche is opened or authorised.

Decision Gate (rendered in T4-D4):
DG-04 evidence remains insufficient — continue gathering — SELECTED
DG-05 sufficient evidence for ADR-GOV-0106 evaluation — rejected

Accepted Governance Corpus:
ADR-GOV-0101 Lifecycle Governance
ADR-GOV-0102 Governance Artefact Model
ADR-GOV-0103 Review and Challenge Governance
ADR-GOV-0104 Ratification and Authority Governance
ADR-GOV-0105 Open Question Record Governance

Open Question Population:
39 ACTIVE — attached to owning registers
(34 inherited + 5 ADR-GOV-0104; OQ-T3-01…03 owned by T3-D4 register)

Weakly-Evidenced Concerns:
IC-A Carried · IC-B Carried · IC-C Carried
IC-D Expanded But Thin (primary T4 re-evaluation subject, TO-19)
IC-E Carried

Deferred Governance Territory:
ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE — the evidence gap T4 addresses;
 not an assumption of outcome

FM-M4:
CLOSED — Evidence Source Only

ECOS:
Unchanged — Independent
```

---

End of Programme Record