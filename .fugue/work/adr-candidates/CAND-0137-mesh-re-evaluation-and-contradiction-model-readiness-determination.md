# CAND-0137 Readiness Determination — Mesh Re-Evaluation and Contradiction Model

**Candidate:** CAND-0137 — Mesh Re-Evaluation and Contradiction Model
(`.fugue/work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model.md`)
**Determination date:** 2026-11-12
**Determining role:** Readiness Authority Review (ECOS-F method)
**Path used:** Path A — quality only. **No DECOR Assessment Present.**
**Commissioning basis:** CAND-0137 Readiness Determination Commission
(authority act, 2026-11-12) under the serial commissioning process
established by Register Reconciliation Act 2026-01, exercised through
ADR-0129 (Distributed Discovery Model), ADR-0130 (Federated Discovery
Exchange Model) and ADR-0131 (Discovery Analytics Model).

## Inputs Consumed

```text
Candidate             .fugue/work/adr-candidates/
                      CAND-0137-mesh-re-evaluation-and-contradiction-model.md
                      (read in full, including the post-remediation text;
                      the remediated text is the text of record;
                      Determinations 1–12; 12 determinations answering
                      commission questions CQ-01…CQ-08 within authority
                      boundaries AB-01…AB-06; five-outcome taxonomy with
                      outcome discipline; contradiction-as-relationship
                      representation; closed trigger and negative trigger
                      sets; three distinct conflict surfaces; cross-mesh
                      binding points; successor contracts for
                      CAND-0139/0140/0143/0144/0145 and DF-A/B/C;
                      F10-OQ3 recorded Deferred/Unassigned)

Quality Review        .fugue/work/adr-candidates/
                      CAND-0137-mesh-re-evaluation-and-contradiction-model-quality-review.md
                      (48/50 PASS — Strong ADR; DR-01 PASS; no
                      anti-pattern instances AP-01…AP-10; no Critical
                      findings; no Major findings; three Minor findings
                      F-1…F-3, all remediated during authoring with the
                      remediation record appended to the sidecar; no
                      outstanding remediation; Observations O-1…O-3
                      recorded; effective recommendation READY)

Remediation Record    appended to the quality sidecar (2026-11-12):
                      F-1 Outcome Discipline paragraph inserted in
                      Determination 4 (exactly-one-terminal-outcome,
                      at-least-one guarantee, epistemic/process split,
                      passes ≠ outcomes, side-effect co-occurrence rule);
                      F-2 Understanding Review pass row amended to
                      "identifies and requests, never performs
                      interpretation"; F-3 ordinary-ingestion negative
                      trigger row added anchoring the boundary to
                      Determination 1. All three verified as landed in
                      the candidate text during this readiness review
                      (see RD-04 and RD-08)

Register Reconciliation
                      Register Reconciliation Act 2026-01 (ECOS-F
                      Architecture Authority) — CAND-0137 recorded in
                      the Discovery family (Determination 6) and
                      confirmed as the next architectural commission
                      under serial commissioning (Determination 8),
                      with mandatory consumed inputs ADR-0118, ADR-0123,
                      ADR-0126, ADR-0127, ADR-0128, CAND-0134 and
                      CAND-0135, and no commissioning dependency on
                      DF-A/DF-B/DF-C provided the displaced concerns
                      are treated as independent distributed-fabric
                      work (ECOS-F-01 CAND-0137 entry, verified)

Ratified baseline     docs/adr/ADR-0115 … ADR-0131 (consumed by
                      reference; ADR-0129, ADR-0130 and ADR-0131
                      treated as ratified doctrine per the
                      commissioning direction; the CAND-0134 and
                      CAND-0135 register dependencies of the Act are
                      now consumed as ratified ADR-0129 and ADR-0130)

Source references     F:10 §F:10.6–F:10.8 (distributed-fabric-model.md),
                      F:11 §F:11.10 (knowledge-exchange-model.md),
                      F:5 §F:5.9 (engram-model.md), F:7
                      (governance-model.md), F:3 §11
                      (knowledge-foundations.md) — all verified as
                      labelled unratified corpus, consumed by
                      reference, never ratified or redefined by the
                      candidate
```

## Readiness Findings

### RD-01 Architectural Integrity

The candidate preserves every consumed doctrine without redefinition:
ADR-0115 through ADR-0131. Verified in particular against the
boundary-preservation record (Determination 12) and the determination
text:

```text
Knowledge Identity     contradiction occurs against Assertions
                       (ADR-0116); Assertions remain canonical and
                       immutable in content; all change travels the
                       ratified assertion lifecycle; no deletion
                       outcome exists
Relationship Identity  contradictions are typed relationship state
                       under ADR-0118/0119; no new state machine, no
                       new relationship type, no new storage
                       discipline; Registry owns predicate meaning;
                       the two challenge surfaces remain distinct
Understanding Identity understanding performs interpretation;
                       re-evaluation performs reassessment and never
                       becomes Understanding (ADR-0123; AB-02);
                       engram mutation and reconstitution follow the
                       ratified ADR-0122/0123 disciplines
Governance Identity    Governance = Authority Fabric unchanged;
                       re-evaluation exercises no instrument and
                       holds no authority class; the Challenge
                       workflow remains governance's (Determination 10)
Discovery Identity     Discovery = Candidate Knowledge Construction
                       unchanged; eight goal types, pipeline, provenance
                       classes consumed unchanged; re-evaluation
                       originates Discovery Requests only through the
                       ratified pipeline (Determination 6)
Analytics Identity     analytics observes and never defines (ADR-0131);
                       no re-evaluation semantics derive from analytics
                       products; DA-FC1 prohibition stands (Determination 11)
```

Mesh Re-Evaluation, Contradiction, Challenge and Resolution are
correctly bounded and internally coherent: re-evaluation is an
event-driven capability with an explicit outcome taxonomy; contradiction
is recorded epistemic conflict between accepted positions (the
ADR-0118 condition alone); challenge is doubt short of asserted
conflict routed through the ratified challenge disciplines; resolution
occurs only through supersession, refinement, governed review or
enrichment lineage — never deletion. No boundary breach and no
architectural contradiction was found.

**Result: PASS**

### RD-02 Concern Closure

The re-evaluation and contradiction semantics deferred to this record
are explicitly claimed, owned and resolved:

```text
ADR-0118   contradiction as recorded relationship state and the mesh
           re-evaluation processes as legitimate challengers — consumed
           and extended to mesh scope without redefinition (Determination 2)
ADR-0119   epistemic type semantics consumed verbatim in substance;
           the Provisional contradiction type-list disposition is
           discharged: the ratified participation set is exactly the
           ADR-0119 canonical set, with extension routed to
           Registry-owned vocabulary governance via MC-FC1
           (Determination 3)
ADR-0123   event-driven triggers and engram review participation
           consumed per the ADR-0123 Follow-On F-3 contract;
           understanding outcomes remain understanding's (Determination 9)
ADR-0126   the re-evaluation consumer posture and discovery-origination
           contract consumed; no ninth goal type (Determination 6)
ADR-0129   distributed execution boundaries consumed; re-evaluation
           runs within partitioning, never through a parallel model
           (Determination 8)
ADR-0130   the three F:11.10 binding points (Observation, Import,
           Authority) consumed with the behaviour behind them defined
           herein — exactly the contract ADR-0130 left open (Determination 8)
```

No ownership ambiguity remains. Every routed obligation is either
claimed and resolved herein or explicitly recorded as deferred with a
class and owner (Determination 12; RD-09). No routed concern is
silently absorbed.

**Result: PASS**

### RD-03 Re-Evaluation Identity

The identity is correctly established at architectural grade:

```text
Mesh Re-Evaluation  =  Event-Driven Knowledge Reassessment Capability
                       With An Explicit Outcome Taxonomy
```

Purpose, scope, ownership and responsibilities are established: a
first-class fabric capability executed within the ADR-0115 stewardship
boundaries (services record, governance owns policy, understanding owns
interpretation), with the deployment model explicitly excluded as
F10-OQ3. The seven-negation model is complete, stable and verified
coherent:

```text
not Conflict Resolution   no winner determined, no record deleted
                          (OC-1 rejected; F:10.6)
not Governance            no ADR-0124 authority class or instrument
                          exercised (Determination 10)
not Discovery             not a goal type, pipeline stage or discovery
                          outcome; originates requests only through the
                          ratified pipeline (Determination 6)
not Understanding         consumes and triggers, never becomes or
                          interprets (Determination 9)
not Analytics             observed, never defined (Determination 11)
not Ranking Input         re-evaluation events are never novelty or
                          popularity events; no tenth surface
                          (Determination 6; ADR-0128)
not Acceptance            no outcome assigns, changes or transfers
                          acceptance (Determination 10; ADR-0130
                          Authority point)
```

Each negation is anchored to a determination and a ratified instrument;
no hidden responsibility leakage exists. Suitable for downstream
consumption.

**Result: PASS**

### RD-04 Trigger And Outcome Discipline

Primary readiness focus — re-verified directly against the remediated
text. The F-1 remediation is verified landed: the Outcome Discipline
paragraph is present in Determination 4 between the taxonomy block and
the no-deletion paragraph, and all six required disciplines hold:

```text
Exactly One Terminal Outcome       each reassessed unit receives exactly
                                   one terminal outcome class
At Least One Outcome               no execution reaches none; an
                                   interrupted execution records as
                                   incomplete (Determination 8), never
                                   outcome-less
Terminal Outcome Exclusivity       the taxonomy is closed and terminal-
                                   outcome exclusive
Passes ≠ Outcomes                  the four review passes are not
                                   outcomes; their recorded effects
                                   (engram marks, escalations, challenge
                                   records) are side-effects accompanying
                                   the unit's terminal outcome
Epistemic / Process Separation     Accepted, Enriched and Contradictory
                                   classify the knowledge result;
                                   Governance Review and Understanding
                                   Review record onward handover and
                                   decide nothing
Side-Effect Co-Occurrence          a Contradictory outcome with
Discipline                         understanding consequences records
                                   them through the Understanding
                                   Review pass and, where triggered,
                                   new Understanding Events; the
                                   terminal outcome remains
                                   Contradictory — side-effects
                                   accompany, never multiply
```

The trigger set is complete and sufficient for the capability's purpose
(assimilation of reconnected, imported, submitted and challenged
knowledge): Import (including through exchange — the exchange boundary
never offers a bypass), Node Reconnection (membership mechanics owned
by DF-A/DF-B, consumed not defined), Explicit Submission (through the
ratified ADR-0117 challenger list, subject to governance policy),
Governance Initiation (governance initiates, re-evaluation executes,
never decides), Understanding Events (event-driven per the ADR-0123
contract). No missing trigger was identified at readiness: observation
remains deliberately non-triggering, elapsed-time scheduling is policy
(MC-FC2), and locally originated knowledge follows the ratified
acceptance path.

The closed negative trigger set is verified valid, and the F-3
remediation is verified landed — the ordinary-ingestion row is present
and anchors the boundary to Determination 1:

```text
Discovery Observation   observing imports nothing (ADR-0130
                        Observation point; M-4)
Analytics Observation   no semantics derive from analytics products
                        (ADR-0131; Determination 11)
Ranking Position        an ordering fact carrying no re-evaluation
                        semantics (ADR-0128)
Elapsed Time Alone      decay belongs to the ratified decay disciplines;
                        time is a review-policy input, never an
                        autonomous trigger
Ordinary Ingestion      locally created knowledge follows the
                        ADR-0116/0117 acceptance discipline — mesh
                        re-evaluation is the assimilation discipline,
                        not the acceptance path
```

The F-2 remediation is also verified landed (see RD-08): the
Understanding Review pass "identifies and requests, never performs
interpretation". Trigger and negative set read together form a closed
trigger discipline, as the quality review directed (IR-3 discharged).
No unresolved trigger or outcome ambiguity remains.

**Result: PASS**

### RD-05 Contradiction Lifecycle

Creation, coexistence, resolution and retirement are fully specified
(Determination 5):

```text
Creation       only on the ADR-0118 condition via the relationship
               review pass, on Determination 4 triggers; creation is a
               stewardship act — the service records and proposes,
               governance determines acceptance
Coexistence    both conflicting assertions remain in the fabric with
               their own status, confidence and provenance; the
               contradiction relationship is visible, traversable and
               governed — never a hidden annotation
Resolution     exactly four ratified paths — supersession lineage
               (`supersedes`), refinement lineage (`refines`), governed
               ADR-0117 review (Status Maintained / Demoted / Split /
               Archived / Further Investigation Required), and
               enrichment (`supports` / `corroborates` plus confidence
               evolution)
Retirement     through the ADR-0118 lifecycle (Superseded / Archived /
               Expired) with ratified decay; retirement never mutates
               participating Assertions' status
```

The immutability posture is correct: Assertions are immutable in
content; contradiction relationships are mutable lifecycle artefacts;
history is preserved through status history and relationship lineage.
Verified preserved:

```text
No Direct Demotion                    contradiction is evidence for
                                      review, never demotion; retirement
                                      of the relationship never mutates
                                      assertion status
No Silent Deletion                    retirement, resolution and
                                      supersession are recorded lineage
                                      events; nothing is silently erased
No Hidden Resolution                  resolution occurs only through the
                                      four ratified paths
No Status Mutation Outside Governance status changes travel only through
                                      the governed status-evolution
                                      discipline (ADR-0117)
```

**Result: PASS**

### RD-06 Discovery And Ranking Participation

Consistency with ADR-0126, ADR-0128 and ADR-0129 verified (Determination 6):

```text
No Ninth Goal Type        re-evaluation-originated requests use the
                          eight ratified goal types
No New Pipeline Stage     re-evaluation is never a pipeline stage;
                          discovery output may inform which units an
                          execution examines and never constitutes an
                          outcome, finding or authority
No New Ranking Surface    contradiction participation reaches ranking
                          only through the nine ratified read-only input
                          surfaces (relationship strength, confidence,
                          authority and the rest); no tenth surface
                          exists; re-evaluation events are never novelty
                          or popularity events
No Discovery Verdicts     discovery results are candidate knowledge
                          states and never contradiction findings,
                          re-evaluation verdicts or governance acts
```

Contradiction participation remains bounded to ratified relationship
behaviour: contradiction relationships are traversable as
relationships, may appear in candidate sets through ratified traversal,
match and collection semantics, and contribute to provenance
explanation exactly as any other relationship does. Observation of
contradiction records through discovery triggers nothing. Visibility is
never widened and no filter stage is weakened.

**Result: PASS**

### RD-07 Cross-Mesh Behaviour

Consistency with ADR-0130 verified (Determination 8). The three
F:11.10 binding points are faithfully consumed with the behaviour
behind them defined:

```text
Observation   observing a remote candidate imports nothing and
              triggers nothing — no contradiction assessment occurs by
              virtue of observation
Import        separately imported knowledge enters the local
              re-evaluation pipeline under the outcome taxonomy,
              contradiction-as-relationship semantics and coexistence
              posture defined herein; exchange never offers a bypass
Authority     no re-evaluation input carries authority — source-side
              confidence, governance classification and acceptance
              state are provenance weighed locally; local instruments
              decide local outcomes
```

The locality discipline is verified authoritative:

```text
Knowledge Crosses      knowledge artefacts, relationships (including
                       contradiction relationships as ratified
                       relationship state) and provenance — always
                       through ADR-0130 exchange semantics, always
                       subject to XB-1…XB-6
Verdicts Stay Local    exchange responses never carry re-evaluation
                       verdicts or contradiction findings as authority
Trust Stays Local      no trust transfer; no trust posture excuses
                       knowledge from local re-evaluation
Acceptance Stays Local no acceptance transfer; imported acceptance
                       state is provenance, never acceptance
Authority Stays Local  no outcome transfers, inherits or federates
                       authority
```

A mesh becomes aware of another mesh's contradiction state only by
obtaining the underlying knowledge and reassessing locally; any future
cross-lattice contradiction observability is routed to MC-FC3, not
silently added. Recovery posture is contract-grade: interrupted
executions degrade or suspend per ADR-0129, never silently dropping or
fabricating an outcome, never resuming in a way that bypasses review.

**Result: PASS**

### RD-08 Governance, Understanding And Analytics Boundaries

All three boundaries verified preserved in the remediated text:

```text
Governance Boundary      Contradiction → Evidence → Review, never
                         Contradiction → Decision. Re-evaluation
                         consumes the Challenge instrument's policy
                         read-only and produces challenges, escalations
                         and review inputs — it holds none of the six
                         authority classes, exercises none of the four
                         instruments, and appears on the legitimate
                         challenger list and nowhere else in governance
                         standing (Determination 10)

Understanding Boundary   Consumes Understanding; May Trigger
                         Understanding; Never Performs Interpretation.
                         The F-2 remediation is verified landed in the
                         Understanding Review pass row. Engram-level
                         conflict, Relationship Contradiction and
                         Assertion Conflict remain three distinct
                         surfaces at three distinct layers, never
                         merged; re-evaluation never mutates engram
                         source knowledge (Determination 9)

Analytics Boundary       Observes; Never Defines; No DA-FC1 Leakage;
                         No Analytics-Derived Semantics. Re-evaluation
                         events, outcome classes and contradiction
                         formation are observable through ratified
                         surfaces; no observation record or aggregate
                         may become a contradiction trigger, re-
                         evaluation input, governance input or ranking
                         input; re-evaluation produces no analytics
                         records — the two record families remain
                         distinct (Determination 11)
```

No authority, interpretation or analytics leakage remains. The
candidate produces no decisions, no authority, no permissions and no
governance outcomes; where AI-assisted behaviour appears, the
ADR-0131-carried posture holds (AI may recommend, acts only where
explicitly authorised) and the authorisation gates belong to
CAND-0145.

**Result: PASS**

### RD-09 Open Questions And Future Concerns

Every disposition in Determination 12 carries an explicit class and
owner; none is silently resolved:

```text
F10-OQ3   Deferred (Unassigned)   deployment model — verified
                                  remaining Deferred and Unassigned
                                  exactly as directed by Register
                                  Reconciliation Act 2026-01
                                  Determination 4; not resolved, no
                                  deployment model assumed, no venue
                                  named; only the architectural floor
                                  is stated, with the explicit rule
                                  that no successor may treat the
                                  floor as a deployment decision
MC-FC1    Deferred (new)         contradiction relationship-type
                                  extension — Registry-owned via
                                  ADR-0119 vocabulary governance, with
                                  an explicit amendment path to this
                                  record; the ratified participation
                                  set stands until then
MC-FC2    Deferred (new)         trigger and review-scheduling policy
                                  internals — operational track
                                  (CAND-0144 durability envelope;
                                  CAND-0145 where AI-assisted); this
                                  record ratifies the trigger set and
                                  pass set only
MC-FC3    Deferred (new)         cross-lattice contradiction
                                  observability — unowned, claimable
                                  against the ADR-0131 analytics
                                  model; until claimed, meshes know
                                  each other's contradiction state
                                  only by locally reassessing obtained
                                  knowledge
```

No hidden venue assignment and no ownership drift. Inherited
dispositions (F9-OQ1…OQ5, F9-FC1…FC8) are consumed unchanged — this
record claims none of them and re-dispositions nothing. The quality
review's IR-4 readiness check is hereby discharged: F10-OQ3 remains
Deferred/Unassigned in the remediated text, and no successor contract
implies a deployment decision — the DF-A/B/C contract explicitly
records that the DF cluster is not a hidden prerequisite.

**Result: PASS**

### RD-10 Promotion Suitability

Quality and readiness posture:

```text
Quality Review          48/50 PASS (Strong ADR)
DR-01                   PASS
Anti-Patterns           none (AP-01…AP-10 clean)
Critical Findings       none
Major Findings          none
Minor Findings          F-1, F-2, F-3 — all remediated during
                        authoring, all verified landed in the
                        remediated text during this review
Outstanding Remediation none
Dependencies Satisfied  ADR-0115…ADR-0131 ratified and consumed
                        unchanged; the Act's CAND-0134/CAND-0135
                        dependencies are now ratified doctrine
                        (ADR-0129/0130); no commissioning dependency
                        on DF-A/DF-B/DF-C (explicitly not a hidden
                        prerequisite)
Successor Contracts     sufficient and non-overlapping for CAND-0139
                        (visibility classification fixed, policy
                        mechanics owned by CAND-0139), CAND-0140 (no
                        authority standing consumed), CAND-0143
                        (persistence of event/outcome records with
                        full lineage; recovery never bypasses review),
                        CAND-0144 (durability envelope; retry/resume
                        never relaxes the trigger set or fabricates
                        outcomes), CAND-0145 (knowledge-health metrics
                        boundary record) and DF-A/B/C (membership,
                        placement and locality consumed, never defined)
```

Register integrity verified: ECOS-F-01 records CAND-0137 in the
Discovery family as the next architectural commission under serial
commissioning, with the mandatory consumed inputs verified consumed;
ECOS-F-02 cluster assignment, ECOS-F-03 dependency graph and ECOS-F-04
serial-commissioning backlog all stand reconciled by Register
Reconciliation Act 2026-01.

Promotion suitability: **ADR-0132 is the next free corpus identifier**
(ADR-0131 is the highest ratified; no ADR-0132 exists in `docs/adr/`);
no numbering conflict exists. Category C criteria are met:
architecture sound, quality passed, readiness passed, dependencies
satisfied, no blocking findings.

**Result: SUITABLE**

## Readiness Summary

```text
Architectural Integrity                       PASS
Concern Closure                               PASS
Re-Evaluation Identity (Seven Negations)      PASS
Trigger And Outcome Discipline                PASS
Contradiction Lifecycle                       PASS
Discovery And Ranking Participation           PASS
Cross-Mesh Behaviour                          PASS
Governance / Understanding / Analytics        PASS
Open Questions And Future Concerns            PASS
Promotion Suitability                         SUITABLE
```

The candidate demonstrates architectural completeness, quality
sufficiency, corpus consistency and disposition readiness. No Critical
findings remain. No Major findings remain. No outstanding remediation
remains. No register reconciliation dependency remains.

## Determination

**READINESS STATUS: READY.**

The candidate is hereby advanced to the next lifecycle stage —
**Authority Disposition** — and may now be considered for ratification
and promotion as **ADR-0132 — Mesh Re-Evaluation and Contradiction
Model**, subject to external authority and the established
corpus-numbering policy. On ratification, the re-evaluation and
contradiction semantics routed by ADR-0118, ADR-0119, ADR-0123,
ADR-0126, ADR-0129 and ADR-0130 are established as ratified corpus
doctrine, and the five-outcome taxonomy with its outcome discipline
becomes the authoritative re-evaluation model of the fabric.

Carried observations for the disposition and successor commissions
(non-blocking):

```text
O-1  `derived_from` remains the weakest-evidenced member of the
     Determination 3 participation set (lineage adjacency rather than
     contradiction semantics per se); the inclusion is architecturally
     justified and correctly bounded by MC-FC1's Registry-routed
     extension discipline. Record as a monitoring item at disposition.
O-2  The Governance Initiation trigger's canonical exemplars are policy
     detail correctly left to governance policy; the trigger boundary
     itself is sound. No action required.
O-3  The Node Reconnection trigger depends on membership and lease
     semantics owned by DF-B — correctly consumed and never defined,
     explicitly declared not a hidden prerequisite. Record as a
     monitoring item for the DF-B commission at disposition.
```

Carried improvement dispositions: IR-1 (the Outcome Discipline
paragraph carries forward unchanged through disposition; any future
amendment to the outcome taxonomy must amend it in the same act), IR-2
(the Understanding Review non-interpretation clause is retained
verbatim and should be consumed by CAND-0139 and understanding-adjacent
successors), IR-3 (discharged — the closed trigger discipline was
verified as trigger set plus negative set read together), IR-4
(discharged at RD-09), IR-5 (O-1 and O-3 shall be recorded as
monitoring items in the disposition record; neither affects
ratification suitability).

Readiness determination is complete. Authority disposition remains the
next stage's responsibility.
