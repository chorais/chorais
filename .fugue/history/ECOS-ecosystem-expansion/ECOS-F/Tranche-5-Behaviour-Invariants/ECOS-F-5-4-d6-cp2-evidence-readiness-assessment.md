# ECOS-F:5:4 D-6 — CP-2 Evidence Readiness Assessment

Work unit ECOS-F:5:4; scope S-7 (CP-2 evidence preparation). Deliverable
D-6 per the commission. Status: Submitted for Authority Disposition
Review (no self-acceptance). Component definitions per
`ECOS-F-5-0-d6-cp2-preparation-assessment.md` (accepted 5:0 baseline).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Certification boundary | CP-2 Behaviour & Semantics Certification (tranche boundary; M-3 prerequisite) |
| This unit's CP-2 role | C-3 Behavioural corpus expansion — the corpus estate is now certification-grade (S-1..S-6 executed) |
| Method | per-component evidence reconciliation; evidence destinations named; gaps explicit or none |

## 2. Per-Component Evidence Reconciliation

| Component | Definition (5:0 D-6) | Evidence position after ECOS-F:5:4 | Producing units | Remaining gap |
|---|---|---|---|---|
| C-1 Behaviour realisation completeness | complete per-family behaviour inventory reconciling to charter scope and owning ADRs | 9/9 inventory entries implemented as executable runtime code (5:1 engine + routed items + B-12; 5:2 B-2..B-5; 5:3 B-6/B-7/X-12); corpus now reaches every implemented capability with positive fixtures (D-1 §4) | 5:1, 5:2, 5:3; corpus 5:4 | none at 5:4; consolidated at 5:5 |
| C-2 Semantic evaluation correctness | per-family evaluation evidence agreeing with ratified semantic models; dark/negative suites PASS | 116 behaviour-package tests + 29-fixture semantic gate + 22-fixture runtime gate, all PASS; dark/negative suites exist per behaviour (D-2 §3, D-3) | 5:1..5:3 suites; corpus 5:4 | none at 5:4; consolidated at 5:5 |
| C-3 Behavioural corpus expansion | fixture inventory reconciliation; index verification; no orphans | **executed by this unit**: 29-fixture certification-grade corpus; single index; bidirectional 0-orphan agreement mechanically verified (`behaviourgen -verify` + `TestCorpusGateEmptyDiffZeroOrphans`); expectations fixture-declared and gate-verified (D-1, D-2, D-4) | 5:4 | none — C-3 evidence estate is complete for 5:5 consolidation |
| C-4 Layer-boundary integrity | layer-1 byte-stability; boundary verification against the G-7 amendment act | expansion touched no layer-1 surface: `registergen -verify` empty diff (Register Revision 11 unchanged); generator touches neither `internal/contract/gen` nor `internal/store` (DI-4 trigger NOT MET); corpus is add-only under the layer-1 fixture directory (GE-3) | standing since 5:1; re-verified 5:4 | none at 5:4; consolidated at 5:5 |
| C-5 Structural-gate stability | full CP-1 battery re-executed and held PASS | full battery re-executed post-expansion: build, vet, full test suite, register linkage/index/regeneration, error taxonomy, path, drift, CERTIFICATION PASS (D-5 §4) | every behaviour advance; 5:4 re-run | none at 5:4; consolidated at 5:5 |
| C-6 Persistence, provider, restart stability | pairwise provider equivalence; SD-1 restart per provider; three-way restart equivalence over behaviour surfaces | provider round-trip evidence equality verified over every accepted corpus fixture, now including the 17 new fixtures (`TestProviderRoundTripEvaluation`); provider-scoped behaviour populations remain as delivered by 5:1..5:3 | 5:1..5:3; corpus round-trip 5:4 | restart-equivalence consolidation over the expanded corpus is 5:5 work (per CP-2 structure) — carried, not resolved, here |
| C-7 Runtime-governance evidence | per-behaviour governance-boundary evidence; B-12 non-mutation evidence | corpus now evidences the propose/decide boundary at fixture level: proposal paths emit proposals only (`held-proposal` headlines); no fixture asserts a governance outcome; trust prohibited-inference violation and fail-closed resolutions explicitly exercised (D-2, D-3); B-12 battery-gated (D-4 §4) | 5:2, 5:3; corpus 5:4 | none at 5:4; consolidated at 5:5 |
| C-8 Closing repository truth | complete non-sampled closing truth inspection; documentation never counted as implementation | repository-truth certification for this unit in D-7; the 5:5 closing inspection consumes this corpus as its evidence substrate | 5:5 | 5:5 scope by definition |

## 3. Evidence Obligations Established by ECOS-F:5:4

The corpus adds the following standing evidence obligations to the CP-2
estate, all mechanically discharged at every battery run:

1. every corpus fixture's layer-1 posture matches its declaration
   (`TestLayer1PostureMatchesDeclaration`);
2. every fixture's semantic headline is demonstrably true
   (`TestBehaviouralCorpusEvaluation`);
3. every runtime-declared fixture's runtime headline is demonstrably
   true of the executed action (`TestBehaviourRuntimeFixtureGate`);
4. runtime evidence is byte-deterministic across executions
   (`TestBehaviourRuntimeFixtureDeterminism`);
5. provider round-trip evidence equality over every accepted fixture
   (`TestProviderRoundTripEvaluation`);
6. all six behaviour-chartered classes carry runtime fixtures
   (class-coverage clause of the runtime gate);
7. index ↔ directory 0-orphan agreement and empty-diff regeneration
   (`TestCorpusGateEmptyDiffZeroOrphans`, `behaviourgen -verify`).

## 4. Fixture Obligations, Conformance Obligations, Restart Obligations, Provider-Equivalence Obligations (S-6/AC-37..AC-39)

- **Future fixture obligations**: none outstanding — the corpus carries
  positive, negative, boundary and dark-path coverage for every
  implemented behaviour (D-2/D-3); future behaviour work units (5:5 and
  successors) extend the corpus by declaration only, under the same
  gates.
- **Future conformance obligations**: the 5:5 CP-2 execution re-runs
  this corpus as its certification substrate; obligations are the gate
  set of §3 plus CP-2 C-1/C-2/C-7 consolidation.
- **Future restart obligations**: SD-1 restart (positive + negative) per
  provider and three-way restart equivalence over behaviour surfaces,
  consolidated at 5:5 (C-6); the corpus's provider round-trip gate is
  the per-fixture foundation beneath it.
- **Future provider-equivalence obligations**: pairwise provider
  equivalence over behaviour surfaces, consolidated at 5:5 (C-6);
  evidence-invariance over round-trips is now per-fixture proven.

## 5. Result

CP-2 C-3 is complete by this unit's execution; C-1, C-2, C-4, C-5 and
C-7 carry consolidated evidence with no identified gaps at the 5:4
position; C-6 and C-8 consolidation is correctly positioned at ECOS-F:5:5
per the CP-2 structure recorded at ECOS-F:5:0 D-6. No unpopulated CP-2
evidence obligation remains within this unit's commissioned scope.
