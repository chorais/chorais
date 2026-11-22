# ECOS-F:3
# ECOS-F:3:6
# Maturity Derivation Report

## Status

Deliverable D-3 — Execution Evidence (submitted for authority review; no self-acceptance)

---

# Purpose

Record the field-level derivation of the Maturity family classes
CCR-STAGE-36 and CCR-STAGE-37 under ECOS-F:3:6.

---

# Class Discovery Note (OBS-FF-3)

Phase-1 clarification initially characterised IA-08 as
doctrine-without-structures. Re-reading at derivation authoring discovered
ratified contract schemas in IA-08 — §13A Maturity Evidence Contract and
§15A Maturity Candidate schema (with IA-08-AC6..AC10, IA-08.13/.14, §15.2
traceability chain and §7.3/§8.2 transition-candidate outputs). The
clarification posture was corrected and disclosed (OBS-FF-3, recorded in
D-1); the derivations below cite the §13A/§15A schema surfaces directly.

---

# Classes Derived

## FF-MATURITY-EVIDENCE (CCR-STAGE-36)

```text
Status promoted:    class-level staged → field-level derived
Grade:              derived-doctrine
Structure surface:  IA-08 §13A.3 Maturity Evidence Contract (schema grade)
Posture surfaces:   IA-08 §13A.1, §13A.2, §13A.4
Participation:      IA-09 §2.4/§13
Fields derived:     11
Invariants:         8
Closed enums:       0
Typed references:   Subject → FA-ENGRAM (1 cross-family edge);
                    Supporting Evolution Evidence → FF-EVOLUTION-EVIDENCE
                    (1 intra-family edge)
Generation:         deferred (Maturity runtime is a TA-01 exclusion)
```

Schema surface (IA-08 §13A.3): maturityEvidenceId, subject, evidenceType,
reason, supportingEvolutionEvidence, supportingAggregates, evaluationWindow,
observedCharacteristics, generatedAt, generatedBy — plus the common
operational-metadata surface (disclosed as at FF-EVOLUTION-STATE).

The observed-characteristics content (Durable, Queryable, Reviewable,
Immutable, Persistable) is transcribed verbatim where the schema supplies it
and is never closed. Evidence-type and stability-signal surfaces are open
(IA-08 §4.3; IA-08-AC20 "or equivalent") and are recorded-not-enumerated.

## FF-MATURITY-CANDIDATE (CCR-STAGE-37)

```text
Status promoted:    class-level staged → field-level derived
Grade:              derived-doctrine
Structure surface:  IA-08 §15A.2 Maturity Candidate schema
Participation:      IA-09 §2.4/§13
Fields derived:     8
Invariants:         8
Closed enums:       0
Typed references:   Subject → FA-ENGRAM (1 cross-family edge);
                    Supporting Evidence → FF-MATURITY-EVIDENCE
                    (1 intra-family edge)
Generation:         deferred
```

Schema surface (IA-08 §15A.2): candidateId, subject, currentAssessment,
proposedAssessment, supportingEvidence, confidence, generatedAt — plus the
common operational-metadata surface (disclosed).

The assessment vocabulary is explicitly open (IA-08 §4.4 continuous axis
with implementation-specific scoring undefined; §4.5 assessments are
evaluations rather than permanent ranks; IA-08-O6 prescribes no canonical
vocabulary) and is recorded-not-enumerated. Minting a closed assessment set
would exceed enumeration authority (ADR-0140 D-6; ACA-10 discipline).

---

# Family Sub-Totals

```text
Classes derived:    2
Fields:             19   (11 + 8)
Invariants:         16   (8 + 8)
Closed enums:       0
Typed edges:        4    (2 cross-family, 2 intra-family)
Disclosed metadata: carried on both classes under the
                    register-wide common-contract pattern
```

---

# Derivation Order

Derivation followed the mandated sequence: CCR-STAGE-36 → 37, and occurred
after the Evolution cohort so that the Supporting Evolution Evidence typed
reference (FF-MATURITY-EVIDENCE → FF-EVOLUTION-EVIDENCE) consumed a
previously derived sibling surface.

---

# Traceability

Every field, invariant and typed reference traces to the resolved chain:
ACA-09 D-3 grant → ADR-0140 D-6 (D2-1/D2-2) → IA-08 §13A/§15A → IA-09
§2.4/§13. OBS-FF-2 (singular grant vs IA-09 plural rendering) applies where
IA-09 surfaces are consumed and is routed to IC-2 review. OBS-FF-3 is
recorded in the clarification record (D-1) with its grade consequence.

No field was introduced beyond the §13A/§15A schemas and the disclosed
common metadata surface. No closed enumeration was minted (ACA-10).

---

# Submission

Submitted as deliverable D-3 of ECOS-F:3:6. Acceptance is an authority act
and is not performed here.

## End Of Maturity Derivation Report
