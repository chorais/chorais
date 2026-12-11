# SYN-I05-D2 — Synaptic Data Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D2 (act §"Required Deliverables")
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the Synaptic data model as realised: the record classes, lifecycle rungs, identifier scheme, and the resolved F3-FC1 governance classification of the **Relationship Assertion** term (act §"Additional Resolution Requirement").

## 2. Record classes of record (Fact)

All Synaptic records are contract-typed `FA-RELATIONSHIP` envelopes (persistence via the certified admission pipeline, ADR-0154 D-2 — see D8) plus one governance decision class:

| Record | Identifier rung prefix | Class | Role |
|---|---|---|---|
| Relationship Candidate | `rel-cand-` | FA-RELATIONSHIP | Stage-1 candidacy (acceptance state `Proposed`) |
| Relationship Assertion | `rel-assert-` | FA-RELATIONSHIP | Stage-3 output submitted to governance (acceptance state `Supposed`) |
| Governance Decision | `rel-decision-` | FB-GOVERNANCE-RECORDS | Stage-4 outcome record (authority class `Acceptance`, instrument `Promotion`) |
| Accepted Relationship | `rel-act-` | FA-RELATIONSHIP | Stage-5 promoted relationship (acceptance state `Accepted`) |
| Contradiction Entity | `rel-con-` | FA-RELATIONSHIP | Surfaced conflict (first-class, WSG-SYNP4) |

Verified chain from run evidence `21-trace-accepted-relationship.txt`:

```
trace step [relationship] FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd: type "Causes", acceptance state "Accepted", lifecycle "Accepted" ...
trace step [decision] FB-GOVERNANCE-RECORDS/rel-decision-b8b6c381ac78e0bd: authority class "Acceptance", instrument "Promotion", policy "synaptic-governance-policy-v1" ...
trace step [assertion] FA-RELATIONSHIP/rel-assert-b8b6c381ac78e0bd: acceptance state "Supposed" ...
trace step [candidate] FA-RELATIONSHIP/rel-cand-b8b6c381ac78e0bd: acceptance state "Proposed" ...
trace step [evidence] FA-ASSERTION/asrt-orbit-001: declared supporting evidence of the relationship
trace step [source] doc:EX-SUN: declared source actor (provenance class "User Created" ...)
missing links: none — the chain reconstructed in full (A1 AC-11)
```

**Inference:** one claim chain shares one digest suffix across its three lifecycle rungs (`rel-cand-b8b6c381…`, `rel-assert-b8b6c381…`, `rel-act-b8b6c381…`), which is what makes lifecycle-rung reduction (D5 §3) and full-chain trace reconstruction possible without external registers.

## 3. F3-FC1 determination — Relationship Assertion (Fact + Determination)

The act requires implementation to resolve whether a Relationship Assertion is a *transient governance object*, a *permanent relationship artefact*, or both.

**Determination of record: BOTH, by lifecycle stage.**

- **Transient in governance role (Fact):** the assertion is the Stage-3→Stage-4 in-flight object — the claim submitted for review. Its acceptance state (`Supposed`) marks it as neither candidate nor accepted relationship. It carries no authority of its own; governance review is the only path out of this state.
- **Permanent as lineage artefact (Fact):** the assertion record is never deleted. It persists as an immutable link in the promotion chain, is preserved by Iceberg doctrine (revision lineage, ADR-0118 D-7/D-8), and is reconstructable by `relationship-trace` (verified: trace walks assertion→candidate→evidence→source without information loss, A1 AC-11).

This matches the act's allowance of "both, depending upon lifecycle stage" and is disclosed in the assertion record's own Authority text (admission-floor content, ADR-0116 D-3). DESIGN-05-DISPOSITION-01 §9's requirement that "Relationship Assertions" be classified or defined is thereby **dispositioned**: defined here, realised in code.

## 4. Submission model (Fact)

The CLI/batch input surface is `synaptic.Submission` (yaml-tagged for the `-batch` file form):

```yaml
submissions:
  - subject: asrt-sun-001        # FA-ASSERTION or FA-ENGRAM identifier
    subject_class: FA-ASSERTION
    predicate: Causes            # resolved against synaptic-vocabulary-v1
    object: asrt-heat-001
    object_class: FA-ASSERTION
    evidence:
      - asrt-orbit-001
    confidence: "0.87"           # decimal string, validated in [0.0, 1.0]
    strength: strong
    source: User Created         # closed provenance-class set
    source_actor: doc:EX-SUN-BULK
    trusted: true                # declared trust posture (ADR-0134 LD-6)
    # optional: effective_from / effective_to (A1 CE-4 windows)
    # optional: declared_contradicts (rule R-C1)
```

## 5. Outcome model (Fact)

`synaptic.Outcome`: Classification, Reasons, CanonicalPredicate, AliasResolved, VocabularyReview, CandidateID, AssertionID, DecisionID, RelationshipID, Contradictions (each a `ContradictionEntity` with conflict type, severity, status, evidence references), Persisted store references, Routing map, DuplicateOf. `BatchReport`: per-outcome counts plus `TemporalDistinct` and `ConflictsSurfaced`.

## 6. Contradiction entity model (Fact)

`ContradictionEntity` carries: `contradiction_id`, left/right relationships, `conflict_type` (closed set: Logical / Temporal / Source / Classification / Semantic — ADR-0140 D-6), `severity` (high when the counterparty stands at the Accepted rung, medium otherwise), `status`, participants, and **Evidence references** (populated from the challenging submission's declared evidence — pending-fix #3 realisation, verified present in evidence `07-contradictions-impact.txt`).

## 7. Rejection model (Fact)

AUTO REJECT is a governed verdict with a typed reason and **no persistence** of a relationship (TM-1/TM-2 pass conditions). Verified: retired-predicate leg (`04-relate-retired-predicate.txt`) and phantom-subject leg (`05-relate-phantom-subject.txt`) both exit 0 with `classification: AUTO REJECT` and reason text.

## 8. Determination

The Synaptic data model is realised as lifecycle-runged FA-RELATIONSHIP records plus FB-GOVERNANCE-RECORDS decision records, with the F3-FC1 "Relationship Assertion" question resolved as *both* transient governance object and permanent lineage artefact. Determination: **REALISED**.
