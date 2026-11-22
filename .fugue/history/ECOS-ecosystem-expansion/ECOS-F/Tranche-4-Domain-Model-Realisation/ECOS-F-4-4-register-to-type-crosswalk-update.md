# ECOS-F:4:4 — D-3 Register-to-Type Crosswalk Update

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Update to the ECOS-F:3:7 / ECOS-F:4:1 / ECOS-F:4:2 / ECOS-F:4:3 Register-to-Type Crosswalk for the register population affected by ECOS-F:4:4. Register Revision 10 is the authoritative revision; the six FD cohort classes and three FE classes move from *Architectural / Derived Only* to *Realised*. This crosswalk covers the full 43-class population at Revision 10.

## 2. Realised Population (Register Revision 10)

| Register item | Architectural state | Code representation | File(s) | Status |
|---------------|--------------------|--------------------|---------|--------|
| FD-DISCOVERY-RESULT-RECORDS (CCR-STAGE-24) | Accepted | Struct `DiscoveryResultRecords` + 8 field contracts + materialisation-classes enum + 2 typed refs (Result References set → 4 FA classes; Ranking Strategy → FD-RANKING) + recorded-not-enumerated Request Linkage + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fd-discovery-result-records-*.yaml` | Realised |
| FD-DISCOVERY-CONTEXT-RECORDS (CCR-STAGE-25) | Accepted | Struct `DiscoveryContextRecords` + 32 field contracts + 4 closed enums (context structures, decay, visibility, reconstructability) + 12 self-referential fields (9 singular, 3 set-form) + 4 FA singular refs + recorded-not-enumerated Root Request / Discovery Request Reference / Materialisations + validator + fixtures | same; `fd-discovery-context-records-*.yaml` | Realised |
| FD-RANKING-SELECTION-RECORDS (CCR-STAGE-26) | Accepted | Struct `RankingSelectionRecords` + 31 field contracts + 3 closed enums (structures, composition modes, subscription lifecycle) + self set-refs (Stage Pipeline, Strategy References) + Result References set → FD-RESULT + recorded-not-enumerated Request Linkage + validator + fixtures | same; `fd-ranking-selection-records-*.yaml` | Realised |
| FD-DISTRIBUTED-DISCOVERY-RECORDS (CCR-STAGE-27) | Accepted | Struct `DistributedDiscoveryRecords` + 10 field contracts + Candidate Set set-ref → 4 FA classes + Context Linkage → FD-CONTEXT + validator + fixtures | same; `fd-distributed-discovery-records-*.yaml` | Realised |
| FD-EXCHANGE-RECORDS (CCR-STAGE-28) | Accepted | Struct `ExchangeRecords` + 12 field contracts + exchange-family enum (six closed record classes) + Candidate References set-ref → 4 FA classes + recorded-not-enumerated Request Linkage + validator + fixtures | same; `fd-exchange-records-*.yaml` | Realised |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS (CCR-STAGE-29) | Accepted | Struct `REEvaluationTriggerAndOutcomeRecords` + 10 field contracts + 4 closed enums (family distinction, positive trigger set, pass set, outcome taxonomy) + Sequence-of-ClosedEnumValue surfaces + Reassessed Units set-ref → FA-ASSERTION + validator + fixtures | same; `fd-re-evaluation-trigger-and-outcome-records-*.yaml` | Realised |
| FE-ANALYTICS-OBSERVATION-RECORDS (CCR-STAGE-30) | Accepted | Struct `AnalyticsObservationRecords` + 9 field contracts + materialisation-outcome enum (consumed from ADR-0126) + Source Anchors set-ref → 3 FD classes + validator + fixtures | same; `fe-analytics-observation-records-*.yaml` | Realised |
| FE-AGGREGATE-OBSERVATION-RECORDS (CCR-STAGE-31) | Accepted | Struct `AggregateObservationRecords` + 7 field contracts + aggregate-product enum (three ratified products) + Source Observations set-ref → FE-ANALYTICS + validator + fixtures | same; `fe-aggregate-observation-records-*.yaml` | Realised |
| FE-HEALTH-RECORDS (CCR-STAGE-32) | Accepted | Struct `HealthRecords` + 7 field contracts + record-classification enum (two-state closed set) + Observation Inputs set-ref → 9 targets across FB/FC/FD + validator + fixtures | same; `fe-health-records-*.yaml` | Realised |

Together with the FA population realised in ECOS-F:4:1 (FA-ASSERTION + CCR-STAGE-1..7), the FC population realised in ECOS-F:4:2 (CCR-STAGE-15..23), and the FB + FABRIC population realised in ECOS-F:4:3 (CCR-STAGE-8..14, 41..42), the realised register population is now **35 classes**.

Generated crosswalk corroboration: `docs/contracts/generated/crosswalk.md` records all 35 realised classes with `generation: active` and staging refs; `docs/contracts/generated/manifest.md` records 35 classes field-level implemented. Certification INDEX gate: 333 entries, complete, no orphans.

## 3. Unrealised Population (Unchanged from ECOS-F:4:3)

The remaining 8 register classes retain their recorded realisation state. None was modified by this work unit:

| Register items | Realisation state |
|----------------|-------------------|
| F-F evolution/maturity/dissonance classes (CCR-STAGE-33..39, 7 classes) | Architectural only — generation deferred (ECOS-F:4:5 scope) |
| FABRIC-FF-A (CCR-STAGE-40) | Determined-no-derivation — generation guard active; verified absent from all generation surfaces |

Distribution at Register Revision 10: **35 implemented · 7 derived · 1 determined · 0 staged · 43 total**.

## 4. Crosswalk-Adjacent Evidence

- Crosswalk and manifest are generator outputs; both regenerated and certification-verified (`INDEX: 333 entries — PASS — no orphans`; `REGENERATION: PASS — diff empty`).
- Crosswalk reduced 85 → 76 lines: the nine promoted classes left the deferred listing; 35 active rows remain (35 active + 7 FF deferred + FF-A determined).
- No crosswalk entry hand-edited; FD/FE rows carry qualified register identifiers and their owning ADRs (ADR-0126/0127/0128/0129/0130/0132 FD; ADR-0131/0138 FE).
- Register-linkage check confirms all 43 declared classes against Register Revision 10.

## 5. Boundary Statement

Realisation claims cover generated contract types, field/invariant mappings, fixtures and validation surfaces only. Runtime discovery behaviour (query execution, candidate evaluation, ranking execution), runtime exchange behaviour (boundary operation, node participation), runtime analytics/observation behaviour (observation execution, aggregation execution) and runtime health behaviour remain excluded by charter scope and standing pauses (TA-01 D-7 discovery/understanding exclusions) — the realised records *observe and record*; they do not execute discovery, ranking, exchange, analytics or health operations. This distinction is preserved in the generated artefacts themselves and in the recorded-not-enumerated request-binding posture (serialisation of the discovery-request sibling surface remains a successor concern by register authority).
