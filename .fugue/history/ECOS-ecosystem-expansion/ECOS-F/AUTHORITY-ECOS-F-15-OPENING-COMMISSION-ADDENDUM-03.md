# AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01
# ADDENDUM-03
# Candidate Artefact Retirement, Promotion and Authority Source Control

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-01
 Related Acts:

AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02
AUTHORITY-ECOS-F-15-D13-DISPOSITION-01
AUTHORITY-ECOS-F-15-D1-DISPOSITION-01
AUTHORITY-ECOS-F-15-D3-DISPOSITION-01

Status: ACTIVE ADDENDUM

## 1. Purpose

ECOS-F:15 now contains planning and determination artefacts that have:

Been commissioned

Been reviewed

Been dispositioned

Been adopted by Authority


The Authority determines that such artefacts shall no longer remain in an ambiguous state between:

Candidate

and

Authoritative Record.


This addendum establishes the formal lifecycle for:

Candidate Artefacts


during F:15 execution.

## 2. Artefact States

The Authority recognises three planning states.

State A
ACTIVE-CANDIDATE

Definition:

Work product

Draft

Planning material

Not yet adopted by Authority


Location:

.fugue/work/tranche-candidates/


Authority status:

NON-AUTHORITATIVE

State B
RATIFIED-AND-PROMOTED

Definition:

Candidate artefact

Reviewed

Dispositioned

Referenced by Authority act

Promoted into tranche records


Authority status:

AUTHORITATIVE


Location:

Tranche records

State C
HISTORICAL-CANDIDATE

Definition:

Original work candidate

Retained for provenance

Superseded by promoted copy


Authority status:

PROVENANCE ONLY


Location:

.fugue/work/tranche-candidates/

## 3. Candidate Retirement Rule

The Authority determines:

Once a candidate artefact
has been dispositioned
and promoted,

the promoted copy
becomes the authoritative source.


The original candidate remains:

Retained
Readable
Auditable


but ceases to be the authoritative reference.

## 4. Immediate State Transition

The following candidate artefacts are immediately transitioned.

CA-15-1

AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md

Transition:

ACTIVE-CANDIDATE
→
HISTORICAL-CANDIDATE


Authoritative copy:

Tranche-15-Understanding-Realisation/
AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md


Role:

Authoritative Planning Baseline

CA-15-2

WS-A-D13-confidence-behaviour-determination-pack.md

Transition:

ACTIVE-CANDIDATE
→
HISTORICAL-CANDIDATE


Authoritative copy:

Tranche-15-Understanding-Realisation/
WS-A-D13-confidence-behaviour-determination-pack.md


Role:

Authoritative Confidence Baseline

CA-15-3

WS-A-D1-mutability-law-determination-pack.md

Transition:

ACTIVE-CANDIDATE
→
HISTORICAL-CANDIDATE


Authoritative copy:

Tranche-15-Understanding-Realisation/
WS-A-D1-mutability-law-determination-pack.md


Role:

Authoritative Mutability Baseline

CA-15-4

WS-A-D3-signal-class-determination-pack.md

Transition:

ACTIVE-CANDIDATE
→
HISTORICAL-CANDIDATE


Authoritative copy:

Tranche-15-Understanding-Realisation/
WS-A-D3-signal-class-determination-pack.md


Role:

Authoritative Signal Baseline

## 5. Historical Candidate Marking

The Authority directs that historical candidate artefacts shall carry metadata equivalent to:

Status:
HISTORICAL-CANDIDATE

Superseded By:
<Authoritative Tranche Copy>

Authority Act:
<Ratifying Act>

Ratification Date:
<Date>


The purpose is to prevent accidental reuse of obsolete planning copies.

## 6. Future Promotion Rule

For the remainder of F:15:

Candidate Artefact
+
Authority Disposition
+
Promotion

=
Mandatory Retirement Review


No candidate artefact shall remain:

ACTIVE-CANDIDATE


once it has become part of an adopted Authority position.

## 7. Exclusions

This addendum does not automatically apply to:

Independent experiments

Design sketches

Demonstrations

Uncommissioned work items


including:

DEMO-AL-MINI-1-chord-visualise-mermaid.md


which remains:

ACTIVE-CANDIDATE


until separately commissioned, adopted, deferred or archived.

## 8. Preservation Alignment

The Authority directs that the next preservation grant shall include:

AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01

WS-A-D13-confidence-behaviour-determination-pack
AUTHORITY-ECOS-F-15-D13-DISPOSITION-01

WS-A-D1-mutability-law-determination-pack
AUTHORITY-ECOS-F-15-D1-DISPOSITION-01

WS-A-D3-signal-class-determination-pack
AUTHORITY-ECOS-F-15-D3-DISPOSITION-01

AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02

AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03


as a single authoritative WS-A preservation unit.

## 9. Authority Intent

The Authority determines that:

The planning phase of F:15
is complete.

The semantic-gating phase
of F:15 is complete.

The promoted WS-A artefacts
form part of the permanent
F:15 programme record.


From this point forward:

The tranche-candidate copies
exist as provenance.

The tranche-record copies
exist as authority.


This distinction shall remain in force for the remainder of ECOS-F:15.
