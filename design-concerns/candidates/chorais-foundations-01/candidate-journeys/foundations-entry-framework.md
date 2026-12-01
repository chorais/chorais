# E — Documentation entry framework

Status: Candidate interview synthesis; subject review pending.
Basis: [CHF-R002](../interview-sessions/responses/chf-r002.md) and
[CHF-R009](../interview-sessions/responses/chf-r009.md).
This is an explanatory route, not a site design or generated documentation corpus.

## First contact: purpose, not a technology list

Start with:

1. Chorais as a platform.
2. Intelligence organised through governed participation.
3. Governance as intrinsic.

Do not require a reader to learn Chord, runtime internals, Cognition,
Registry, Federation or Fugue before understanding why Chorais exists.
Introduce Chord/Runtime/Cognition immediately after that foundation to explain
how the ideas are realised. Importance in architecture does not determine
order of introduction.

## Default ladder

| Subject-proposed level | Reader's question | Concepts |
|---|---|---|
| 1 — Why Chorais exists | What purpose and organising premise does it have? | Platform, coordinated intelligence, governance |
| 2 — How it works | How are collaboration, execution and reasoning expressed? | Chord, Runtime, Cognition |
| 3 — How it coordinates | How does participation become understandable and usable? | Registry, Discovery, Resolution, Selection, Identity |
| 4 — How it scales | How do continuity and independent domains interact? | Federation, Memory, Boundaries, Replay |
| 5 — How it evolves | How is programme reasoning and change preserved? | Fugue, Programme Records, Working State, governance process |

The level-3 list retains the interview's reading-group membership, **not an
execution sequence**. Level 4 does not make memory or boundaries relevant only
to scaling. Governance is intrinsic from first contact, not postponed until
level 5. This ladder is a default explanation, not a mandatory prerequisite
chain or canonical architectural taxonomy.

## Audience routes override depth order, not meaning

Use the [eight-audience matrix](../candidate-audiences/foundations-audience-translation.md)
for introductory/intermediate/advanced placement. Administrators may need
identity and scope-qualified replay early; architects may enter through engine
boundaries; managers through governance scopes and Fugue. Each specialised
entrance carries the same purpose-level foundation.

Use the same hypothetical provider-adoption scenario throughout. Change the
question asked of it, not the facts of the scenario or concept meanings.
Link deeper material rather than forcing every audience through one
developer-oriented route.

## Defer technical internals until they have explanatory context

Scena, EffectiveIR, selection mechanics, frozen identity details, memory
boundaries and envelopes should not carry the first-contact explanation.
Their deferral is pedagogical, not a statement that they are optional at runtime.

For a later developer pipeline explanation, F01 records parsing source to AST,
building IR and EffectiveIR, materialising scena structures, and constructing
runtime context for execution. F03 separately lists CLI adapter stages. Do not
merge those two views into one invented ordering.

## Review checklist

- Does the route explain purpose before names?
- Do all eight entrances preserve the same meanings?
- Are Host, Boundary and Engine responsibilities still distinct?
- Are registry-family orderings and replay senses scope-qualified?
- Are memory privacy, continuity and mediated sharing preserved?
- Are runtime, architectural and programme governance separated?
- Are unknown recurrence, capability, historical and comprehension claims
  still labelled honestly?

The [boundary register](../candidate-concepts/foundations-boundary-register.md)
provides the anti-collapse checks. Reader validation and public generation
remain separate, unperformed activities.
