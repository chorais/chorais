# ECOS-F:3:5
# D-8 — Execution Record

## Status

Execution Deliverable — Work Unit Execution Record

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

Commissioned under the ECOS-F:3 Charter following acceptance of
ECOS-F:3:1, ECOS-F:3:2, ECOS-F:3:3 and ECOS-F:3:4, consistent with the
accepted sequencing catalogue and dependency model. Executed 2026-11-19
against the lattice repository.

---

# Execution Summary

The F-D Discovery & Exchange and F-E Observation & Health cohorts were
derived at field level, in the recorded order following the accepted
dependency model:

```text
CCR-STAGE-24   FD-DISCOVERY-RESULT-RECORDS                   derived
CCR-STAGE-25   FD-DISCOVERY-CONTEXT-RECORDS                  derived
CCR-STAGE-26   FD-RANKING-SELECTION-RECORDS                  derived
CCR-STAGE-27   FD-DISTRIBUTED-DISCOVERY-RECORDS              derived
CCR-STAGE-28   FD-EXCHANGE-RECORDS                           derived
CCR-STAGE-29   FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS  derived
CCR-STAGE-30   FE-ANALYTICS-OBSERVATION-RECORDS              derived
CCR-STAGE-31   FE-AGGREGATE-OBSERVATION-RECORDS              derived
CCR-STAGE-32   FE-HEALTH-RECORDS                             derived
```

Cohort totals (counted from the register source):

```text
126 fields · 76 invariants · 15 verbatim closed enums ·
1 disclosed enum posture · 28 typed reference fields carrying
47 typed targets · 2 disclosed provenance corrections
```

Register advanced to revision 5 with revisions 1–5 supported.

---

# Acceptance Criteria Coverage

## AC1..AC9 — complete field-level derivation per class

```text
AC1  CCR-STAGE-24  FD-DISCOVERY-RESULT-RECORDS                   SATISFIED
AC2  CCR-STAGE-25  FD-DISCOVERY-CONTEXT-RECORDS                  SATISFIED
AC3  CCR-STAGE-26  FD-RANKING-SELECTION-RECORDS                  SATISFIED
AC4  CCR-STAGE-27  FD-DISTRIBUTED-DISCOVERY-RECORDS              SATISFIED
AC5  CCR-STAGE-28  FD-EXCHANGE-RECORDS                           SATISFIED
AC6  CCR-STAGE-29  FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS  SATISFIED
AC7  CCR-STAGE-30  FE-ANALYTICS-OBSERVATION-RECORDS              SATISFIED
AC8  CCR-STAGE-31  FE-AGGREGATE-OBSERVATION-RECORDS              SATISFIED
AC9  CCR-STAGE-32  FE-HEALTH-RECORDS                             SATISFIED
```

Evidence: derivation reports D-1 and D-2; register source; derivation
manifest (results artefact).

## AC10 — no partially derived class

```text
SATISFIED — all nine derived classes carry field_derivation: complete.
```

## AC11..AC13 — ratified authority on every field, invariant and enumeration

```text
AC11 every field cites ratified authority        SATISFIED
AC12 every invariant cites ratified authority    SATISFIED
AC13 every enumeration cites ratified authority  SATISFIED
```

Disclosures: 15 verbatim enums cite their owning determinations
verbatim; 1 disclosed enum posture (S31 Aggregate Product) records that
the owning determination does not assert closure — carried
recorded-not-asserted-closed, never silently closed. Unratified
vocabularies were not minted (ACA-10 degraded labels, participation
tokens, delivery-state set, nine-surface names, health-status set all
kept recorded-not-enumerated).

## AC14 — traceability complete

```text
SATISFIED — every derivation traces to its owning ADR determination;
all nine entries retain their staging_ref; the two staged-metadata
provenance corrections are disclosed rather than silent (OBS-FE-1
posture).
```

## AC15 — cross-family references disclosed

```text
SATISFIED — all 26 cross-family typed targets are disclosed as
crystallised at derivation (ECOS-F:3:5) in their field value_rules and
in the family headers. Open-by-amendment postures (S30 Source Anchors
per ACA-09; S32 Observation Inputs per D-10 category mapping) are
disclosed at the field: widening is an owning-record amendment, never a
register-side addition.
```

## AC16 — dependency impacts recorded

```text
SATISFIED — D-6 Dependency Impact Assessment records the 47 crystallised
targets, confirms no dependency cycle, confirms the accepted ECOS-F:3:1
baseline is not amended, and establishes that the remaining staged
surface (7 F-F classes) has no dependency on this cohort.
```

## AC17..AC19 — register integrity

```text
AC17 no unrelated family modified          SATISFIED
     (FA, FB, FC, FF, FABRIC and the FA-ASSERTION implementation
     surface unchanged)
AC18 register revision advances cleanly    SATISFIED
     (revision 4 → 5; supported_revisions [1,2,3,4,5]; revision-5 note
     follows the established pattern)
AC19 crosswalk synchronised                SATISFIED
     (regenerated with the full battery; drift empty)
```

## AC20..AC25 — verification

```text
AC20 generation succeeds                   PASS
AC21 regeneration gate passes              PASS (empty diff; determinism
                                           checksum corroborated)
AC22 build passes                          PASS
AC23 vet passes                            PASS
AC24 tests pass                            PASS (all packages)
AC25 certification passes                  PASS (revision 5, 43 classes,
                                           11/11 fixtures)
```

Evidence: regeneration report (D-4); certification report (D-5);
verification results artefact.

## AC26 — IC-5 results-capture discipline

```text
SATISFIED — dedicated machine-readable results artefacts produced:

results/ECOS-F-3-5-derivation-manifest.yaml
results/ECOS-F-3-5-verification.yaml

All counts are counted from the register source (awk over the YAML),
not estimated. Nothing is represented as implemented capability that is
not the FA-ASSERTION surface; all nine derived classes remain
generation: deferred.
```

## AC27..AC29 — scope boundaries

```text
AC27 no out-of-scope implementation         SATISFIED
AC28 discovery runtime not implemented      SATISFIED
AC29 observation runtime not implemented    SATISFIED
```

No provider was modified. No contract beyond the sanctioned register
derivations was amended. No envelope structure was amended. No
collection, relationship, query, indexing, pagination, transaction,
concurrency, analytics or health runtime capability was implemented.
FA-ASSERTION remains the sole field-level-implemented, generation:
active class.

## AC30 — completion statement

The commissioned completion statement:

```text
Every class within the
Discovery, Exchange,
Observation and Health
cohorts possesses a
complete, traceable
and ratified field-level
derivation.
```

is demonstrably true:

```text
All nine classes carry complete, traceable, ratified field-level
derivations recorded in the register, verified by the full battery,
and evidenced by the derivation reports, amendment record and
machine-readable manifest.
```

---

# Success Criteria Coverage

```text
SC-1  the F-D cohort is completely derived              SATISFIED
SC-2  the F-E cohort is completely derived              SATISFIED
SC-3  discovery semantics are field-level defined       SATISFIED
      (request, result, context, ranking, exchange,
      re-evaluation surfaces)
SC-4  observation semantics are field-level defined     SATISFIED
      (analytics observation, aggregate observation,
      health surfaces)
SC-5  IC-1 advances materially toward final discharge   SATISFIED
      (36/43 dispositioned-or-better; 7 staged remain,
      all F-F)
```

---

# Observations Recorded

```text
OBS-FE-1  staged derivation_source "responsibility table" names no
          ratified artefact (S30, S32) — corrected to the actual
          ratified sources with disclosure; provenance correction only.

OBS-FE-2  aggregate-product set closure not asserted by ADR-0131 D-8 —
          enum carried recorded-not-asserted-closed with disclosure.

OBS-FE-3  no composition-timestamp convention ratified — no Recorded At
          field introduced for the aggregate record, with disclosure.

Newly crystallised typed edges (28 fields / 47 targets) — recorded in
the derivation manifest and register amendment record; the ECOS-F:3:1
dependency baseline is not amended; no cycles detected.

Generator assessment — no generator amendment required; derivation
prose computed from live counts and updated correctly at revision 5.
```

No DECOR refresh was directed during execution; Refresh 37 remains the
reconciliation of record (ECOS-F:3:4 D-7 posture).

---

# Deliverable Set

```text
D-1  ECOS-F-3-5-discovery-exchange-derivation-report.md
D-2  ECOS-F-3-5-observation-health-derivation-report.md
D-3  ECOS-F-3-5-register-amendment-record.md
D-4  ECOS-F-3-5-regeneration-report.md
D-5  ECOS-F-3-5-certification-report.md
D-6  ECOS-F-3-5-dependency-impact-assessment.md
D-7  results/ECOS-F-3-5-derivation-manifest.yaml
     results/ECOS-F-3-5-verification.yaml
D-8  ECOS-F-3-5-execution-record.md (this record)
```

---

# IC-1 Position After Execution

```text
Before:  27/43 derived-or-better; 16 staged; 1 determined
After:   36/43 dispositioned-or-better (35 derived-or-better);
         7 staged; 1 determined
         (43 references dispositioned: 1 implemented + 34 derived +
         1 determined + 7 staged)

Remaining staged surface: 7 classes, all F-F (evolution, maturity,
dissonance).

Critical path: all four audit-identified critical-path classes
(CCR-STAGE-1, 6, 15, 41) remain discharged.
```

---

# Submission

ECOS-F:3:5 is submitted for Authority disposition. No acceptance,
closure or next-work-unit commissioning is self-granted. Recognition of
a next logical work unit (the accepted sequencing baseline identifies
ECOS-F:3:6 F-F Evolution, Maturity & Dissonance as the final derivation
cohort) would constitute recognition only, not a commission.

---

## End Of Execution Record
