
ADR-0124
Governance Stewardship Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Governance Stewardship Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model); ADR-0123 (Understanding Model)
 Blocks: None (authorises CAND-0128, CAND-0130, CAND-0131, CAND-0134, CAND-0136, CAND-0137, CAND-0139, CAND-0140, CAND-0143, CAND-0145 and the GOV programme formal models)
 Source Candidate: .fugue/work/adr-candidates/CAND-0126-governance-stewardship-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0124 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0124 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0124; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F5-OQ3/OQ4/OQ5 and F6-OQ1/OQ4 recorded Resolved, F7-OQ1…OQ5 recorded Deferred to the GOV programme, F7-OQ6 recorded Routed to CAND-0128, F7-OQ7 recorded Resolved, F7-OQ8 recorded Partially Resolved with the remainder deferred, F:7-D1 recorded Elevated to responsibility grade with the implementation form deferred (F7-FC2); numbering policy reaffirmed (CAND-0126 → ADR-0124 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0126-governance-stewardship-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor finding F-1 (routing-citation drift on the ADR-0122 dispositions) remediated during authoring before review close; Observations O-1…O-3 recorded)
    - `.fugue/work/adr-candidates/CAND-0126-governance-stewardship-model-readiness-determination.md` (readiness determination: Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0124 confirmed; successor guidance recorded for CAND-0128, CAND-0137 and the future GOV programme ADRs)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Understanding operates at the Lattice layer)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; interpretation never mutates knowledge; One Assertion, Many Interpretations)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; Challenge initiates Review and never effects direct demotion; confidence classes are knowledge-side disciplines)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; relationship acceptance distinct from assertion acceptance)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry Owns Meaning; RegistryHub stewards definitions, Governance accepts definitions; registry acceptance authority)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; materialised forms non-authoritative; canonical records authoritative under all materialisation strategies)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; five conflict classes including the Governance conflict class; six resolution modes including Escalate; knowledge preservation principle; lens governance fields inheritable/composable/restricted/protected; composition modes Additive/Override/Merge/Protected as governance controls; escalation policy ownership, governance conflict resolution authority and composition participation enforcement routed to CAND-0126)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; Engram Acceptance State distinct from Fact Status; challenge separation and no-auto-invalidation; evolution = Understanding Event, not aggregation; Reconstructed / Rebuild Eligible states ratified; provenance states Full/Partial/Unavailable; replay execution owned by CAND-0124 (promoted as ADR-0123), replay authorisation routed to CAND-0126; F5-OQ3 reconstitution policy, F5-OQ4 evolution governance actors and F5-OQ5 materialisation policy routed to CAND-0126)
    - `docs/adr/ADR-0123-understanding-model.md` (ratified — Understanding Event as canonical execution construct; conflict execution semantics and three-tier precedence; replay outcome classes Same/New/Replacement/Branched/Updated ratified with outcome-selection policy routed to CAND-0126 (F6-OQ4); Determination 9 governance control points — permitted Perspectives/Lens Chains/Providers/Reasoning Goals/Understanding Strategies, confidence thresholds, authority requirements, replay authorisation, escalation routing; Reasoning Goal and Understanding Strategy ratified as Registry Artefact classes at responsibility grade; Understanding Event execution is not Governance; F6-OQ1 goal/strategy registry governance routed to CAND-0126; F6-OQ2 standard strategy set deliberately deferred — F6-FC1)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0126 entry — scope: Governance primary, all layers consumed; confidence grades: settled — scope, separations, admissibility/acceptance, promotion flow, challenge principle, policy-driven provenance/automation, mesh consistency; F:7-D1 Provisional; formal models F7-OQ1…OQ5 explicitly deferred to the GOV programme; F7-OQ6/OQ7/OQ8 Open with resolution venue to be determined; consumers CAND-0117/0119/0123/0124/0128/0130/0131/0134/0136/0137/0139/0140/0143/0145)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Governance family assignment; keep-independent rulings)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0126 dependencies on 0115–0124; consumer set)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 2 positioning; Governance Architecture sequencing)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 primary source — §2 four-zone stewardship split with Governance owning Trust, cross-cutting not content ownership; §3/F:7.1 Governance determines authority, trustworthiness, visibility and acceptance, never creates artefacts; §4 Governance Surface; §5 role-based authority vs identity-based attribution; §6/F:7.3 Ownership/Stewardship/Visibility independent axes; §7/F:7.2 Admissibility vs Acceptance separation; §8 Candidate Promotion flow and outcomes; §9/F:7.5 Challenge — initiates review, never automatic invalidation; §10 challenge thresholds scaling with Confidence/Evidence Volume/Authority Strength/Acceptance Status; §11/F:7.4 Delegation as role permission; §12/F:7.9 governance provenance and audit tiers; §13/F:7.10 policy-driven automation; §14/F:7.11 mesh consistency — One Logical Surface, Many Physical Locations; §15/F:7-D1 shared ecosystem capability; §16–§18; GOV Programme Handoff list; Findings F:7.1–F:7.11; Open Questions F7-OQ1–OQ8; Future Concerns F7-FC1–FC7)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 — §11 governance scope and purpose (consistency, replayability, auditability, safety, trust); §13 replay outcome classes; §16 four Registry Artefact classes incl. Reasoning Goal and Understanding Strategy; Open Questions F6-OQ1 and F6-OQ4 verbatim)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — Open Questions F5-OQ3 reconstitution strategy classes Auto Rebuild / Mark Stale / Require Approval / Rebuild On Demand, F5-OQ4 evolution governance actors, F5-OQ5 materialisation policies verbatim)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (F:4 — composition modes as governance concerns; lenses as governed interpretation artefacts; conflict classes and resolution modes; knowledge preservation principle)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 stewardship split — Lattice owns knowledge, Synaptic owns meaning, governance determines acceptance)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (ontology summary — stewardship roles and acceptance discipline)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (Synaptic meaning ownership consumed by acceptance boundaries)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` ("Governance is the Authority Fabric"; RegistryHub is the Registry Fabric; Governance sits ABOVE RegistryHub in the ecosystem stack; mesh re-evaluation outcomes include Governance Escalation and Governance Review)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12 — governance signals in the knowledge lifecycle; Governance Snapshot layer; recovery sequence passes through governance review; "Removing Governance History" is an invalid optimisation; governance profiles per lattice)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-governance.md` (recorded absent — named in the authoring commission but not present in the repository; its subject matter consumed from ADR-0117, governance-model.md (F:7) and knowledge-foundations.md (F:2); nothing fabricated)
    - ECOS-F ADR Authoring Commission — CAND-0126 Governance Stewardship Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, the mandatory routed decisions (F5-OQ3, F5-OQ4, F5-OQ5, F6-OQ1, F6-OQ4, plus ADR-0121 escalation/composition routing), immutable constraints from ADR-0115/0117/0119/0121/0122/0123, explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0126 is promoted as ADR-0124,
accepting the continuing candidate/corpus offset. No candidate numbered
CAND-0125 appears in the ECOS-F-01 register; the identifier holds no
reservation and no dependency. The optional-track candidate CAND-0116
(Declaration, Storage and Execution Independence — not yet drafted)
retains no reserved corpus identifier and shall receive the next available
corpus identifier at the time of its ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0124; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0126-governance-stewardship-model.md` per
the promotion authorisation. The single Minor quality-review finding (F-1,
routing-citation drift on the ADR-0122 dispositions) was remediated during
authoring before review close; no promotion-time editorial applications of
architectural substance were outstanding.

This ADR refines ADR-0115, ADR-0117, ADR-0119, ADR-0121, ADR-0122 and
ADR-0123, and consumes ADR-0116, ADR-0118 and ADR-0120. It must not
redefine assertion canonicality, the Fact Status and challenge
disciplines, relationship ownership, vocabulary ownership, registry
meaning, the storage contract, interpretation ownership, Engram identity
or the Understanding Event model. Successor ADRs (CAND-0128, CAND-0130,
CAND-0131, CAND-0134, CAND-0136, CAND-0137, CAND-0139, CAND-0140,
CAND-0143, CAND-0145 and the GOV programme formal models) refine this
ADR's governance model and must not redefine the Authority Fabric
identity, the four-zone stewardship split, the six authority classes and
four governing instruments, the admissibility/acceptance separation, the
per-class acceptance surfaces, the escalation classes and ownership
split, the replay decision conditions, the reconstitution strategy
classes, the evolution actor/responsibility split, the materialisation
classes, or the role-based-authority / identity-based-attribution
doctrine without an explicit amendment to this record. F5-OQ3, F5-OQ4,
F5-OQ5, F6-OQ1 and F6-OQ4 are resolved herein; F7-OQ1…OQ5 and the
F7-OQ8 remainder are deferred to the GOV programme; F7-OQ6 is routed to
CAND-0128; F6-OQ2's standard strategy set (F6-FC1), F7-FC2
(shared-capability implementation form) and F7-FC1…FC7 remain
deliberately deferred. No successor may assume their resolution.

## Context

The foundation, meaning, storage, interpretation and understanding
layers are ratified:

```text
ADR-0116   Knowledge Assertion Model    — what is known
ADR-0118   Relationship Model           — how knowledge connects
ADR-0119   Relationship Vocabulary      — what connections mean
ADR-0120   Relationship Storage         — how connections persist
ADR-0121   Perspective and Lens Model   — why and how understanding occurs
ADR-0122   Engram Model                 — what is understood
ADR-0123   Understanding Model          — how understanding occurs
```

The architecture now possesses knowledge, relationships, vocabulary,
storage, interpretation, Engrams and Understanding Events — but no
ratified model describing:

```text
Who governs them
How governance acts
Which decisions require authority
Which decisions are policy
Which decisions are stewardship
```

Multiple ratified ADRs intentionally routed decisions here:

```text
ADR-0122   F5-OQ3  reconstitution policy
           F5-OQ4  evolution governance actors
           F5-OQ5  materialisation policy

ADR-0123   F6-OQ1  goal / strategy registry governance
           F6-OQ4  replay outcome governance

ADR-0121   escalation policy ownership
           governance conflict resolution authority
           composition participation enforcement
```

The primary source is consistent on the core nature:

- **Governance is the Authority Fabric.** It owns Trust, Authority,
  Visibility, Policies, Promotion and Challenge, and answers the
  question "What is permitted?" It sits above the Registry Fabric in
  the ecosystem stack.
- **Governance determines acceptance (F:7 §2, ADR-0115).** It never
  creates artefacts; it determines whether artefacts are accepted,
  trusted and visible.
- **Governance is a cross-cutting concern.** Lattice owns Knowledge,
  Synaptic owns Meaning, Understanding owns Understanding, RegistryHub
  owns Definitions — Governance owns Trust. It is not a content owner,
  a lifecycle owner or a storage owner.

What the source leaves unresolved — and what this ADR must decide — is
the architectural governance model: the authority classes, the
acceptance surfaces per artefact class, the escalation policy, replay
authorisation and outcome governance (F6-OQ4), reconstitution policy
(F5-OQ3), evolution actors (F5-OQ4), goal/strategy governance
(F6-OQ1), materialisation governance (F5-OQ5), and the explicit
disposition of the F7-series open questions.

## Problem Statement

The Knowledge Fabric possesses ratified models for every artefact
class, but no ratified answer to:

```text
What is Governance, architecturally,
and what does it own?

Which authority classes exist and
how do they relate?

How does governance accept Assertions,
Relationships, Vocabulary and Engrams
without redefining ratified semantics?

What escalates to governance, and who
reviews it when it does?

Who authorises replay, and what does
governance do with each replay outcome?

Under what policy may Engrams be
reconstituted?

Who may initiate, approve, reject and
supersede evolution of understanding?

How are Reasoning Goals and Understanding
Strategies governed?

Who owns materialisation policy?

Which open questions are resolved, routed
or deferred — and to whom?
```

Until these are answered, every routed decision from ADR-0121,
ADR-0122 and ADR-0123 hangs open, the GOV programme has no
architectural anchor, and the successor ADRs (CAND-0128, 0130, 0131,
0134, 0136, 0137, 0139/0140, 0143, 0145) have no governance contracts
to author against.

## Decision Drivers

```text
DD-1   Governance owns Trust; it is the
       Authority Fabric — a cross-cutting
       concern above content, lifecycle and
       storage ownership (F:7 §2;
       distributed-fabric-model)

DD-2   Governance determines acceptance
       (ADR-0115 ratified root)

DD-3   Governance never creates artefacts;
       it determines whether artefacts are
       accepted, trusted and visible (F:7.1)

DD-4   Admissibility and acceptance are
       separate: engines determine
       admissibility (structural validity);
       Governance determines acceptance
       (F:7.2)

DD-5   Challenge initiates Review and never
       effects direct demotion (ADR-0117)

DD-6   RegistryHub stewards definitions;
       Governance accepts definitions
       (ADR-0119)

DD-7   Conflict model owned by ADR-0121;
       conflict execution owned by ADR-0123;
       escalation policy owned by Governance
       (ratified ownership split)

DD-8   Understanding Event execution is not
       Governance (ADR-0123); Understanding
       may propose, Governance decides
       (F:7 §8, F:6.6)

DD-9   Engram Acceptance State is distinct
       from Fact Status; challenge never
       auto-invalidates (ADR-0122)

DD-10  Authority is role-based; attribution
       is identity-based (F:7.4/§5)

DD-11  The Governance Framework is a shared
       ecosystem capability consumed by
       Chorais and Lattice alike (F:7-D1)

DD-12  Register grades: scope, separations,
       admissibility/acceptance, promotion
       flow, challenge principle and
       policy-driven provenance/automation
       are settled; F:7-D1 is Provisional;
       F7-OQ1…OQ5 are deferred to the GOV
       programme; F7-OQ6/OQ7/OQ8 are open
       with venue to be determined; the five
       routed decisions are mandatory inputs

DD-13  Every routed and open question must
       be explicitly dispositioned —
       resolved, routed or deferred — never
       silently closed
```

## Options Considered

### OC-1 — Governance As A Lattice Subsystem

Treat governance as an internal capability of the Lattice layer,
governance logic owned alongside knowledge stewardship.

Rejected: contradicts DD-1 and the source — Governance is the
Authority Fabric, a cross-cutting concern that governs Lattice,
Synaptic, RegistryHub and Understanding alike (F:7 §2; distributed
fabric model). Subordinating it to one governed layer destroys its
authority over the others. See AR-1.

### OC-2 — Governance As Content Owner

Model governance as owning a fifth content class (governance
artefacts: policies, decisions, approvals) alongside knowledge,
meaning, understanding and definitions.

Rejected: contradicts DD-3 and F:7.1 — Governance never creates
artefacts; it determines the acceptance, trust and visibility of
artefacts owned elsewhere. Governance records (approvals, provenance,
audit entries) are provenance about acts on other owners' artefacts,
not a content class. See AR-2.

### OC-3 — Identity-Based Authority

Bind governance authority to identities — named individuals or
principals hold acceptance power directly.

Rejected: contradicts DD-10 and F:7.4. Authority derives from role;
attribution records identity. Identity-based authority would make
governance behaviour non-portable across meshes and non-replayable
across personnel changes. See AR-3.

### OC-4 — Chorais-Internal Governance Framework

Implement the Governance Framework as an internal Chorais component,
with Lattice consuming it only through integration.

Rejected: contradicts DD-11 and F:7-D1 — the source tentatively
decides the Governance Framework is a shared ecosystem capability
consumed by Chorais AND Lattice. This ADR elevates that decision to
responsibility-grade ratification. The implementation form remains
deferred (F7-FC2), but the ownership position is architectural, not
implementational. See AR-4.

### OC-5 — Full Formal Framework Now

Define the formal RBAC model, policy schemas, challenge workflows and
automation conditions within this ADR.

Rejected: contradicts DD-12 — the register explicitly grades the
formal models (F7-OQ1…OQ5) as deferred to the GOV programme, and the
commission's non-goals bar defining RBAC, workflow and automation
mechanics. This ADR owns the architectural governance model; the GOV
programme owns the formal framework. See AR-5.

### OC-6 — Authority-Fabric Governance Model With Policy Deferment (Selected)

Define Governance as the Authority Fabric — the cross-cutting owner of
Trust — with six authority classes (Acceptance, Review, Approval,
Escalation, Replay, Evolution) exercised through four governing
instruments (Visibility, Promotion, Challenge, Delegation); per-class
acceptance surfaces that refine, never redefine, the ratified
disciplines; an escalation policy at architectural grade; replay
authorisation and outcome governance resolving F6-OQ4; reconstitution,
evolution, goal/strategy and materialisation governance resolving
F5-OQ3/OQ4/OQ5 and F6-OQ1; and explicit disposition of every remaining
open question — with formal policy, RBAC, workflow and automation
models formally deferred to the GOV programme.

Selected: satisfies DD-1 through DD-13; resolves all five routed
decisions; consumes every ADR-0121/ADR-0122/ADR-0123 obligation;
leaves formal framework mechanics to the GOV programme and content
ownership to its ratified owners.

## Decision

The authority-grade decisions of this ADR are recorded as ten
determinations.

### Determination 1 — Governance Identity

Governance is:

```text
Governance
=
the Authority Fabric
of the Knowledge Fabric
```

It owns:

```text
Trust
Authority
Visibility
Policies (as policy ownership, not
          policy content authorship)
Promotion
Challenge
```

and answers:

```text
What is permitted?
```

The four-zone stewardship split is ratified:

```text
Lattice        owns Knowledge
Synaptic       owns Meaning
Understanding  owns Understanding
RegistryHub    owns Definitions
Governance     owns Trust
```

Governance is a cross-cutting concern. It is not:

```text
Knowledge ownership      (Lattice)
Meaning ownership        (Synaptic)
Understanding ownership  (Understanding)
Storage ownership        (ADR-0120 boundary)
Lifecycle ownership      (per-artefact owners)
a content owner          (F:7.1)
```

Governance determines — it does not create:

```text
Governance determines:
    authority        who may act
    trustworthiness  what may be trusted
    visibility       what may be seen
    acceptance       what is accepted

Governance never creates:
    Assertions
    Relationships
    Engrams
    Perspectives, Lenses, Goals, Strategies
    any artefact
```

The Governance Surface (F:7 §4) is ratified as the scope of governance
concern:

```text
Knowledge Artefacts     Assertions, Relationships
Understanding Artefacts Engrams
Registry Artefacts      Perspectives, Lenses,
                        Reasoning Goals,
                        Understanding Strategies
Candidate Artefacts     Assertion, Relationship,
                        Metadata and Classification
                        Candidates
```

Admissibility and acceptance are separate concerns (F:7.2):

```text
Admissibility
    determined by engines:
    is the artefact structurally valid
    and therefore considerable?

Acceptance
    determined by Governance:
    should the artefact be accepted,
    promoted, trusted, visible?

An artefact may be admissible and
unaccepted. Admissibility never
implies acceptance.
```

**F:7-D1 elevation.** The register grades F:7-D1 Provisional
(tentatively accepted). This ADR elevates it to responsibility-grade
ratification:

```text
The Governance Framework is a
shared ecosystem capability.

One logical governance surface,
many physical locations (F:7.11).

It is consumed by Chorais AND Lattice
alike; neither embeds a private,
divergent governance semantics.
```

The implementation form of the shared capability — shared library,
service or independent capability — remains deliberately deferred
(F7-FC2). The elevation ratifies the ownership position, not an
implementation.

**F7-OQ7 resolution.** Perspectives inform governance expectations
(F:7 §17) — a Perspective may express thresholds, review expectations
and confidence postures that governance policies consume — but
Perspectives never alter governance authority, governance semantics or
the Governance Framework itself. The governance control points
ratified by ADR-0121 and ADR-0123 (permitted Perspectives, Lens
Chains, Providers, Goals, Strategies; thresholds; authority
requirements) are configuration consumed by governance policies, not
extensions of governance power.

Grade: **Settled** (register: scope, separations settled; F:7-D1
elevated from Provisional — elevation recorded; F7-OQ7 resolved;
F:7 §2, §3, §4, §7, §15, §17; distributed-fabric-model).

### Determination 2 — Authority Model

Governance exercises authority through six authority classes:

```text
Acceptance Authority
    determines whether an artefact
    is accepted (per-class surfaces,
    Determination 3)

Review Authority
    determines whether, when and by
    whom an artefact is reviewed

Approval Authority
    grants explicit approval for
    gated acts (promotion, materialisation,
    reconstitution, supersession)

Escalation Authority
    receives and resolves escalated
    matters (Determination 4)

Replay Authority
    authorises and governs replay
    and reconstitution (Determination 5, 6)

Evolution Authority
    authorises and accepts evolution,
    supersession and retirement of
    Understanding artefacts (Determination 7)
```

exercised through four governing instruments:

```text
Visibility   who may see what
Promotion    what may advance through lifecycle
Challenge    what may be disputed, and how
Delegation   who may act for whom — a role
             permission, not a separate
             mechanism (F:7.4)
```

Authority is role-based; attribution is identity-based (F:7.4/§5):

```text
Authority derives from role.

Roles recognised architecturally:
    Knowledge Curator
    Reviewer
    Approver
    Collection Owner
    Governance Officer
    Administrator

Provenance records identity:
    Approved By
    Rejected By
    Reviewed By
    Escalated By
    Challenged By
    (F:7.9 governance provenance)
```

Ownership, Stewardship and Visibility are independent axes (F:7.3):

```text
Ownership    responsible for the artefact
Stewardship  maintains the artefact
Visibility   permitted to see the artefact

No axis implies another.
```

Governance provenance and audit discipline (F:7.9) is ratified at
architectural grade with a four-tier audit taxonomy as the working
taxonomy:

```text
No Audit
Basic Audit
Governed Audit
Regulated Audit
```

Tier selection is policy-driven. The formal provenance profiles that
bind artefact classes to tiers are deferred to the GOV programme
(F7-OQ8 disposition, Determination 10).

The formal RBAC and permission model — role definitions in depth,
permission matrices, delegation policy mechanics — is explicitly
deferred to the GOV programme (F7-OQ3). This ADR ratifies that
authority is role-based and identity is attributional; nothing more.

Grade: **Settled** (register: governance bounds, policy-driven
provenance settled; F:7 §5, §6, §11, §12; F7-OQ3/OQ8 formally
deferred or partially resolved — dispositioned in Determination 10).

### Determination 3 — Acceptance Model

Governance acceptance surfaces, per artefact class. Each surface
refines the ratified discipline for that class; none redefines it:

```text
Assertions
    acceptance is expressed through the
    Fact Status discipline (ADR-0117).

    Governance drives Fact Status
    transitions through review.

    Challenge initiates Review — never
    direct demotion (ADR-0117, DD-5).

    Confidence classes are knowledge-side
    disciplines; governance consumes,
    never alters, their semantics.

Relationships
    acceptance per ADR-0118/0119.

    RegistryHub stewards relationship
    definitions; Governance accepts them.

    Relationship acceptance is distinct
    from Assertion acceptance.

Vocabulary
    acceptance follows the same registry
    acceptance discipline (ADR-0119):
    RegistryHub stewards definitions,
    Governance accepts definitions.

Engrams
    acceptance is expressed through the
    Engram Acceptance State (ADR-0122),
    which is distinct from Fact Status.

    Challenge of an Engram initiates
    review; it never auto-invalidates
    (ADR-0122 no-auto-invalidation).

Understanding Events
    execution is not governance (ADR-0123).

    Events are executed under governance
    authorisation (Determination 5) —
    they are not accepted as artefacts.
```

The candidate promotion flow (F:7 §8) is ratified:

```text
Candidate
    → Admissibility
        (engines determine structural
         validity)
    → Governance Review
        (Review Authority)
    → Accepted
        (Acceptance Authority)

Review outcomes:
    Accepted
    Rejected
    Restricted
    Escalated
    Pending Review
```

with the ratified proposal discipline:

```text
Understanding, Lattice and Synaptic
may propose.

Governance decides.
```

Governance acceptance is always an explicit act recorded in governance
provenance (Determination 2). Where automation policy permits
automatic acceptance (F:7.10), the act is still a governance act —
executed under recorded policy, not outside governance.

Grade: **Settled** (register: admissibility/acceptance, promotion
flow, challenge principle settled; ADR-0115, ADR-0117, ADR-0118,
ADR-0119, ADR-0122, ADR-0123; F:7 §7, §8).

### Determination 4 — Escalation Policy

This determination discharges the ADR-0121 routing (escalation policy
ownership; governance conflict resolution authority; composition
participation enforcement) and the readiness guidance from
CAND-0124 (conflict escalation boundaries).

Ownership split, preserved exactly as ratified:

```text
Conflict Model       ADR-0121
Conflict Execution   ADR-0123
Escalation Policy    Governance (this ADR)
```

ADR-0121 ratifies five conflict classes and six resolution modes;
ADR-0123 ratifies execution semantics — Governance-class conflicts
may only Abort or Escalate, and escalation routing was routed here.
This ADR ratifies the escalation classes and the escalation policy at
architectural grade:

```text
Escalation classes:

    Conflict Escalation
        a lens-chain conflict escalated
        for governance review (Escalate
        resolution mode)

    Abort Escalation
        an aborted Understanding Event
        requiring governance attention

    Replay Escalation
        a replay outcome requiring a
        governance decision beyond
        standing policy (Determination 5)

    Governance Breach
        a policy violation discovered in
        an artefact or an execution
        (a challenge reason under F:7 §9)

    Cross-Domain Escalation
        disputes between owning subsystems
        — Lattice, Synaptic, RegistryHub,
        Understanding — over acceptance,
        meaning or boundaries
```

Escalation policy answers:

```text
What escalates        the classes above,
                      reached through ratified
                      execution behaviour
Who reviews           role-based reviewers under
                      Review/Escalation Authority
With what authority   the authority class
                      appropriate to the outcome
                      sought
To what effect        outcomes per the ratified
                      challenge outcome set:
                      No Action, Additional
                      Evidence, Contradiction,
                      Invalidation, Review
                      Escalation, Branch,
                      Reconstruction (F:7 §9)
```

Invariants preserved:

```text
Challenge initiates Review — never
direct demotion (ADR-0117).

Governance conflict resolution never
mutates Knowledge or Meaning; it
resolves the governance question —
acceptance, visibility, authority —
and returns the resolution to the
owning subsystems.

Escalation thresholds scale with
Confidence, Evidence Volume, Authority
Strength and Acceptance Status
(F:7 §10).
```

Composition participation enforcement, discharged from ADR-0121:

```text
Lens governance fields
    (inheritable / composable /
     restricted / protected)
and composition modes
    (Additive / Override / Merge /
     Protected)
are governance controls.

Governance enforces which lenses and
perspectives may participate in which
compositions; ADR-0123 executes the
mechanics.

Restricted and protected lenses may
not be composed except under
governance authorisation.
```

The formal challenge workflow, escalation routing tables and
time-bound SLAs are deferred to the GOV programme (F7-OQ4). This ADR
owns the escalation architecture; the GOV programme owns the
workflow.

Grade: **Settled** at architectural grade (ADR-0121 routing
discharged; ADR-0123 ownership split preserved; F:7 §9, §10; F7-OQ4
formally deferred — dispositioned in Determination 10).

### Determination 5 — Replay Governance (F6-OQ4 Resolved)

Replay ownership, preserved exactly as routed:

```text
Replay execution       ADR-0123
Replay authorisation   Governance (this ADR)
Replay outcome
    selection policy   Governance (this ADR)
                       — F6-OQ4 resolution
```

ADR-0123 ratifies five replay outcome classes. F6-OQ4 asks what
governance does with each outcome — the Replace/Version/Branch/Update
behaviour left unresolved in the source. This ADR resolves F6-OQ4 by
ratifying governance decision conditions per outcome class:

```text
Same
    the replay reproduced the original
    understanding.

    Governance action: record-only.
    No acceptance act. Replay audit
    entry under the audit tier of the
    governing profile.

New
    the replay produced a genuinely new
    understanding occurrence.

    Governance action: the resulting
    Engram and candidates enter the
    normal acceptance discipline
    (Determination 3).

Replacement
    the replay produced an understanding
    that replaces an existing Engram.

    Governance action: supersession
    approval under Evolution Authority
    (Determination 7). The replaced
    Engram is retained — never removed —
    per the ADR-0122 no-removal invariant.

Branched
    the replay produced a divergent
    understanding lineage.

    Governance action: branch
    authorisation. Both lineages are
    retained and attributed; branch
    authorisation is recorded in
    governance provenance.

Updated
    the replay produced an update to an
    existing Engram under a governed
    update path.

    Governance action: review-governed
    update under Evolution Authority;
    prior understanding preserved and
    the update recorded.
```

Replay authorisation is ratified as a pre-execution governance act
with authorisation classes aligned to the ADR-0123 determinism
profiles:

```text
Routine replay     low-risk, policy-permitted,
                   under standing authorisation
Governed replay    requires Approval Authority
Restricted replay  requires Approval plus
                   Escalation-class review,
                   or is prohibited by policy
```

Replay authorisation never reopens interpretation semantics (ADR-0121
versions, ADR-0122 provenance classes consumed as ratified inputs).
Unavailable provenance makes replay impossible rather than
approximate — governance authorises refusal, never fabrication.

Formal replay-outcome policy profiles — which determinism profiles
default to which authorisation classes, per collection and per
governance profile — are deferred to the GOV programme alongside the
policy model (F7-OQ1/F7-OQ5). The decision conditions above are
architectural and ratified now.

Grade: **Settled** at architectural grade (F6-OQ4 resolved;
ADR-0122 D8, ADR-0123 D7 routing discharged; F:6 §13; policy profiles
formally deferred — dispositioned in Determination 10).

### Determination 6 — Reconstitution Governance (F5-OQ3 Resolved)

F5-OQ3 asks how Engram reconstitution is governed when provenance is
partial or unavailable and when Engrams have gone stale. ADR-0122
ratified the reconstruction states (Reconstructed, Rebuild Eligible)
and routed the policy. This ADR ratifies the four reconstitution
strategy classes as governance-selectable policy classes:

```text
Auto Rebuild
    governance-permitted automatic
    reconstitution.

    Bounded by provenance state and
    acceptance state: permitted only
    where provenance is sufficient
    (Full, or Partial with policy
    tolerance) and the Engram is not
    under active challenge.

Mark Stale
    the Engram is marked stale and
    flagged Rebuild Eligible (the
    ADR-0122 ratified state); rebuild
    occurs later under one of the
    classes below.

Require Approval
    reconstitution requires Replay/
    Reconstitution authorisation
    (Determination 5 authorisation
    classes) before execution.

Rebuild On Demand
    reconstitution occurs only on
    consumption request, under the
    same authorisation classes.
```

Strategy selection is policy-driven, weighing:

```text
Provenance state      Full / Partial /
                      Unavailable (ADR-0122)
Acceptance state      Engram Acceptance State
Staleness             staleness signal
Preservation mode     history retention
                      posture (F:5 §14)
Governance profile    per-collection and
                      per-mesh profiles
```

Invariants preserved:

```text
Reconstitution never invalidates an
existing Engram (ADR-0122
no-auto-invalidation).

Reconstructed and Rebuild Eligible
are the ratified states; reconstitution
policy selects strategies, not new
states.

Unavailable provenance means
reconstitution is refused — never
fabricated. Governance authorises
refusal.
```

Reconstitution mechanics — how rebuild executes, what computation it
performs — remain Understanding execution (ADR-0123) consumed under
this authorisation surface. Formal policy profiles are deferred to the
GOV programme (F7-OQ1/F7-OQ5).

Grade: **Settled** at architectural grade (F5-OQ3 resolved; ADR-0122
Determination 6 F5-OQ3 routing discharged; strategy classes from
engram-model F5-OQ3).

### Determination 7 — Evolution Governance (F5-OQ4 Resolved)

F5-OQ4 asks who may initiate, approve and govern evolution of
understanding. ADR-0122 ratified that evolution of Engrams occurs
through Understanding Events — evolution = Understanding Event, never
aggregation — and routed the actor model here.

This ADR ratifies the evolution actor model. Actor classes are
consumers of roles (Determination 2); the mapping to materialised
roles is role-model material deferred with RBAC (F7-OQ3):

```text
Evolution actor classes:

    Understanding Engine
        initiates evolution through
        Understanding Events — the only
        evolution mechanism (ADR-0122)

    Collection Owner
        initiates review-driven evolution
        within their collection scope

    Human Curator
        proposes evolution candidates
        for review

    Governance Authority
        the governance actor exercising
        Acceptance/Evolution Authority:
        accepts, rejects, supersedes

    Synaptic
        proposes where meaning changes
        justify evolution of understanding
```

with the ratified responsibility split:

```text
Who may initiate      Understanding Engine,
                      Collection Owner,
                      Human Curator, Synaptic
                      — proposal only

Who may approve       Governance Authority,
                      under Acceptance and
                      Evolution Authority

Who may reject        Governance Authority

Who may supersede     Governance Authority,
                      under Evolution Authority;
                      supersession of prior
                      understanding is an
                      approval-gated act
```

The separation is absolute:

```text
Initiation is not acceptance.

Engines, curators and owners propose.
Governance decides (DD-8, F:7 §8).

Governance never performs evolution
directly — evolution occurs only
through Understanding Events
(ADR-0122); governance authorises
and accepts the results.

Supersession never removes prior
understanding — the no-removal
invariant holds.
```

Evolution governance covers Engram and Understanding artefacts;
Registry Artefact evolution (Perspectives, Lenses, Goals, Strategies)
follows the registry lifecycle disciplines already ratified
(ADR-0121 six-state lifecycle; ADR-0123 registry classes), accepted
under Determination 3's registry acceptance surface.

Grade: **Settled** (F5-OQ4 resolved; ADR-0122 Determination 6 F5-OQ4
routing discharged; actor classes from engram-model F5-OQ4 with
role-consumption elevation recorded).

### Determination 8 — Goal and Strategy Governance (F6-OQ1 Resolved)

F6-OQ1 records that the Reasoning Goal data model — its governance and
schema — was under investigation. ADR-0123 ratified Reasoning Goal and
Understanding Strategy as Registry Artefact classes at responsibility
grade and routed their registry governance here.

This ADR resolves F6-OQ1 by splitting the concern along the ratified
ownership line:

```text
RegistryHub
    stewards goal and strategy
    definitions — structure, storage,
    versioning mechanics — per ADR-0119.

    The data-model and schema detail
    that F6-OQ1 found under
    investigation is registry mechanics:
    owned by RegistryHub, not by
    governance, and not an
    interpretation-layer concern.

Governance
    accepts goal and strategy
    definitions through the standard
    registry acceptance discipline
    (Determination 3):
    RegistryHub stewards definitions,
    Governance accepts definitions.

    Governance owns goal/strategy
    lifecycle authority: acceptance,
    deprecation acceptance, restriction.

    The permitted-goals /
    permitted-strategies /
    permitted-providers control points
    ratified by ADR-0123 (Determination 9)
    are governance-owned configuration:
    governance determines which goals
    and strategies are permitted for
    which contexts.
```

Consumed, not redefined:

```text
Goal = What is being reasoned toward
Strategy = How the reasoning is organised
(ADR-0123 ratified structure)

Registry Artefact lifecycle mechanics
follow the ratified registry model
(ADR-0121 six-state lifecycle pattern).

F6-OQ2 — the standard strategy set —
remains deliberately deferred
(F6-FC1), restated as deferred here.
```

Goal and strategy definitions are semantic configuration consumed by
Understanding execution; governance never authors goals or strategies,
it accepts and restricts them.

Grade: **Settled** for the governance model (F6-OQ1 resolved;
ADR-0123 D6/D9 routing discharged; F6-OQ2 restated as deferred —
F6-FC1; schema detail explicitly out of scope — RegistryHub).

### Determination 9 — Materialisation Governance (F5-OQ5 Resolved)

F5-OQ5 asks who governs when and why Engrams are materialised. ADR-0120
ratified that materialised forms are non-authoritative representations
under every materialisation strategy. This ADR ratifies the five
materialisation policy classes as governance-owned policy classes:

```text
Performance
    materialise for execution efficiency

Popularity
    materialise on usage demand

Storage
    materialise under storage policy

Governance
    materialise under governance
    requirement — audit, review,
    retention, regulation

User Curation
    materialise on explicit human
    curation
```

Governance owns:

```text
Materialisation approval authority
    which classes are permitted, per
    governance profile

Materialisation class definitions
    the policy semantics of each class

Policy ownership
    the policies that select and bound
    materialisation

Review requirements
    which materialisations require
    Approval Authority review
```

Boundary preserved (ADR-0120, DD-3):

```text
Materialisation is representation,
never redefinition.

A materialised Engram is
non-authoritative; canonical records
remain authoritative under all
strategies.

Materialisation never confers
knowledge status, Fact Status, or
any authoritative standing.

Interpretation-layer storage remains
an implementation concern out of
scope (ADR-0120/ADR-0122 boundary).
```

Execution mechanics — what triggers materialisation, where
materialised forms are stored, how they are invalidated — remain
operational concerns (CAND-0131 physical pruning; CAND-0143/0144
persistence and durability) consumed under governance policy, not
defined here.

Grade: **Settled** at architectural grade (F5-OQ5 resolved; ADR-0122
Determination 7 F5-OQ5 routing discharged; ADR-0120 boundary
preserved; policy classes from engram-model F5-OQ5).

### Determination 10 — Successor Consumption Map and Open-Question Dispositions

**Successor consumption map.** Consumers author against this ADR by
reference, each consuming specific determinations:

```text
CAND-0128  Collection Governance Model
           consumes D1 (governance surface),
           D2 (authority model), D3
           (acceptance surfaces);
           receives F7-OQ6 (collection
           governance variation)

CAND-0130  Discovery Model
           consumes governance bounds on
           discovery and classification
           (D1 surface scope; D3 acceptance
           for classification candidates)

CAND-0131  Physical Pruning
           consumes governance review gating
           of destructive operations; the
           operational-model constraint that
           removing governance history is an
           invalid optimisation

CAND-0134  Governance Consistency
           consumes mesh consistency — one
           logical governance surface, many
           physical locations (D1, F:7.11)

CAND-0136  Governance Policy Precedence
           consumes the policy classes
           ratified here; owns precedence
           mechanics between policies

CAND-0137  Mesh Re-Evaluation and
           Contradiction
           consumes challenge classes
           (F:7 §9) and escalation routing
           (D4); owns mesh re-evaluation
           behaviour; Governance Escalation
           and Governance Review are its
           ratified outcome anchors

CAND-0139 / CAND-0140
           Exchange / Federation Trust
           consume the Authority Fabric
           position (D1) and role-based
           authority (D2) for cross-mesh
           trust

CAND-0143  Persistence and Recovery
           consumes governance review in the
           recovery sequence and the
           Governance Snapshot posture
           (operational model)

CAND-0145  Governance Automation
           consumes the policy-driven
           automation principle (F:7.10):
           automatic acceptance/promotion,
           conditional and mandatory-human-
           review classes; automation is
           always a governance act under
           recorded policy (D3)
```

**Open-question dispositions.** Every routed and open question carries
an explicit owner. None is silently resolved:

```text
F5-OQ3  Resolved        Determination 6
F5-OQ4  Resolved        Determination 7
F5-OQ5  Resolved        Determination 9
F6-OQ1  Resolved        Determination 8
F6-OQ4  Resolved        Determination 5

F7-OQ1  Deferred        GOV programme
        (governance policy model)

F7-OQ2  Deferred        GOV programme
        (governance registry artefacts)

F7-OQ3  Deferred        GOV programme
        (role/permission/RBAC framework)

F7-OQ4  Deferred        GOV programme
        (challenge/escalation workflow)

F7-OQ5  Deferred        GOV programme
        (automation policy conditions)

F7-OQ6  Routed          CAND-0128
        (collection governance variation)

F7-OQ7  Resolved        Determination 1
        (perspectives inform governance
        expectations, never governance
        authority)

F7-OQ8  Partially       Determination 2
        resolved        (audit tier taxonomy
                        ratified as the working
                        taxonomy; formal
                        provenance profiles
                        deferred to the GOV
                        programme)

F:7-D1  Elevated        Determination 1
        (shared ecosystem capability
        ratified at responsibility grade;
        implementation form deferred —
        F7-FC2)

F6-OQ2  Restated        deferred — F6-FC1
        (standard strategy set;
        unchanged from ADR-0123)
```

The GOV programme handoff (F:7 handoff list) is recorded as Follow-On
F-1 and is the single destination for the deferred formal models.

Grade: **Settled** (all dispositions explicit; DD-13 satisfied).

## Non-Goals

```text
Do not redefine:

    Assertions
    Relationships
    Vocabulary
    Perspectives
    Lenses
    Engrams
    Understanding Events

owned by existing ADRs.
```

```text
Do not define:

    Discovery Algorithms
    Classification Algorithms

owned by:

    CAND-0130
```

```text
Do not define:

    Mesh Re-Evaluation
    Contradiction Resolution Behaviour

owned by:

    CAND-0137
```

```text
Do not define:

    Persistence Technologies
    Storage Engines
    Runtime Platforms
    Execution Frameworks

implementation remains out of scope.
```

Additionally, per the register and the immutable constraints:

```text
Do not define formal models:

    RBAC and permission matrices
    Policy schemas and policy precedence
        mechanics
    Challenge workflows and routing
        tables
    Automation policy conditions

deferred to the GOV programme
(F7-OQ1…OQ5; precedence mechanics to
CAND-0136).
```

## Consequences

### Benefits

- The governance architecture is anchored: every routed decision from
  ADR-0121, ADR-0122 and ADR-0123 now has a ratified home, and the
  five routed open questions (F5-OQ3, F5-OQ4, F5-OQ5, F6-OQ1, F6-OQ4)
  are resolved at architectural grade.
- The six authority classes give every successor ADR a precise
  vocabulary for "who decides" without inventing new authority
  concepts.
- Per-class acceptance surfaces refine — never redefine — the ratified
  disciplines (Fact Status, registry acceptance, Engram Acceptance
  State), preserving the corpus's boundary integrity.
- The F:7-D1 shared-capability position is ratified at responsibility
  grade, preventing divergent governance semantics between Chorais and
  Lattice before implementation begins.
- The GOV programme receives a bounded, explicitly deferred formal
  workload (F7-OQ1…OQ5) with an architectural contract to build
  against, rather than an open-ended mandate.
- Escalation classes and replay decision conditions close the last
  execution-side gaps in the understanding layer without touching
  ratified execution semantics.
- The no-silent-disposition discipline (DD-13) leaves a complete,
  auditable disposition record for every open question in the
  governance family.

### Costs

- The GOV programme now carries a large, formally enumerated workload
  (policy model, RBAC, challenge workflow, automation conditions,
  governance registry artefacts, provenance profiles); the corpus is
  committing to that follow-on programme.
- Policy-driven everything: strategy selection, replay authorisation,
  reconstitution and materialisation are all policy-selected, which
  makes policy authorship and review a first-class ongoing operational
  cost.
- The architectural-grade deferments mean some successor ADRs
  (notably CAND-0136 policy precedence and CAND-0145 automation) must
  author against classes whose formal semantics do not yet exist.
- Governance provenance and audit tiers apply broadly across artefact
  classes; populating them is a persistent recording obligation on
  every acceptance, review, approval, escalation and challenge act.

### Trade-offs

- **Architectural grade now versus formal grade later.** The ADR
  deliberately ratifies decision conditions and policy classes while
  deferring their formal mechanics; this unblocks successor authoring
  at the cost of a second pass in the GOV programme.
- **Shared capability versus independent evolution.** Ratifying F:7-D1
  prevents semantic divergence but couples Chorais and Lattice
  governance evolution; the implementation-form deferral (F7-FC2)
  keeps the coupling logical rather than physical — for now.
- **Role-based authority versus operational convenience.** Identity is
  never authoritative; delegation is a role permission. This is
  portable and replayable but denies "the boss said so" as an
  architectural argument.
- **Governance decides versus engines propose.** The proposal
  discipline (Understanding, Lattice and Synaptic may propose;
  Governance decides) preserves acceptance authority but makes
  governance throughput a scaling consideration (R-5).

## Risks

```text
R-1  Formal-model gap
     The deferred formal models
     (F7-OQ1…OQ5) could leave successors
     authoring against under-specified
     classes.

     Mitigation: every deferred model has
     an architectural-grade contract here
     (authority classes, policy classes,
     escalation classes, decision
     conditions); the GOV programme
     handoff (F-1) is explicit and
     enumerated.

R-2  Automation without policy
     Automation applied where no policy
     exists could silently govern.

     Mitigation: automation is always a
     governance act under recorded policy
     (Determination 3); where no policy
     applies, the default is mandatory
     human review (F:7.10 posture).

R-3  Governance-profile divergence across
     meshes
     Per-mesh profiles could drift into
     divergent governance semantics.

     Mitigation: one logical governance
     surface, many physical locations
     (Determination 1); profile variation
     is policy-level, never
     semantic-level; CAND-0134 consumes
     consistency.

R-4  Acceptance-state confusion
     Engram Acceptance State could be
     conflated with Fact Status in
     downstream authoring.

     Mitigation: Determination 3 records
     the separation explicitly per class;
     the review discipline checks
     materialised terminology overlap.

R-5  Governance overhead at scale
     The operational model warns that
     governance overhead dominates at
     scale.

     Mitigation: policy-driven automation
     classes (F:7.10), audit-tier
     proportionality (Determination 2),
     and profile-based posture selection;
     automation contracts route to
     CAND-0145.
```

## Alternatives Rejected

### AR-1 — Governance As A Lattice Subsystem

Embedding governance inside the Lattice layer would have made
governance of Synaptic, RegistryHub and Understanding concerns a
layer-crossing violation and would have contradicted the Authority
Fabric position in the distributed fabric model. Rejection is
structural: a governance capability owned by one governed layer cannot
authoritatively govern its owner's peers.

### AR-2 — Governance As Content Owner

Creating a governance content class would have violated F:7.1
(Governance never creates artefacts) and would have produced a
parallel authority record store competing with governance provenance
(F:7.9) and the operational model's governance snapshot posture.
Governance records are provenance about acts; they are not artefacts
governance owns in the content sense.

### AR-3 — Identity-Based Authority

Identity-based authority would have coupled governance validity to
personnel, broken cross-mesh portability, and made historical replay
of governance decisions ambiguous (whose identity, in what role, at
what time?). Role-based authority with identity attribution (F:7.4)
preserves both accountability and portability; the rejection is
recorded so the GOV programme does not reopen it.

### AR-4 — Chorais-Internal Governance Framework

An internal framework would have contradicted F:7-D1 and entrenched a
single-consumer implementation that Lattice would later have to
migrate away from. The elevation of F:7-D1 to responsibility grade
(Determination 1) captures the shared-capability position while
leaving the implementation form genuinely open (F7-FC2).

### AR-5 — Full Formal Framework Now

Defining RBAC matrices, policy schemas and challenge workflows in this
ADR would have exceeded the register's settled grades (F7-OQ1…OQ5 are
explicitly deferred), duplicated the GOV programme's mandate, and
rushed formal mechanics ahead of the architectural contracts that
should shape them. The deferral is a recorded decision with an
enumerated handoff, not an omission.

## Follow-On Considerations

```text
F-1  GOV programme handoff
     The formal models deferred here
     constitute the GOV programme
     workload: governance policy model
     (F7-OQ1), governance registry
     artefacts (F7-OQ2), role/permission/
     RBAC framework (F7-OQ3), challenge
     and escalation workflow (F7-OQ4),
     automation policy conditions
     (F7-OQ5), formal provenance profiles
     (F7-OQ8 remainder).

F-2  Collection governance variation
     (F7-OQ6) routes to CAND-0128 as its
     owning ADR.

F-3  Policy precedence mechanics route
     to CAND-0136, consuming the policy
     classes ratified here.

F-4  Challenge workflow integration with
     mesh re-evaluation and contradiction
     routes to CAND-0137; Governance
     Escalation and Governance Review
     are its outcome anchors.

F-5  Governance automation contracts
     route to CAND-0145, consuming the
     policy-driven automation principle.

F-6  Federation trust and exchange
     (CAND-0139/0140) consume the
     Authority Fabric position and
     role-based authority for cross-mesh
     trust semantics.

F-7  Persistence and recovery
     (CAND-0143) consumes governance
     review in the recovery sequence and
     the constraint that governance
     history is never invalidly pruned.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 D-9 (Controlled ADR Reconciliation Pass), executing ACA-08 condition AC-08-4. Addendum-only: the body of this ADR above is preserved unaltered as historical record.*

### ACA-09 D-9 Clarification — D7 Evolution Scope (ADR-C03, Medium)

Determination 7's language that Understanding Events are "the only evolution mechanism (ADR-0122)" (body L974–977) and that "Governance never performs evolution directly — evolution occurs only through Understanding Events (ADR-0122)" (body L1026–1030) is scoped to understanding-artefact evolution: the Engram/Understanding lifecycle governance this ADR ratifies. The body itself records this scope at L1037–1041: "Evolution governance covers Engram and Understanding artefacts; Registry Artefact evolution follows registry lifecycle disciplines."

IA-07 Knowledge Evolution (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-07-knowledge-evolution-contract.md`, §2.1 Canonical Flow, L104–142) is the parallel flow governing knowledge-characteristic evolution, through the canonical flow Stimulus Event → Evolution State → Evolution Handler → Evolution Evidence → Evolution Candidate → Policy Evaluation → Evolution Decision → Mutation → Knowledge Metadata. Its incorporation as a foundational concept is recorded in knowledge-foundations.md Addendum C, C-R3 (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md`, L687–701).

The two flows are complementary planes, not competing mechanisms: D7 governs understanding-artefact evolution; IA-07 governs knowledge-characteristic evolution. No ownership change, no supersession relationship between the flows, and no ratified-behaviour change is made by this annotation.

### ACA-09 D-9 Clarification — Governance Surface And Evolution Artefacts (ADR-C04, Medium)

The Governance Surface enumeration (body L410–422: Knowledge Artefacts, Understanding Artefacts, Registry Artefacts, Candidate Artefacts) predates IA-09 §2.4 Evolution Artefacts (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-09-registry-federation-and-mesh-resolution-contract.md`, L169–190), which recognises Evolution Artefacts (Evolution State, Evolution Evidence, Evolution Candidates, and Maturity/Dissonance Evidence and Candidates) as first-class Mesh Artefacts (IA-09 §2.5, L191–196).

This annotation records the policy-gated acceptance surface as doctrine context only: IA-07 Evolution Decisions are policy-gated acceptance events, and their acceptance is evaluated by governance through this ADR's ratified acceptance disciplines. Ownership is not remapped — Evolution Artefacts remain governed by IA-07/IA-09 disciplines, and the Governance Surface enumeration above is preserved unaltered as ratified body text. This is a surface mapping, not a scope change.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-09 D-9; Review basis ACA-08 execution record (cited conflict IDs, O2); Mutation type: addendum only, zero body-text changes.
