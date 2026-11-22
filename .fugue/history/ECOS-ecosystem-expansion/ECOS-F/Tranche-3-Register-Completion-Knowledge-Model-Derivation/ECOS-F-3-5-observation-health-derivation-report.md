# ECOS-F:3:5
# D-2 — Observation & Health Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the three F-E cohort classes:

```text
CCR-STAGE-30   FE-ANALYTICS-OBSERVATION-RECORDS
CCR-STAGE-31   FE-AGGREGATE-OBSERVATION-RECORDS
CCR-STAGE-32   FE-HEALTH-RECORDS
```

Register location:

```text
lattice/contracts/families/fe-observation.yaml
```

---

# Derivation Order

The commission mandates no derivation order; the recorded order follows the
accepted ECOS-F:3:1 dependency model (ADR dependency flow 0131 → 0131 →
0138), with the F-E cohort sequenced after the F-D cohort so that the
source-anchoring targets exist:

```text
CCR-STAGE-30 (ADR-0131 D-2/D-3)
    ↓
CCR-STAGE-31 (ADR-0131 D-8)
    ↓
CCR-STAGE-32 (ADR-0138)
```

---

# Per-Class Evidence

## CCR-STAGE-30 — FE-ANALYTICS-OBSERVATION-RECORDS (ADR-0131 D-2/D-3, Analytics)

```text
Grade:            derived-doctrine
Fields:           9   (Id, Request Surface, Execution Surface,
                       Result Surface, Materialisation Outcome,
                       Provenance, Source Anchors, Recorded At, Metadata)
Invariants:       8
Verbatim enums:   1   (Materialisation Outcome — [Transient, Session,
                       Persisted, Collection], consumed from ADR-0126 D-3,
                       verbatim)
Typed edges:      1   (Source Anchors → FD-DISCOVERY-RESULT-RECORDS,
                       FD-DISCOVERY-CONTEXT-RECORDS,
                       FD-RANKING-SELECTION-RECORDS)
```

Derives from ADR-0131 D-3 observation responsibilities (Identity, Request
Surface, Execution Surface, Result Surface, Materialisation Outcome,
Provenance, Source Anchors, Recording Timestamp, Metadata — request,
execution and result surfaces carrying the D-3 telemetry content verbatim)
with D-2 analytics request doctrine: fail-closed source anchoring,
recording never relaxes visibility, the never-record floor,
non-participation as a first-class outcome, the feedback prohibition
(no tenth surface, DA-FC1), governed-artefact posture and read-only
observation discipline. ADR-0131 transcribes no stored record table; the
grade records that honestly.

Disclosed items:

```text
OBS-FE-1  The staged derivation_source ("ADR-0131 responsibility table")
          names no ratified artefact. Corrected to ADR-0131 D-2/D-3 and
          disclosed in the register entry and family header. Provenance
          correction only; no contract content changed.
Typed edge disclosure:
          The ADR-0131 D-2 source list is open by amendment (ACA-09).
          The typed binding records the current register surface with
          the open posture disclosed; widening is an owning-record
          amendment, never a register-side addition. Crystallised at
          derivation (ECOS-F:3:5); cross-family reference disclosed.
```

## CCR-STAGE-31 — FE-AGGREGATE-OBSERVATION-RECORDS (ADR-0131 D-8, Analytics)

```text
Grade:            derived-doctrine
Fields:           7   (Id, Aggregate Product, Source Observations,
                       Composition Basis, Aggregate Content, Provenance,
                       Metadata)
Invariants:       8
Verbatim enums:   0
Disclosed enum
  postures:       1   (Aggregate Product — [Traversal Analytics,
                       Knowledge Heatmaps, Activation Distributions],
                       transcribed verbatim from ADR-0131 D-8, but
                       closure of the set is not asserted by the owning
                       record; carried recorded-not-asserted-closed)
Typed edges:      1   (Source Observations → FE-ANALYTICS-OBSERVATION-
                       RECORDS, non-empty)
```

Derives from ADR-0131 D-8 aggregate determinations: the three ratified
aggregate products, per-product composition inputs (transcribed verbatim),
counts-and-distributions-only aggregate content, and the composite
discipline — V-A attribution, V-B completeness, V-C re-identification
prohibition, V-D composite discipline (spanning ADR-0131 V-A..V-D and
consuming the ADR-0128 V-1..V-4 input discipline) — plus the
prohibited-products list, the never-a-collection discipline and the
fail-closed lossy-by-design posture (T-3).

Disclosed items:

```text
OBS-FE-2  Closure of the aggregate-product set is not asserted by
          ADR-0131 D-8. The enumeration is carried with the closure
          posture recorded ("recorded-not-asserted-closed"); widening
          is an owning-record amendment.

OBS-FE-3  No Recorded At field is introduced. No composition-timestamp
          convention is ratified and ADR-0131 V-D evaluates the
          composite discipline at consumption time. Disclosed in the
          classification basis.
```

## CCR-STAGE-32 — FE-HEALTH-RECORDS (ADR-0138, Health and Operations)

```text
Grade:            derived-doctrine
Fields:           7   (Id, Observation Inputs, Indicator Outcome,
                       Drift Consumption Posture, Record Classification,
                       Estate Policy Basis, Metadata)
Invariants:       9
Verbatim enums:   1   (Record Classification — [Retained-Operational,
                       Ephemeral-Derived], ADR-0138 D-1 verbatim,
                       applied per estate policy)
Typed edges:      1   (Observation Inputs → FB-GOVERNANCE-RECORDS;
                       FC-LIFECYCLE-STATE-RECORDS;
                       FC-RECOVERY-OUTCOME-RECORDS;
                       FC-REHYDRATION-RECORDS;
                       FC-VERIFICATION-GATE-RECORDS;
                       FC-DRIFT-OBSERVATION-RECORDS;
                       FC-RETENTION-ENFORCEMENT-RECORDS;
                       FD-DISCOVERY-RESULT-RECORDS;
                       FD-EXCHANGE-RECORDS)
```

Derives from ADR-0138 D-1 health responsibilities with the R-2
input/outcome binding: identity, observation inputs, indicator outcome,
drift consumption posture, record classification, estate policy basis and
metadata; the fail-closed source-anchoring, no-inference-from-silence,
reproducibility (R-2), derived-never-authoritative (with the ADR-0120
derived-record discipline), MUST-NEVER-influence and
drift-consumption-prohibition (D-6, four prohibitions) disciplines.

Disclosed items and boundaries:

```text
Typed edge disclosure:
          ADR-0138 names observable categories (D-10 CAN-observe), not
          register tokens. The typed mapping of those categories onto
          the current register surface is crystallised at derivation
          (ECOS-F:3:5) and disclosed; category amendment is an
          owning-record change, never a register-side widening.

No health-status vocabulary:
          No health-status enumeration exists or may be minted
          (ADR-0138). Indicator Outcome carries the ratified R-2
          binding only; thresholds and weights are estate-policy
          values that were never ratified and are carried as
          estate-policy-basis-resolved, never register-fixed.

Identity note:
          ADR-0138 O-2's proposal to introduce health records as a new
          artefact class was rejected by ratification. The Id field is
          the derivation-provenance identity of the ratified record
          surface, not a new artefact-class grant; this is recorded in
          the field notes.

Estate policy posture:
          Observation Inputs and Estate Policy Basis may be empty —
          with no estate policy there is no health record and no
          obligation to produce one (ADR-0138 D-1).
```

---

# Cohort Totals (counted from register source)

```text
Classes derived:          3
Fields:                   23
Invariants:               25
Verbatim closed enums:    2
Disclosed enum postures:  1   (S31 Aggregate Product)
Typed reference fields:   3
Typed targets:            13  —  3 cross-family onto F-D (source
                                       anchoring, open-by-amendment
                                       posture disclosed)
                                   —  1 intra-family (aggregate source
                                       observations)
                                   —  9 cross-family health observation
                                       inputs (1 F-B, 7 F-C, 2 F-D)
```

---

# Evidence Quality

```text
Every field cites its owning determination            YES
No field introduced solely through inference          YES
No field introduced solely through architectural
preference                                            YES
Unratified vocabularies minted                        NONE
                                                      (no health-status set;
                                                      no ninth/tenth-surface
                                                      vocabulary; no
                                                      composition-timestamp
                                                      convention)
Traceability to owning ADR determinations             COMPLETE
```

## End Of Observation & Health Derivation Report
