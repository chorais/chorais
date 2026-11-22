# ECOS-F:4:4 — D-1 FD + FE Cohort Realisation Report

## Status

Submitted for Authority Acceptance Review.

## 1. Commission

ECOS-F:4:4 FD + FE Cohort Realisation was commissioned under ECOS-F:4 Domain Model Realisation (OPEN), following acceptance and closure of ECOS-F:4:0, ECOS-F:4:1, ECOS-F:4:2 and ECOS-F:4:3.

Purpose: realise the FD family (CCR-STAGE-24..29, Discovery & Exchange) and the FE family (CCR-STAGE-30..32, Observation & Health) as executable artefacts, preserving the accepted discovery, observation, analytics and health derivations established during ECOS-F:3:5, register fidelity, repository truth and certification posture. This work unit is the first large multi-family cohort and the largest field and invariant surface yet executed within ECOS-F:4.

## 2. Executive Summary

All nine commissioned classes (6 FD + 3 FE) are realised as generated Go types with validator surfaces, fixtures, tests, crosswalk entries, manifest entries and class documentation pages. The register advanced from Revision 9 to Revision 10. The full gate battery passed:

| Gate | Result |
|------|--------|
| Build | PASS |
| Vet | PASS |
| Tests (all packages) | PASS |
| Regeneration verification (empty diff) | PASS |
| Determinism double-run (byte-identical) | PASS |
| Certification (full battery, 333 fixtures) | PASS |
| SD-1 restart — filesystem provider (two-phase, separate processes) | PASS |
| SD-1 restart — sqlite provider (two-phase, separate processes) | PASS |
| Provider equivalence (filesystem ↔ sqlite) | PASS — agree |

Unlike ECOS-F:4:3 (two generator corrections), this work unit required **zero corrections**: no generator source change, no engine change, no store change, no test-file change. The 126-field surface — the largest yet — was absorbed unchanged by the pipeline hardened at ECOS-F:4:0 (OBS-4:4-A). The generation ran clean on first execution.

Firsts validated by this cohort: the first self-referential class (FD-DISCOVERY-CONTEXT-RECORDS), the widest typed-target set yet (FE-HEALTH-RECORDS, nine targets spanning three families), the first recorded-not-enumerated reference bindings, and the first widespread optional (zero-or-more) cardinality posture (OBS-4:4-B/C).

## 3. Independent Surface Verification

The commission recorded FD + FE: 9 classes / 126 fields / 76 invariants. Independent verification against `contracts/families/fd-discovery-exchange.yaml` and `contracts/families/fe-observation.yaml`:

| Class | Staging ref | Owning ADR | Fields | Invariants |
|-------|-------------|------------|--------|------------|
| FD-DISCOVERY-RESULT-RECORDS | CCR-STAGE-24 | ADR-0126 (Discovery) | 8 | 7 |
| FD-DISCOVERY-CONTEXT-RECORDS | CCR-STAGE-25 | ADR-0127 (Context) | 32 | 8 |
| FD-RANKING-SELECTION-RECORDS | CCR-STAGE-26 | ADR-0128 (Ranking and Selection) | 31 | 8 |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | CCR-STAGE-27 | ADR-0129 (Distributed Discovery) | 10 | 8 |
| FD-EXCHANGE-RECORDS | CCR-STAGE-28 | ADR-0130 (Exchange) | 12 | 10 |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | CCR-STAGE-29 | ADR-0132 (Re-Evaluation) | 10 | 10 |
| FE-ANALYTICS-OBSERVATION-RECORDS | CCR-STAGE-30 | ADR-0131 (Analytics) | 9 | 8 |
| FE-AGGREGATE-OBSERVATION-RECORDS | CCR-STAGE-31 | ADR-0131 (Analytics) | 7 | 8 |
| FE-HEALTH-RECORDS | CCR-STAGE-32 | ADR-0138 (Health and Operations) | 7 | 9 |
| **FD total** | | | **103** | **51** |
| **FE total** | | | **23** | **25** |
| **Combined cohort total** | | | **126** | **76** |

The commission's figures (126 fields / 76 invariants) are confirmed **exactly**. No reconciliation note is required.

## 4. Register Amendment

- `contracts/register.yaml`: revision advanced `9 → 10`; `supported_revisions: [1..10]`; revision-10 provenance comment added, recording the realisation of CCR-STAGE-24..29 and CCR-STAGE-30..32, that no derivation content changed, and that revisions 1–9 remain supported (persisted records stay conformant; certified restart behaviour preserved).
- `contracts/families/fd-discovery-exchange.yaml`: six FD classes promoted to `field-level-implemented` / `active`. Diff verified: 12 lines changed, exactly the six status/generation pairs. Derivation content untouched. Stale family-header prose left untouched (OBS-4:4-D).
- `contracts/families/fe-observation.yaml`: three FE classes promoted to `field-level-implemented` / `active`. Diff verified: 6 lines changed, exactly the three status/generation pairs. Derivation content untouched.
- Register distribution after amendment: **35 implemented · 7 derived · 1 determined · 0 staged** across **43 classes**.
- No derivation content (fields, types, cardinalities, enums, value rules, invariants, determination text) was altered.

## 5. Cohort Realisation Content

Generated (not hand-written), in `internal/contract/gen/latticecontracts_gen.go` (1549 lines, regenerated from 1187):

- Six FD Go contract types: `DiscoveryResultRecords`, `DiscoveryContextRecords`, `RankingSelectionRecords`, `DistributedDiscoveryRecords`, `ExchangeRecords`, `REEvaluationTriggerAndOutcomeRecords`.
- Three FE Go contract types: `AnalyticsObservationRecords`, `AggregateObservationRecords`, `HealthRecords`.
- Per-class registry entries: 126 field contracts with canonical names, register types, cardinality, requiredness, enum member sets, typed-reference targets and identity fields — counts match the register exactly per class.
- Identity fields: all nine classes `Id` (register-driven identity path from OBS-4:3-A; no non-`Id` identity in this cohort).
- Engine validator behaviour exercised through the full ten-rule taxonomy.

Field-type coverage exercised by this cohort: `Identifier`, `RecordReference` (singular), `RecordReferenceSet`, `ClosedEnumValue` (16 closed enum fields across the cohort), `Sequence` with `Identifier` elements and `ClosedEnumValue` elements, `StructuredRecord` (the dominant surface — discovery and analytics payloads are structured-record heavy), `TemporalInstant`, `Metadata`, `ConfidenceValue` (carried from prior cohorts where registered).

Cardinality posture: FD 77 zero-or-more / 26 exactly-one; FE 5 zero-or-more / 18 exactly-one — **82 of 126 fields are zero-or-more**, the first widespread optional surface in the realised population. All cohort fields `required: true` (presence required; value may be empty per register authority). No `min_count` surface exists anywhere in the cohort.

Closed enum members are transcribed verbatim from the register (D-2 §5 lists the full sets).

## 6. Typed-Reference Realisation

The cohort carries **34 reference fields** (FD 31: 16 singular + 15 set-form; FE 3 set-form) — the largest reference network yet executed. Of these, **28 declare typed targets** (11 singular + 17 set-form) and **6 are recorded-not-enumerated by register authority**:

| Field | Class | Typed targets | Form |
|-------|-------|---------------|------|
| Result References | FD-DISCOVERY-RESULT-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION | set |
| Ranking Strategy | FD-DISCOVERY-RESULT-RECORDS | FD-RANKING-SELECTION-RECORDS | singular |
| Request Linkage | FD-DISCOVERY-RESULT-RECORDS | *recorded-not-enumerated* | singular |
| Root Request | FD-DISCOVERY-CONTEXT-RECORDS | *recorded-not-enumerated* | singular |
| Parent State | FD-DISCOVERY-CONTEXT-RECORDS | FD-DISCOVERY-CONTEXT-RECORDS (self) | singular |
| Discovery Request Reference | FD-DISCOVERY-CONTEXT-RECORDS | *recorded-not-enumerated* | singular |
| Activated Assertions / Relationships / Engrams / Collections | FD-DISCOVERY-CONTEXT-RECORDS | FA-ASSERTION / FA-RELATIONSHIP / FA-ENGRAM / FA-COLLECTION | singular ×4 |
| Candidate Set Reference | FD-DISCOVERY-CONTEXT-RECORDS | self | singular |
| Ranking Strategy Reference | FD-DISCOVERY-CONTEXT-RECORDS | self | singular |
| Ordered State Lineage / Branches / Snapshots / Materialisations | FD-DISCOVERY-CONTEXT-RECORDS | self ×3; *recorded-not-enumerated* (Materialisations) | set ×4 |
| Root State / Source State / Activation Window / Chain Reference / Start State / End State | FD-DISCOVERY-CONTEXT-RECORDS | self ×6 | singular ×6 |
| Stage Pipeline | FD-RANKING-SELECTION-RECORDS | self | set |
| Request Linkage | FD-RANKING-SELECTION-RECORDS | *recorded-not-enumerated* | singular |
| Strategy References | FD-RANKING-SELECTION-RECORDS | self | set |
| Result References | FD-RANKING-SELECTION-RECORDS | FD-DISCOVERY-RESULT-RECORDS | set |
| Candidate Set | FD-DISTRIBUTED-DISCOVERY-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION | set |
| Context Linkage | FD-DISTRIBUTED-DISCOVERY-RECORDS | FD-DISCOVERY-CONTEXT-RECORDS | singular |
| Request Linkage | FD-EXCHANGE-RECORDS | *recorded-not-enumerated* | singular |
| Candidate References | FD-EXCHANGE-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION | set |
| Reassessed Units | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | FA-ASSERTION | set |
| Source Anchors | FE-ANALYTICS-OBSERVATION-RECORDS | FD-DISCOVERY-RESULT-RECORDS, FD-DISCOVERY-CONTEXT-RECORDS, FD-RANKING-SELECTION-RECORDS | set |
| Source Observations | FE-AGGREGATE-OBSERVATION-RECORDS | FE-ANALYTICS-OBSERVATION-RECORDS | set |
| Observation Inputs | FE-HEALTH-RECORDS | FB-GOVERNANCE-RECORDS + 6 FC + FD-DISCOVERY-RESULT-RECORDS + FD-EXCHANGE-RECORDS (9 targets) | set |

Firsts for the generator, all handled through the 4:0-hardened pathways with **zero generator change**:

1. **First self-referential class** — FD-DISCOVERY-CONTEXT-RECORDS references itself through 9 singular and 3 set-form fields (the discovery session/chain/tree state graph).
2. **Widest typed-target set** — FE-HEALTH `Observation Inputs` resolves nine targets across three families (FB-GOVERNANCE + six FC + two FD), the first FE→FB/FC cross-family anchoring.
3. **First recorded-not-enumerated reference bindings** — six FD fields whose target class does not exist in the register (the discovery request surface). The register derivation states explicitly: *"The discovery request surface has no separate register class; its target-class binding is recorded-not-enumerated and serialisation remains a successor concern."* The generator emits these as untyped `RecordReference` fields exactly as registered — the first production exercise of the ECOS-F:4:0 recorded-not-enumerated posture (A-4 / AC-13).

All 28 declared typed targets resolve to existing register classes; no declared target is unresolved (AC-15). The six recorded-not-enumerated fields declare no target by register authority and are therefore not unresolved targets.

## 7. Fixture Population

98 FD/FE fixtures (9 accepted / 89 rejected) in `tests/fixtures/generated/`; corpus total 333 fixtures + index (333 entries, complete, no orphans).

| Class | Fixtures | Negative kinds |
|-------|----------|----------------|
| FD-DISCOVERY-RESULT-RECORDS | 11 (1 pos + 10 neg) | unknown-field, missing-required, cardinality, enum-violation, malformed-value, yaml-profile-alias, version-violation, ref-untyped, ref-wrong-type, ref-embedding |
| FD-DISCOVERY-CONTEXT-RECORDS | 11 (1 pos + 10 neg) | as above |
| FD-RANKING-SELECTION-RECORDS | 11 (1 pos + 10 neg) | as above |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | 10 (1 pos + 9 neg) | base 7 + ref-untyped/wrong-type/embedding (no enum-violation — no scalar closed enum field) |
| FD-EXCHANGE-RECORDS | 11 (1 pos + 10 neg) | base 10 |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | 11 (1 pos + 10 neg) | base 10 |
| FE-ANALYTICS-OBSERVATION-RECORDS | 11 (1 pos + 10 neg) | base 10 |
| FE-AGGREGATE-OBSERVATION-RECORDS | 11 (1 pos + 10 neg) | base 10 |
| FE-HEALTH-RECORDS | 11 (1 pos + 10 neg) | base 10 |

Reference-negative discipline adapted exactly to the register's optional posture (OBS-4:4-B): all cohort singular references are register-optional (zero-or-more), so **no ref-null negatives arise** — the null-reference violation cannot occur against a register-faithful fixture. Set-form references produce the full `ref-untyped` / `ref-wrong-type` / `ref-embedding` triple. All new fixtures carry `revision: 10`.

## 8. Scope-Relevant Corrections

**None.** No generator source file was modified in this work unit (`internal/registergen/` byte-identical to the pre-execution baseline; baseline diff shows the only `internal/` change is the generated output file). No engine, store, harness, restart or test-source change. The 126-field surface, the self-referential class, the nine-target cross-family reference set, the recorded-not-enumerated bindings and the widespread optional posture were all absorbed by the ECOS-F:4:0-hardened pipeline unchanged (OBS-4:4-A).

## 9. Acceptance Boundary Status

All strong acceptance criteria AC-1..AC-43 are reported satisfied; the evidence matrix E-1..E-20 is complete. Full dispositions are recorded in D-8 Execution Record. The completion statement is reported demonstrably true (D-8 §5).

## 10. Posture

- ECOS-F:4 remains OPEN. ECOS-F:4:4 is submitted, not self-accepted.
- ECOS-F:4:5 and ECOS-F:4:6 remain uncommissioned. Serial commissioning remains in force.
- All thirteen standing pauses remain unlifted.
- CP-1 and M-2 remain tranche-level targets; this work unit contributes toward both. Realised population: 35 implemented + 7 derived = 42 executable-track classes; FF-A determined and verified absent (43/43 dispositioned-or-better on the M-2 track).
