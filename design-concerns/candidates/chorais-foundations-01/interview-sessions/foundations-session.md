# CHORAIS-FOUNDATIONS-01 — Foundations interview session

Date: 2026-11-30
State: Interview captured; A-E candidate material awaiting subject review
Current question: None; all ten top-level questions addressed
Interview subject: Commissioning user; no further role/authority inferred.

## Captured context

The commission requests explanatory coherence for Chorais, not a single-concept
semantic closure. It distinguishes this interview from Lattice's TOP, TEN and
SIG and supplies six explanatory concept families plus CHF-01 through CHF-10.
This is scope/context, not captured substantive answers.

## CHF-01 — What is Chorais?

### Question prepared

For a new reader, what should the name Chorais refer to first, and how should
we qualify its narrower use for the execution engine and its separate use
for the development programme?

### Known evidence

- F01: onboarding names Chorais a deterministic, governance-first execution platform.
- F02: codebase guide describes both an execution engine and a platform with
  six peer implementation roots.
- F03/F04/F05: language, core runtime and Cognition have separate descriptions.
- F14: Fugue describes how the Chorais programme is conducted.

### Evidence gaps and authority notes

At question preparation, the sources supplied several scopes but no interview
response established the preferred lead explanation. Coexisting descriptions are not automatically
contradictory. Clarification must not redefine ADR concepts, infer support or
conformance, or collapse the platform into Lattice or its core runtime.

### Answer

[CHF-R001 — full captured response](responses/chf-r001.md).

State: Answered for the requested explanatory purpose.
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown; no numeric confidence supplied.
Authority effect: None.

The subject introduces Chorais as a governance-first platform for orchestrating
cognition, execution and coordination across diverse participants. The platform
comes before its component, runtime, language or programme lenses.
Model capability and organisational capability are distinguished.
Chord describes collaboration, runtime executes, Cognition supports
perspective-driven reasoning, and registry/identity/federation help make
participation understandable. Governance is intrinsic, not merely external
compliance. Fugue preserves the reasoning and records of programme evolution;
it is not runtime, architecture or authority.

This is a summary of the response, not a substitute definition or a record
that these capabilities are currently validated.

### Clarification

None captured.

### Outstanding issues

No remaining clarification is required for the platform-first lead framing.
The historical founding account remains interview-source context.
Long-term portable orchestration is not recorded as present support.
Anticipated reader confusions are explanatory risks, not observations of
repeated reader behaviour. Trust and replay language is not an unlimited
operational guarantee.

### Readiness impact

Foundation narrative, identity scope and documentation entry framework.

## Subsequent questions

CHF-R001 also informs CHF-02/03/04/06/07/09/10. CHF-07's introductory role is
Answered without needing a duplicate question. CHF-02/03/04/06/09/10 are
Partially Answered; CHF-05/08 remain Unresolved.
See [the research register](../candidate-interviews/foundations.json).

## CHF-02 — Smallest useful explanation

### Question prepared

Which ideas are essential to the smallest useful introduction, and which
named concepts can be deferred without distorting Chorais?

### Known evidence and previous response

F01/F03 provide existing language/pipeline introductions; F04/F05/F13 separate
runtime, cognition and governance roles. F16 records audience translation
limits. CHF-R001 now supplies the platform-first purpose and a candidate
foundation paragraph, but that paragraph names more than the five concepts
in the commissioned minimal set.

### Evidence gap and authority notes

The remaining issue is explanatory sufficiency and prerequisite selection,
not rewriting meanings. No universal dependency or execution order follows
from the preferred reading order.

### Answer

Initially Partially Answered by CHF-R001; now Answered by
[CHF-R002 — full captured response](responses/chf-r002.md).

Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. Authority effect: None.

The subject challenges the five-component minimum. First contact should explain
the platform, intelligence as coordinated rather than isolated participation,
and intrinsic governance. Chord, runtime and cognition follow as the next
explanatory step. Registry, federation, Fugue and detailed execution concepts
may be deferred.

### Clarification

The subject distinguishes architectural fundamentality from what prevents a
reader misunderstanding the platform. This refines, rather than discards,
CHF-R001's longer introductory paragraph.

### Outstanding issues

None for the minimum itself. Historical LiquidGold references retain
interview-source status. Audience-specific routes remain with CHF-08.

### Readiness impact

Smallest foundation narrative and documentation entry framework, with possible
contributions to CHF-10's navigation levels.

## CHF-10 — Cross-question answer from CHF-R002

State: Answered for candidate documentation navigation.
Source, subject and confidence: As recorded for CHF-R002 above.

The subject proposes a five-level ladder:

1. Why Chorais exists: platform, governed intelligence, governance.
2. How it works: Chord, runtime, cognition.
3. How it coordinates: registry, discovery, resolution, selection, identity.
4. How it scales: federation, memory, boundaries, replay.
5. How it evolves: Fugue, programme records, working state, governance process.

This is a candidate explanatory hierarchy, not execution order, a required
universal route or a new architectural taxonomy. In particular, level 3's
list order is not a resolution lifecycle; level 4 does not make memory relevant
only to scaling. No graph edges are established by chapter co-location alone.

Readiness impact: Documentation entry framework and concept navigation.
Outstanding issue: Audience-specific routes are addressed separately by CHF-08.

## CHF-03 — Runtime versus platform

### Question prepared

How should a reader understand the collaboration and boundaries among Chord,
Runtime, Cognition, Engine Boundaries and Federation?

### Known evidence and previous responses

CHF-R001 supplies language, execution and reasoning roles. CHF-R002 places
these after the purpose-level introduction. F06 distinguishes Host authority,
Boundary translation and Engine capability. F12 locates federation across
independent authority domains, rather than equating it with distributed
execution or deployment topology.

### Evidence gap and authority notes

The remaining need is an intuitive collaboration/boundary explanation,
especially Engine Boundary and Federation. Existing responsibility distinctions
are evidence, not a claim that each names a separate deployable component.

### Answer

Partially Answered by CHF-R001 and
[CHF-R003 — full captured response](responses/chf-r003.md).

Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. Authority effect: None.

R003 rejects a Chord/Runtime/Cognition/Federation containment stack in favour
of cooperating concerns. It explains Host authority, Boundary translation
and Engine capability, then distinguishes Federation as cooperation between
independently authoritative domains rather than a machine topology.
An ADR review and orchestral metaphor illustrate the account; neither is an
observed implementation case.

### Clarification

Pending: R003 calls the boundary an admissibility layer/conductor and says the
engine receives authority through controlled delegation, while also reserving
authority to the host. This needs explicit reconciliation rather than silently
editing the response.

Source check: ADR-0093 Decision sections 1-3 reserve authority, governance
and admission gating to the Host; Boundary owns translation and boundary-local
validation, not governance, execution or orchestration. ADR-0155 D-1 confirms
the federation account, with declared state exchanged on consultation. These
checks do not validate implementation.

### Outstanding issues

Whether the intended explanation is that Host decides authorisation and
admissibility, Boundary translates/validates the crossing under those decisions,
and Engine receives scoped permission to act rather than ownership of authority.
The conductor metaphor must not shift host authority into the boundary.

### Readiness impact

Boundary register, foundation graph and architecture navigation.

### CHF-03 clarification captured — CHF-R004

[Full response](responses/chf-r004.md).
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

The subject explicitly revises the loose wording identified above:

- Host owns authority and decides policy/admissibility.
- Boundary translates and validates the crossing; it owns neither governance
  nor the decision to authorise the activity.
- Engine performs a permitted request within Host-owned authority.
- Capability work is delegated; authority ownership remains with Host.

The Boundary-as-conductor mapping is retired. In the revised musical analogy
Host is the conductor, Boundary translates notation and Engine performs.
This is an explanatory revision, not an amendment to ADR-0093.
The earlier partial answer and pending issue remain above as the session history;
this clarification resolves that issue. CHF-03 is now Answered.

## CHF-04 — Registry and resolution

### Question prepared

How should a reader understand Registry, Discovery, Selection, Resolution,
Freeze and Registry Identity as a coherent family, including what order is
meaningful and what is not a pipeline step?

### Known evidence and previous responses

CHF-R001 describes understandable participation and cross-domain coordination.
F17 distinguishes the governed logical Registry from RegistryHub, a reference
implementation of a resolution substrate. F07 separates process vocabulary;
F08 records Selection consuming Candidate Sets, Resolution consuming Selection
outcomes and Admission following Resolution. F09 layers process/stage senses
rather than replacing earlier vocabulary. F10 distinguishes identity from
authority.

### Evidence gap and authority notes

The remaining need is a reader-facing family explanation and scoped ordering.
Neither the commission's list nor CHF-R002's chapter list establishes a
lifecycle. Identity is not simply its final step. Freeze and Replay are distinct.
The interview must explain rather than redefine these source-backed terms.

### Answer

Partially Answered by CHF-R001 and
[CHF-R005 — full captured response](responses/chf-r005.md).

Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. Authority effect: None.

The family makes participation identifiable, discoverable and usable.
Registry is distinguished from a database or RegistryHub implementation.
Identity is stable reference, not trust or authority. Discovery finds
candidates; selection chooses; resolution makes a reference usable;
admission concerns permission to participate. Ordering is contextual, not a
universal pipeline. Freeze records a choice for a particular execution.
The capability identifier and scenario are illustrative.

### Clarification

Pending: R005 first says replay starts discovery and selection again, but its
later example says replay is not rerunning either. These are materially
different explanations.

Source checks: ADR-0099 definitions 6-7 distinguish freeze from selection
replay, which re-derives with selected fields unset and compares equivalence
against the frozen record without re-executing side effects or recovery.
ADR-0104 section 13.2 records replay from recorded decision inputs and retains
ADR-0099 vocabulary. ADR-0093 section 2 separately describes host replay
storage/artefact validation without re-delegation. No universal replay model
is inferred by merging those scopes.

### Outstanding issues

Clarify the intended selection-replay, recorded-artefact and restart/recovery
distinctions. Do not equate replay with live rediscovery or unconditional
execution reproduction. Registry/authority and usable-resolution shorthand
retain F17/F09's stronger source constraints rather than creating new owners.

### Readiness impact

Registry/resolution explanation, foundation graph and boundary register.

### CHF-04 clarification captured — CHF-R006

[Full response](responses/chf-r006.md).
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

The subject explicitly distinguishes:

- Freeze: preserve the selected identity/decision.
- Selection-equivalence replay: re-derive from recorded inputs and compare
  with the frozen outcome, not make a fresh operational decision.
- Recorded-artefact replay: validate evidence without re-delegation or
  capability execution.
- Restart: continue from known execution state, not automatically reset
  discovery or selection.

The earlier replay passages are revised by this clarification and preserved
above as history. CHF-04 is now Answered for its explanatory purpose.
Restart-at-step examples and lowering of an identity are not independently
verified implementation claims.

## CHF-05 — Memory

### Question prepared

How should a reader understand Execution Memory, Provider Memory and Memory
Boundary without reducing them to temporary versus permanent storage?

### Known evidence and previous responses

F11 describes one memory concept with two layers. Execution Memory is private
and execution-bound. Provider Memory is context-free and the sanctioned
cross-execution sharing surface. Memory Boundary mediates promotion,
persistence, restoration and attribution/identity carriage or translation.
Earlier responses name memory but do not explain this family.

### Evidence gap and authority notes

An intuitive explanation and example are missing. This is not a request for
a new memory architecture, proof of implementation or automatic promotion.

### Answer

[CHF-R007 — full captured response](responses/chf-r007.md).
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

The subject explains one memory model through execution-private working state,
cross-execution continuity and explicitly mediated movement. A hypothetical
provider evaluation separates tentative working observations from a promoted
artefact carrying provenance and identity. Restoration contextualises that
artefact for another execution without exposing all intermediate state.

### Clarification

None captured.

### Outstanding issues

No remaining introductory clarification required. Source check: ADR-0107
Decision retains context-free providers, permits Execution Memory to persist
through Provider Memory, forbids direct access to another execution's memory,
and makes the boundary first-class, owned by neither layer. The response's
metaphors do not alter these invariants or define protected Understanding.
Provider continuity is not a guarantee of eternal retention or universal
access. The example does not validate implementation.

### Readiness impact

Memory explanation, foundation graph and privacy/lifetime/sharing boundaries.

## CHF-06 — Three senses of governance

### Question prepared

How should runtime governance, architectural governance and programme
governance be distinguished while explaining their relationship?

### Known evidence and previous responses

CHF-R001 makes governance intrinsic rather than external compliance.
CHF-R004 keeps runtime policy/admissibility authority with Host.
CHF-R001 also places Fugue in programme evolution, not runtime authority.
F13 distinguishes declarations/validation from runtime allowance handoff
and ceilings. F06 records architectural responsibility boundaries. F14/F15
distinguish programme evidence/state from external authority decisions.

### Evidence gap and authority notes

The remaining need is one scope-qualified account of all three governance
senses. Interview capture does not create governance authority or prove that
an architecture decision is enforced in any implementation.

### Answer

[CHF-R008 — full captured response](responses/chf-r008.md), supplementing
CHF-R001/R003/R004.
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

Runtime governance concerns permitted behaviour; architectural governance
concerns structure and responsibilities; programme governance concerns
change, evidence and decisions. They share accountability questions but
govern different objects. No decision automatically grants authority,
proves conformance or changes doctrine in another scope.

### Clarification

None captured.

### Outstanding issues

No remaining introductory clarification required. Hypothetical acceptance
examples presuppose valid recorded authority; a review conclusion alone
cannot ratify an ADR. The explanation establishes neither precedence rules
nor a new acceptance act. CHF-07 is additionally informed and remains Answered.

### Readiness impact

Governance explanation, scope boundaries and audience translation.

## CHF-08 — Audience translation

CHF-07 was already answered by CHF-R001 and reinforced by CHF-R008; it is not
re-asked merely to follow numeric order.

### Question prepared

How should the same foundation be introduced to each of the eight commissioned
audiences while preserving its semantic meaning?

### Known evidence and previous responses

CHF-R002 supplies the purpose-first minimum and candidate reading ladder.
F16 distinguishes technical and strategic/delivery translation needs but is
not evidence of audience comprehension or outcomes. The eight commissioned
groups remain separate: end users, administrators, developers, AI engineers,
architects, executives, managers and enthusiasts.

### Evidence gap and authority notes

Concept-by-audience strategy, useful opening questions/examples and deferrable
detail remain missing. Translation must not alter meanings, imply guaranteed
value or claim observed audience needs from recommendations alone.

### Answer

[CHF-R009 — full captured response](responses/chf-r009.md).
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

The subject supplies eight introductions, not eight definitions. End users
enter through outcomes; administrators through control; developers through
construction; AI engineers through reasoning; architects through responsibility;
executives through organisational capability; managers through governance/change;
enthusiasts through differentiation. A supplied comparison matrix places
concepts at introductory, intermediate and advanced depths for each.

All audiences view one hypothetical provider-adoption evaluation. Different
questions expose the same activity, preserving the platform/coordinated
participation/intrinsic governance foundation. The subject proposes a
cross-audience meaning-invariance test; it has not been performed.

### Clarification

None captured.

### Outstanding issues

No remaining clarification required for candidate audience strategy. Scenario
execution, comprehension, improved outcomes, trust, comprehensive traceability
and business value remain unverified. Audience names resolve the response's
G/H letter ordering without changing the commission's eight roles.
CHF-10 is additionally answered through explicit per-audience depth routes.

### Readiness impact

Audience translation matrix and optional documentation entry routes.

## CHF-09 — Misunderstandings and their evidence

### Question prepared

Which potential misunderstandings have actually recurred, and which should be
labelled source-backed anti-collapses or anticipated explanatory risks?

### Known evidence and previous responses

The responses identify platform/component, false-stack, Host/Boundary/Engine,
Registry/RegistryHub, discovery/selection, identity/authority, freeze/replay,
federation/topology, memory/storage and governance-scope distinctions.
F06/F07/F08/F09/F12/F17 provide source constraints. F16 identifies recurring
translation burdens without measuring specific reader misunderstandings.
R003/R004 and R005/R006 demonstrate two actual in-session ambiguities and
corrections, not recurring audience behaviour.

### Evidence gap and authority notes

Repeated observed misconceptions require a stated experiential or recorded
basis. Unknown is valid. Preventive documentation can still protect a
distinction without falsely claiming repeated reader failure.

### Answer

[CHF-R010 — full captured response](responses/chf-r010.md).
Source: Commissioning user's interview-form response, 2026-11-30.
Confidence: Unknown. State: Answered. Authority effect: None.

The subject supplies fourteen classifications using O (observed recurrence),
K (known instance), P (plausible risk), S (source-prohibited conflation) and
U (unknown). No O-class recurring misunderstanding is established. The
appropriate output is an Anti-Collapse Register, not a claim that readers
repeatedly make the listed mistakes.

### Clarification

None captured.

### Outstanding issues

Recurrence remains Unknown as an explicit finding. The two correction
exchanges are bounded known instances. The governance-scope K label is for
clarification need, not an observed erroneous belief; the freeze/replay label
refers specifically to replay-scope drift. These qualifications prevent
turning the subject's classification into stronger empirical claims.

### Readiness impact

Truthful boundary/anti-collapse register and explanatory risk classification.

## Interview capture outcome

All ten top-level questions have candidate explanatory answers across ten
response records. CHF-03 and CHF-04 each have explicit clarifications; CHF-07
and CHF-10 were answered across other questions without duplicate questioning.
No semantic closure, authority act, implementation conformance or audience
comprehension has been established.
[A-E candidate material](../foundations-deliverables.md) is prepared, with the
bounded graph using primary-source edges only. Subject review of the synthesis
and exact explanatory model remains pending.
