# CHF-R003 — Captured interview response

Question: CHF-03
Additional questions informed: CHF-06, CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Partially Answered; host/boundary authority wording awaits clarification
Evidence classification: Candidate explanatory evidence

The wording below is captured as supplied, including illustrative diagrams.
The admissibility-layer/conductor wording and "receives authority" phrasing
are not silently reconciled with ADR-0093's responsibility separation.
The federation passage is a source-aligned paraphrase, not a literal quotation.

---

CHF-03 — Where Do The Execution And Composition Boundaries Lie?
Draft Interview Response

Status: Candidate explanatory evidence
 Scope: Explanation of existing responsibilities, not architecture invention.

I think the easiest mistake a reader can make is to imagine that Chorais is a stack:

Chord
  ↓
Runtime
  ↓
Cognition
  ↓
Federation


where each layer somehow "contains" the next.

I don't think that's how the concepts relate.

Instead they answer different questions.

The Five Questions Model

When explaining Chorais I would frame these concepts as answering different concerns.

Concern	ConceptWhat should happen?	Chord
Who can do it?	Engine Capability
How is it executed?	Runtime
How is reasoning performed?	Cognition
How is interaction controlled?	Engine Boundary
How is interaction extended beyond one authority domain?	Federation

The concepts cooperate.

They are not the same thing.

Chord

Chord describes behaviour.

Chord answers:

What do we want to happen?

It describes:

participants,
execution flows,
orchestration,
interaction,
intent.

Chord itself performs no work.

A Chord definition is analogous to a score.

Runtime

Runtime executes.

Runtime answers:

How is the described work actually performed?

Runtime owns execution concerns.

It is responsible for turning orchestration into action.

Cognition

Cognition owns reasoning-oriented capability.

Cognition answers:

How should intelligent reasoning occur?

Personas, deliberation, perspective evaluation and reasoning belong here.

However Cognition is not:

governance,
identity,
orchestration,
registry,
replay.

The engine performs capability.

It does not own authority.

Engine Boundaries

This is where I think Chorais becomes unusual.

ADR-0093 repeatedly establishes:

Host owns authority.

Boundary owns translation.

Engine owns capability.

That distinction feels fundamental.

A reader should understand that Engine Boundaries exist to prevent capability from becoming authority.

The Cognition engine may be excellent at reasoning.

That does not mean it should:

issue identities,
grant permissions,
own governance,
own replay,
own orchestration,
own registries.

Those remain host concerns.

Why Engine Boundaries Exist

The boundary is effectively an admissibility layer.

Before capability can execute, the host answers questions such as:

Is this allowed?
What is being requested?
What identity applies?
What policy applies?
What capability is admissible?

Only then does the engine receive execution responsibility.

The engine therefore receives authority through controlled delegation.

It never becomes the authority itself.

Example

Consider:

"Review this ADR and identify governance gaps."


A simplified flow might look like:

Chord
  defines the review activity

Runtime
  orchestrates execution

Host
  determines policy,
  identity,
  admissibility,
  registry resolution

Boundary
  translates request and response

Cognition
  performs the reasoning work


The Cognition engine performs analysis.

It does not determine:

whether it should run,
who authorised it,
what identity is attached,
where records are stored.

Those remain outside the engine.

Federation

Federation answers a completely different question.

It is not:

How do we execute?

It is:

How do independently authoritative domains cooperate?

ADR-0155 is very explicit here:

Federation is interaction among independent authority domains across authority boundaries. Federation exchanges visibility, discovery candidates, provenance and authoritative declared state, but never transfers authority, ownership or trust.

That means Federation is not:

clustering,
replication,
deployment topology,
networking,
meshes by themselves.

Those may participate in federation.

They do not define federation.

Why Federation Matters

A common intuition is:

multiple machines = federation


The doctrine explicitly rejects that idea.

For Chorais, federation begins when:

Authority Domain A
       ↔
Authority Domain B


must interact while retaining:

local authority,
local trust,
local governance.

Federation allows cooperation without collapsing sovereignty.

Relationship Between Engine Boundaries And Federation

I think these concepts solve similar problems at different scales.

Engine Boundary

Protects authority from capability within a platform.

Host
  ↔ Boundary ↔
Engine


The engine never becomes the authority.

Federation

Protects authority between domains.

Authority Domain A
       ↔
Authority Domain B


Neither domain becomes the other domain's authority.

A Musical Example

Since Chorais naturally lends itself to orchestral metaphors:

Chord

The score.

Runtime

The performance machinery.

Cognition

Specialist performers.

Engine Boundary

The conductor and rules determining when performers may perform.

Federation

Multiple orchestras performing together while retaining their own conductors, rules and ownership.

One orchestra may listen to, learn from, and coordinate with another.

Neither orchestra becomes subordinate merely because they are performing together.

That feels remarkably close to the authority-domain doctrine of ADR-0155.

Draft Finding

The key explanatory distinction is:

Runtime and Cognition concern capability and execution.

Engine Boundaries concern admissibility and separation of authority from capability.

Federation concerns cooperation across independent authority domains.

Engine Boundaries prevent capability from becoming authority inside Chorais.

Federation prevents one authority domain from becoming another authority domain outside Chorais.

Those concepts therefore reinforce one another, but they operate at different scales and answer different architectural questions.
