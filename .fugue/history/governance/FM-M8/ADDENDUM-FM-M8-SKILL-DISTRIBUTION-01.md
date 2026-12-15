# FM-M8 Ratification Addendum — Authority Addendum Recorded Verbatim

**Record ID:** FM-M8-SKILL-DISTRIBUTION-01 (addendum to AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01)
**Series:** Fugue Model methodology amendments (FM-M series)
**Recorded:** 2026-12-15
**Authority source:** figurativelycthulhu — addendum supplied verbatim, 2026-12-15
**Placement:** `.fugue/history/governance/FM-M8/` — alongside its parent ratification disposition
**Standing of this record:** verbatim reproduction only; no interpretation added. The addendum binds the separately issued implementation commission (`AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01`, prepared in DRAFT at the parent's §14 direction) to dual-repository synchronisation. It does not itself authorise skill modification.

---

## Verbatim Addendum

ADDENDUM FM-M8-SKILL-DISTRIBUTION-01
Authority Addendum: Fugue Governance Skill Synchronisation and Distribution Integrity

Parent instrument: AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Fugue Methodology
Methodology marker: FM-M8
Classification: Binding implementation and distribution-alignment addendum
Status: DRAFT FOR AUTHORITY ISSUE

Implementation authority: Limited to the FM-M8 governance amendments already ratified, applied consistently across both repositories.

1. Purpose

The Authority directs that all FM-M8 changes to Fugue governance skills in the Chorais repository SHALL also be applied to the corresponding distributable skills in the standalone Fugue repository.

The relevant repositories are:

Chorais working integration:

chorais/.agents/skills/<skillname>/

Fugue distribution repository:

fugue/agents/

The missing leading dot in fugue/agents/ is intentional.

The standalone Fugue repository is the distribution source for subsequent end-user dissemination.

The objective is to prevent governance divergence between the locally integrated skills and the distributable Fugue skills.

2. Binding Synchronisation Requirement

For every FM-M8 skill amendment, Zed SHALL:

Identify the corresponding skill in both repositories.
Record the pre-change version and digest of each affected file.
Apply the ratified FM-M8 amendment to the Chorais integration.
Apply the equivalent amendment to the Fugue distribution source.
Verify semantic equivalence.
Identify and justify any repository-specific differences.
Execute applicable skill validation in both repositories.
Record the resulting digests and Git commits.

A successful Chorais-local skill amendment alone SHALL NOT satisfy FM-M8 implementation acceptance.

3. Mandatory Surface Assessment

The initial assessment SHALL cover:

Chorais integration	Fugue distribution counterpart
.agents/skills/fugue-governance/SKILL.md	Corresponding governance skill under fugue/agents/
.agents/skills/fugue-governance/work-model.md	Corresponding Work Model
.agents/skills/fugue-tranche-open/SKILL.md	Corresponding tranche-opening skill
.agents/skills/fugue-reconcile/SKILL.md	Corresponding reconciliation skill

The Executor SHALL discover and verify the actual Fugue repository paths before modifying files.

No counterpart path may be invented from naming assumptions.

The existing .fugue/work/README.md remains a Chorais-specific recording surface unless the standalone Fugue repository has an equivalent governed document.

4. Distribution Equivalence

The Authority distinguishes:

Exact equivalence

Where both files serve the same purpose and contain no repository-specific configuration, their substantive content SHOULD be identical.

Semantic equivalence

Where repository paths, configuration or installation context legitimately differ, Zed SHALL demonstrate that:

The same FM-M8 requirements are enforced.
The same governance restrictions apply.
The same lifecycle decisions are required.
No implementation authority is weakened.
No specialised-record protections are lost.

Repository-specific differences SHALL be documented, not silently normalised.

5. Implementation Order

Zed SHALL:

Verify both repository baselines.
Inspect the established Fugue skill-maintenance and distribution procedures.
Identify corresponding skill files.
Prepare the FM-M8 changes against the ratified directive.
Apply the changes through the existing skill-maintenance process.
Validate the Chorais integration.
Validate the Fugue distribution version.
Compare the resulting implementations.
Record any differences.
Return the combined implementation evidence.

If Fugue's established distribution process prescribes a different update order, that process SHALL take precedence.

No new synchronisation or publication process is authorised.

6. Acceptance Matrix
ID	Requirement
FM8-SD-01	Both repositories identified and verified
FM8-SD-02	Existing distribution procedure inspected
FM8-SD-03	Every modified Chorais skill has a verified Fugue counterpart
FM8-SD-04	Ratified FM-M8 requirements implemented in both
FM8-SD-05	Semantic equivalence demonstrated
FM8-SD-06	Repository-specific differences documented
FM8-SD-07	Existing Fugue governance preserved
FM8-SD-08	ADR, FCQR and XM8 protections unchanged
FM8-SD-09	Skill validation passes in both repositories
FM8-SD-10	No unrelated skill modification
FM8-SD-11	Pre-change and post-change digests recorded
FM8-SD-12	Git provenance recorded separately for each repository
FM8-SD-13	No remote push performed
FM8-SD-14	Distribution readiness assessed

All fourteen criteria are mandatory.

7. Stop Conditions

The Executor SHALL stop and return to the Authority if:

A corresponding distributable skill cannot be identified.
The repositories contain conflicting authoritative skill versions.
The existing distribution process prohibits the proposed amendment.
Semantic equivalence cannot be demonstrated.
A change requires modification outside the ratified FM-M8 scope.
Existing Fugue governance would be weakened.
A specialised lifecycle would be bypassed.
A distribution or packaging change requires additional authority.

No unilateral replacement of one repository's skills with the other's is authorised.

8. Required Deliverables

SD-D1: Dual-Repository Baseline and Skill Inventory.

SD-D2: Skill Counterpart Mapping.

SD-D3: FM-M8 Implementation and Equivalence Matrix.

SD-D4: Chorais Integration Validation.

SD-D5: Fugue Distribution Validation.

SD-D6: Repository-Specific Difference Register.

SD-D7: Dual-Repository Digest and Commit Record.

SD-D8: Distribution Readiness and Authority Completion Recommendation.

9. Publication Boundary

The Authority authorises local implementation and validation in both repositories.

The Authority does not authorise:

Remote Git pushes.
Package publication.
Skill distribution to end users.
Release tagging.
Unrelated skill upgrades.
Changes to the accepted FM-M8 architecture.

Publication and dissemination remain subject to their established release governance.

10. Final Authority Determination

The Authority determines:

FM-M8 SKILL ALIGNMENT: MANDATORY.

CHORAIS INTEGRATION AND FUGUE DISTRIBUTION: BOTH IN SCOPE.

EXISTING DISTRIBUTION PROCEDURES: BINDING.

SEMANTIC EQUIVALENCE: REQUIRED.

DUAL-REPOSITORY VALIDATION: REQUIRED.

REMOTE PUSH AND PUBLICATION: NOT AUTHORISED.

FM-M8 IMPLEMENTATION ACCEPTANCE: CONDITIONAL ON BOTH REPOSITORIES.

Sign-off

Authority: figurativelycthulhu
Addendum: FM-M8-SKILL-DISTRIBUTION-01
Parent: AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01
Classification: BINDING DUAL-REPOSITORY IMPLEMENTATION CONTROL
Distribution: LOCAL VALIDATION ONLY
Additional architectural authority: NONE

End of Authority Addendum.
