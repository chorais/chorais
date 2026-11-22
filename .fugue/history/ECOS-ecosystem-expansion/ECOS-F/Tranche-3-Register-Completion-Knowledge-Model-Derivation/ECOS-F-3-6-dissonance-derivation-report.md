# ECOS-F:3
# ECOS-F:3:6
# Dissonance Derivation Report

## Status

Deliverable D-4 — Execution Evidence (submitted for authority review; no self-acceptance)

---

# Purpose

Record the field-level derivation of the Dissonance family classes
CCR-STAGE-38 and CCR-STAGE-39 under ECOS-F:3:6.

---

# Class Discovery Note (OBS-FF-3)

As with the Maturity cohort (D-3), IA-08 was found at authoring to carry
ratified contract structures: §14A Dissonance Evidence Contract (schema
grade) and §15B Dissonance Candidate (example grade only — no schema block).
The derivation posture was corrected and disclosed (OBS-FF-3, recorded in
D-1).

---

# Classes Derived

## FF-DISSONANCE-EVIDENCE (CCR-STAGE-38)

```text
Status promoted:    class-level staged → field-level derived
Grade:              derived-doctrine
Structure surface:  IA-08 §14A.3 Dissonance Evidence Contract (schema grade)
Posture surfaces:   IA-08 §14A.1, §14A.2, §14A.4
Participation:      IA-09 §2.4/§13
Fields derived:     11
Invariants:         9
Closed enums:       0
Typed references:   Subject → FA-ENGRAM (2 cross-family edges — two
                    distinct engram-reference surfaces per the §14A
                    schema); Supporting Evolution Evidence →
                    FF-EVOLUTION-EVIDENCE (1 intra-family edge)
Generation:         deferred (Dissonance runtime is a TA-01 exclusion)
```

Schema surface (IA-08 §14A.3): dissonanceEvidenceId, subject, evidenceType,
reason, supportingEvolutionEvidence, supportingEngrams, evaluationWindow,
observedConflict, generatedAt, generatedBy — plus the common
operational-metadata surface (disclosed as at FF-EVOLUTION-STATE).

The observed-conflict content is transcribed verbatim where the schema
supplies it and is never closed. Evidence-type and conflict-signal surfaces
are open (IA-08 §5.2, §5.3; IA-08-AC19 "or equivalent") and are
recorded-not-enumerated.

## FF-DISSONANCE-CANDIDATE (CCR-STAGE-39)

```text
Status promoted:    class-level staged → field-level derived
Grade:              derived-doctrine
Structure surface:  IA-08 §15B example record (example grade only)
Participation:      IA-09 §2.4/§13
Fields derived:     8
Invariants:         8
Closed enums:       0
Typed references:   Subject → FA-ENGRAM (1 cross-family edge);
                    Supporting Evidence → FF-DISSONANCE-EVIDENCE
                    (1 intra-family edge)
Generation:         deferred
```

Example surface (IA-08 §15B): candidateId, subject, currentAssessment,
proposedAssessment, supportingEvidence, confidence — plus the disclosed
Generated-At symmetry and the common operational-metadata surface.

Disclosed structural choice (OBS-FF-4): the §15B example carries no
generatedAt, while the ratified §15A Maturity Candidate schema does.
Generated At is recorded zero-or-one by symmetry with the ratified schema;
this is disclosed in the register entry's classification.basis as a derived
structural choice under the ECOS-F:3:3/ECOS-F:3:4 precedent. No temporal
field was minted beyond this disclosed posture.

The assessment vocabulary is explicitly open (IA-08 §5.4 axis; §10.1/§10.2
movement examples; IA-08-O6) and is recorded-not-enumerated.

---

# Family Sub-Totals

```text
Classes derived:    2
Fields:             19   (11 + 8)
Invariants:         17   (9 + 8)
Closed enums:       0
Typed edges:        5    (3 cross-family, 2 intra-family)
Disclosed metadata: carried on both classes under the
                    register-wide common-contract pattern
Disclosed postures: 1 (Generated-At zero-or-one symmetry, OBS-FF-4)
```

---

# Derivation Order

Derivation followed the mandated sequence: CCR-STAGE-38 → 39, occurring
after the Evolution and Maturity cohorts so that the Supporting Evolution
Evidence and Supporting Evidence typed references consumed previously
derived sibling surfaces.

---

# Traceability

Every field, invariant and typed reference traces to the resolved chain:
ACA-09 D-3 grant → ADR-0140 D-6 (D2-1/D2-2) → IA-08 §14A/§15B → IA-09
§2.4/§13. OBS-FF-2 (singular grant) applies where IA-09 surfaces are
consumed and is routed to IC-2 review; OBS-FF-3 and OBS-FF-4 are recorded
in the clarification record (D-1).

No field was introduced beyond the §14A schema, the §15B example, the
disclosed Generated-At symmetry and the disclosed common metadata surface.
No closed enumeration was minted (ACA-10).

---

# Submission

Submitted as deliverable D-4 of ECOS-F:3:6. Acceptance is an authority act
and is not performed here.

## End Of Dissonance Derivation Report
