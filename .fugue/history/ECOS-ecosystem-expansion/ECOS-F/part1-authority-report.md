# ECOS-F Part 1 Consistency Review

## Deliverable 3 — Authority Report

Status: Authority-Directed Review Output (Identify Only)

This report lists conflicts between PSUs, Shared Understanding documents
and ratified ADRs, with evidence. It resolves nothing. Where a conflict
involves a ratified ADR, the ADR is treated as authoritative and the
conflicting PSU/SU statement is recorded as requiring reconciliation.

---

# Part A — PSU ↔ ADR Conflicts

## AR-01 — Registry Ownership

```text
Conflict:   PSU-001 L141-161, PSU-002 L105-137, PSU-006 L186-202 assign
            the Contract Registry and canonical definitions to the
            Lattice Core.
Against:    ADR-0115 (Ratified) — RegistryHub owns canonical definitions.
Authority:  ADR-0115 wins.
Severity:   Critical
Note:       RegistryHub is never mentioned in any PSU.
```

## AR-02 — Discovery Degradation Behaviour

```text
Conflict:   PSU-006.16/17 and PSU-007.15 prescribe graceful degradation
            on resolution/registry unavailability.
Against:    ADR-0126 (Ratified) — fail-closed discovery behaviour.
Authority:  ADR-0126 wins for discovery surfaces; the PSUs never scope
            which surfaces may degrade.
Severity:   Major
Note:       Plausibly reconcilable by scoping (discovery fail-closed,
            local persistence degrade-open); the corpus does not state it.
```

## AR-03 — Visibility Determination Locus

```text
Conflict:   PSU-005 evaluates visibility at perspective-boundary
            permission time.
Against:    ADR-0133 (Ratified) — visibility determination at access.
Authority:  ADR-0133 wins for the authoritative determination moment.
Severity:   Minor/Major (boundary-sensitive)
```

## AR-04 — Perspective Interpretations Contained in Assertions

```text
Conflict:   PSU-006.7 — "Assertions contain associated perspective
            interpretations" (containment claim, embedding-like).
Against:    ADR-0115 and ADR-0140 IR-3 — interpretations are derived
            materialised views over knowledge, not contained state;
            PSU-005 itself establishes perspectives as evaluators.
Authority:  Ratified ADR doctrine wins.
Severity:   Major
```

## AR-05 — "References Are Knowledge Artefacts" Unanchored

```text
Conflict:   PSU-007 L95-111 declares references to be knowledge
            artefacts with independent lifecycle.
Against:    No ratified ADR grants references substrate citizenship;
            ADR-0115's substrate model does not include references as a
            persisted class, and PSU-002 L517-526 states references
            provide identity only (pointer semantics).
Authority:  Unresolved — the claim is newer than and unanchored to any
            ratification.
Severity:   Major
Note:       Intersects ED-30 and the CR-02/CR-03 reconciliation space.
```

## AR-06 — Traversal Budget Ownership Wording

```text
Conflict:   None material. PSU and SU traversal language is compatible
            with ADR-0144 D-8 (traversal budgets as placement-policy
            constructs, degrade-or-suspend) — recorded here to confirm
            checked-and-clear status.
Severity:   None
```

---

# Part B — PSU ↔ SU Conflicts

## AR-11 — Containment vs Derived Views

```text
Conflict:   PSU-006.7 containment claim.
Against:    knowledge-foundations (F:2.10, F:2.13A) — perspectives
            evaluate; interpretations are derived.
Severity:   Major
Note:       Same underlying issue as AR-04; recorded in both
            dimensions because the PSU conflicts with SU independently
            of the ADRs.
```

## AR-12 — Reference Semantics Across PSUs

```text
Conflict:   PSU-002 (pointer-only references) vs PSU-007 (references as
            knowledge artefacts).
Against:    Neither position is consistently supported by the SU corpus;
            F:1/F:3 treat references relationally without resolving
            artefact status.
Severity:   Major
Note:       Recorded as CR-02 in the Consistency Report.
```

---

# Part C — SU ↔ ADR Conflicts

## AR-13 — Pathfinder Wording vs ADR-0126

```text
Conflict:   service-nomenclature N-map — Pathfinder "identifies
            candidates" and "does not create knowledge".
Against:    ADR-0126 doctrine — "Discovery constructs candidates".
Authority:  ADR-0126 wins; the N-map wording requires reconciliation.
Severity:   Minor/Major (ownership of candidate records is load-bearing)
```

## AR-14 — Governance Automation vs Policy ≠ Authority

```text
Conflict:   governance-model (F:7.10, F7-OQ5) contemplates automated
            policy acts within a shared Governance Framework
            (F:7-D1 "Tentatively Accepted").
Against:    ADR-0144 AF-07 doctrine — Policy ≠ Authority; governance
            remains superior; policies do not interpret authority.
            ADR-0141 implementation form constrains automation.
Authority:  ADR doctrine wins; F:7 automation language predates and is
            unconstrained by it.
Severity:   Major
Note:       F:7 OQ1-OQ5 were deferred to GOV; the tension should travel
            with that deferral, not be silently resolved.
```

## AR-15 — F:11 Addressing Assumptions vs Ratified Doctrine

```text
Conflict:   knowledge-exchange-model (F:11) assumes "independently
            addressable" knowledge and "Remote Resolution" without any
            identity/locator/address doctrine.
Against:    No conflict with a specific ADR, but ADR-0140 and ADR-0143
            establish addressability and membership doctrine that F:11
            predates and never aligns with.
Authority:  Gap rather than direct contradiction.
Severity:   Major (gap)
Note:       Aligns with ED-30 (Registry Identity, Addressability And
            Resolution Semantics).
```

## AR-16 — F:2 Archival Claim vs Steward Map

```text
Conflict:   knowledge-foundations (F:2) — "Lattice owns Archival".
Against:    service-nomenclature N-map — Iceberg owns Archives,
            Snapshots, Retention.
Authority:  Neither is an ADR; SU ↔ SU conflict recorded in the
            Ownership Report (OR-02).
Severity:   Major
```

---

# Summary Counts

```text
PSU ↔ ADR conflicts:      5 material (AR-01 … AR-05), 1 clear (AR-06)
PSU ↔ SU conflicts:       2 (AR-11, AR-12)
SU ↔ ADR conflicts:       4 (AR-13 … AR-16)
```

Every conflict is recorded as identification only. No determination was
amended, no doctrine rewritten and no concern closed.
