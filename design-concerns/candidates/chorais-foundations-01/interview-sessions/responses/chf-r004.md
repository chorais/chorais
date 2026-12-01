# CHF-R004 — Captured CHF-03 clarification

Question: CHF-03
Additional questions informed: CHF-06
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Answered for the requested explanatory purpose
Evidence classification: Candidate explanatory evidence

This clarification revises CHF-R003's explanation, not ADR-0093. The original
response remains preserved. The subject retires the Boundary-as-conductor
mapping, then offers a revised musical analogy assigning the conductor to Host.
Neither analogy is normative architecture.

---

Yes, I would refine it, and I think the clarification improves the explanation substantially.

The interview challenge is correct that my wording drifted slightly from the ownership model established by ADR‑0093.

The statement:

"The boundary is effectively an admissibility layer"

is too loose.

Likewise:

"The engine receives authority"

is not what ADR‑0093 actually establishes.

A more accurate explanation would be:

Refined Position
Host

The Host owns authority.

The Host determines:

identity;
governance;
policy;
admissibility;
registry participation;
orchestration;
persistence;
replay;
audit.

The Host answers questions such as:

Is this permitted?

Is this participant admissible?

Which policy applies?

Which identity applies?

What may happen next?

These decisions remain Host concerns even when work is delegated elsewhere.

Boundary

The Boundary owns translation.

Not governance.

Not admissibility.

Not policy.

Not orchestration.

The Boundary exists to safely carry meaning across an execution seam.

Its responsibilities are:

contract ownership;
validation;
transport;
materialisation;
dematerialisation;
compatibility handling;
versioning.

If the Host decides that a request is admissible, the Boundary translates that authorised request into a form the Engine can consume.

If the Engine responds, the Boundary translates the response back into a form the Host can process.

The Boundary validates the crossing.

It does not decide whether the crossing should occur.

Engine

The Engine owns capability.

The Engine performs work.

The Engine may:

reason;
analyse;
transform;
simulate;
plan;
execute engine-specific behaviour.

The Engine does not own authority.

The Engine receives:

a permitted request operating within Host-owned authority.

I think that is a much safer phrasing than saying the Engine receives authority.

What is delegated is capability execution.

Authority remains with the Host throughout.

Revised Example

Instead of saying:

Host → Boundary → Engine

as a chain of authority, I would explain it as:

Host
  decides

Boundary
  translates

Engine
  performs


The authority never moves.

The work moves.

Revisiting the Conductor Metaphor

I would actually retire the conductor metaphor entirely.

It accidentally assigns decision-making and control to the Boundary.

A better musical analogy might be:

Host

The conductor and score ownership.

Determines what piece is to be played, who may play, and under what rules.

Boundary

The sheet music translation layer.

Responsible for ensuring the score is correctly represented when passing between orchestras using different notation systems.

It does not choose the music.

It does not authorise the players.

It does not perform.

Engine

The musicians.

Responsible for producing the capability itself.

Draft Amendment To CHF‑03

The core distinction should therefore read:

Chord describes what should occur.

The Host determines whether that activity is authorised, admissible and governed.

The Boundary translates and validates the interaction without owning policy or authority.

The Engine performs the capability requested by the Host.

Federation extends these interactions across independent authority domains while preserving local authority and sovereignty.

Draft Finding

The proper explanatory model is not:

Authority
    ↓
Boundary
    ↓
Engine


but:

Host owns authority
Boundary owns translation
Engine owns capability


The Boundary never becomes an authority layer, and the Engine never becomes an authority owner. The Host remains the authority owner before, during and after execution.

That refinement is more faithful to ADR‑0093 and is a better explanation for documentation purposes.
