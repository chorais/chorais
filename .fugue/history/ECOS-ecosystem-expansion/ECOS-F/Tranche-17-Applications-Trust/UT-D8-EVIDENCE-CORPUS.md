# UT-D8 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What runtime evidence stands behind every determination of this commission?

## 2. Evidence sources of record

| Source | Location |
|---|---|
| Derivation provider | `lattice/internal/synthesis/tension.go` (449 lines) — `DeriveUnderstandingTensionSignals`, `DivergenceDigest`, `formationScopeOf`, `oppositionTargets`, `loadUnderstandingEstate`, `AssessUnderstandingTension`, `sortContributorSet` |
| Axis extension | `lattice/internal/tension/contracts.go` (`AxisUnderstanding`, `DriverUnderstandingDivergence`, `driverOfRecord`), `lattice/internal/tension/derive.go` (`SidePrefixUnderstanding`, `ValidateSide` extension) |
| CLI disclosure | `lattice/cmd/lattice/synthesis.go` (`runSynthesisTension`, `case "tension"` dispatch, usage block), `lattice/cmd/lattice/main.go` (usage line `lattice synthesis tension -location L [-witness]`) |
| Unit battery | `lattice/internal/synthesis/tension_test.go` (978 lines, 18 tests) |
| CLI battery | `lattice/cmd/lattice/synthesis_test.go` (`TestSynthesisTensionDisclosure`) |
| Accepted doctrine (consumed, not amended) | ADR-0160; TDI-D1..D10; TI-D1..D7; TDI-D6 matrix; UT-D1..D7 of this commission |

## 3. Test inventory (all PASS)

`go test ./internal/synthesis/ -v` — the commission battery:

```
--- PASS: TestUnderstandingDerivationRevisionPinned
--- PASS: TestMatrixRefusesUnknownDriverAndSide
--- PASS: TestDeriveRefusesMissingReasoningGoal
--- PASS: TestUTT1EquivalenceProducesNoTension
--- PASS: TestUTT2CompetingUnderstandingsSignal
--- PASS: TestUTG1DivergenceScenarios
--- PASS: TestUTT4ReplayConsistencyVarianceNone
--- PASS: TestUTT7AdvisoryIntegrity
--- PASS: TestUTT11LineagePreservation
--- PASS: TestUTT12IcebergCompatibility
--- PASS: TestUTTN1CorruptReplayMetadata
--- PASS: TestUTTN4MutualOppositionDeduplicates
--- PASS: TestUTTN5SupersededChainExcluded
--- PASS: TestUTTN3UnknownDriverRefused
--- PASS: TestOppositionMarkerFailClosed
--- PASS: TestOppositionRefusesDanglingTarget
--- PASS: TestEqualDivergenceOppositionProducesNoContributors
ok  github.com/chorais/lattice/internal/synthesis
```

The pre-existing synthesis suite (formation, replay, TI-5A surfaces) remains fully green — including `TestTIT16CorpusInvariance`, `TestTIT21SelectionNeutrality`, `TestTIT22ConditioningNeutrality` — evidencing no regression on the untouched surfaces.

## 4. CLI evidence

`go test ./cmd/lattice/ -run TestSynthesisTensionDisclosure -v`:

```
=== RUN   TestSynthesisTensionDisclosure
--- PASS: TestSynthesisTensionDisclosure (0.01s)
ok  github.com/chorais/lattice/cmd/lattice
```

The test asserts, over a seeded two-understanding estate: the advisory header; formation-scope and pair scopes; `assessment: HIGH (score 0.6)`; `driver: understanding-divergence`; contributor identity/digest/side/weight lines; verbatim declared lineage with `declared reference of record; resolution not asserted`; `replay: identity/score/band matched — variance NONE (R1; TIT-3)`; `advisory status: informational only`; `estate writes: none`; `-witness` extension line-for-line; byte-identical repeat invocation; disclosed absence on an empty estate; typed `-location` refusal.

Representative disclosure output (from the CLI test capture):

```
UNDERSTANDING TENSION (advisory disclosure — informational only, never a decision input; ADR-0160 / UT-5 / TDI-PD-5)
scope: ECOS-UNDERSTANDING-SCOPE:the CLI question of record
assessment: HIGH (score 0.6)
identity: 0495e00e56f7ab2f6e1de11d498d47c7b5e3b3e44f4b56a5add65fd3004570da
driver: understanding-divergence
contributor: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F01 side=understanding:6d9a8d18… digest=4987c63a… weight=0.6
contributor: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F02 side=understanding:ac7db1fa… digest=ff753321… weight=0.6
lineage 01ARZ3NDEKTSV4RRFFQ69G5F01: declared Derived From: ECOS-UNDERSTANDING/01ARZ3NDEKTSV4RRFFQ69G5F02 (declared reference of record; resolution not asserted)
replay: identity/score/band matched — variance NONE (R1; TIT-3)
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

## 5. Regression sweep (AC-UT-13/14/15)

`go test ./internal/... ./sdk/... ./cmd/lattice/` — full battery green, including:

```
ok  github.com/chorais/lattice/internal/synaptic    (relationship-tension suite — AC-UT-13)
ok  github.com/chorais/lattice/internal/iceberg     (replay/rehydration suite — AC-UT-14)
ok  github.com/chorais/lattice/internal/tension     (plane suite — additive extension only)
ok  github.com/chorais/lattice/internal/reeval      (fixture posture suite)
ok  github.com/chorais/lattice/internal/understanding
ok  github.com/chorais/lattice/sdk                  (52/52 — uncommitted P3-era files untouched)
ok  github.com/chorais/lattice/cmd/lattice          (TI-5A disclosure byte-preserved — AC-UT-15)
```

Build and static posture: `go build ./...` clean; `go vet ./internal/synthesis/ ./cmd/lattice/` clean; `gofmt -l` clean on all touched packages.

## 6. Doctrine-conformance evidence pointers

- UTT-1/UTT-2/UT-G1 → `TestUTT1EquivalenceProducesNoTension`, `TestUTT2CompetingUnderstandingsSignal`, `TestUTG1DivergenceScenarios`;
- UTT-3/UTT-4/UTT-10/UT-G3 → `TestUTT4ReplayConsistencyVarianceNone` (variance NONE across 3 replays), cross-estate determinism in `TestUTT12IcebergCompatibility`;
- UTT-5/UT-G5 → `TestSynthesisTensionDisclosure`;
- UTT-6..UTT-9/UT-G4 → `TestUTT7AdvisoryIntegrity` (write-freedom + purity + visibility) plus the structural read-only signature;
- UTT-11 → `TestUTT11LineagePreservation` (declared-dangling lineage disclosed, never fabricated);
- UTT-12 → `TestUTT12IcebergCompatibility` (RH/RP compatibility via cross-estate re-derivation);
- UTT-N1 → `TestUTTN1CorruptReplayMetadata`; UTT-N3 → `TestUTTN3UnknownDriverRefused`; UTT-N4 → `TestUTTN4MutualOppositionDeduplicates`; UTT-N5 → `TestUTTN5SupersededChainExcluded`; UTT-N2 → lineage disclosure posture in `TestUTT11LineagePreservation`/CLI test (partial disclosure, no fabricated lineage);
- fail-closed opposition handling → `TestOppositionMarkerFailClosed`, `TestOppositionRefusesDanglingTarget`, `TestEqualDivergenceOppositionProducesNoContributors`, `TestDeriveRefusesMissingReasoningGoal`, `TestMatrixRefusesUnknownDriverAndSide`.

## 7. Determination

Every determination of this commission carries at least one runtime evidence source and at least one explicit rationale, per the A1 evidence requirements. The evidence corpus is complete; no acceptance claim in UT-D1..D7 rests on inference.
