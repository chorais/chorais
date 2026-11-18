DF-B
Node And Mesh Membership Model
Remediation Report

Act: ECOS-F Architecture Authority Remediation Act — DF-B
Mode: Targeted Remediation (MF-1 mandatory; MN-1…MN-3 optional)
Date: 2026-11-13
Candidate: .fugue/work/adr-candidates/DF-B-node-and-mesh-membership-model.md
Quality Review: 57/60 Strong ADR — CONDITIONAL PASS
Expected promotion: ADR-0143

═══════════════════════════════════════════════════════════════════

# Remediation Summary

```text
MF-1  MANDATORY — CLOSED
MN-1  OPTIONAL — INCORPORATED
MN-2  OPTIONAL — INCORPORATED
MN-3  OPTIONAL — INCORPORATED

No architectural change.
No semantic change.
No authority change.
No ownership change.
No routing change.
```

═══════════════════════════════════════════════════════════════════

# MF-1 Closure — Unratified Advertisement State "Inactive"

The finding: D-2/D-5/D-9 stated the Dormant advertisement posture as
"Inactive or Withdrawn", asserting an advertisement state that does
not exist in FF-B's ratified state set (Active or Withdrawn,
ADR-0142), contradicting the candidate's own unchanged-consumption
claim.

## Corrected occurrences

All occurrences of the form "Inactive or Withdrawn" were corrected to
the ratified state set. Three occurrences existed; three were
corrected:

```text
Occurrence 1 — D-2, Dormant state definition (was line 481)

  Before:  "participation withdrawn — lease withdrawn and
            advertisement Inactive or Withdrawn; the node may wake
            and re-participate without a new join."

  After:   "participation withdrawn — lease withdrawn and
            advertisement Withdrawn (a withdrawal event per FF-B's
            never-empty rule); the node may wake and re-participate
            without a new join."

Occurrence 2 — D-5, Dormancy definition (was line 854)

  Before:  "participation withdrawn — lease withdrawn and
            advertisement Inactive or Withdrawn; knowledge retained."

  After:   "participation withdrawn — lease withdrawn and
            advertisement Withdrawn (a withdrawal event per FF-B's
            never-empty rule; the ratified advertisement state set is
            Active or Withdrawn, consumed unchanged); knowledge
            retained."

Occurrence 3 — D-9, advertisement lifecycle paragraph (was line 1216)

  Before:  "transitioned per the sleep and dormancy postures (D-5 —
            held with reduced availability during Sleeping, Inactive
            or Withdrawn during Dormant); withdrawn at retirement or
            upon capability cessation"

  After:   "transitioned per the sleep and dormancy postures (D-5 —
            held Active with reduced availability during Sleeping,
            Withdrawn during Dormant); withdrawn at retirement or
            upon capability cessation"
```

## Verification performed

```text
"Inactive" occurrences remaining:   0   (grep-verified)
Fence parity:                       34 fences — even
Determination count:                11 — unchanged (D-1…D-11)
FF-B state usage:                   fully consistent with ADR-0142's
                                    ratified Active/Withdrawn set
```

The Sleeping posture is now explicitly expressed as an operational
posture of an Active advertisement (occurrence 3), and the Dormant
posture as an FF-B withdrawal event (occurrences 1–2) — both within
the ratified two-state set, both consistent with D-5's existing
wake semantics (lease re-allocation and advertisement re-activation as
new recorded acts).

## DR-01 exception closure

The quality review's registered exception RE-1 (the unratified "Inactive"
state reference) is eliminated by this remediation. DR-01 stands as
unqualified PASS.

═══════════════════════════════════════════════════════════════════

# MN-1 Incorporated — Dormant Wake And The ADR-0132 Trigger

Location: D-5, Dormancy wake semantics.

Added sentence: "Wake is re-participation under this lifecycle;
whether it fires the ADR-0132 Node Reconnection trigger is determined
by ADR-0132's trigger doctrine consumed unchanged — this record
extends the trigger set in neither direction."

Effect: the composition point ADR-0132's monitoring item O-3 watches
is now explicit. No trigger set change; no semantic change.

═══════════════════════════════════════════════════════════════════

# MN-2 Incorporated — Unreachable Observation Recording

Location: D-2, unplanned-transition discipline.

Added clarification: "…unreachability is observed, not declared: no
declaration by the node is required, and the observation of loss of
contact is itself recorded on the membership record as an
observed-state entry (the observation is the recorded act), preserving
ADR-0136 D-4's never-silent-replacement discipline."

Effect: D-2's observed-not-declared discipline and D-9/ADR-0136 D-4's
recorded-acts discipline are now explicitly reconciled. No state-set,
lifecycle or FF-C change.

═══════════════════════════════════════════════════════════════════

# MN-3 Incorporated — Bootstrap Registry-Access Dependency

Location: D-2, bootstrap paragraph.

Added sentence: "The registry-access dependency composes with the
deferred F10-OQ1/F10-FC8 registry venue: no registry artefact or venue
is created or presumed by this record (D-9), and the dependency is
operationally provisioned until that venue exists, in the same posture
as identity establishment (D-10)."

Effect: the bootstrap dependency list no longer implies a ratified
registry venue. F10-OQ1/F10-FC8 remain deferred unchanged; no registry
artefact created.

═══════════════════════════════════════════════════════════════════

# Remediation Integrity Record

## One correction-of-the-correction applied

During application of the MN-3 edit, the editor's fuzzy text matching
dropped the word "member." from D-2's line "Bootstrap is not a
membership state: the node is not yet a member." The defect was
detected by read-back validation, repaired to the exact original
wording, and re-verified. The candidate is textually intact.

## Validation performed

```text
Zero "Inactive" occurrences            VERIFIED (grep)
Fence parity even (34)                 VERIFIED
11 determinations present (D-1…D-11)   VERIFIED
All edited ranges read back            VERIFIED
Title and header unchanged             VERIFIED (untouched)
```

## Boundary verification

```text
D-3 architecturally unchanged          CONFIRMED
D-4 architecturally unchanged          CONFIRMED (untouched)
D-5 wording only — architecture, state set, disciplines unchanged
D-9 wording only — FF-C derivation, lease exclusion, lifecycle
    discharge unchanged
D-1, D-6, D-7, D-8, D-10, D-11         UNTOUCHED
Options/Drivers/Risks/ARs/Follow-On/   UNTOUCHED (no new findings)
Anti-Pattern sections
FF-B not extended                      CONFIRMED — two-state set intact
FF-C derivation unchanged              CONFIRMED (RB-02 honoured)
F10-OQ2 resolution unchanged           CONFIRMED (RB-03 honoured)
F10-OQ7 resolution unchanged           CONFIRMED (RB-03 honoured)
Routing ledger unchanged               CONFIRMED (2/0/28; RB-03)
No new doctrine, concerns, classes     CONFIRMED (RB-04 honoured)
No ownership decisions                 CONFIRMED
```

## Acceptance criteria assessment

```text
MF-1 eliminated                                    YES
No remaining unsupported advertisement state       YES
FF-B state usage fully consistent with ADR-0142    YES
Review-passed determinations unchanged in substance YES
No architectural change                            YES
No semantic change                                 YES
No authority change                                YES
No ownership change                                YES
No routing change                                  YES
```

═══════════════════════════════════════════════════════════════════

# Remediation Record

```text
DF-B
Node And Mesh Membership Model

REMEDIATION COMPLETE

MF-1 CLOSED
MN-1, MN-2, MN-3 INCORPORATED
DR-01 RE-1 EXCEPTION ELIMINATED

No architectural, semantic, authority, ownership or routing change.

Expected next artefact (per the Remediation Act):
  DF-B Review Validation Check
  — limited to MF-1 closure verification and MN-1…MN-3 review

Readiness determination, disposition and promotion remain
unauthorised until validation completes.

DF-C remains uncommissioned.
```
