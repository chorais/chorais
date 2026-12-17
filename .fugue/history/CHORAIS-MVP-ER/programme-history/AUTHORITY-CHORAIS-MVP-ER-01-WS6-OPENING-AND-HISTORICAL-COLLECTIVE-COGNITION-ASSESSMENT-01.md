# AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01

## Verbatim instrument text

The Authority Commission: WS-6 Opening, WS-6.0 Historical Intent Reconstruction, Collective Authority Models and Minimum Implementation Delta

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Initial phase: WS-6.0
Classification: Workstream opening and read-only architectural assessment
Status: DRAFT FOR AUTHORITY ISSUE

Implementation authority: NONE
Execution model: FM-M7 Fugue-Fast, where governance permits

Accepted predecessors:

WS-1: Chord/Chorais Execution Alignment.
WS-3: Data Flow, Interpolation and Memory.
WS-4: Scheduling, Parallelism and Coordination.
WS-5: Persona and Cognitive Execution.
EMR: Execution Memory and Replay.

### 1. Purpose

The Authority commissions WS-6.0 to determine the historical meaning, intended capabilities, governance semantics and minimum remaining implementation requirements of Chorais clusters.

The assessment SHALL establish:

- What clusters were originally intended to represent.
- Which historical intentions became binding architecture.
- Which collective capabilities already exist.
- How persona, cluster, arbiter and governance authority differ.
- Whether institutional and community models can be expressed.
- How collective cognition differs from parallel execution.
- How consensus, dissent, voting and veto should operate.
- How cluster outputs are materialised and consumed.
- Which existing runtime components can be reused.
- What additional implementation is genuinely necessary.

WS-6.0 SHALL NOT implement cluster execution, consensus or collective governance.

### 2. Formal WS-6 Opening

Upon formal issue, the Authority establishes:

WS-6: OPEN FOR HISTORICAL ASSESSMENT AND IMPLEMENTATION PLANNING ONLY.

WS-6.0 is the mandatory first phase.

Opening restrictions: No cluster activation. No cluster unfencing. No consensus implementation. No new governance authority. No grammar or parser modification. No certified-surface modification. No XM8 manifest modification. No remote push.

All thirteen standing pauses remain in force.

Pauses #1 and #2 require explicit adjudication before any future cluster behavioural implementation.

### 3. Historical Intent Reconstruction

WS6-H01: Original Cluster Conception

Zed SHALL investigate the earliest available Chorais cluster designs and determine:

- Why clusters were introduced.
- What problems they were intended to solve.
- Whether they represented teams, institutions, communities or cognitive assemblies.
- Whether they were intended to possess collective identity.
- Whether they could contain other clusters.
- Whether membership was fixed, selected or dynamic.
- Whether authority was intrinsic, delegated or externally governed.

Required sources — inspect:

- Original Chorais architectural proposals.
- Early cluster and persona ADRs.
- Chord cluster grammar history.
- Original cognition-engine designs.
- Historical arbitration and consensus proposals.
- Arbiter and orchestration contracts.
- Cluster-related Authority dispositions.
- Earlier implementation and semantic audits.
- Historical test fixtures.
- Current cluster definitions.

Historical classification — every finding SHALL be classified:

- ORIGINAL INTENT.
- RATIFIED REQUIREMENT.
- ACCEPTED DESIGN.
- IMPLEMENTED CAPABILITY.
- SUPERSEDED DESIGN.
- DEFERRED CAPABILITY.
- UNRESOLVED HISTORICAL QUESTION.

A historical proposal SHALL NOT be represented as current authority merely because it appears in an early design document.

### 4. Existing Cluster Definition Inventory

Zed SHALL inventory every current cluster definition and cluster-related execution contract. The assessment SHALL include:

- Authored Chord clusters.
- Standard-library clusters.
- Cluster persona roles.
- Registry-addressable cluster definitions.
- Existing cluster execution fixtures.
- Runtime cluster objects.
- Cognition orchestrator configurations.

Zed SHALL determine the actual number of distinct cluster definitions rather than assume there are two.

### 5. Collective Authority Model

WS6-H02: Authority Separation

The Authority directs Zed to distinguish five proposed responsibilities: Expert persona; Cluster; Arbiter; Chair / presiding role; External governance authority.

Mandatory distinction: Epistemic expertise SHALL NOT automatically confer governance authority. Voting power is not provider admission. Arbitration is not necessarily consensus. A chair is not necessarily the final decision-maker. A veto is not merely a negative weight. A collective recommendation is not automatically an executable instruction.

Zed SHALL determine which distinctions already exist in accepted Chorais contracts.

### 6. Congregation and Community Models

WS6-H03: Institutional Model Assessment

The assessment SHALL evaluate whether existing clusters can represent the following candidate models: Expert panel; Senate; Republic; Veto council; Chair-led committee; Consensus assembly; Adversarial panel; Nested collective.

For each model, classify: Expressible using existing Chord syntax; Supported by current runtime machinery; Achievable through bounded integration; Requiring a new semantic contract; Requiring new grammar; Governance-blocked; Outside MVP scope.

These models are assessment candidates, not authorised new cluster types.

### 7. Arbitration, Consensus and Veto

WS6-H04: Collective Decision Semantics

Zed SHALL distinguish: First-success selection; First-non-empty arbitration; Weighted aggregation; Majority voting; Supermajority voting; Unanimity; Consensus; Dissent preservation; Minority reporting; Veto; Abstention; Deadlock; Failed collective decision.

For each mechanism, establish: Existing implementation; Governing contract; Participant eligibility; Decision threshold; Authority of the decision-maker; Failure semantics; Result provenance; Replay behaviour.

Critical restriction: WS-4 QUORUM SHALL NOT be treated as equivalent to cognitive consensus without an accepted semantic determination. The existing consensus machinery and simpler cluster arbitration pathways must be independently assessed.

### 8. Cluster Membership and Identity

WS6-H05: Membership Contract

Zed SHALL investigate: Fixed membership; Dynamic membership; Delegated membership; Role-based membership; Weighted membership; Nested clusters; Participant eligibility; Member replacement; Member refusal; Member absence.

Required boundary: The assessment SHALL distinguish authored membership, runtime participant identity, provider identity, governance identity and collective identity. No synthetic identity may be assumed to satisfy authored identity requirements.

### 9. Existing Runtime Machinery Audit

WS6-H06: Implementation Reuse

Zed SHALL inspect the current: ClusterExecutor; Cognition orchestrator; Consensus engine; Weighting machinery; Arbiter implementations; PersonaExecutor integration; WS-4 parallel coordinator; WS-3 binding machinery; EMR journal and replay; Cluster governance and admission; Provenance and result materialisation.

Capability classifications: R1: Canonical-realised; R2: Component-realised; R3: Integration-only; R4: Contract gap; R5: New implementation; R6: Governance-blocked.

The assessment SHALL produce a minimum-delta implementation map. Existing machinery should be reused where it satisfies the accepted contracts.

### 10. Cluster Materialisation

WS6-H07: Collective Output Contract

Zed SHALL investigate whether a cluster can produce a structured collective result containing: Collective identity; Member contributions; Aggregated evidence; Decision procedure; Decision outcome; Dissent; Voting or weighting evidence; Veto status; Minority position; Governance status; Provenance; Replay attribution.

These are proposed fields for investigation, not an authorised new schema.

WS-5 reuse: The assessment SHALL determine whether existing persona materialisation can support collective outputs without introducing a second materialisation engine, a second WS-3 resolver, a cluster-specific binding namespace, or new provider transport semantics.

R-28: The registered cluster-multiplicity concern SHALL be included. Its existing ownership and OPEN status remain unchanged.

### 11. Collective Replay and Execution Memory

WS6-H08: Replay and Provenance

Zed SHALL determine whether accepted EMR mechanisms can preserve: Individual member outputs; Collective aggregation; Decision procedure; Dissent and veto evidence; Selected collective outcome; Governance admission; Original execution identity; Replay reuse.

Boundary: EMR-I and EMR-II-A support accepted-output journalling and same-process replay within their accepted contracts. No durable cross-restart replay, checkpointing or recovery capability may be inferred. ADR-0113 and ADR-0162 remain binding.

### 12. Governance and Standing Pauses

WS6-H09: Authority and Certified Surfaces

Zed SHALL review: Standing pause #1 (Cluster cognition and handoff); Standing pause #2 (Cluster activation and unfencing); Standing pause #5 (Consensus-before-arbitration); Standing pause #6 (Certified surfaces); Standing pause #7 (Deterministic-path preservation); Other applicable restrictions among the thirteen standing pauses.

The Executor SHALL identify which surfaces remain prohibited, which narrow exceptions would be necessary, whether existing cluster machinery can be reused without activation, which Authority decisions are prerequisites, and whether any implementation would violate the accepted pause boundaries. No standing pause is lifted by WS-6.0.

### 13. Proposed WS-6 Implementation Areas

The assessment SHALL evaluate the following proposed phase structure: WS6-A (Cluster identity, authoring carriage and canonical execution); WS6-B (Collective decision semantics, aggregation, arbitration, dissent and veto); WS6-C (Structured collective outputs, governance, replay and end-to-end conformance).

Zed SHALL determine whether these phases should remain separate, be combined, be reordered, be narrowed, or be deferred. No phase structure is ratified by this opening commission.

### 14. Minimum Implementation Delta

WS6-H10: Architecture Convergence

The Executor SHALL identify the smallest coherent implementation capable of demonstrating: A Chord-authored cluster executes its declared members, preserves their individual contributions, applies an accepted collective decision procedure and produces one attributable collective result.

The proposed implementation SHALL: Reuse existing PersonaExecutor machinery; Reuse accepted WS-4 coordination; Reuse WS-3 result binding; Reuse WS5-C structured materialisation; Reuse EMR accepted-output recording where applicable; Preserve governance admission; Preserve dissent and refusal; Preserve authored identity; Avoid duplicating existing consensus machinery.

Compare: Option A (Bounded delegation to existing cluster/cognition machinery); Option B (Composition over existing parallel-persona execution); Option C (New collective runtime integration); Option D (Defer unsupported collective models beyond MVP).

For each, identify scope, governance impact, acceptance evidence and regression risk.

### 15. WS-6.0 Acceptance Gates

WS6-0-G01: Historical cluster intent reconstructed.
WS6-0-G02: Governing Authority and ADR inventory complete.
WS6-0-G03: Existing cluster definitions inventoried.
WS6-0-G04: Persona/cluster/arbiter/chair/governance authority distinguished.
WS6-0-G05: Congregation and community models assessed.
WS6-0-G06: Arbitration, consensus, dissent and veto semantics reconciled.
WS6-0-G07: Membership and identity contracts assessed.
WS6-0-G08: Existing runtime machinery audited.
WS6-0-G09: Collective materialisation assessed.
WS6-0-G10: EMR and replay compatibility assessed.
WS6-0-G11: R-28 and future concerns reconciled.
WS6-0-G12: All thirteen standing pauses reviewed.
WS6-0-G13: Certified-surface schedule prepared.
WS6-0-G14: Minimum implementation delta established.
WS6-0-G15: Proposed WS6-A/B/C scope returned.
WS6-0-G16: Decision-ready Authority recommendation returned.

All sixteen gates SHALL be assessed individually. A PASS confirms that the assessment requirement is complete, not that the underlying collective capability is implemented.

### 16. Proposed Future Implementation Tests

The assessment SHALL prepare, but not execute as behavioural implementation, the following acceptance populations: CLU-01..CLU-06 (Cluster execution); COL-01..COL-08 (Collective cognition); MAT-01..MAT-06 (Collective materialisation); REP-01..REP-06 (Replay).

These are proposed future tests, not implementation authorisation.

### 17. Required Deliverables

WS6-0-D1: Historical Cluster Intent Reconstruction.
WS6-0-D2: Authority and ADR Inventory.
WS6-0-D3: Current Cluster Definition and Role Inventory.
WS6-0-D4: Collective Authority and Role Matrix.
WS6-0-D5: Institutional and Community Model Assessment.
WS6-0-D6: Consensus, Arbitration, Dissent and Veto Audit.
WS6-0-D7: Membership and Identity Contract.
WS6-0-D8: Existing Cluster Runtime and Cognition Machinery Audit.
WS6-0-D9: Collective Materialisation and Result Binding Assessment.
WS6-0-D10: EMR and Collective Replay Compatibility.
WS6-0-D11: R-28 and Future-Concern Reconciliation.
WS6-0-D12: Standing-Pause and Certified-Surface Assessment.
WS6-0-D13: Minimum Implementation Delta and Options Comparison.
WS6-0-D14: Proposed WS6-A/B/C Implementation Scope.
WS6-0-D15: Proposed Acceptance-Test Matrix.
WS6-0-D16: Authority Decision Briefing and Completion Recommendation.

### 18. Efficient Assessment Execution

The Authority directs Zed to use FM-M7 Fugue-Fast where governance permits. Preferred execution: complete the following as one bounded assessment cycle: Historical source inventory; Current architecture audit; Collective-authority analysis; Minimum-delta assessment; Proposed acceptance tests; Governance and preservation review; Consolidated evidence recording; Authority return.

Intermediate Authority returns are required only where a stop condition is triggered. No full unit regression is required for a read-only assessment unless an unexplained discrepancy makes it necessary.

### 19. Stop Conditions

Zed SHALL stop and return if: Historical Authority instruments conflict materially; Original cluster intent cannot be reconstructed without speculation; Existing governance assigns incompatible authority to cluster roles; A standing pause prohibits the proposed assessment activity; Cluster implementation is necessary to complete the assessment; A new record class or working surface is required; A protected runtime surface requires modification; An existing future concern must be reassigned; Cluster consensus cannot be distinguished from arbitration; Historical evidence would require retrospective rewriting; A proposed implementation requires unauthorised cluster activation; The assessment would implicitly open WS6-A/B/C.

The Executor SHALL return the smallest corrective Authority decision.

### 20. Recording Direction

Zed SHALL: Record this commission verbatim in programme history; Mark WS-6 OPEN FOR HISTORICAL ASSESSMENT AND PLANNING ONLY; Record WS-6.0 as the active assessment phase; Preserve WS-5 and EMR closure records; Record repository HEAD and working-tree state; Verify the accepted XM8 baseline; Produce WS6-0-D1..D16; Cite substantial evidence by exact path and stable locator; Append the assessment milestones to the tranche session log; Update active-tranche Working State additively; Preserve R-28 and all existing concerns; Preserve all thirteen standing pauses; Leave WS-7 unopened; Make no behavioural implementation; Make no remote Git push.

No new .fugue/work/ population is authorised by default.

### 21. Final Authority Direction

D-1: WS-6 is OPENED FOR HISTORICAL ASSESSMENT AND PLANNING UPON ISSUE.
D-2: WS-6.0 is the MANDATORY FIRST PHASE.
D-3: Historical cluster intent reconstruction is REQUIRED.
D-4: Collective authority, arbitration, voting, dissent and veto semantics SHALL be ASSESSED BEFORE IMPLEMENTATION.
D-5: Existing WS-1/3/4/5 and EMR machinery SHALL be evaluated for reuse.
D-6: R-28 cluster multiplicity SHALL be included in the assessment.
D-7: Minimum implementation delta SHALL be established.
D-8: WS6-A/B/C remain PROPOSED, NOT OPENED.
D-9: All thirteen standing pauses remain IN FORCE.
D-10: No cluster behavioural implementation or certified-surface modification is authorised.
D-11: XM8 preservation remains binding.
D-12: WS-5 and EMR remain CLOSED.
D-13: WS-7 remains UNOPENED.
D-14: No remote push or publication is authorised.

Sign-off:

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01
Classification: READ-ONLY WS-6 OPENING AND WS-6.0 HISTORICAL ASSESSMENT
WS-6: OPEN FOR ASSESSMENT UPON ISSUE
WS6-A/B/C: NOT OPENED
Implementation authority: NONE
XM8: PROTECTED
WS-7: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Commission.

---

## Filing note (additive Executor record)

- **Filed verbatim** at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01.md` on receipt, 2026-12-16.
- **Repository state at filing**: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` ("Add docs-import skill (DOCS-IMPORT-SKILL-01)"); working tree = accepted EMR-II-A estate (uncommitted, preserved unchanged); no commits, no remote push.
- **XM8 baseline verified at filing**: manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`, membership 398 — matches the accepted EMR final closure record. No manifest modification authorised or performed.
- **Predecessors preserved unchanged**: WS-1, WS-3, WS-4, WS-5 (ACCEPTED AND CLOSED), EMR (ACCEPTED AND CLOSED WITH FOUR CARRIED QUALIFICATIONS, Q1..Q4 preserved). WS-7 remains UNOPENED.
- **WS-6 opening effect recorded (D-1, D-2)**: WS-6 OPEN FOR HISTORICAL ASSESSMENT AND PLANNING ONLY; WS-6.0 the mandatory first phase; implementation authority NONE; no cluster activation/unfencing; no consensus implementation; no grammar/parser/certified-surface/XM8 modification; all thirteen standing pauses IN FORCE; pauses #1 and #2 require explicit adjudication before any cluster behavioural implementation.
- **R-28 preserved** with its existing ownership and OPEN status (§10).
- **Assessment executed** as one consolidated FM-M7 Fugue-Fast read-only cycle; evidence at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6-0-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-EVIDENCE-01.md` (WS6-0-D1..D16; gates WS6-0-G01..G16). Read-only: zero runtime, grammar, parser, certified-surface or XM8 modification.
