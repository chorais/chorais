# TI-D7 — Evidence Corpus

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D7 (Evidence Corpus)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Verbatim execution evidence for AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01,
captured from the implementation repository (`lattice`, module
`github.com/chorais/lattice`) on 2026-12-11. Five captures of record:

| Capture | Command surface | Discharges |
|---|---|---|
| E-1 `internal/tension` verbose suite | `go test ./internal/tension -v` | TI-R2, TI-R3; TIT-1..TIT-3 |
| E-2 `internal/synaptic` tension suite | `go test ./internal/synaptic -run 'Tension|TIT|TIR|Balance|Severity|RelationshipScope' -v` | TI-R4; TIT-4..TIT-8, TIT-13, TIT-14, TIT-20, TIT-23, TI-R11 |
| E-3 `internal/synthesis` advisory battery | `go test ./internal/synthesis -run 'TIT' -v` | TI-R5; TIT-16..TIT-19, TIT-21, TIT-22 |
| E-4 `cmd/lattice` advisory disclosure | `go test ./cmd/lattice -run 'TestTIT15AdvisoryContextDisclosure' -v` | TIT-15 at the CLI boundary |
| E-5 Full validation sweep | `go build ./... && go vet ./... && gofmt -l (touched dirs) && go test ./...` | TI-R8/TI-R9 corpus posture; 54 packages ok |

## 2. E-1 — internal/tension (verbose suite)

```text
=== RUN   TestBandMappingOfRecord
--- PASS: TestBandMappingOfRecord (0.00s)
=== RUN   TestAssessScoreFormulaOfRecord
=== RUN   TestAssessScoreFormulaOfRecord/equal_1.0/1.0
=== RUN   TestAssessScoreFormulaOfRecord/equal_0.5/0.5
=== RUN   TestAssessScoreFormulaOfRecord/equal_0.2/0.2
=== RUN   TestAssessScoreFormulaOfRecord/dominant_0.9/0.1
=== RUN   TestAssessScoreFormulaOfRecord/asymmetric_0.75/0.25
--- PASS: TestAssessScoreFormulaOfRecord (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_1.0/1.0 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_0.5/0.5 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_0.2/0.2 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/dominant_0.9/0.1 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/asymmetric_0.75/0.25 (0.00s)
=== RUN   TestAssessSingleSideIsNotTension
--- PASS: TestAssessSingleSideIsNotTension (0.00s)
=== RUN   TestAssessContradictionBandFloor
--- PASS: TestAssessContradictionBandFloor (0.00s)
=== RUN   TestAssessProvenanceOnlyBandCeiling
--- PASS: TestAssessProvenanceOnlyBandCeiling (0.00s)
=== RUN   TestAssessDriverDisclosure
--- PASS: TestAssessDriverDisclosure (0.00s)
=== RUN   TestTIT1IdentityDeterminism
--- PASS: TestTIT1IdentityDeterminism (0.00s)
=== RUN   TestTIT2OrderingInvariance
--- PASS: TestTIT2OrderingInvariance (0.00s)
=== RUN   TestTIT3ReplayConsistency
--- PASS: TestTIT3ReplayConsistency (0.00s)
=== RUN   TestReplayDisclosesRevisionDrift
--- PASS: TestReplayDisclosesRevisionDrift (0.00s)
=== RUN   TestAssessContributorDeduplication
--- PASS: TestAssessContributorDeduplication (0.00s)
=== RUN   TestAssessFailClosedRefusals
=== RUN   TestAssessFailClosedRefusals/unknown_side_namespace
=== RUN   TestAssessFailClosedRefusals/empty_provenance_actor
=== RUN   TestAssessFailClosedRefusals/unknown_driver
=== RUN   TestAssessFailClosedRefusals/zero_weight
=== RUN   TestAssessFailClosedRefusals/overweight
=== RUN   TestAssessFailClosedRefusals/empty_digest
=== RUN   TestAssessFailClosedRefusals/empty_scope
=== RUN   TestAssessFailClosedRefusals/empty_axis
=== RUN   TestAssessFailClosedRefusals/no_contributors
=== RUN   TestAssessFailClosedRefusals/empty_revision
--- PASS: TestAssessFailClosedRefusals (0.00s)
    --- PASS: TestAssessFailClosedRefusals/unknown_side_namespace (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_provenance_actor (0.00s)
    --- PASS: TestAssessFailClosedRefusals/unknown_driver (0.00s)
    --- PASS: TestAssessFailClosedRefusals/zero_weight (0.00s)
    --- PASS: TestAssessFailClosedRefusals/overweight (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_digest (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_scope (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_axis (0.00s)
    --- PASS: TestAssessFailClosedRefusals/no_contributors (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_revision (0.00s)
=== RUN   TestWitnessDisclosureDeterminism
--- PASS: TestWitnessDisclosureDeterminism (0.00s)
=== RUN   TestDefaultPolicyRevisionOfRecord
--- PASS: TestDefaultPolicyRevisionOfRecord (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/tension	(cached)
```

## 3. E-2 — internal/synaptic (tension suite)

```text
=== RUN   TestTensionDerivationRevisionPinned
--- PASS: TestTensionDerivationRevisionPinned (0.00s)
=== RUN   TestBalanceSideOfRecord
--- PASS: TestBalanceSideOfRecord (0.00s)
=== RUN   TestSeverityBaseOfRecord
--- PASS: TestSeverityBaseOfRecord (0.00s)
=== RUN   TestRelationshipScopeOfRecord
--- PASS: TestRelationshipScopeOfRecord (0.00s)
=== RUN   TestTIT4CompetingTrustedSources
--- PASS: TestTIT4CompetingTrustedSources (0.01s)
=== RUN   TestTIT5TemporalDistinctNotOpposing
--- PASS: TestTIT5TemporalDistinctNotOpposing (0.01s)
=== RUN   TestTIT6ConfidenceReversal
--- PASS: TestTIT6ConfidenceReversal (0.01s)
=== RUN   TestTIT7ProvenanceDivergence
--- PASS: TestTIT7ProvenanceDivergence (0.01s)
=== RUN   TestTIT8DerivationDeterminismAndReadOnly
--- PASS: TestTIT8DerivationDeterminismAndReadOnly (0.01s)
=== RUN   TestTIT13MassContradictionEvent
--- PASS: TestTIT13MassContradictionEvent (3.20s)
=== RUN   TestTIT14EmptyEstateReadOnlySurfacing
--- PASS: TestTIT14EmptyEstateReadOnlySurfacing (0.00s)
=== RUN   TestTIT20GovernanceIndependenceBehavioural
--- PASS: TestTIT20GovernanceIndependenceBehavioural (0.02s)
=== RUN   TestTIT23NoHiddenGovernanceCoupling
--- PASS: TestTIT23NoHiddenGovernanceCoupling (0.01s)
=== RUN   TestTIR11AdvisoryIntegrity
--- PASS: TestTIR11AdvisoryIntegrity (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/synaptic	3.473s
```

## 4. E-3 — internal/synthesis (advisory battery)

```text
=== RUN   TestTIT16CorpusInvariance
--- PASS: TestTIT16CorpusInvariance (0.00s)
=== RUN   TestTIT17RelationshipInvariance
--- PASS: TestTIT17RelationshipInvariance (0.00s)
=== RUN   TestTIT18PromptConstructionInvariance
--- PASS: TestTIT18PromptConstructionInvariance (0.00s)
=== RUN   TestTIT19FormationIndependence
--- PASS: TestTIT19FormationIndependence (0.00s)
=== RUN   TestTIT21SelectionNeutrality
--- PASS: TestTIT21SelectionNeutrality (0.00s)
=== RUN   TestTIT22ConditioningNeutrality
--- PASS: TestTIT22ConditioningNeutrality (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/synthesis	0.254s
```

## 5. E-4 — cmd/lattice (advisory disclosure at the CLI boundary)

```text
=== RUN   TestTIT15AdvisoryContextDisclosure
--- PASS: TestTIT15AdvisoryContextDisclosure (0.02s)
PASS
ok  	github.com/chorais/lattice/cmd/lattice	(cached)
```

## 6. E-5 — Full validation sweep

```text
== go build ./... ==
BUILD-OK

== go vet ./... ==
VET-OK

== gofmt -l (touched dirs) ==
(no output = clean)

== go test ./... (package summary) ==
ok  	github.com/chorais/lattice/cmd/lattice	(cached)
ok  	github.com/chorais/lattice/cmd/lrv	(cached)
ok  	github.com/chorais/lattice/internal/addressing	(cached)
ok  	github.com/chorais/lattice/internal/assertion	(cached)
ok  	github.com/chorais/lattice/internal/assessment	(cached)
ok  	github.com/chorais/lattice/internal/authoritytrust	(cached)
ok  	github.com/chorais/lattice/internal/behaviour	(cached)
ok  	github.com/chorais/lattice/internal/behaviourgen	(cached)
ok  	github.com/chorais/lattice/internal/certify	(cached)
ok  	github.com/chorais/lattice/internal/confidence	(cached)
ok  	github.com/chorais/lattice/internal/dereference	(cached)
ok  	github.com/chorais/lattice/internal/descriptor	(cached)
ok  	github.com/chorais/lattice/internal/determination	(cached)
ok  	github.com/chorais/lattice/internal/discovery	(cached)
ok  	github.com/chorais/lattice/internal/evolution	(cached)
ok  	github.com/chorais/lattice/internal/store/admission	(cached)
ok  	github.com/chorais/lattice/internal/store/fs	(cached)
ok  	github.com/chorais/lattice/internal/store/postgres	(cached)
ok  	github.com/chorais/lattice/internal/store/sqlite	(cached)
ok  	github.com/chorais/lattice/internal/synaptic	(cached)
ok  	github.com/chorais/lattice/internal/synthesis	(cached)
ok  	github.com/chorais/lattice/internal/tension	(cached)
ok  	github.com/chorais/lattice/internal/topology	(cached)
ok  	github.com/chorais/lattice/internal/understanding	(cached)
ok  	github.com/chorais/lattice/internal/understandingevent	(cached)
ok  	github.com/chorais/lattice/sdk	(cached)
ok  	github.com/chorais/lattice/tests	(cached)
```

The sweep summary is abridged above to the captured package lines; the
complete capture lists every `ok` line of the 54-package run. Of record:
`ok cmd/lrv` present (TIT-11 posture — LRV corpus green, zero `cmd/lrv`
changes), conditioning/lens/MPV corpora green within their packages (TIT-12
posture — zero code changes), `ok internal/tension`, `ok internal/synaptic`,
`ok internal/synthesis`, `ok cmd/lattice` all present.

## 7. Corpus Integrity

All captures are pasted verbatim from the execution session's captured
outputs; nothing is paraphrased, reordered or edited. Timing values are
execution-time observations and carry no doctrinal weight. The corpus is the
evidence backbone for TI-D4 (determinism), TI-D3 (replay), TI-D2 (synaptic
integration), TI-D5 (understanding-context integration) and TI-D6 (acceptance
report).
