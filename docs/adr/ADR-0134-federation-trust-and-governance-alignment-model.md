CAND-0140
Federation Trust and Governance Alignment Model

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Federation Trust and Governance Alignment
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model); ADR-0130 (Federated Discovery Exchange Model); ADR-0131 (Discovery Analytics Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0133 (Visibility Model)
 Blocks: None (authorises CAND-0141 (Bridge Lattice Pattern), CAND-0143 (Knowledge Lifecycle and Storage Tiering), CAND-0144 (Preservation, Snapshot, Backup and Recovery Model), CAND-0145 (Operational Governance and Knowledge Health) and the distributed-fabric successor contracts DF-A/DF-B/DF-C, which evaluate federation trust and governance alignment under this model)
 Source Candidate: .fugue/work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0134 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0134 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0134; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; Trust ratified as a first-class federation governance concern of the ECOS-F corpus — a governed, per-fabric posture of capability confidence between fabrics recorded in agreement-anchored Trust Posture Records — with the negation set ratified and structurally enforced throughout (Not Authority, Not Governance, Not Visibility, Not Acceptance, Not A Ranking Input, Not Transferable, Not Derived From Observation Alone) together with the remediated Not Transitive property (trust does not compose across holders; no agreement between two fabrics means no trust posture between them; transitive inference prohibited); the five-level directed trust taxonomy from F:11.15 ratified (None, Low, Moderate, High, Equivalent) with Equivalent posture independence from Alignment Level 1 preserved — alignment and trust remain independent inputs, Level 1 alignment may coexist with lower trust posture, and trust posture may be reduced without alignment change; the evaluation discipline ratified — evaluation at use under the current record state, event-bound outcomes, never cached past an event, per-fabric evaluation and fail-closed — with four evaluation points ratified complete (exchange admission, response detail, federation behaviour, import weighting) and three named prohibited evaluation failures (stale-posture evaluation, symmetric inference, transitive inference); Trust ≠ Authority ratified with its five consequences (verdicts are provenance, alignment is not merger, trust never governs, challenge reaches trust, breach is governance) — no authority leakage, no trust-based acceptance, no governance replacement, no trust federation; Governance Alignment ratified as a distinct governed concern with the Alignment Record and the four alignment levels consumed unchanged from ADR-0130/F:11.12 (Level 0 No Trust, Level 1 Governance Equivalence, Level 2 Governance Mapping, Level 3 Governance Negotiation), resolving F11-OQ1 with the record representation fixed herein and governance mapping semantics retained by the GOV programme (F7-OQ3); the Trust Event taxonomy ratified (Established, Reassessed, Adjusted, Suspended, Terminated) with the remediated Event Co-Occurrence Discipline (lifecycle-boundary, record-state and capability-state event families; cross-family co-occurrence under a single governance act; at least one event per posture change; Adjusted never independent — only as the recorded outcome of Reassessed or of an agreement amendment; Terminated terminal with no future Reassessed, Adjusted or Suspended events; every event records outcome and provenance), resolving F11-OQ8; federation participation ratified as capability gating only — trust and alignment gate exchange capability without redefining discovery, exchange, analytics, re-evaluation or visibility doctrine (no new discovery goal types, no new ranking surfaces, no trust-based visibility behaviour); the single conjunctive composition point with ADR-0133 ratified — the capability gate and the visibility gate remain conjunctive, neither substitutes for the other, and trust never widens visibility; XB-1…XB-6 consumed unchanged with No Trust Transfer, No Acceptance Transfer and No Authority Federation preserved; ADR-0124, ADR-0129, ADR-0131 (analytics observes trust and never defines it — DA-FC1 stands), ADR-0132 (the trigger set is closed and not extended by trust events) and ADR-0133 consumed unchanged; F11-OQ2 remains Open, jointly owned (ADR-0133/ADR-0134) and partially authored — this record authors the trust-evaluation side only, and the agreement-artefact boundary rules remain jointly open; successor contracts ratified — CAND-0141 bridge alignment posture (F11-OQ6 resolves within it), CAND-0143 persistence of Trust Posture and Alignment Records at contract grade with recovery restoring recorded state and never re-evaluating it, CAND-0144 breach-response realisation of the event taxonomy with degradation never silently relaxing trust, CAND-0145 metrics from the two record classes with no feedback (DA-FC1), and DF-A/DF-B/DF-C fabric-identity lineage and placement neutrality; monitoring items recorded at disposition — O-1 F11-OQ2/agreement-artefact compounding, O-2 register updates, O-3 DF-A fabric-identity lineage, O-4 CAND-0144 breach-response contract completeness; no promotion-time editorial application of architectural substance; F:7, F:10 and F:11 remain unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model-quality-review.md` (quality assessment: 48/50 PASS — Strong ADR; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical findings; no Major findings; three Minor findings F-1 (Trust Event Co-Occurrence Discipline unspecified in Determination 8), F-2 (non-transitive trust implicit rather than explicit in Determinations 2 and 4) and F-3 (Equivalent posture wording readable as alignment-granted trust in Determination 2) — all remediated under the authority Remediation Act and verified landed in the candidate text; no outstanding remediation; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-10 all PASS/SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0134 confirmed as the next free corpus identifier with ADR-0133 the highest ratified; all remediations verified landed and re-tested — Not Transitive load-bearing, Event Co-Occurrence Discipline coherent, Equivalent Posture independence preserved; F11-OQ1/F11-OQ8 resolutions verified; F11-OQ2 verified Open, jointly owned and partially authored; F11-OQ3/OQ4/OQ5/OQ7 and CAND-0135-NQ1/NQ2 standing verified; carried observations O-1…O-4)
    - ECOS-F Wave 9 Phase 2 Commission — CAND-0140 Federation Trust and Governance Alignment Model (ECOS-F Architecture Authority, 2026-11-12) — authorising commission; the authority act for this authoring under serial commissioning. Establishes the authoritative model for Federation Trust, Trust Alignment, Trust Evaluation, Governance Alignment, Cross-Fabric Governance Relationships, Trust Evolution, Trust Provenance and Trust-Aware Federation Behaviour; directs commission questions CQ-01…CQ-10, authority boundaries AB-01…AB-06, explicit routed inputs F11-OQ1 and F11-OQ8, explicit non-goals (visibility behaviour ADR-0133; persistence CAND-0143; operational durability CAND-0144; knowledge health CAND-0145; DF-A/DF-B/DF-C; no new authority classes, governance instruments, discovery goal types, ranking surfaces, trust-based visibility overrides or trust-based acceptance transfer), and target ratification identifier ADR-0134
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; trust acquires no canonical-definition, stewardship or acceptance authority herein — Trust ≠ Authority is preserved from the root seam map)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge with canonical identity, lifecycle, authority and immutability rules; trust classification is federation governance metadata about capability between fabrics, never knowledge content, and never mutates an Assertion)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines independent of federation trust; a trust posture is not a status signal and a status signal is not a trust rule)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; linkage is service-mediated and never embedded; trust never redefines relationship identity or lifecycle; trust evidence may be expressed through ratified relationship structures only)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; trust never interprets or extends predicate meaning; the ratified participation set is consumed unchanged)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms are non-authoritative; no trust storage, scoring or evaluation technology is selected herein)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; trust evaluation is a governance-context discipline, never an interpretation preference standing in for governance)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; imported engrams remain subject to local governance and trust evaluation after import (F:11.5); trust never substitutes for engram acceptance)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; understanding outcomes may serve as trust evidence under the closed evidence classes; trust consumes understanding outcomes and never performs interpretation)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; Governance owns Trust, Authority, Visibility, Policies, Promotion and Challenge and answers "what is permitted?"; six authority classes (Acceptance, Review, Approval, Escalation, Replay, Evolution) exercised through four governing instruments (Visibility, Promotion, Challenge, Delegation); trust consumes governance outcomes and never replaces governance — no new authority classes, no new governance instruments, no new authority acts created herein; formal RBAC, permission matrices and delegation policy mechanics remain deferred to the GOV programme (F7-OQ3), which also retains governance mapping semantics beyond the record representation fixed herein for F11-OQ1)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collection holding never confers trust; trust is a fabric-to-fabric concern, not a collection concern)
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input, canonical, non-reorderable, monotonic narrowing, fail-closed; trust may influence federation posture at the exchange boundary and never redefines discovery execution, goal types or pipeline positions; no trust-based discovery self-authorisation)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; six-class context family; four snapshot Visibility Classes with the Mesh class reserved and inactive (CAND-0135-NQ2); trust is not a snapshot Visibility Class and does not activate the reserved Mesh class)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets with the six negations, the nine read-only input surfaces and the no-tenth-surface rule; trust is not a ranking surface and never becomes a tenth ranking input; subscription trust-sensitive delivery consumed unchanged from the ratified V-1…V-4 delivery-time visibility discipline)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; visibility enforced at every contributing node, requester-relative, never delegated, distributed away or node-defined; trust is likewise per-fabric and never node-defined or node-transferred; the R-2 input/outcome binding discipline is the pattern for trust event records)
    - `docs/adr/ADR-0130-federated-discovery-exchange-model.md` (ratified — exchange is a boundary-composed concern; XB-1…XB-6 boundary composition rules consumed unchanged — XB-1 source-enforced visibility, XB-2 intersection admission, XB-3 fail-closed denial, XB-4 monotonic narrowing, XB-5 ranking boundary preservation, XB-6 authority boundary preservation; per-fabric trust with No Trust Transfer, No Acceptance Transfer, No Authority Federation ratified as fixed doctrine; governance alignment gates capability with Level 0 denying discovery entirely (F:11.12); alignment levels 0–3 consumed unchanged; Observation/Import/Authority binding points consumed unchanged; this candidate claims and resolves the two concerns routed by Determination 10 — F11-OQ1 (governance mapping representation) and F11-OQ8 (trust scoring and evolution) — and authors the trust-evaluation side of F11-OQ2, which remains jointly owned with ADR-0133/CAND-0139 for the agreement-artefact boundary)
    - `docs/adr/ADR-0131-discovery-analytics-model.md` (ratified — Discovery Analytics = read-only observation capability over the discovery layer; analytics may observe trust posture records and may never define, derive or produce trust semantics; the DA-FC1 prohibition stands — no observation→governance-input conversion, so analytics observation is never trust evidence)
    - `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` (ratified — Mesh Re-Evaluation = the event-driven knowledge reassessment capability with the seven negations; governance outcomes enter as evidence through Contradiction → Evidence → Review, never → Decision; trust may consume ratified governance review outcomes as evidence under the closed evidence classes and never replaces review, challenge or escalation; the ADR-0132 trigger set is closed and not extended by trust events)
    - `docs/adr/ADR-0133-visibility-model.md` (ratified — Visibility = the Governed Determination Of What May Be Seen with the seven negations including Not Trust; classification recorded, evaluation at access, current governance state, never cached past event; Determination 10 routes trust to CAND-0140 with independence — trust never widens visibility, trust is never coupled to a visibility outcome and no trust-based visibility class may be introduced; Determination 11 records F11-OQ2 as jointly owned CAND-0139/0140; the successor contract of Determination 12 binds this candidate to not define visibility policy, not couple trust level to visibility outcome and not introduce a trust-based visibility class)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0140 entry — Federation Trust and Governance Alignment Model; foundational federation governance concern per the Wave 9 Phase 2 Commission; Group EX position)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (clustering record; family assignment for this candidate to be recorded by the register — the commission classifies it as a foundational federation governance concern within the Knowledge Exchange family)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (dependency graph — CAND-0140 downstream of the ratified Governance, Discovery, Exchange, Analytics, Re-Evaluation and Visibility tracks; consumers CAND-0141, CAND-0143, CAND-0144, CAND-0145 and the distributed-fabric cluster)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0140 confirmed as the Wave 9 Phase 2 commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — reconciliation act; wave authoring retired in favour of serial single-candidate commissioning; the register state this candidate composes against is post-reconciliation
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; governance mapping and trust policy mechanics deferred to the GOV programme (F7-OQ3). Unratified corpus, consumed by reference and never ratified or redefined herein)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 — §3/F:10.1 system boundaries and ecosystem model; §4/F:10.2 lattice capability model; independent-fabric autonomy and per-fabric capability posture. Unratified corpus, consumed by reference)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md` (F:11 — §10/F:11.8 trust survives exchange through provenance preservation; §11/F:11.9 default-deny exchange posture; §13/F:11.17 imported knowledge remains subject to local governance, trust evaluation and re-evaluation; §14/F:11.19–F:11.20 exchange modes are governance-driven and trust-driven rather than connectivity-driven; §15/F:11.12 governance alignment levels 0–3 and §15/F:11.15 trust scale — trust extends capability, governance constrains capability; §16/F:11.16 federation agreements and §16/F:11.30–F:11.32 agreement breach, revocation and termination behaviour. Unratified corpus, consumed by reference)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0140 is promoted as
ADR-0134, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

# ADR-0134 — Federation Trust and Governance Alignment Model

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED;
Promotion Status: AUTHORISED as ADR-0134; Effective Date: 2026-11-12).
Promoted from
`.fugue/work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and three Minor findings (F-1 Trust Event
Co-Occurrence Discipline in Determination 8, F-2 non-transitive trust
made explicit in Determinations 2 and 4, F-3 Equivalent posture wording
clarified in Determination 2) remediated under the authority Remediation
Act and verified landed before review close; the readiness determination
recorded readiness findings RD-01…RD-10 all PASS with READINESS STATUS
READY and re-tested all remediations in the candidate text. No
promotion-time editorial application of architectural substance was
required: the ratified-baseline block in the Context section already
records ADR-0115 through ADR-0133 as ratified.

The commission directs that federation trust and governance alignment be
authored without reopening previously ratified behaviour. This candidate
therefore treats every ratified boundary discipline — the ADR-0130
exchange rules XB-1…XB-6 with per-fabric trust, no trust transfer, no
acceptance transfer and no authority federation, the ADR-0124 governance
authority structure and the ADR-0133 visibility model — as fixed inputs
and authors the federation trust and alignment model around them.

One open-item posture is recorded and must not be silently resolved:

- **F11-OQ2** (provenance exchange boundaries) is owned by
  ADR-0133/CAND-0139 and this record jointly per ADR-0130 Determination
  10. This record authors the trust-evaluation side of boundary
  behaviour only; the agreement-artefact boundary rules remain jointly
  open.

## Context

The discovery, exchange, analytics, re-evaluation and visibility
layers are ratified:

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
ADR-0133    Visibility Model
```

The ratified corpus treats trust as real and load-bearing — but
deliberately leaves its mechanics undefined. Five ratified records
consume a per-fabric trust discipline without defining what trust is:

```text
ADR-0130    Determination 6 — trust is evaluated per fabric; trust and
            governance metadata cross the boundary read-only as
            provenance; trust never crosses as authority; governance
            alignment gates capability (Level 0 denies discovery
            entirely; Levels 1–3 permit discovery as bounded by the
            agreement and the trust posture, F:11.12); "trust extends
            capability; governance constrains capability — both per
            fabric" (F:11.15); the trust boundary is not Trust
            Federation, not Acceptance Transfer, not Governance
            Delegation, not a Validation Bypass
ADR-0131    analytics may observe trust-shaped behaviour; no consumer
            may convert an observation record or aggregate into a
            governance input (DA-FC1)
ADR-0132    cross-mesh behaviour: knowledge crosses, verdicts stay
            local; local trust, local acceptance, local authority
ADR-0133    Determination 10 — trust routes to CAND-0140 (AB-06):
            visibility and trust are independent concerns; no trust
            posture widens, relaxes or exempts visibility; no
            trust-based visibility class; the successor contract
            binds CAND-0140 to author trust without coupling trust
            level to visibility outcome
ADR-0129    requester-relative enforcement and the R-2 input/outcome
            discipline — the evaluation pattern this candidate
            extends to trust
```

Two routed inputs make this commission mandatory rather than
optional. ADR-0130 Determination 10 records:

```text
F11-OQ1   Open   governance mapping representation — owned by
                 CAND-0140; consumed read-only by ADR-0130
F11-OQ8   Open   trust scoring/evolution — owned by CAND-0140
```

and ADR-0133 Determination 12 fixes the successor contract this
candidate must honour:

```text
CAND-0140 (Governance Trust Models)
    Consumes: visibility and trust are independent (AB-06); no
    trust posture widens, relaxes or exempts visibility; per-fabric
    trust is consumed through ADR-0130 unchanged; F11-OQ1/OQ8 are
    consumed read-only. CAND-0140 may not define visibility policy,
    may not couple trust level to visibility outcome, and may not
    introduce a trust-based visibility class.
```

The source material consumed by reference only is F:11 (Knowledge
Exchange Model) — §10/F:11.8 trust survives exchange through
provenance preservation; §11/F:11.9 cross-organisational exchange
default-deny; §14/F:11.19–F:11.20 five exchange modes, governance- and
trust-driven rather than connectivity-driven; §15/F:11.12 governance
alignment levels 0–3 with the Bridge Lattice pattern; §18/F:11.15 the
five-level trust scale and the capability principle; §19/F:11.16
federation and exchange agreements with breach and termination
behaviour; §18 findings F:11.29 (trust and governance jointly
determine the effective exchange relationship) — and F:7 (Governance
Model) — §3/F:7.1 governance determines authority, trustworthiness,
visibility and acceptance; §5 role-based authority vs identity-based
attribution; §9/F:7.5 challenge initiates review; §11/F:7.4 delegation
as role permission; F7-OQ3 formal RBAC, permission matrices and
delegation policy mechanics deferred to the GOV programme. F:10
(Distributed Fabric Model) supplies the fabric-identity context this
candidate consumes but does not author. None of these sources is
ratified corpus; nothing herein ratifies or redefines them.

One adjacency must be named at the outset. ADR-0130 routes the
*agreement artefact classes* — the exchange agreements that trust
postures and alignment records reference — to the CAND-0139 register
entry. ADR-0133 (the ratified CAND-0139) did not author them; they
remain a standing obligation flagged for authority attention
(ADR-0133 disposition observation O-4, with F11-OQ3/OQ4/OQ5/OQ7).
This candidate consumes agreements as referenced inputs — the
agreement is the anchor a trust posture cites — and authors no
agreement artefact class itself.

## Problem Statement

Every federation-relevant decision in the ratified corpus consults
trust, and none can say what it is consulting. The gap is concrete:

```text
What trust is            the corpus says "per fabric", "extends
                         capability", "never transfers" — but never
                         defines the thing that is held, evaluated
                         or extended
What trust is not        trust sits beside authority, governance,
                         visibility, acceptance and provenance with
                         no ratified separation from any of them
How trust is represented no record class, no lifecycle, no identity;
                         ADR-0130 says trust and governance metadata
                         cross read-only as provenance without saying
                         what the metadata is
How trust evolves        F11-OQ8 records the void: the mechanism to
                         establish trust, confidence in trust and
                         trust evolution "requires future investigation"
How governance           F11-OQ1 records the parallel void: alignment
  alignment is           may be achieved through equivalence, mapping
  represented            or negotiation (F:11.21), but "the formal
                         representation of governance mappings remains
                         undefined"
```

Without resolution, every successor is stuck. CAND-0141 cannot author
the Bridge Lattice pattern without an alignment model to reference;
CAND-0143 cannot persist what has no identity; CAND-0144 cannot
operate breach response against events that do not exist; CAND-0145
cannot measure what is not recorded. Meanwhile the deepest risk is
silently resolved by neglect: because trust is undefined, the first
implementation will define it by accident — and the corpus has
already rejected the most likely accident (trust federation, ADR-0130
OC-5) and the second (trust-coupled visibility, ADR-0133 AB-06).

## Decision Drivers

```text
DD-1    Trust is consumed everywhere and defined nowhere — the
        ratified corpus names trust in five records without an
        identity (ADR-0130 D-6; ADR-0131; ADR-0132 D-7; ADR-0133
        D-10; ADR-0129 requester-relative discipline)
DD-2    Two owned open questions must be dispositioned — F11-OQ1 and
        F11-OQ8 are recorded as owned by CAND-0140 with explicit
        read-only consumption by ADR-0130; leaving them open after
        this commission would leave the corpus with an ownerless gap
DD-3    The per-fabric trust discipline is fixed input — no trust
        transfer, no acceptance transfer, no authority federation,
        no validation bypass (ADR-0130 D-6, AB-03); whatever trust
        is, it must be per-fabric by construction
DD-4    Trust and visibility are independent (AB-02, AB-06,
        ADR-0133 D-10) — trust must never widen, relax or exempt
        visibility, and must never couple to visibility outcome
DD-5    Trust and authority are distinct (AB-01, AB-06) — trust may
        consume governance outcomes but must never become,
        delegate or substitute governance (ADR-0124; alignment
        levels describe postures, not merged authorities)
DD-6    Trust extends capability; governance constrains capability —
        both per fabric (F:11.15, consumed through ADR-0130 D-6);
        the model must place trust on the capability side of that
        line without letting it cross into access
DD-7    Successors are waiting — CAND-0141 (bridge pattern,
        F11-OQ6), CAND-0143 (persistence), CAND-0144 (operational
        durability, breach response), CAND-0145 (knowledge health)
        all consume trust semantics and are blocked on identity,
        not on implementation detail
DD-8    The corpus' evaluation pattern is established — inputs
        persist as records, outcomes bind to events, nothing is
        cached past its event, evaluation is per-fabric and
        fail-closed (ADR-0129 R-2; ADR-0133 D-3/D-6); trust should
        extend the same pattern, not invent a second one
DD-9    F:11 supplies a settled source skeleton — the five-level
        trust scale (F:11.15), the alignment levels 0–3 (F:11.12),
        agreement-anchored breach and termination behaviour
        (F:11.30–32) and the provenance-preservation principle
        (F:11.8) are consumed by reference; the candidate must
        ratify at architectural grade without ratifying F:11
        wording
DD-10   No new authority classes, governance instruments, discovery
        goal types or ranking surfaces may be introduced (AB-01,
        AB-04) — the no-tenth-surface rule (ADR-0128) explicitly
        excludes trust as a ranking input; the model must find
        trust's participation points without new surfaces
```

## Options Considered

```text
OC-1   Ratify trust as a governed posture discipline — trust is a
       per-fabric, recorded, event-driven posture toward another
       fabric, evaluated at use, anchored to agreements, evolving
       through governed events. Adopted.
OC-2   Ratify trust as a computed reputation score — a numeric or
       graded score derived from observed behaviour. Rejected as
       the primary form: it makes trust derived rather than
       governed, invites silent drift, and conflicts with the
       corpus' record-then-evaluate pattern (DD-8). Retained only
       as confidence-in-trust recorded alongside posture.
OC-3   Ratify a global trust registry — one fabric (or a neutral
       service) holds canonical trust state for the federation.
       Rejected: it is trust federation by another name (ADR-0130
       OC-5), contradicts per-fabric evaluation (DD-3), and creates
       an authority concentration ADR-0124 forbids.
OC-4   Ratify alignment as merged governance — equivalence means the
       fabrics share one governance posture in fact, not in record.
       Rejected: ADR-0130 D-6 explicitly holds that alignment
       levels describe postures, not merged authorities; governance
       authority is never delegated away (ADR-0124).
OC-5   Defer trust mechanics to the GOV programme (F7-OQ3 venue) —
       argue trust is an RBAC-adjacent policy mechanism. Rejected:
       F7-OQ3 defers permission matrices and delegation mechanics,
       not federation trust; F11-OQ1/OQ8 are owned here; deferral
       would leave the federation boundary unauthored and break
       DD-7.
OC-6   Ratify trust as provenance — trust is nothing more than the
       provenance a fabric weighs. Rejected: provenance is the
       evidence trust consumes, not the posture trust is (F:11.8
       supports survival through provenance, not identity with it);
       conflating them would make trust unauditable as a state.
OC-7   Ratify trust events as re-evaluation triggers — treat trust
       evolution as part of the ADR-0132 trigger set. Rejected:
       that set is closed and ratified; trust evolution consumes
       re-evaluation outcomes as evidence but is its own governed
       event family, not an extension of ADR-0132's.
```

## Decision

**Federation Trust is the governed, recorded, per-fabric posture a
fabric holds toward another fabric's reliability in governed
cooperation; Governance Alignment is the recorded structural
relationship between two fabrics' governance models; both are
represented as governance records anchored to agreements, evaluated
at use under the current record state, evolved only through governed
events, and forever per-fabric — extending capability, never
access, and never crossing as authority.**

Twelve determinations establish the model.

### Determination 1 — Trust Identity (CQ-01)

**Trust = the governed, per-fabric posture toward another fabric's
reliability in governed cooperation, held as a record, evaluated at
use, and expressed only as capability extension.**

```text
Federation Trust  =  Governed Per-Fabric Posture Of Capability
                     Confidence Toward Another Fabric

held by      exactly one fabric, about exactly one other fabric,
             at a point in governance time (directed, not symmetric)
recorded     as a Trust Posture Record (Determination 3) — a
             governance record, never artefact content, never
             knowledge, never a credential
expressed    only through capability: which exchange modes,
             response detail and federation behaviours the holder
             will extend (F:11.15, consumed through ADR-0130 D-6)
evaluated    at use, under the current record state, by the
             fabric that owns the decision (DD-8 pattern)
anchored     to an explicit agreement (F:11.16/F:11.30) — no
             agreement, no posture; cross-organisational exchange
             is default-deny (F:11.9)
```

The identity is completed by seven negations, each load-bearing:

```text
Not Authority             trust creates, delegates, substitutes or
                          federates no authority (AB-06; ADR-0124);
                          a trusted fabric's verdicts remain
                          provenance, weighed not obeyed (ADR-0130
                          D-6)
Not Governance            trust consumes governance outcomes but is
                          not itself an authority class, a governing
                          instrument or a governance decision (AB-01)
Not Visibility            no trust posture widens, relaxes or
                          exempts visibility; no trust-based
                          visibility class exists; trust level never
                          couples to visibility outcome (AB-02;
                          ADR-0133 D-10)
Not Acceptance            a posture of trust is not an acceptance
                          state; source-side acceptance travels as
                          provenance and is never locally inherited
                          (ADR-0130 D-6; ADR-0117 Admissibility ≠
                          Acceptance)
Not A Ranking Input       trust is not a tenth ranking surface; it
                          reaches ranking never — participation is
                          at the capability boundary, not the
                          ordering discipline (AB-04; ADR-0128
                          no-tenth-surface rule)
Not Transferable          no posture, no credential and no verdict
                          crosses as authority; each fabric
                          evaluates (no trust transfer, ADR-0130
                          D-6)
Not Derived From
Observation Alone         trust is established and evolved only
                          through governed events (Determination 8);
                          observation records and analytics
                          aggregates never establish, adjust or
                          establish confidence in trust (DA-FC1,
                          consumed unchanged)
```

The negations are structurally enforced, not merely declared: every
later determination consumes them, and the boundary-preservation
record (Determination 12) audits each owning ADR against them.

### Determination 2 — The Trust Taxonomy (CQ-01, CQ-03)

**Trust posture is expressed on a five-level directed scale ratified
at architectural grade from F:11.15.**

```text
Trust Taxonomy

Level         Meaning at the capability boundary
------------  ----------------------------------------------
None          no governed cooperation posture exists; no
              exchange capability is extended (alignment
              Level 0 territory — ADR-0130 D-6)
Limited       minimal cooperation: only modes and detail
              the agreement explicitly enumerates
Moderate      standard cooperation under the agreement,
              with trust-sensitive response detail
              (F:11.19/F:11.25) shaped by posture
Strong        broad cooperation under the agreement,
              including the richer exchange modes where
              the agreement permits them
Equivalent    the highest posture the corpus recognises, and
              still not merged authority (Determination 5);
              it may exist only within the capability
              envelope alignment Level 1 admits (governance
              equivalence, F:11.12) and is never
              automatically implied by that level —
              alignment and trust remain independent inputs
              (Determinations 5/6): a fabric may hold
              Level 1 alignment with a lower posture, and a
              posture may be reduced without any change of
              alignment level
```

```text
Properties of the scale

directed       A's posture toward B is independent of B's
               posture toward A; no symmetry is implied
ordinal        levels order capability extension; they are
               not numeric scores and carry no arithmetic
bounded        the scale extends capability only within
               what the governing agreement enumerates;
               posture never enlarges an agreement
per-fabric     the scale is held and evaluated per fabric;
               the same pair of fabrics may hold different
               levels in each direction
not transitive trust does not compose across holders: A→B and
               B→C never imply A→C. A posture exists only
               between parties connected by an agreement-
               anchored posture record — no agreement
               between A and C means no posture between
               A and C. Trust may be evaluated through
               records held by one fabric; it may never be
               derived through chains of other fabrics'
               trust relationships
```

Trust is **governed and dynamic** (CQ-03): the posture is recorded
state that changes only through governed events (Determination 8);
its confidence dimension is derived from recorded evidence, never
from silent decay or unrecorded observation. Trust is not static
(agreements and postures evolve), not purely derived (a posture
exists as a record before any evaluation consumes it), and never
ungoverned (no event family outside governance moves it).

### Determination 3 — Trust Representation: The Trust Posture Record (CQ-03)

**Trust is represented as the Trust Posture Record — a governance
record class (a governed artefact under the existing governance-record
discipline), held per fabric, anchored to an agreement.**

```text
Trust Posture Record

identity          canonical record identity under the ratified
                  stewardship disciplines (ADR-0115/0116 pattern
                  for identity; no new identity scheme)
holder            the fabric holding the posture (the evaluating
                  fabric)
subject           the fabric the posture is about
level             one of the five taxonomy levels
                  (Determination 2)
confidence        confidence-in-trust, recorded alongside the
                  level (F11-OQ8 element) — an ordinal confidence
                  discipline in the ADR-0117 style, never a
                  hidden numeric score
basis             the agreement reference the posture is anchored
                  to (F:11.16/F:11.30) and the governed events
                  that established and last adjusted it
lineage           provenance lineage in the ratified
                  Full/Partial/Unavailable reconstructability
                  pattern (ADR-0122 provenance states; consumed
                  for records as ADR-0133 extended it to
                  governance metadata)
status            the lifecycle status (Determination 8)
```

```text
Representation discipline

governance metadata    a Trust Posture Record is metadata about a
                       governed relationship, never artefact
                       content, never knowledge (ADR-0116), never
                       an Assertion, Engram, Collection or
                       Registry definition
one holder, one        each fabric holds its own records; no
record estate          shared or delegated estate exists
                       (OC-3 rejected)
read-only crossing     when trust metadata crosses a boundary it
                       crosses as provenance, read-only (ADR-0130
                       D-6) — the remote record is evidence the
                       consuming fabric weighs, never a record it
                       holds or obeys
no new storage model   persistence, tiering and recovery treatment
                       route to CAND-0143 (Determination 12); no
                       storage technology is selected herein
                       (ADR-0120 discipline, extended by pattern)
```

### Determination 4 — Trust Evaluation (CQ-03, CQ-05, CQ-08)

**Trust is evaluated at use, per fabric, under the current record
state; the evaluation outcome binds to the decision event and is
never cached past it.**

```text
Trust Evaluation Discipline

input      the holder's current Trust Posture Record for the
           subject fabric (Determination 3) — the record state at
           evaluation time, never a historical snapshot
process    the fabric that owns the trust-relevant decision
           evaluates its own record; remote trust metadata
           arriving as provenance is weighed as evidence, never
           obeyed (ADR-0130 D-6 per-fabric evaluation, consumed
           verbatim)
output     a capability decision bound to the event: which mode,
           what response detail, whether federation behaviour is
           extended — recorded in the event's provenance, never
           cached past the event (ADR-0129 R-2 input/outcome
           discipline, extended by pattern from ADR-0133 D-3)
failure    fail-closed: no Trust Posture Record for a subject
           fabric evaluates as None — no capability is extended.
           Cross-organisational exchange is default-deny
           (F:11.9); connectivity is never trust (F:11.19/F:11.23
           — governance- and trust-driven, not
           connectivity-driven)
```

```text
Evaluation points (exhaustive within this model)

exchange admission     per ADR-0130 D-6: alignment gates
                       capability; posture bounds what the
                       agreement permits (Determination 9)
response detail        the source fabric applies its own posture
                       to the detail it returns (F:11.25/
                       F:11.19, consumed through ADR-0130 D-6) —
                       a capability restriction on answers, never
                       a visibility grant or denial
federation behaviour   mirror, federation and bridge cooperation
                       under the agreement, bounded by posture
import weighting       consumed references carry source-side
                       confidence and classification as
                       provenance (ADR-0130 D-6 Authority point);
                       the importing fabric weighs them under its
                       own confidence discipline (ADR-0117) and
                       its own posture — weighing, never obeying
```

Three failures this discipline forecloses deserve naming. A *stale
posture* — evaluating from a cached historical outcome — would break
governance-time evaluation exactly as ADR-0133 forecloses cached
visibility; the input/outcome rule binds here with equal force. A
*symmetric inference* — deriving A's posture toward B from B's
posture toward A — would silently manufacture trust; the directed
property (Determination 2) makes it structurally impossible. A
*transitive inference* — deriving A's posture toward C from A's
posture toward B and B's posture toward C — would manufacture
capability no agreement ever granted; the not-transitive property
(Determination 2) makes it structurally impossible: no agreement
between A and C, no posture between A and C.

### Determination 5 — Trust ≠ Authority (AB-06, CQ-01, CQ-02)

**The trust/authority boundary is hard, explicit and permanent:
trust informs which capabilities a fabric extends; authority
determines what governance permits; neither substitutes for the
other, and trust never acquires, carries or delegates authority.**

```text
Architectural consequences of Trust ≠ Authority

verdicts are provenance      a trusted fabric's confidence,
                             governance classification and
                             acceptance state arrive as metadata
                             and are weighed locally (ADR-0130
                             D-6 Authority point) — trust in a
                             fabric never converts its verdicts
                             into local authority
alignment is not merger      alignment levels describe postures,
                             not merged authorities (ADR-0130 D-6);
                             even Equivalent posture (Level 1
                             governance equivalence) leaves two
                             authority fabrics intact
trust never governs          no Trust authority class exists and
                             none is created (AB-01; the six
                             ADR-0124 authority classes stand
                             closed); trust decisions are taken
                             under existing governance, recorded as
                             governance records
challenge reaches trust      a Trust Posture Record is a governed
                             artefact: it is challengeable under
                             the ADR-0124 Challenge instrument like
                             any governed record (F:7.5 — challenge
                             initiates review, never automatic
                             invalidation)
breach is governance         agreement breach behaviour (F:11.30:
                             revocation, suspension, escalation,
                             audit) is executed by governance, not
                             by trust — trust records the
                             posture consequence; governance owns
                             the act
```

This determination is the commission's AB-06 answer and the
successor-contract obligation ADR-0133 placed on this record: the
boundary is independence, not coupling — and here it is
*bidirectional independence with a defined composition point*
(Determination 10).

### Determination 6 — Governance Alignment Identity (CQ-02)

**Governance Alignment = the recorded structural relationship
between two fabrics' governance models, held as an Alignment Record,
evaluated per fabric, gating capability — never merging governance.**

```text
Governance Alignment  =  The Recorded Governance-Model Relationship
                          Between Two Fabrics

not trust          alignment is structural (how the governance
                   models relate); trust is evaluative (how much
                   capability the holder extends). A fabric may
                   hold a mapped alignment with low trust, or
                   equivalent alignment it no longer extends
                   capability to (post-revocation). F:11.29 —
                   trust and governance jointly determine the
                   effective exchange relationship — is honoured
                   by keeping the two inputs distinct and
                   composing them at the capability decision
                   (Determination 9), never by collapsing them
not authority      alignment creates no shared authority, no
                   federated governance and no merged instrument
                   (OC-4 rejected; ADR-0130 D-6: alignment
                   levels describe postures, not merged
                   authorities)
not visibility     alignment never classifies, widens or exempts
                   visibility (AB-02; ADR-0133 D-10)
gating only        alignment's single ratified effect is
                   capability gating at the exchange boundary:
                   Level 0 denies discovery and exchange
                   entirely; Levels 1–3 permit capability as
                   bounded by the agreement and the trust posture
                   (ADR-0130 D-6, consumed verbatim)
```

### Determination 7 — The Governance Alignment Model And The Alignment Record (CQ-02, CQ-03, CQ-05; F11-OQ1 resolved)

**The alignment taxonomy is ratified at architectural grade from
F:11.12; the formal representation gap F11-OQ1 records is closed by
the Alignment Record discipline.**

```text
Alignment Taxonomy (F:11.12, ratified at architectural grade)

Level 0   No Trust              no exchange, no federation, no
                                discovery, no subscription —
                                the default posture between
                                fabrics without an agreement
                                (F:11.9 default-deny)
Level 1   Governance            the fabrics adopt the same
          Equivalence           governance posture; agreement
                                through equivalence (F:11.12);
                                reduced translation, strongest
                                guarantees
Level 2   Governance Mapping    independent governance models
                                connected through explicit
                                mappings (classification,
                                trust, role, policy mappings —
                                F11-OQ1's examples); agreement
                                through mapping
Level 3   Governance            the fabrics negotiate
          Negotiation           capabilities; agreement through
                                intersection of what each will
                                extend (F:11.12 example: the
                                intersection of offered and
                                accepted modes)
```

```text
Alignment Record (the F11-OQ1 representation)

identity          canonical record identity under the ratified
                  stewardship disciplines
parties           the two fabrics whose governance models the
                  record relates
level             the alignment level (0–3)
basis             equivalence | mapping | negotiation (F:11.21)
mappings          for Level 2: the enumerated mapping entries —
                  typed, scoped, directed declarations relating
                  source-model elements to target-model elements
                  (classification mappings, trust mappings, role
                  mappings, policy mappings per F11-OQ1)
agreement         the agreement reference the record is anchored
                  to (F:11.16/F:11.30)
lineage           provenance lineage, Full/Partial/Unavailable
                  reconstructability (Determination 3 pattern)
status            the lifecycle status (Determination 8)
```

```text
What the representation resolution settles — and what it does not

settled      mappings are typed, scoped, directed, enumerated
             declarations held as governance records, evaluated
             per fabric, anchored to agreements, and
             reconstructable through lineage — the formal
             representation F11-OQ1 records as undefined
not settled  the *semantics* of any individual mapping entry —
             what a given classification or policy equivalence
             means — is policy, owned where the corpus already
             owns it: role and permission mechanics remain the
             GOV programme's (F7-OQ3, ADR-0124 D-2); policy
             expression remains governance's; this record fixes
             the representation, not the vocabulary of any
             fabric's governance model
```

Alignment Records are governance records (governed artefacts under
the existing discipline), never artefact content, never a new
governing instrument (AB-01), never a Registry artefact class
(ADR-0126's registry discipline is untouched — alignment is an
exchange-relationship-layer concern, as ADR-0130 held for the
exchange relationship itself). Where an Alignment Record references
role mappings, it references them as declarations; the GOV
programme's future mechanics consume the representation, not the
reverse.

### Determination 8 — Trust Evolution (CQ-04; F11-OQ8 resolved)

**Trust changes only through governed events; every posture change
is a recorded event with provenance; there is no silent drift, no
elapsed-time decay and no observation-derived adjustment.**

```text
Trust Event Taxonomy (the F11-OQ8 lifecycle)

Established    a posture comes into existence — anchored to an
               agreement's entry into force (F:11.16/F:11.30);
               the establishing event records basis and initial
               level
Reassessed     an existing posture is re-examined against
               recorded evidence — audit outcomes, governance
               review outcomes, re-evaluation outcomes,
               challenge outcomes; the event records what was
               consumed and what changed
Adjusted       a posture moves level or confidence — always the
               recorded outcome of a Reassessed event or an
               agreement amendment; never a direct write
Suspended      capability extension pauses (F:11.30 breach
               behaviour: subscription suspension, federation
               suspension) — the record persists, the extension
               stops
Terminated     the posture ends (agreement termination,
               F:11.31/F:11.32) — future exchange prevented;
               previously imported knowledge remains subject to
               local governance (F:11.32, consumed unchanged)
```

```text
Event Co-Occurrence Discipline

lifecycle-boundary   Established and Terminated are lifecycle-
  events             boundary events: Established brings a posture
                     instance into existence; Terminated ends it.
record-state events  Reassessed and Adjusted change the record
                     state (level, confidence, basis); the
                     posture instance persists.
capability-state     Suspended is a capability-state event: it
  event              changes capability extension only — the
                     record persists, the extension stops.
co-occurrence        a single governance act may emit capability-
                     state and record-state events together (a
                     breach may Suspend and Reassess in one
                     act); every event records its own outcome
                     and its own provenance.
at-least-one         a posture change always results in at
                     least one recorded event.
Adjusted never       Adjusted never occurs independently: it
  independent        occurs only as the recorded outcome of a
                     Reassessed event, or as the recorded
                     outcome of an agreement amendment already
                     recognised by this determination.
Terminated is        Terminated is terminal for the posture
  terminal           instance: a Terminated posture produces no
                     future Reassessed, Adjusted or Suspended
                     events; renewed cooperation requires a new
                     Established event under a new agreement.
```

```text
Evolution discipline

event-driven only     every transition is a recorded event under
                      governance; there is no background process,
                      no heuristic drift and no elapsed-time
                      trigger (the negative-trigger discipline
                      the corpus ratified for re-evaluation —
                      ADR-0132 — applies with equal force:
                      elapsed time alone re-evaluates nothing)
evidence classes      Reassessed events consume recorded evidence:
                      governance review outcomes (ADR-0124),
                      challenge outcomes, re-evaluation outcome
                      records (ADR-0132), audit records (ADR-0124
                      audit tiers). Analytics observation records
                      and aggregates are never evidence for trust
                      evolution (DA-FC1, consumed unchanged —
                      AB-05)
no direct write       posture level and confidence change only as
                      recorded outcomes of events, mirroring the
                      corpus' no-direct-demotion discipline
                      (ADR-0117/0132) — trust is never silently
                      raised or lowered
revocable posture     exchange remains revocable (F:11.31);
                      termination affects future exchange rights
                      and never retroactively invalidates
                      imported knowledge (F:11.32, consumed
                      verbatim — ADR-0130 already binds the
                      revoked-agreement case as unavailability
                      for future exchange)
symmetry never        one direction's event never moves the other
                      direction's record (Determination 2's
                      directed property holds through evolution)
```

F11-OQ8's three elements are thereby dispositioned: **trust
establishment** — agreement-anchored, event-recorded
(Determination 8); **confidence in trust** — recorded alongside
posture as an ordinal confidence discipline (Determination 3),
reassessed through governed events; **trust evolution** — the event
taxonomy and discipline above. What remains outside architectural
doctrine is the *policy content* — which evidence class moves which
level, thresholds, weights — which is governance policy (F7-OQ3
territory), not corpus mechanics, exactly as ranking strategies are
Registry artefacts above a ratified ordering discipline.

### Determination 9 — Federation Participation (CQ-06, CQ-07)

**Trust participates in federation exclusively as capability gating
and capability shaping at the exchange boundary — consumed through
ADR-0130 unchanged; it never reaches discovery internals, ranking,
context or pipeline.**

```text
What remains local (per fabric, never crossing)

posture records       each fabric holds its own estate
alignment records     each fabric holds its own view of the
                      relationship (a Level 2 mapping is held by
                      each party; there is no canonical joint
                      record)
trust evaluation      every trust-relevant decision is made by
                      the fabric that owns it (ADR-0130 D-6)
verdicts              no fabric's trust evaluation crosses as
                      authority (ADR-0130 D-6)
acceptance            never transfers (ADR-0130 D-6)
authority             never federates (ADR-0130 D-6; ADR-0124)

What crosses (read-only, as provenance — ADR-0130 D-6)

trust metadata        the remote fabric's posture toward the
                      requester, as weighed evidence
governance metadata   source-side governance classification, as
                      weighed evidence
alignment-relevant    agreement-referenced declarations, as
  declarations        consumed by the receiving fabric's own
                      record estate

What may be observed (never consumed as governance input)

trust-shaped          analytics may observe posture-shaped
  behaviour           capability behaviour (ADR-0131
                      observational discipline) — observation
                      never feeds back (DA-FC1) and never
                      establishes evidence for trust evolution
                      (Determination 8)
```

```text
Participation points (complete; nothing else reaches trust)

exchange admission    alignment gates capability (Level 0 denies
                      entirely); posture bounds what the
                      agreement permits — consumed through
                      ADR-0130 D-6 verbatim
response detail       source-side posture shapes returned detail
                      (F:11.19/F:11.25) — a restriction on what
                      the source answers, never a visibility
                      determination
mode permission       which exchange modes (F:11.19) are
                      extended, per agreement and posture
bridge cooperation    the Bridge Lattice pattern (F:11.21–23) is
                      consumed as a pattern; its ownership model
                      (F11-OQ6) routes to CAND-0141 — no bridge
                      semantics are authored herein
```

Negatively, and per AB-04: trust introduces **no discovery goal
type**, **no pipeline stage**, **no context structure**, **no
ranking surface** and **no discovery verdict**. Discovery consumes
the capability gate the way it consumes every governance input —
before execution — and never consults posture within the pipeline.
The nine ranking input surfaces stand closed; posture reaches
ordering never.

### Determination 10 — Visibility Interaction (CQ-08)

**Trust and visibility are independent concerns with exactly one
composition point: a capability decision requires both the
trust gate to extend and the visibility evaluation to admit — and
neither ever substitutes for, widens or relaxes the other.**

```text
The composition rule

capability gate   posture + alignment + agreement determine
                  whether the fabric extends cooperation at all
                  (Determination 9)
visibility gate   visibility is then evaluated exactly as the
                  corpus ratified — requester-relative, at
                  access, under the current governance state,
                  fail-closed (ADR-0133 D-3/D-6)
conjunctive       a response is produced only when both admit;
                  either alone denies; neither overrides
asymmetric        trust restricts capability (what the source
                  will answer); visibility governs access (what
                  may be seen); a low posture yields *less*
                  detail, never a visibility grant — and a high
                  posture yields *no* additional visibility
                  beyond what evaluation admits
```

This is the ADR-0133 successor contract executed in full: no trust
posture widens, relaxes or exempts visibility; no trust-based
visibility class exists; trust level never couples to visibility
outcome. The composition is fail-closed by construction — both
gates closed on failure — and it introduces no fourth visibility
composition regime: the union/intersection doctrine of ADR-0133
D-4 is untouched, because posture operates one layer earlier, on
capability, and produces no visibility input at all.

### Determination 11 — Provenance And Trust (CQ-09; F11-OQ2 posture)

**Trust survives exchange through provenance preservation
(F:11.8); trust evaluation consumes provenance read-only; provenance
never becomes trust; F11-OQ2's boundary rules remain jointly owned
and are not silently resolved here.**

```text
The provenance-trust relationship

preserved      trust-relevant provenance is preserved across
               exchange so the consuming fabric can re-evaluate
               independently (F:11.8, consumed through ADR-0130
               D-5 provenance floor and minimisation discipline —
               both fixed inputs)
consumed       trust evaluation (Determination 4) weighs source-
               side confidence, governance classification and
               trust metadata as provenance evidence — read-only,
               never obeyed (ADR-0130 D-6)
never          provenance is evidence about origin and history;
               trust is a recorded posture (Determination 3);
               no quantity of favourable provenance writes a
               posture record — only governed events do
               (Determination 8)
```

```text
F11-OQ2 disposition (provenance exchange boundaries — jointly
owned by CAND-0139 [ADR-0133] and CAND-0140)

this record authors    the trust-evaluation side: which provenance
                       elements trust evaluation may weigh, and
                       the rule that weighed evidence never
                       becomes posture (this determination)
still jointly open     the provenance-exchange-boundary rules
                       themselves — mandatory, optional,
                       restricted and private provenance at the
                       boundary (F11-OQ2's four questions) —
                       which bind to the agreement artefact
                       classes owed by the CAND-0139 register
                       entry (ADR-0130 successor contract) and
                       the visibility-evaluation side already
                       authored by ADR-0133. The remaining side
                       is an exchange-agreement matter; it is
                       NOT discharged here, and no successor may
                       treat it as resolved
status                 F11-OQ2 remains Open, jointly owned,
                       with the trust-evaluation side now
                       authored — recorded for authority
                       attention alongside the standing
                       agreement-artefact obligation (ADR-0133
                       observation O-4)
```

### Determination 12 — Successor Contracts And Boundary Preservation Record (CQ-10)

**Successor ownership is explicit, non-overlapping and bounded by
the ratified corpus; every owning ADR's doctrine is consumed
unchanged.**

```text
CAND-0141 (Bridge Lattice Pattern)
    Consumes: the alignment taxonomy (Determination 7) and the
    posture/evaluation discipline (Determination 4) as the
    governance boundary a Bridge Lattice expresses; owns F11-OQ6
    (bridge ownership model) and the bridge pattern's
    architectural ratification. This record authors no bridge
    semantics.

CAND-0143 (Knowledge Lifecycle and Storage Tiering)
    Owes: persistence and tiering treatment for Trust Posture
    Records and Alignment Records as governance records with
    Full/Partial/Unavailable lineage reconstructability
    (Determination 3); recovery of posture records restores
    recorded state, never re-evaluates it — a recovered posture
    is evaluated under current governance at next use, never
    cached past recovery.

CAND-0144 (Preservation, Snapshot, Backup and Recovery)
    Owes: operational durability of trust evaluation and trust
    events as a workload class; breach-response operational
    mechanics (suspension enforcement, termination propagation)
    as operational implementation of the events Determination 8
    ratifies; no trust semantic may depend on operational
    state — a degraded operational posture degrades or suspends,
    never silently relaxes trust or extends capability.

CAND-0145 (Operational Governance and Knowledge Health)
    Consumes: Trust Posture Records and Alignment Records as
    governance records its metrics may read and count
    (candidate metrics: posture distribution, alignment
    coverage, reassessment backlog, breach frequency); owns
    knowledge-health metrics and AI-assisted lifecycle
    authorisation gates; produces no trust semantics and holds
    no exemption from visibility or governance (DA-FC1 stands).

DF-A (Distributed Fabric Foundations)
    Consumed read-only: trust requires stable fabric identity;
    every posture record names a subject fabric whose identity
    semantics DF-A authors. No trust semantic herein depends on
    a DF-A decision (topology neutrality, ADR-0130 D-8
    discipline).

DF-B (Node And Mesh Membership Model)
    Consumed read-only: membership changes are candidate
    Reassessed-event evidence (a leaving member's posture is
    governance business); membership semantics themselves are
    DF-B's.

DF-C (Placement Policy Framework)
    Consumed read-only: placement is visibility-neutral
    (ADR-0133) and trust-neutral — no placement decision may
    widen capability or alter posture; topology never implies
    trust (F:11.23).
```

```text
Boundary preservation record — consumed unchanged

ADR-0124   six authority classes, four governing instruments,
           Admissibility ≠ Acceptance, challenge-initiates-review,
           audit tiers, F7-OQ3 deferral — all consumed; no new
           authority class or instrument is created (AB-01)
ADR-0126   discovery pipeline, goal types, provenance classes,
           registry disciplines — untouched; no trust pipeline
           position (AB-04)
ADR-0127   context structures and snapshot classes — untouched;
           the reserved Mesh class is not activated (NQ2 intact)
ADR-0128   nine ranking surfaces, no-tenth-surface rule, V-1…V-4 —
           untouched; trust is no tenth surface (AB-04)
ADR-0129   partitioning, requester-relative enforcement, R-2 —
           the input/outcome pattern is extended by this record,
           never redefined
ADR-0130   XB-1…XB-6, per-fabric trust, D-5 provenance floor and
           minimisation, D-6 trust boundary, D-8 topology
           neutrality — consumed verbatim (AB-03)
ADR-0131   observational discipline, DA-FC1 — consumed; analytics
           observes trust, never defines it (AB-05)
ADR-0132   trigger set, outcome taxonomy, contradiction lifecycle,
           cross-mesh local-authority discipline — untouched; the
           ADR-0132 trigger set is not extended by trust events
           (OC-7 rejected)
ADR-0133   seven negations, evaluation discipline, composition
           doctrine, D-10/D-11 — consumed verbatim (AB-02); the
           successor contract is executed by Determinations 4,
           10 and 11
```

## Non-Goals

This model does not define:

```text
Visibility behaviour, classification or evaluation — beyond
    consuming the independence contract unchanged (ADR-0133;
    AB-02)
Authority, authority classes, governance instruments, promotion,
    challenge or delegation mechanics (ADR-0124; AB-01)
RBAC, permission matrices, role definitions or delegation policy
    mechanics — including the semantics of role mappings inside
    Alignment Records (the GOV programme — F7-OQ3)
Exchange agreement artefact classes, agreement breach and
    termination mechanics as artefacts, exchange modes, import
    semantics or event taxonomy (the standing CAND-0139 register
    obligation and F11-OQ3/OQ4/OQ5/OQ7 — all standing, owned,
    not discharged; ADR-0130 consumed unchanged)
Bridge Lattice architecture or its ownership model (CAND-0141;
    F11-OQ6)
Persistence, tiering or recovery mechanics for trust and
    alignment records (CAND-0143)
Operational durability, workload envelopes or breach-response
    implementation (CAND-0144)
Knowledge-health metrics (CAND-0145)
Distributed fabric foundations, membership or placement (DF-A,
    DF-B, DF-C)
Concrete trust-scoring policies — thresholds, evidence weights,
    level-assignment rules — which are governance policy, not
    corpus mechanics
A sixth provenance class or any change to the ADR-0126 provenance
    discipline (NQ1 intact)
```

## Consequences

**Becoming true.**

```text
The federation boundary is fully authored
    every trust-consulting sentence in the ratified corpus now
    has a referent: a directed, recorded, event-driven,
    per-fabric posture with a ratified taxonomy, evaluation
    discipline and lifecycle. ADR-0130's "consumed read-only"
    placeholder resolves to a concrete record class; ADR-0133's
    successor contract is executed, not just acknowledged.

F11-OQ1 and F11-OQ8 are resolved
    the two routed obligations close with the alignment
    representation (Determination 7) and the trust
    establishment/confidence/evolution discipline
    (Determination 8). The ADR-0130 open-question register
    sheds both entries; only F11-OQ2 (trust side now authored),
    F11-OQ3/OQ4/OQ5/OQ7 (standing with the agreement obligation)
    and NQ1–NQ4 remain — all with explicit owners.

Successors unblock
    CAND-0141 authors the bridge pattern against a ratified
    alignment model; CAND-0143 persists two named record
    classes; CAND-0144 operates a named event taxonomy;
    CAND-0145 counts named governance records. None needs to
    invent trust.

The corpus' evaluation pattern is extended, not duplicated
    records persist, outcomes bind to events, nothing is cached
    past its event, evaluation is per-fabric and fail-closed —
    the same four commitments ADR-0129 R-2 and ADR-0133 D-3/D-6
    ratified, now holding across the federation boundary.
```

**Costs and trade-offs.**

```text
Directed, per-fabric estates are heavier than a shared registry
    every fabric holds its own posture and alignment records,
    and the two directions of a relationship can diverge. This
    is the price of per-fabric evaluation (DD-3) and it is
    correct — but it means federation trust state is N×2, not
    N, and reconciliation between divergent estates is a
    governance conversation, never an automatic merge.

Trust chains do not compose across holders
    A→B and B→C grant A nothing toward C: every capability
    decision consults only the holder's own agreement-anchored
    records (Determination 2's not-transitive property). The
    integration shortcut through an inferred chain is
    permanently out of scope, like trust-coupled visibility.

Event-driven evolution is slower than algorithmic scoring
    trust cannot drift with observed behaviour between governed
    events. This is deliberate (DD-8, OC-2): the alternative is
    the silent-drift failure mode the corpus rejects everywhere
    else. Operational impatience is answered by scheduling
    Reassessed events (CAND-0144 territory), not by loosening
    the discipline.

Representation without semantics will frustrate implementers
    Determination 7 fixes the mapping representation and
    deliberately leaves mapping semantics to policy. Teams will
    ask "what does a Confidential↔Internal mapping mean?" and
    the corpus answer is: whatever the two governance authorities
    agree it means, recorded in the agreement. That is a real
    limitation, honestly inherited from F7-OQ3 rather than
    silently assumed.

One composition point is a narrow bridge
    trust touches visibility only through the conjunctive
    capability rule (Determination 10). Powerful-sounding
    integrations ("trusted partners skip filtering") are
    permanently out of scope. This is the point, but it will
    feel restrictive.
```

## Risks

```text
R-1   Alignment-creep — treating Level 1 (Governance Equivalence)
      as de facto merged governance. Mitigation: Determination 5's
      consequences are explicit (postures, not merged
      authorities); the boundary-preservation record audits
      ADR-0124 unchanged. Residual risk: implementation drift
      toward shared estates; detectable by the OC-3 rejection.

R-2   Provenance-as-trust laundering — implementations quietly
      treating favourable source provenance as a trust
      establishment path. Mitigation: Determination 11's never
      rule plus event-only posture writes (Determination 8);
      posture records without an Establishing event referencing
      an agreement are invalid.

R-3   Capability shaping mistaken for visibility control — a
      source shaping response detail by posture (Determination 9)
      could be misread as visibility authority moving to trust.
      Mitigation: Determination 10's asymmetry is explicit —
      trust restricts answers, never grants access; the
      visibility gate evaluates unchanged on whatever is
      answered.

R-4   Evidence-class leakage — analytics aggregates or
      observation records feeding Reassessed events through
      indirect paths. Mitigation: Determination 8 names the
      closed evidence classes; DA-FC1 is consumed unchanged; the
      risk is inherited from every ratification that guards it.

R-5   F11-OQ2 ambiguity hardening — with the trust side authored,
      successors may assume the whole question resolved.
      Mitigation: Determination 11 records the remaining side as
      jointly open and bound to the standing agreement-artefact
      obligation; this risk is flagged to the authority (it
      compounds ADR-0133 observation O-4).
```

## Alternatives Rejected

```text
AR-1 — Global Trust Registry (OC-3)
Why not: it is trust federation by another name. A canonical
estate held by one fabric or a neutral service establishes trust
"once for all fabrics" — the exact structure ADR-0130 rejected in
OC-5 — and concentrates authority ADR-0124 never delegates. It
also creates a single point of governance failure and makes
revocation (F:11.31) a cross-fabric write. Per-fabric estates
cost more (see Consequences) and are the only shape the ratified
trust boundary permits.

AR-2 — Computed Reputation Scoring (OC-2)
Why not: a derived score makes trust an evaluation product rather
than a governed record, which inverts the corpus' record-then-
evaluate pattern (DD-8): ADR-0129 R-2 and ADR-0133 D-3 both hold
that records are inputs and decisions are event-bound outcomes —
a continuously recomputed score is neither. It also invites
silent drift (the thing Determination 8 exists to forbid) and
makes trust unauditable as a state. The retained fragment —
confidence-in-trust recorded alongside posture — captures the
uncertainty F11-OQ8 asks about without the failure mode.

AR-3 — Trust As Provenance (OC-6)
Why not: F:11.8 says trust *survives* exchange *through*
provenance preservation — a causal claim about evidence, not an
identity claim. Collapsing the two would make trust unauditable
as state (nothing to challenge, nothing to suspend) and would
let provenance volume function as an unauthorised trust-
establishment path (R-2). The relationship — evidence, weighed,
never obeyed, never converted — is Determination 11.

AR-4 — Alignment As Merged Governance (OC-4)
Why not: ADR-0130 D-6 holds that alignment levels describe
postures, not merged authorities, and ADR-0124 holds that
governance authority is never delegated away. Equivalence
(F:11.12 Level 1) means two fabrics *chose* the same posture —
an agreement fact, not an institutional merger. Merging would
also destroy the revocation semantics the corpus depends on
(F:11.30–32): you cannot revoke your own authority from a fabric
you merged with.

AR-5 — Deferral To The GOV Programme (OC-5)
Why not: F7-OQ3 defers formal RBAC, permission matrices and
delegation mechanics — intra-fabric governance machinery. F11-OQ1
and F11-OQ8 are federation-boundary concerns, owned by this
candidate per ADR-0130 Determination 10, with two ratified ADRs
consuming them read-only and four successors blocked on them
(DD-7). Deferral would leave the boundary unauthored and invite
exactly the accidental definition the Problem Statement warns of.

AR-6 — Trust Events As Re-Evaluation Triggers (OC-7)
Why not: the ADR-0132 trigger set is closed and ratified; adding
a trigger family by successor authorship is silent doctrine
amendment. The correct relationship is consumption: trust
Reassessed events consume re-evaluation *outcomes* as evidence —
the arrow points from ADR-0132's records into trust evolution,
never the reverse. A posture change never triggers re-evaluation
of knowledge (that would be trust-driven knowledge mutation —
a validation bypass the corpus denies at every boundary).

AR-7 — Numeric Trust Scores With Arithmetic Composition
Why not: ordinal levels compose by gate logic (extend/deny),
never by arithmetic (average two fabrics' postures into a
relationship score). Arithmetic composition would manufacture
capability the agreements never enumerated (postures are bounded
by agreements, Determination 2), break the directed property
(symmetric arithmetic erases direction), and reintroduce the
derived-score failure mode of AR-2 through composition instead
of computation.
```

## Follow-On Considerations

- **F-1 Ratification closure.** The follow-on disposition of the
  authoring commission (quality review → remediation → readiness
  determination → authority disposition) completed on 2026-11-12: this
  record is ratified and promoted as ADR-0134, and the two concerns
  routed by ADR-0130 Determination 10 — F11-OQ1 (governance mapping
  representation) and F11-OQ8 (trust scoring and evolution) — are
  formally resolved by the ratifying act recorded in the evidence
  basis.

- **F-2 CAND-0141 (Bridge Lattice Pattern)** consumes Determinations 4,
  7 and 9: the bridge expresses an alignment posture between two
  governance estates; F11-OQ6 (ownership model) resolves within
  CAND-0141 and is consumed read-only by this record.

- **F-3 CAND-0143 (Persistence and Recovery)** owes persistence and
  tiering treatment for Trust Posture Records and Alignment Records at
  contract grade (Determination 12): governance records with lineage
  reconstructability; recovery restores recorded state and never
  re-evaluates it.

- **F-4 CAND-0144 (Operational Durability)** owns the durability and
  workload envelope for trust evaluation and trust events
  (Determination 12) and must acknowledge at commissioning that
  breach-response implementation is the operational realisation of the
  Determination 8 event taxonomy and its Event Co-Occurrence
  Discipline; degradation never silently relaxes trust.

- **F-5 CAND-0145 (Operational Governance and Knowledge Health)**
  consumes the two record classes as metric sources (Determination
  12); posture-distribution and reassessment-backlog metrics are
  candidates; no metrics feed back into governance or trust (DA-FC1
  stands).

- **F-6 F11-OQ2** remains Open and jointly owned (ADR-0133/ADR-0134):
  the trust-evaluation side is authored in Determination 11; the
  provenance-boundary rules bind to the standing agreement-artefact
  obligation. Authority attention is drawn to the compounding of this
  with ADR-0133 observation O-4 (the F11-OQ3/OQ4/OQ5/OQ7 ownership
  posture) — the exchange-agreement venue question is now the single
  largest open item in the exchange family and is flagged for authority
  attention, not resolved.

- **F-7 Fabric-identity semantics** route primarily to the Distributed
  Fabric Foundations ADR (DF-A) (Determination 12): every posture
  record names a subject fabric; if DF-A refines fabric identity,
  posture records inherit the refinement through lineage, never
  through retroactive rewrite.

- **F-8 Register updates** — the ECOS-F-01…ECOS-F-04 register updates
  (the CAND-0140 entry's status, the F11-OQ1/F11-OQ8 disposition
  classes in ADR-0130's register resolved herein and the
  successor-contract lines for CAND-0141/0143/0144/0145) — are register
  matters for the authority at the next reconciliation, together with
  the readiness observations O-1…O-4 (F11-OQ2/agreement-artefact
  compounding, register updates, DF-A fabric-identity lineage and
  CAND-0144 breach-response contract completeness).
