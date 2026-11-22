# ECOS-F:3:5
# D-6 — Dependency Impact Assessment

## Status

Execution Deliverable — Dependency Impact Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

---

# Baseline Position

The accepted ECOS-F:3:1 dependency map and derivation sequence remain the
governance baseline. This assessment records the impact of the ECOS-F:3:5
derivation activity on that baseline; the baseline itself is NOT amended.

```text
Baseline dependency edges before this work unit:   12 (accepted 3:1)
Newly crystallised edges recorded by 3:3:            6
Newly crystallised edges recorded by 3:4:            6
Newly crystallised edges recorded by 3:5:           28 typed reference
                                                    fields carrying
                                                    47 typed targets
                                                    (16 cross-family, 6
                                                    intra-cohort, 1
                                                    intra-family, 15
                                                    intra-class
                                                    self-references)

    All crystallised edges are additive evidence of already-ratified
    doctrine relationships — no new dependency obligation was created,
    and no baseline edge was invalidated or superseded.

Dependency cycles detected:                          NONE
                                                     (regeneration and
                                                     certification pass
                                                     over the full
                                                     register; no cycle
                                                     exists in the typed
                                                     reference graph)
```

---

# Impact On The Accepted Dependency Model

## 1. The F-D cohort consumes the F-A vocabulary

Every discovery surface references FA knowledge classes by typed
reference and never by copy — crystallising the ratified read-only
reference discipline (ADR-0126 D-3) into the register graph:

```text
FD surfaces → FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION
    17 cross-family targets across four FD classes
```

Impact: future collection/relationship persistence work can rely on the
fact that discovery produces references, never mutations. No discovery
class holds epistemic authority over FA artefacts.

## 2. The F-E cohort anchors onto the F-D surface

```text
FE-ANALYTICS-OBSERVATION-RECORDS  Source Anchors
    → FD-DISCOVERY-RESULT-RECORDS
    → FD-DISCOVERY-CONTEXT-RECORDS
    → FD-RANKING-SELECTION-RECORDS
```

Impact: the observation layer is now anchored to concrete register
classes rather than conceptual surfaces. The D-2 source list is open by
amendment (ACA-09) — the open posture is disclosed at the field, so
future ADR amendment can extend the anchor set without register-side
interpretation.

## 3. The F-E health surface spans F-B, F-C and F-D

```text
FE-HEALTH-RECORDS  Observation Inputs
    → FB-GOVERNANCE-RECORDS
    → FC-LIFECYCLE-STATE-RECORDS, FC-RECOVERY-OUTCOME-RECORDS,
      FC-REHYDRATION-RECORDS, FC-VERIFICATION-GATE-RECORDS,
      FC-DRIFT-OBSERVATION-RECORDS, FC-RETENTION-ENFORCEMENT-RECORDS
    → FD-DISCOVERY-RESULT-RECORDS, FD-EXCHANGE-RECORDS
```

Impact: the ADR-0138 D-10 CAN-observe categories are now mapped onto
concrete register tokens (crystallised, disclosed). Health semantics are
therefore implementable only against this mapped surface; category
amendment routes through owning-record change.

## 4. Intra-cohort sequencing is now closed

```text
FD-DISCOVERY-RESULT → FD-RANKING-SELECTION (strategy by reference)
FD-DISCOVERY-CONTEXT → FD-DISCOVERY-RESULT (candidate sets)
FD-DISCOVERY-CONTEXT → FD-RANKING-SELECTION (strategy reference)
FD-RANKING-SELECTION → FD-DISCOVERY-RESULT (result references)
FD-DISTRIBUTED-DISCOVERY → FD-DISCOVERY-CONTEXT (context linkage)
FE-AGGREGATE → FE-ANALYTICS (source observations)
```

Impact: the discovery pipeline's internal reference flow is explicit —
request → result → context → ranking → exchange/re-evaluation. Future
implementation work inherits this ordering as ratified structure.

## 5. Remaining staged surface has no dependency on this cohort

The seven remaining staged classes (FF family: evolution, maturity,
dissonance) do not appear as typed targets of any F-D or F-E field, and
no F-D/F-E class appears in any FF staged obligation. The residual
derivation sequence is therefore self-contained within F-F plus
tranche-level verification activities, consistent with the accepted
sequencing baseline.

```text
Remaining staged:  7   (all F-F)
Critical path:     all four audit-identified critical-path classes
                   remain discharged (S1, S6, S15, S41)
```

---

# Impact On Future Capability Work

```text
Collection persistence      can proceed against FA-COLLECTION with
                            discovery/observation semantics now
                            field-level defined (reference-only,
                            never-a-collection disciplines explicit)
Relationship persistence    can proceed against FA-RELATIONSHIP with the
                            discovery reference discipline explicit
Query/indexing/pagination   remain excluded capability (OP register);
                            no derivation in this cohort implies them
Analytics/health runtime    remain excluded capability; the derived
                            records define the record model only
```

No out-of-scope capability is implied by any crystallised edge.

---

## End Of Dependency Impact Assessment
