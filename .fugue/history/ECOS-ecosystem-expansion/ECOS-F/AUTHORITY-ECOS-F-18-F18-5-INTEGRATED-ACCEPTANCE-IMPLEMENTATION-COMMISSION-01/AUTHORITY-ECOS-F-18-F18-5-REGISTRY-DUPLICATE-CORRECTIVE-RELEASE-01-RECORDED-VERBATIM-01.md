# Recorded Verbatim — AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01

Recorded by Zed (FM-M7 Fugue-Fast) on 2026-12-24. Recorded verbatim, without
modification, as required by the instrument's own recording instructions (§9).
Entry verification: Lattice implementation baseline of record verified as
`9d370b0` (HEAD); the historical F18-5 MATERIAL-CONFLICT STOP return
(`F18-5-MATERIAL-CONFLICT-STOP-RETURN-01.md`, Chorais `44d41446`) preserved
untouched; the F18-4 implementation baseline of record `f6c1663` remains the
lineage ancestor of `9d370b0`. Scratch and the three flagged
external-provenance `*ALL_DELIVERABLES.md` aggregates untouched.

---

AUTHORITY ADJUDICATION: ECOS-F:18 F18-5 Material-Conflict STOP

Instrument: AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: ISSUED / BINDING / OPERATIVE

Disposition: MATERIAL-CONFLICT STOP ACCEPTED / BOUNDED CORRECTION AUTHORISED / F18-5 RESUMPTION CONDITIONALLY AUTHORISED / FINAL ACCEPTANCE RESERVED

1. Authority determination

The Authority ACCEPTS the F18-5 material-conflict STOP as correct and properly governed.

The reported behaviour reveals a genuine correctness defect in the accepted F18-4 registry publication contract.

The defect arises because two individually defensible operations produce an invalid combined result:

Publish re-stamps PublishedAt and recomputes the record digest.
Synchronisation interprets a changed digest at an unchanged revision as conflicting content.

Consequently, an otherwise identical duplicate publication can quarantine the publisher's own active record.

This violates the intended duplicate-idempotency guarantee.

Determination
Question	Authority decision
Is the observed behaviour a material defect?	YES
Is it a security escalation?	NO
Does it affect availability/correctness?	YES
Was the STOP required?	YES
May the test be weakened?	NO
May F18-5 continue without correction?	NO
Is a bounded predecessor correction justified?	YES

The historical F18-4 GREEN acceptance remains preserved, with the defect recorded as subsequently discovered during F18-5 integration.

2. Authorised corrective scope

The Authority authorises a narrowly bounded correction to:

internal/distregistry/store.go

Specifically, the equal-revision duplicate-publication handling within Publish.

Required behaviour

An identical publication at the same revision must be idempotent regardless of the process clock.

The implementation shall:

Inspect the existing stored record before re-stamping publication metadata.
Determine whether the incoming publication is semantically identical to the existing record.
Return the existing record unchanged when the publication is an identical duplicate.
Preserve the original PublishedAt.
Preserve the original digest.
Preserve the original revision.
Avoid creating a conflict or additional publication side effect.
Continue rejecting stale revisions.
Continue quarantining genuinely conflicting equal-revision content.
Preserve terminal withdrawal and revocation protections.
Preferred correction

Option B: Semantic-identical duplicate disposition.

This is preferred over a digest-only comparison because the defect itself originates from a timestamp-dependent digest difference.

Semantic identity must be evaluated against the accepted record contract, excluding only server-generated fields whose values would otherwise change solely because the publication was repeated.

The correction must not permit materially different capabilities, subject identities, trust references or other governed content to be treated as identical.

Implementation restriction

No broad registry redesign is authorised.

No changes to internal/distregistry/sync.go are authorised unless the existing code makes the minimal correction impossible. If so, STOP and return the required scope expansion.

3. Corrective acceptance gates

The following 12 gates are binding.

Gate	Requirement
DUP-COR-01	Existing defect reproduced under advancing clock
DUP-COR-02	Identical duplicate publication returns existing record
DUP-COR-03	Original publication timestamp preserved
DUP-COR-04	Original digest and revision preserved
DUP-COR-05	No conflict quarantine for identical duplicate
DUP-COR-06	No additional publication side effect
DUP-COR-07	Different content at equal revision remains conflicting
DUP-COR-08	Stale revision remains refused
DUP-COR-09	Terminal revocation/withdrawal protections preserved
DUP-COR-10	REG4-07, RI5-07 and SYNC-04 pass
DUP-COR-11	Relevant regression and preservation verified
DUP-COR-12	Corrective evidence and risk-register reconciliation complete

GREEN requires 12/12 PASS.

4. Mandatory corrective test matrix
Test	Required outcome
DUPX-01	Identical duplicate under fixed clock is idempotent
DUPX-02	Identical duplicate under advancing clock is idempotent
DUPX-03	Original PublishedAt unchanged
DUPX-04	Original digest unchanged
DUPX-05	Original revision unchanged
DUPX-06	No conflict record created
DUPX-07	No duplicate audit/publication side effect
DUPX-08	Different content at equal revision conflicts
DUPX-09	Lower revision rejected
DUPX-10	Revoked record cannot be resurrected
DUPX-11	Withdrawn record cannot be republished
DUPX-12	Synchronisation remains idempotent after duplicate publication

The existing TestRI507DuplicatePublicationDeterministic must be converted from captured-observation evidence into a genuine acceptance assertion.

It must not be deleted, bypassed or weakened.

5. F18-5 resumption authority

The Authority grants conditional resumption authority.

Zed may:

Implement the bounded correction.
Execute DUP-COR-01 through DUP-COR-12.
Execute DUPX-01 through DUPX-12.
Rerun REG4-07, RI5-07 and SYNC-04.
Execute the relevant registry, Mesh and integration regressions.
Record the corrective evidence.
Update LATTICE-F18-SEC-013.
Resume F18-5.4 through F18-5.6 if all corrective gates pass.
Direct-progression rule

No intermediate Authority acceptance is required between successful corrective verification and resumption of F18-5.

If all twelve corrective gates pass, Zed may proceed directly to the remaining F18-5 stages under the original issued commission.

If any gate fails or a broader predecessor change becomes necessary, STOP.

6. Security-risk register disposition

The existing register entry:

LATTICE-F18-SEC-013

shall remain the stable identifier for this defect.

Register:

.fugue/future/risks/LATTICE-F-18-SECURITY.md

Required update

Before correction:

LOW / OPEN / AUTHORITY ADJUDICATION REQUIRED

After successful correction:

LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE

Do not mark the risk CLOSED merely because corrective tests pass.

At the final F18-5 milestone return, Zed shall provide:

Corrective implementation commit.
DUP-COR evidence.
DUPX evidence.
REG4-07/RI5-07/SYNC-04 results.
Regression reconciliation.
Reciprocal future-concern references.
Proposed closure disposition.

The Authority will determine final closure.

7. Regression baseline

The current F18-5 STOP regression of record is:

Metric	Result
Top-level tests	2,054
Passed	2,050
Failed	1
Skipped	3
Subtests passed	1,835

The sole standing failure remains:

TestAbsenceGoldenEstate

Disposition: AB-3-ATTRIBUTED / CARRIED / NOT WAIVED.

The corrective return must reconcile all newly added tests against this baseline.

No unrelated regression is acceptable.

8. Preservation and exclusions

The correction does not authorise:

Changes to F18-1 identity.
Changes to F18-2 Trust Fabric.
Changes to F18-3 secure service.
Changes to WS-B-3 authority.
Changes to F18-4 Mesh authority semantics.
Changes to registry record schema.
Changes to protected ADRs or pins.
Public-network exposure.
Production federation.
New Chord or Engram semantics.
Lifting standing pauses.
Remote push.
ECOS-G opening.

The three flagged external-provenance aggregates remain untouched and reserved for separate adjudication.

9. Recording and execution

Zed shall:

Record this corrective instrument verbatim.
Preserve the historical F18-5 STOP return.
Verify the implementation baseline 9d370b0.
Reproduce the defect.
Implement the bounded correction.
Execute all twelve corrective gates.
Execute all twelve corrective tests.
Reconcile REG4-07, RI5-07 and SYNC-04.
Execute relevant regressions.
Update the security-risk register.
Verify reciprocal future-concern references.
Use exact per-path staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Resume F18-5 only after successful corrective verification.
Produce the complete F18-5 milestone evidence.
STOP at final F18-5 Authority review.
Final Authority Disposition

F18-5 MATERIAL-CONFLICT STOP: ACCEPTED.

F18-4 REGISTRY DUPLICATE DEFECT: CONFIRMED AS MATERIAL CORRECTNESS DEFECT.

BOUNDED CORRECTIVE IMPLEMENTATION: ISSUED / AUTHORISED.

DUP-COR-01..12 AND DUPX-01..12: MANDATORY.

F18-5 RESUMPTION: CONDITIONALLY AUTHORISED AFTER CORRECTIVE PASS.

F18-5 GREEN ACCEPTANCE: RESERVED.

ECOS-F:18 CLOSURE: RESERVED.

ECOS-G: NOT OPENED / NOT CHARTERED.

Signed: figurativelycthulhu

Adjudication rationale

The defect does not compromise authority or security, but it violates the registry's fundamental duplicate-publication contract and can make valid records unavailable.

Correcting it within Publish, while preserving synchronisation conflict detection and terminal revocation, is the smallest defensible intervention.

Conditional resumption avoids an unnecessary additional Authority round-trip while preserving the mandatory final acceptance gate.
