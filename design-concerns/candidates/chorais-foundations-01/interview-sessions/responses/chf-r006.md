# CHF-R006 — Captured CHF-04 clarification

Question: CHF-04
Additional questions informed: CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Answered for the requested explanatory purpose
Evidence classification: Candidate explanatory evidence

This revises CHF-R005's replay explanation without erasing it or amending ADRs.
Restart examples describe the subject's explanatory model, not verified support
for resuming any particular paused or interrupted execution.

---

CHF-04 — Replay Clarification and Amendment
Draft Interview Response

Status: Candidate explanatory evidence refining earlier CHF‑04 responses.

Yes, I think the challenge identifies a genuine ambiguity in my answer and your clarification resolves it.

The problem is that I used the word replay across multiple scopes that Chorais deliberately keeps separate.

Those scopes should remain separate.

The Core Distinction

I would now refine the finding to:

Freeze preserves a choice.

Replay preserves evidence about a choice.

Restart resumes execution from a known state.

These concepts are related.

They are not interchangeable.

Freeze

Freeze belongs to the Registry/Selection family.

A simplified description would be:

Discovery
    produces candidates

Selection
    chooses a candidate

Freeze
    records that choice


The freeze transforms:

"one of these candidates"


into:

"this candidate"


for the purposes of execution.

As you've described it, the frozen identifier is effectively lowered into execution where subsequent stages consume the selected identity rather than re-running candidate evaluation.

So I remain comfortable with:

Freeze preserves a choice.

Selection Replay

The wording "starts all over again" was inaccurate if interpreted as:

fresh discovery
fresh live selection
fresh execution


That is not what I intended.

What I was trying to describe is closer to:

recorded inputs
      ↓
re-derive selection
      ↓
compare outcome


The purpose is not to generate a new answer.

The purpose is to determine:

Would the same decision be reached again?

In that sense, replay is being used as an equivalence mechanism.

Discovery may be consulted.

Selection may be re-derived.

But the intent is validation against the recorded frozen outcome rather than producing a fresh operational decision.

So I would call this:

Selection-equivalence replay.

Recorded-Artefact Replay

ADR‑0093 appears to use replay differently.

In that scope replay concerns recorded artefacts and delegated exchanges. The emphasis is:

record exists
      ↓
validate record
      ↓
do not re-delegate


The objective is:

Is the recorded artefact valid?

not:

What would be selected today?

and not:

Execute the capability again.

In this scope replay is essentially an audit and validation concern.

The execution itself is not repeated.

Restart

Restart appears to be a third concern.

Restart is operational.

The question is:

How do we continue?

rather than:

How do we validate?

or:

How do we compare?

A restart may resume:

a paused scena,
a held execution,
an interrupted workflow.

The key point is that restarting does not imply that discovery, selection or resolution are reset.

The restart continues from a known state.

Revised Example

A cleaner example would be:

Original execution
Discovery
    Candidate A
    Candidate B
    Candidate C

Selection
    Candidate B

Freeze
    Candidate B identity recorded

Execution
    proceeds using Candidate B

Selection-equivalence replay
Recorded inputs
      ↓
Re-derive selection
      ↓
Candidate B

Compare
      ↓
Matches frozen record


The purpose is equivalence checking.

Recorded-artefact replay
Recorded delegation artefact
      ↓
Validate artefact
      ↓
Validate identity
      ↓
Validate consistency


No delegation occurs.

No capability executes.

Restart
Execution paused at Step 17
      ↓
Restart
      ↓
Continue from Step 17


Discovery is not automatically re-run.

Selection is not automatically re-run.

The system continues from known state.

Refined Finding

I would therefore amend the earlier statement to:

Freeze preserves a decision.

Selection replay re-derives a decision from recorded inputs and compares it against the frozen outcome.

Recorded-artefact replay validates evidence without re-executing capability.

Restart resumes execution from a known execution state.

Those four concepts cooperate, but they belong to different concerns and should not be collapsed into a single "replay" definition.

I think that refinement is much closer to the distinctions you've described and avoids accidentally turning replay into a synonym for either re-execution or recovery.
