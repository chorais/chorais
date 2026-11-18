
ADR-0130
Federated Discovery Exchange Model

Status: Ratified
 Date: 2026-11-12
 Category: Knowledge Fabric Architecture — Discovery and Retrieval Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model); ADR-0124 (Governance Stewardship Model); ADR-0125 (Collection Model); ADR-0126 (Discovery Model); ADR-0127 (Discovery Context Model); ADR-0128 (Discovery Ranking Strategy Model); ADR-0129 (Distributed Discovery Model)
 Blocks: None (authorises CAND-0137, CAND-0139, CAND-0140, CAND-0143, CAND-0144, the forthcoming Distributed Fabric Foundations ADR and future discovery/exchange-layer ADRs)
 Source Candidate: .fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-12)
 Numbering: Promoted as ADR-0130 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0130 Authority Disposition (ECOS-F Architecture Authority, 2026-11-12) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0130; authority findings A-01…A-10 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; Federated Discovery Exchange ratified at architectural grade as a boundary-composed concern — Discovery Exchange is not a fabric, capability, pipeline stage or Discovery type, but the governed cross-boundary relationship between independent Knowledge Fabrics joined by explicit exchange relationships; the exchange portion of F9-FC3 (Cross-Lattice Discovery) ratified as claimed and resolved herein — Multiple Lattices resolved at the discovery layer (fabric-identity semantics consumed by reference from CAND-0139 and the Distributed Fabric Foundations ADR), Federated Discovery resolved by Determinations 1–7, Cross-Lattice Traversal resolved by composition (each boundary-crossing traversal step is an exchange event; F:9.5 traversal discipline extended, never redefined); the XB-1…XB-6 boundary composition rules ratified as corpus doctrine — XB-1 source-enforced visibility (remote execution runs under source governance first, fail-closed), XB-2 intersection admission (cross-lattice admission is the intersection of the two admissibility decisions under the double filter-stage narrowing discipline; visibility evaluated per fabric and never unioned across the boundary), XB-3 fail-closed denial (content-free at the denying boundary), XB-4 monotonic narrowing preservation (exchange never widens any filter stage, never re-opens a closed local filter, never introduces candidates by any other path), XB-5 ranking boundary preservation (ranking applies unchanged over merged candidate sets through the nine ratified read-only surfaces — no tenth surface), XB-6 authority boundary preservation (source fabrics admit remote requester classes through their own admissibility surfaces; discovery cannot self-authorise locally or remotely); per-fabric trust ratified (no trust transfer, no acceptance transfer — source-side confidence and governance classification travel as provenance, never local acceptance; no authority federation; local re-evaluation obligations inherited from F:11.10 and bound at three explicit points, handed to CAND-0137); provenance subclass discipline ratified WITHIN the five ADR-0126 provenance classes — no sixth class (NQ1 routed to an explicit ADR-0126 amendment decision owned by the Authority); the delivery boundary explicit and preserved — cross-lattice subscription and federated delivery routed to CAND-0144 by the Wave 8 Commissioning Plan (ADR-0128 defers the delivery portion without naming a venue); the superseded ADR-0126 provisional Wave 9 venue recorded as explicitly superseded; open-question dispositions ratified as recorded — F9-FC3 exchange portion Resolved herein with the delivery remainder Routed, F9-FC4 Claimed by CAND-0134 (ratified as ADR-0129), F11-OQ1/OQ8 → CAND-0140, F11-OQ2 → CAND-0139/0140 (this ADR fixes the floor and minimisation discipline), F11-OQ3/OQ4/OQ5/OQ7 → CAND-0139, NQ1–NQ4 recorded with owners, no silent closure, no unowned remainder; F:10 and F:11 remain unratified corpus consumed by reference and never ratified or redefined herein; no silent resolution, no boundary leakage
    - `.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model-quality-review.md` (quality assessment: 45/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical or Major findings; five Minor findings F-1…F-5 (XB-2 intersection/never-union re-grounding; F:11 standing stated unratified-by-reference; venue supersession recorded explicitly; five citation mis-attributions corrected; two cross-reference fixes) — all remediated during authoring with the remediation record appended to the sidecar; no outstanding remediation; Observations O-1…O-4 recorded; effective recommendation READY)
    - `.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model-readiness-determination.md` (readiness determination: Path A — quality only, no DECOR Assessment Present; readiness findings RD-01…RD-10 all PASS/SUITABLE; READINESS STATUS: READY; candidate advanced to Authority Disposition; promotion target ADR-0130 confirmed as the next free corpus identifier; each F-1…F-5 remediation verified landed in the candidate text; register reconciliation verified complete for all five drift classes; carried guidance — O-3's exchange-boundary extension of the ADR-0128 delivery-time visibility discipline and the ADR-0128 O-3 volume-governance flag to be acknowledged in the CAND-0144 commissioning direction; O-2's duplicate F:11.14 locator caution applies to CAND-0139)
    - ECOS-F Register Reconciliation Act 2026-01 (ECOS-F Architecture Authority) — register reconciliation act; Wave 8 commissioning identities declared authoritative (CAND-0135 = Federated Discovery Exchange Model); former Group DF entry displaced to DF-B (Node and Mesh Membership Model) as an uncommissioned Recommissioned Concern; attached F10-OQ items returned Unassigned (Determination 4); dependency graph reconciled (ADR-0126 → CAND-0134/0135/0136; CAND-0135 → CAND-0137); CAND-0135 recorded in the Discovery architecture track with READY status; wave authoring retired in favour of serial single-candidate commissioning
    - ECOS-F Wave 8 ADR Authoring Commissioning Plan (architect direction, 2026-11-11) — authorising commission; establishes the authoritative model for Federated Discovery, Mesh Discovery Exchange, Cross-Lattice Discovery, Discovery Exchange Contracts and Discovery Federation Participation; claims and routes the F9-FC3 exchange portion (the delivery/notification portion routed to CAND-0144); directs the ten required outcomes and the immutable constraints (pipeline, context, ranking, governance, collection, validation and technology-neutrality invariants); carries the register divergence mandate; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; stewardship boundaries are the seam map for all subsequent ADRs; the Lattice boundary is the boundary this ADR's exchange crosses)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; self-contained and globally authoritative; One Assertion, Many Interpretations; exchange responses carry references and never mutate knowledge on either side of the boundary)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes are knowledge-side disciplines; a source fabric's confidence and governance classification travel only as provenance metadata, never as local acceptance)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; linkage is service-mediated and never embedded; a remote candidate reference resolves through service-mediated linkage, never embedded content)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; exchange never interprets predicate meaning; vocabulary semantics remain registry-owned on both fabrics)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; no storage, transport, federation or exchange technology is selected herein; exchange records are non-authoritative representation)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; perspective preferences carried in exchange requests remain filters and provenance, never interpretation and never authority)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; an exchanged engram reference carries no acceptance authority and discovery exchange never produces Engrams)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; exchange is not Understanding execution; cross-lattice understanding consumes imported knowledge rather than remote runtime dependencies (F:11.7), so an exchange response must never create a runtime dependency on the source fabric)
    - `docs/adr/ADR-0124-governance-stewardship-model.md` (ratified — Governance = Authority Fabric; four governing instruments (Visibility, Promotion, Challenge, Delegation); Visibility = who may see what, an independent axis; this ADR's own consumption discipline under the Authority Fabric holds that no authority is acquired, delegated or federated away by exchange — each fabric's governance evaluates its own boundary; exchange consumes admissibility and visibility and never acquires governance authority)
    - `docs/adr/ADR-0125-collection-model.md` (ratified — Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠ Authority; collection scope in an exchange request is a filter on interest, never an authority grant; collection visibility never implies artefact visibility (F:11.14))
    - `docs/adr/ADR-0126-discovery-model.md` (ratified — Discovery = Candidate Knowledge Construction; canonical pipeline Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input with monotonic narrowing and fail-closed denial; eight discovery goal types; five provenance classes (Match Basis, Scope Basis, Traversal Path, Filter Trail, Ranking Selection); nine ranking input surfaces as read-only metadata; multi-collection visibility enforcement semantics consumed only for the fail-closed denial discipline they share at the exchange boundary; F9-FC3 (Cross-Lattice Discovery) was recorded Deferred with the single-lattice assumption — the exchange portion is claimed and resolved by this ADR, the delivery remainder routed to CAND-0144; the provisional Wave 9 exchange-foundations venue named in ADR-0126's disposition record is explicitly superseded by the Wave 8 Commissioning Plan for the exchange portion)
    - `docs/adr/ADR-0127-discovery-context-model.md` (ratified — Discovery Context = Accumulated Discovery State; six-class context family; four snapshot Visibility Classes (Private, Shared, Collection, Mesh reserved) under the principle that a snapshot shares the journey, not the knowledge, with fail-closed resumption under the resumer's own visibility; context structures may cross an exchange boundary only under ratified snapshot semantics — the reserved Mesh class is NOT activated herein, activation requires an explicit ADR-0127 amendment, CAND-0135-NQ2)
    - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` (ratified — Ranking = Ordering Discipline Over Candidate Sets; Ranking Strategy = Referenced Ordering Configuration; the nine read-only input surfaces with the no-tenth-surface rule; three composition modes; Subscription = Registered Discovery Interest; notification participation with delivery-time visibility evaluation V-1…V-4, fail-closed, content-free denial records; ADR-0128 defers cross-lattice subscription and federated delivery without naming a venue — the delivery portion is routed to CAND-0144 by the Wave 8 Commissioning Plan; ranking doctrine applies unchanged over merged cross-lattice candidate sets with no tenth surface)
    - `docs/adr/ADR-0129-distributed-discovery-model.md` (ratified — Discovery Partition = Node-Local Execution Scope Of One Logical Discovery Concern; one logical candidate set across intra-fabric execution; visibility enforced at every contributing node; ranking doctrine invariant under distribution; context session-local and not a distribution mechanism; degrade-or-suspend failure semantics; ratified under the single-logical-fabric doctrine with cross-lattice discovery, federated ranking and federated delivery routed to this ADR (F9-FC3) — its Determination 10 successor contract names this ADR as the author of the cross-fabric layer above the ratified intra-fabric foundation, consuming its partition, construction, visibility and context models)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (post-reconciliation CAND-0135 entry — Discovery track, READY, titled Federated Discovery Exchange Model per the Wave 8 Commissioning Plan and Register Reconciliation Act 2026-01; projected corpus number ADR-0130; former Group DF entry displaced to DF-B — Node and Mesh Membership Model — as an uncommissioned Recommissioned Concern; F10-OQ items returned Unassigned)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Discovery cluster membership reconciled: ADR-0126/0127/0128 plus CAND-0134/0135/0136/0137; the §2.15 node/mesh-membership merge recommendation travels with DF-B, not with this Discovery-layer candidate)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (reconciled dependency graph — ADR-0126 → CAND-0134/0135/0136; CAND-0134 → CAND-0137/0143/0144; CAND-0135 → CAND-0137; the historical Group DF chain recorded as superseded)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (serial commissioning recorded — wave authoring retired; CAND-0137 confirmed next commission)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/discovery-model.md` (F:9 primary source — §3/F:9.1 model ordering; §5/F:9.2 Discovery Scope; §8 results are candidate sets; §17/F:9.5 Discovery Traversal is iterative Discovery; §19/F:9.10 provenance explains why artefacts appeared within candidate sets; §21/F:9.7 Understanding consumes Discovery outputs; Future Concerns — F9-FC3 Cross-Lattice Discovery verbatim, Deferred)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md` (F:11 primary source for the exchange side — NOT ratified corpus, consumed by reference and never ratified or redefined herein; ratification of the exchange corpus is owned by CAND-0139 and the forthcoming federation-trust successor: §2 governed-before-connected; §3/F:11.1 three Lattice boundary models; §4/F:11.2 governance-first exchange; §8/F:11.6 cross-lattice discovery permitted only where governance allows; §9/F:11.7 imported knowledge, never remote runtime dependencies; §10/F:11.8 trust survives exchange through provenance preservation; §11/F:11.9 cross-organisational exchange default-deny; §12/F:11.10 exchange never bypasses validation; §13/F:11.14 collection visibility does not imply artefact visibility, F:11.17 imported knowledge remains subject to local governance; §14/F:11.19–11.20 five exchange modes — federation establishes governed cooperation, never automatic visibility; §15/F:11.12 governance alignment levels; §17/F:11.27–11.28 provenance preserved, extended and minimised; §18/F:11.15, F:11.29 trust scale)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10 source material — NOT ratified corpus, consumed by reference: §1 scope boundary excluding multiple lattices and cross-lattice exchange (deferred to F:11); §3/F:10.1 Lattice as peer fabric; §4/F:10.2 capability-based participation; §8/F:10.10 topology neutrality; §12/F:10.14 fabric service deployment independence; §15/F:10.22–10.25 node membership and lifecycle; ratification belongs to the forthcoming Distributed Fabric Foundations ADR)
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0135 is promoted as
ADR-0130, accepting the continuing candidate/corpus offset. The register
placeholders DF-A, DF-B and DF-C (Distributed Fabric Foundations; Node
and Mesh Membership Model; Placement Policy Framework) carry no reserved
corpus identifiers and shall receive the next available corpus
identifiers at the time of their recommissioning and ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-12 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0130; Effective Date: 2026-11-12). Promoted from
`.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md`
per the promotion authorisation. The quality review recorded no Critical
or Major findings and five Minor findings (F-1…F-5) all remediated during
authoring before review close; the readiness determination recorded
readiness findings RD-01…RD-10 all PASS with READINESS STATUS READY and
verified each remediation landed in the candidate text; the authoring-time
register divergence was reconciled by Register Reconciliation Act 2026-01
before readiness — the Wave 8 commissioning title "Federated Discovery
Exchange Model" is authoritative, the former Group DF entry was displaced
to DF-B (Node and Mesh Membership Model) as an uncommissioned concern, and
the attached F10-OQ assignments were returned Unassigned. One
promotion-time editorial application of no architectural substance was
made at promotion: the ratified-baseline sentence in the Context section
was updated to record ADR-0129 as ratified (ADR-0115 through ADR-0129).

This ADR refines ADR-0126 and ADR-0128 at their cross-fabric boundaries,
consumes ADR-0115 through ADR-0125 and ADR-0127, and sits above the
ratified intra-fabric distribution foundation of ADR-0129. It must not
redefine Discovery = Candidate Knowledge Construction, the canonical
pipeline, monotonic narrowing, fail-closed denial, the five provenance
classes, Ranking Position = Ordering Fact, Discovery Context = Accumulated
Discovery State, the snapshot Visibility Classes, Ranking = Ordering
Discipline Over Candidate Sets, the nine ranking input surfaces,
Subscription = Registered Discovery Interest, or the Authority Fabric.
Successor ADRs (CAND-0137, CAND-0139, CAND-0140, CAND-0143, CAND-0144, the
forthcoming Distributed Fabric Foundations ADR and future
exchange-layer ADRs) refine this ADR's exchange model and must not
redefine the following ratified doctrine without an explicit amendment to
this record: Federated Discovery Exchange is a boundary-composed concern —
not a fabric, not a capability, not a pipeline stage and not a Discovery
type — the governed cross-boundary relationship between independent
Knowledge Fabrics joined by explicit exchange relationships; the six
boundary-composition rules XB-1…XB-6 — source-enforced visibility
(remote execution runs under source governance first, fail-closed),
intersection admission (cross-lattice admission is the intersection of
the two admissibility decisions; visibility is evaluated per fabric and
never unioned across the boundary), fail-closed content-free denial,
monotonic narrowing preservation (exchange never widens any filter stage
or re-opens a closed local filter), ranking boundary preservation (the
nine read-only surfaces over merged candidate sets; no tenth surface),
and authority boundary preservation (no self-authorisation locally or
remotely); per-fabric trust — no trust transfer, no acceptance transfer
(source-side confidence and governance classification travel as
provenance, never local acceptance), no authority federation, and local
re-evaluation obligations bound at the three explicit points and handed
to CAND-0137; provenance subclassing WITHIN the five ADR-0126 provenance
classes — no sixth class (NQ1 routed to an explicit ADR-0126 amendment
decision owned by the Authority); the reserved Mesh snapshot Visibility
Class is NOT activated herein — activation requires an explicit ADR-0127
amendment (NQ2); the exchange portion of F9-FC3 is Resolved by this ADR,
while the delivery remainder (cross-lattice subscription and federated
delivery) remains Routed to CAND-0144 — no successor may treat the
delivery portion as resolved; F9-FC4 was resolved by ADR-0129; F9-OQ1…
F9-OQ5 stand as dispositioned by ADR-0126, ADR-0127 and ADR-0128;
F9-FC1, F9-FC6, F9-FC7 and F9-FC8 remain Deferred unchanged; F9-FC5
remains Deferred and intentionally unowned; F11-OQ ownership stands as
recorded (F11-OQ1/OQ8 → CAND-0140; F11-OQ2 → CAND-0139/0140;
F11-OQ3/OQ4/OQ5/OQ7 → CAND-0139) with NQ3 and NQ4 deferred unowned;
F:10 and F:11 are consumed by reference only and are never ratified or
redefined by this ADR.

## Context

The foundation, interpretation, understanding, governance, organisation,
discovery, discovery-context, discovery-ranking and distributed-discovery
layers are ratified: ADR-0115 through ADR-0129 (Knowledge Ontology and
Stewardship Foundations; Knowledge Assertion Model; Fact Status and
Behaviour Profiles; Relationship Model; Relationship Vocabulary; Relationship
Storage Representation; Perspective and Lens Registry Model; Engram Model;
Understanding Model; Governance Stewardship Model; Collection Model;
Discovery Model; Discovery Context Model; Discovery Ranking Strategy Model;
Distributed Discovery Model).

ADR-0126 ratified Discovery as Candidate Knowledge Construction with the
canonical pipeline Governance Filter → Collection Filter → Discovery Execution
→ Candidate Set → Understanding Input, monotonic narrowing, fail-closed denial,
five provenance classes, the nine read-only ranking input surfaces, and
multi-collection visibility enforcement semantics (scope intersects, visibility
unions, denial fails closed). ADR-0127 ratified Discovery Context as
Accumulated Discovery State with immutable states, four-mode decay, and four
snapshot Visibility Classes — Private, Shared, Collection, and Mesh reserved —
under the principle that a snapshot shares the journey, not the knowledge.
ADR-0128 ratified Ranking = Ordering Discipline Over Candidate Sets,
registry-stewarded strategies, subscriptions as registered discovery interest,
and notification participation with mandatory delivery-time visibility
evaluation.

The ratified corpus carries one deliberate open seam. ADR-0126 recorded F9-FC3
— Cross-Lattice Discovery — as Deferred, carrying the F:9 source wording:

```text
Current Discovery assumes a single logical Lattice. Future support for Multiple
Lattices, Federated Discovery and Cross-Lattice Traversal requires further
investigation.
```

ADR-0128 repeated the assumption and fenced it: its ranking and delivery
semantics assume a single logical Lattice, and cross-lattice subscription and
federated delivery remain deferred (F9-FC3), with the delivery portion routed
to CAND-0144. The source corpus is consistent: F:10 assumes a single logical
Lattice Fabric and intentionally excludes Multiple Lattices, Lattice
Boundaries, Federation and Cross-Lattice Knowledge Exchange, deferring them to
F:11; F:11 supplies the unratified source material on the other side — consumed
by reference like F:10, its ratification owned by CAND-0139 and the
forthcoming federation-trust successor — exchange occurs between independent
Knowledge Fabrics and is governed before
it is connected; cross-lattice discovery is permitted only where governance
allows and is a governance-controlled capability rather than a networking
capability (F:11.6); provenance is preserved and extended, never replaced
(F:11.8); imported knowledge participates in local re-evaluation and exchange
never bypasses validation (F:11.10).

The distributed fabric foundations (F:10) are NOT yet ratified corpus; they
are consumed as source material by reference only, and this candidate records
a dependency on the forthcoming Distributed Fabric Foundations ADR.

The architecture now has discovery, context, ranking, subscription and
notification within a single logical Lattice — but no ratified model for how
discovery behaves when more than one lattice exists, how requests cross a
lattice boundary, what may return, who enforces visibility, what provenance
travels, and how trust is evaluated. This ADR closes that gap for the exchange
portion of F9-FC3.

## Problem Statement

Six concerns remain architecturally undefined:

```text
1. Discovery Exchange identity — what a Discovery Exchange IS between
   lattices; whether it is a new discovery type, a knowledge-exchange
   duplicate, a pipeline stage or a first-class discovery-layer construct;
   and what its components are.
2. Exchange request composition — how a federated discovery request is
   formed, what inputs, scopes and constraints it carries, who may
   participate, and how the exchange composes with the ratified canonical
   pipeline without redefining it.
3. Exchange response semantics — what may cross the boundary back; whether
   knowledge moves or references move; what provenance must travel; and
   what the response remains under ADR-0126.
4. Cross-fabric visibility — who enforces visibility across the boundary,
   under whose governance, with what failure posture, and whether either
   fabric can gain visibility it does not otherwise hold.
5. Exchange provenance and trust — how the five ratified provenance classes
   and the F:11 provenance-preservation principle compose; how trust is
   evaluated across fabrics; and how the F:11.10 re-evaluation principle
   binds discovery exchange.
6. Recovery, mesh coordination and disposition — the fail-closed degradation
   and record-keeping expectations exchange imposes; how meshes coordinate
   discovery exchange relative to within-lattice distribution; what
   successors owe; and the explicit disposition of F9-FC3 and every
   inherited and newly created concern.
```

Without these, the single-lattice assumption fenced by ADR-0126 and ADR-0128
has no successor path, cross-lattice behaviour would emerge unratified at the
execution boundary, and F9-FC3's exchange portion would remain open inside an
otherwise closed discovery family.

## Decision Drivers

```text
D-1   F9-FC3 is deferred in ADR-0126 and fenced in ADR-0128; the Wave 8
      Commissioning Plan claims the exchange portion for this candidate and
      must resolve it without redefining discovery behaviour.
D-2   Discovery = Candidate Knowledge Construction (ADR-0126) is unchanged;
      the canonical pipeline is unchanged; monotonic narrowing and fail-closed
      denial are preserved across the exchange boundary.
D-3   Discovery Context = Accumulated Discovery State (ADR-0127) is unchanged;
      context structures may be exchanged only per ratified snapshot
      semantics; the four snapshot Visibility Classes are consumed unchanged.
D-4   Ranking = Ordering Discipline Over Candidate Sets (ADR-0128) is
      unchanged; the nine read-only input surfaces hold with no tenth surface;
      cross-lattice ranking follows the exchange contract herein without
      redefining ranking doctrine.
D-5   Exchange consumes governance authority and never acquires it: under
      the Authority Fabric (ADR-0124), this ADR's own consumption discipline
      holds that no authority is acquired, delegated or federated away by
      exchange; Visibility authority remains ADR-0124 / CAND-0139 —
      consumed, never redefined, never delegated to exchange.
D-6   Collection = Scope And Purpose; Membership ≠ Ownership; Collection ≠
      Authority (ADR-0125); collections never own discovery and exchange
      scope is never an authority grant.
D-7   Exchange never bypasses validation or re-evaluation (F:11.10);
      contradiction and re-evaluation semantics belong to CAND-0137.
D-8   Knowledge exchange (F:11 / CAND-0139) and federation trust mechanics
      (CAND-0140) are consumed by reference; discovery exchange neither
      duplicates nor redefines them.
D-9   Implementation neutrality: no protocols, transports, frameworks,
      consensus mechanisms or topology selections; F:10 is consumed as source
      material by reference with a recorded dependency on the forthcoming
      Distributed Fabric Foundations ADR.
```

## Options Considered

### OC-1 — Federated Discovery As A New Discovery Type

Cross-lattice discovery introduced as a new discovery goal type or request
class alongside the ratified eight goals. Rejected: it would amend ADR-0126's
ratified goal registry, split discovery into local and federated variants, and
force every downstream consumer to specialise. Discovery exchange is
participation infrastructure for the existing pipeline, not a new kind of
discovery.

### OC-2 — Discovery Exchange As Knowledge Exchange

Modelling federated discovery as a specialised use of F:11's five knowledge
exchange modes — discovery handled by importing, subscribing to or sharing
knowledge, with local discovery executing over imported copies. Rejected: it
duplicates and misapplies F:11. Knowledge exchange moves knowledge artefacts;
discovery exchange requests and returns candidate knowledge references as
discovery outputs. Discovery over an imported estate is local discovery over
local knowledge, silently converting every federated query into a replication
event.

### OC-3 — Federated Visibility Extension

A cross-fabric visibility layer computing a merged visibility decision over
both fabrics' policies, with exchange mediating the merged result. Rejected:
it redefines visibility authority. Visibility = who may see what, an
independent axis owned by ADR-0124 with policy mechanics belonging to
CAND-0139; under this ADR's own consumption discipline no authority is
acquired, delegated or federated away by exchange, and a merged decision
would create exactly such an acquisition.
Visibility is enforced per fabric; admission composes the two decisions.

### OC-4 — Exchange As A Pipeline Stage

Federated consultation inserted into the canonical pipeline as a new stage
(for example as a remote pre-filter feeding the Governance Filter). Rejected:
it reorders or extends the canonical pipeline, which is canonical,
non-reorderable and closed under ADR-0126. Exchange participates at the
Discovery Execution boundary — execution may consult participating lattices —
without adding, removing or reordering any stage.

### OC-5 — Trust Federation And Credential Passing

A source fabric's trust verdicts, acceptance state or governance
classifications accepted by the requesting fabric as authority — trust
established once at the federation level and carried with candidates as a
credential. Rejected: trust never crosses as authority. Trust is evaluated per
fabric (F:11.15/F:11.29); imported knowledge remains subject to local
governance, trust evaluation and re-evaluation (F:11.17); exchange never
bypasses validation (F:11.10). Source-side confidence travels as provenance,
never as local acceptance.

### OC-6 — Boundary-Composed Exchange: Governance-Controlled Cross-Lattice Discovery With Source-Enforced Visibility, Provenance-Extending Responses, Per-Fabric Trust Evaluation And Fail-Closed Degradation (Selected)

Discovery Exchange is a first-class discovery-layer construct exercising
cross-lattice discovery between independent Knowledge Fabrics joined by
explicit exchange relationships. A federated discovery request is a ratified
Discovery Request plus a declared Exchange Directive; it composes at the
Discovery Execution boundary with the pipeline unchanged. Responses carry
candidate knowledge references with governed provenance — never knowledge
mutation. Visibility is enforced at the source fabric under source governance,
re-joined under the requesting fabric's governance, with intersection admission
and fail-closed denial at both boundaries. Provenance is preserved, extended
and minimised within the five ratified classes. Trust is evaluated per fabric
from read-only metadata. Imported references participate in local
re-evaluation. Degradation fails closed with recorded, never silent,
unavailability. No technology, protocol, transport, framework or topology is
selected.

## Decision

### Determination 1 — Discovery Exchange Identity

**Discovery Exchange is the governed cross-lattice discovery capability
between independent Knowledge Fabrics.** Discovery Exchange is ratified as a
**first-class discovery-layer construct** — a capability exercised between
participating lattices through explicit exchange relationships, through which
federated discovery requests cross a lattice boundary and candidate knowledge
references return. It is not a new discovery type, not a knowledge exchange
duplication and not a pipeline stage.

```text
Discovery Exchange  =  Governed Cross-Lattice Discovery Capability
exercised between
Participating Lattices  =  Independent Knowledge Fabrics joined by an
                           explicit exchange relationship
```

**Components.** The construct has three ratified components:

```text
Exchange Relationship   the governed cooperation context between two lattices
                        — an explicit, revocable agreement (federation
                        agreement per F:11.6/F:11.30–32, owned by CAND-0139)
                        establishing that discovery exchange is permitted, at
                        what trust and alignment posture, and under which
                        constraints; connectivity never implies an exchange
                        relationship, and an exchange relationship never
                        automatically grants visibility
Exchange Request        a ratified Discovery Request extended with a declared
                        Exchange Directive (Determination 2)
Exchange Response       a discovery-layer record of candidate knowledge
                        references with governed provenance (Determination 3)
```

**What Discovery Exchange is not:**

```text
not a Discovery Type    exchange adds no goal, no request class and no result
                        class to the ratified goal registry; a federated
                        discovery request is an ordinary Discovery Request
                        whose execution may consult participating lattices
                        (ADR-0126)
not Knowledge Exchange  knowledge exchange is F:11's concern — Import, Shared
                        Reference, Subscription, Mirror and Federation over
                        knowledge artefacts, owned by CAND-0139; discovery
                        exchange moves candidate references as discovery
                        outputs, never knowledge copies, never import
not Federation          federation is the governed cooperation relationship
                        between lattices (F:11.19/F:11.20); discovery exchange
                        is a capability exercised within it — federation
                        establishes governed cooperation and never
                        automatically grants visibility or discovery
not a Pipeline Stage    exchange composes at the Discovery Execution boundary;
                        it neither reorders nor extends the canonical pipeline
                        (ADR-0126)
not Visibility Authority
                        exchange enforces no visibility of its own; each
                        fabric enforces its own visibility under its own
                        governance (ADR-0124; Determination 4)
not a Transport         no protocol, transport, framework or topology is
                        ratified herein; the exchange relationship is a
                        governance construct, not a networking construct
                        (F:11.6)
```

**Stewardship and ownership.** Discovery Exchange behaviour is discovery-layer
doctrine owned by this ADR. The exchange relationship is an exchange-layer
artefact owned by CAND-0139 and consumed by reference; the trust and alignment
mechanics it references are owned by CAND-0140 and consumed read-only —
Discovery Exchange never redefines either. Discovery is one of the first-class
Minimum Capability Definitions (F:10.2 source material); exchange extends that
capability across a lattice boundary without changing what it is.

### Determination 2 — Exchange Requests And Pipeline Composition

**A federated discovery request is a ratified Discovery Request plus an
Exchange Directive.** The Discovery Request itself is unchanged: identity,
intent, discovery scope, collection scope, strategy reference, perspective
inputs and requester identity carry exactly the ADR-0126 semantics. The
Exchange Directive is the declared cross-lattice participation scope that
authorises the request's execution to consult participating lattices.

```text
Exchange Request  =  Ratified Discovery Request + Exchange Directive
Exchange Directive  =  declared cross-lattice participation scope: which
                       participating lattices (by exchange relationship
                       reference) may be consulted, under which request-scoped
                       constraints, with what response expectations
```

**Directive inputs.** The Directive declares only what the ratified request
model can express plus exchange participation:

```text
Participation Set    the exchange relationships the request may exercise —
                     declared by reference to the agreement artefacts
                     (CAND-0139), never by ad-hoc network location
Scope Constraints    the ratified discovery and collection scope classes,
                     applied identically to local and remote consultation
Response Expectations
                     per-participant response bounds — request-scoped
                     configuration, never authority
Context Binding      optional snapshot continuation under ADR-0127 (D-3)
No Directive         the default: the request executes entirely locally
```

**Pipeline composition.** Exchange participates at the Discovery Execution
boundary. The canonical pipeline is consumed unchanged:

```text
Requesting fabric
    Governance Filter (local) → Collection Filter (local)
        → Discovery Execution, where execution MAY issue Exchange Requests
          to the Participation Set
        → Candidate Set (local candidates ∪ admitted remote candidates)
        → Ranking (ADR-0128, unchanged) → Understanding Input
Source fabric (per participant)
    Governance Filter (source) → Collection Filter (source)
        → Discovery Execution (source) → Exchange Response
```

**Boundary composition rules.**

```text
XB-1  Remote execution runs under source governance first: a source fabric
      never answers an exchange request outside its own governance filter,
      collection filter and visibility — fail-closed (F:11.6; ADR-0126
      unchanged at source).
XB-2  A remote candidate enters the requesting fabric's Candidate Set only if
      admissible under both fabrics' evaluations — cross-lattice admission is
      the INTERSECTION of the two admissibility decisions, applying the
      double filter-stage narrowing discipline of XB-4 at the lattice
      boundary: visibility is evaluated per fabric and never unions across
      the boundary; the ratified multi-collection semantics (ADR-0126) are
      cited only for the fail-closed denial discipline they share.
XB-3  Denial at either boundary fails closed and is recorded content-free at
      the boundary that denies. A remote candidate denied by either fabric is
      absent from the Candidate Set; the denial record explains nothing about
      the denied content.
XB-4  Monotonic narrowing is preserved across the boundary: exchange never
      widens any filter stage, never re-opens a closed local filter, and
      never introduces candidates by any path other than the double-boundary
      evaluation above.
XB-5  Ranking applies unchanged over the merged candidate set; remote
      provenance is read as ordinary read-only metadata through the nine
      ratified surfaces — no tenth surface (ADR-0128).
XB-6  A source fabric sees an exchange request as a governed discovery request
      from a remote requester class: its own admissibility surfaces
      (ADR-0124) bound which remote requester classes may consult it at all.
      Discovery cannot self-authorise, locally or remotely.
```

**Participation rules.** Exchange participation is governance-bounded at
three independent gates, all of which must hold:

```text
Gate 1 — Relationship    an explicit, current exchange relationship exists
                         between the fabrics and covers discovery exchange;
                         agreements are revocable, and revocation ends future
                         exchange without invalidating prior discovery records
                         (F:11.30–32 source material)
Gate 2 — Alignment       the governance alignment posture permits discovery:
                         Level 0 (No Trust) denies discovery entirely — no
                         exchange, no federation, no subscription (F:11.12);
                         Levels 1–3 permit discovery as bounded by the
                         agreement
Gate 3 — Requester       the requester's own governance permits cross-lattice
Admissibility            consultation for this goal and scope (an ADR-0124
                         admissibility surface consumed read-only), and the
                         source fabric's admissibility surfaces admit the
                         remote requester class (XB-6)
```

Trust additionally gates which capabilities the relationship carries
(Determination 6); no gate substitutes for another, and denial at any gate
fails closed.

**What the Exchange Directive is not:**

```text
not an Authority Grant     scope is a filter on interest, never a visibility
                           or governance grant — a request matches only what
                           both fabrics would show anyway (ADR-0125/0126)
not a Context Carrier      the directive does not export live context; context
                           crosses only as ratified snapshot semantics
                           (Determination 4)
not a Strategy Override    remote execution uses source-side strategy
                           configuration under the source fabric's own
                           governance; the requesting fabric's strategy
                           applies at ranking over the merged set (ADR-0128)
```

### Determination 3 — Exchange Responses

**An Exchange Response is a discovery-layer record of candidate knowledge
references with governed provenance.** Results crossing the boundary remain
discovery outputs per ADR-0126: candidate sets, not Understanding outputs, not
interpretations, not engrams, not knowledge mutations.

```text
Exchange Response  =  Discovery-Layer Record Of Candidate Knowledge
                      References With Governed Provenance
carries    candidate references — to the artefact classes the request's
           ratified discovery scope admits, each with the source fabric's
           governed provenance subset (Determination 5) and the boundary
           evaluation outcomes
never      knowledge content copies, knowledge mutations, governance acts,
           interpretations, trust verdicts, acceptance decisions, or live
           context state
```

**Reference discipline.** References are references. Assertions are
self-contained and globally authoritative with no embedded relationships,
engrams or collections (ADR-0116/F:10.4 source material); linkage is
service-mediated and never embedded (ADR-0118); discovery results are
references and discovery never mutates knowledge — on either side of the
boundary. A returned reference is resolved, or not, under the requesting
fabric's disciplines. If resolution requires the source fabric, that is
knowledge exchange's concern (F:11.20 shared-reference semantics), owned by
CAND-0139. Discovery Exchange returns references; how a reference is later
resolved, imported or shared is not discovery's act.

**What may never cross the boundary in a response:**

```text
Knowledge mutation          exchange never writes to the source fabric's
                            knowledge and never materialises knowledge in the
                            requesting fabric as a side effect of discovery
                            (ADR-0116; import is knowledge exchange, exercised
                            separately)
Governance acts             no promotion, challenge, delegation or acceptance
                            decision crosses; acceptance is a governance
                            instrument of the fabric that owns the knowledge
                            (ADR-0124)
Interpretation              no interpretations or Understanding outcomes
                            cross; Understanding Event execution remains local
                            (ADR-0123); a response never creates a runtime
                            dependency on the source fabric (F:11.7)
Trust verdicts              no fabric's trust evaluation crosses as authority
                            (Determination 6)
Live context state          no activation states, chains, windows or lineage
                            cross as state; snapshots only (Determination 4)
```

**Result semantics preserved.** An exchange response contributes candidates
to the requesting fabric's Candidate Set and nothing else. The merged
candidate set is a normal ADR-0126 candidate set: ranked by the requesting
fabric's strategy (ADR-0128), feeding the Understanding Input contract
unchanged, with remote members carrying origin-distinguishing provenance. A
remote candidate is never privileged by its origin: an exchanged reference
ranks, filters and narrows exactly as a local one.

### Determination 4 — Cross-Fabric Visibility

**Visibility is enforced at the source fabric, under source governance, and
re-joined at the requesting fabric — with intersection admission and
fail-closed denial at both boundaries.** Visibility authority remains
ADR-0124 / CAND-0139: consumed, never redefined, never delegated to exchange.

```text
Cross-Fabric Visibility  =  Per-Fabric Visibility Enforcement With
                            Intersection Admission
enforced    at the source fabric, under source governance, at exchange time —
            a source fabric answers only what its own visibility permits
            (XB-1)
re-joined   at the requesting fabric, under requesting governance, at
            admission into the Candidate Set and again at consumption — under
            the requesting party's own visibility context (XB-2)
authority   the ADR-0124 Visibility instrument; policy mechanics CAND-0139 —
            the exchange boundary consumes both fabrics' evaluations and
            defines none
denial      fails closed, content-free, recorded at the boundary that denies
            (XB-3)
```

**The two inabilities.** The intersection rule yields the ratified guarantee:

```text
A requesting fabric gains no visibility its own governance does not grant:
its local governance filter, collection filter and visibility context apply
to remote candidates exactly as to local ones.
A requesting fabric gains no visibility the source fabric denies: the source
fabric's evaluation runs first, and denial there is final for that candidate
in that exchange.
```

**Visibility moves independently of exchange.** Visibility is an independent
axis (ADR-0124) that moves independently of exchange state. A candidate
admissible at exchange time may be denied at consumption time; admission into
a candidate set does not freeze visibility. Any later consumption of a remote
candidate reference re-evaluates under the consuming party's own visibility,
mirroring the ADR-0128 delivery-time discipline (V-1…V-4) at the exchange
boundary. Denial after admission is a content-free record; it never
retroactively mutates the recorded discovery result.

**Collection visibility.** F:11.14 is consumed: collection visibility does
not imply artefact visibility. A collection scope in an exchange request
constrains interest; it never relaxes the source fabric's artefact-level
visibility, and a collection reference returned in a response says nothing
about the visibility of its members at the source. Membership ≠ Ownership and
Collection ≠ Authority hold across the boundary unchanged (ADR-0125).

**Context structures crossing the boundary.** Discovery Context = Accumulated
Discovery State is unchanged (ADR-0127). Context structures may cross an
exchange boundary only per ratified snapshot semantics: a snapshot shares the
journey, not the knowledge, and resumption occurs under the resumer's own
visibility with fail-closed resumption. A snapshot may cross only under its
ratified Visibility Class — Private, Shared or Collection, with the owner's
explicit sharing authorisation, under governed minimisation.

```text
The reserved Mesh snapshot Visibility Class is NOT activated herein. Activating
it would be an amendment to ADR-0127, and no silent boundary edit is permitted.
Until an explicit amendment, no snapshot crosses an exchange boundary by virtue
of the Mesh class, and no successor may assume the class is active. The
activation question is recorded as CAND-0135-NQ2 (Determination 10).
```

### Determination 5 — Exchange Provenance

**Provenance travels with exchanged candidate references; the five ratified
provenance classes are consumed unchanged; exchange adds a provenance
discipline WITHIN them, not a sixth class.** The F:11 principle is source doctrine (unratified corpus, consumed by
reference): trust survives exchange through provenance preservation;
imported artefacts extend provenance and never replace it (F:11.8, F:11.28);
provenance is governed and may be intentionally minimised (F:11.27);
sufficient provenance for trust, audit, governance and re-evaluation must
travel (F:11.14/F:11.27).

```text
Exchange Provenance  =  The Provenance Discipline Governing What Travels With
                        An Exchanged Candidate Reference
principle      provenance is preserved and extended, never replaced
               (F:11.8/F:11.28)
minimisation   provenance is governed; the source fabric filters its
               provenance estate at the boundary — restricted provenance
               (private governance decisions, sensitive evidence, protected
               sources, commercial information) may remain in the originating
               lattice (F:11.27)
floor          the travelling subset is sufficient for trust establishment,
               audit, governance and re-evaluation (F:11.27); a reference
               whose floor is unmet is a defective exchange response
classes        the five ratified ADR-0126 classes — Match Basis, Scope Basis,
               Traversal Path, Filter Trail, Ranking Selection — are consumed
               unchanged; the discipline below is a SUBCLASS within them, not
               a sixth class
```

**The exchange-provenance subclass discipline.** Implemented entirely within
the ratified classes:

```text
Match/Scope Basis     the source lattice identity and the exchange
                      relationship reference travel with every exchanged
                      reference — a consumer can always answer "which lattice,
                      under which agreement, did this come from"
Traversal Path        boundary crossings are recorded as path events — a
                      remote hop is a recorded traversal step, never an
                      invisible continuation of a local traversal (F:9.5
                      extended, not redefined)
Filter Trail          boundary evaluation outcomes (source-side evaluation and
                      requester-side admission) are recorded; an admitted
                      candidate carries both evaluations (XB-1/XB-2 audit
                      surface)
Ranking Selection     ranking over the merged candidate set records surface
                      readings exactly as it does locally; remote provenance
                      is read as ordinary read-only metadata (ADR-0128; no
                      tenth surface)
```

**The extension question, recorded and routed.** Whether exchange provenance
ultimately warrants a first-class sixth provenance class in ADR-0126 — a
dedicated Exchange Basis class carrying the full boundary-evaluation record —
is an explicit amendment question. This ADR does NOT silently extend the five
classes: the subclass discipline above is a discipline within them, and the
sixth-class question is recorded as CAND-0135-NQ1 (Determination 10), routed
to an explicit ADR-0126 amendment decision owned by the ECOS-F Architecture
Authority. No successor may assume a sixth class exists. The related open item
F11-OQ2 remains open and owned by CAND-0139/0140; this ADR consumes it
read-only and fixes nothing they own.

### Determination 6 — Exchange Trust Boundaries

**Trust is evaluated per fabric; exchange consumes governance and trust
metadata read-only; imported references participate in local re-evaluation —
exchange never bypasses validation.** Trust never crosses as authority.

```text
Exchange Trust Boundary  =  Per-Fabric Trust Evaluation With Read-Only Trust
                            Metadata Exchange
trust        evaluated per fabric; no fabric inherits another's trust
             verdicts, acceptance state or authority (F:11.15/F:11.29/F:11.17)
alignment    governance alignment gates capability: Level 0 (No Trust) denies
             discovery entirely; Levels 1–3 permit discovery as bounded by the
             agreement and the trust posture (F:11.12)
metadata     trust and governance metadata cross the boundary read-only, as
             provenance (Determination 5) — never as authority, never as
             credentials
principle    trust extends capability; governance constrains capability
             (F:11.15) — both per fabric
```

**Per-fabric evaluation.** Every trust-relevant decision on each side of the
boundary is made by the fabric that owns the decision:

```text
Source fabric     evaluates the remote requester's standing under its own
                  governance; evaluates what it will answer; filters its own
                  provenance estate; applies its own trust posture to the
                  response detail it returns (F:11.25/F:11.19 — governance-
                  and trust-driven, not connectivity-driven)
Requesting fabric evaluates each exchanged candidate reference under its own
                  confidence discipline (ADR-0117), its own governance
                  instruments (ADR-0124) and its own trust posture; source-side
                  confidence and governance classification arrive as provenance
                  metadata and are weighed, not obeyed
```

**The F:11.10 invariant, inherited for discovery exchange.** Imported
knowledge participates in local Mesh Re-Evaluation; knowledge exchange expands
understanding and does not bypass validation (F:11.10, F:11.17). For discovery
exchange this binds at three points:

```text
Observation    observing a remote candidate through discovery imports
               nothing: an exchanged reference is a discovery output, and
               discovery never mutates knowledge (ADR-0116/0126)
Import         when a reference is separately imported through knowledge
               exchange, the import routes through local re-evaluation
               (CAND-0137's pipeline; Determination 9) — discovery exchange
               never offers an import path that bypasses it
Authority      no exchange response may carry local acceptance: a remote
               candidate's source-side confidence, governance classification
               and acceptance state are provenance weighed locally, and the
               requesting fabric's instruments decide locally
```

**What the trust boundary is not:**

```text
not Trust Federation       no credential passes that establishes trust once
                           for all fabrics (OC-5 rejected); each fabric
                           evaluates
not Acceptance Transfer    a source fabric's Accepted state is metadata,
                           never local acceptance (ADR-0117/0122/0124)
not Governance Delegation  governance authority is never acquired, delegated
                           or federated away (ADR-0124); alignment levels
                           describe postures, not merged authorities
not a Validation Bypass    validation and re-evaluation semantics are
                           untouched; contradiction and re-evaluation belong
                           to CAND-0137 (Determination 9)
```

### Determination 7 — Exchange Recovery Expectations

**Exchange degrades fail-closed, records everything, and imposes
contract-grade obligations on persistence and recovery.** Retry and resume
posture is architectural discipline bounded by the fail-closed rules;
mechanics are operational and belong to CAND-0144.

```text
Exchange Recovery Expectations  =  Fail-Closed Degradation With
                                   Contract-Grade Record-Keeping
local primacy    a requesting fabric's pipeline completes on local candidates
                 when exchange is unavailable or declined; degradation is
                 recorded in the result's provenance, never silent — a
                 consumer can always distinguish "no local candidates" from
                 "local candidates, exchange unavailable"
participant      an unresponsive, failing or revoked source lattice is
failure          UNAVAILABILITY — recorded distinctly from denial; both fail
                 closed; neither yields partial content. A response is
                 complete per participant or absent: there is no silently
                 truncated exchange response
records          exchange requests, directives, responses, boundary
                 evaluations, unavailability and denial records are
                 discovery-layer records with full lineage, owed persistence
                 (CAND-0143) and recovery treatment (CAND-0144)
retry            retry/resume mechanics are operational (CAND-0144) and
                 architecturally bounded: retries never relax visibility,
                 never replay stale denials as grants, never bypass
                 re-evaluation, never resurrect expired or revoked
                 agreements, and never deliver what either boundary denies
```

**Degradation posture.** Fail-closed degradation composes with the pipeline
discipline: a participant that cannot answer contributes no candidates, and the
pipeline continues with the remainder — unavailability recorded per participant
in the result's provenance. A revoked agreement is unavailability for future
exchange, not a denial of past records: previously recorded exchange results
persist as discovery-layer records of what occurred, never as claims about
current visibility.

**What CAND-0143 owes exchange records.** Persistence and tiering treatment
for exchange records consistent with ADR-0120 neutrality and the F:12
operational-tiering source material:

```text
Exchange request and directive records persist with the discovery results
    they produced
Exchange response records persist with their provenance subset and boundary
    evaluations
Lineage integrity: an exchanged candidate reference without its
    source-lattice identity, exchange relationship reference and boundary
    evaluations is a defective record (Determination 5's floor applies at
    rest, not only in transit)
Recovery must restore exchange lineage with the results it belongs to;
    recovery of exchange state is a CAND-0143 concern
```

**What CAND-0144 owes exchange records.** The operational-durability contract
behind the architectural discipline:

```text
Retry, resume and back-off mechanics for exchange records, bounded by the
    retry invariants above
Unavailability signalling semantics between fabrics (architectural
    discipline fixed herein; mechanics theirs)
Federated delivery and notification mechanics — the routed remainder of
    F9-FC3, routed to CAND-0144 by the Wave 8 Commissioning Plan (ADR-0128
    defers the delivery portion without naming a venue); delivery-time
    visibility evaluation V-1…V-4 applies at every delivery boundary,
    including the exchange boundary
Volume governance over cross-lattice exchange load, extending the
    subscription-volume obligation flagged at the ADR-0128 disposition
    (Observation O-3)
```

No recovery, transport or delivery technology is selected. The fail-closed
disciplines herein are architectural and bound every operational posture: no
mechanism may deliver what either boundary denies or silently drop without
the recorded, content-free record.

### Determination 8 — Mesh Discovery Contracts

**Distribution is within-lattice; federation is cross-lattice; the two
compose at the lattice boundary and neither subsumes the other.** Mesh
Discovery Contracts are the coordination disciplines by which meshes host,
distribute and federate discovery exchange without altering discovery
semantics.

```text
Mesh Discovery Contract  =  The Coordination Discipline Between Distribution
                            (Within-Lattice) And Federation (Cross-Lattice)
distribution   one logical lattice distributed across nodes; discovery
               execution may be fully distributed across capability-bearing
               nodes (F:10.14 source material; CAND-0134) — every node's
               discovery runs the same ratified pipeline over the same single
               logical Lattice
federation     independent lattices — each a single logical Lattice however
               internally distributed — coordinating discovery through the
               Discovery Exchange model (Determinations 1–7)
composition    a mesh may host multiple lattices (F:11.1) and participate in
               inter-mesh federation; both compose: within-lattice
               distribution is invisible to the exchange contract, and
               cross-lattice exchange is invisible to within-lattice
               distribution
neither        distribution never becomes federation; federation never
substitutes    substitutes for distribution; they are independent axes meeting
               at the lattice boundary
```

**Coordination rules.**

```text
M-1  Exchange participation is a lattice-level capability exercised under
     agreement — never a node-level act. Nodes advertise capabilities, not
     roles (F:10.2 source material); lattices hold exchange relationships. A
     node never joins an exchange relationship, and an exchange relationship
     never targets a node.
M-2  Topology never alters semantics: all topologies are operational concerns
     (F:10.10 source material); no topology is selected herein and no
     discovery, exchange, visibility or trust semantic depends on topology.
     Topology change must never alter knowledge, discovery, understanding or
     governance semantics.
M-3  Node membership state (join, suspend, disconnect, reconnect, recover —
     F:10.9/F:10.22–10.25 source material) may make exchange participants
     unavailable; unavailability is handled under Determination 7's
     fail-closed degradation — never by relaxing visibility, trust or the
     boundary rules, and never by silently rerouting an exchange relationship
     to another node.
M-4  Mesh re-evaluation participation follows Determination 9: exchanged
     references observed through discovery do not trigger re-evaluation by
     virtue of observation; re-evaluation is entered on import or explicit
     submission through CAND-0137's pipeline.
M-5  A mesh hosting multiple lattices coordinates exchange between its
     resident lattices under the same exchange contract as inter-mesh
     federation — the boundary model (F:11.1) describes where lattices sit,
     never what the exchange means. Intra-mesh exchange between distinct
     lattices is still cross-lattice exchange and obeys every determination
     herein.
```

**The single-lattice assumption, restated at its true scope.** The fenced
assumption of ADR-0126 and ADR-0128 — a single logical Lattice for discovery,
ranking and delivery semantics — is preserved per lattice: within any one
participating lattice, every ratified discipline holds exactly as ratified.
This ADR does not dissolve the assumption; it builds the cross-lattice
exchange contract on top of it. The distributed fabric foundations (F:10) are
NOT yet ratified corpus; they are consumed as source material by reference,
and this ADR records a dependency on the forthcoming Distributed Fabric
Foundations ADR (Determination 9). Until that ADR is ratified, the composition
rules above are the contract; they neither assume nor prejudge its content.

### Determination 9 — Successor Consumption Contracts

```text
CAND-0137 (Mesh Re-Evaluation and Contradiction)
    Exchanged references that enter the local fabric — by import,
    shared-reference resolution or explicit submission — participate in
    local re-evaluation per F:11.10; the outcome taxonomy and
    contradiction-as-relationship semantics are CAND-0137's. Discovery
    exchange never pre-judges re-evaluation: an exchange response carries
    source-side confidence and governance classification as provenance,
    never as local acceptance (Determination 6). Re-evaluation events are
    never novelty or popularity events (ADR-0128 unchanged). CAND-0137
    consumes this ADR's response and provenance disciplines; it may not
    redefine them. This ADR blocks CAND-0137's exchange-adjacent concerns
    under the Wave 8 commissioning.
CAND-0144 (Preservation, Snapshot, Backup and Recovery; operational
    durability)
    Owes: federated delivery and notification mechanics — the routed
    remainder of F9-FC3, routed by the Wave 8 Commissioning Plan (ADR-0128
    defers the delivery portion without naming a venue); retry/resume/back-off
    mechanics for exchange records; unavailability signalling; cross-lattice
    subscription delivery governed by this ADR's exchange contract without
    redefining ADR-0128 doctrine; volume governance over cross-lattice
    exchange load.
CAND-0139 (exchange modes and agreements; visibility policy mechanics)
    Owes: the agreement artefact classes and the provenance exchange
    boundaries (F11-OQ2) that exchange requests reference by agreement;
    visibility policy mechanics for boundary evaluation. Consumed read-only.
CAND-0140 (Federation Trust and Governance Alignment)
    Owes: trust scoring/evolution mechanics and governance-mapping
    representation (F11-OQ1, F11-OQ8), consumed per fabric under
    Determination 6. Consumed read-only.
CAND-0143 (Knowledge Lifecycle and Storage Tiering)
    Owes: persistence and tiering treatment for exchange records per
    Determination 7, including lineage integrity at rest.
Forthcoming Distributed Fabric Foundations ADR
    Owes: ratified corpus status for the F:10 foundational material this ADR
    composes with (Determination 8) — logical unity over physical
    distribution, capability-based participation, topology neutrality.
    Consumed as source material by reference only until ratified.
```

**Registry consumption.** The `Recommend` and `Subscribe` goal definitions
and Ranking Strategy definitions remain Registry Artefacts under the ratified
disciplines (ADR-0126/0128). Discovery Exchange adds no registry artefact
class: the exchange relationship is an exchange-layer artefact (CAND-0139),
and the exchange directive is request-scoped configuration, not a stewarded
definition. Should a future amendment introduce stewarded exchange profiles,
that is an explicit ADR-0126 amendment, not a silent addition.

### Determination 10 — Open-Question Dispositions, Successor Routing Record and Boundary Preservation Record

Every claimed, routed, deferred and newly created concern carries an explicit
class and owner. None is silently resolved.

**The claimed concern.**

```text
F9-FC3   Resolved     CLAIMED AND RESOLVED HEREIN for the exchange portion.
        (Cross-       The F9-FC3 record lists three elements; each is
        Lattice       dispositioned:
        Discovery)
           Multiple Lattices      Resolved at the discovery layer: lattices
                                  are independent Knowledge Fabrics joined by
                                  explicit exchange relationships (D-1);
                                  fabric-identity semantics remain with
                                  CAND-0139 and the forthcoming Distributed
                                  Fabric Foundations ADR — discovery consumes
                                  their definitions by reference, never
                                  defines them
           Federated Discovery    Resolved — Determinations 1–7: Discovery
                                  Exchange identity, request composition,
                                  response semantics, visibility,
                                  provenance and trust
           Cross-Lattice          Resolved by composition: each traversal
           Traversal              step that crosses a boundary is an
                                  exchange event under Determination 2;
                                  ratified traversal discipline (F:9.5) is
                                  extended across the boundary, not
                                  redefined; deep-traversal bounds are
                                  recorded as CAND-0135-NQ3
```

**Venue supersession.** ADR-0126's disposition record provisionally named
the Wave 9 exchange foundations as the venue for cross-lattice discovery.
The Wave 8 Commissioning Plan (2026-11-11) supersedes that provisional
routing, commissioning the F9-FC3 exchange portion into this Wave 8
candidate ahead of Wave 9. This supersession is recorded explicitly, not
silently, and leaves the delivery-portion routing (CAND-0144) untouched.

**The routed remainder.**

```text
F9-FC3   Routed      the delivery/notification portion — cross-lattice
        (delivery)   subscription and federated delivery — routed to CAND-0144
                     by the Wave 8 Commissioning Plan (ADR-0128 defers the
                     delivery portion without naming a venue). ADR-0128's
                     single-lattice delivery semantics are consumed unchanged
                     within each lattice; CAND-0144 authors the federated
                     delivery mechanics behind this ADR's exchange contract.
                     No successor may assume the delivery portion resolved
                     herein.
```

**Inherited concerns carried forward with their recorded status.**

```text
F9-OQ1   Resolved     ADR-0126 Determination 2 (goal registry) — unchanged
        (inherited)
F9-OQ2   Resolved     ADR-0128 (ranking composition) — unchanged
        (inherited)
F9-OQ3   Resolved     ADR-0127 Determination 5 (activation weighting) —
        (inherited)   unchanged
F9-OQ4   Resolved     ADR-0126 Determination 3 (provenance classes) —
        (inherited)   unchanged; the exchange subclass discipline operates
                      WITHIN the ratified classes (Determination 5)
F9-OQ5   Resolved     ADR-0127 Determination 6 (snapshot visibility) —
        (inherited)   unchanged; the reserved Mesh class is not activated
                      herein
F9-FC1   Deferred     goal framework convergence — unchanged (ADR-0126); no
                      successor may assume it
F9-FC2   Completed    ADR-0128 (recommendation engines) — unchanged
F9-FC4   Claimed      distributed discovery execution — claimed by CAND-0134
                      under the Wave 8 commissioning; resolution rests there.
                      The register's CAND-0134 title (Distributed Fabric
                      Foundations) diverges from the Wave 8 label (Distributed
                      Discovery Model) and requires the same register
                      reconciliation treatment as the CAND-0135 re-titling
F9-FC5   Deferred     discovery analytics — unowned until a consuming ADR
                      claims it; exchange records are telemetry-adjacent but
                      no analytics semantics are ratified herein
F9-FC6   Deferred     discovery provider architecture — field-level mechanics
                      remain implementation-form concerns
F9-FC7   Deferred     discovery and personas/scenas interaction — unchanged
F9-FC8   Deferred     persistent cognitive workspaces — unchanged
F10-OQ*  Orphaned     the F10-OQ assignments (notably F10-OQ2, mesh discovery
                      mechanism) attached to the Group DF CAND-0135 entry are
                      orphaned by the re-titling; reassignment requires
                      register reconciliation at the next ECOS-F-01 update —
                      no successor may assume the old assignments attach to
                      this ADR
F11-OQ1  Open         governance mapping representation — owned by CAND-0140;
                      consumed read-only
F11-OQ2  Open         provenance exchange boundaries — owned by
                      CAND-0139/0140; consumed read-only; this ADR fixes the
                      floor and minimisation discipline (Determination 5)
                      without deciding their rules
F11-OQ3  Open         shared-reference lifecycle — owned by CAND-0139
F11-OQ4  Open         subscription scale — owned by CAND-0139
F11-OQ5  Open         exchange event taxonomy — owned by CAND-0139
F11-OQ7  Open         imported-engram freshness signalling — owned by
                      CAND-0139
F11-OQ8  Open         trust scoring/evolution — owned by CAND-0140
```

**Newly created concerns, recorded with explicit ownership.**

```text
CAND-0135-NQ1   Exchange provenance materialisation — whether a sixth
                first-class provenance class is required in ADR-0126 or the
                Determination 5 subclass discipline suffices permanently.
                Routed to an explicit ADR-0126 amendment decision. Owner: ECOS-F
                Architecture Authority. No successor may assume a sixth class
                exists.
CAND-0135-NQ2   Reserved Mesh snapshot Visibility Class activation — requires
                an explicit ADR-0127 amendment; the policy mechanics side may
                be authored with CAND-0139. Owner: ECOS-F Architecture
                Authority. No successor may assume the class is active.
CAND-0135-NQ3   Deep cross-lattice traversal bounds — depth, cost and
                termination discipline for iterative cross-boundary traversal.
                Deferred without an owner until explicitly claimed (F9-FC5
                precedent).
CAND-0135-NQ4   Cross-lattice discovery analytics — exchange record telemetry.
                Deferred without an owner until explicitly claimed (aligned
                with F9-FC5's standing rule).
CAND-0135-RC1   Register reconciliation — the CAND-0135 re-titling, the
                orphaned F10-OQ assignments, and the CAND-0134 title
                divergence. Owner: ECOS-F Architecture Authority at the next
                ECOS-F-01 register reconciliation.
```

**Boundary preservation record.** Ratified doctrine is consumed unchanged
throughout, never redefined: ADR-0115 (stewardship seam map), ADR-0116
(self-contained assertions), ADR-0117 (confidence as provenance), ADR-0118
(service-mediated linkage), ADR-0119 (Registry Owns Meaning), ADR-0120
(storage represents), ADR-0121 (perspectives as filters), ADR-0122 (engram
references without acceptance authority), ADR-0123 (no remote runtime
dependencies), ADR-0124 (authority never federated away), ADR-0125 (collection
scope as filter), ADR-0126 (pipeline, narrowing, denial, provenance classes,
input surfaces, goal registry), ADR-0127 (context and snapshot semantics, Mesh
class not activated) and ADR-0128 (no tenth surface, subscription and delivery
doctrine with delivery-time visibility evaluation) — each determination above
states its consumption boundary explicitly.

## Non-Goals

This ADR does not redefine:

```text
Discovery Requests, Results, Goals or the canonical pipeline (ADR-0126)
Discovery Context, context weighting, snapshots, windows or lineage (ADR-0127)
Ranking strategies, composition modes, subscriptions or the nine input
    surfaces (ADR-0128)
Collections, membership or collection governance (ADR-0125)
Governance authority, instruments or visibility policy (ADR-0124; policy
    mechanics remain CAND-0139's)
Understanding, interpretation or Engrams (ADR-0121/0122/0123)
Knowledge, meaning or vocabulary (ADR-0115/0116/0119)
Knowledge exchange modes, import semantics or agreement artefacts (F:11 /
    CAND-0139)
Trust scoring, evolution or governance-mapping mechanics (CAND-0140)
Contradiction semantics or re-evaluation behaviour (CAND-0137)
```

This ADR does not define:

```text
Protocols, transports, federation frameworks, consensus mechanisms or wire
    formats (implementation)
Mesh or network topology, topology selection or topology change mechanics
    (operational; F:10 source material; forthcoming Distributed Fabric
    Foundations ADR)
Node membership, leases, lifecycles or capability advertisement mechanics
    (the renumbered Group DF candidate; F:10 source material)
Federated delivery and notification mechanics (CAND-0144)
Persistence, tiering or recovery mechanics for exchange records (CAND-0143)
Exchange agreements, their artefact classes or their breach and termination
    semantics (CAND-0139)
Trust levels' computation or governance-mapping representation (CAND-0140)
Search engines, indexes, caches or databases (implementation)
The reserved Mesh snapshot Visibility Class (NOT activated; CAND-0135-NQ2)
A sixth discovery provenance class (NOT ratified; CAND-0135-NQ1)
```

## Consequences

### Benefits

```text
B-1  F9-FC3's exchange portion closes: cross-lattice discovery has a ratified
     identity, request model, response model, visibility rule, provenance
     discipline and trust boundary — without redefining ratified doctrine (D-1,
     D-2).
B-2  The canonical pipeline is provably untouched: exchange composes at the
     Discovery Execution boundary, and the double-boundary evaluation
     strengthens fail-closed denial across the lattice seam (D-2).
B-3  Cross-fabric visibility is safe by construction: the intersection rule
     means neither fabric can gain visibility it does not otherwise hold, and
     denial fails closed at the denying boundary (D-4).
B-4  Provenance remains explainable across the boundary: exchanged candidates
     carry their source, agreement and boundary evaluations within the ratified
     classes, and the sixth-class question is routed, not silently decided
     (D-5).
B-5  Trust stays local: per-fabric evaluation and the F:11.10 invariant mean
     exchange can never launder trust, acceptance or authority across the
     boundary (D-6).
B-6  Degradation is honest: unavailability is recorded, never silent; partial
     responses are impossible; recovery obligations are explicit for
     CAND-0143/0144 (D-7).
B-7  The distribution/federation boundary is clean: meshes can distribute and
     federate independently, composing without semantic interference (D-8).
B-8  Successors (CAND-0137/0139/0140/0143/0144 and the forthcoming Distributed
     Fabric Foundations ADR) receive explicit contracts and explicit ownership
     of everything this ADR does not decide (D-9; Determinations 9 and 10).
```

### Trade-offs

```text
T-1  Double-boundary evaluation means a remote candidate is filtered twice —
     conservative by design; some candidates a single-fabric evaluation would
     admit are correctly absent. Intersection admission is the price of never
     federating visibility authority.
T-2  Provenance completeness grows record size: boundary evaluations, source
     identities and agreement references attach to every exchanged candidate.
     Explainability is purchased with record volume, as with Ranking Selection
     composition before it.
T-3  Provenance minimisation is asymmetrical by design: the requesting fabric
     may receive less provenance than the source holds, and must reason from
     the travelling subset. The floor bounds the reduction, does not eliminate
     it (F:11.27).
T-4  Local primacy in degradation means federated results may be absent
     precisely when the network is least reliable; consumers must treat exchange
     as enrichment, not availability. Discovery never acquires a runtime
     dependency on a remote fabric (F:11.7).
T-5  Unavailability is recorded distinctly from denial, which doubles the
     denial-adjacent record surface and obliges consumers to handle three
     outcomes (absent, denied, unavailable) rather than two.
T-6  The reserved Mesh snapshot class stays inactive: mesh-scoped snapshot
     sharing waits on an explicit ADR-0127 amendment (CAND-0135-NQ2), trading
     convenience for boundary stability.
```

### Costs

```text
C-1  Three new responsibility-grade constructs enter the discovery layer's
     representation surface: the Exchange Directive, the Exchange Response and
     the exchange record family (requests, responses, boundary evaluations,
     unavailability and denial records).
C-2  Exchange request/response lineage imposes persistent record-keeping
     obligations on the discovery layer ahead of CAND-0143/0144, including
     lineage integrity at rest.
C-3  Three independent participation gates (relationship, alignment, requester
     admissibility) must be evaluated per request per participant — evaluation
     cost and policy surface grow with the Participation Set.
C-4  Register reconciliation work is created: the CAND-0135 re-titling,
     orphaned F10-OQ assignments and the CAND-0134 title divergence all require
     an ECOS-F-01 reconciliation act (CAND-0135-RC1).
```

## Risks

```text
R-1  Boundary pressure: demand for mesh-scoped snapshot sharing will push
     toward activating the reserved Mesh class; the amendment path (ADR-0127)
     is explicit and must be used — silent class activation is the failure
     mode to watch (CAND-0135-NQ2).
R-2  Provenance drift: the subclass discipline could erode into informal
     fields outside the five ratified classes; the routed sixth-class question
     (CAND-0135-NQ1) is the pressure valve — silent class growth is the
     failure mode to watch.
R-3  Trust laundering: consumers may over-weight source-side confidence or
     acceptance metadata as local trust; per-fabric evaluation, provenance
     labelling and the F:11.10 invariant are the defences, and consumer
     education is an operational obligation.
R-4  Agreement sprawl: exchange relationships multiply with participants;
     gates, revocation and volume governance exist, but relationship lifecycle
     mechanics belong to CAND-0139 and load governance to CAND-0144 — unowned
     growth between ratifications is a live risk.
R-5  Silent pipeline coupling: implementation pressure may tempt exchange to
     shortcut the double-boundary evaluation or cache visibility past the
     consumption event; XB-1…XB-6 and the ADR-0128 V-discipline are the
     invariants, and review should test them explicitly.
R-6  Register confusion: until CAND-0135-RC1 is executed, ECOS-F-01 through
     ECOS-F-04 describe a differently-titled CAND-0135; downstream consumers
     must read this candidate and the Wave 8 Commissioning Plan as
     authoritative for scope.
```

## Alternatives Rejected

### AR-1 — Federated Discovery As A New Discovery Type (OC-1)

Amends ADR-0126's ratified goal registry and splits discovery into local and
federated variants, forcing every downstream consumer to specialise. Ratified
doctrine is one capability, one pipeline, one goal registry; cross-lattice
participation is a property of execution, not a new kind of discovery. A new
discovery type would also leave F9-FC3's delivery portion without a coherent
owner.

### AR-2 — Discovery Exchange As Knowledge Exchange (OC-2)

Duplicates F:11 and misapplies its modes. Discovery over imported copies is
local discovery over local knowledge — it changes the lifecycle, validation and
availability semantics of every federated query and silently converts queries
into replication events. Discovery exchange moves candidate knowledge
references; knowledge exchange moves knowledge artefacts. The two are
complementary (F:11.20); they are not the same construct.

### AR-3 — Federated Visibility Extension (OC-3)

Creates a merged cross-fabric visibility decision — precisely the acquisition
of governance authority ADR-0124 forbids. Visibility is enforced per fabric by
the fabric that owns it; composition intersects the two decisions at admission,
never computing a third authority. Policy mechanics remain CAND-0139's.

### AR-4 — Exchange As A Pipeline Stage (OC-4)

Reorders or extends the canonical pipeline, which ADR-0126 fixes as canonical,
non-reorderable and monotonic. A pre-filter stage would also let remote
evaluation precede local governance — inverting XB-1 and leaking source-side
decisions into the local filter chain. Exchange participates at the Discovery
Execution boundary and nowhere else.

### AR-5 — Trust Federation And Credential Passing (OC-5)

Lets one fabric's trust verdict or acceptance state function as another's
authority. Violates F:11.15/F:11.29 (trust and governance jointly determine the
effective exchange relationship, per relationship), F:11.17 (imported knowledge
remains subject to local governance, trust evaluation and re-evaluation) and
F:11.10 (exchange never bypasses validation). Source-side confidence travels as
provenance to be weighed, never as credentials to be obeyed.

## Follow-On Considerations

```text
F-1  Quality review is the immediate follow-on; readiness determination and
     disposition are excluded from this commission and rest with the recorded
     authority.
F-2  CAND-0137 (Mesh Re-Evaluation and Contradiction) consumes Determination 9's
     re-evaluation entry contract; under the Wave 8 commissioning this ADR blocks
     CAND-0137's exchange-adjacent concerns.
F-3  CAND-0144 (Preservation, Snapshot, Backup and Recovery) carries the routed
     remainder of F9-FC3 — federated delivery and notification mechanics — plus
     the Determination 7 retry and unavailability obligations and the
     cross-lattice volume governance extension of the ADR-0128 Observation O-3
     flag; its commissioning direction should acknowledge all three explicitly.
F-4  CAND-0139 (exchange modes and agreements) and CAND-0140 (federation trust
     and governance alignment) own the agreement artefacts, provenance boundaries
     (F11-OQ2), trust mechanics (F11-OQ1/OQ8) and visibility policy mechanics
     consumed read-only by Determinations 2, 4, 5 and 6; neither may redefine
     this ADR's boundary rules.
F-5  CAND-0143 (Knowledge Lifecycle and Storage Tiering) receives the
     Determination 7 record family as its persistence contract surface, including
     lineage integrity at rest.
F-6  The forthcoming Distributed Fabric Foundations ADR ratifies the F:10
     foundational material this ADR composes with (Determination 8); until
     ratification, F:10 is source material by reference only and no semantic
     commitment herein prejudges its content.
F-7  CAND-0135-RC1 (register reconciliation) must be executed at the next
     ECOS-F-01 update: the CAND-0135 re-titling, the orphaned F10-OQ assignments
     and the CAND-0134 title divergence all require an authority reconciliation
     act; until then, the Wave 8 Commissioning Plan is authoritative for this
     candidate's scope.
F-8  CAND-0135-NQ1 (sixth provenance class) and CAND-0135-NQ2 (Mesh snapshot
     class activation) are the two explicit amendment paths opened by this
     candidate; both route to the ECOS-F Architecture Authority, and no successor
     may assume either resolution.
F-9  This candidate targets corpus number ADR-0130 under the ratification-order
     numbering policy; the final identifier is assigned at ratification, and any
     numbering note recorded at disposition follows the ADR-0126/0127/0128
     precedent.
```
