# ECOS-F:5:2 — D-7 CP-2 Impact & Evidence Assessment

## Status

Submitted for Authority Disposition Review (AC-27, AC-28, AC-29).
Assessment only: CP-2 is not executed at 5:2 (single non-sampled
execution remains at ECOS-F:5:5, charter X-1/X-2). This report states
every CP-2 impact produced by this work unit and the remaining evidence
requirements with their destinations. Component model and obligation
lineage follow ECOS-F:5:0 D-6 (preparation) and ECOS-F:5:1 D-7
(assessment).

## 1. Impact per CP-2 Component (C-1..C-8)

| CP-2 component | ECOS-F:5:2 impact | Remaining evidence / destination |
|---|---|---|
| C-1 Behaviour realisation completeness | B-2..B-5 realised and evidenced as executable runtime code integrated with the 5:1 engine (D-1..D-4); 9/9 behaviour-inventory entries now positioned — B-1 (5:1), B-2..B-5 (5:2) complete; B-6/B-7/X-12 outstanding | B-6/B-7/X-12 at 5:3; consolidation reconciliation at 5:5 |
| C-2 Semantic evaluation correctness | per-family suites PASS: 19 B-2, 13 B-3, 31 B-4, 15 B-5 tests + 5 gate tests + 2 integration (85 total); rule→code→test crosswalk complete (D-6 §4); negative/fail-closed paths evidenced | trust/visibility suites at 5:3 (CO-1); consolidated dark/negative suites at 5:5 |
| C-3 Behavioural corpus expansion | integration corpus verification over the accepted population (42 fixtures; one positive per implemented behaviour class); `behaviourgen -verify` PASS empty diff, 0 orphans; corpus continuity verified (43/42/1, 259 invariants) | expansion populations at 5:4; index integrity standing invariant at every advance (IN-1/IN-2) |
| C-4 Layer-boundary integrity | layer-1 byte-stability re-verified (registergen empty diff); layer-1 validators consumed at the behaviour gate, never modified; malformed-reference probes confirm layer-1 shielding of layer-2 defensive branches | standing from every behaviour advance; verified against the G-7 amendment act at 5:5 |
| C-5 Structural-gate stability | full CP-1 battery re-executed and PASS at this behaviour advance (certify: CERTIFICATION: PASS; registergen: empty diff) | re-execute at every advance (O-5); consolidated at 5:5 |
| C-6 Persistence, provider, restart stability | no provider interaction created by 5:2 (in-process corpus views; `internal/store/**` untouched); provider-scoped populations untouched and unchanged in position | pairwise provider equivalence, SD-1 restart positive/negative per provider, three-way restart equivalence over behaviour surfaces — 5:3..5:4 populations, consolidated 5:5 (RS-1/RS-2, PE-1..PE-3) |
| C-7 Runtime-governance evidence | per-behaviour governance partition evidenced: governance:true proposals for ladder/relationship governance outcomes and governance-bound collection lifecycle and machine edges; governance:false for curation acts (membership, hierarchy, split, merge) and operational transitions; no governance outcome kind exists in the outcome taxonomy | B-12 non-mutation posture (5:1 adoption); trust/visibility boundaries at 5:3 |
| C-8 Closing repository truth | D-6 inventory: 1,530 production lines, 1,382 test lines, 85 passing tests, zero boundary modifications; every implementation claim survived working-tree inspection | complete non-sampled closing truth inspection re-applied over behaviour surfaces at 5:5 (ECOS-F:4:6 method) |

## 2. Evidence Produced This Unit (future CP-2 inputs)

```text
fact-status implementation evidence            D-1 (17 tests)
relationship lifecycle evidence                D-2 (13 tests)
collection behaviour evidence                  D-3 (31 tests)
lifecycle state machine evidence               D-4 (15 tests)
test & verification battery (85 tests)         D-5
executable artefact inventory + crosswalk      D-6
```

All future evidence requirements inherit the ECOS-F:5:0 D-6
preparation lineage (FO-1..FO-4 fixture obligations; CO-1..CO-4
conformance obligations; RS-1/RS-2 restart obligations; PE-1..PE-3
provider-equivalence obligations) — none altered by this work unit.
FO-1 boundary populations for ladder/lifecycle/collection/relationship
transitions are now partially satisfied by this unit's fixture-mutating
tests; X-12 consumption fixtures remain at 5:3.

## 3. Future Work-Unit Destinations (AC-29)

```text
ECOS-F:5:3  Trust & Visibility Behaviours — B-6/B-7 behaviours;
            X-12 Estate Policy Pack consumption (recorded
            disposition destination); fail-closed populations for
            trust/visibility doctrine
ECOS-F:5:4  behavioural corpus expansion consolidation
ECOS-F:5:5  CP-2 execution (once, complete, non-sampled) + closing
            repository truth
```

ECOS-F:5:3 is NOT commissioned by this work unit (serial commissioning);
the destination is recorded per the X-12 disposition act and the
approved charter.

## 4. Certification Floor Position

CP-1 remains the certification floor (C-2): the 5:2 battery held the
full CP-1 gate set PASS over the realised model (fresh 2026-11-20 run:
registergen empty diff; certify CERTIFICATION: PASS). Any future
regression of a CP-1 element fails CP-2 (CO-2/X-3). CP-2 (C-3 target)
remains the certification target; no CP-2 execution authority was
exercised at 5:2.

## 5. Disposition

**CP-2 Impact — ASSESSED.** 8/8 components carry identifiable 5:2
impact; all future evidence requirements positioned with producing work
units; no certification execution occurred; floor held and verified
fresh.
