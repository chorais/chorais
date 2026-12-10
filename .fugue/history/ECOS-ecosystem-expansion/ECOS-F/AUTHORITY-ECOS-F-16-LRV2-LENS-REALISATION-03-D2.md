AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03
RL3-D2 Realisation Assessment
Lens Structure Interaction Review

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03
Status: COMMISSIONED
Classification: Lens Composition, Ordering & Conflict Assessment

1. Purpose

RL‑1 established:

Lens Vocabulary


RL‑2 established:

Lens Conditioning


RL‑3 must now determine:

How multiple lenses interact.


The specific question is not:

Can lenses stack?


The existing runtime evidence suggests they already can.

The question is:

What does stacking do?

Why?

How?

Under what rules?

2. Realisation Assessment Question

The Authority requires a formal determination of whether:

Composition

Ordering

Conflict

Stack Depth


require further implementation or are already present within the realised runtime.

The output must classify each capability as:

Already Realised

Partially Realised

Requires Additional Realisation


with evidence.

3. Conflict Resolution Review

The review shall explicitly investigate:

How competing lens intentions
are resolved.


The Authority does not assume a single model.

The runtime may implement one or more of:

CR-1

Priority Resolution

Lens A

overrides

Lens B.

CR-2

Weighted Resolution

Lens A
and
Lens B

both contribute.

CR-3

Ordered Resolution

A → B

≠

B → A

CR-4

Visibility Resolution

Conflict remains visible.

No winner selected.

CR-5

Hybrid Resolution

Mix of the above.

4. Mandatory Determination

For every conflict type answer:

What strategies exist?

Which conflict resolution strategy is chosen?

Does changing the resolution strategy empirically change the outcome, and should it for the given swap of strategies?

Where does it exist?

What evidence proves it exists?

What runtime behaviour demonstrates it?

5. Lens Interaction Matrix

Produce:

RL3-M1

Lens Interaction Matrix

Lens A	Lens B	Composition Behaviour	Ordering Behaviour	Conflict Behaviour	Evidence

Minimum coverage:

Governance

Operational

Preservation

Discovery

Synaptic

Registry

Lattice

6. Materialisation Questions

For every interaction type determine:

MI-1
How does composition
change understanding?

MI-2
How does composition
change proposals?

MI-3
How does composition
change candidates?

MI-4
How does composition
change governance visibility?

MI-5
How does composition
change replay?

7. Strong Acceptance Criteria
AC-RL3-1

Every declared stack configuration executes.

AC-RL3-2

Stack behaviour explained.

AC-RL3-3

Composition behaviour explained.

AC-RL3-4

Ordering behaviour explained.

AC-RL3-5

Conflict behaviour explained.

AC-RL3-6

Stacked understanding replayable.

AC-RL3-7

Stacked understanding traceable.

AC-RL3-8

Conflicting lens priorities remain visible.

AC-RL3-9

Explanations explicitly identify competing lens influences.

AC-RL3-10

No silent conflict collapse occurs.

AC-RL3-11

Independent reviewer can explain:

Why stack A+B
produced a different outcome
from stack B+A.

8. Quantitative Thresholds
TD-RL3-1
100%


of stack combinations classified.

TD-RL3-2
100%


of ordering effects explained.

TD-RL3-3
100%


of conflict outcomes explained.

TD-RL3-4
0


untraceable stack effects.

TD-RL3-5
0


replay mismatches.

TD-RL3-6
0


silent governance bypasses.

9. Runtime Placement Revalidation

The assessment shall explicitly verify whether:

Lens Stack Behaviour


already lives within:

internal/lens

internal/generation


or whether any behaviour still exists solely inside:

cmd/lrv.


This remains a closure gate.

10. Evidence Requirements

Every determination must cite:

Code Path

Runtime Behaviour

Replay Evidence

Operational Surface Evidence


and not rely solely upon source-code inspection.

11. Deliverables
RL3-D2A

Composition Assessment

RL3-D2B

Ordering Assessment

RL3-D2C

Conflict Assessment

RL3-D2D

Runtime Placement Confirmation

RL3-D2E

Realisation Determination

12. Authority Intent

The Authority expects RL‑3 to answer a deeper question than RL‑1 or RL‑2.

Not:

Do lenses matter?


That has already been demonstrated.

Instead:

When multiple lenses matter,

how does the runtime decide
what understanding emerges?


and whether that behaviour is:

Deliberate

Traceable

Governed

Replayable


or merely incidental.

Only after this determination may the programme proceed into the broader:

LENS-VALIDATION-02


corpus and eventually resume the held:

LRV2 Assessment.
