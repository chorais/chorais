> **Recording provenance (Executor note, 2026-12-15).** Recorded verbatim as issued by the Authority. Read-only commission — implementation authority limited to assessment and additive evidence records; no cleanup, relocation, deletion or historical rewriting authorised. Recorded before any assessment activity.

# AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01

Authority Commission: Working-State Inventory, Historical Evidence Classification, Programme Ownership and Archival Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Governance assessment, records reconciliation and preservation-planning commission
Status: DRAFT FOR AUTHORITY ISSUE
Priority: PRE-WS-5
Implementation authority: Read-only assessment and additive evidence records only

1. Purpose

The Authority commissions a comprehensive assessment of the existing .fugue/work/ estate.

The commission SHALL determine:

Which artefacts remain necessary for active execution.
Which artefacts constitute completed historical evidence.
Which artefacts belong in programme or tranche history.
Which artefacts belong to an existing open programme.
Which artefacts are governed by specialised lifecycle procedures.
Which artefacts are duplicated or superseded.
Which artefacts may be eligible for archival or retirement.
Which Authority actions are required before any relocation.
Whether the working-state estate can be reduced without losing governance, execution or provenance evidence.

No cleanup, relocation, deletion or historical rewriting is authorised by this commission.

2. Governing Principle

The Authority determines:

.fugue/work/ SHALL represent working state requiring continued activity, not become an indefinite substitute for accepted programme history.

However, completion of a commission does not automatically establish permission to move its artefacts.

The Executor SHALL first determine whether the authoritative Fugue lifecycle requires those records to remain in their existing locations.

The assessment must distinguish historical value from current operational necessity.

3. Mandatory Fugue Governance Investigation

Before classifying artefacts, Zed SHALL inspect the established Fugue instructions, skills and conventions governing:

Work-state creation.
Commission lifecycle.
Programme history.
Tranche history.
Execution evidence.
Preservation and retention.
ADR candidates.
Future concerns.
Closure records.
Historical immutability.
Archival and retirement.
Cross-programme ownership.

The Executor SHALL identify the authoritative source for every proposed relocation rule.

Mandatory safeguard

No new Fugue archival convention SHALL be invented where an existing lifecycle procedure applies.

If the current Fugue governance does not define a suitable transition, Zed SHALL prepare a narrow Authority decision input rather than assume permission.

4. Assessment Scope

The assessment SHALL include the full inventory represented by work.txt.

Particular attention SHALL be given to the following populations.

Population	Assessment focus
WS-1	Accepted and closed execution evidence
WS-3	Accepted and closed implementation and preservation evidence
WS-4	Accepted and closed coordination evidence
RC-FCP-1 and corrective commissions	Completed corrections and residual obligations
ADR candidate work	Established ADR lifecycle and promotion rules
XM8 records	Immutable preservation and re-freeze evidence
Documentation-planning records	Future ECOS-J consumption
Registry Architecture	Existing programme ownership
ECOS-F tranche candidates	Separate programme and tranche lifecycle
Scripts, probes and snapshots	Reproducibility, retention and retirement
Temporary or scratch artefacts	Evidence value and safe-retirement eligibility

The commission SHALL not presume that all material belongs to CHORAIS-MVP-ER-01.

5. Mandatory Classification Model

Every artefact SHALL receive one proposed classification.

Class	Meaning	Proposed treatment
W-A: ACTIVE WORK	Required by an open commission	Retain in work
W-B: COMPLETED EXECUTION EVIDENCE	Accepted implementation or verification evidence	Assess historical preservation
W-C: AUTHORITY OR GOVERNANCE RECORD	Binding disposition, determination or commission	Verify authoritative history location
W-D: SPECIALISED LIFECYCLE RECORD	ADR, future concern or other governed record	Follow its established lifecycle
W-E: CROSS-PROGRAMME MATERIAL	Owned by another programme or tranche	Refer to owning governance
W-F: REPRODUCIBILITY MATERIAL	Scripts, snapshots, logs or test evidence	Assess preservation requirements
W-G: DUPLICATED OR SUPERSEDED	Equivalent or replaced material	Assess authoritative version and references
W-H: RETIREMENT CANDIDATE	No demonstrated continuing requirement	Return for Authority decision
W-I: OWNERSHIP UNRESOLVED	Insufficient evidence to classify	Retain pending clarification

These are assessment labels only, not new Fugue lifecycle states.

6. Artefact-Level Inventory

Zed SHALL produce a machine-readable and human-readable inventory.

Each entry SHALL record:

Field	Requirement
Path	Exact existing location
Type	Document, script, data, log, snapshot, etc.
SHA-256	Current digest
Programme	Authoritative owner
Tranche	Applicable tranche
Commission	Originating commission
Status	Active, accepted, closed, deferred or unknown
Classification	W-A through W-I
Authority reference	Governing instrument
Historical value	Evidence or governance significance
Active dependency	Current consumer or open obligation
Proposed destination	Existing permitted location
Proposed action	Retain, archive, relocate, refer or retire
Required approval	Governing Authority action
Risk	Consequence of incorrect treatment

No file SHALL be classified solely from its filename.

7. Historical Preservation Assessment

For each completed commission, Zed SHALL determine:

Whether the commission was formally accepted.
Whether its workstream is closed.
Whether the artefacts are cited by an Authority disposition.
Whether the artefacts are needed to reproduce acceptance.
Whether an authoritative historical copy already exists.
Whether the historical copy is complete.
Whether a move would break references.
Whether preservation requires a manifest or digest.
Whether the existing Fugue lifecycle permits relocation.
Preferred principle

Preserve authoritative evidence before considering removal from working state.

A summary or consolidated digest SHALL NOT automatically replace the underlying individual evidence files.

8. Cross-Programme Ownership

The Executor SHALL assess whether artefacts are more appropriately owned by:

Chorais MVP Execution Realisation.
ECOS-J.
ECOS-F.
Registry Architecture.
Runtime Resilience.
Existing ADR governance.
Existing Fugue future-concern processes.
Other established programmes or tranches.

The proposed destination must be supported by an existing authoritative ownership record.

Mandatory restriction

A programme's closure SHALL NOT be bypassed by moving records into another programme's working directory.

No closed programme may be silently reopened.

No uncommissioned tranche may be treated as active merely because its artefacts exist.

9. ADR and Future-Concern Protection

The assessment SHALL treat the following as specialised records:

ADR candidates.
Accepted ADRs.
ADR quality reviews.
ADR lifecycle execution evidence.
Fugue future concerns.
FCQR registers.
Deferred-concern records.

The Executor SHALL use the existing ADR and future-concern skills and governance.

In particular:

An ADR candidate SHALL NOT be promoted, relocated or retired through ordinary work-directory cleanup.

Similarly, a future concern SHALL NOT be closed or reassigned merely because its originating commission is complete.

10. Scripts, Snapshots and Temporary Artefacts

The inventory includes scripts, parser baselines, generated evidence and temporary-looking material.

These SHALL be assessed individually.

Retain where necessary
Reproducibility scripts.
Accepted parser baselines.
Original digest evidence.
Freeze and re-freeze execution records.
Required test inputs.
Authority-cited logs.
Potential retirement candidates
Superseded scratch scripts.
Reconstructible temporary output.
Duplicate generated files.
Unreferenced cache artefacts.
Mandatory condition

No artefact may be retired merely because it appears temporary.

Zed SHALL establish that it is not required by:

Accepted evidence.
An open future concern.
A regression baseline.
An ADR.
A preservation obligation.
A historical Authority record.

11. Proposed Placement Matrix

Zed SHALL produce a placement recommendation using existing Fugue locations.

Current classification	Candidate destination	Authority requirement
Active work	Existing .fugue/work/	Retain
Accepted commission evidence	Applicable programme/tranche history	Verify lifecycle
Binding Authority record	Existing programme history	Preserve authoritative copy
ADR lifecycle record	Existing ADR-governed location	Use ADR procedure
Future concern	Existing .fugue/future/ location	Use future-concern procedure
Cross-programme material	Existing owning programme	Owner approval
Reproducibility evidence	Authorised evidence archive	Preservation assessment
Retirement candidate	No immediate destination	Separate retirement authority

This table is provisional. Actual placement SHALL follow the authoritative Fugue conventions.

12. Reference Integrity

Before recommending any move, the Executor SHALL identify:

Relative-path references.
Absolute-path references.
Programme-history links.
ADR references.
FCQR references.
Test and script dependencies.
Manifest references.
Digest references.
Documentation references.
Mandatory principle

A file move SHALL NOT silently invalidate an accepted evidence chain.

Where references would change, Zed SHALL propose an attributable reference-migration plan.

Historical documents SHALL NOT be rewritten merely to repair paths.

Where necessary, use an authorised redirect, index or preservation mapping consistent with Fugue governance.

13. Proposed Cleanup Waves

The Executor SHALL recommend a staged cleanup plan.

Wave 1: Closed MVP workstreams

Assess WS-1, WS-3 and WS-4.

Wave 2: Completed corrective commissions

Assess completed RC-FCP, X710, C-7a, parser and fixture work.

Wave 3: ADR and future-concern records

Reconcile specialised lifecycle ownership.

Wave 4: Cross-programme material

Assess Registry Architecture and ECOS-F populations.

Wave 5: Reproducibility and temporary material

Assess scripts, snapshots, generated evidence and retirement candidates.

These are proposed assessment waves, not permission to execute cleanup.

14. Acceptance Test Matrix
ID	Requirement
WR-01	Full work-directory inventory produced
WR-02	Every artefact classified
WR-03	Programme and tranche ownership identified
WR-04	Existing Fugue lifecycle rules cited
WR-05	Completed versus active commissions distinguished
WR-06	Historical evidence preservation assessed
WR-07	ADR lifecycle respected
WR-08	Future-concern lifecycle respected
WR-09	Reproducibility dependencies identified
WR-10	Reference integrity assessed
WR-11	Proposed destinations use established locations
WR-12	Retirement candidates individually justified
WR-13	No historical record rewritten
WR-14	No file moved or deleted
WR-15	No programme reopened
WR-16	Cleanup execution requires separate Authority
WR-17	WS-5 remains unopened
WR-18	Final reconciliation is repeatable
15. Required Deliverables

WR-D1: Fugue Work-State Governance and Lifecycle Assessment.

WR-D2: Complete Artefact Inventory and Digest Manifest.

WR-D3: Programme, Tranche and Commission Ownership Matrix.

WR-D4: Completed, Active and Deferred Work Classification.

WR-D5: Historical Preservation and Evidence-Dependency Assessment.

WR-D6: ADR and Future-Concern Lifecycle Reconciliation.

WR-D7: Cross-Programme Placement Assessment.

WR-D8: Reference Integrity and Migration Impact Report.

WR-D9: Reproducibility and Retirement Candidate Assessment.

WR-D10: Proposed Staged Cleanup and Archival Plan.

WR-D11: Required Authority Acts and Governance Decision Register.

WR-D12: Executive Recommendation and WS-5 Readiness Impact.

16. Mandatory Decision Categories

For every proposed action, Zed SHALL recommend one of:

RETAIN IN WORK
PRESERVE IN HISTORY
TRANSFER TO EXISTING OWNER
FOLLOW SPECIALISED LIFECYCLE
ARCHIVE WITH REFERENCE MAPPING
RETIRE SUBJECT TO AUTHORITY
HOLD FOR CLARIFICATION

The Executor SHALL identify whether the action is:

Already permitted by existing governance.
Permitted only after a specific Authority act.
Prohibited under current governance.

17. Stop Conditions

The Executor SHALL stop and return to the Authority if:

Existing Fugue governance conflicts with a proposed relocation.
Historical evidence cannot be preserved.
A file's ownership is disputed.
A required reference cannot be maintained.
An ADR lifecycle would be bypassed.
A future concern would be lost or reassigned.
A closed programme would be reopened.
A preservation manifest would require unauthorised modification.
An artefact cannot be classified without inventing authority.
A proposed retirement could remove unique evidence.

No workaround or implicit cleanup authority is granted.

18. WS-5 Boundary

The Authority determines that this reconciliation should occur before WS-5 commissioning.

However, WS-5 readiness SHALL not depend on physically relocating every completed artefact.

The required pre-WS-5 outcome is:

The work estate is inventoried.
Completed and active material is distinguished.
Preservation obligations are identified.
Governance conflicts are resolved or explicitly held.
Any necessary cleanup authority is prepared.
No unique evidence is at risk.

Actual archival execution may be separately sequenced where justified.

19. Recording Direction

Zed SHALL:

Record this commission in programme history.
Inspect the established Fugue governance and skills.
Inventory the full .fugue/work/ estate.
Classify each artefact.
Identify authoritative owners.
Assess historical preservation requirements.
Produce the placement and reference-impact matrices.
Identify required Authority acts.
Return the complete WR-D1..D12 package.
Preserve all existing work artefacts unchanged.

No cleanup SHALL be executed under this commission.

20. Final Authority Direction

The Authority commissions a read-only Fugue work-state reconciliation and archival-readiness assessment.

The intended outcome is:

ACTIVE WORK IDENTIFIED.

COMPLETED EVIDENCE CLASSIFIED.

HISTORICAL PRESERVATION REQUIREMENTS ESTABLISHED.

CROSS-PROGRAMME OWNERSHIP VERIFIED.

RETIREMENT CANDIDATES JUSTIFIED.

REQUIRED AUTHORITY ACTS PREPARED.

WS-5 COMMISSIONING READINESS ASSESSED.

No file movement, deletion, archival execution or programme reopening is authorised.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01
Classification: READ-ONLY GOVERNANCE AND PRESERVATION ASSESSMENT
Scope: COMPLETE .fugue/work/ ESTATE
Cleanup authority: NONE
Historical modification: PROHIBITED
WS-5: NOT OPENED

End of Commission.
