# AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01

**Recorded verbatim from Authority issue.**

AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01
Authority Determination: WS-3 Before WS-5

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Workstream sequencing and dependency determination
Status: DRAFT FOR ISSUE

1. Purpose

The Authority reviews the next implementation sequence following closure of WS-1 and WS-4.

The aggregate-strategy investigation has established that:

Chord can declare and execute strategy-based coordination.
Chorais can select and retain participant results.
Participant outputs are internally stage-qualified.
Chord-authored invocation references are not consistently resolved at runtime.
Aggregate results are not yet accessible through an accepted Chord binding contract.
Aggregate-body tool invocation has a separately recorded execution limitation.

These findings materially affect the preferred order of the remaining workstreams.

2. Sequencing Determination

The Authority REPOSITIONS WS-3 AS THE NEXT IMPLEMENTATION PRIORITY.

The sequence SHALL be:

WS-3: Data Flow, Interpolation and Memory

followed by:

WS-5: Persona and Cognitive Execution

This is a sequencing determination, not an opening act.

Neither workstream receives implementation authority through this instrument.

3. Rationale

WS-1 established canonical Chord-to-runtime execution.

WS-4 established governed parallel execution and coordination.

The remaining immediate gap is the ability to consume values produced by those executions.

The Authority determines that this capability should be established before introducing additional persona and cognition complexity.

The intended progression is:

Declare executable behaviour.
Execute and coordinate it.
Bind and consume its results.
Introduce differentiated cognitive actors.
Coordinate their contributions.

4. WS-3 Mandatory Scope

The future WS-3 commission SHALL explicitly consume:

C-8a: Invocation Reference Resolution

Including:

Literal versus reference distinction.
Binding environment.
Resolution precedence.
Typed values.
Missing-reference behaviour.
Explicit failure.
Provenance and replay.

C-8b: Participant Result Accessibility

Including:

Stage-qualified participant results.
Join-selected result populations.
ANY/FIRST/QUORUM eligibility.
Late-result exclusion.
Result binding.
Downstream consumption.
Provenance.

The WS3-C8A-01..06 and WS3-C8B-01..10 acceptance populations SHALL be incorporated into the WS-3 commissioning baseline.

5. Additional WS-3 Boundary Assessment

Before implementation, WS-3 SHALL assess:

Aggregate-body invocation versus downstream tool-stage execution.

The Executor must determine whether:

Existing aggregate-body invocation can be made operational through bounded wiring; or
The canonical pattern should remain aggregate → result → subsequent tool stage.

The Authority expresses a preference for the second approach where it avoids unnecessary execution-model complexity.

No binding or execution architecture is selected by this sequencing act.

6. WS-5 Dependency

WS-5 SHALL consume the accepted WS-3 result-binding contract.

The future WS-5 commission must establish how persona outputs, cognitive configuration and execution results participate in that contract.

WS-5 SHALL NOT introduce an independent result-binding or interpolation mechanism.

7. Workstream Boundaries

This determination does not:

Reopen WS-1.
Reopen WS-4.
Open WS-3.
Open WS-5.
Change ECOS-J ownership.
Change existing standing pauses.
Authorise grammar modifications.
Authorise runtime changes.
Close future concerns.

8. Future-Concern Preservation

The Executor SHALL preserve:

C-8a → WS-3.
C-8b → WS-3.
C-7b → FCQR Stream G.
RC-FCP-1B → FCQR Stream G.
RC-I11-1 → ECOS-J.
RC-P4-1 → ECOS-J.
Existing editor-tooling and replay concerns.

No concern may be silently absorbed into WS-3.

9. Recording Direction

Zed SHALL:

Record this determination in programme history.
Update the proposed workstream sequence.
Record C-8a and C-8b as mandatory WS-3 dependencies.
Preserve WS-5 as the subsequent workstream.
Preserve all existing future-concern destinations.
Leave both workstreams unopened pending separate commissions.

10. Final Determination

NEXT IMPLEMENTATION PRIORITY: WS-3.

FOLLOWING PRIORITY: WS-5.

C-8a/C-8b: MANDATORY WS-3 REQUIREMENTS.

WS-1/WS-4: REMAIN CLOSED.

WS-3/WS-5: NOT OPENED BY THIS ACT.

NO IMPLEMENTATION AUTHORITY GRANTED.

Sign-off

Authority: figurativelycthulhu
Disposition: WS-3 → WS-5 SEQUENCING ADOPTED

End of Authority Determination.
