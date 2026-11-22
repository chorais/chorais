# ECOS-F:5 Opening Determination
# Tranche Opening Authority Act (recorded)

Recorded in the ECOS-F programme record at the direction of the
Authority. Act text as issued:

---

# AUTHORITY ACT
# ECOS-F:5 Opening Determination
# Tranche Opening Authority Act

## Authority Intent

The Authority records that all prerequisite activities required for
opening review have completed.

The Authority further records:

```text
ECOS-F:4 CLOSED
```

with:

```text
CP-1 ACHIEVED
M-2 ACHIEVED
Independent Validation PASSED
0 Closure Blockers
```

and that all post-closure governance activities required for ECOS-F:5
have now concluded.

The Authority has reviewed:

- Opening Readiness Review (Outcome B accepted).
- Charter Evaluation (accepted and closed).
- Charter Redraft (completed).
- X-12 Estate Policy Pack Disposition (accepted).
- Charter Approval Evaluation (completed).
- Charter Approval Determination (approved).
- G-7 Layer-2 Validation Posture Amendment (approved and recorded).
- Opening gate status.

The Authority now determines whether ECOS-F:5 shall transition from:

```text
NOT OPENED
```

to:

```text
OPEN
```

## Opening Findings

### Finding O-1
### Charter Status

The Authority records that:

`ECOS-F-5-charter.md`

is approved as the authoritative charter for ECOS-F:5 subject to the
adopted amendments AM-1 through AM-3.

**Determination**

Charter Status — APPROVED

### Finding O-2
### Milestone Status

The Authority records that:

M-3
Semantics Executable

has been approved as the tranche milestone.

**Determination**

M-3 — ESTABLISHED

### Finding O-3
### Certification Status

The Authority records that:

CP-2
Behaviour & Semantics Certification

has been approved as the tranche certification boundary.

**Determination**

CP-2 — ESTABLISHED

### Finding O-4
### Opening Gates

The Authority reviews gate status.

```text
OG-1  DISCHARGED
OG-2  DISCHARGED
OG-3  DISCHARGED
OG-4  DISCHARGED
```

OG-1 was discharged through X-12 disposition.

OG-2 was discharged through the G-7 Layer-2 Validation Posture
Amendment.

OG-3 was discharged through adoption of the B-2 overlap
reconciliation.

OG-4 was discharged through charter approval.

**Determination**

Opening Gates — SATISFIED

### Finding O-5
### Readiness Posture

The Authority accepts the previously verified position that:

- runtime substrate exists;
- persistence substrate exists;
- certification substrate exists;
- provider-equivalence substrate exists;
- repository-truth substrate exists;
- behavioural work can begin without reopening any ECOS-F:4
  obligation.

**Determination**

Readiness Posture — VERIFIED

## Tranche Establishment

The Authority hereby establishes:

ECOS-F:5
Behaviour & Invariants

as the active ECOS-F tranche.

### Classification

```text
Execution Tranche

Behaviour & Invariants

Runtime-Capable
Model-Consuming
Semantics-Activating
Non-Realising
```

as defined by the approved charter.

## Opening State

Programme transition:

```text
FROM

ECOS-F OPEN · INTER-TRANCHE

TO

ECOS-F OPEN · ACTIVE-TRANCHE

ACTIVE TRANCHE:
ECOS-F:5
```

## Inherited Position

The Authority records inherited tranche inputs:

```text
Register Revision 11

42 Implemented
0 Derived
0 Staged
1 Determined
43 Total
```

```text
CP-1 ACHIEVED

M-2 ACHIEVED & VERIFIED

CP-2 ESTABLISHED

M-3 TARGET ESTABLISHED
```

## Constraints

The following remain binding:

```text
C-1  All thirteen standing pauses remain unlifted.
C-2  Serial commissioning remains mandatory.
C-3  Register Revision 11 remains authoritative.
C-4  CP-1 remains the certification floor.
C-5  No work unit self-accepts.
C-6  Schema ≠ Governance remains binding.
C-7  Engines Propose, Governance Decides remains binding.
C-8  ECOS-F:6, ECOS-F:7, ECOS-F:8 and successors remain unopened.
```

## Initial Work Unit Authority

The Authority hereby authorises commissioning activity for:

ECOS-F:5:0
Layer-2 Framework & Corpus Extension Establishment

as defined by the approved charter.

No subsequent ECOS-F:5 work unit is authorised by this act.

Each remains subject to separate commissioning acts.

## Opening Determination

The Authority determines that:

ECOS-F:5
Behaviour & Invariants

is now:

OPEN

and becomes the active execution tranche of ECOS-F.

## Final Determination

```text
ECOS-F:5 — OPEN.

M-3 — ACTIVE TRANCHE MILESTONE.

CP-2 — ACTIVE CERTIFICATION BOUNDARY.

OG-1 — DISCHARGED.
OG-2 — DISCHARGED.
OG-3 — DISCHARGED.
OG-4 — DISCHARGED.

Programme State Transition Approved.

ECOS-F OPEN · INTER-TRANCHE
                ↓
ECOS-F OPEN · ACTIVE-TRANCHE
Active Tranche: ECOS-F:5
```

## Next Authority Activity

ECOS-F:5:0 Commissioning Authority Act

for:

Layer-2 Framework & Corpus Extension Establishment

under the approved ECOS-F:5 charter and serial commissioning
governance.

---

## Recording Note

This act is recorded verbatim as issued. Recording was performed by
the agent as an act of programme-record keeping directed by the
Authority; it grants no authority of its own. The act's grants,
recorded for traceability:

- A2 (substantive): ECOS-F:5 Behaviour & Invariants — OPEN; active
  tranche established; programme state ECOS-F OPEN ·
  INTER-TRANCHE → ACTIVE-TRANCHE; M-3 established as active-tranche
  milestone; CP-2 established as active certification boundary;
  OG-1..OG-4 all recorded DISCHARGED; findings O-1..O-5 recorded.
- A3 (preconditions): all satisfied via the recorded discharge of
  OG-1 (X-12 Disposition Review), OG-2 (G-7 Layer-2 Validation
  Posture Amendment), OG-3 (B-2 reconciliation adopted by the
  Charter Approval Determination) and OG-4 (Charter Approval
  Determination).
- A1: none required — all thirteen standing pauses carried unlifted
  per act constraint C-1.

Execution performed in **direct-act mode** (ECOS-F:4 opening
precedent), not via a full `fugue-tranche-open` run. Deviations and
their equivalents, recorded rather than fabricated away:

1. **No tranche DECOR anchor created.** ECOS-F:4 was likewise opened
   in direct-act mode with no DECOR anchor (unlike ECOS-F:2/F:3,
   which hold DECOR-ECOS.8/.9 from full skill runs). The opening act
   itself is the authoritative opening record; the tranche-map entry
   carries the transition state. If the Authority later directs the
   full `fugue-tranche-open` treatment, that remains available.
2. **No tranche-local state directory created** (no
   `Tranche-5-Behaviour-Invariants/` under `ECOS-F/state/` or the
   history record). Per the ECOS-F:4 precedent, the tranche-local
   record directory is created when the first work-unit records
   exist. Active-tranche state is carried by `tranche-map.md`; the
   charter of record is
   `ECOS-F/ECOS-F-5-charter-revision-package/ECOS-F-5-charter.md`
   (APPROVED, AM-1..AM-3 incorporated), whose provenance supersedes
   the Tranche-4 `SUCCESSOR_TRANCHE_CHARTER.md` DRAFT (retained
   unmodified).
3. **`prior-tranche.md` unchanged.** It continues to record ECOS-F:4
   as the inter-tranche reference; supersession occurs at ECOS-F:5
   closure.
4. **The opening act does NOT commission ECOS-F:5:0.** Per Initial
   Work Unit Authority, it authorises *commissioning activity* only;
   the work unit itself requires the separate ECOS-F:5:0
   Commissioning Authority Act.

State updates performed at recording time: this record; charter
annotations (`ECOS-F-5-charter.md` — status line, status OG listing,
post-issuance annotation, Opening-Gate Preconditions gate-posture
annotation); `tranche-map.md` (heading census, ECOS-F:5 entry block,
opening-confidence bullet). Historic NOT-OPENED statements elsewhere
were superseded by dated annotations, not rewritten. `docs/adr/`,
`programme-decor.md` and all other-tranche records untouched.

Programme position after this act: **ECOS-F OPEN ·
ACTIVE-TRANCHE — active tranche ECOS-F:5 (Behaviour & Invariants);
ECOS-F:5:0 NOT commissioned** (next authority activity: ECOS-F:5:0
Commissioning Authority Act). All thirteen standing pauses remain
unlifted.
