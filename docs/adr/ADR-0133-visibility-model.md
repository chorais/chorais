CAND-0139
Visibility Model

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Visibility Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0131 (Discovery Analytics Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model)
 Blocks: None (authorises CAND-0140, CAND-0143, CAND-0144, CAND-0145, the distributed-fabric successor contracts DF-A/DF-B/DF-C and all future access mechanisms, which evaluate visibility under this model)
 Source Candidate: .fugue/work/adr-candidates/CAND-0139-visibility-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0133 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0133 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0133; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; Visibility ratified as a first-class cross-cutting architectural concern of the ECOS-F corpus — the governed determination of what may be seen — with the three-layer taxonomy ratified: authority consumed unchanged from ADR-0124 (the Visibility instrument's authority remains governance's alone and this record authors its behavioural mechanics only); classification through the owning-ADR class sets preserved closed — the ADR-0127 snapshot Visibility Classes including the reserved Mesh class, artefact-level visibility classification recorded as governance metadata, collection-derived visibility per ADR-0125/ADR-0126, and source-enforced visibility per XB-1 — with static, inherited and composed ratified as behavioural forms of classification and not new visibility classes; the seven-negation identity ratified and structurally enforced throughout (Not Authority, Not Governance, Not An Artefact Class, Not A Pipeline Stage, Not Trust, Not Acceptance, Not A Permission Mechanism); the evaluation discipline ratified — classification recorded as governance metadata never artefact content, evaluation at access under the current governance state, the outcome never cached past its event, and the input/outcome distinction ratified (inputs persist as governance records, outcomes bind to a single access event, per ADR-0129 R-2); the exhaustive access list ratified complete — discovery, delivery, consumption, exchange, distribution and direct access — with no unratified sixth access path, requester-relative evaluation and no node-local visibility semantics; propagation and composition ratified as monotonic narrowing with transitivity — union within one governance authority's admission decision (the ADR-0126 multi-collection instance), intersection across authorities (XB-2) and intersection across sources (the ADR-0131 V-A…V-D instance) ratified as three instances of one common structure, each consumed verbatim, with no fourth regime, the ratified asymmetry explained and not altered, no visibility widening, no visibility rescue, and composition ratified as a visibility event; failure behaviour ratified uniformly fail-closed across missing, ambiguous, contradictory and unevaluable visibility states — contradictory visibility signals resolving as the intersection of the admitting signals with no cross-discipline resolution ordering, and Unavailable ≠ Denied preserved per ADR-0130; the derived-artefact discipline ratified across collections, context snapshots, materialised discovery, analytics records, exchange records and re-evaluation records (contradiction relationships, review states, outcome records) with no observational, operational or governance exemption; cross-mesh visibility ratified as ADR-0130 consumed unchanged — source-enforced visibility (XB-1), intersection admission (XB-2), fail-closed denial (XB-3), authority and trust preservation — with the Mesh snapshot Visibility Class NOT activated (CAND-0135-NQ2 intact); the mechanics/authority separation ratified as permanent and structural — policy expression, decision recording, audit, snapshot-sharing authorisation and subscription audit tiers are visibility mechanics terminating in governance-owned authority acts (F7-OQ3 untouched), never authority, governance decisions, permission systems or trust assignments; the routed visibility-mechanics ownership from ADR-0126, ADR-0127, ADR-0128, ADR-0129, ADR-0131 and ADR-0132 formally closed by this record; successor contracts ratified — CAND-0140 trust independence (trust never substitutes for visibility evaluation and never widens reach), CAND-0143 recovery never widens visibility, CAND-0144 fail-closed operational bounds with the O-3 volume-governance coordination, CAND-0145 knowledge-health metrics with no visibility exemption, and DF-A/DF-B/DF-C placement neutrality (no semantic of this record depends on a DF-cluster decision); open items preserved — F11-OQ2 jointly owned with CAND-0140 (this record authors the visibility-evaluation side only; the provenance rules remain jointly open), F11-OQ3/OQ4/OQ5/OQ7 Standing, Owned, Not Discharged exactly as recorded by ADR-0130 Determination 10, CAND-0135-NQ1 and CAND-0135-NQ2 amendment paths intact, DA-FC1 standing, F9-FC5 resolved by ADR-0131; monitoring items recorded at disposition — O-1 register title/family update with the routed-venue label mapping for pre-reconciliation ECOS-F-01/ECOS-F-02 references to "CAND-0139 (Knowledge Exchange Modes and Agreements)", O-2 CAND-0144 input/outcome caching direction, O-3 ADR-0124 class-set amendment venue under F7-OQ3, O-4 F11-OQ3/OQ4/OQ5/OQ7 ownership reconciliation; no promotion-time editorial application of architectural substance; F:7, F:8, F:9 and F:11 remain unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0139-visibility-model-quality-review.md` (quality assessment: 48/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical findings; no Major findings; three Minor findings F-1 (input/outcome caching distinction in Determination 3), F-2 (transitive narrowing made explicit in Determination 4) and F-3 (the most-restrictive-resolution rule defined in Determination 9) — all remediated during authoring with the remediation record appended to the sidecar and verified landed in the candidate text; no outstanding remediation; Observations O-1…O-5 recorded; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0139-visibility-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-10 all PASS/SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0133 confirmed as the next free corpus identifier with ADR-0132 the highest ratified; all remediations verified landed; F11-OQ3/OQ4/OQ5/OQ7 verified Standing/Owned/Not Discharged; routed-venue label mapping recorded for pre-reconciliation ECOS-F-01/ECOS-F-02 references to "CAND-0139 (Knowledge Exchange Modes and Agreements)"; carried observations O-1…O-4)
    - ECOS-F Wave 9 Phase 1 Commission — CAND-0139 Visibility Model (ECOS-F Architecture Authority, 2026-11-12) — authorising commission; the authority act for this authoring under serial commissioning. Establishes the authoritative model for Visibility Classification, Visibility Evaluation, Visibility Propagation, Visibility Composition, Visibility Boundaries, Cross-Mesh Visibility, Discovery Visibility, Analytics Visibility, Contradiction Visibility and Governed Access throughout the ECOS-F architecture; directs commission questions CQ-01…CQ-10, authority boundaries AB-01…AB-06, explicit non-goals (trust models CAND-0140; persistence CAND-0143; operational durability CAND-0144; knowledge health CAND-0145; DF-A/DF-B/DF-C; no new goal types, ranking surfaces, governance instruments, authority classes or exchange semantics), and target ratification identifier ADR-0133
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map for all subsequent ADRs; visibility acquires no canonical-definition, stewardship or acceptance authority herein)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge with canonical identity, lifecycle, authority and immutability rules; One Assertion, Many Interpretations; visibility classification is governance metadata about access to knowledge, never knowledge content, and never mutates an Assertion)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines independent of visibility; a visibility denial is not a status signal and a status signal is not a visibility rule)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; linkage is service-mediated and never embedded; relationship traversal is constrained by visibility at every step; visibility classification never redefines relationship identity or lifecycle)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; visibility never interprets predicate meaning; epistemic classification and visibility classification are independent disciplines)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative; no visibility storage, indexing or evaluation technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; perspective preferences remain filters and provenance; visibility is evaluated under the requester's governance context, never under interpretation preferences standing in for governance)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; engram visibility obeys the same governed classification and evaluation as every governed artefact; no engram observational exemption)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; Understanding Event execution is not Governance; visibility governs access to understanding inputs and outputs as governed artefacts; interpretation never substitutes for visibility evaluation)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Governance owns Trust, Authority, Visibility, Policies, Promotion and Challenge and answers "what is permitted?"; six authority classes (Acceptance, Review, Approval, Escalation, Replay, Evolution) exercised through four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis — Ownership/Stewardship/Visibility are independent axes and no axis implies another (F:7.3); Governance determines visibility and never creates artefacts; Admissibility ≠ Acceptance; authority is role-based, attribution identity-based (F:7.4); four-tier audit taxonomy (No Audit, Basic Audit, Governed Audit, Regulated Audit) with policy-driven tier selection; formal RBAC, permission matrices and delegation policy mechanics deferred to the GOV programme (F7-OQ3); the Visibility instrument's authority is consumed unchanged — this candidate authors its behavioural mechanics only)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collection visibility is a pre-understanding filter operating before Understanding, Discovery and Traversal (Determination 9); collections are optional accelerators, never mandatory boundaries — visibility, not collection existence, defines reachability; collection holding never confers artefact visibility)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input, canonical, non-reorderable, monotonic narrowing, fail-closed; the Governance Filter evaluates the requester's visibility context against the ADR-0124 Visibility instrument before any discovery execution and discovery cannot self-authorise; multi-collection visibility enforcement semantics — scope intersects, visibility unions, denial fails closed — ratified as enforcement consumption, with policy mechanics owned by ADR-0124 and CAND-0139; constraint propagation through traversal — a traversal step cannot reach through a relationship into an artefact the governance filter excludes; visibility never widened downstream; materialisation policies (Transient/Session/Persisted/Collection) consumed unchanged; Filter Trail provenance class records filter decisions; five provenance classes preserved)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; six-class context family; immutable-state discipline; four snapshot Visibility Classes ratified (Private, Shared, Collection, Mesh reserved) under the governing principle that a snapshot shares the journey, not the knowledge, with fail-closed resumption under the resumer's own visibility (F9-OQ5 resolved); the four classes are enforcement-side; CAND-0139 authors the policy mechanics — sharing authorisation, approval, audit; the Mesh class remains reserved and inactive (CAND-0135-NQ2))
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets with the six negations, the nine read-only input surfaces and the no-tenth-surface rule; Subscription = Registered Discovery Interest with the four-state lifecycle; notification participation with delivery-time visibility evaluation V-1…V-4 — V-1 evaluated at delivery time under the subscriber's own governance context, not registration or trigger time; V-2 denial fails closed with content-free denial records; V-3 context bindings inherit the ADR-0127 snapshot Visibility Classes with fail-closed resumption under the resumer's own visibility; V-4 visibility evaluation consumes ADR-0124/ADR-0126 semantics and CAND-0139 policy mechanics, and subscription and notification never define visibility rules; the subscription audit tiers and snapshot-sharing authorisations CAND-0139 authors are the policy side of the V-1…V-4 constraints; notification visibility never cached past the delivery event; Observation O-3 — subscription volume governance deferred to CAND-0144)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; one logical candidate set; visibility enforced at every contributing node, requester-relative, consumed from the ADR-0124 Visibility instrument and never delegated, distributed away or node-defined — OC-5 "Visibility Enforcement Delegated To Node Policy" REJECTED; enforcement is requester-relative and invariant across nodes — the same requester and artefact yield the same visibility outcome wherever evaluated; unions are requester-relative, not node-relative; no node may resurrect an artefact that any node's enforcement denied; failure semantics degrade-or-suspend — never silent visibility widening or filter weakening; nodes enforce, governance defines, CAND-0139 authors the policy mechanics; the Mesh snapshot Visibility Class remains reserved)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — exchange is a boundary-composed concern; XB-1…XB-6 boundary composition rules ratified corpus doctrine — XB-1 source-enforced visibility (remote execution runs under source governance first, fail-closed), XB-2 intersection admission (cross-lattice admission is the intersection of the two admissibility decisions; visibility evaluated per fabric and never unioned across the boundary), XB-3 fail-closed denial (content-free at the denying boundary), XB-4 monotonic narrowing preservation, XB-5 ranking boundary preservation, XB-6 authority boundary preservation; per-fabric trust with no trust transfer, no acceptance transfer, no authority federation; provenance subclass discipline within the five ADR-0126 classes — no sixth class (CAND-0135-NQ1, Authority-owned amendment decision); the reserved Mesh snapshot Visibility Class NOT activated — activation requires an explicit ADR-0127 amendment (CAND-0135-NQ2), the policy mechanics side may be authored with CAND-0139; unavailability recorded distinctly from denial; provenance floor and minimisation discipline fixed (Determination 5, F:11.27) with F11-OQ2 owned CAND-0139/0140 jointly and F11-OQ3/OQ4/OQ5/OQ7 owned CAND-0139)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — Discovery Analytics = read-only observation capability over the discovery layer; the V-A…V-D aggregate visibility rules ratified as corpus doctrine — V-A aggregate eligibility (composed only from observations the aggregating context is visibility-permitted to hold), V-B fail-closed divergence (excluded, never summarised), V-C re-identification prohibition (an aggregate must not expose what none of its permitted sources exposes), V-D consumption-time visibility (never wider than the intersection of source visibilities, evaluated at consumption) — forming the composite fail-closed discipline with ADR-0128's V-1…V-4; analytics records are governed artefacts failing closed exactly as their sources; no observational exemption; visibility authority remains ADR-0124 / CAND-0139; the feedback prohibition DA-FC1 stands)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — Mesh Re-Evaluation = the event-driven knowledge reassessment capability with the seven negations; contradiction as typed relationship state under the ratified ADR-0119 participation set; visibility compliance ratified — contradiction relationships, re-evaluation event and outcome records, and review states are governed artefacts obeying visibility exactly as every other artefact: requester-relative, fail-closed, no observational exemption and no new visibility class, with visibility policy mechanics remaining CAND-0139's; cross-mesh visibility follows ADR-0130 unchanged)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0139 entry — Visibility Model; foundational cross-cutting architectural concern per the Wave 9 Phase 1 Commission; the ratified corpus consistently names CAND-0139 as the Visibility Model and the author of visibility policy mechanics)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; family assignment for this cross-cutting candidate to be recorded by the register — the commission classifies it as foundational and cross-cutting over the Governance and Discovery families)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph — CAND-0139 downstream of the ratified Discovery track; consumers CAND-0140/0143/0144/0145 and the distributed-fabric cluster)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0139 confirmed as the Wave 9 Phase 1 commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; wave authoring retired in favour of serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; §6/F:7.3 Ownership/Stewardship/Visibility independent axes; §13/F:7.10 policy-driven automation. Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/collection-model.md` (F:8 — §9/F:8.6 visibility as a pre-understanding filter; relationship traversal constrained by collection visibility. Unratified corpus, consumed by reference)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 — §3/F:9.1 model ordering Governance Filter → Collection Filter → Discovery; §19/F:9.10 Discovery Provenance. Unratified corpus, consumed by reference)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md` (F:11 — §13/F:11.14 collection visibility does not imply artefact visibility; §13/F:11.17 imported knowledge remains subject to local governance; §14/F:11.19–F:11.20 five exchange modes — federation establishes governed cooperation, never automatic visibility; §17/F:11.27–F:11.28 provenance preserved, extended and minimised. Unratified corpus, consumed by reference)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0139 is promoted as
ADR-0133, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

# ADR-0133 — Visibility Model

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0133; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0139-visibility-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and three Minor findings (F-1 input/outcome caching
distinction in Determination 3, F-2 transitive narrowing made explicit
in Determination 4, F-3 the most-restrictive-resolution rule defined in
Determination 9) remediated during authoring before review close; the
readiness determination recorded readiness findings RD-01…RD-10 all
PASS with READINESS STATUS READY and verified all remediations landed
in the candidate text. No promotion-time editorial application of
architectural substance was required: the ratified-baseline block in
the Context section already records ADR-0115 through ADR-0132 as
ratified.

The commission directs that visibility behaviour be authored without
reopening previously ratified behaviour. This candidate therefore
treats every ratified visibility discipline — the ADR-0126 multi-
collection enforcement semantics, the ADR-0127 snapshot Visibility
Classes, the ADR-0128 delivery-time rules V-1…V-4, the ADR-0131
aggregate rules V-A…V-D and the ADR-0130 boundary rules XB-1…XB-6 —
as fixed inputs and authors the unifying model around them.

Two open-item postures are recorded and must not be silently resolved:

- **F11-OQ2** (provenance exchange boundaries) is owned by CAND-0139
  and CAND-0140 jointly per ADR-0130 Determination 10. This candidate
  authors the visibility-evaluation side of boundary behaviour only;
  the provenance rules themselves remain open and jointly owned.
- **F11-OQ3, F11-OQ4, F11-OQ5 and F11-OQ7** are recorded by ADR-0130
  Determination 10 as owned by CAND-0139. They are exchange-doctrine
  concerns outside this commission's scope and are NOT discharged
  here; their ownership stands as recorded and is flagged for
  authority attention in Determination 11.

CAND-0135-NQ1 (a sixth provenance class) and CAND-0135-NQ2 (activation
of the reserved Mesh snapshot Visibility Class) are recorded with
their Authority-owned amendment paths intact — neither is resolved,
assumed or exercised here. F:7, F:8, F:9 and F:11 are unratified
corpus, consumed by reference, and never ratified or redefined by this
candidate.

## Context

The knowledge, relationship, understanding, governance, organisation,
discovery, discovery-context, ranking, distributed-discovery, exchange,
analytics and re-evaluation layers are ratified:

```text
ADR-0115    Knowledge Ontology and Stewardship Foundations
ADR-0116    Knowledge Assertion Model
ADR-0117    Fact Status and Behaviour Profiles
ADR-0118    Relationship Model
ADR-0119    Relationship Vocabulary
ADR-0120    Relationship Storage Representation
ADR-0121    Perspective and Lens Registry Model
ADR-0122    Engram Model
ADR-0123    Understanding Model
ADR-0124    Governance Stewardship Model
ADR-0125    Collection Model
ADR-0126    Discovery Model
ADR-0127    Discovery Context Model
ADR-0128    Discovery Ranking Strategy Model
ADR-0129    Distributed Discovery Model
ADR-0130    Federated Discovery Exchange Model
ADR-0131    Discovery Analytics Model
ADR-0132    Mesh Re-Evaluation and Contradiction Model
```

The ratified corpus establishes what knowledge is, how assertions carry
status and confidence, how relationships carry typed epistemic state,
how understanding interprets, how governance exercises authority, how
discovery constructs candidate sets, how context accumulates, how
results are ordered, how execution distributes, how discovery crosses
fabric boundaries, how the discovery layer is observed, and how the
fabric reassesses knowledge. Every one of those layers consumes
visibility. Five distinct visibility disciplines are already ratified:

```text
ADR-0124    Visibility is a governing instrument of the Authority
            Fabric — "who may see what" — an independent axis from
            Ownership and Stewardship; Governance determines
            visibility and never delegates the authority
ADR-0126    the Governance Filter evaluates requester visibility
            against the instrument before any discovery execution;
            multi-collection enforcement semantics — scope
            intersects, visibility unions, denial fails closed;
            monotonic narrowing; visibility never widened
            downstream; Filter Trail provenance records decisions
ADR-0127    four snapshot Visibility Classes (Private, Shared,
            Collection, Mesh reserved) under the principle that a
            snapshot shares the journey, not the knowledge; fail-
            closed resumption under the resumer's own visibility
ADR-0128    delivery-time visibility evaluation V-1…V-4 — under the
            subscriber's own governance context, fail-closed with
            content-free denial records, snapshot-class inheritance,
            and consumption of ADR-0124/0126 semantics plus
            CAND-0139 policy mechanics
ADR-0130    boundary visibility XB-1…XB-6 — source-enforced,
            intersection admission (never unioned across the
            boundary), fail-closed content-free denial, monotonic
            narrowing, ranking and authority boundaries preserved
ADR-0131    aggregate visibility V-A…V-D — eligibility, fail-closed
            divergence, re-identification prohibition, consumption-
            time evaluation; no observational exemption
ADR-0132    contradiction and re-evaluation records are governed
            artefacts obeying visibility exactly as every other
            artefact — no exemption, no new visibility class, policy
            mechanics CAND-0139's
```

What the corpus does not yet establish — by the deliberate routing of
six ratified predecessors — is visibility itself as a first-class
architectural concern:

```text
ADR-0126    routes the policy mechanics of the Visibility instrument
            to CAND-0139 alongside ADR-0124
ADR-0127    ratifies the four snapshot classes as enforcement-side
            and routes the policy mechanics — sharing authorisation,
            approval, audit — to CAND-0139
ADR-0128    ratifies the delivery-time rules V-1…V-4 and names the
            subscription audit tiers and snapshot-sharing
            authorisations as the policy side CAND-0139 authors
ADR-0129    fixes that nodes enforce, governance defines, and
            CAND-0139 authors the policy mechanics
ADR-0131    records that visibility authority remains ADR-0124 /
            CAND-0139 while analytics obeys
ADR-0132    records that contradiction and re-evaluation records obey
            visibility with no exemption and no new class, and that
            the policy mechanics are CAND-0139's
```

Source material — F:7 §F:7.1 and F:7.3 (governance determines
visibility; Ownership/Stewardship/Visibility as independent axes),
F:8 §F:8.6 (visibility as a pre-understanding filter), F:9 §F:9.1
(model ordering) and F:11 §F:11.14/F:11.17/F:11.19–F:11.20/F:11.27–
F:11.28 (collection visibility ≠ artefact visibility; imported
knowledge under local governance; governed cooperation; provenance
minimisation) — is **unratified corpus, consumed by reference** and
never ratified or redefined by this candidate.

## Problem Statement

Without a ratified visibility model, the corpus cannot answer six
classes of question, and every layer that touches visibility inherits
the ambiguity:

1. **Visibility has no ratified identity.** "Visibility" is consumed
   by nine ratified ADRs and defined nowhere as an architectural
   concern. Nothing says what visibility is, what it is not, what its
   parts are, or which parts this corpus has already fixed and which
   remain to be authored. Implementers cannot derive one evaluation
   procedure from five separately-ratified disciplines.

2. **Classification is fragmented.** Snapshot classes (ADR-0127),
   collection-derived visibility (ADR-0125/0126), artefact-level
   governance visibility (ADR-0124/0126) and source-enforced boundary
   visibility (ADR-0130) coexist without a stated relationship. How a
   derived artefact — an aggregate, a materialised discovery, an
   outcome record, a snapshot — acquires its visibility is recorded
   per-ADR but unified nowhere.

3. **Evaluation timing is implied, not stated.** The corpus fixes
   delivery-time evaluation (V-1), consumption-time evaluation (V-D)
   and pre-execution filtering (ADR-0126) as separate instances, but
   no ratified record states the general rule: when classification is
   recorded, when evaluation occurs, and why caching a visibility
   outcome past the event it governs is prohibited.

4. **Composition semantics are subtle and drift-prone.** Local
   multi-collection visibility unions (ADR-0126) while cross-boundary
   admission intersects (XB-2) and derived artefacts narrow to their
   sources (V-D). This asymmetry is ratified doctrine, but nothing
   states the principle that reconciles the instances — and ADR-0126's
   own risk register records the conflation as a live failure mode.

5. **Failure behaviour is distributed.** Fail-closed denial is
   ratified in five places, with unavailability recorded distinctly
   from denial in one (ADR-0130), but missing, ambiguous or
   contradictory visibility signals have no general semantics.

6. **Successors cannot author.** CAND-0140 (governance trust models),
   CAND-0143 (persistence and recovery), CAND-0144 (operational
   durability) and CAND-0145 (operational governance and knowledge
   health) all consume visibility surfaces; the distributed-fabric
   cluster (DF-A/DF-B/DF-C) composes with distributed enforcement.
   Without this record they would author against unratified concepts.

## Decision Drivers

```text
D-1   Visibility exists and is consumed everywhere; the corpus
      ratifies its disciplines but not the concern itself. This
      candidate authors the concern without reopening any ratified
      discipline (commission Authority Position; AB-01…AB-05).
D-2   The mechanics role is explicitly routed: ADR-0126 (instrument
      consumption mechanics), ADR-0127 (snapshot class policy
      mechanics), ADR-0128 (the policy side of V-1…V-4 — audit
      tiers, sharing authorisations), ADR-0129 (nodes enforce,
      governance defines, CAND-0139 authors), ADR-0131 (visibility
      authority remains ADR-0124 / CAND-0139), ADR-0132 (policy
      mechanics CAND-0139's). The role is claimed here at
      architectural grade.
D-3   Authority is governance's alone (ADR-0124): the Visibility
      instrument is one of four governing instruments; this ADR
      authors its behavioural mechanics and never its authority,
      never an instrument, never a permission, never an authority
      class (AB-01).
D-4   The five ratified visibility disciplines must compose without
      redefinition: local filter semantics (ADR-0126), snapshot
      classes (ADR-0127), delivery-time rules V-1…V-4 (ADR-0128),
      aggregate rules V-A…V-D (ADR-0131), boundary rules XB-1…XB-6
      (ADR-0130). Each instance is consumed verbatim.
D-5   The union/intersection asymmetry is ratified doctrine and must
      be represented faithfully: local multi-collection visibility
      unions (ADR-0126) while cross-boundary admission intersects
      (XB-2) and derived artefacts narrow to their sources (V-D).
      The model states the reconciling principle; it does not "fix"
      the asymmetry.
D-6   Enforcement is requester-relative and invariant across nodes
      (ADR-0129): the same requester and artefact yield the same
      visibility outcome wherever evaluated, because the governing
      instrument is governance's, not the node's. Evaluation must
      consume current governance state; stale or cached policy state
      breaks the invariance.
D-7   Fail-closed denial is ratified in five places (ADR-0126, V-2,
      XB-3, V-B, ADR-0131 D9); the model makes fail-closed the
      single failure semantics of visibility — missing, ambiguous
      and contradictory signals deny.
D-8   No new architectural surfaces: no discovery goal type, no
      ranking surface (the no-tenth-surface rule), no provenance
      class (CAND-0135-NQ1 posture), no governance instrument, no
      authority class, no exchange semantics, no pipeline stage, and
      no new visibility class beyond those the owning ADRs have
      already ratified (AB-02…AB-05; commission non-goals).
D-9   The reserved Mesh snapshot Visibility Class is NOT activated
      here: activation requires an explicit ADR-0127 amendment
      (CAND-0135-NQ2); the policy-mechanics framework is authored
      class-agnostically so that such an amendment, if exercised,
      would fall within it — no successor may assume the class is
      active.
D-10  Trust routes to CAND-0140 (AB-06): visibility and trust are
      independent concerns; no trust posture widens, relaxes or
      exempts visibility; per-fabric trust is consumed through
      ADR-0130 unchanged.
D-11  F11-OQ2 (provenance exchange boundaries) is owned by CAND-0139
      and CAND-0140 jointly; this ADR consumes the ADR-0130 floor and
      minimisation discipline read-only and authors only the
      visibility-evaluation side. F11-OQ3/OQ4/OQ5/OQ7 stand as
      recorded against the CAND-0139 register entry and are not
      discharged by a visibility commission.
D-12  Successors author against this record: CAND-0140, CAND-0143,
      CAND-0144, CAND-0145 and the distributed-fabric cluster need
      ratified visibility mechanics; authoring against unratified
      concepts is the drift the serial commissioning process exists
      to prevent.
```

## Options Considered

### OC-1 — Status Quo: No Standalone Visibility Model

Leave visibility as it is: each ratified ADR carries its own
discipline, and implementers reconcile the five disciplines
ad hoc per subsystem. Rejected: the gap is load-bearing — nine ADRs
consume visibility and six route mechanics to this record; the
composition semantics (D-5) are exactly the drift-prone surface
ADR-0126's own risk register flags; and every Wave 9 successor would
author against unratified concepts. The commission exists because the
gap cannot hold.

### OC-2 — Visibility As A Centralised Policy Artefact Class

Express visibility as a single registry artefact class of policy
documents, evaluated by a centralised policy engine at every access.
Rejected: it creates a new artefact class the corpus does not ratify
and a new evaluation construct with no ratified pipeline position; it
conflates policy expression with classification; and centralised
evaluation contradicts ADR-0129's ratified distributed enforcement
(enforcement at every contributing node, never delegated to a
privileged coordinator).

### OC-3 — Evaluation-Time-Only Visibility (No Recorded Classification)

Do not record visibility state on artefacts at all; evaluate purely at
request time against current governance state. Rejected: ADR-0127
ratifies recorded snapshot Visibility Classes; ADR-0131's V-A (aggregate
eligibility) requires recorded source visibility to compose against;
and classification is the substrate of lineage, audit and the Filter
Trail provenance class. Pure evaluation-time visibility would discard
ratified structure.

### OC-4 — Static Classification-Only Visibility

Record visibility classification at creation and treat the recorded
state as the visibility outcome; no re-evaluation at access. Rejected:
directly violates the ratified evaluation-time disciplines — V-1
(delivery-time evaluation under the subscriber's own governance
context), V-D (consumption-time evaluation), ADR-0126 (the Governance
Filter evaluates at request time) and ADR-0129 (evaluation against
current governance state at contribution time). Stale classifications
break requester-relative invariance.

### OC-5 — Federated Visibility Authority

Unify visibility across fabrics under a single visibility plane:
unions across exchange boundaries, a shared evaluation authority.
Rejected: violates XB-2 (visibility is evaluated per fabric and never
unioned across the boundary), XB-6 (authority boundary preservation),
and the ADR-0124 doctrine that governance authority is never
delegated, federated or distributed away — the same inversion ADR-0129
rejected when it declined node-defined visibility (its OC-5).

### OC-6 — Fail-Open Or Context-Dependent Visibility

Permit fail-open or context-dependent denial semantics where
visibility signals are missing, ambiguous or unevaluable, in the
interest of usability. Rejected: fail-closed is ratified in five
places (D-7); every ratified denial discipline records content-free
denials precisely so that failure is safe by construction; a
context-dependent fail-open posture would make the same artefact's
visibility depend on operational state, breaking requester-relative
invariance (D-6) and creating the exact silent-exposure failure mode
the corpus denies at every boundary.

### OC-7 — Layered Visibility Model: Authority, Classification, Evaluation With Monotonic Narrowing And Fail-Closed Posture (Selected)

Ratify Visibility as a first-class architectural concern with a
three-layer taxonomy — **authority** (governance's, consumed
unchanged from ADR-0124), **classification** (the recorded visibility
state of governed artefacts, expressed through the class sets the
owning ADRs have already ratified, arising in static, inherited and
composed forms), and **evaluation** (the requester-relative decision
at every point of access, under current governance state, never cached
past the event it governs). Propagation is monotonically narrowing;
composition follows the ratified union-within-one-authority /
intersection-across-authorities-and-sources principle; failure is
uniformly fail-closed with unavailability recorded distinctly from
denial. No new class, surface, instrument or stage is created; every
ratified instance is consumed verbatim and unified, not redefined.

## Decision

### Determination 1 — Visibility Identity (CQ-01)

**Visibility is the governed determination of what may be seen — a
first-class architectural capability that classifies governed
artefacts and evaluates requester access under governance authority,
present at every point of access in the fabric.**

```text
Visibility  =  The Governed Determination Of What May Be Seen

classification   the recorded visibility state of a governed
                 artefact — how it is marked, inherited or
                 composed (Determination 2)
evaluation       the requester-relative decision, taken at a
                 point of access under current governance
                 state, of whether the artefact is visible
                 to that requester (Determination 3)
authority        governance's alone; the Visibility
                 instrument's behavioural mechanics are
                 authored herein and its authority is
                 consumed, never defined (ADR-0124)
```

The identity is defined as much by what it excludes:

```text
Not An Authority           visibility decisions derive from the
                           Authority Fabric; this model authors
                           mechanics, never authority (AB-01;
                           ADR-0124 Determination 2)
Not Governance             visibility is one of four governing
                           instruments; the model is not the
                           Authority Fabric and exercises no
                           instrument (ADR-0124)
Not An Artefact Class      visibility is not knowledge, an
                           Assertion, a Relationship, an Engram,
                           a Collection or any ratified record
                           class; classification is governance
                           metadata about access to governed
                           artefacts, never artefact content
Not A Pipeline Stage       visibility is consumed by the
                           Governance Filter and evaluated at
                           every access; it occupies no
                           discovery pipeline position and no
                           understanding position (ADR-0126;
                           ADR-0123)
Not Trust                  trust posture, scoring, evolution and
                           governance alignment are CAND-0140's
                           (AB-06); visibility and trust are
                           independent concerns (ADR-0130
                           per-fabric trust discipline)
Not Acceptance             visibility ≠ admissibility ≠
                           acceptance; what a requester may see
                           is independent of what is accepted
                           and of what they may act upon
                           (ADR-0124 Admissibility ≠ Acceptance;
                           ADR-0125 Membership ≠ Ownership)
Not A Permission
Mechanism                  role definitions, permission matrices
                           and delegation policy mechanics are
                           the GOV programme's (F7-OQ3, ADR-0124
                           Determination 2); visibility mechanics
                           express and evaluate policy, and never
                           define who holds authority over it
```

### Determination 2 — The Visibility Taxonomy (CQ-02)

**Visibility is authored as a three-layer taxonomy — authority,
classification, evaluation — with classification arising in three
forms and the class sets of the owning ADRs preserved closed.**

```text
Visibility Authority    governance's alone — who may see what is
                        determined by the Authority Fabric
                        through the Visibility instrument
                        (ADR-0124 Determinations 1 and 2);
                        consumed unchanged by this model

Visibility              the recorded visibility state of a
Classification          governed artefact, expressed through
                        the class sets each owning ADR has
                        already ratified, preserved closed:
                          the ADR-0127 snapshot Visibility
                          Classes (Private, Shared,
                          Collection, Mesh reserved)
                          artefact-level governance visibility
                          under the ADR-0124 instrument
                          (consumed through the ADR-0126
                          Governance Filter)
                          collection-derived visibility
                          (ADR-0125/0126)
                          source-enforced visibility at the
                          exchange boundary (ADR-0130 XB-1)
                        no new visibility class is created
                        herein; no successor may create one
                        without amending the owning ADR

Visibility Evaluation   the requester-relative decision at a
                        point of access — the behavioural
                        mechanics authored by this model
                        (Determination 3)
```

Classification arises in three forms — behavioural forms of how a
visibility state comes to exist, not new Visibility Classes:

```text
Static      recorded when the governed artefact is created
            — snapshot Visibility Classes (ADR-0127),
            governance classification attached at
            registration under the ADR-0124 instrument

Inherited   derived artefacts receive their visibility from
            their sources under monotonic narrowing —
            analytics aggregates (V-A…V-D), notification
            records (V-3 snapshot-class inheritance),
            materialised discovery, re-evaluation event
            and outcome records, contradiction
            relationships and review states (ADR-0132
            Determination 7)

Composed    artefacts reachable through multiple legitimate
            paths compose their visibility under the
            ratified composition discipline
            (Determination 4): union within one
            governance authority's admission decision,
            intersection across authorities and across
            sources
```

Ownership is fixed and unchanged:

```text
Visibility Ownership = Governance (ADR-0124)

Ownership, Stewardship and Visibility remain independent
axes; no axis implies another (F:7.3, ADR-0124
Determination 2). Collection holding, knowledge ownership
and stewardship never confer, bound or substitute for
visibility.
```

Class sets are **closed per owning ADR**. This model unifies the
ratified classes; it does not add a global class set, and the
reserved Mesh snapshot Visibility Class remains reserved and inactive
(CAND-0135-NQ2; Determination 11).

### Determination 3 — The Evaluation Model (CQ-03)

**Classification may be recorded in advance; evaluation always occurs
at the point of access, under the requester's own governance context
and the current governance state — and a visibility outcome is never
cached past the event it governs.**

```text
Evaluated At Creation    visibility classification is recorded
                         when a governed artefact is created
                         or derived — as governance metadata
                         about access, never as artefact
                         content (Determination 2)

Evaluated At Access      every point of access evaluates
                         requester-relative visibility under
                         the requester's own governance
                         context: the Governance Filter
                         precedes discovery execution
                         (ADR-0126); notification evaluates
                         at delivery time (V-1); aggregates
                         evaluate at consumption time (V-D);
                         exchange evaluates at the boundary
                         under source governance (XB-1);
                         distributed execution evaluates at
                         every contributing node (ADR-0129)

Evaluated Under          evaluation consumes the current
Current Governance       governance state of the Visibility
State                    instrument; evaluating against
                         stale, cached or node-local policy
                         state breaks requester-relative
                         invariance (ADR-0129 Determination 5
                         and risk R-2) and is prohibited

Never Cached Past        a visibility outcome is valid for the
The Evaluation Event     access it was evaluated for and for
                         no longer; caching a visibility
                         decision past the event it governs
                         is prohibited (the ADR-0128
                         delivery-event discipline extended
                         as the general rule)
```

Inputs and outcomes are distinguished. Classification state and
referenced policy expression (Determination 2) are evaluation *inputs*
and may persist between events — they are records of governance state,
not cached decisions, and every access re-evaluates against their
current content. An evaluation *outcome*, by contrast, binds to the
single access event that produced it and may never be replayed for a
later access, however similar the request: replaying an outcome is the
caching this rule prohibits (ADR-0129 R-2 enforcement divergence).

Governed access is visibility evaluation at every point of access —
the access list is exhaustive at architectural grade:

```text
Governed Access = Visibility Evaluation At Every Point Of Access

discovery          the Governance Filter precedes all discovery
                   execution; traversal cannot reach through a
                   relationship into an excluded artefact
                   (ADR-0126 Determination 4)
delivery           subscription and notification delivery-time
                   evaluation (ADR-0128 V-1…V-4)
consumption        aggregates, observation records and derived
                   artefacts evaluated at consumption time
                   (ADR-0131 V-D)
exchange           source-enforced evaluation and intersection
                   admission at every boundary (ADR-0130
                   XB-1, XB-2)
distribution       enforcement at every contributing node,
                   requester-relative and invariant (ADR-0129
                   Determination 5)
direct access      artefact access outside discovery and delivery
                   is governed identically — visibility is a
                   property of access, not of the discovery
                   pipeline; no access path exists outside
                   visibility evaluation
```

The last entry is the load-bearing generalisation: the corpus
ratifies visibility at discovery, delivery, consumption, exchange and
distribution; this model states that there is no unratified sixth
path — any future access mechanism evaluates visibility under this
model or does not exist architecturally.

### Determination 4 — Propagation And Composition (CQ-04)

**Visibility is monotonically narrowing: derivation, composition,
exchange and traversal may only narrow what visibility permits, never
widen it — and the ratified asymmetry between within-authority union
and cross-authority intersection is preserved exactly as ratified.**

```text
Monotonic Narrowing      no derivation, composition, exchange
                         step, traversal step or operational
                         posture may widen visibility, rescue a
                         denied artefact or weaken a filter
                         stage (ADR-0126 Determination 4;
                         ADR-0130 XB-4; ADR-0129)

Derivation =             a derived artefact is never wider than
Intersection             the intersection of its sources'
                         visibilities, evaluated at consumption
                         (ADR-0131 V-D); composition itself is
                         a visibility event (ADR-0131
                         Determination 8)

Traversal Constraint     a traversal step cannot reach through a
                         relationship into an artefact the
                         governance filter excludes; traversal
                         is constrained by collection
                         visibility (F:8.6) and artefact-level
                         governance visibility (ADR-0124/
                         0126)

No Visibility Rescue     failure, degradation, recovery, exchange
                         and re-evaluation never relax
                         visibility; degrade-or-suspend never
                         widens (ADR-0129; Determination 9)
```

The composition discipline states the principle that reconciles the
ratified instances — each instance is consumed verbatim, and none is
redefined:

```text
Union operates within one governance authority's admission
decision; intersection operates wherever composition crosses
authorities or combines sources.

Local multi-collection union (ADR-0126 Determination 6): an
artefact visible through one collection while simultaneously held
by a non-visible collection remains discoverable through the
legitimate path — scope intersects, visibility unions, denial
fails closed. The union is the single Governance Filter's
evaluation of one artefact under one authority; the non-visible
holding neither denies the legitimate path nor leaks through it.

Cross-boundary intersection (ADR-0130 XB-2): admission across an
exchange boundary is the intersection of the two fabrics'
admissibility decisions under the double filter-stage narrowing
discipline; visibility is evaluated per fabric and never unioned
across the boundary.

Aggregate intersection (ADR-0131 V-A…V-D): a composed artefact
narrows to its sources; where sources carry divergent visibility,
contributions are excluded from the consumer's view, never
summarised into it.

These are three ratified instances of one principle; this model
consumes each unchanged and adds no fourth composition regime.
Any future composition surface composes under this principle or
requires an amendment to the owning ADR.
```

Narrowing is transitive. The composition rule applies at every
derivation and composition event: no hop in a derivation chain may
restore what an earlier hop narrowed. Nested and mixed-source
compositions — an aggregate of aggregates, a snapshot of materialised
discovery, a derived artefact consumed as the source of a further
derivation — accumulate the intersection across the entire chain, so
the narrowest applicable source visibility survives to consumption
(ADR-0131 V-D). A derived artefact is never treated as a fresh source
whose visibility resets at the next hop.

### Determination 5 — Derived Artefact Visibility (CQ-05)

**Every derived artefact class in the ratified corpus obeys the same
discipline — classified, inherited or composed, fail-closed, and never
wider than its sources — with no observational, operational or
governance exemption.**

```text
Collections              a collection holding confers no
                         visibility: Membership ≠ Ownership,
                         Collection ≠ Authority (ADR-0125);
                         collection visibility is a pre-
                         understanding filter operating before
                         Understanding, Discovery and Traversal
                         (ADR-0125 Determination 9; F:8.6);
                         collection visibility never implies
                         artefact visibility (F:11.14, consumed
                         by reference)

Context Snapshots        inherit the ADR-0127 snapshot Visibility
                         Classes (Private, Shared, Collection,
                         Mesh reserved); a snapshot shares the
                         journey, not the knowledge; binding and
                         resumption are fail-closed under the
                         resumer's own visibility (ADR-0127
                         Determination 6; ADR-0128 V-3)

Materialised Discovery   materialised discovery remains a
                         Knowledge Fabric concern and inherits
                         the visibility of its construction
                         context; requester-relative and fail-
                         closed (ADR-0126 materialisation
                         policies consumed unchanged)

Analytics Records        every Analytics Observation Record is as
                         visible as its source; Aggregate
                         Observation Records obey V-A…V-D —
                         aggregate eligibility, fail-closed
                         divergence, the re-identification
                         prohibition and consumption-time
                         evaluation; no observational exemption
                         (ADR-0131 Determinations 8 and 9)

Exchange Records         source-enforced visibility; denial
                         records are content-free; admission is
                         intersection; unavailability is
                         recorded distinctly from denial
                         (ADR-0130 XB-1…XB-3 and Determination 7)

Re-Evaluation And        contradiction relationships, re-evaluation
Contradiction Records    event and outcome records, and review
                         states are governed artefacts obeying
                         visibility exactly as every other
                         artefact — requester-relative, fail-
                         closed, no exemption, no new visibility
                         class (ADR-0132 Determination 7)
```

In every case the discipline is identical because the taxonomy is
identical: the artefact's classification arises statically,
inheritedly or composedly (Determination 2); its evaluation occurs at
access under current governance state (Determination 3); and its
propagation is monotonically narrowing (Determination 4).

### Determination 6 — Cross-Mesh Visibility (CQ-06)

**Cross-mesh visibility is the ratified ADR-0130 boundary discipline
consumed unchanged: source visibility is enforced at the source,
imported artefacts obey local governance, and no visibility semantics
cross a boundary as authority.**

```text
XB-1  source-enforced visibility — remote execution runs under
      source governance first, fail-closed
XB-2  intersection admission — visibility evaluated per fabric
      and never unioned across the boundary
XB-3  fail-closed denial — content-free at the denying boundary
XB-4  monotonic narrowing preservation — exchange never widens
      any filter stage
XB-5  ranking boundary preservation — no tenth surface
XB-6  authority boundary preservation — discovery cannot
      self-authorise locally or remotely
(ADR-0130; consumed unchanged — AB-03)
```

```text
Source Visibility      evaluated by the source fabric under its
                       own governance; the requesting fabric
                       receives only what the source admits
                       (XB-1, XB-2); source-side confidence and
                       governance classification travel as
                       provenance, never as local acceptance

Imported Visibility    an imported reference becomes a local
                       governed artefact subject to local
                       governance, local visibility and local
                       re-evaluation; imported knowledge remains
                       subject to local governance (F:11.17,
                       consumed by reference); the import carries
                       its provenance, never its authority
                       (ADR-0130 trust discipline)

Exchange Visibility    exchange requests and responses carry
                       visibility-relevant policy references as
                       provenance; the visibility policy
                       mechanics for boundary evaluation are
                       authored herein (Determination 10) and
                       consumed by ADR-0130's ratified boundary
                       rules unchanged

Fabric Identity        consumed by reference; the primary venue for
                       fabric-identity semantics is the
                       Distributed Fabric Foundations ADR (DF-A)
                       per ADR-0130's Multiple-Lattices
                       resolution; visibility is fabric-agnostic —
                       the evaluation mechanics of this model
                       apply identically within any fabric and at
                       any boundary, which is why ADR-0130 could
                       ratify boundary rules before identity
                       doctrine exists
```

The Mesh snapshot Visibility Class remains **reserved and inactive**:
no snapshot crosses an exchange boundary by virtue of the Mesh class,
and no successor may assume the class is active (CAND-0135-NQ2;
Determination 11).

### Determination 7 — Discovery Participation (CQ-07)

**Visibility participates in discovery exactly as ratified — as the
consumed precondition enforced by the Governance Filter, recorded
through the Filter Trail provenance class, and never as a discovery
behaviour, ranking surface or pipeline stage.**

```text
Governance Filter       visibility is evaluated by the Authority
Precedence              Fabric's Visibility instrument before any
                        discovery execution; discovery cannot
                        self-authorise; the Governance Filter →
                        Collection Filter → Discovery ordering is
                        canonical and non-reorderable (ADR-0126
                        Determination 4)

Monotonic Narrowing     the filter narrows; no later stage, node or
                        contribution widens; constraint
                        propagation holds through traversal
                        (ADR-0126; ADR-0129)

Filter Trail            visibility decisions within discovery are
                        recorded through the ratified Filter
                        Trail provenance class (ADR-0126); no new
                        provenance class is created and no sixth
                        class is assumed (CAND-0135-NQ1 posture)

No Ranking Surface      ranking consumes governance constraints as
                        read-only inputs through the nine ratified
                        surfaces; visibility policy is never a
                        tenth surface, never a ranking input and
                        never a goal type (ADR-0128 no-tenth-
                        surface rule; AB-02)

Context Visibility      snapshot Visibility Classes are consumed
                        unchanged (ADR-0127; V-3); the weighting
                        boundary and the immutable-state
                        discipline are untouched
```

### Determination 8 — Governance Participation (CQ-08)

**Governance authorises visibility through the Visibility instrument;
this model authors the instrument's behavioural mechanics — policy
expression, evaluation semantics, decision recording and audit —
while the authority to grant, deny, review or challenge visibility
remains governance's alone.**

```text
Policy Expression       visibility policies are referenced
                        configuration consumed by the
                        instrument and evaluated at access
                        (Determination 3); the model authors
                        the expression and evaluation
                        structure — how a policy is referenced,
                        what its evaluation inputs are, how its
                        outcome is recorded — never policy
                        content ownership and never policy
                        authority (F:7.10 policy-driven
                        automation, consumed by reference)

Decision Recording      visibility outcomes at governed surfaces
                        are recorded as governance provenance —
                        denials content-free (V-2, XB-3) — under
                        the ADR-0124 four-tier audit taxonomy
                        (No Audit, Basic Audit, Governed Audit,
                        Regulated Audit); tier selection is
                        policy-driven (ADR-0124)

Review And Challenge    a visibility decision is a governance act:
                        review, override and challenge of
                        visibility decisions follow the
                        Challenge instrument (ADR-0124); the
                        visibility model provides the audit and
                        provenance surface, never the review or
                        override authority

No Authority Creation   the model creates no authority class, no
                        instrument, no permission and no
                        delegation path; RBAC, permission
                        matrices and delegation mechanics remain
                        the GOV programme's (F7-OQ3)
```

The mechanics/authority split is permanent and structural: every
mechanic authored by this model terminates in a governance-owned
authority act. A policy expression says *what governance has
determined*; it never determines.

### Determination 9 — Failure Behaviour (CQ-09)

**Visibility fails closed everywhere: missing, ambiguous,
contradictory or unevaluable visibility denies access, with the denial
recorded content-free — and unavailability is recorded distinctly from
denial.**

```text
Missing Visibility      an artefact with no resolvable
                        classification is not visible; absence
                        of classification denies

Ambiguous Visibility    where classification cannot be resolved to
                        a single evaluation, access is denied;
                        ambiguity is never resolved in favour of
                        access

Contradictory Signals   where visibility signals conflict, the most
                        restrictive resolution applies; conflict
                        never widens and never invents access

Unevaluable Context     where the requester's governance context
                        cannot be evaluated, access is denied

Denial Records          denials are recorded content-free — no
                        content, no reason specifics that would
                        leak what the denial protects (V-2; XB-3;
                        ADR-0126 fail-closed discipline)

Unavailable ≠ Denied    unavailability — a source unreachable or an
                        evaluation not performed — is recorded
                        distinctly from denial; unavailability is
                        never treated as access, never widened on
                        recovery, and never silently converted
                        into either outcome (ADR-0130
                        Determination 7 discipline)
```

The most restrictive resolution is defined, not heuristic. Where
signals from different disciplines conflict — snapshot Visibility
Classes (ADR-0127), artefact-level governance visibility
(ADR-0124/0126), collection-derived visibility (ADR-0125/0126) — each
signal is evaluated under its own ratified discipline, and access is
admitted only if every applicable signal admits. The contradiction
resolves as an intersection across sources (Determination 4): the
least-admitting consistent resolution. No cross-discipline
restrictiveness ordering exists or is needed, and none may be invented.

Fail-closed denial is ratified at five corpus points — the ADR-0126
fail-closed filter discipline, ADR-0128 V-2, ADR-0130 XB-3, ADR-0131
V-B and ADR-0131's governed-artefact record discipline. This model
makes fail-closed the **single failure semantics of visibility**: no
context-dependent, fail-open or best-effort denial posture exists at
architectural grade, and any future access surface inherits this
failure semantics or does not exist (Determination 3).

### Determination 10 — The Sharing And Subscription Authorisation Mechanics (Policy Side Of V-1…V-4)

**The policy mechanics ADR-0127 and ADR-0128 route to this record are
authored here as evaluation-side structures: snapshot-sharing
authorisation and subscription audit tiers — expressed as governance-
owned policy, evaluated by the mechanics of Determinations 3 and 8,
and never carrying authority themselves.**

```text
Snapshot-Sharing        sharing authorisation for context
Authorisation           snapshots operates under the ratified
                        ADR-0127 snapshot Visibility Classes:
                        a Private snapshot is shareable only
                        under explicit governance-authorised
                        policy; a Shared snapshot is shareable
                        under the sharing policy that its
                        class references; a Collection snapshot
                        is shareable within the collection's
                        governance-profile configuration; the
                        Mesh class is reserved and inactive —
                        no sharing mechanics are authored for it
                        (CAND-0135-NQ2 posture)
                        sharing never widens: a recipient's
                        access is evaluated under the
                        recipient's own governance context,
                        fail-closed (V-3 resumption discipline)

Subscription Audit      visibility outcomes in subscription and
Tiers                   notification delivery are recorded under
                        the ADR-0124 four-tier audit taxonomy;
                        tier selection is policy-driven; denial
                        records are content-free (V-2); the
                        audit record binds to the notification
                        lineage (ADR-0128 lineage-derived
                        notification state) and never pastes the
                        delivery event's evaluation forward
```

Both mechanics are evaluations, not authorities: a sharing
authorisation expresses what governance permits and is enforced by
evaluation under the recipient's own context; an audit tier expresses
how governance records the instrument's outcomes. Neither grants,
extends or exempts visibility.

### Determination 11 — Open-Question Dispositions

**Every open item touching visibility is recorded with its standing
ownership intact; nothing is silently resolved, silently closed or
silently reassigned.**

```text
F11-OQ2   Open    provenance exchange boundaries — owned by
                  CAND-0139/0140 jointly (ADR-0130
                  Determination 10); the ADR-0130 floor and
                  minimisation discipline (F:11.27) are consumed
                  read-only; this model authors the visibility-
                  evaluation side of boundary behaviour only
                  (Determination 6); the provenance rules —
                  mandatory, optional, restricted and private
                  provenance at the boundary — remain undecided
                  and jointly owned
F11-OQ3   Open    shared-reference lifecycle — owned by CAND-0139
                  per ADR-0130 Determination 10; NOT discharged by
                  this candidate; it is exchange doctrine outside
                  this commission's scope; ownership stands as
                  recorded and is flagged for authority
                  reconciliation or explicit commissioning
                  direction (see Follow-On F-5)
F11-OQ4   Open    subscription scale — owned by CAND-0139 per
                  ADR-0130 Determination 10; NOT discharged here;
                  the visibility-relevant scale surface (how
                  subscription scale interacts with delivery-
                  time visibility evaluation) is bounded by
                  Determination 3; operational volume governance
                  remains CAND-0144's under ADR-0128 O-3 — the
                  boundary is coordination, not absorption
F11-OQ5   Open    exchange event taxonomy — owned by CAND-0139 per
                  ADR-0130 Determination 10; NOT discharged here;
                  stands as recorded, flagged with F11-OQ3/OQ4/OQ7
F11-OQ7   Open    imported-engram freshness signalling — owned by
                  CAND-0139 per ADR-0130 Determination 10; NOT
                  discharged here; stands as recorded, flagged
                  with F11-OQ3/OQ4/OQ5
F11-OQ1   Open    governance mapping representation — owned by
                  CAND-0140; consumed read-only
F11-OQ8   Open    trust scoring/evolution — owned by CAND-0140;
                  consumed read-only
CAND-0135-NQ1  Open   a sixth provenance class — routed to an
                  explicit ADR-0126 amendment decision owned by
                  the ECOS-F Architecture Authority; no class is
                  created or assumed here; no successor may
                  assume a sixth class exists
CAND-0135-NQ2  Open   reserved Mesh snapshot Visibility Class
                  activation — requires an explicit ADR-0127
                  amendment; the class remains reserved and
                  inactive; the class-agnostic mechanics
                  framework of Determinations 2, 3 and 10 is the
                  policy-mechanics side ADR-0130 notes "may be
                  authored with CAND-0139"; no mesh-specific
                  sharing mechanics are authored, because that
                  would presume the amendment; no successor may
                  assume the class is active
CAND-0135-NQ3  Open   deep cross-lattice traversal bounds —
                  deferred without an owner until explicitly
                  claimed; noted, untouched
DA-FC1   Deferred  analytics-informed configuration feedback —
                  Deferred, owned by the ECOS-F Architecture
                  Authority; the feedback prohibition stands and
                  is untouched by this model (ADR-0131)
F9-FC5   Resolved  Discovery Analytics — resolved by ADR-0131;
                  untouched
```

The F11-OQ3/OQ4/OQ5/OQ7 posture is deliberate: their ownership was
recorded against the CAND-0139 register entry when the entry carried
exchange-doctrine scope; the Wave 9 commission authorises the
Visibility Model, not exchange doctrine. Discharging them here would
be silent scope extension. Recording them as standing-and-flagged is
the register discipline the corpus already practises.

### Determination 12 — Successor Consumption Contracts And Boundary Preservation Record (CQ-10)

**Successor ownership is explicit, non-overlapping and bounded by the
ratified corpus; every owning ADR's visibility doctrine is consumed
unchanged.**

```text
CAND-0140 (Governance Trust Models)
    Consumes: visibility and trust are independent (AB-06); no
    trust posture widens, relaxes or exempts visibility; per-fabric
    trust is consumed through ADR-0130 unchanged; F11-OQ1/OQ8 are
    consumed read-only. CAND-0140 may not define visibility policy,
    may not couple trust level to visibility outcome, and may not
    introduce a trust-based visibility class.

CAND-0143 (Persistence and Recovery)
    Consumes: visibility classification is governance metadata
    persisted with its governed artefact; lineage
    reconstructability (Full/Partial/Unavailable) extends to
    visibility classification state as recorded governance
    metadata; recovery never widens visibility — a recovered
    artefact resumes under current governance evaluation, never its
    historical outcome; ADR-0129's O-1…O-3 recovery obligations are
    consumed unchanged.

CAND-0144 (Operational Durability)
    Consumes: enforcement consistency under load and degradation
    (the ADR-0129 R-2 operational handoff); the fail-closed
    discipline bounds every operational posture — no operational
    mechanism may expose what visibility denies, and no drop occurs
    without a content-free record; subscription and exchange volume
    governance remains operational (ADR-0128 O-3; ADR-0130 F-3) —
    coordination with F11-OQ4, not absorption; unavailability records
    remain distinct from denial under operational stress.

CAND-0145 (Operational Governance and Knowledge Health)
    Consumes: the aggregate visibility discipline (V-A…V-D) and the
    governed-artefact record discipline apply to knowledge-health
    and vitality records exactly as to analytics records; no
    observational or operational exemption exists; knowledge-health
    metrics obey visibility as governed artefacts.

DF-A / DF-B / DF-C (Distributed Fabric cluster)
    Consumed by reference: fabric-identity semantics primary venue
    DF-A (Determination 6); node participation (DF-B) enforces and
    never defines visibility (ADR-0129: nodes enforce, governance
    defines, CAND-0139 authors); placement (DF-C) never widens,
    shapes or localises visibility — placement neutrality extends to
    visibility; no member of the cluster may introduce a parallel
    visibility model.
```

Boundary preservation record — each owning ADR consumed unchanged:

```text
ADR-0124    the Visibility instrument, the four governing
            instruments, the six authority classes, the
            independent-axis doctrine, the audit taxonomy and the
            F7-OQ3 deferral are consumed unchanged; this model
            authors mechanics, never authority
ADR-0125    collection identity, Membership ≠ Ownership,
            Collection ≠ Authority and the pre-understanding
            filter discipline are consumed unchanged
ADR-0126    the canonical pipeline, the multi-collection
            enforcement semantics, monotonic narrowing, fail-closed
            denial, the Filter Trail provenance class and the five
            provenance classes are consumed unchanged
ADR-0127    the six-class context family, the immutable-state
            discipline and the four snapshot Visibility Classes —
            including the reserved Mesh class — are consumed
            unchanged
ADR-0128    the ranking doctrine, the nine surfaces, the no-tenth-
            surface rule and the delivery-time rules V-1…V-4 are
            consumed unchanged; the mechanics authored here are the
            policy side V-4 names
ADR-0129    partitioning, requester-relative enforcement, node
            non-definition, degrade-or-suspend and the reserved
            Mesh class are consumed unchanged
ADR-0130    XB-1…XB-6, per-fabric trust, the provenance floor and
            the unavailability/denial distinction are consumed
            unchanged
ADR-0131    the V-A…V-D aggregate discipline, the governed-artefact
            record discipline, the no-observational-exemption rule
            and DA-FC1 are consumed unchanged
ADR-0132    the contradiction and re-evaluation record
            classification and the no-exemption, no-new-class
            posture are consumed unchanged
```

## Non-Goals

This model does not define:

```text
Governance authority, authority classes, instruments, promotion,
    challenge or delegation mechanics — beyond consuming the
    Visibility instrument's authority unchanged (ADR-0124; AB-01)
RBAC, permission matrices, role definitions or delegation policy
    mechanics (the GOV programme — F7-OQ3)
Trust models, trust scoring, trust evolution or governance alignment
    (CAND-0140 — AB-06)
Discovery pipeline mechanics, goal types, scopes or materialisation
    policies (ADR-0126 — AB-02)
Discovery Context structures, weighting, decay or snapshot identity
    (ADR-0127)
Ranking strategies, composition modes or the subscription lifecycle
    (ADR-0128)
Distributed execution, partitioning or failure-posture mechanics
    (ADR-0129)
Exchange agreements, agreement artefact classes, provenance rules at
    the boundary (F11-OQ2 remains jointly open), or exchange event
    taxonomy (F11-OQ5 stands as recorded)
Analytics observation mechanics or the feedback path (ADR-0131;
    DA-FC1 stands)
Knowledge-health metrics, vitality scoring or lifecycle governance
    (CAND-0145)
Persistence, tiering or recovery mechanics (CAND-0143)
Operational durability, retention, volume governance or rate controls
    (CAND-0144)
Distributed Fabric Foundations, node and mesh membership, or the
    Placement Policy Framework (DF-A / DF-B / DF-C)
A new visibility class, a sixth provenance class, a tenth ranking
    surface, a new goal type, a new instrument, a new authority class
    or new exchange semantics — each requires an explicit amendment
    to its owning ADR
Activation of the reserved Mesh snapshot Visibility Class
    (CAND-0135-NQ2 — an explicit ADR-0127 amendment)
Storage, indexing, caching or evaluation technologies of any kind
    (ADR-0120 storage-represents doctrine; technology neutrality)
```

## Consequences

### Benefits

```text
B-1  Visibility becomes a first-class architectural concern with a
     ratified identity, taxonomy, evaluation model, propagation
     discipline and failure semantics — implementers derive one
     procedure instead of reconciling five disciplines ad hoc.
B-2  The composition principle (Determination 4) states what the
     corpus implied but never said: union within one authority,
     intersection across authorities and sources — the ADR-0126
     R-2 conflation risk acquires a ratified textual defence.
B-3  Evaluation timing is stated as a general rule with an
     exhaustive access list (Determination 3), closing the
     "unratified sixth path" gap before any future access mechanism
     opens it.
B-4  Derived artefact visibility is unified (Determination 5):
     analytics aggregates, snapshots, materialised discovery and
     re-evaluation records all inherit the same discipline, and no
     exemption survives.
B-5  The Wave 9 successors can author: CAND-0140, CAND-0143,
     CAND-0144 and CAND-0145 receive ratified contracts, and the
     distributed-fabric cluster composes with a ratified visibility
     model rather than an empty space.
B-6  Class sets are declared closed per owning ADR with explicit
     amendment paths (NQ1, NQ2 postures) — silent class growth is
     structurally fenced rather than merely discouraged.
```

### Costs

```text
C-1  Evaluation at every point of access is a permanent
     architectural cost — the corpus already pays it at delivery
     (V-1), consumption (V-D) and discovery (ADR-0126); this model
     generalises the obligation rather than introducing it.
C-2  Classification recording becomes an obligation on every
     creation and derivation path — governance metadata must be
     recorded at artefact birth, not retrofitted.
C-3  Audit and denial recording adds provenance volume at every
     governed surface, as ADR-0130's T-2 already records for
     exchange; the cost is bounded by policy-driven tier selection.
```

### Trade-offs

```text
T-1  The never-cached-past-the-event discipline trades performance
     for requester-relative invariance; evaluation load under scale
     is operational (CAND-0144) and may never be optimised by
     weakening the discipline.
T-2  Fail-closed-everywhere trades availability for safety;
     missing, ambiguous or unevaluable visibility denies even where
     a reasonable heuristic would admit — the corpus pays this at
     every ratified boundary and this model makes it universal.
T-3  Class-closedness trades flexibility for boundary stability: the
     Mesh class stays inactive until an explicit ADR-0127 amendment
     (CAND-0135-NQ2), exactly as ADR-0130's T-6 records.
T-4  The union/intersection asymmetry is preserved, not smoothed:
     implementers must hold two composition regimes in one model.
     The principle of Determination 4 is the teaching aid, not a
     simplification.
T-5  Denying unclassified artefacts by default imposes an
     operational completeness obligation: every governed artefact
     must carry resolvable classification or be invisible.
T-6  The mechanics-without-authority split requires implementers to
     keep governance decisions and evaluation mechanics structurally
     separate; the convenience of merging them is foreclosed by
     design.
```

## Risks

```text
R-1  Composition conflation: implementers may union across
     boundaries or intersect within one authority, inverting the
     ratified asymmetry. Mitigation: Determination 4's principle and
     per-instance citations; the Filter Trail provenance class
     records which discipline applied (ADR-0126 R-2 defence).

R-2  Stale-evaluation drift: caching or locally materialising
     visibility outcomes breaks requester-relative invariance.
     Mitigation: the never-cached-past-the-event rule
     (Determination 3) and the ADR-0129 current-state requirement;
     enforcement consistency is CAND-0144's to carry operationally.

R-3  Authority creep: mechanics could accrete de facto authority —
     policy expression shapes becoming decisions. Mitigation: the
     AB-01 boundary record, the structural mechanics/authority split
     (Determination 8), and ADR-0124's audit taxonomy making every
     outcome attributable to the instrument.

R-4  Class proliferation: demand for new visibility kinds (per-team,
     per-project, per-agreement) invites silent class growth.
     Mitigation: the closed-per-owning-ADR rule (Determination 2);
     new classes require an explicit amendment to the owning ADR,
     as with NQ1 and NQ2.

R-5  Exemption pressure: operational, analytics and re-evaluation
     surfaces will request observational exemptions for
     convenience. Mitigation: the corpus prohibits exemptions in
     three places (ADR-0129, ADR-0131, ADR-0132) and Determination 5
     enumerates every derived class under the same discipline.

R-6  Open-item drift: F11-OQ3/OQ4/OQ5/OQ7 stand recorded against
     CAND-0139 but are not discharged here; unowned or ambiguously
     owned growth between ratifications is a live risk (ADR-0130
     R-4 analogue). Mitigation: Determination 11's explicit posture
     and Follow-On F-5 flag the ownership question to the authority.

R-7  Evaluation load: requester-relative, current-state evaluation
     at every access, at every node, at every boundary is
     expensive at scale. Mitigation: the architecture ratifies the
     discipline, not the cost envelope — operational sizing belongs
     to CAND-0144 without weakening the fail-closed and
     never-cached disciplines (ADR-0128 R-5 precedent).
```

## Alternatives Rejected

### AR-1 — Status Quo (OC-1)

Why not: the gap is load-bearing and the corpus routes mechanics to
this record six times (D-2); ADR-0126's own risk register records
composition conflation as a live failure mode that only a ratified
stated principle can defend; and every Wave 9 successor would author
against unratified concepts. Ad hoc reconciliation is the drift the
serial commissioning process exists to prevent.

### AR-2 — Centralised Policy Artefact Class (OC-2)

Why not: it invents an artefact class and an evaluation construct the
corpus does not ratify, conflates expression with classification, and
contradicts ADR-0129's ratified distributed enforcement — enforcement
at every contributing node, never a privileged coordinator. It would
also centralise governance state behind a single engine, converting
node-outage into visibility-outage.

### AR-3 — Evaluation-Time-Only Visibility (OC-3)

Why not: ADR-0127 ratifies recorded snapshot classes; V-A requires
recorded source visibility for aggregate eligibility; lineage, audit
and Filter Trail provenance all presuppose recorded state. The
recorded/evaluated distinction (Determination 3) is the ratified
structure; deleting the recorded half deletes ratified doctrine.

### AR-4 — Static Classification-Only Visibility (OC-4)

Why not: it violates V-1, V-D, the ADR-0126 request-time filter and
the ADR-0129 current-state requirement — the four most explicitly
ratified evaluation disciplines in the corpus. Recorded
classification is the input to evaluation, never its substitute;
treating it as the outcome would freeze governance state into
artefacts and break requester-relative invariance (D-6).

### AR-5 — Federated Visibility Authority (OC-5)

Why not: it unions visibility across the exact boundary the corpus
intersection-admits (XB-2), federates the authority ADR-0124 never
delegates (XB-6), and repeats the inversion ADR-0129 already rejected
in its OC-5 (node-defined visibility). Per-fabric evaluation is the
ratified trust posture; a unified visibility plane is trust laundering
through policy.

### AR-6 — Fail-Open Or Context-Dependent Visibility (OC-6)

Why not: fail-closed is ratified in five places and every denial
discipline records content-free denials so that failure is safe by
construction; a context-dependent fail-open posture would make
visibility depend on operational state, breaking requester-relative
invariance (D-6) and creating the silent-exposure failure mode the
corpus denies at every boundary. Usability pressure is answered by
policy and operational tooling, never by opening the denial posture.

### AR-7 — Per-Subsystem Visibility Semantics (implicit OC-1 variant)

Why not: five ratified disciplines already exist precisely because
per-subsystem semantics were authored piecemeal; a sixth would
compound the problem this commission exists to close. The taxonomy of
Determination 2 is the single frame the subsystems already, in
effect, share — ratifying it costs nothing but naming.

## Follow-On Considerations

- **F-1 Ratification closure.** The follow-on disposition of the
  authoring commission (quality review → readiness determination →
  authority disposition) completed on 2026-11-12: this record is
  ratified and promoted as ADR-0133, and the visibility-mechanics
  ownership routed by ADR-0126, ADR-0127, ADR-0128, ADR-0129, ADR-0131
  and ADR-0132 is formally closed by the ratifying act recorded in the
  evidence basis.

- **F-2 CAND-0140 (Governance Trust Models)** consumes Determinations 8
  and 12: the trust boundary is independence, not coupling; trust never
  substitutes for visibility evaluation and never widens reach; F11-OQ2
  is jointly owned with this record (the visibility-evaluation side is
  authored here; the provenance rules remain jointly open) and
  F11-OQ1/OQ8 remain read-only to this record.

- **F-3 CAND-0143 (Persistence and Recovery)** consumes Determination
  12's persistence contract — visibility classification as persisted
  governance metadata with lineage reconstructability — and ADR-0129's
  O-1…O-3 recovery obligations unchanged; recovery must never widen
  visibility or resurrect a visibility outcome cached past its event.

- **F-4 CAND-0144 (Operational Durability)** owns the durability and
  workload envelope for visibility evaluation as a workload class and
  must acknowledge at commissioning: the ADR-0128 O-3
  subscription-volume governance flag, the ADR-0130 F-3 delivery
  obligations, enforcement consistency under load (the ADR-0129 R-2
  handoff), the input/outcome caching distinction ratified in
  Determination 3 (inputs persist as governance records; outcomes bind
  to one access event and are never cached), and the F11-OQ4
  coordination boundary recorded here.

- **F-5 F11-OQ3/OQ4/OQ5/OQ7 ownership** is flagged for authority
  attention (Determination 11): their recorded owner is the CAND-0139
  register entry, their subject matter is exchange doctrine, and this
  commission's scope was visibility. They remain Standing, Owned, Not
  Discharged; the ownership question — explicit recommissioning
  direction or an ownership reconciliation at the next register
  reconciliation — is an authority matter, flagged and not resolved.

- **F-6 CAND-0135-NQ1 (sixth provenance class) and CAND-0135-NQ2 (Mesh
  snapshot Visibility Class activation)** remain the two explicit
  amendment paths adjacent to this record; both route to the ECOS-F
  Architecture Authority; no successor may assume either is exercised,
  and this record neither activates the Mesh class nor adds a
  provenance class.

- **F-7 Fabric-identity semantics** route primarily to the Distributed
  Fabric Foundations ADR (DF-A) per ADR-0130's Multiple-Lattices
  resolution; ADR-0130's reference to CAND-0139 as a fabric-identity
  venue is consumed here for the visibility-evaluation side only
  (Determination 6); this record does not author fabric identity, and
  DF-A/DF-B/DF-C placement decisions must remain visibility-neutral.

- **F-8 Register updates** — the ECOS-F-01…ECOS-F-04 register title and
  family assignment for this cross-cutting candidate and the
  successor-contract lines for CAND-0140/0143/0144/0145 — are register
  matters for the authority at the next reconciliation, together with
  the routed-venue label mapping: pre-reconciliation ECOS-F-01 and
  ECOS-F-02 references to "CAND-0139 (Knowledge Exchange Modes and
  Agreements)" designate this ratified record (ADR-0133, Visibility
  Model).

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — 'Mesh' Terminology Disambiguation (ADR-C10, Medium)

The word "Mesh" is used in this ADR in a different sense from its use
in IA-09 Registry Federation And Mesh Resolution Contract
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`).
This clarification disambiguates the two referents; neither usage is
corrected, restricted or amended.

- **"Mesh (estate)"** — the intra-fabric distributed fabric of nodes
  and registries, governed by IA-09 §1.4 (Mesh Authority Principle,
  L113–123) and §2 (Mesh Artefacts, L125–215).
- **"Mesh snapshot"** — the reserved snapshot Visibility Class — a
  **sharing-posture class** for snapshots, recorded in this ADR at
  Determination 11's disposition of CAND-0135-NQ2 (body, L1086–1095;
  Determination 11 begins at L1038), where the class is ratified as
  reserved and inactive. (The ACA-08 register cited ~L1081–1095; on
  verification the substantive CAND-0135-NQ2 entry sits at L1086–1095,
  cited here.)

This is a same-word-different-referent situation. Both usages remain
correct in their own plane: IA-09's "Mesh" names the distributed
fabric estate; this ADR's "Mesh" names a snapshot sharing posture
toward that estate. No ratified visibility behaviour changes.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis
ACA-08 execution record (cited conflict ID ADR-C10; O2/O8); Mutation
type: addendum only.

### ACA-10 Scoping Annotation — Resolution Failure Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

This ADR's fail-closed failure behaviour (Determination 9, body L938–992) retains full authority unchanged.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review: Visibility fails closed (ACA-10 D-2) — visibility uncertainty never grants access; Authority and Governance fail closed (ACA-10 D-1, D-3); Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and may degrade according to policy (ACA-10 D-4), as expressed by PSU-006.16–.18 and PSU-007.15. The boundary (ACA-10 D-6) places these postures on complementary planes, not in contradiction: fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control, Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation, Availability.

Composition with this ADR: resolution degradation never constitutes or implies visibility admission. A degraded, stale or unresolved resolution outcome is unavailable/unresolved — not visible — consistent with "Unavailable ≠ Denied" (Determination 9, L967–973). Under ACA-10 D-5, degraded resolution outcomes must remain explicitly identifiable as Partial / Fallback / Incomplete / Unresolved / Stale; that requirement lives on the availability (resolution) plane, and this ADR's discipline of recording unavailability distinctly from denial is the enforcement-side complement preventing such outcomes from being converted into visibility outcomes.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators Determination 9 L938–992 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
