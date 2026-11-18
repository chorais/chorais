# CAND-0131 Readiness Determination — Discovery Context Model

**Candidate under determination:** CAND-0131 — Discovery Context Model
(`.fugue/work/adr-candidates/CAND-0131-discovery-context-model.md`)

**Quality review consumed:** `.fugue/work/adr-candidates/CAND-0131-discovery-context-model-quality-review.md`
(49/50 PASS; DR-01 PASS; no Critical, Major or Minor findings; no outstanding remediation; four non-blocking Observations O-1…O-4; Recommendation READY)

**Ratified baseline consumed:** ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124, ADR-0125, ADR-0126

**Supporting inputs consumed:** ECOS-F-01 (candidate register, CAND-0131 entry), ECOS-F-02 (clustering), ECOS-F-03 (dependency graph), ECOS-F-04 (authoring backlog, Wave 7), ECOS-F-05 (understanding review)

**DECOR status:** No DECOR Assessment Present. Path A (quality-only) applies.

**Determination date:** 2026-11-11
**Determination discipline:** readiness assessment only — no re-authoring, no new context semantics, no deferred-question resolution, no technology selection, no quality re-review.

---

## Output 1 — Determination Summary

### Determination Category

```text
Category C — READY FOR RATIFICATION
```

### Overall Assessment

CAND-0131 is architecturally sound, boundary-clean against the full ratified baseline, quality-passed and dependency-ready. All determination questions D-01…D-12 are SATISFIED. The candidate may proceed to external disposition without conditions.

### Supporting Rationale

The candidate discharges the ADR-0126 context-structure deferral in full — ratifying Discovery Context as a Composite Construct (six artefact classes forming one concern, Accumulated Discovery State) under the eight ratified context representation responsibilities — and resolves the discovery layer's last two open questions (F9-OQ3 activation weighting, F9-OQ5 snapshot visibility) without redefining discovery, governance, collection, understanding or knowledge semantics. The Addendum A candidate model is promoted to ratified doctrine with an explicit weighted-decay reconciliation that merges two source taxonomies into one four-mode taxonomy without discarding or silently renaming any mode. All ten commission outcomes are discharged one-to-one by Determinations 1–10; every received route and every inherited question carries an explicit class and owner; the eleven-entry boundary preservation record verifies every consumed invariant.

---

## Determination Findings

### D-01 Context Identity Sufficiency — SATISFIED

Determination 1 establishes Discovery Context identity, purpose, ownership, scope and architectural responsibilities at responsibility grade. The ratified formulation is **Discovery Context = Accumulated Discovery State** — the accumulated, path-sensitive discovery state within which discovery operations execute (F:9 §10–14). Context is ratified as a **Composite Construct**: a family of six first-class context artefact classes (Session, Activation State, Activation Chain, Discovery Tree, Snapshot, Activation Window) that together form one architectural concern — exactly the six structures ADR-0126 Determination 8 deferred. The negation set is exhaustive: not Capability (capability is Discovery itself, ADR-0126), not Governance (context consumes constraints, holds no authority, ADR-0124), not Understanding (context prepares Understanding inputs, never performs execution, ADR-0123), not Interpretation (perspective preferences are filters and provenance, ADR-0121), not Storage (materialised context is non-authoritative representation, ADR-0120), not A Result Type (results remain discovery outputs, ADR-0126). Stewardship (Discovery layer, Pathfinder), the non-ownership consumption table, lifecycle position (wholly inside pipeline stage 3, feeding stage 5) and the mnemonic doctrine ("Discovery finds, Context remembers, Understanding interprets") are all explicit. Architecturally complete and suitable for downstream consumption.

### D-02 ADR Alignment — SATISFIED

The boundary preservation record (Determination 10) makes eleven invariants explicit, covering every ADR the commission names: ADR-0116 (Assertions activated as references; aggregation operates on references, never content; canonicality preserved), ADR-0117 (Fact Status never altered by weighting or pruning; confidence classes consumed as signals), ADR-0118 (Relationships activated as references; linkage remains service-mediated), ADR-0119 (predicate meaning Registry-owned; context never interprets meaning), ADR-0120 (materialised context non-authoritative; no storage technology selected), ADR-0121 (perspective preferences are filters and provenance, never interpretation), ADR-0122 (Engrams activated as references; context never produces Engrams; evolution and reconstruction semantics untouched; Full/Partial/Unavailable pattern consumed, not redefined), ADR-0123 (context prepares the Understanding Input; the handoff transfers inputs, not ownership), ADR-0124 (Governance = Authority Fabric unchanged; physical pruning governance-gated), ADR-0125 (Collection = Scope And Purpose unchanged; Activated Collections bounded by governance-profile configuration), ADR-0126 (Discovery = Candidate Knowledge Construction unchanged; pipeline non-reorderable; five provenance classes consumed, never extended; nine ranking surfaces consumed read-only). ADR-0115's stewardship foundations are consumed through the stewardship table and provenance block. No redefinition exists anywhere in the candidate.

### D-03 Context Participation Readiness — SATISFIED

**F9-OQ3 is resolved at the participation layer.** Determination 2 ratifies five participation faces without redefining any ratified surface: In Requests (session and state continuation declared per request; the request remains the intent artefact; context shapes execution, never intent; a request without context declaration starts a new session root), In Execution (state, chain and window define the contextual space; participation occurs wholly inside pipeline stage 3), In Results (context-derived match bases recorded through the ratified Match Basis provenance class; the five provenance classes are consumed unchanged — context lineage is a property of context structures, never a sixth result-provenance class), In Visibility (context participates only within the visible space; never widens visibility, never rescues a governance-denied artefact, never transits a visibility boundary), In Collection Participation (consumes ADR-0126 Determination 5's participation forms; collections accelerate and scope context, never own it). Context remains a participant throughout — it acquires no ownership of requests, results, governance or collections.

### D-04 Context Sources Readiness — SATISFIED

Determination 3 ratifies the context-source set exhaustively. Permitted: Activated Assertions, Activated Relationships, Activated Engrams (Engram Priority remains a ranking surface, never a context authority), Activated Collections (within governance-profile configuration), Prior Discovery Results (the primary material of accumulation, consumed as references), Governance Constraints (as boundaries, never accumulated content), Request Inputs (perspective preferences, ranking strategy references, materialisation policy, requester metadata). External context participates only as declared request input recorded in lineage — never auto-activated, never bypassing the pipeline. The exclusion set is justified and boundary-preserving: Acceptance State Changes (acceptance is Governance's), Interpretation Outputs, Understanding Events and Understanding Outputs (understanding products are discovery targets, never context sources), Ranking Strategies (ranking consumes context-derived signals, never contributes), Personas/Scenas (F9-FC7), Cross-Lattice Material (F9-FC3), Mesh Re-Evaluation Outputs (CAND-0137's). The closing rationale is architecturally exact: the permitted set is exactly the artefact set discovery may reference plus declared inputs, so nothing can enter context that would grant it authority, interpretation, understanding or acceptance semantics it does not own.

### D-05 Context Composition Readiness — SATISFIED

Determination 4 completely establishes composition. The five source composition rules are ratified (Additive, Relevance-Raising, Path-Sensitive, Branchable, Materialisable) with the Addendum A merge discipline (merge creates a new state; merged context equals Union Of Activated Context; duplicates collapse to a single reference; provenance preserves Source Branches, Merge Timestamp and Merge Origin; merges never alter historical chains). Conflict handling introduces no new semantics: artefact conflicts resolve by duplicate collapse, constraint conflicts by monotonic narrowing (the strictest applicable governance constraint wins; composition may only narrow), relevance conflicts by the ranking stage outside composition. The five-step composition ordering (Inherit → Accumulate → Merge → Bound → Construct) occurs entirely within pipeline stage 3, downstream of the filters, upstream of ranking and the Understanding Input handoff — no compositional act may reorder the ADR-0126 pipeline or widen what the filters narrowed.

### D-06 Context Chains, Weighting and Decay Readiness — SATISFIED

**Addendum A is dispositioned: Ratified With Reconciliation.** Determination 5 ratifies nine semantic areas of the candidate model — state immutability, inheritance rules, branching semantics (branch independence), merge semantics, snapshot semantics (immutable, branch-originating, materialisable), materialisation targets (User Namespace, Discovery Store, Collection, Persistent Lattice Storage), logical pruning (reversible, history-preserving), physical pruning (exceptional, governance-gated, operational, mechanics to CAND-0143/CAND-0144) and the history-preservation posture (Preserve History, Prune Activation, Retain Lineage, Avoid Deletion).

**The weighted-decay reconciliation is coherent and loss-free.** The two source taxonomies (§15: No Decay / Weighted Decay / Windowed Context / Explicit Pruning; Addendum A: No Decay / Maximum Chain Length / Windowed Context / Explicit Pruning) merge into one canonical four-mode taxonomy. The absorption is explicit and semantically sound: Maximum Chain Length is a Windowed Context specialisation (both are hard bounds on the contributing set — Last-N States and Maximum Chain Length are the same mechanism class), while Weighted Decay is retained as a distinct influence-attenuation mode alongside the hard bounds. No source mode is discarded; none silently renamed.

**F9-OQ3 is resolved.** Weighting is a **Context Property of the chain or session, exercised as Discovery Behaviour** — never Governance Policy (governance bounds the space, never the influence), never Ranking (context weighting shapes which activated context participates in candidate construction; ranking weights ordering within the candidate set — two distinct concerns at different pipeline positions), never Acceptance. It applies to Activation States and the four activated artefact classes enumerated by the open question; parameters are session/request-scoped configuration recorded in context lineage; field-level attenuation functions are deferred per F9-FC6 with the taxonomy and ownership ratified. Chain identity, branching, merge, snapshot, pruning and history-preservation semantics are complete.

### D-07 Context Lineage and Snapshot Visibility Readiness — SATISFIED

**F9-OQ5 is resolved.** Determination 6 ratifies six lineage obligations (chain, merge, window, snapshot, weighting lineage, and replay with the Addendum A reconstruction list — Snapshot Recovery, Discovery Replay, Chain Reconstruction or Materialised Discovery Results after physical pruning), an audit-grade discipline (every compositional act is a recorded, attributable event), and a reconstructability ladder — **Full / Partial / Unavailable** — correctly consuming the ratified ADR-0122 pattern without redefining it.

The four snapshot Visibility Classes are ratified as a responsibility on every snapshot: Private, Shared (consumption under the resumer's own visibility context), Collection (subject to the collection's governance-profile configuration and the Visibility instrument) and Mesh (class reserved; mechanics deferred to F9-FC3 — no mesh snapshot semantics ratified). The governing principle — **a snapshot shares the journey, not the knowledge** — is an enforceable rule: resumption always evaluates under the resumer's own visibility context, fail-closed, against the ADR-0124 Visibility instrument exactly as any discovery operation; context never leaks knowledge across a visibility boundary and snapshot visibility never widens the instrument's reach. The authority split is clean: the classes are enforcement-side ratification; sharing authorisation, approval and audit-tier policy mechanics remain with CAND-0139 and governance. ADR-0124 visibility authority is fully preserved.

### D-08 Context Structure Readiness — SATISFIED

Determination 7 provides six responsibility-grade structures — Discovery Session, Activation State, Activation Chain, Discovery Tree, Snapshot, Activation Window — each carrying the eight ADR-0126 context representation responsibilities (identity, scope, constraints, collection context, visibility context, governance context, lineage, metadata) plus its distinguishing responsibilities drawn from the F:9 §10–16 candidate structures (the Snapshot gains the Visibility Class per Determination 6; the Activation State gains Weighting Configuration per Determination 5). **The ADR-0126 context-structure deferral is fully discharged.** All activated-artefact references remain references, never copies; no storage technology is selected; materialised context persists within the fabric storage hierarchy under ADR-0120 neutrality with persistence mechanics belonging to CAND-0143.

### D-09 Lifecycle and Evolution Readiness — SATISFIED

Determination 8 establishes the six lifecycle stages with one decisive architectural position: **Revision is none — context structures are not revised.** States are immutable (Addendum A); evolution is the creation of new states, window movement, or new snapshots — the explicit difference between context evolution and artefact revision. Supersession occurs through window movement and new states, with superseded context remaining addressable, branchable, snapshotable and replayable in the chain. Archival proceeds through snapshots and materialisations (F:9.9). Retirement is governance-gated, exceptional physical pruning (F:9.13, ADR-0126 Determination 9). Historical integrity is complete: window movement never alters history, merges never alter historical chains, logical pruning is reversible without reconstruction, snapshots are immutable and window-independent. Replay expectations are bounded by the reconstructability classes; Discovery Replay is discovery behaviour — never Understanding execution (ADR-0123) and never Engram reconstruction (ADR-0122's semantics untouched). Context evolution never creates Engrams, never executes Understanding, never advances acceptance and never reorders the pipeline.

### D-10 Open Question Disposition — SATISFIED

Determination 10 accounts for every question with an explicit class and owner:

```text
F9-OQ3   Resolved     Determinations 2 and 5 — participation
                      mechanics and the weighting model; both
                      commission-label readings reconciled
F9-OQ5   Resolved     Determination 6 — four snapshot Visibility
                      Classes; both commission-label readings
                      reconciled; Mesh reserved per F9-FC3
ADR-0126 Discharged   Determinations 1 and 7 — the six context
Context                structures under the eight ratified
Deferral               responsibilities
Addendum A  Ratified  Determination 5 — nine semantic areas; two
(Candidate    With    decay taxonomies reconciled into one
Model)        Recon-  four-mode taxonomy
              ciliation
F9-OQ1   Resolved     ADR-0126 Determination 2 — unchanged
F9-OQ2   Routed       CAND-0132 — unchanged
F9-OQ4   Resolved     ADR-0126 Determination 3 — unchanged
F9-FC1   Deferred     goal-framework convergence — unchanged
F9-FC2   Partially    boundary ADR-0126; engines CAND-0132
         resolved
F9-FC3   Deferred     cross-lattice → Wave 9 exchange foundations;
                      Mesh snapshot mechanics follow it
F9-FC4   Deferred     distributed execution → Wave 8
F9-FC5   Deferred     discovery analytics — intentionally unowned
         unowned      until explicitly claimed; correctly
                      preserved, not silently claimed
F9-FC6   Deferred     provider architecture; field-level weighting
                      mechanics follow it
F9-FC7   Deferred     personas/scenas interaction
F9-FC8   Deferred     persistent cognitive workspaces
F8-OQ2   Resolved     ADR-0126 Determination 5 — unchanged
F8-FC2   Partially    ADR-0126 Determination 7 — unchanged
         resolved
Commission  Recorded  absent named source discovery-context-model.md;
register             material contained in discovery-model.md §10–16
reconcili-           and Addendum A per ECOS-F-01; register-level
ation                matter, no architectural impact
```

No Silent Resolution, No Unowned Question (F9-FC5's unowned status is the recorded register posture, not an orphan) and No Boundary Leakage remain true — the eleven-entry boundary preservation record makes every consumed invariant explicit.

### D-11 Dependency Readiness — SATISFIED

Determination 9 provides complete successor contracts. Assessment per consumer:

```text
CAND-0132   SATISFIED — ranking strategy mechanics (F9-OQ2) remain
            ADR-0126-bounded; context-derived signals (activation
            relevance, window state) are consumable as read-only
            metadata per the nine ratified input surfaces, with no
            new ranking surface and the context-weighting/ranking-
            weighting boundary (Determination 5) recorded. Subscription
            interest may bind to session or snapshot continuations
            through ratified discovery semantics; delivery and
            notification mechanics are the successor's. No context
            semantics need reopening.

CAND-0137   SATISFIED — mesh re-evaluation may originate context-
            carrying Discovery Requests through the ratified pipeline;
            context never accumulates contradiction findings or
            re-evaluation verdicts (Determination 3 exclusion); the
            Mesh snapshot Visibility Class is reserved with mechanics
            deferred to F9-FC3.

CAND-0139   SATISFIED — clean class/mechanics division: the four
            snapshot Visibility Classes are enforcement-side
            ratification; CAND-0139 authors the policy mechanics
            (sharing authorisation, approval, audit tiers) they
            consume, without redefining either side.

CAND-0143   SATISFIED — materialised context persists under ADR-0120
            neutrality; the lineage obligations and reconstructability
            classes are the persistence contract surface, including
            restoration after physical pruning.

CAND-0144   SATISFIED — operational delivery and retention behind the
            governance-gated physical pruning discipline; the
            preserve-history / prune-activation / retain-lineage /
            avoid-deletion posture is the standing operational
            expectation.
```

**O-3 — CAND-0132 title divergence: recorded and non-impacting.** ECOS-F-01 titles CAND-0132 as the Discovery Ranking Strategy Model; the ADR-0126 guidance directs both a ranking and a subscription consumption contract against it. CAND-0131 carries both contracts (Determination 9; Follow-On F-1) and the two contract surfaces are architecturally independent — ranking strategy authorship and subscription consumption touch disjoint context semantics. The divergence raises no dependency blocker and is a **register-labelling matter requiring authority reconciliation** at or before the CAND-0132 authoring commission issues, consistent with the position recorded in ADR-0126's evidence basis. Readiness is unaffected.

### D-12 Architectural Completeness — SATISFIED

A future architect can answer all nine questions from this ADR and the ratified baseline alone:

```text
What Is Discovery Context?            Determination 1 — Accumulated
                                      Discovery State; composite family;
                                      negation set
How Does Context Participate          Determination 2 — five faces;
In Discovery?                         wholly inside stage 3
What Contributes Context?             Determination 3 — exhaustive
                                      permitted and prohibited sets
How Do Context Chains Behave?         Determinations 4 and 5 — rules,
                                      merge, branching, windows
How Does Weighting Work?              Determination 5 — context property,
                                      discovery behaviour; four-mode
                                      taxonomy; boundaries
How Do Snapshots Behave?              Determinations 5 and 7 — immutable,
                                      branch-originating, materialisable
How Does Snapshot Visibility Work?    Determination 6 — four classes;
                                      shares the journey, not the
                                      knowledge; fail-closed resumption
How Is Context Reconstructed?         Determination 6 — lineage
                                      obligations; reconstruction list;
                                      Full/Partial/Unavailable
How Does Context Differ From          Determination 1 — Discovery finds,
Discovery And Understanding?          Context remembers, Understanding
                                      interprets
```

DR-01 PASS remains valid under readiness review: the quality review's reconstruction argument (identity from F:9 §10–14 and the negation set; the family from the ADR-0126 deferral; composition and merge from F:9 §14 and Addendum A; the taxonomy from the two source taxonomies and the explicit reconciliation; weighting ownership from F9-OQ3's enumerated classes plus the ADR-0124/0126 boundaries; snapshot visibility from F9-OQ5 plus the ADR-0124 instrument) requires no oral knowledge and no missing analysis. The quality review independently verified the candidate's key source citations and found no drift.

---

## Output 2 — Findings Review

```text
Critical   none
Major      none
Minor      none
```

**Observations (4) — all non-blocking:**

```text
O-1   Commission label divergence (F9-OQ3 "Context Participation",
      F9-OQ5 "Context Lineage") — reconciled in the candidate: both
      readings are resolved (participation mechanics D2, lineage
      obligations D6, and the source-defined questions as defined in
      D5 and D6). Recorded in the Status section and the D10 table.
      Not readiness-impacting.

O-2   Absent named source (discovery-context-model.md) — recorded in
      the provenance block and as a D10 register-reconciliation entry.
      Register-level matter for the readiness determination and any
      authority act; no architectural impact; not readiness-impacting.

O-3   CAND-0132 title divergence (inherited from ADR-0126) — carried
      in Determination 9 and Follow-On F-1; authority reconciliation
      required before CAND-0132 commissioning; not readiness-impacting
      (see D-11).

O-4   F9-FC5 (discovery analytics) remains Deferred unowned — the
      correct register posture, preserved rather than silently claimed
      (D10; Follow-On F-5). Not readiness-impacting.
```

No finding remains readiness-impacting.

---

## Output 3 — Dependency Assessment

CAND-0131 may now serve as the authoritative Discovery Context Model record. The context identity, the six-class composite family, the participation faces, the exhaustive source set, the composition and merge discipline, the four-mode decay taxonomy with the weighting ownership resolution, the snapshot Visibility Classes, the lineage and reconstructability obligations and the immutable-state lifecycle are all ratified at responsibility grade with explicit successor contracts — and every successor dependency (CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144) can author against the candidate without reopening Context semantics. The registered matters (O-2 register reconciliation, O-3 title divergence, O-4 unowned analytics) are labelling- or future-claim-level and non-blocking.

---

## Output 4 — Disposition Recommendation

```text
Recommend Ratification
```

Justification: architecture sound (eleven invariants preserved, boundaries clean, pipeline non-reorderable, immutable-state discipline coherent); quality passed (49/50 PASS, DR-01 PASS, no Critical, Major or Minor findings, no outstanding remediation); readiness passed (D-01…D-12 all SATISFIED); dependencies satisfied; no blocking findings exist. The candidate is suitable for immediate external disposition.

---

## Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0127 — Discovery Context Model**, subject to external authority and the established corpus-numbering policy.

```text
ADR-0126   already assigned  (docs/adr/ADR-0126-discovery-model.md — verified)
ADR-0127   next free identifier  (docs/adr/ contains no ADR-0127 — verified)
```

The candidate already records its reserved corpus number ADR-0127 in its Status section; no numbering conflict exists.

**Promotion-time editorial applications required** (editorial only — no semantic change):

```text
1.  Create docs/adr/ADR-0127-discovery-context-model.md from the
    candidate under the established promotion pattern:
    Ratified Corpus Header (title block: Status, Date, Category
    "Knowledge Fabric Architecture — Discovery and Retrieval Model",
    Depends On ADR-0115…ADR-0126, Blocks — authorises CAND-0132,
    CAND-0137, CAND-0139, CAND-0143, CAND-0144 and future
    discovery-layer ADRs, Source Candidate, Ratification, Numbering)
2.  Evidence Basis Section — by-reference list of consumed
    commissions, sources and ratified ADRs (including the quality
    review, this readiness determination, ADR-0115…ADR-0126 with
    per-ADR annotations, ECOS-F-01…05, and discovery-model.md F:9
    with §10–16, Addendum A, F:9.4, F:9.8–9.14 and the F9-OQ3/OQ5
    routing annotations), closing with the established
    evidence-basis sentence
3.  Numbering Note — record the candidate-number → corpus-number
    offset per the accepted offset policy, extending the chain
    (…CAND-0126 as ADR-0124, CAND-0128 as ADR-0125, CAND-0130 as
    ADR-0126, CAND-0131 as ADR-0127), consistent with the ADR-0124,
    ADR-0125 and ADR-0126 promotion notes
4.  Ratified Status Section — Ratified status plus the established
    boundary paragraphs (successors must not redefine Context =
    Accumulated Discovery State, the composite family, the pipeline
    position, the weighting ownership boundary or the snapshot
    visibility classes without an explicit amendment)
5.  Update the candidate to Status: Dispositioned with the
    disposition recording (authority act, date, promotion target)
6.  Update docs/adr/README.md — index entry for ADR-0127 and the
    numbering-note extension
```

The four observations carry forward as authoring history; no re-authoring is required at promotion.

---

## Output 6 — Successor Guidance

### For CAND-0132 (Subscription / Ranking Successor)

```text
Context Participation Consumption
    Subscription interest registration binds to context structures
    only through ratified discovery semantics — session or snapshot
    continuations (Determination 9). Context is never a delivery
    mechanism; subscription delivery and notification mechanics are
    the successor's own concern.

Weighting Boundaries
    The Determination 5 boundary is ratified doctrine: context
    weighting shapes participation in candidate construction; ranking
    weighting orders within the candidate set. Ranking strategies
    consume context-derived signals (activation relevance, window
    state) as read-only metadata per the nine ADR-0126 input
    surfaces — no new ranking surface is created, and no ranking
    strategy may repurpose weighting configuration as ordering input
    without passing through the ratified surfaces. Conflation is the
    standing risk (R-1); the boundary must be preserved in CAND-0132
    authoring.

Snapshot Visibility Consumption
    Subscription against snapshots consumes the four Visibility
    Classes as enforcement-side ratification; delivery observes the
    same fail-closed, resumer's-own-visibility-context rule as
    snapshot resumption. No subscription path widens visibility.

Lineage Consumption
    Context lineage (chain, merge, window, snapshot, weighting) is
    audit-grade and mandatory; ranking and subscription surfaces read
    lineage, never rewrite it.

Replay Consumption
    Replay is discovery behaviour; subscription evaluation against
    replayed or resumed context remains subject to the full pipeline.

Authority Preservation Constraints
    No acceptance mutation, no Fact Status change, no governance
    authority through weighting or ranking position, no redefinition
    of context identity, the pipeline position or the source set.
```

**Authority reconciliation required before commissioning** (O-3, carried from ADR-0126): the register title (Discovery Ranking Strategy Model), the dual consumption contracts and the successor-commission label must be reconciled by the authority before the CAND-0132 authoring commission issues.

### For CAND-0139 (Visibility Model)

```text
Snapshot Visibility Consumption
    The four snapshot Visibility Classes (Private, Shared, Collection,
    Mesh-reserved) ratified in CAND-0131 Determination 6 are the
    fixed enforcement-side contract. CAND-0139 authors the policy
    mechanics they consume — sharing authorisation, approval
    requirements, audit tiers — for the ADR-0124 Visibility
    instrument. CAND-0139's mechanics must compose with the classes
    and the shares-the-journey-not-the-knowledge rule; they may
    neither redefine the classes nor grant context definitional
    visibility authority.

Mesh Class Boundary
    The Mesh Visibility Class is reserved with mechanics deferred to
    F9-FC3 (Wave 9 exchange foundations). CAND-0139 must not
    implement mesh snapshot policy ahead of that ratification.
```

### Future Discovery-Context Guidance

```text
Permitted Extensions
    New context artefact classes or structures only by amendment to
    this record or an ADR that consumes it explicitly; field-level
    weighting functions and provider architectures per F9-FC6 at the
    operations wave; analytics only if a future ADR explicitly claims
    F9-FC5; personas/scenas context behaviour per F9-FC7; mesh
    snapshot mechanics per F9-FC3.

Required Consumption Rules
    Context participates wholly inside pipeline stage 3; the
    ADR-0126 pipeline is non-reorderable. All six structures carry
    the eight ratified representation responsibilities. Activated
    artefacts are references, never copies. Every compositional act
    is a recorded, attributable lineage event. Snapshot resumption
    always evaluates under the resumer's own visibility context,
    fail-closed.

Boundary Preservation Constraints
    Successors must not redefine Context = Accumulated Discovery
    State, the composite family, the immutable-state discipline, the
    weighting ownership boundary (context property, discovery
    behaviour — never governance policy, ranking or acceptance), the
    snapshot Visibility Classes, or the source set, without an
    explicit amendment. Context never acquires governance authority,
    acceptance semantics, interpretation or understanding execution,
    and never becomes a result type or a sixth provenance class.

Amendment Requirements
    Any change to the four-mode decay taxonomy, the merge rules, the
    reconstructability classes or the visibility classes requires an
    explicit amendment to this record and review of downstream
    consumers (CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144).

Deferred Question Handling
    F9-FC1, F9-FC3, F9-FC4, F9-FC5, F9-FC6, F9-FC7, F9-FC8 remain
    deferred with the venues and conditions recorded in Determination
    10; F9-OQ2 remains routed to CAND-0132. No successor may resolve
    a deferred question silently or assume semantics not ratified
    herein.
```

### Concerns Intentionally Outside ADR-0127

```text
Visibility policy mechanics (who may share, approval, audit tiers)
    ADR-0124 / CAND-0139
Subscription delivery and notification mechanics      CAND-0132
Mesh re-evaluation and contradiction semantics        CAND-0137
Persistence technologies and recovery mechanics       CAND-0143
Operational retention policies                        CAND-0144
Discovery provider architecture                       F9-FC6
Field-level weighting functions                       F9-FC6
Discovery analytics                                   F9-FC5 (unowned)
Cross-lattice context and mesh snapshot mechanics     F9-FC3 (Wave 9)
Personas/scenas context behaviour                     F9-FC7
Persistent cognitive workspaces                       F9-FC8
```

### Authority-Relevant Implications of O-2, O-3 and O-4

```text
O-2   The commission's named source discovery-context-model.md does
      not exist in the extraction corpus; the context material is
      fully contained in discovery-model.md §10–16 and Addendum A
      per ECOS-F-01. Recorded in the candidate's provenance block and
      D10. Authority-relevant only as a register reconciliation item:
      the ECOS-F-01 register entry and the commission source list
      should be aligned (or the phantom source entry removed) at the
      authority's convenience. No architectural implication.

O-3   The CAND-0132 title divergence must be reconciled by the
      authority — register title, the dual ranking/subscription
      contracts, or a separate subscription candidate — before the
      CAND-0132 authoring commission issues. This is the same
      position ADR-0126's evidence basis records; CAND-0131 changes
      nothing about it except that its successor contracts now make
      the reconciliation concretely actionable.

O-4   F9-FC5 (discovery analytics) remains Deferred without an owner
      until explicitly claimed. No authority action is required; the
      unowned status is the recorded register posture and must not be
      silently assigned by any successor.
```

---

## Determination Record

```text
Candidate:            CAND-0131 — Discovery Context Model
Path:                 A (quality-only; No DECOR Assessment Present)
Quality:              49/50 PASS; DR-01 PASS; no Critical/Major/Minor
                      findings; four non-blocking Observations
Determination:        Category C — READY FOR RATIFICATION
Recommendation:       Recommend Ratification
Promotion target:     ADR-0127 — Discovery Context Model
                      (ADR-0126 already assigned; ADR-0127 next free)
Authority:            external — ECOS-F Architecture Authority
```
