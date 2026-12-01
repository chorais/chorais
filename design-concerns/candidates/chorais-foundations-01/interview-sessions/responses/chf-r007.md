# CHF-R007 — Captured interview response

Question: CHF-05
Additional questions informed: CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Answered for the requested explanatory purpose
Evidence classification: Candidate explanatory evidence

The wording below is captured as supplied. The example is illustrative.
"Understanding", "think" and "learn" are explanatory language here, not new
definitions, proof of cognitive outcomes or changes to protected concepts.
Execution-bound ownership does not imply immediate deletion or prohibit
governed persistence through Provider Memory. Shared does not imply true,
trusted or available to every execution.

---

CHF-05 — Memory
Draft Interview Response

Status: Candidate explanatory evidence

I broadly agree with the framing, but I think the most important thing to preserve is that these are not three storage technologies.

They are three responsibilities within a single memory model.

The temptation is to describe them as:

Execution Memory = cache
Provider Memory = database
Memory Boundary = synchronisation


I think that would severely undersell what the ADR is trying to establish.

The distinction is not primarily about storage.

The distinction is about:

scope,
lifetime,
authority,
attribution,
identity,
sharing.
One Memory Concept, Multiple Memory Contexts

My preferred explanation is:

Chorais has one memory concept expressed through different memory contexts.

The two most important contexts are:

Execution Memory
Provider Memory


These are connected through a Memory Boundary.

The Boundary exists because movement between those contexts is not automatic, and should not be invisible.

Execution Memory

Execution Memory answers:

What does this execution know right now?

Execution Memory is private to a specific execution scope.

Its purpose is to support the work currently being performed.

It may contain:

working observations,
temporary conclusions,
intermediate reasoning,
execution-local state,
unresolved alternatives,
transient references,
contextual information.

The important characteristic is not that it is temporary.

The important characteristic is that it belongs to an execution.

If the execution ends, the ownership relationship ends.

That memory does not automatically become part of the wider estate.

Provider Memory

Provider Memory answers:

What knowledge exists independently of this execution?

Provider Memory exists outside the lifetime of any single execution.

It becomes the sanctioned surface through which information may be shared across executions.

An execution may come and go.

Provider Memory remains.

This makes Provider Memory a continuity mechanism rather than merely persistence.

Why The Difference Matters

Without the distinction, every temporary observation becomes shared knowledge.

That creates obvious problems.

A reasoning process may explore:

Option A

Option B

Option C


before determining:

Option B is preferable.


If every intermediate thought were immediately promoted into shared memory, later executions could mistake tentative exploration for established knowledge.

Execution Memory protects against this.

Memory Boundary

The Memory Boundary answers:

How does information move between memory contexts?

This is the concept I find most interesting.

The Memory Boundary is not merely a technical connector.

It is the place where questions such as these are resolved:

Should this be preserved?

Should this be shared?

What identity should it carry?

What attribution should it carry?

Who created it?

What execution produced it?

How should it be restored?

How should it be interpreted later?


The discovery material already identifies:

promotion,
persistence,
restoration,
attribution,
identity carriage,
translation

as first-class concerns.

That suggests the boundary owns the movement and interpretation of memory, not merely its transport.

Example

Suppose a scena is analysing provider suitability.

Execution Begins

Execution Memory contains:

Candidate Set:
  Provider A
  Provider B
  Provider C

Current hypothesis:
  Provider A may have lower cost

Confidence:
  Low


This information is useful.

It is also incomplete.

At this stage it remains execution-private.

During Reasoning

The execution explores:

Provider A
  rejected

Provider B
  selected


The rejected path may remain relevant to this execution.

It does not automatically become shared knowledge.

Promotion

At completion the execution determines:

Provider B selected

Reason:
  capability match

Evidence:
  recorded

Execution:
  execution-123


At this point information may cross the Memory Boundary.

Crossing requires mediation.

The system must determine:

what is being promoted;
what identity it receives;
what provenance it carries;
how future executions may interpret it.
Provider Memory

Once promoted:

Provider B selection guidance


now becomes available to future executions.

Future executions do not gain access to every intermediate reasoning step.

They gain access to the promoted artefact.

Restoration

The reverse path is equally important.

A future execution may retrieve information from Provider Memory.

The Boundary again participates.

The concern is not merely loading data.

The concern is:

What does this information mean?

Who produced it?

What identity does it carry?

How should it be represented in the new context?


In that sense restoration is not simply retrieval.

It is contextualisation.

Relationship To Replay

I think this distinction helped me understand Memory better.

Replay concerns:

What happened?


Memory concerns:

What persists?


A replay may inspect an execution.

A memory promotion may preserve something from that execution.

These concerns interact.

Neither replaces the other.

Relationship To Registry

Likewise:

Registry
  answers identity

Memory
  answers continuity


The two overlap around attribution and identity, but I would hesitate to collapse them into the same concern.

Draft Finding

Execution Memory, Provider Memory and Memory Boundary should be understood as:

Execution Memory
    = execution-scoped understanding

Provider Memory
    = cross-execution understanding

Memory Boundary
    = controlled movement between them


The distinction is not primarily temporary versus persistent storage.

The distinction is about:

ownership,
lifetime,
attribution,
identity,
promotion,
restoration,
sharing.

Execution Memory allows an execution to think.

Provider Memory allows executions to learn from one another.

The Memory Boundary ensures that movement between those two contexts is explicit, attributable and governed rather than automatic.
