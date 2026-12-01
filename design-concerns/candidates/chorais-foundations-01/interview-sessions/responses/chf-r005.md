# CHF-R005 — Captured interview response

Question: CHF-04
Additional questions informed: CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Partially Answered; replay explanation awaits clarification
Evidence classification: Candidate explanatory evidence

The wording below is captured as supplied, including the differing descriptions
of replay. The response is not silently reconciled. The Lattice comparison is
the subject's observation, not independently established convergence or a
change to this commission's Chorais-first basis.

---

CHF-04 — Registry and Resolution
Draft Interview Response

Status: Candidate explanatory evidence

I think the biggest risk when introducing this family is making it look like a single pipeline.

The evidence seems to suggest almost the opposite.

Registry, Discovery, Selection, Resolution, Freeze and Registry Identity are part of the same conceptual family because they all answer some variation of:

How do participants, capabilities, artefacts and knowledge become identifiable, discoverable and usable?

But they are not merely stages in one linear process.

Some have ordered relationships.

Some are independent concerns.

Some are constraints on the others.

The Family's Purpose

If I had to summarise the family in one sentence:

The Registry family exists to make participation understandable.

Or put another way:

Before something can be used, referenced, trusted or executed, the system must be able to answer what it is, how it is identified, where it can be found, how it can be selected and how it becomes executable.

That is the shared concern.

Registry

Registry is the broadest concept.

Registry is not:

a database,
a lookup table,
a discovery service,
a hub,
or a storage mechanism.

Registry is the authoritative framework through which participants, capabilities and artefacts are represented, identified and made available to the rest of the platform.

Registry answers questions such as:

What exists?
How is it identified?
How is it referenced?
What is admissible?
What relationships exist?
What is authoritative?


Those questions appear before discovery, selection and resolution can occur.

RegistryHub

Registry and RegistryHub should not be collapsed.

My current explanation would be:

Registry
    = architectural concept

RegistryHub
    = one implementation mechanism


The RegistryHub acts as a registry of registries and a unified consultation surface, but it is not synonymous with Registry itself.

The distinction matters because the Registry concepts appear larger than any particular implementation.

Registry Identity

Registry Identity answers:

What is this thing?

Not:

Should I trust this thing?

And not:

Is this thing authoritative?

A key point from the discovery material is that identity confers no authority.

Registry Identity allows:

stable reference,
stable naming,
stable addressability,
stable comparison.

It tells us what something is.

It does not tell us whether we should use it.

Discovery

Discovery answers:

What candidates are available?

Discovery is about visibility.

At this point the system may know:

multiple possibilities,
multiple providers,
multiple registries,
multiple authority domains,
multiple candidate artefacts.

Discovery expands awareness.

It does not make decisions.

Selection

Selection answers:

Which candidate should be chosen?

Discovery may produce many possibilities.

Selection reduces those possibilities.

Selection is therefore inherently comparative.

The important distinction is:

Discovery
    finds candidates

Selection
    chooses among candidates


The concept inventory already records Selection as:

a domain engine's choice among candidates under a deterministic policy, producing a candidate identity.

Resolution

Resolution answers:

Turn the selected identity into usable capability.

This is where I think confusion often occurs.

Selection does not necessarily produce executable capability.

Selection produces a candidate.

Resolution makes the candidate real.

ADR‑0093's distinction is useful here:

Registry
    answers what exists

Resolution
    turns a valid reference into capability


Those are different responsibilities.

This is also why I would resist explaining Resolution as a single universal pipeline.

ADR‑0153 appears to preserve multiple valid resolution contexts rather than reducing every use of the word to one flow.

My current interpretation is:

Resolution is a family of activities concerned with turning references, identities or candidates into usable outcomes.

Some of those activities may involve Selection.

Others may not.

Admission

I would place Admission beside Resolution rather than inside it.

A simplified pattern may be:

Discovery
    → candidates

Selection
    → chosen identity

Resolution
    → resolved capability

Admission
    → allowed to participate


However I would be careful not to elevate this into a universal execution sequence because the corpus appears to preserve multiple resolution usages.

Freeze

Freeze answers a very different question.

Freeze asks:

Which decision should stop changing?

Discovery may continue to reveal candidates.

Selection may continue to produce different outcomes.

Resolution may continue to adapt as the estate evolves.

Freeze records an intentional choice.

It prevents re-selection.

Freeze Is Not Replay

This distinction feels particularly important.

A frozen decision says:

Use this answer.


Replay says:

Reproduce this event.


A freeze is about preserving a choice. For instance a chord filw will present a request to use something, this will create discovery of those items, through discovery there will be a query for a particular candidate set, selection chooses a particular item from the candidate set. Freezing takes the chosen item, and lowers the identity of the specific item into the execution plan, such that in restart the same item is tried to use, in replay the discovery and selection process starts all over again

A replay is about preserving an occurrence.

The two concepts may cooperate but they solve different problems.

Example

Consider:

"I need a capability capable of reasoning about architecture."

Registry Identity

The capability possesses an identity.

architect-review-capability-v3

Discovery

The system finds:

Capability A
Capability B
Capability C

Selection

Policy chooses:

Capability B

Resolution

Capability B becomes an executable participant.

Freeze

The decision is frozen:

Use Capability B for this execution.


No later discovery result may silently change that choice.

Replay

Weeks later:

Replay execution 123


Replay is reproducing the recorded execution.

It is not rerunning Discovery or Selection.

The replay refers back to the frozen outcome that already existed.

Relationship To Federation

The reason this family becomes increasingly important in Federation is that:

Identity
Discovery
Selection
Resolution


must continue to function across authority boundaries without collapsing authority ownership.

This is one of the places where Chorais and Lattice appear to be converging on common concerns around:

identity;
addressability;
location;
visibility;
authority;
participation.

But the underlying architectural concern remains the same:

participation must remain understandable.

Draft Finding

Registry, Registry Identity, Discovery, Selection, Resolution and Freeze should be presented as a coherent family concerned with participation, identification and usability.

They should not be presented as a single mandatory pipeline.

A commonly occurring ordering exists:

Discovery
→ Selection
→ Resolution
→ Admission


but that ordering should be treated as a contextual pattern rather than a universal law.

Registry Identity provides stable reference throughout.

Freeze stabilises outcomes.

Replay reproduces recorded events.

Therefore:

Freeze preserves a decision.

Replay preserves an occurrence.

The two concepts complement one another but are not the same concern.
