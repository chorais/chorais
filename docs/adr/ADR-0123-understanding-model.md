ADR-0123
Understanding Model

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Understanding Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model); ADR-0117 (Fact Status and Behaviour Profiles); ADR-0118 (Relationship Model); ADR-0119 (Relationship Vocabulary); ADR-0120 (Relationship Storage Representation); ADR-0121 (Perspective and Lens Registry Model); ADR-0122 (Engram Model)
 Blocks: None (authorises CAND-0126, CAND-0130, CAND-0137; concept-grade consumption by CAND-0143 and CAND-0144)
 Source Candidate: .fugue/work/adr-candidates/CAND-0124-understanding-model.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0123 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0123 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; ADR Status RATIFIED; promotion authorised as ADR-0123; authority findings A-01…A-12 satisfied with no ratification-blocking, promotion-impacting or dependency-impacting findings; F5-OQ1 recorded Resolved by the Singular Attribution Rule, F6-OQ1 and F6-OQ2 partially resolved at responsibility grade with the remainder routed to CAND-0126, F6-OQ3 recorded Resolved as working taxonomy, F6-OQ4 routed to CAND-0126; numbering policy reaffirmed (CAND-0124 → ADR-0123 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0124-understanding-model-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; no anti-pattern instances AP-01…AP-10; no Critical/Major findings; Minor finding F-1 (Output Engram field ambiguity under Abort) remediated during authoring before review close; Observations O-1…O-4 recorded)
    - `.fugue/work/adr-candidates/CAND-0124-understanding-model-readiness-determination.md` (readiness determination: Category C — Ready For Ratification; all determination questions D-01…D-12 satisfied; disposition recommendation Recommend Ratification; promotion target ADR-0123 confirmed; successor guidance recorded for CAND-0126 and CAND-0137)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root — RegistryHub owns canonical definitions; Lattice owns knowledge; Synaptic owns meaning between knowledge; Governance determines acceptance; Understanding operates at the Lattice layer)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified — Assertions are canonical knowledge; Understanding never creates authoritative facts; One Assertion, Many Interpretations realised by interpretation, not mutation)
    - `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md` (ratified — Fact Status belongs to knowledge; confidence classes consumed as selection-only references by execution)
    - `docs/adr/ADR-0118-relationship-model.md` (ratified — Relationships are independent artefacts; engram-level relationship abstraction remains Synaptic-owned; understanding never mutates relationships)
    - `docs/adr/ADR-0119-relationship-vocabulary.md` (ratified — Registry owns meaning; lens vocabulary configuration resolves through the registry; execution consumes, never extends)
    - `docs/adr/ADR-0120-relationship-storage-representation.md` (ratified — storage represents, never defines; canonical records authoritative under all materialisation strategies)
    - `docs/adr/ADR-0121-perspective-and-lens-registry-model.md` (ratified — Perspective = Why, Lens = How; composition ordering forms part of the deterministic definition of understanding; composition modes Additive/Override/Merge/Protected as governance controls; lens governance fields (inheritable/composable/restricted/protected); conflict model classes and resolution modes ratified declaratively with execution routed to CAND-0124; knowledge preservation principle; constraint accumulation; lens reuse + composition as sole reuse mechanism, structural perspective inheritance not ratified; immutable lens versions, six-state lifecycle, historical reproducibility, separate evolution tracks; F4-OQ2 lens execution flows closed; F4-OQ4 Paradigm and F4-FC4 Chord deliberately deferred)
    - `docs/adr/ADR-0122-engram-model.md` (ratified — Engram = What Is Understood; the Engram is the ratified output artefact of Understanding Events; exactly-one-perspective when attributed, may-exist-without; Perspective Contributors as provenance, never ownership; version-recording obligations — lens chain and versions, perspective version, Understanding Event record — are Engram responsibilities consuming execution records; reconstructability classes Rebuildable/Partially Rebuildable/Non-Rebuildable and provenance states Full/Partial/Unavailable ratified; evolution = Understanding Event, not aggregation; Evolved From replaces Merged From; challenge separation and no-auto-invalidation; replay execution routed to CAND-0124, replay authorisation to CAND-0126; F5-OQ1 composite perspective attribution routed to CAND-0124; F5-OQ3/OQ4/OQ5 routed to CAND-0126)
    - `.fugue/work/adr-candidates/CAND-0123-engram-model-readiness-determination.md` (Output 6 Successor Guidance to CAND-0124: Understanding Event Consumption — one event consumes Assertions/Relationships/Engrams by reference and produces exactly one resulting Engram; Reconstructability Classes; Version Recording Obligations; Engram Evolution Rules; No-Auto-Invalidation Requirements; Replay Boundaries — execution owned here, authorisation owned by CAND-0126; F5-OQ1 ownership assigned here with the bar that inheritance-like resolutions are barred)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` (CAND-0124 entry — scope: Synthesis primary, Lattice/Synaptic/RegistryHub/Governance/AI-provider layer; confidence grades: settled — process boundary, goal requirement, provider distinction, candidate promotion, governance bounds, event determinism, human attribution, flow types; Open — F6-OQ1 Reasoning Goal data model, F6-OQ2 Understanding Strategy semantics, F6-OQ3 determinism taxonomy, F6-OQ4 replay governance; Future — F6-FC1…FC8; execution flows Direct/Serial/Parallel/Federated/Engram Rehydration/Hybrid with F4-OQ2 closed; Understanding Input contract fixing the Pathfinder→Synthesis boundary)
    - `.fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md` (Understanding family assignment; keep-independent rulings)
    - `.fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md` (CAND-0124 dependencies on 0115–0122; consumers 0126/0130/0137)
    - `.fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md` (Wave 2 positioning; Understanding Architecture sequencing)
    - `.fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md` (review record; provisional-position calibrations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/understanding-model.md` (F:6 primary source — §2 foundational principle (Understanding = Reasoning Applied To Knowledge; Engrams = What Was Understood); §3/F:6.1 Understanding is a governable reasoning process, Understanding Is Not list; §4 inputs incl. External Context, Knowledge and Context separate, context never automatically converted into Assertions (F:6.4); §5 Perspectives required; §6 lens chains contribute filtering/weighting/vocabulary/classification/significance; §7/F:6.2 explicit Reasoning Goal required, goal = What; §8 Understanding Strategies, strategy = How; §9 Understanding Providers distinct from AI Providers — "Understanding determines what reasoning should occur; AI performs the reasoning"; §10 outputs — Engrams primary, candidate outputs (Assertion/Relationship/Confidence Adjustment/Metadata/Classification Candidates), ownership principle — Understanding does not directly mutate Lattice or Synaptic, "Understanding may propose; owning systems decide"; §11 governance scope and purpose (consistency, replayability, auditability, safety, trust); §12 determinism profiles Strict/Deterministic/Stable/Probabilistic/Exploratory, determinism is a property of the Understanding Event rather than the resulting Engram; §13 Understanding Replay — replay inputs, outcome classes Same/New/Replacement/Branched/Updated, replay is an Understanding concern rather than an Engram concern; §14 Understanding Lineage — lineage sources, partial lineage valid, lineage preserved where practical; §15 human understanding — system-initiated vs human-initiated activities, attribution, human and machine understanding complementary; §16 current model — event combines inputs/perspective/lens chain/goal/strategy/provider and produces Engrams and Understanding Candidates; an Understanding Event is an execution artefact rather than a Registry Artefact; four Registry Artefact classes (Perspective, Lens, Reasoning Goal, Understanding Strategy) inherit the standard Registry model; Reasoning Goal and Understanding Strategy candidate structures; Understanding Providers are not Registry Artefacts — execution capabilities; Personas/Scenas consume Understanding Artefacts from above the Lattice layer, Understanding creates understanding, Personas act upon it; candidate promotion by responsible subsystem; Findings F:6.1–F:6.10; Open Questions F6-OQ1–OQ4; Future Concerns F6-FC1–FC8)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` (§F:4.4 Lens Composition — ordering significant, "Lens ordering forms part of the deterministic definition of understanding"; composition modes Additive/Override/Merge/Protected considered governance concerns rather than understanding concerns; lens governance fields; §F:4.5 lenses are governed interpretation artefacts — persisted/versioned/governed/shared/composed without becoming Knowledge Artefacts; §F:4.10 Lens Conflict Resolution and Constraint Accumulation — lens conflict is not a knowledge conflict; Knowledge Preservation Principle (a Lens must not remove Knowledge; may prioritise/weight/rank/suppress/hide/promote/deprioritise while structures remain available for future Understanding); five conflict classes (Vocabulary, Significance, Threshold, Relationship Preference, Governance); six resolution modes (Override, Merge, Preserve, Abort, Escalate, Least Privilege with most-restrictive-interpretation semantics); constraint accumulation rather than knowledge filtering; §F:4.11 Compound Lens Data Flow — understanding may execute through multiple Lens execution paths before producing an Engram, not limited to serial processing)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/engram-model.md` (F:5 — §7/§8 composition as Understanding Event not aggregation, no combinatorial explosion, single resulting engram (F:5.7); §9 perspective provenance vs identity vs contributors; §10 lens provenance Full/Partial/Unavailable; §12 attribution roles; §14 preservation modes and history retention; F:5.2 recursive understanding events)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 stewardship split)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (ontology summary — Understanding = Process; Engram = Persistent understanding trace)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/synaptic-model.md` (Synaptic relationship stewardship boundaries consumed by execution)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (distribution context for federated execution and mesh consistency)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (operational context for execution and provider layering)
    - ECOS-F ADR Authoring Commission — CAND-0124 Understanding Model (architect direction, 2026-11-11) — authorising commission; directs the ten required outcomes, immutable constraints from ADR-0121/ADR-0122 (identity pairings, composition-as-reuse, conflict model/execution split, exactly-one-perspective, reconstructability classes), explicit non-goals and AC-01…AC-10; the reviewed ECOS-F extraction package (ECOS-F-01…05) fulfils the analysis-package role for this commission
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0124 is promoted as ADR-0123,
accepting the continuing candidate/corpus offset. The optional-track
candidate CAND-0116 (Declaration, Storage and Execution Independence — not
yet drafted) retains no reserved corpus identifier and shall receive the
next available corpus identifier at the time of its ratification.

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on
2026-11-11 (Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion
Status: AUTHORISED as ADR-0123; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0124-understanding-model.md` per the
promotion authorisation. The single Minor quality-review finding (F-1,
Output Engram field ambiguity under Abort) was remediated during authoring
before review close; no promotion-time editorial applications of
architectural substance were outstanding.

This ADR refines ADR-0121 and ADR-0122, consumes ADR-0116 through
ADR-0120, and must not redefine assertion canonicality, Fact Status
ownership, relationship ownership, vocabulary semantics, preference
ownership, Engram identity or the storage contract. Successor ADRs
(CAND-0126, CAND-0130, CAND-0137, and concept-grade CAND-0143 and
CAND-0144) refine this ADR's Understanding model and must not redefine
the Understanding Event model, the Singular Attribution Rule, conflict
execution semantics or precedence, the determinism taxonomy, the event
lifecycle, or the candidate discipline without an explicit amendment to
this record. F6-OQ4 (replay outcome governance), F6-OQ1 detail (Reasoning
Goal schema and registry governance) and escalation policy are routed to
CAND-0126; no successor may assume their resolution. F6-OQ2's standard
strategy set, F6-FC1…FC8 and the ADR-0121 deferrals (F4-OQ4 Paradigm,
F4-FC4 Chord) remain deliberately deferred.

## Context

The foundation, meaning, storage and interpretation layers are ratified:

```text
ADR-0116   Knowledge Assertion Model    — what is known
ADR-0118   Relationship Model           — how knowledge connects
ADR-0119   Relationship Vocabulary      — what connections mean
ADR-0120   Relationship Storage         — how connections persist
ADR-0121   Perspective and Lens Model   — why and how understanding occurs
ADR-0122   Engram Model                 — what is understood
```

ADR-0121 ratifies the interpretive machinery and ADR-0122 ratifies its
output artefact. What the architecture still lacks is the execution
model between them:

```text
Understanding Event
    the construct that transforms
    knowledge and interpretation inputs
    into Engrams
```

The primary source is consistent on the core nature:

- **Understanding is a governable reasoning process (F:6.1).** It
  consumes Knowledge, Meaning and Context and applies Perspectives,
  Lenses and Reasoning Goals to derive interpretation, significance,
  explanation, prioritisation and synthesis. It never creates Knowledge.
- **The Understanding Event is the canonical execution construct.** It
  combines inputs, Perspective, Lens Chain, Reasoning Goal, Strategy and
  Provider, and produces Engrams and Understanding Candidates. It is an
  execution artefact, not a Registry Artefact.
- **Understanding proposes; owning systems decide (F:6.6).** Execution
  never directly mutates Lattice or Synaptic; all cross-layer effects
  are produced as candidates subject to acceptance by the owning
  subsystem.

What the source leaves unresolved — and what this ADR must decide — is
the execution semantics of the event: how lens chains and conflicts
execute, how composite perspective participation is attributed
(F5-OQ1), the determinism and replay contract, the event lifecycle, and
the disposition of the Understanding-side open questions (F6-OQ1…OQ4).

## Problem Statement

The Knowledge Fabric possesses ratified models for knowledge, meaning,
storage, interpretation configuration and the understanding artefact,
but no ratified answer to:

```text
How does understanding actually occur?

What is an Understanding Event
and what are its inputs, outputs and boundaries?

How do lens chains execute, in what order,
and with what conflict semantics?

How is understanding attributed when
multiple perspectives participate?

When is a replay valid and what must match?

How do Understanding Events begin, complete,
supersede and retire?

Who owns understanding execution, and where do
governance mechanics begin?
```

Until these are answered, ADR-0122's replay and version-recording
obligations have no execution source, CAND-0126 has no governance
control points to govern, and CAND-0130's Understanding Input contract
has no ratified consumer.

## Decision Drivers

```text
DD-1   Understanding is a process, not an
       artefact; the artefact form is the
       Engram (F:6.1, ontology summary)

DD-2   Understanding never creates Knowledge;
       it creates interpretation, significance,
       explanation, prioritisation, synthesis
       (F:6.1 principle)

DD-3   Every Understanding Event requires an
       explicit Reasoning Goal; different goals
       produce different outcomes from identical
       inputs (F:6.2)

DD-4   Lens ordering forms part of the
       deterministic definition of
       understanding (F:4.4)

DD-5   Composition is the only sanctioned reuse
       mechanism; structural perspective
       inheritance is not ratified (ADR-0121)

DD-6   Conflict model owned by ADR-0121;
       conflict execution owned by CAND-0124
       (ADR-0121 ownership split)

DD-7   Understanding may propose; owning
       systems decide — no direct mutation of
       Lattice or Synaptic (F:6.6)

DD-8   Determinism is a property of the
       Understanding Event, not the Engram
       (F:6.8)

DD-9   Replay execution is an Understanding
       concern; replay authorisation is a
       governance concern (ADR-0122 D8)

DD-10  F5-OQ1 (composite perspective
       attribution) is assigned to this ADR
       with the bar that inheritance-like
       resolutions are barred (ADR-0122 D3)

DD-11  Exactly-one-perspective when attributed,
       may-exist-without, Perspective
       Contributors as provenance, and the
       reconstructability/provenance classes
       must be consumed, not redefined
       (ADR-0122)

DD-12  Register grades: process boundary, goal
       requirement, provider distinction,
       candidate promotion, governance bounds,
       event determinism, human attribution and
       flow types are settled; Reasoning Goal
       and Strategy data models (F6-OQ1/OQ2),
       determinism taxonomy (F6-OQ3) and replay
       governance (F6-OQ4) are Open

DD-13  All Understanding-side open questions
       must be explicitly dispositioned, not
       silently resolved
```

## Options Considered

### OC-1 — Understanding As Artefact

Treat Understanding itself as a persisted artefact class alongside
Engrams.

Rejected: contradicts DD-1 and F:6.1. Understanding is the process that
produces artefacts; the artefact already exists as the ratified Engram
(ADR-0122). Modelling the process as an artefact would create a second
understanding-bearing artefact class and dilute the ratified
Engram identity. See AR-1.

### OC-2 — Understanding Event As Registry Artefact

Register Understanding Events as a fifth Registry Artefact class with
governed definitions.

Rejected: contradicts the source — an Understanding Event is an
execution artefact rather than a Registry Artefact (F:6 §16). Registry
Artefacts define reusable behaviour (Perspective, Lens, Reasoning Goal,
Understanding Strategy); events are singular executions of that
behaviour. Registering executions would conflate definition with
occurrence. See AR-2.

### OC-3 — Implicit Events

Treat understanding as an unrecorded capability — Engrams appear, with
provenance fields populated after the fact, but no first-class event
identity.

Rejected: starves DD-8, DD-9 and DD-11. ADR-0122's version-recording
obligations require an Understanding Event record on the Engram; without
first-class event identity and traceability, replay becomes impossible
and historical understanding unreconstructable. See AR-3.

### OC-4 — Multi-Engram Events

Allow a single Understanding Event to produce several Engrams
directly, particularly under Preserve-mode intentional divergence.

Rejected: contradicts F:5.7 (composition produces a single resulting
engram; no combinatorial explosion) and destabilises the event-to-engram
provenance line that ADR-0122's lineage model depends on. Intentional
divergence is realised through branched event lineages and the
resulting Engram's Conflict State, not through one event producing many
primary outputs. See AR-4.

### OC-5 — Provider-Owned Understanding Semantics

Delegate understanding semantics to the Understanding Provider — the
provider determines ordering, conflict handling and attribution.

Rejected: contradicts F:6.5 ("Understanding determines what reasoning
should occur; AI performs the reasoning") and DD-5/DD-6. Providers are
execution capabilities, not semantic owners; semantics must be
architecturally owned so that replay, attribution and conflict behaviour
do not vary by provider. See AR-5.

### OC-6 — Event-Centric Understanding Model (Selected)

Define the Understanding Event as the canonical execution construct —
an execution artefact with ratified inputs (including External Context
as a distinct concern), exactly one primary Engram output plus candidate
outputs, singular perspective attribution with contributor provenance,
lens-chain execution under constraint accumulation, ratified conflict
execution semantics, a determinism-and-replay contract carried on the
event, and an execution lifecycle — with registry governance, escalation
policy and replay authorisation routed to CAND-0126.

Selected: satisfies DD-1 through DD-13; consumes every ADR-0121/ADR-0122
obligation; leaves policy, registry governance and mechanics to their
owners.

## Decision

The authority-grade decisions of this ADR are recorded as ten
determinations.

### Determination 1 — Understanding Identity

Understanding is:

```text
Understanding
=
a governable
reasoning process
```

and, as an executable concern:

```text
Understanding
=
a capability of the
Lattice layer
```

Classification:

```text
Understanding is:
    a process
    a capability
    governable

Understanding is not:
    Knowledge
    Evidence
    a Relationship
    a Perspective
    a Lens
    an Engram
```

Understanding creates:

```text
Interpretation
Significance
Explanation
Prioritisation
Synthesis
```

and never creates:

```text
Knowledge
Facts
Assertions
Fact Status changes
```

The layering is exact:

```text
Perspective    =   Why understanding occurs
Lens           =   How understanding is shaped
Understanding  =   The process that occurs
Engram         =   What was understood
```

Grade: **Settled** (register: process boundary; F:6.1, F:6 §2, ontology
summary).

### Determination 2 — Understanding Event Model

The Understanding Event is the canonical execution construct:

```text
Understanding Event
=
the execution of Understanding
over recorded inputs, under
recorded interpretation configuration,
producing exactly one primary Engram
and, where applicable, candidate outputs
```

Rules:

```text
An Understanding Event is an
execution artefact, not a
Registry Artefact.

Inputs (all recorded):

    Knowledge Inputs
        Assertions
        Relationships
        Existing Engrams
        by reference (ADR-0122)

    External Context
        a distinct input class;
        supplemental information
        which assists understanding
        without becoming Knowledge;
        never automatically converted
        into Assertions

    Interpretation Configuration
        Perspective (the driving
        Perspective, or none)
        Lens Chain
        Reasoning Goal
        Understanding Strategy
        Understanding Provider

Outputs:

    exactly one primary Engram
    candidate outputs (Assertion,
    Relationship, Confidence
    Adjustment, Metadata,
    Classification Candidates)

Candidate discipline:

    Understanding may propose.
    Owning systems decide.

    Execution never directly
    mutates Lattice or Synaptic;
    every cross-layer effect is a
    candidate subject to
    acceptance, governance or
    rejection by the owning
    subsystem.
```

External Context deserves its own rule, ratified from F:6.4:

```text
Knowledge and Context are
separate concerns.

Context participates in
understanding without
becoming Knowledge.

A work of literature may support
an Understanding Event without
being decomposed into Assertions.
```

Traceability: the Event is the unit of provenance and replay — every
Engram produced by execution records its producing Event (ADR-0122
Determination 4), and every Event records the inputs and configuration
from which its Engram was derived. Recursive understanding is valid:
existing Engrams are legitimate inputs (F:5.2).

Grade: **Settled** (register: goal requirement, candidate promotion,
provider distinction; F:6 §4, §7, §10, §16).

### Determination 3 — Perspective and Lens Consumption

Execution consumes ADR-0121's interpretive machinery exactly:

```text
Lens Chain Execution

lenses execute in declared chain
order; ordering is significant and
forms part of the deterministic
definition of understanding

Composition Ordering

the declared order of a compound
lens governs the sequence in which
significance, vocabulary, thresholds
and relationship preferences apply

Composition Modes

Additive / Override / Merge /
Protected are consumed as ratified
governance controls over how a lens
may participate in a compound lens;
they bound execution but are not
redefined by it

Lens Governance Fields

inheritable / composable /
restricted / protected declarations
are consumed as execution
constraints; protected portions are
immutable during execution

Constraint Accumulation

lens execution is constraint
accumulation, not knowledge
filtering; knowledge remains stable
while interpretation evolves
```

Execution flows. F4-OQ2 is closed; the following flow types are
ratified as the execution flow model:

```text
Direct
Serial
Parallel
Federated
Engram Rehydration
Hybrid
```

Understanding is an accumulation process rather than a single
transformation: execution may traverse multiple lens execution paths
before producing the Engram (F:4.11). Flow type selection is an
Understanding Strategy concern (recorded on the Event for replay);
the semantic consequences of each flow type are identical — one primary
Engram, one attribution, one conflict record.

Preservation rule, consumed from ADR-0121's knowledge preservation
principle:

```text
A Lens must not remove Knowledge.

Execution may prioritise, weight,
rank, suppress, hide, promote or
deprioritise knowledge structures.

Assertions, Relationships and
Engrams remain available for future
Understanding operations.

Changing Perspectives never
requires Knowledge reconstruction.
```

Grade: **Settled** (register: flow types; ADR-0121 ratified semantics;
F:4.4, F:4.10, F:4.11).

### Determination 4 — Composite Perspective Attribution (F5-OQ1 Resolved)

ADR-0122 routes F5-OQ1 here with the bar that inheritance-like
resolutions are barred. Resolved as the **Singular Attribution Rule**:

```text
Every Understanding Event carries
exactly one driving Perspective —

the Perspective whose intent owns
the event —

or an explicit None.

Composite lens chains never create
composite perspective identity.
```

Mechanics:

```text
Attribution is resolved at the
Event level, by construction:

    Driving Perspective
        the single Perspective
        initiating and owning the
        event's intent; recorded as
        the resulting Engram's
        Perspective Identity

    Perspective Contributors
        every Perspective whose
        lenses or configurations
        participate in the event's
        lens chain, recorded as
        provenance on the resulting
        Engram

    None
        a valid driving state for
        events with no viewpoint
        (reference collections,
        accepted knowledge groups);
        contributors may still be
        recorded
```

Consequences, all consistent with ratified constraints:

```text
The resulting Engram satisfies
exactly-one-perspective when
attributed and may-exist-without
(ADR-0122) — attribution is
singular by construction, so no
engram ever carries two owners.

Contributors are provenance,
never ownership (ADR-0122) —
participating perspectives gain
no stewardship of the Engram.

Composition is the only reuse
mechanism; multi-perspective
participation is expressed by
composing lenses from multiple
perspectives into one chain under
one driving intent — never by
inheriting perspective structure
(ADR-0121).

Perspective Contributors are
distinct from Attribution roles:
contributors name perspectives;
attribution names responsible
actors (ADR-0122 Determination 5).
```

**F5-OQ1 is resolved.** No composite identity, no shared ownership, no
inheritance: one driving intent, many recorded contributors.

Grade: **Resolved** (routing owner per ADR-0122; constraints consumed
from ADR-0121/ADR-0122).

### Determination 5 — Conflict Execution

ADR-0121 owns the declarative conflict model; this ADR owns its
execution semantics. The five conflict classes (Vocabulary, Significance,
Threshold, Relationship Preference, Governance) execute through the six
ratified resolution modes:

```text
Override

the later lens in chain order
replaces the earlier lens's
conflicting behaviour;
execution continues with the
later configuration

Merge

behaviour is combined under the
conflict rules declared for the
field class; the resulting state
is deterministic for a given
chain and input

Preserve

both outcomes remain visible;
intentional divergence is
permitted and recorded;
suitable for competing
perspectives, governance
reviews and cognitive
dissonance analysis

Abort

execution stops; the event
completes without an Engram;
the conflict requires
intervention before re-execution

Escalate

understanding continues; the
conflict is recorded on the
event and on the resulting
Engram's Conflict State;
governance or human review
may be required

Least Privilege

the most restrictive
interpretation is selected
(for example, the higher
confidence threshold wins);
the expected default posture
for security, governance and
compliance scenarios
```

Execution order and precedence:

```text
Field-level resolution

conflicts are resolved within a
lens's configuration using the
lens's declared resolution modes,
in lens chain order

Composition-level precedence

where lens-level resolutions
themselves conflict, the compound
lens's declared composition mode
governs how they combine —
composition mode takes precedence
over field-level mode when both
apply to the same conflict

Chain order

all resolution is deterministic
given the recorded chain, its
ordering, the lenses' versions and
the declared modes
```

Governance conflicts execute under a strict rule:

```text
Protected lens portions are
immutable during execution.

A Governance-class conflict
(Composable versus Protected)
resolves only through Abort or
Escalate as declared by lens
governance; it can never resolve
by overriding the protection.

Protection is enforced by
execution, not negotiated by it.
```

Outcome production:

```text
Conflict outcomes are recorded —
on the Event's conflict record and,
where an Engram is produced, on the
Engram's Conflict State (ADR-0122
Determination 5).

Conflict execution never directly
alters Fact Status, Confidence,
Relationship Acceptance State or
Relationship semantics (ADR-0117,
ADR-0118, ADR-0121 knowledge
preservation principle).

Where divergence is intentional and
distinct understandings are required,
each understanding is produced by its
own event lineage (branched events),
never by one event emitting multiple
primary Engrams.
```

Escalation policy — who reviews, when, and with what authority — is
explicitly out of scope and routed to CAND-0126.

Grade: **Settled** for execution semantics (ADR-0121 modes and classes
consumed; F:4.10); **routed** for escalation policy (→ CAND-0126).

### Determination 6 — Understanding Event Structure

The Event carries the following representation responsibilities. This is
a responsibility-grade model: it defines what an Event must be able to
account for, not storage technology.

```text
Identity                  unique event identifier

Driving Perspective       the owning Perspective, or None,
                          with its version

Perspective Contributors  participating perspectives,
                          provenance only

Lens Chain                the applied lenses with the
                          version and declared position
                          of each, and the compound
                          composition mode where
                          applicable

Reasoning Goal            the goal and its version

Understanding Strategy    the strategy and its version

Understanding Provider    the provider and its relevant
                          versions (including underlying
                          model versions where applicable)

Input Knowledge           references to the Assertions,
                          Relationships and Engrams
                          consumed

External Context          references to the contextual
                          sources consumed — recorded as
                          context, never as Knowledge

Input State Reference     the knowledge-state reference
                          against which execution occurred

Conflict Record           conflicts encountered, classes,
                          modes applied and outcomes

Output Engram             reference to the primary
                          resulting Engram; absent
                          when the event completes
                          without one under Abort
                          (Determination 5, 8)

Candidate Outputs         references to candidates produced

Determinism Profile       the determinism profile under
                          which the event executed

Provenance                origin class of the event
                          (for example: System Initiated,
                          Human Initiated, Persona
                          Requested, Replay)

Attribution               responsible actors: Requested By,
                          Executed By, Reviewed By,
                          Approved By — every event should
                          be attributable

Replay Metadata           the record required to attempt
                          replay (Determination 7)

Lifecycle                 event lifecycle state
                          (Determination 8)

Metadata                  extension point
```

Registry relationships:

```text
Four Registry Artefact classes
participate in execution and are
consumed, not redefined:

    Perspective    (ADR-0121)
    Lens           (ADR-0121)
    Reasoning Goal (this ADR)
    Understanding Strategy (this ADR)

All inherit the standard Registry
model — identity, versioning,
governance, lifecycle, activation,
scope, lineage, ownership,
provenance, discovery.

Understanding Providers are not
Registry Artefacts. They are
execution capabilities, analogous to
AI Providers; understanding
determines what reasoning should
occur, providers perform it.
```

Human participation:

```text
System-initiated activities
    human review, human validation

Human-initiated activities
    human declaration, human
    override, human curation

Human and machine understanding are
complementary, and participation
remains attributable throughout
(F:6.10).
```

Grade: **Settled** for the event structure and the provider distinction
(register grades); **Provisional elevated** for the Reasoning Goal and
Understanding Strategy structures (register: F6-OQ1/OQ2 Open — see
Determination 10 disposition).

### Determination 7 — Determinism and Replay

Determinism is a property of the Understanding Event, recorded on the
Event so consumers know what a replay may guarantee. The candidate
determinism taxonomy is ratified as the working taxonomy:

```text
Strict
Deterministic
Stable
Probabilistic
Exploratory
```

The taxonomy may be extended only through formal amendment; no successor
may invent profiles outside it without one (F6-OQ3 dispositioned — see
Determination 10).

Replay is the reconstruction of an Understanding Event using its
recorded replay metadata and the recorded knowledge state. Replay
execution is owned by this ADR's model; replay authorisation is owned by
CAND-0126 (ADR-0122 Determination 8).

**Replay validity conditions.** A replay claim is valid only when the
recorded Event permits it:

```text
What must match for a faithful replay:

    the recorded knowledge state
    (or an explicitly declared
    equivalent state)

    the driving Perspective and its
    recorded version

    the Lens Chain — exact lenses,
    exact versions, exact ordering,
    exact declared modes

    the Reasoning Goal and version

    the Understanding Strategy and
    version

    the Understanding Provider and
    model versions where the
    determinism profile requires
    them

    the External Context references
    where context participated

What invalidates a replay claim:

    provenance states below Full
    where the event's determinism
    profile or the resulting Engram's
    reconstructability class demands
    Full (ADR-0122 Determination 4)

    drift between the current
    knowledge state and the recorded
    input state, unless the replay
    explicitly targets the recorded
    state

    unrecorded provider or model
    versions under profiles that
    require them

    silent gaps — provenance must
    never fail silently (ADR-0122)
```

Replay outcome classes are ratified:

```text
Same Engram
New Engram
Replacement Engram
Branched Engram
Updated Engram
```

Which outcome applies under which conditions is a governance decision
routed to CAND-0126 (F6-OQ4 dispositioned — see Determination 10). A
replay is never an in-place mutation of the original Event or Engram;
outcomes are new lineage events consistent with ADR-0122's evolution
rules.

Grade: **Settled** for requirements and validity conditions; **Provisional
elevated** for the determinism taxonomy (recorded elevation);
**routed** for replay outcome governance.

### Determination 8 — Understanding Event Lifecycle

Events possess a lifecycle distinct from, and coordinated with, the
Engram lifecycle (ADR-0122 Determination 6):

```text
Created      the event is defined; inputs and
             configuration are recorded

Executing    lens chain execution is in progress

Completed    the event produced its primary Engram
             (or completed without one under
             Abort); the record is complete and
             immutable as a historical record

Failed       execution could not complete; the
             failure and its point are recorded

Superseded   a later event lineage replaces this
             event's standing as the current
             understanding of its subject; the
             superseded event remains a valid
             lineage source

Archived     the event record is retained but no
             longer active

Retired      terminal historical state
```

Rules:

```text
A Completed event record is immutable
as history; corrections occur through
new events, never by editing the
record — consistent with ADR-0122's
historical-integrity principle.

Engram evolution is event-driven:
every engram evolution, including
rebuild, occurs through a new
Understanding Event whose lineage
records its predecessor
(Evolved From / Reconstructed From).

Rebuild participation: an Engram
marked Rebuild Eligible (ADR-0122)
is re-understood by a new Event
referencing the original event in
its lineage; the original event and
engram are preserved.

Replay produces outcomes through
the same lifecycle — a replay is an
Event with provenance class Replay,
not an edit of the replayed event.

Supersession of an Event never
mutates its resulting Engram's
source knowledge, and never
mutates Assertions or Relationships
(ADR-0118, ADR-0122).
```

Grade: **Provisional elevated** — the register does not grade the event
lifecycle set; it is ratified at responsibility grade with the elevation
recorded, amendable by formal process, consistent with the ADR-0122
lifecycle precedent.

### Determination 9 — Governance and Ownership Boundaries

Understanding stewardship belongs to the Understanding layer, operating
at the Lattice layer:

```text
Lattice      owns Knowledge
Synaptic     owns Meaning Between Knowledge
RegistryHub  owns canonical definitions
Governance   determines acceptance

The Understanding layer owns
the execution of understanding —
never the knowledge it consumes,
never the meaning it interprets,
never the acceptance of its
candidates.
```

Event ownership is provenance, not authority:

```text
Creator / Understanding Engine /
Collection / Lattice roles are
attribution records (ADR-0122
Determination 5), not stewardship
grants.
```

Governance control points. Understanding is governable for consistency,
replayability, auditability, safety and trust (F:6 §11). This ADR
ratifies the control points; CAND-0126 owns the policy over them:

```text
Control points owned here
(the places governance acts):

    permitted Perspectives
    permitted Lens Chains
    permitted Providers
    permitted Reasoning Goals
    permitted Strategies
    confidence thresholds
    authority requirements
    replay authorisation
    escalation routing

Policy ownership routed to
CAND-0126:

    which perspectives, chains,
    providers, goals and strategies
    are permitted, for whom, and
    under what authority

    replay outcome governance
    (F6-OQ4)

    escalation policy (F:4.10
    Escalate mode routing)

    registry governance for the
    Reasoning Goal and Understanding
    Strategy artefact classes
    (F6-OQ1 schema/governance)
```

Layer discipline:

```text
Understanding operates at the
Lattice layer. Personas and Scenas
operate above it: they may consume
Engrams, query Assertions, traverse
Relationships and trigger
Understanding Events — but
understanding creates understanding,
personas act upon it. Personas and
Scenas are consumers, never owners,
of the Understanding model.
```

Grade: **Settled** (register: governance bounds, human attribution;
F:6 §11, §16).

### Determination 10 — Successor Consumption Map and Open-Question Dispositions

CAND-0124 provides the following authoring contracts.

```text
CAND-0126   Governance Stewardship Model

owns policy over all ratified
control points (Determination 9):
permitted perspectives, chains,
providers, goals, strategies,
thresholds, authority requirements;
replay authorisation and outcome
governance (F6-OQ4); escalation
policy; registry governance for the
Reasoning Goal and Understanding
Strategy classes (F6-OQ1
schema/governance detail); consumes
the candidate discipline —
Understanding proposes, Governance
accepts

CAND-0130   Discovery Model

consumes the Understanding Input
contract: Discovery Tree, Current
Activation State, Candidate Set,
Perspectives, Lens Chain, Reasoning
Goal, Understanding Strategy —
understanding consumes discovery
outputs rather than performing
discovery; the Discovery Goal versus
Understanding Goal relationship
(F9-OQ1) remains owned by CAND-0130

CAND-0137   Mesh Re-Evaluation and
            Contradiction

consumes conflict execution records
and Engram Conflict State; engram-level
contradiction remains distinct from
Relationship Contradiction (ADR-0118)
and Assertion Conflict; mesh
re-evaluation may trigger new
Understanding Events (re-evaluation is
event-driven) but never mutates
Assertions, Relationships or Engram
source knowledge directly

CAND-0143   Persistence and Recovery
            (concept-grade)

consumes the Event structure and
lifecycle as ratified classes; owns
event record persistence mechanics

CAND-0144   Operational Durability
            (concept-grade)

consumes the Completed-record
immutability rule and replay metadata
requirements; owns snapshot and
durability mechanics
```

**Open-question dispositions.** All Understanding-side open questions are
explicitly dispositioned:

```text
F5-OQ1   Composite perspective attribution
         RESOLVED — Singular Attribution Rule
         (Determination 4). One driving
         Perspective or None; contributors are
         provenance; composition is the only
         reuse mechanism; no inheritance.

F6-OQ1   Reasoning Goal data model
         PARTIALLY RESOLVED AT RESPONSIBILITY
         GRADE — existence, purpose and the
         candidate structure (Id, Name, Version,
         Description, Purpose, Prompt Preamble,
         Expected Outcome, Input/Output
         Constraints, Governance, Scope,
         Lifecycle, Metadata) are ratified at
         responsibility grade with the elevation
         recorded; the complete schema and
         registry governance model is routed to
         CAND-0126. No silent resolution.

F6-OQ2   Understanding Strategy semantics
         PARTIALLY RESOLVED AT RESPONSIBILITY
         GRADE — the Goal/What versus
         Strategy/How distinction, the candidate
         structure (Reasoning Style, Determinism
         Profile, Confidence Behaviour, Conflict
         Behaviour, Escalation Behaviour, Replay
         Behaviour, Governance, Scope, Lifecycle,
         Metadata) and the flow-type binding are
         ratified at responsibility grade with
         the elevation recorded; the standard
         strategy set remains deliberately
         undefined and deferred (F6-FC1 future
         concern). No successor may assume a
         standard strategy exists.

F6-OQ3   Determinism taxonomy
         RESOLVED AS WORKING TAXONOMY — the five
         profiles (Strict, Deterministic, Stable,
         Probabilistic, Exploratory) are ratified
         as the working taxonomy at
         responsibility grade with the elevation
         recorded; extension requires formal
         amendment. Replay validity conditions
         are profile-sensitive by rule
         (Determination 7).

F6-OQ4   Replay governance
         ROUTED — replay outcome governance
         (which of Same/New/Replacement/Branched/
         Updated applies under which conditions)
         is routed to CAND-0126, consistent with
         ADR-0122's replay-authorisation routing.
         The outcome classes themselves are
         ratified here. No silent resolution.
```

Future concerns F6-FC1…FC8 (Reasoning Goal standard library, provider
framework, human understanding workflows, replay infrastructure,
cross-mesh understanding, understanding security boundaries, cost
optimisation, persona/scena integration) remain recorded, unowned and
undefined; no successor assumptions are permitted.

Grade: **Settled** as a consumption map and disposition record.

## Non-Goals

This ADR does not define:

```text
Fact Status
Knowledge Governance
Knowledge Legitimacy

Owned by ADR-0117.
```

```text
Relationship Semantics
Relationship Vocabulary
Relationship Storage

Owned by ADR-0118, ADR-0119, ADR-0120.
```

```text
Perspective Definition
Lens Definition
Conflict Model Declaration
Engram Definition
Engram Acceptance State

Owned by ADR-0121, ADR-0122 —
consumed, never redefined.
```

```text
Governance Workflow
RBAC
Escalation Policy
Acceptance Mechanics
Replay Authorisation
Replay Outcome Governance
Registry Governance for Goals
and Strategies

Owned by CAND-0126.
```

```text
Discovery Algorithms
Classification Algorithms
Discovery Execution

Owned by CAND-0130.
```

```text
Runtime Platforms
Execution Engines
Databases
Programming Models
Physical Technologies

Implementation remains out of scope.
```

```text
Paradigm
Chord Representation

Deliberately deferred by ADR-0121
(F4-OQ4, F4-FC4). No successor may
assume either.
```

Future concerns F6-FC1…FC8 remain recorded with no owner and no
successor assumptions permitted.

## Consequences

### Benefits

```text
The Understanding layer is complete
in both halves:

    what is understood  → ADR-0122
    how understanding
    occurs              → this ADR

ADR-0122's version-recording and
replay obligations now have a
ratified execution source: the
Understanding Event record is the
thing Engrams cite.

F5-OQ1 is closed with a rule that
makes the ADR-0122 exactly-one-
perspective constraint hold by
construction — attribution is
singular because events are
singular, not because engrams are
forbidden from having two owners.

Conflict execution is deterministic
and auditable: chain order, declared
modes and composition precedence
make every conflict outcome
re-derivable, while knowledge
preservation holds by construction.

CAND-0126 receives named control
points to govern instead of an
unbounded surface; CAND-0130's
Understanding Input contract now has
a ratified consumer.

The candidate discipline ("may
propose; owning systems decide")
gives Lattice, Synaptic and
Governance a single, uniform
promotion interface from execution.
```

### Costs

```text
Every execution must populate a wide
event record — inputs, configuration
versions, conflict records, replay
metadata — including for exploratory
and probabilistic profiles where
guarantees are weaker.

Replay validity is conditional and
profile-sensitive: consumers must
check determinism profiles and
provenance states before trusting a
replay claim; silent gaps are
prohibited but must be actively
represented.

Two new Registry Artefact classes
(Reasoning Goal, Understanding
Strategy) enter the registry's
governance surface before their
governance model is authored
(routed to CAND-0126).

Event lifecycle states are elevated
from an ungraded register position;
successors must treat them as
authoritative but may request formal
amendment if execution reveals gaps.
```

### Trade-offs

```text
One-primary-Engram-per-event is
strict (OC-4 rejected): intentional
divergence costs an extra event
lineage per divergent understanding,
buying an unambiguous event-to-engram
provenance line.

Providers are deliberately
semantically powerless: execution
flexibility is traded for provider-
independent semantics, so replay and
attribution do not vary by provider.

Replay outcomes are ratified as
classes but their selection policy is
routed: this ADR stays clean at the
cost of one known dependency on
CAND-0126.
```

## Risks

```text
R-1   Successor assumption leakage —
      successors may assume the standard
      strategy set exists (F6-OQ2 deferred),
      or replay outcome policy is settled
      (F6-OQ4 routed). Mitigation: both are
      explicitly dispositioned in
      Determination 10 with named owners and
      recorded in Follow-On Considerations.

R-2   Event record weight — mandatory
      replay metadata on every event may
      discourage lightweight exploratory
      understanding. Mitigation: the
      determinism profile governs what must
      be recorded (Determination 7); partial
      provenance is permitted where
      reconstructability is not claimed
      (ADR-0122), and must be explicit.

R-3   Conflict-mode misconfiguration —
      declared modes interact across field,
      composition and chain levels; a
      mis-declared compound lens could
      produce surprising but still
      deterministic outcomes. Mitigation:
      precedence is explicitly ordered
      (Determination 5); protection is
      execution-enforced; misconfiguration
      is a lens-authoring concern under
      ADR-0121 governance, not an execution
      defect.

R-4   Attribution drift — contributor lists
      could be read as ownership over time.
      Mitigation: the contributor/owner
      distinction is restated in
      Determinations 4 and 6; ADR-0122's
      provenance-not-ownership rule is
      consumed verbatim.

R-5   Lifecycle-set insufficiency — the
      event lifecycle set is elevated from
      an ungraded position; an execution
      path may require a state not listed.
      Mitigation: the elevation is recorded
      as amendable-by-formal-process, not
      silently canonical (Determination 8,
      mirroring the ADR-0122 precedent).
```

## Alternatives Rejected

### AR-1 — Understanding As Artefact

Rejected because the artefact form of understanding already exists and is
ratified: the Engram (ADR-0122). Modelling the process as a second
artefact class would create competing understanding-bearing artefacts,
blur the ratified `Understanding = Process` layering (ontology summary:
Understanding = Process, Engram = persistent understanding trace), and
force every Engram question to be re-litigated against a twin concept.

### AR-2 — Understanding Event As Registry Artefact

Rejected because definition and occurrence are distinct registry
concerns. Registry Artefacts define reusable, governable behaviour —
Perspective, Lens, Reasoning Goal, Understanding Strategy. Events are
singular executions of that behaviour; registering them would subject
every execution to definition-governance (versioning, activation, scope)
that only applies meaningfully to definitions, and would make replay
lineage a registry-mutation problem.

### AR-3 — Implicit Events

Rejected because ADR-0122's version-recording obligations
(Determination 4 there) name the Understanding Event record as the
replay source. Without first-class event identity, inputs and
configuration records, replay claims could never be validated, partial
provenance could never be explicitly marked, and historical
understanding reconstruction — the ADR-0122 historical-reproducibility
requirement — would fail by design.

### AR-4 — Multi-Engram Events

Rejected because the event-to-engram provenance line must be
unambiguous for lineage, replay and conflict recording to work. F:5.7
ratifies a single resulting engram per composition event; allowing
multi-engram events would fork attribution (which engram carries the
driving perspective?), fork conflict records, and complicate supersession.
Intentional divergence under Preserve mode is fully supported through
branched event lineages and Engram Conflict State — divergence is a
modelled condition, not a multi-output event.

### AR-5 — Provider-Owned Understanding Semantics

Rejected because "Understanding determines what reasoning should occur;
AI performs the reasoning" (F:6.5) is a stewardship boundary, not an
implementation hint. Provider-owned semantics would make ordering,
conflict handling and attribution vary by provider, breaking replay
validity conditions (Determination 7), the determinism contract and the
singular attribution rule. Providers are recorded execution
capabilities; semantics are architecturally owned here.

## Follow-On Considerations

```text
F-1   CAND-0126 (Governance Stewardship Model)
      must own policy over all ratified control
      points, resolve F6-OQ4 (replay outcome
      governance) and the F6-OQ1 schema/
      governance detail, define escalation
      policy, and author the registry
      governance model for the Reasoning Goal
      and Understanding Strategy classes.

F-2   CAND-0130 (Discovery Model) authors
      discovery behaviour against the
      Understanding Input contract; the
      F9-OQ1 goal-relationship question
      remains owned there.

F-3   CAND-0137 (Mesh Re-Evaluation) consumes
      conflict execution records and Engram
      Conflict State; re-evaluation is
      event-driven.

F-4   The operational track (CAND-0143/
      CAND-0144, concept-grade) owns event
      record persistence, snapshot and
      durability mechanics against the
      ratified structure and immutability
      rules.

F-5   On ratification, this candidate is
      promoted as ADR-0123 under the
      established ratification-order
      numbering policy, following the
      ADR-0116…ADR-0122 promotion pattern.

F-6   F6-FC1…FC8 remain recorded future
      concerns with no owner and no
      successor assumptions permitted.

F-7   F4-OQ4 (Paradigm) and F4-FC4 (Chord
      representation) remain deferred per
      ADR-0121; no successor assumptions.

F-8   Quality review follows immediately under
      the established ECOS-F method
      (Q-01…Q-10, DR-01, AP-01…AP-10); no
      readiness determination is performed
      under this commission.
```

---

## Authority Reconciliation Annotations

*Appended under ECOS-F ACA-09 (ADR Reconciliation, Understanding Output
Doctrine & Artefact Authority Determination), dispositions D-2 and D-9,
executing ACA-08 conditions AC-08-1 and AC-08-4 (conflict ADR-C02).
Addendum-only: the body of this ADR above is preserved unaltered as
historical record. Where an annotation below conflicts with the body,
the annotation prevails for the scoped clauses only; all other
Determinations retain full authority.*

### ACA-09 D-2 — Supersedence Annotation: Event-To-Engram Output Model (ADR-C02, Critical)

**Superseded clauses.** The output-model guarantee of Determination 2 —
Understanding Event Model, specifically:

```text
body lines 377–378:  "producing exactly one primary Engram"
body lines 412–418:  Outputs — "exactly one primary Engram"
```

and the output-semantics of the Determination 6 "Output Engram" field
(body lines 806–810: "reference to the primary resulting Engram"), in
sofar as it encodes a guaranteed single primary Engram output of the
Event.

**Superseding authority.** ACA-09 D-2; ACA-07 D-5 (via ontology
Addendum C C-R1); IA-05 §2.2 (Understanding Event), §13 (Engram
Construction), §14 (Understanding Result Is Not Engram), §15 (Multi-
Result Understanding).

**Authoritative position.** An Understanding Event does not guarantee
production of an Engram. An Understanding Event produces:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

Engram Construction is a separate, subsequent stage consuming
Understanding Results (together with the Understanding Event, source
knowledge, Perspective and Lens information) and producing Engram
Candidates subject to governance:

```text
Understanding Event
    ↓
Results / Candidates / Signals
    ↓
Engram Construction
    ↓
Zero To Many Engrams
```

An Understanding Event may therefore produce **No Engram, One Engram,
or Many Engrams** through subsequent Engram Construction. A single
Engram may also be constructed from multiple Understanding Results
(IA-05 §15).

**Re-basing of the Determination 6 "Output Engram" field.** The field
retains its role as an Event-record representation responsibility, but
its semantics are re-based: it records an optional reference into Engram
Construction lineage for the Engram(s) derived from this Event's
Understanding Results (zero..many), and is not a guaranteed primary
output of the Event itself.

**Retained authority.** Per ACA-09 D-2, this ADR retains full authority
for:

```text
Determinism        (Determination on determinism profiles)
Provenance         (origin classes, provenance recording)
Attribution        (Requested By / Executed By / Reviewed By /
                    Approved By)
Event Identity     (unique event identifier, D6)
Event Lineage      (input state reference, replay metadata,
                    lineage recording)
Conflict Behaviour (conflict record, classes, modes, outcomes;
                    D5 execution semantics)
```

and additionally for the process boundary (D1), External Context rules,
Engram rehydration flow (D3), replay (D7) and event lifecycle states
(D8), none of which are touched by this annotation.

### Provenance

```text
Executed:      2026-11-18
Authority:     ECOS-F ACA-09 D-2, D-9
Review basis:  ACA-08 execution record (O2 ADR-C02; O4 supersedence
               register; AC-08-1)
Mutation type: Addendum annotation only; zero body-text changes
```
