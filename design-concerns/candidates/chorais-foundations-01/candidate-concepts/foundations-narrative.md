# A — Chorais foundations narrative

Status: Candidate interview synthesis; subject review pending.
Commission: CHORAIS-FOUNDATIONS-01.
This is explanatory material, not a definition act, published documentation,
an ADR amendment or implementation validation.

## Purpose before components

The interview's preferred one-sentence introduction is:

> Chorais is a governance-first platform for coordinating intelligence,
> execution and decision-making across people, AI systems, tools and knowledge
> sources.

The first explanation needs three ideas: Chorais is a platform; intelligence
is organised through interaction between participants rather than assumed to
reside in one participant; and governance is intrinsic to that interaction.
These are the subject's explanatory foundation and design premise, not a
claim that multi-participant reasoning necessarily produces better results.

Model capability and organisational capability are different concerns.
Increasing reasoning capability does not, by itself, establish identity,
authority, accountability, coordination or traceability. The candidate account
places these system concerns at the centre of Chorais.

Sources: [CHF-R001](../interview-sessions/responses/chf-r001.md),
[CHF-R002](../interview-sessions/responses/chf-r002.md).

## How the ideas become work

Chord describes behaviour and collaboration. Runtime executes work. Cognition
provides reasoning-oriented capability, including the subject's account of
persona-driven perspectives and deliberation. None alone names the platform.
These are cooperating concerns, not a Chord/Runtime/Cognition containment stack.

The broader estate also has peer roots for Sutarti's distributed runtime,
Ensemble's orchestration and Presence's operator experience. The foundational
introduction is not an exhaustive component catalogue.

Existing onboarding calls Chorais an execution platform; the codebase guide
also uses execution-engine language while describing six peer roots. The
interview proposes platform-first explanation with narrower uses qualified by
scope. It does not replace those source descriptions.

Sources: [CHF-R001](../interview-sessions/responses/chf-r001.md),
[CHF-R003](../interview-sessions/responses/chf-r003.md), F01-F06 in
[the source register](../candidate-interviews/foundations.json).

## Capability does not become authority

The clarified explanation is:

- Host decides within Host-owned authority.
- Boundary translates and validates the crossing.
- Engine performs the permitted capability work.

The work moves; authority ownership does not. Boundary-local validation is
not ownership of policy or admission decisions. The original boundary-as-
conductor metaphor and engine-receives-authority wording were explicitly
revised, not silently adopted.

Federation addresses a different concern: interaction across independent
authority domains. It is not defined by machine count, clustering or network
topology, and does not transfer authority, ownership or trust. Engine
integration and federation both preserve responsibilities, but one is not
simply a larger instance of the other.

Sources: [CHF-R004](../interview-sessions/responses/chf-r004.md), F06/F12.

## Making participation understandable

Registry is a governed logical surface, not synonymous with a store or
RegistryHub implementation. Identity supports stable reference without
conferring authority. Discovery contributes candidates; selection chooses;
resolution makes a reference usable under its governing authority/regime.
Usability is not guaranteed: the recorded model includes validation and
loud, typed failure.

Selection consuming candidate sets, resolution consuming selection outcomes
and admission following resolution are source-backed stage relationships.
They do not turn every process-level use of "resolution" into one universal
pipeline. Identity applies throughout rather than naming a final stage.

Freeze records a choice. Selection-equivalence replay re-derives a decision
from recorded inputs and compares it with the frozen outcome. Recorded-
artefact replay validates evidence without re-delegating capability. Restart
concerns continuation from known state. These operations are not synonyms.
The restart illustrations are not certification of arbitrary recovery support.

Sources: [CHF-R005](../interview-sessions/responses/chf-r005.md),
[CHF-R006](../interview-sessions/responses/chf-r006.md), F07-F10/F17.

## Memory is more than storage

Execution Memory is private working state bound to an execution. Provider
Memory is the context-free, sanctioned surface for cross-execution sharing.
The first-class Memory Boundary mediates promotion, persistence, restoration,
attribution and identity carriage/translation; it is owned by neither layer.

Information does not become shared merely because it was considered during
an execution. A promoted artefact can carry provenance into another context
without exposing all execution-private state. Sharing does not establish truth
or universal access. Execution privacy does not prohibit governed persistence
through Provider Memory.

Sources: [CHF-R007](../interview-sessions/responses/chf-r007.md), F11.

## Governance and programme evolution

Runtime governance asks what may happen in an execution. Architectural
governance concerns structure and responsibilities. Programme governance
concerns change, evidence, review and decisions. Acceptance, architectural
doctrine and runtime permission do not automatically establish one another.

Fugue is the methodology supporting programme evolution and preserving its
reasoning, records and evidence. It is not the runtime, architecture itself
or an authority owner. Working state and programme records have different
record roles; current-state authority and historical-record authority must
be read in their recorded scopes. Reviews prepare evidence; recorded
authority decisions remain distinct.

Sources: [CHF-R008](../interview-sessions/responses/chf-r008.md), F14/F15/F18.

## One foundation, different entrances

The audience strategy changes the route, not the meaning. The
[audience matrix](../candidate-audiences/foundations-audience-translation.md)
uses one hypothetical provider-adoption evaluation viewed through eight
different questions. It is not a demonstrated workflow, reader study or
business-value claim.

The [boundary register](foundations-boundary-register.md) documents distinctions
and bounded known instances. No recurring audience misunderstanding has been
established. Historical LiquidGold origins remain interview-sourced;
portability remains long-term framing rather than verified current support.

Sources: [CHF-R009](../interview-sessions/responses/chf-r009.md),
[CHF-R010](../interview-sessions/responses/chf-r010.md).
