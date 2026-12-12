# UT-D9 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) discharged its commissioned objectives — all deliverables, acceptance tests, negative tests, release gates and acceptance criteria — within architectural scope?

## 2. Deliverable completion (A1 checklist — no missing deliverables permitted)

| Deliverable | State |
|---|---|
| UT-D1 Understanding Tension Design | delivered |
| UT-D2 Understanding Divergence Model | delivered |
| UT-D3 Derivation Driver Assessment | delivered |
| UT-D4 Replay Integration Assessment | delivered |
| UT-D5 Lineage Interaction Assessment | delivered |
| UT-D6 Disclosure Model | delivered |
| UT-D7 Advisory Integrity Assessment | delivered |
| UT-D8 Evidence Corpus | delivered |
| UT-D9 Acceptance Report | delivered (this record) |

## 3. Acceptance battery — UTT-1..UTT-12

| Test | Requirement | Evidence | Finding |
|---|---|---|---|
| UTT-1 | equivalent inputs → no tension produced | `TestUTT1EquivalenceProducesNoTension` (digest comparison; record identity excluded from divergence input) | PASS |
| UTT-2 | different outcomes → Understanding Tension produced | `TestUTT2CompetingUnderstandingsSignal` (formation-scope assessment, HIGH, score 0.6, 2 contributors) | PASS |
| UTT-3 | recorded conceptual opposition → tension generated | `TestUTG1DivergenceScenarios` scenario (c) (pair scope, HIGH, 2 contributors) | PASS |
| UTT-4 | repeated replay → equivalent outputs | `TestUTT4ReplayConsistencyVarianceNone` (3× `tension.Replay`, `Match()` true) | PASS |
| UTT-5 | variance = NONE | same test; plus CLI purity (`TestSynthesisTensionDisclosure` byte-identical repeats) | PASS |
| UTT-6 | understanding tension visible | disclosure battery (UT-D6 §4); `estate writes: none` asserted | PASS |
| UTT-7 | selection neutrality — no understanding selected because of tension value | structural read-only derivation signature; `TestUTT7AdvisoryIntegrity` | PASS |
| UTT-8 | corpus neutrality — no corpus change caused by tension | write-freedom estate-hash evidence in `TestUTT7AdvisoryIntegrity`; `TestTIT16CorpusInvariance` green | PASS |
| UTT-9 | governance neutrality — no governance outcome change | no governance consumer reachable from derivation; excluded scope never entered | PASS |
| UTT-10 | conditioning neutrality — conditioning output identical | `TestTIT22ConditioningNeutrality` green; derivation never touches conditioning inputs | PASS |
| UTT-11 | lineage remains complete | `TestUTT11LineagePreservation` (verbatim disclosure, dangling declared references never fabricated) | PASS |
| UTT-12 | Iceberg compatibility (RH-1..RH-5, RP-1..RP-4) | `TestUTT12IcebergCompatibility` (cross-estate re-derivation; derived artefact rides accepted replay ladder) | PASS |

## 4. Negative battery — UTT-N1..UTT-N5

| Test | Scenario | Expected | Evidence | Finding |
|---|---|---|---|---|
| UTT-N1 | corrupt replay metadata | explicit failure, no tension generated | `TestUTTN1CorruptReplayMetadata` | PASS |
| UTT-N2 | missing lineage | partial disclosure, no fabricated lineage | `TestUTT11LineagePreservation` + CLI lineage posture (`none disclosed` / `resolution not asserted`) | PASS |
| UTT-N3 | unknown driver | driver rejected | `TestUTTN3UnknownDriverRefused` + `TestMatrixRefusesUnknownDriverAndSide` | PASS |
| UTT-N4 | circular understanding references | explicit disclosure, no infinite traversal; mutual declarations dedupe | `TestUTTN4MutualOppositionDeduplicates` (single deduped pair assessment from A↔B mutual markers) | PASS |
| UTT-N5 | historic understanding as current truth | historical disclosure; current truth preserved | `TestUTTN5SupersededChainExcluded` (superseded target produces no contributors; superseded posture disclosed) — consistent with IPD-PD-10 | PASS |

Additional fail-closed evidence: `TestOppositionMarkerFailClosed`, `TestOppositionRefusesDanglingTarget`, `TestEqualDivergenceOppositionProducesNoContributors`, `TestDeriveRefusesMissingReasoningGoal`.

## 5. Release gates — UT-G1..UT-G6

| Gate | Requirement | Evidence | Finding |
|---|---|---|---|
| UT-G1 | divergence model defined; ≥3 divergence scenarios + ≥1 equivalence scenario + formal derivation explanation | UT-D2 §6: scenarios (a) results, (b) signals, (c) opposition, (d) volume, (e) equivalence — all evidenced in `TestUTG1DivergenceScenarios` | DISCHARGED |
| UT-G2 | derivation drivers implemented; every driver classified; no unsupported driver admitted | UT-D3 §5 (catalogue, classification, replay evidence) | DISCHARGED |
| UT-G3 | replay integration complete; equivalent inputs → equivalent outputs, variance NONE | UT-D4 §4 (replay traces, fingerprints, identity preservation, cross-estate) | DISCHARGED |
| UT-G4 | advisory integrity preserved; Visibility YES / Decision NO | UT-D7 §3 (selection, corpus, governance, conditioning evidence) | DISCHARGED |
| UT-G5 | disclosure surface complete; CLI + replay disclosure (SDK per standing deferral) | UT-D6 §4 (`TestSynthesisTensionDisclosure`); SDK deferral posture disclosed, not silent | DISCHARGED |
| UT-G6 | acceptance battery passing | §3 and §4 of this report; UT-D8 §3/§5 | DISCHARGED |

## 6. Acceptance criteria — AC-UT-1..AC-UT-15

| Criterion | Finding |
|---|---|
| AC-UT-1 Understanding Tension defined | UT-D1 — DEFINED |
| AC-UT-2 divergence model implemented | UT-D2 — realised and evidenced |
| AC-UT-3 derivation drivers validated | UT-D3 — closed catalogue, matrix enforced |
| AC-UT-4 replay integration validated | UT-D4 — variance NONE |
| AC-UT-5 lineage interaction defined | UT-D5 — explanation only / exclusion only |
| AC-UT-6 disclosure surface implemented | UT-D6 — CLI + witness + replay disclosure |
| AC-UT-7 advisory integrity preserved | UT-D7 — Visibility YES, Decision NO |
| AC-UT-8 evidence corpus complete | UT-D8 — all PASS, no inference-based claims |
| AC-UT-9 acceptance report complete | this record |
| AC-UT-10 all release gates satisfied | §5 — UT-G1..G6 DISCHARGED |
| AC-UT-11 all positive tests passing | §3 — UTT-1..12 PASS |
| AC-UT-12 all negative tests passing | §4 — UTT-N1..N5 PASS |
| AC-UT-13 no Relationship Tension regressions | `internal/synaptic` suite green; tension-plane extension additive only |
| AC-UT-14 no Iceberg replay regressions | `internal/iceberg` suite green; `internal/synthesis` full suite green |
| AC-UT-15 no advisory-integrity regressions | `TestTIT21SelectionNeutrality`, `TestTIT22ConditioningNeutrality`, `TestTIT16CorpusInvariance` green; TI-5A CLI disclosure byte-preserved |

## 7. Architectural boundary review

No evidence of out-of-scope activity: no governance tension, no trust fabric, no authorisation, no identity, no mesh, no distributed registry, no service contracts, no service realisation, no relationship-tension change, no listener/endpoint/transport creation. The may-not-modify list (Registry Resolve, Discovery Doctrine, Relationship Tension, Trust Seams, Service Contracts, ADR-0160, Tension/Understanding/Replay doctrine) is untouched. Non-goals honoured: no persistence of tension (ADR-0160 §7), no SDK surface beyond the standing deferral.

## 8. Outstanding obligations and deferrals of record

- **DP-1..DP-6 are NOT discharged** by this commission, exactly as the commissioning act records: Lens Behaviour, Conditioning, Knowledge Evolution, Governed Transfer, Operational Recovery and Governed Runtime Behaviour documentation preservation remain outstanding WS-G obligations, addressable through separate authority instruments or a dedicated documentation reconciliation programme.
- **Synthesis formation-act SDK surface** and **standalone Tension SDK surface** remain deferred-not-rejected under the accepted P3 disposition recommendations; this commission adds no new SDK surface and no new deferral justification.
- The **Formulate Family** remains deferred under SCD-PD-7 — untouched by this commission.

## 9. Determination

The commission is complete, within scope, and accepted-ready: all nine deliverables delivered, UTT-1..12 and UTT-N1..N5 all PASS, gates UT-G1..G6 discharged, AC-UT-1..15 satisfied, architectural boundaries preserved, and the outstanding obligations (DP-1..DP-6, SDK deferrals, Formulate deferral) disclosed rather than silently absorbed.

Recommended programme determination for the Authority:

- **Understanding Tension — REALISED** (advisory, replayable, reconstructable, non-authoritative);
- **UTT battery and gate framework — SATISFIED** (UTT-1..12, UTT-N1..N5, UT-G1..G6);
- **WS-G capability backlog — reduced to DP-1..DP-6 only**, completing the final capability-realisation commission of WS-G before progression into WS-S and WS-I phases.
