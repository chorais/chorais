# ECOS-F:5:1 — D-7 CP-2 Impact Assessment

## Status

Submitted for Authority Acceptance Review (AC-21, AC-22, AC-23).
Assessment only: CP-2 is not executed at 5:1 (single non-sampled
execution remains at ECOS-F:5:5, charter X-1/X-2). This report states
every CP-2 impact produced by this work unit and the remaining evidence
requirements with their destinations.

## 1. Impact per CP-2 Component (C-1..C-8)

| CP-2 component | ECOS-F:5:1 impact | Remaining evidence / destination |
|---|---|---|
| C-1 Behaviour realisation completeness | B-1 portion realised and evidenced: engine operational; routed obligations implemented (D-3); B-12 (realised-only governance) acknowledged via doctrine-bound posture | B-2..B-5 at 5:2; B-6/B-7/X-12 at 5:3; consolidation reconciliation at 5:5 |
| C-2 Semantic evaluation correctness | 50 direct-kind invariants evaluated per record against register semantics; 28-test suite PASS; behavioural suite (positives, negatives, fail-closed, observation) PASS at 5:1 acceptance evidence | per-family suites 5:2/5:3 (CO-1); consolidated dark/negative suites at 5:5 |
| C-3 Behavioural corpus expansion | expansion machinery live and first-executed: 12 fixtures + single index, 0 orphans, add-only (D-5) | expansion populations at 5:4; index integrity standing invariant at every advance (IN-1/IN-2) |
| C-4 Layer-boundary integrity | layer-1 byte-stability re-verified (registergen empty diff); G-7 posture embedded in engine structure (D-1 §1.3) | standing from every behaviour advance; verified against the amendment act at 5:5 |
| C-5 Structural-gate stability | full CP-1 battery re-executed and PASS at this behaviour advance (certify: 401 fixtures, CERTIFICATION: PASS) | re-execute at every advance (O-5); consolidated at 5:5 |
| C-6 Persistence, provider, restart stability | provider round-trip evaluation evidence produced (fresh-provider fs/sqlite/postgres, both suites); evaluation outcomes provider-invariant on the round-trip paths exercised | pairwise provider equivalence, SD-1 restart positive/negative per provider, three-way restart equivalence over behaviour surfaces — 5:2..5:3 populations, consolidated 5:5 (RS-1/RS-2, PE-1..PE-3) |
| C-7 Runtime-governance evidence | propose/observe vs decide boundary evidenced structurally: outcome taxonomy contains no governance outcome kind; OBSERVATION outcomes carry no authority (ghost posture, D-4); doctrine-bound acknowledgment preserves governance authority | B-12 non-mutation invariant evidence at 5:1 acceptance (adopted posture); ladder propose-only at 5:2; trust/visibility boundaries at 5:3 |
| C-8 Closing repository truth | execution record + deliverable set submitted as repository-truth input; documentation never counted as implementation (implementation exists and is evidenced) | complete non-sampled closing truth inspection re-applied over behaviour surfaces at 5:5 (ECOS-F:4:6 method) |

## 2. Evidence Produced This Unit (future CP-2 inputs)

```text
engine implementation + evaluation evidence   D-1
deterministic classification matrix           D-2
routed-obligation implementation evidence     D-3 (tests + fixtures)
ghost/design-input behaviour evidence         D-4
behavioural corpus + index (12 + index)       D-5
test & verification battery (28 tests; gates) D-6
```

All future evidence requirements inherit the ECOS-F:5:0 D-6
preparation lineage (evidence obligations per component; FO-1..FO-4
fixture obligations; CO-1..CO-4 conformance obligations; RS-1/RS-2
restart obligations; PE-1..PE-3 provider-equivalence obligations) —
none altered by this work unit; C-6/C-7 partially advanced.

## 3. Future Work-Unit Destinations (AC-23)

```text
ECOS-F:5:2  family behaviours B-2..B-5 (fact-status ladder propose-only,
            lifecycle, collection, relationship) + per-family dark
            suites; min-refs combination semantics destination candidate
            (D-8 R-2)
ECOS-F:5:3  trust (B-6) / visibility (B-7) behaviours; X-12 Estate
            Policy Pack consumption (recorded disposition);
            fail-closed populations for trust/visibility doctrine
ECOS-F:5:4  behavioural corpus expansion consolidation
ECOS-F:5:5  CP-2 execution (once, complete, non-sampled) + closing
            repository truth
```

## 4. Certification Floor Position

CP-1 remains the certification floor (C-2): the 5:1 battery held the
full CP-1 gate set PASS over the realised model. Any future regression
of a CP-1 element fails CP-2 (CO-2/X-3). CP-2 (C-3 target) remains the
certification target; no CP-2 execution authority was exercised at 5:1.

## 5. Disposition

**CP-2 Impact — ASSESSED.** 8/8 components carry identifiable 5:1
impact; all future evidence requirements positioned with producing
work units; no certification execution occurred; floor held and
verified.
