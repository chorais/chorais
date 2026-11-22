# ECOS-F:P-01
# D-5 Candidate Tranche Structure

## Status

Deliverable of ECOS-F:P-01. NON-AUTHORITATIVE planning recommendation.
This structure is proposed for Authority approval, amendment or replacement.
It opens nothing, commissions nothing. Serial commissioning discipline
applies: each tranche requires its own opening authority act and charter.

## Disposition of the Authority's Illustrative Structure

The Authority's eleven-row illustrative table (ECOS-F:4 through ECOS-F:13) is
**confirmed in outline with six amendments**, recorded below. No illustrative
row is deleted; three rows are re-scoped, and governance-side activities are
routed to openings rather than tranches.

```text
AM-1  ECOS-F:4 scope extended to absorb WP-08 disposition and IC-2
      incorporation as opening preconditions (D-7/G-1/G-2).
AM-2  ECOS-F:7 and ECOS-F:8 carry recorded authority gates (G-2 record-status
      grant; ADR-C01/C02 reconciliation) that must be satisfied before their
      respective work begins.
AM-3  ECOS-F:11 (Advanced Repository) is dependency-flat against ECOS-F:5..:8
      — its OP-1..OP-5 core is un-paused and depends only on ECOS-F:4. It may
      execute in parallel with ECOS-F:5 on a disjoint write surface, or in
      the recorded position; both are viable.
AM-4  ECOS-F:12 is conditional — it materialises only if pauses are lifted;
      if never lifted, ECOS-F completion is defined without it (the register
      already records these deferrals as legitimate).
AM-5  Understanding supply-side (FC-03 provider framework) is split: the
      execution contract and engram construction boundary belong to ECOS-F:8;
      the provider ecosystem belongs to ECOS-F:8 late or ECOS-F:10.
AM-6  A final repository-truth verification tranche-activity (ECOS-F:3:7
      pattern applied to the realised population) is attached to ECOS-F:13
      as an acceptance requirement, not a separate tranche.
```

## Candidate Tranche Table

| Tranche | Working Title | Objective | Scope (D-4 refs) | Depends On | Complexity | Acceptance Boundary |
|---|---|---|---|---|---|---|
| ECOS-F:4 | Domain Model Realisation | Realise all 41 derived register classes as executable Go artefacts in register dependency order | D-1..D-8; B-1 preparation; O-9 record types; G-1/G-2 preconditions | Register Rev 6 (complete); none outstanding | **L** (largest; generation pipeline proven for 1 class, must scale to 43) | Every class type-realised; corpus expanded per class; regeneration/build/vet/test/certification PASS; ECOS-F:3:7-pattern repository-truth verification |
| ECOS-F:5 | Behaviour & Invariants | Make recorded semantics executable: layer-2 invariants + family behaviours | B-1..B-7, B-12; G-7 posture amendment | ECOS-F:4 | **L** | Layer-2 engine operational; per-family behaviour suites PASS; all structural gates hold |
| ECOS-F:6 | Discovery & Query Engine | Implement discovery pipeline, context, ranking and the query contract | B-8, B-9; P-9; O-11 partial | ECOS-F:4, ECOS-F:5 | **L** | IA-04 contract conformance; discovery records round-trip through realised persistence; canonical ordering tests |
| ECOS-F:7 | Knowledge Execution & Determinations | Fact-status behaviour, evolution pipeline, mesh re-evaluation | B-2, B-11, R-6; G-3 (record-status grant) precondition | ECOS-F:5, ECOS-F:6 | **M–L** | Status-evolution behaviour with governance boundary respected; evolution candidate flows tested |
| ECOS-F:8 | Understanding Services | Perspective/lens execution, engram construction, understanding events, replay | B-10, R-8 (execution contract half); G-4 (ADR-C01/C02) precondition | ECOS-F:6, ECOS-F:7 | **L** | IA-05 acceptance-criteria suite (AC1..AC16) conformance; determinism/replay tests; non-mutation invariant proven |
| ECOS-F:9 | Runtime & Lifecycle Services | Platform runtime: projections, stimulus, scheduling, distributed discovery execution | R-1..R-5, R-7; O-8 | ECOS-F:5..ECOS-F:8 | **M** | Lifecycle state machines execute on realised records; stimulus surface per IA-06 |
| ECOS-F:10 | Platform Surfaces | CLI, configuration, API surfaces, deployment forms | P-1..P-9 (ratification-dependent items gated) | ECOS-F:9 | **M** | Platform contract conformance across embedded/local/remote forms; topology-invariance tests |
| ECOS-F:11 | Advanced Repository Capabilities | Extended repository surfaces and storage classes | O-1, O-2, O-7, O-10; O-3/O-4 portions only on pause lift | ECOS-F:4 (may parallel ECOS-F:5 — AM-3) | **M** | OP-1..OP-5 implemented & certified; restart chain re-run (SD-1); provider equivalence maintained |
| ECOS-F:12 | Deferred / Pause-Lifted Capabilities | Concurrency, snapshot/backup, sharding, replication, identity issuance — only on recorded lift | O-3..O-6, B-13; X-1 venue decision | Pause-lift authority acts; ECOS-F:4+ | **L (conditional)** | Each lifted pause's owning authority conditions satisfied; conditional — may never materialise |
| ECOS-F:13 | Integration, Hardening & Certification | Whole-register integration, hardening, final certification, ECOS-F completion | Full-corpus conformance; cross-family integration; AM-6 repository-truth verification | ECOS-F:4..ECOS-F:11 (and :12 if materialised) | **M** | Complete register conformance; all gates PASS at final revision; programme completion determination ready |

## Tranche Complexity Method

Complexity is relative (S/M/L), not time-based — no numeric effort estimates
exist anywhere in the recorded corpus (feasibility report characterises
duration only as shortest/medium-long/longest). ECOS-F:4 is rated L on volume
(41 classes) but benefits from the proven single-class pipeline and complete
contracts; ECOS-F:5/:6/:8 are rated L on semantic depth; ECOS-F:12 is L
because its scope is undefined until pauses lift.

## Sequencing Constraint Notes

```text
1. ECOS-F:4 work must follow the register dependency order (S1..S39),
   with shared-owning-record cohorts kept in one work unit or fixed order.
2. ECOS-F:5's layer-2 posture requires the recorded ADR-0140 D-5
   interpretation to be amended by authority act (G-7) before behaviour work.
3. ECOS-F:8 cannot begin while ADR-C01/ADR-C02 reconciliation is outstanding
   (ACA-08 O7: "before any Understanding/Engram surface").
4. ECOS-F:7's evolution artefact persistence cannot begin before the G-2
   record-status grant (ACA-08 O7).
5. ECOS-F:9's scheduling/background items remain TA-R3-paused until lifted;
   tranche charter must scope around them.
6. ECOS-F:10 items P-3/P-4/P-8 require PSU-001 open-question ratification
   (authority acts) — these are watch-items, not commencement gates, per
   ACA-06 A6; ratification is needed before the corresponding surfaces ship.
7. Parallel execution is permitted only where write surfaces are disjoint
   (tranche-map opening rules).
```

## Governance-Side Activities (not tranches)

```text
IC-2 review (G-2)                       -> before/at ECOS-F:4 opening
WP-08 disposition (G-1)                 -> ECOS-F:4 opening precondition
Estate policy pack decision (X-12)      -> before ECOS-F:4 implementation
PSU-001 open-question ratifications     -> staged with ECOS-F:10
Pause-lift authority acts               -> gate ECOS-F:12 items individually
```

## End Of D-5
