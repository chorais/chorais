# ECOS-F:3
# Successor Inputs
# Register Completion & Knowledge Model Derivation

## Status

Closure Output (Phase 9) — successor-planning evidence. Opens nothing,
commissions nothing, grants no authority. Every item carries source,
explanation, destination and rationale so successor work does not need
to rediscover known information.

---

## S-1 Implementation Realisation of the 41 Derived Register Classes

```text
Source:       ECOS-F:3:7 Register-to-Type Crosswalk (D-1) and
              Realisation Determinations (D-9); residual-risk item R-1.
Explanation:  41 of 43 Register Revision 6 classes hold complete,
              ratified field-level contracts as register data
              (contracts/families/*.yaml) but possess no Go types,
              validators, persistence mappings or tests. Each carries
              recorded generation: deferred rationale rooted in the
              ECOS-F:3 non-implementation charter boundary and
              standing exclusions (TA-01 D-7; ADR-0137; IA-01
              concurrency deferral). The Authority's IC-1 disposition
              classifies these as implementation opportunities deferred
              beyond approved ECOS-F:3 scope — NOT IC-1 conditions.
Destination:  ECOS-F:4+ implementation tranches (post-closure strategic
              assessment routing; Authority disposition: "eligible to
              proceed under ECOS-F:4 charter authority").
Rationale:    The knowledge platform cannot deliver collections,
              relationships, discovery or understanding capability
              until the derived contracts are realised as executable
              artefacts; the register now defines exactly what must be
              built, per class, with cited authority.
```

## S-2 Generation Pipeline Breadth (classRegistry single-entry)

```text
Source:       ECOS-F:3:7 D-9 Determination 5; residual-risk item R-2.
Explanation:  internal/registergen generates types/validator for the
              one implemented class only; classRegistry contains
              exactly one entry (FA-ASSERTION). The per-class
              generation path is proven for one class; multi-class
              generation, multi-class validator composition and
              per-class fixture expansion are unexercised.
Destination:  ECOS-F:4+ — the first multi-class generation cohort.
Rationale:    Register-as-data models already load all 43 classes;
              extending generation breadth is the natural first
              implementation step and exercises the register's
              dependency order.
```

## S-3 Runtime Semantic-Invariant Evaluation

```text
Source:       ECOS-F:3:7 D-3/D-4; residual-risk item R-3.
Explanation:  The INV-* invariant sets of all 43 classes are recorded
              in register YAML but no runtime evaluates semantic
              meaning; layer-1 enforces only the structural subset
              (required, cardinality, enum, ref-typing, value shape).
              Recorded design posture (ADR-0140 D-5) — layer-1 never
              evaluates meaning.
Destination:  Successor tranche owning validation-depth work.
Rationale:    Deep validation changes runtime behaviour and belongs to
              implementation tranches with their own authority.
```

## S-4 Extended Repository and Lifecycle Surfaces

```text
Source:       ECOS-F:3:7 D-4; residual-risk item R-4.
Explanation:  The Store seam is Persist/Retrieve/Exists only. Update,
              delete, query, indexing, pagination, transactions and
              concurrency do not exist; all Capabilities() declare
              false with recorded rationale. Snapshot, recovery,
              rehydration, retention-enforcement runtime paused per
              ADR-0137; sharding paused per TA-01 D-7.
Destination:  Implementation on the recorded pause lifts; deferral
              authorities retain ownership of the pause conditions.
Rationale:    These surfaces were deliberately excluded from ECOS-F
              scope and their ADR-era pauses remain unlifted.
```

## S-5 Identity Issuance

```text
Source:       ECOS-F:3:7 D-2/D-4; residual-risk item R-5.
Explanation:  Identity is validation-only (IsULID admission gate);
              issuance is an explicit recorded non-goal (IA-01 §15).
Destination:  Successor tranche owning issuance authority.
Rationale:    Issuance is an authority-bearing capability requiring
              its own design decision.
```

## S-6 The Lattice Binary

```text
Source:       ECOS-F:3:7 D-8 (SI-1); residual-risk item R-6.
Explanation:  cmd/lattice is a documented 6-line placeholder (module
              toolchain proof). Four real CLIs exist (certify,
              conformance, registergen, restartcheck) but the platform
              binary itself does not.
Destination:  First runtime-capability implementation tranche.
Rationale:    A binary requires realised capabilities to expose.
```

## S-7 Conformance Corpus Breadth

```text
Source:       ECOS-F:3:7 D-5; residual-risk item R-7.
Explanation:  The certified conformance corpus is 11 fixtures
              exercising FA-ASSERTION only. Provider certification is
              single-class.
Destination:  ECOS-F:4+ corpus expansion with per-class fixtures
              (paired with S-1/S-2).
Rationale:    Provider certification must scale with the realised
              class population.
```

## S-8 Routed Observations (IC-2 review family)

```text
Source:       ECOS-F:3:4 (OBS-2 — FF-/FABRIC prefix collision;
              routed to IC-2 review, never register-resolved),
              ECOS-F:3:6 (OBS-FF-1 — IA-07/IA-09 designation tension;
              OBS-FF-2 — singular-grant vs plural rendering; both →
              IC-2 review), ECOS-F:3:3 (OBS-4), ECOS-F:3:5
              (OBS-FE-1..3 — destinations recorded in 3:5 evidence),
              ECOS-F:3:6 (OBS-FF-3 — disclosed; OBS-FF-4 — disclosed
              register posture), ECOS-F:3:7 (OBS-37-1 — cmd surface
              recorded for implementation inventory; OBS-37-2 — test
              count correction, recorded; OBS-37-3 — internal/record/
              empty directory, recorded).
Explanation:  All observations possess explicit recorded destinations;
              nothing silently lapses. The IC-2-routed family requires
              a governance-side review that derivation work correctly
              did not perform register-side.
Destination:  IC-2 review (governance); OBS-37-1 → ECOS-F:4+
              implementation inventory.
Rationale:    Observations were routed, never resolved by derivation
              fiat, per tranche discipline.
```

## S-9 Methodology and Governance Facts Worth Carrying

```text
Source:       Closure record — Lessons Preserved (L-1..L-5).
Explanation:  Repository-truth discipline (L-1), the
              architecture/software governance separation (L-2), and
              recorded-deferral practice (L-3) are reusable methodology
              for every successor tranche. Serial commissioning
              discipline (L-5) remains in force programme-wide.
Destination:  Programme continuity (tranche-map, prior-tranche,
              programme records).
Rationale:    Future tranches inherit these as established practice,
              not new discovery.
```

## Not Carried Forward

```text
IC-1                              DISCHARGED by authority act
                                  (2026-11-19) — its residual
                                  implementation concerns live in
                                  S-1..S-7, governed through risk and
                                  future-tranche mechanisms, and shall
                                  NOT be reintroduced through IC-1.
FABRIC-FF-A                       Determined No-Derivation-Owed
                                  (ADR-0142 D-8) — nothing owed.
Register staged surface           0 staged classes remain — the
                                  derivation programme is complete.
```

## End Of Successor Inputs
