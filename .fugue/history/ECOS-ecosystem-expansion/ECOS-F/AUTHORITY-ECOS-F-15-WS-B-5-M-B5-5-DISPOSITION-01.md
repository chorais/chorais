# AUTHORITY-ECOS-F-15-WS-B-5-M-B5-5-DISPOSITION-01
# F-MB25-A Craft Default Provenance Determination

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-WS-B-5-M-B5-5-DISPOSITION-01
Parent Workstream: AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01
Milestone: M-B5-5 F-MB25-A Determination
Status: DISPOSITION ISSUED

## 1. Disposition

PASS

F-MB25-A
RESOLVED

The Authority accepts the determination package and adopts:

OPTION B

REFUSE-AND-REQUIRE

as the governing resolution.

## 2. Findings Review

The Authority has reviewed:

WS-B-5-M5-D1-craft-default-provenance-survey.md, WS-B-5-M5-D2-provenance-default-usage-matrix.md, WS-B5-M5-D3-pi1-impact-assessment.md, WS-B-5-M5-D4-migration-impact-assessment.md and WS-B-5-M-B5-5-fmb25a-determination-review.md.

The Authority accepts the following evidence as decisive:

The production default surface
consists only of:

fa-perspective-000

fa-assertion-000


at a single Engram craft choke-point.

The Authority further accepts that:

No persisted programme estate
requires migration.


and that migration cost is therefore at its lifetime minimum.

## 3. DA-25-1
Architectural Justification

Disposition:

JUSTIFICATION EXPIRED

The Authority accepts the review finding that historical justification for the defaults has been superseded by:

DG-08 Runtime Enforcement

M-B2-3 Refusal Posture

M-B4-6 Cutover Discipline

M-B5-4 Provenance Completion


The defaults are no longer architecturally necessary.

## 4. DA-25-2
PI-1 Assessment

Disposition:

NO CURRENT VIOLATION

The Authority accepts the assessment that the existing behaviour does not presently violate PI‑1 because it is:

Explicitly disclosed

Governed

Pinned

Reviewed


However the Authority also accepts the identified residual tension:

The governance exemption
covers an unbounded class
of future artefacts.


This tension shall now be removed.

## 5. DA-25-3
Classification

Disposition:

PLACEHOLDER

The Authority accepts the finding that:

fa-perspective-000

fa-assertion-000


are:

Placeholders

not

Provenance

## 6. DA-25-4
Selected Option

Disposition:

OPTION B

REFUSE-AND-REQUIRE


ADOPTED.

The runtime shall no longer substitute:

fa-perspective-000

fa-assertion-000


when provenance is omitted.

Instead:

PerspectiveRef

KnowledgeRef


must be supplied explicitly.

Absence shall result in:

Typed ET-1 Refusal.

## 7. DA-25-5
Migration Determination

Disposition:

NO MIGRATION REQUIRED

The Authority accepts the evidence that:

No persisted programme estate
contains records requiring migration.


Implementation may therefore proceed directly to the new posture.

## 8. Runtime Determination

The Authority determines:

Default provenance generation
is no longer permitted.


Future Engram creation shall follow:

Explicit Provenance

or

Typed Refusal


only.

No third path is authorised.

## 9. Acceptance Criteria

The following become mandatory implementation outcomes:

CA-25-1

No runtime provenance defaults.

CA-25-2

Missing PerspectiveRef refused.

CA-25-3

Missing KnowledgeRef refused.

CA-25-4

No fabricated lineage introduced.

CA-25-5

Replay behaviour unchanged.

CA-25-6

No contract amendment required.

## 10. Workstream Impact

The Authority determines:

F-MB25-A

CLOSED


The carried finding is fully resolved.

No further review is required.

## 11. Authorisation

The Authority authorises implementation of:

Option B

Refuse-And-Require


under WS‑B‑5.

This implementation shall be completed before:

M-B5-6
Contract Fidelity Review


commences.

## 12. Authority Observation

The most important outcome is not the removal of two specific defaults.

It is the transition from:

Placeholder Provenance


to:

Explicit Provenance.


The Understanding Layer can now move toward a position where every lineage-bearing reference is intentionally supplied rather than silently substituted.

This is consistent with the broader trajectory established by:

DG-08

M-B2-3

M-B4-6

M-B5-4


and strengthens the auditability and explainability goals of ECOS‑F:15.

## 13. Preservation Alignment

This disposition shall be included in the future:

WS-B-5 Preservation Package


together with:

M-B5-1

M-B5-2

M-B5-3

M-B5-4

M-B5-5


evidence, assessments, migration analysis and propagation records.

The Authority therefore records:

F-MB25-A

RESOLVED

Option B Adopted.
