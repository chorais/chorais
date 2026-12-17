# AUTHORITY-CHORAIS-MVP-ER-01-WS6-SCOPE-RATIFICATION-AND-WS6A-OPENING-READINESS-01

## Verbatim instrument text

Authority Disposition and Scope Amendment
WS-6.0 Acceptance, Option B Architecture, WS6-A/B/C Scope, Optional WS6-D and Implementation Ratification

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Classification: Assessment acceptance, scope amendment, architectural ratification and implementation-readiness direction
Status: DRAFT FOR AUTHORITY ISSUE

Governing commission:

AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01

Evidence:

tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6-0-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-EVIDENCE-01.md

### 1. Purpose

The Authority considers the completed WS-6.0 assessment and determines:

- Acceptance of the historical reconstruction.
- Adoption of the minimum-delta implementation architecture.
- Ratification of the mandatory WS6-A/B/C phase boundaries.
- Establishment of optional WS6-D.
- Definition of WS6-D's post-WS6-C decision gate.
- Rescoping of WS6-A.
- Preservation of consensus and governance restrictions.
- Conditions for opening WS6-A implementation.

No general cluster unfencing is granted by this disposition.

### 2. WS-6.0 Acceptance

The Authority ACCEPTS WS6-0-D1..D16 AS COMPLETE.

| Assessment | Determination |
| --- | --- |
| WS6-0-G01..G16 | 16/16 PASS |
| Historical cluster intent | RECONCILED |
| Cluster inventory | 13 identities, 15 declarations, 8 configurations |
| Existing runtime machinery | AUDITED |
| Minimum implementation delta | ESTABLISHED |
| Option B | RECOMMENDED AND ADOPTED BELOW |
| Standing pauses | 13 RETAIN, 0 LIFT |

These are assessment results, not implementation acceptance.

The historical evidence establishes that the original cluster design used fixed persona membership, broadcast routing and minimal deterministic arbitration.

### 3. Architectural Ratification: Option B

Determination: ADOPT

The Authority ADOPTS OPTION B: COMPOSITION OVER EXISTING PARALLEL-PERSONA EXECUTION.

The accepted design SHALL reuse:

- Existing PersonaExecutor.
- WS-4 parallel coordination.
- WS-3 result binding.
- WS5-C structured materialisation.
- Existing governance admission and ceilings.
- EMR member-output journalling and same-process replay.
- Existing deterministic first_non_empty arbitration semantics.

Architectural restrictions

WS-6 SHALL NOT introduce:

- A second persona execution engine.
- A competing parallel coordinator.
- A second result-binding resolver.
- A new provider transport.
- A second materialisation engine.
- An alternative cluster runtime pipeline.

Minimum implementation principle

The existing canonical execution pathway SHALL be extended rather than replaced.

### 4. Ratified WS-6 Phase Structure

The Authority establishes four phases.

| Phase | Classification | Scope |
| --- | --- | --- |
| WS6-A | MVP REQUIRED | Canonical authored cluster execution |
| WS6-B | MVP REQUIRED | Collective results and bounded decision semantics |
| WS6-C | MVP REQUIRED | Collective governance, provenance, replay and conformance |
| WS6-D | OPTIONAL STRETCH | Advanced collective and institutional cognition |

Sequencing

WS6-A SHALL precede WS6-B.

WS6-B SHALL precede WS6-C.

WS6-D SHALL be considered only after WS6-C acceptance.

The Authority MAY issue a separate planning commission for WS6-D before that point, but no behavioural implementation is authorised.

WS6-D SHALL NOT block mandatory WS-6 MVP acceptance.

### 5. WS6-A: Rescoped Mandatory Implementation

Title

WS6-A: Canonical Authored Cluster Execution

Objective

Demonstrate that a Chord-authored cluster executes its declared persona members through the canonical runtime and returns one attributable collective result.

Mandatory implementation

WS6-A SHALL realise:

- Cluster declaration carriage.
- Cluster identity and version preservation.
- Static authored membership preservation.
- Cluster-stage lowering.
- Canonical cluster-stage dispatch.
- Existing PersonaExecutor delegation.
- Existing WS-4 member fan-out.
- Governance admission before execution.
- Cluster fan-out and spawned-cluster ceilings.
- Deterministic minimal arbitration.
- Explicit member failure and refusal handling.
- Generic WS-3 result binding.
- Declared composition output.
- Member-level provenance.
- Existing EMR compatibility.

Accepted decision procedure

The initial WS6-A decision procedure SHALL be:

first_non_empty

It SHALL be recorded honestly as deterministic arbitration.

It SHALL NOT be represented as:

- Majority voting.
- Consensus.
- Evidence synthesis.
- Weighted deliberation.
- Blocking veto.

Scope exclusion

WS6-A SHALL NOT implement the broader collective decision procedures reserved to WS6-B or WS6-D.

### 6. WS6-A Acceptance Gates

| Gate | Required outcome |
| --- | --- |
| A-G01 | Authored cluster survives Chord lowering |
| A-G02 | Cluster identity/version preserved |
| A-G03 | Static member identities preserved |
| A-G04 | Canonical cluster stage dispatched |
| A-G05 | Existing PersonaExecutor reused |
| A-G06 | Existing WS-4 fan-out reused |
| A-G07 | Governance admission enforced |
| A-G08 | Cluster ceilings enforced before fan-out |
| A-G09 | Deterministic first_non_empty arbitration |
| A-G10 | Failed/refused members handled explicitly |
| A-G11 | One attributable collective result produced |
| A-G12 | Generic WS-3 binding consumed downstream |
| A-G13 | CLI composition output correct |
| A-G14 | Member provenance preserved |
| A-G15 | Existing EMR compatibility demonstrated |
| A-G16 | Existing persona/parallel regressions green |
| A-G17 | No unauthorised grammar or parser change |
| A-G18 | XM8 drift fully attributed |

End-to-end requirement

At least one test SHALL execute an actual Chord-authored cluster through the canonical CLI.

Component-only ClusterExecutor tests are insufficient.

### 7. WS6-B: Collective Decision Semantics

Title

WS6-B: Collective Results and Bounded Decision Semantics

WS6-B SHALL assess and implement the accepted MVP collective-result contract.

Mandatory scope

- Collective-result envelope.
- Member contribution preservation.
- Decision-procedure attribution.
- Selected collective outcome.
- Dissent evidence.
- Failure and refusal semantics.
- Deterministic decision provenance.
- R-28 cluster multiplicity reconciliation.
- Generic WS-3 downstream consumption.

Consensus boundary

The existing consensus engine MAY be considered for integration only after a separate O-R10 determination.

Pause #5 remains binding.

WS-4 QUORUM SHALL NOT be represented as cognitive consensus.

Explicit exclusions

WS6-B SHALL NOT automatically introduce:

- Senate voting.
- Delegated representation.
- Blocking veto.
- Chairmanship.
- Nested collectives.
- Institutional governance authority.

These belong to WS6-D's candidate scope.

### 8. WS6-C: Collective Conformance

Title

WS6-C: Collective Governance, Replay and End-to-End Acceptance

WS6-C SHALL establish:

- Cluster admission and refusal integrity.
- Collective-result provenance.
- Member contribution attribution.
- Decision evidence.
- Structured collective output.
- Downstream consumption.
- Collective replay compatibility.
- Negative-path conformance.
- Live-provider compatibility where authorised.
- Final regression and XM8 preservation.

EMR boundary

Collective-output journalling requires a separate EMR Authority commission.

WS6-C SHALL NOT modify EMR record shapes or replay contracts merely because it consumes accepted member-level EMR capability.

### 9. WS6-D: Optional Stretch Phase

Title

WS6-D: Advanced Collective and Institutional Cognition

Classification

OPTIONAL STRETCH GOAL.

WS6-D is recognised as a potential extension to the accepted cluster model.

It is not part of the mandatory MVP acceptance baseline.

Candidate capabilities

| Model | Candidate capability |
| --- | --- |
| Expert panel | Structured evidence synthesis and collective assessment |
| Senate | Majority, supermajority, unanimity and abstention |
| Republic | Delegated representation and bounded decision authority |
| Veto council | Explicit blocking veto |
| Chair-led committee | Procedural authority and deliberation |
| Consensus assembly | Agreement, dissent and minority positions |
| Adversarial panel | Structured challenge and competing interpretations |
| Nested collective | Clusters participating within other clusters |

These are not yet ratified runtime semantics.

Authority separation

Any future WS6-D implementation SHALL distinguish:

- Epistemic authority: Expertise and evidence contributed by members.
- Collective decision authority: The right to participate in or determine an internal collective decision.
- External governance authority: The right to authorise consequences outside the collective.

No internal vote, veto or arbitration result may bypass external governance admission.

### 10. WS6-D0: Post-WS6-C Decision Gate

The Authority establishes a mandatory WS6-D0 STRETCH-GOAL REVIEW after WS6-C acceptance.

| Gate | Required determination |
| --- | --- |
| D0-01 | WS6-A accepted |
| D0-02 | WS6-B accepted |
| D0-03 | WS6-C accepted |
| D0-04 | Core cluster execution demonstrated |
| D0-05 | Collective materialisation accepted |
| D0-06 | Governance and replay conformance accepted |
| D0-07 | No unresolved critical regression |
| D0-08 | XM8 preservation reconciled |
| D0-09 | Existing cluster runtime reusable |
| D0-10 | Institutional semantic gaps inventoried |
| D0-11 | Grammar and frozen-contract implications assessed |
| D0-12 | Additional Authority and ADR requirements identified |
| D0-13 | MVP schedule and implementation impact assessed |
| D0-14 | Stretch-goal value and feasibility assessed |
| D0-15 | Standing pauses adjudicated where necessary |
| D0-16 | Decision-ready recommendation returned |

Decision outcomes

The Authority SHALL select one of:

- D-A: IMPLEMENT WITHIN MVP — Issue a bounded WS6-D implementation commission.
- D-B: DESIGN NOW, IMPLEMENT LATER — Accept the institutional architecture and route implementation to a successor.
- D-C: DEFER ENTIRELY — Preserve the candidate capability and future destination.

Default recommendation

D-B is the preferred default unless D-A is justified by accepted evidence.

Passing D0 does not automatically open WS6-D.

### 11. WS6-D Acceptance Design

If WS6-D is commissioned, its implementation tests SHALL be defined against the selected institutional models.

Proposed populations

- INS-01..INS-06: Institutional membership — Membership and representation. Role attribution. Delegated authority. Member eligibility. Procedural identity. Membership changes.
- DEC-01..DEC-08: Collective decisions — Voting. Supermajority. Unanimity. Abstention. Blocking veto. Deadlock. Minority reporting. Decision provenance.
- GOV-01..GOV-06: Authority integrity — Governance admission. Procedural authority. Collective decision authority. External authority separation. Refusal. No unauthorised execution.
- REP-01..REP-06: Replay and evidence — Member contributions. Decision history. Voting evidence. Dissent and veto evidence. Replay integrity. Provenance.

These are proposed acceptance populations only.

### 12. WS6-A Pause Adjudication

The Authority recognises that WS6-A cannot commence behavioural implementation under the current standing pauses.

Pause #1

Cluster cognition and handoff remain restricted.

Pause #2

Cluster execution, activation and unfencing require separate recorded authority.

Proposed determination

The Authority SHOULD issue a narrow exception permitting only:

- Chord-authored cluster execution.
- Existing persona-member fan-out.
- Existing governance admission.
- Existing cluster ceilings.
- Deterministic minimal arbitration.
- Generic WS-3 result publication.

Restrictions retained

- No general cluster unfencing.
- No consensus-engine wiring.
- No distributed mesh execution.
- No institutional authority.
- No new provider transport.
- No automatic XM8 re-freeze.

This section is a proposed pause adjudication, not an operative lift.

### 13. Certified-Surface Readiness

Before WS6-A implementation, Zed SHALL return the exact permitted surface schedule.

Candidate surfaces

- Cluster lowering integration.
- Canonical stage dispatcher.
- Existing cluster execution machinery.
- Existing runtime admission and ceilings.
- Existing parallel coordination.
- Generic result-binding integration.

For each surface, record:

- Exact path.
- Function.
- Current digest.
- XM8 membership.
- Frozen/certified status.
- Intended modification.
- Required tests.
- Preservation impact.

No protected-file modification is authorised by this scope amendment.

### 14. WS6-A Ratification Entry Gates

The Authority establishes the following conditions for formal WS6-A implementation opening.

| Gate | Requirement |
| --- | --- |
| A0-01 | WS-6.0 assessment accepted |
| A0-02 | Option B adopted |
| A0-03 | WS6-A scope ratified |
| A0-04 | Pauses #1/#2 narrowly adjudicated |
| A0-05 | Pause #5 preserved |
| A0-06 | Certified-surface schedule approved |
| A0-07 | XM8 baseline verified |
| A0-08 | Member identity and governance contracts preserved |
| A0-09 | Existing WS-3/4/5/EMR reuse confirmed |
| A0-10 | End-to-end acceptance fixtures specified |
| A0-11 | No competing runtime architecture introduced |
| A0-12 | Authority implementation commission issued |

Opening rule

WS6-A behavioural implementation SHALL NOT commence until A0-01..A0-12 are satisfied.

### 15. Future-Concern Preservation

The Authority confirms:

| Concern | Continuing treatment |
| --- | --- |
| R-28 | OPEN, cluster multiplicity; WS6-B/C reconciliation |
| R-17 | OPEN, original Level-S tool-work obligation |
| R-27 | OPEN, persona/tool co-execution |
| R-29 | OPEN, stage-level model provenance |
| R-30 | OPEN, provider-identity representation |

No concern is closed, merged or reassigned.

WS6-D's candidate institutional models SHALL NOT automatically receive new concern identifiers.

Any future registration requires an equivalence and ownership review.

### 16. Validation Strategy

The existing tiered regression discipline remains binding.

During implementation

Targeted cluster, persona, governance and binding tests.

Integration gates

Chord sanity, cluster end-to-end tests, replay compatibility and XM8 lockdown.

Final WS6-A/B/C closure reviews

Full unit regression once against each final implementation baseline, unless an earlier exception is triggered.

Live LLM tests SHALL remain separately attributable from deterministic conformance.

### 17. Fugue-Fast Execution

The Authority directs FM-M7 Fugue-Fast where governance permits.

Zed SHOULD consolidate:

- Baseline verification.
- Authorised implementation.
- Targeted testing.
- Integration evidence.
- XM8 attribution.
- Documentation.
- Completion recommendation.

Intermediate Authority returns are required only for:

- A stop condition.
- An excluded certified surface.
- A new semantic contract.
- A standing-pause conflict.
- An unexplained preservation discrepancy.
- A separately reserved acceptance or re-freeze act.

Fugue-Fast SHALL NOT bypass ratification or certified-surface controls.

### 18. Required Deliverables

- WS6-R-D1: WS-6.0 Acceptance and Historical Scope Reconciliation.
- WS6-R-D2: Ratified WS6-A/B/C Phase Matrix.
- WS6-R-D3: WS6-D Optional Stretch Scope.
- WS6-R-D4: WS6-D0 Decision and Acceptance Gate Specification.
- WS6-R-D5: WS6-A Minimum Implementation Contract.
- WS6-R-D6: Pause #1/#2 Adjudication Request.
- WS6-R-D7: Certified-Surface and XM8 Impact Schedule.
- WS6-R-D8: WS6-A Acceptance-Test and Fixture Plan.
- WS6-R-D9: Future-Concern and Successor Boundary Matrix.
- WS6-R-D10: Authority Ratification and Implementation-Readiness Recommendation.

### 19. Recording Direction

Zed SHALL:

- Record this scope amendment verbatim in programme history.
- Record WS-6.0 as ACCEPTED.
- Record Option B as the adopted minimum-delta architecture.
- Record WS6-A/B/C as mandatory MVP phases.
- Record WS6-D as OPTIONAL STRETCH, not opened.
- Record WS6-D0 as the post-WS6-C decision gate.
- Preserve all standing pauses.
- Prepare WS6-R-D1..D10.
- Return the exact pause-adjudication and certified-surface decision inputs.
- Append the scope milestone to the tranche session log.
- Update active-tranche Working State additively.
- Preserve WS-5 and EMR closures.
- Leave WS-7 unopened.
- Make no behavioural implementation or remote push.

No new .fugue/work/ population is authorised.

### 20. Final Authority Determination

- D-1: WS-6.0 is ACCEPTED.
- D-2: Option B is ADOPTED.
- D-3: WS6-A/B/C are RATIFIED AS MANDATORY MVP PHASES.
- D-4: WS6-D is DESIGNATED OPTIONAL STRETCH.
- D-5: WS6-D0 is ESTABLISHED AS A POST-WS6-C DECISION GATE.
- D-6: WS6-A is RESCOPED TO CANONICAL CLUSTER EXECUTION.
- D-7: first_non_empty is the ACCEPTED INITIAL ARBITRATION BASELINE.
- D-8: Consensus wiring remains AUTHORITY-RESERVED UNDER O-R10.
- D-9: Institutional voting, veto, chairmanship, delegation and nesting remain OUTSIDE MANDATORY MVP SCOPE.
- D-10: Pauses #1 and #2 require SEPARATE NARROW ADJUDICATION.
- D-11: Certified-surface modifications require SEPARATE AUTHORITY.
- D-12: XM8 re-freeze remains SEPARATELY AUTHORISED.
- D-13: WS6-A behavioural implementation is NOT YET AUTHORISED.
- D-14: WS6-D and WS-7 remain UNOPENED.
- D-15: All thirteen standing pauses remain IN FORCE.

Sign-off:

Authority: figurativelycthulhu
Disposition: RATIFY WS-6 SCOPE AND DIRECT WS6-A OPENING READINESS
Architecture: OPTION B, COMPOSITION OVER EXISTING PARALLEL-PERSONA EXECUTION
WS6-A/B/C: MANDATORY MVP
WS6-D: OPTIONAL STRETCH
WS6-D0: POST-WS6-C AUTHORITY DECISION
WS6-A implementation: AWAITING PAUSE AND CERTIFIED-SURFACE AUTHORITY
Remote push: NOT AUTHORISED

End of Authority Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-WS6-SCOPE-RATIFICATION-AND-WS6A-OPENING-READINESS-01

---

## Filing note (additive Executor record)

- **Filed verbatim** at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6-SCOPE-RATIFICATION-AND-WS6A-OPENING-READINESS-01.md` on receipt, 2026-12-16.
- **Repository state at filing**: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; working tree = accepted EMR-II-A estate (uncommitted, preserved unchanged); no commits, no remote push.
- **XM8 baseline verified at filing**: manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`, membership 398 — unchanged from the accepted EMR final closure record (A0-07 evidence). No manifest modification authorised or performed.
- **Parent commission preserved**: AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01, filed at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01.md`; assessment evidence at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6-0-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-EVIDENCE-01.md`.
- **Recording effects (D-1..D-15)**: WS-6.0 ACCEPTED; Option B ADOPTED (composition over existing parallel-persona execution); WS6-A/B/C RATIFIED as mandatory MVP phases; WS6-D OPTIONAL STRETCH, not opened; WS6-D0 established as the post-WS6-C decision gate (outcomes D-A/D-B/D-C, D-B preferred default); WS6-A RESCOPED to canonical authored cluster execution with `first_non_empty` recorded honestly as deterministic arbitration — never consensus, voting, synthesis, weighted deliberation or veto; consensus wiring AUTHORITY-RESERVED under O-R10; pauses #1/#2 require SEPARATE NARROW ADJUDICATION (§12 is proposed only, not operative); certified-surface modification and XM8 re-freeze remain SEPARATELY AUTHORISED.
- **A0 entry-gate posture**: A0-01, A0-02, A0-03 satisfied by this disposition. A0-04 (narrow pause adjudication), A0-06 (certified-surface schedule approval) and A0-12 (implementation commission) remain unmet Authority acts. A0-07 verified (above). A0-05, A0-08, A0-09, A0-10, A0-11 evidenced in the returned WS6-R-D1..D10 package.
- **No behavioural implementation performed** under this instrument: zero runtime, grammar, parser, certified-surface, manifest or EMR modification. WS6-A remains NOT OPENED for implementation; WS6-D and WS-7 remain UNOPENED.
