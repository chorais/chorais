AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
ADDENDUM-05
Runtime Stage Acceptance Tests

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
 Status: ACTIVE ADDENDUM

Purpose

Every runtime stage shall have executable acceptance criteria.

DG-10 must therefore define how each stage is validated.

Additional Deliverable

Produce:

DG10-D15
Runtime Acceptance Test Matrix

Required Structure
Stage	Acceptance Test	Evidence Required	Pass Criteria
Mandatory Runtime Stage Tests
RAT-1
Invocation


Acceptance:

Authenticated invocation
creates a valid
Understanding Event request.

RAT-2
Understanding Event Creation


Acceptance:

Event identity

Provenance

Attribution

Determinism

all materialised correctly.

RAT-3
Perspective Execution


Acceptance:

Initial Working Set
changes consistently
with Perspective.

RAT-4
Lens Chain Execution


Acceptance:

IES evolves
according to ordered
lens execution.

RAT-5
Understanding Provider


Acceptance:

Provider output is captured
without bypassing governance.

RAT-6
Derived Assertion Proposal


Acceptance:

Proposals appear

No assertions created.

RAT-7
Understanding Event Completion


Acceptance:

Final event state
becomes immutable.

RAT-8
Engram Construction


Acceptance:

Engram lineage

Attribution

References

remain complete.

RAT-9
Governance Handoff


Acceptance:

Runtime produces candidates.

Governance receives candidates.

RAT-10
Promotion Decision


Acceptance:

Governance,
not runtime,
creates knowledge.

End-to-End Runtime Test

Produce:

RAT-E2E-1
Nominal Understanding Flow


which demonstrates:

Invocation
→ Event
→ Perspective
→ Lens
→ Understanding
→ Candidate
→ Engram
→ Governance
→ Assertion


using actual runtime artefacts.

Replay Runtime Test

Produce:

RAT-E2E-2
Replay Flow


which demonstrates:

Reproduction
Equivalence
Divergence
Escalation


using the replay outcome model.

Authority Intent

The Understanding Runtime shall not merely be specified.

It shall be:

Testable

Replayable

Auditable


at every stage.

No runtime stage shall be accepted into ECOS-F:15 implementation without a corresponding acceptance test defined in the DG-10 estate.
