# AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01

**Recorded verbatim from Authority issue.**

AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01
Authority Execution Commission
Completed MVP Work-State Preservation, Historical Promotion and Reference Reconciliation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Parent assessment: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01
Governing disposition: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-DISPOSITION-01
Classification: Bounded historical preservation and conditional working-copy retirement
Status: DRAFT FOR AUTHORITY ISSUE
Priority: PRE-WS-5

1. Purpose

The Authority commissions execution of D-ACT-1.

The commission SHALL:

Preserve completed MVP execution evidence in the appropriate authoritative historical location.
Maintain byte-faithful copies of all authorised source artefacts.
Preserve the original commission and workstream attribution.
Establish durable old-to-new reference mappings.
Verify that all historical evidence remains discoverable.
Protect specialised ADR, FCQR and XM8 records.
Identify working copies eligible for retirement.
Execute retirement only after the prescribed preservation gates pass.
Produce a complete historical-preservation execution record.

The objective is to reduce completed working-state material without sacrificing evidence, provenance or governance.

No general Fugue archival convention is created by this commission.

2. Authority and Scope
2.1 Authorised population

The commission covers the 34 completed MVP commission directories identified in WR-D3, WR-D4 and WR-D10.

The authoritative source population SHALL be taken from the reconciliation inventory rather than reconstructed from directory naming patterns.

The population includes completed evidence relating to:

WS-1 execution realisation.
WS-4 parallelism and coordination.
WS-3 binding, interpolation, memory and output.
Chord language corrections.
Fixture-corpus preservation.
Aggregate-strategy implementation.
XM8 preservation.
ADR-0162 quality review and promotion.
MVP residual-concern reconciliation.
ECOS-J documentation future-concern preparation.

2.2 Scope control

Before execution, Zed SHALL produce a locked source-population manifest containing:

Exact source directory.
Every contained file.
SHA-256 digest.
Source commission.
Governing Authority disposition.
Intended historical destination.
Retention classification.

No additional directory may enter the execution population without Authority approval.

3. Explicit Exclusions

The following SHALL NOT be moved, modified or retired under D-ACT-1:

.fugue/work/adr-candidates/
Active ECOS-F-17 working material.
REGISTRY-ARCHITECTURE/
adr-extraction/
ECOS-F-15/16 cross-programme material.
semantic-matrix-capture.txt
DEMO-AL-MINI-1, pending ownership clarification.
.fugue/work/README.md
.fugue/work.txt
Any active or unclassified working artefact.

The existing ADR, FCQR and XM8 authoritative records remain in their established locations.

D-ACT-2 and D-ACT-3 are not executed by this commission.

4. Historical Destination

The Executor SHALL inspect the established Fugue history structure and select an existing permitted destination.

The preferred destination is within:

.fugue/history/CHORAIS-MVP-ER/

However, the Executor SHALL NOT assume that programme-history/ is an appropriate location for bulk execution evidence merely because Authority instruments are recorded there.

Before copying, Zed SHALL verify:

The permitted historical record classes.
Existing programme-history conventions.
Whether an evidence-specific historical location already exists.
Whether completed execution evidence may be promoted there.
Whether the proposed destination preserves project ownership.
Whether the operation conflicts with FM-M6 or Governance Core restrictions.

Mandatory stop condition

If the established Fugue governance does not permit the proposed destination, Zed SHALL stop and return a narrow destination determination.

No new historical record class or archive directory may be invented under this commission.

5. Gate DACT1-0: Pre-Execution Verification

Before any file is copied:

Governing Authority instruments recorded.
WR-D1..D12 accepted.
Source population verified against WR-D2.
Every source digest recomputed.
Differences from the WR-D2 baseline explained.
All source commissions confirmed complete.
No active commission included.
Historical destination validated.
Existing references inventoried.
ADR/FCQR/XM8 exclusions confirmed.
Git HEAD and working-tree status recorded.
All thirteen standing pauses checked.

Gate result

PASS required before historical preservation begins.

Any unexplained digest change blocks the affected population.

6. Phase A: Historical Preservation

The Authority authorises byte-faithful preservation of the approved source population.

For every artefact, Zed SHALL:

Preserve the original source path.
Copy the file into the authorised historical destination.
Preserve the original filename.
Preserve the source directory's commission identity.
Recompute the destination SHA-256 digest.
Compare source and destination digests.
Record the mapping.
Confirm the destination remains readable.
Confirm no unrelated historical record was modified.

Mandatory rule

A consolidated digest or summary does not replace the individual evidence artefacts.

All accepted individual evidence files must remain independently retrievable.

7. Reference Mapping

The Executor SHALL establish an additive historical reference map.

Each entry SHALL include:

Field	Requirement
Original path	Exact .fugue/work/ path
Historical path	Exact destination
Original digest	Source SHA-256
Preserved digest	Destination SHA-256
Commission	Originating commission
Authority	Governing acceptance or closure act
References	Known historical and current consumers
Preservation status	Verified / blocked
Working-copy status	Retained / retirement-eligible / retired

The map SHALL be machine-readable and human-readable.

Reference-integrity rules
Historical documents SHALL NOT be rewritten.
Existing Authority citations SHALL remain traceable.
ADR and FCQR references SHALL remain resolvable through the mapping.
XM8 evidence paths SHALL remain discoverable.
No reference may be silently discarded.

8. Specialised Preservation Riders
8.1 ADR-0162

The accepted ADR remains authoritative in:

docs/adr/

The commission MAY preserve the associated quality-review and lifecycle evidence.

It SHALL NOT:

Reopen CAND-0162.
Change ADR-0162 status.
Modify ADR numbering.
Re-run promotion.
Alter accepted ADR content.

8.2 Future concerns

The authoritative .fugue/future/ records remain unchanged.

Completed future-concern preparation evidence MAY be historically preserved.

No concern may be closed, reopened or reassigned.

8.3 XM8

The Executor SHALL preserve:

Freeze-digest ledgers.
Re-freeze requests.
Execution records.
Pre-edit manifest copies.
Historical digest chains.
Lockdown validation evidence.

The existing XM8 manifest SHALL NOT be modified.

8.4 Reproducibility

The RC-WS4-6 parser baseline and other accepted reproduction artefacts SHALL be preserved in full.

Their working copies SHALL remain until their continuing operational necessity has been separately determined.

9. Gate DACT1-A: Preservation Acceptance

Historical preservation SHALL be considered successful only when:

HP-01: Every authorised file has a destination.

HP-02: Every destination digest matches its source.

HP-03: No file is missing.

HP-04: No unauthorised file was added.

HP-05: Historical commission identity is preserved.

HP-06: Authority and acceptance references remain traceable.

HP-07: ADR and FCQR lifecycles remain unchanged.

HP-08: XM8 evidence is preserved.

HP-09: Reproducibility artefacts remain available.

HP-10: No historical document was rewritten.

HP-11: The reference map is complete.

HP-12: No unexplained source or destination drift remains.

Required determination

HISTORICAL PRESERVATION: VERIFIED.

If any requirement fails, the affected working population SHALL remain in place.

10. Phase B: Working-Copy Retirement Assessment

Following successful Phase A, Zed SHALL assess whether each preserved working population remains operationally necessary.

Mandatory checks

For each population:

Does an open commission still consume it?
Does a test or script reference the original path?
Does an ADR lifecycle require the working copy?
Does an open future concern depend on it?
Does XM8 preservation require it?
Is it needed for reproducibility?
Would removal invalidate an accepted citation?
Is the historical destination independently usable?

The Executor SHALL classify each population:

RETIREMENT-ELIGIBLE
RETAIN IN WORK
HOLD FOR AUTHORITY

Important restriction

Historical preservation does not automatically authorise retirement of the source copy.

11. Gate DACT1-B: Retirement Authority

The Authority establishes a conditional retirement boundary.

Working-copy retirement MAY proceed only where:

Gate DACT1-A has passed.
The population is explicitly listed as retirement-eligible.
All references are preserved through the accepted mapping.
No active consumer requires the original path.
No specialised lifecycle prohibits removal.
No unique evidence would be lost.
The final retirement manifest is recorded.

Mandatory safeguard

Any population with an unresolved dependency SHALL remain in .fugue/work/.

No directory may be partially deleted merely to obtain a cleaner working-state inventory.

If a population requires a further Authority determination, Zed SHALL hold it.

12. Retirement Execution

For populations satisfying DACT1-B, the Executor MAY retire the verified working copies.

Before removal:

Preserve a recoverable source snapshot.
Record the exact removal population.
Recompute source and destination digests.
Verify the reference mapping.
Confirm no unrelated file is included.

After removal:

Verify historical copies remain intact.
Verify the mapping resolves.
Verify Git status and diff.
Confirm no unrelated files were affected.
Record the resulting work-directory inventory.

No force deletion or broad wildcard cleanup is authorised.

13. Failure and Rollback

If a preservation or retirement operation fails:

Stop the affected wave.
Preserve the failure evidence.
Do not proceed to the next population.
Restore the previous working state where safe and authorised.
Recompute digests.
Record the discrepancy.
Return the failure for Authority disposition.

Rollback SHALL NOT rewrite accepted programme history.

14. Required Execution Waves
Wave 1: Closed MVP Workstreams
WS-1.
WS-3.
WS-4.

Wave 2: Completed Corrective and Governance Commissions
RC-FCP-1.
C-7a.
Chord fixture and parser work.
XM8 preservation.
ADR-0162 evidence.
MVP residual-register evidence.
ECOS-J documentation preparation.

Each wave SHALL complete its own preservation and reference checks before any working-copy retirement.

No cross-programme material enters these waves.

15. Required Deliverables

DACT1-D1: Final Source-Population and Digest Manifest.

DACT1-D2: Fugue Historical-Destination Authority Assessment.

DACT1-D3: Historical Preservation Execution Record.

DACT1-D4: Source-to-History Reference Mapping.

DACT1-D5: ADR, FCQR and XM8 Preservation Verification.

DACT1-D6: Reproducibility and Active-Dependency Assessment.

DACT1-D7: Historical Preservation Acceptance Matrix.

DACT1-D8: Working-Copy Retirement Eligibility Register.

DACT1-D9: Retirement Execution Record, where authorised.

DACT1-D10: Post-Execution Work-State Inventory.

DACT1-D11: Deviations and Rollback Report.

DACT1-D12: Authority Completion Recommendation.

16. Acceptance Matrix
Gate	Required outcome
DACT1-G1	Source population complete
DACT1-G2	Historical destination authorised
DACT1-G3	Byte-faithful preservation
DACT1-G4	Reference mapping complete
DACT1-G5	ADR/FCQR/XM8 protected
DACT1-G6	Reproducibility preserved
DACT1-G7	Retirement eligibility evidenced
DACT1-G8	No unauthorised removal
DACT1-G9	Historical records unchanged
DACT1-G10	Post-execution inventory reconciled

17. Stop Conditions

The Executor SHALL stop if:

The destination lacks governance authority.
A source digest differs unexpectedly.
A destination digest does not match.
An accepted citation cannot be preserved.
A source file is required by active work.
An ADR or FCQR lifecycle would be bypassed.
XM8 evidence would become unavailable.
Reproducibility would be weakened.
An unclassified file enters the population.
A working copy cannot be safely retired.
A standing pause prohibits the action.
A historical record would require retrospective modification.

No implicit scope expansion is permitted.

18. WS-5 Boundary

The Authority confirms that WS-5 commissioning is not dependent on completing physical archival.

If preservation encounters a governance or reference-mapping blocker, the affected population SHALL remain in work.

The Executor SHALL report the blocker without delaying unrelated WS-5 commissioning.

This commission does not open WS-5.

19. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Verify the source population.
Establish the authorised historical destination.
Execute Phase A preservation.
Verify all preservation digests.
Produce the reference mapping.
Assess Phase B retirement eligibility.
Retire only populations satisfying all applicable gates.
Preserve specialised lifecycle records.
Record the post-execution inventory.
Return DACT1-D1..D12 for Authority review.
Leave WS-5 unopened.

20. Final Authority Direction

The Authority commissions controlled historical preservation of completed Chorais MVP evidence.

The intended outcome is:

COMPLETED MVP EVIDENCE PRESERVED IN HISTORY.

SOURCE-TO-HISTORY REFERENCES RECONCILED.

ADR, FCQR AND XM8 RECORDS PROTECTED.

REPRODUCIBILITY MAINTAINED.

ELIGIBLE WORKING COPIES RETIRED ONLY AFTER VERIFICATION.

UNRESOLVED POPULATIONS RETAINED.

NO GENERAL FUGUE ARCHIVAL CONVENTION CREATED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01
Classification: BOUNDED HISTORICAL PRESERVATION EXECUTION
Source population: 34 COMPLETED MVP COMMISSION DIRECTORIES
Historical destination: SUBJECT TO GOVERNANCE VERIFICATION
Retirement: CONDITIONAL ON PRESERVATION AND DEPENDENCY GATES
Cross-programme transfer: NOT AUTHORISED
WS-5: NOT OPENED

End of Authority Commission.
