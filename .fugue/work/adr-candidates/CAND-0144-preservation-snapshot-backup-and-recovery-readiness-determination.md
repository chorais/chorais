# Readiness Determination
## CAND-0144 — Preservation, Snapshot, Backup and Recovery

**Determination Stage:** Readiness Determination
**Target Promotion Identifier:** ADR-0137
**Commissioning Basis:** Successful Quality Review (48/50 PASS, DR-01 PASS) and Verified Remediation (F-1/F-2)
**Review Date:** 2026-11-12
**Commissioned By:** ECOS-F Architecture Authority (Readiness Determination Commission, Wave 12)

---

# Determination Inputs

## Candidate Artefacts

```text
Candidate               .fugue/work/adr-candidates/CAND-0144-preservation-
                        snapshot-backup-and-recovery.md
                        (1,706 lines post-remediation; 88 fences — even;
                        all 11 canonical sections in order;
                        Determinations 1–12; CM-5 provenance block;
                        options O-1…O-5 distinct from alternatives
                        AR-1…AR-6)

Quality Review          .fugue/work/adr-candidates/CAND-0144-preservation-
                        snapshot-backup-and-recovery-quality-review.md
                        (48/50 PASS; DR-01 PASS; AP-01…AP-10 none found;
                        findings F-1 Major contract-compliance,
                        F-2 Minor clarification)

Remediation Record      The remediation act executed against the
                        candidate; both remediations re-tested
                        independently in this determination
```

## DECOR Status

```text
No DECOR Assessment Present.
Path A applies (quality-only determination).
```

## Inputs Consumed

```text
Ratified corpus         docs/adr/ADR-0115 … ADR-0136 (twenty-two records,
                        consumed by reference); particular attention paid
                        to ADR-0115, ADR-0122, ADR-0128, ADR-0133,
                        ADR-0134, ADR-0135 and ADR-0136 per the
                        commission

Register                ECOS-F-01 … ECOS-F-05; Register Reconciliation
                        Act 2026-01

Source                  F:12 Knowledge Lifecycle and Storage — unratified
                        corpus, consumed by reference only; verified in
                        this determination that no source material is
                        ratified or promoted herein
```

## Quality Record

```text
Total Score             48 / 50
Determination Band      40–50 → PASS — Strong ADR (AS-T1-D3 §18)
DR-01                   PASS
Anti-Patterns           AP-01…AP-10 — none found
Critical Findings       None
Major Findings          One (F-1) — remediated and re-tested below
Minor Findings          One (F-2) — remediated and re-tested below
```

## Remediation Re-Test (independent)

```text
F-1  Estate-Onboarding Classification Support — VERIFIED LANDED
     R-1 Context correction: the routed-contract enumeration
         (Context) now lists the full ADR-0136 Determination 12
         obligation set, including "estate-onboarding classification
         support for adopting estates (the adoption posture)" —
         verified against ADR-0136 Determination 12's routed text
         verbatim.
     R-2 Onboarding execution block: present in Determination 12 as
         its lead execution statement. Four doctrine elements
         verified:
         - existing records enter the persistence envelope by their
           recorded grade at adoption under ADR-0136's adoption
           posture (ADR-0136 Determination 3); contract-grade
           records enter Tier 1 and are covered by the backup
           discipline; no reclassification occurs;
         - the estate's first verification-gated backup
           (Determination 4) establishes the recovery baseline,
           with recovery eligibility fail-closed until one exists;
         - retention enforcement (Determination 10) attaches to
           recorded policy wherever and whenever recorded, with
           silence retaining under the fail-closed-toward-
           preservation posture;
         - no retroactive doctrine change — no new grade, no new
           lifecycle state, no new governance class, no new
           preservation tier; ADR-0136 remains authoritative.
     R-3 Execution-claim alignment: Determination 12's ADR-0136
         boundary-preservation line now reads "executed by
         Determinations 2–10 and by the estate-onboarding execution
         herein (Determination 12)" — the claim is now true of the
         body; the mismatch the quality review identified is
         removed.
     Regression probe: the block creates no new preservation tier,
     no new grade, no new lifecycle state and no new governance
     class; ADR-0136's adoption posture is consumed, not restated
     as new doctrine.

F-2  Archive Reference Recovery Seam — VERIFIED LANDED
     Determination 5's recovery-inputs block, archive-references
     entry, now states: an archive reference is a recovery input
     only against preserved archive state; a reference whose target
     cannot be verified is reported, never silently skipped; and
     recovery never substitutes active-state reconstruction for
     archived material. Fail-closed behaviour is consistent with
     the block's existing posture ("recorded state — nothing
     else").
     Regression probe: the seven-step restoration ordering is
     unchanged; the never-recomputes list is unchanged; the other
     three recovery inputs are unchanged; Recovery ≠ Rehydration is
     unchanged. The edit extended one entry only.

Post-remediation integrity: 88 fences (even); 12 determinations with
numbering unchanged; all 11 canonical sections in unchanged order;
provenance block untouched; no other text moved (heading-line and
line-count verification performed).
```

---

# Readiness Findings

## RD-01 Preservation Identity Integrity — PASS

Determination 1's identity is complete and stable. The four
separations are structural: Preservation ≠ Storage (the synchronic/
diachronic distinction with the explicit seam — preservation takes
recorded state as its sole input and produces either restored
recorded state or an act record); Preservation ≠ Governance (Not A
Governance Act — only the governance-bound outcomes carry authority,
under ADR-0136/ADR-0124); Preservation ≠ Visibility (Not A Visibility
Mechanism — classifications preserved as recorded, evaluated at
access); Preservation ≠ Trust (Not A Trust Input — records restored
as recorded, no preservation act is a trust, alignment or capability
signal). The special verification holds structurally: preservation
cannot create authoritative state — the D-1 seam block states the
output of preservation is either the recorded state restored or a
record of a preservation act, never new authoritative state, and the
staging estate reinforces it (nothing authoritative lives only in
staging; staging is never an authority). The six negations and the
F:12.7 division of roles are ratified without extension.

## RD-02 Persistence-Tier Envelope Integrity — PASS (Primary Focus Ordered)

Determination 2's four-tier envelope is coherent and stable: Tier 1
Authoritative Knowledge must-persist (failure = knowledge loss), Tier
2 Materialised Understanding should-persist (failure = understanding
drift), Tier 3 Operational Knowledge optional and regenerable, Tier 4
Runtime State transient. Both special verifications hold: Persistence
Tier ≠ Storage Tier is a structural two-axes rule with concrete
cross-axis examples (a Tier 1 record in the Archive storage tier
remains Tier 1 material; a Tier 3 artefact in Hot remains
regenerable), and Envelope ≠ Reclassification is the explicit
one-directional mapping ("the envelope sizes preservation, it never
reclassifies") with no reverse mapping. The F-1 onboarding execution
is consistent with the envelope: records enter by their recorded
grade; onboarding creates no tier.

## RD-03 Snapshot And Backup Integrity — PASS

Determinations 3 and 4 remain coherent post-remediation. The manifest
(metadata, counts, versions, dependency ordering, archive references)
governs the six snapshot layers whose contents match F:12.5 verbatim,
with the governance layer's extension to the ADR-0136 record families
explicitly grounded in the ratified classification. Verification
gates are fail-closed ("eligibility is determined by verification,
never by recency, convenience or availability"). The lattice boundary
and mesh coordination are unchanged: meshes coordinate, lattices are
the authoritative backup boundary, coordination changes no membership
and creates no cross-lattice authority. Both special verifications
remain structural: Snapshot ≠ Authoritative State (capturing never
makes the copy authoritative) and Unverified Backup ≠ Recovery Input.

## RD-04 Recovery Mechanics Integrity — PASS (Primary Readiness Focus)

Determination 5 is intact and now seam-closed. The seven-step
restoration ordering (Assertions → Relationships → Collections →
Engrams → Governance → Exchange State → Operational) is unchanged,
manifest-ordered with completeness verification. All six ADR-0136
constraints remain executed verbatim as binding mechanics
constraints, each grounded in its corpus source: no re-evaluation of
trust (ADR-0134), no re-derivation of status (ADR-0117), no
re-classification of visibility (ADR-0133), no re-acceptance
(ADR-0124), no resurrection (ADR-0136 D-6/7/9; ADR-0135), no silent
regeneration (Determination 8 herein). All five special verifications
hold: Recovery ≠ Rehydration (drawn structurally — recovery returns
the estate to what its records record, rehydration changes what
participates); archived material restored as archived, never as
active; partial recovery fails closed (absent layers are absent,
never presumed, never synthesised); and, post-F-2, archive references
require preserved targets and unverifiable targets are reported —
recovery never substitutes active-state reconstruction for archived
material.

## RD-05 Archive Participation Integrity — PASS

Determination 6's five-surface exclusion envelope is complete and
unchanged: Discovery (pipeline untouched — a participation boundary
on inputs, not a pipeline stage), Understanding (Synthesis consumes
active knowledge), Subscriptions (no matching against archived
artefacts), Re-Evaluation (the ADR-0132 trigger set is closed and not
extended by archive state), Placement (DF-C consumed read-only). All
three special verifications remain structural: Archive ≠ Deletion
(archived knowledge remains authoritative; deletion is the
exceptional governance-authorised dark-recorded act), Archive ≠
Visibility Demotion (no archive state is ever a visibility input),
Archive ≠ Governance Signal (no authority, acceptance, trust or
capability signal). The governance carve-out stands: governance
always sees its own records, with ADR-0133's evaluation-at-access
applying unchanged. Archived artefacts remain authoritative — stated
in the determination itself.

## RD-06 Rehydration Integrity — PASS

Determination 7 is unchanged and complete. Governance authorisation
is explicit (rehydrate ≠ governance-free; ADR-0136 consumed verbatim);
participation restoration is scoped exactly (the five excluded
surfaces re-include; storage tier moves; lifecycle state resumes as
recorded); no re-adjudication is enforced (identity, canonical
content, authority, acceptance, classification, provenance and
governance history invariant, exactly as recorded). All four special
verifications hold: Rehydration ≠ Recovery (separate,
governance-authorised act); no re-acceptance; no re-classification;
no trust re-evaluation. The never-list additionally closes
resurrection (a dark record is terminal — deleted knowledge has no
archive state to rehydrate from) and visibility widening, with the
act record binding who authorised, when and what.

## RD-07 Engram Regeneration And Drift — PASS (Highest-Risk Readiness Surface)

Determinations 8 and 9 form a coherent operational model: regeneration
replaces only the materialised Tier 2 artefact, performed by Synthesis
per the ratified stewardship seam, always recorded (a regeneration
without its act record is prohibited), never an acceptance act, with
the record material (derivation instructions, understanding
provenance, Understanding Events) preserved and the replaced Engram's
history persisting. The F12-OQ5 disposition is complete at its
architectural grade: admissible evidence is recorded understanding
material only; the comparison produces a recorded drift observation;
routing is to review candidacy (lifecycle review under ADR-0136,
Synthesis refresh under the ADR-0115 seam, mesh re-evaluation only
under ADR-0132's closed trigger set) — never auto-correction. All
three confirmations hold: No Silent Regeneration, No Auto-Correction,
No Semantic Drift (the never-block closes acceptance state, Fact
Status, knowledge, visibility classifications and trust records).
Special verification holds: CAND-0144-NQ1 (formal drift-comparison
standards) is recorded as deferred and unowned with an explicit
no-discharge bar — no successor may treat the metric question as
discharged by this record. The resolution is honestly bounded, not
silently closed.

## RD-08 Retention Enforcement Integrity — PASS

Determination 10 is unchanged and coherent: recorded policy is
materialised into evaluation schedules as a faithful execution, never
an amendment; enforcement never decides (governance-record disposal
is a governance act — enforcement may surface candidates and never
performs disposal); enforcement never changes doctrine (no grade,
tier, lifecycle state, classification, trust record or governance
state change; not a lifecycle actor); enforcement fails closed toward
preservation (absent or ambiguous policy or evaluation failure ⇒
retain; silence retains; errors recorded, never silent). Dark-tier
handling remains the F12-OQ3 operational dimension executed: dark
records persist as governance records, disposal is a governance act
with its own act record, and no enforcement schedule may dispose a
dark record without the governance act behind it. Silence Retains and
governance-records-disposed-only-by-governance-act are explicit.

## RD-09 ADR-0128 Obligation Execution — PASS (Commission-Directed Focus)

Determination 11 executes Observation O-3 without semantic change.
The load-discipline surface (rates, quotas, backpressure,
batching/fan-out, retry) remains positioned behind the ratified
Notification Contract — the architectural side (subscription
lifecycle, admissibility bounds, V-1…V-4 fail-closed delivery-time
visibility) is consumed, never redefined. All four confirmations hold:
no discovery change (the canonical pipeline is untouched; preservation
consumes discovery records and never participates in discovery
semantics); no ranking change (the nine surfaces and the
no-tenth-surface rule stand; no preservation or load signal is ever a
ranking input); no subscription semantic change (matching remains
subscription-matched discovery events over active knowledge; volume
controls bound delivery, never what matches); no silent drop (the rule
binds verbatim — degradation is recorded through queueing,
backpressure and content-free denial records). The retry clause
correctly re-evaluates visibility at the delivery event and never
caches a past evaluation.

## RD-10 Successors, Remediation And Promotion Suitability — SUITABLE

The F-1 remediation makes the estate-onboarding execution explicit
(re-test above): estate-onboarding classification support, recovery
baseline establishment, retention attachment and no retroactive
doctrine change are all now in the candidate text, with Determination
12's execution claim true of the body. The successor contracts remain
explicit, sufficient and non-overlapping: CAND-0145 consumes
preservation act records and observations as metric sources with
DA-FC1 standing and no metrics feedback; DF-A/DF-B/DF-C are consumed
read-only with refinement-through-lineage postures and no dependency
created on any DF decision. The ADR-0135 and ADR-0134 contract-grade
record families retain unambiguous ownership (no bridge-level
aggregate from any preservation construct; trust records restored,
never re-evaluated). Boundary probes across ADR-0115, ADR-0116,
ADR-0117, ADR-0120, ADR-0122, ADR-0124, ADR-0128, ADR-0130, ADR-0133,
ADR-0134, ADR-0135 and ADR-0136 found no drift. F:12 is consumed by
reference and never ratified or redefined herein; no silent source
promotion was found.

---

# Readiness Summary

```text
RD-01   PASS
RD-02   PASS
RD-03   PASS
RD-04   PASS   (primary readiness focus)
RD-05   PASS
RD-06   PASS
RD-07   PASS   (highest-risk readiness surface)
RD-08   PASS
RD-09   PASS   (commission-directed focus)
RD-10   SUITABLE

Remediation re-test:
F-1     VERIFIED LANDED (all three sub-items)
F-2     VERIFIED LANDED

Open items carried forward (recorded, not readiness-blocking):
CAND-0144-NQ1   formal drift-comparison standards — deferred,
                unowned, no-discharge bar recorded in the candidate
F12-OQ1/OQ4     open, jointly owned CAND-0143/CAND-0144 — standing
                per ADR-0136's ratified postures
F12-FC1…FC6     deferred, none claimed by this record
```

## Authority Recommendation

The candidate is recommended to the ECOS-F Architecture Authority for
Category C Acceptance, Authority Disposition, Ratification and
Promotion as **ADR-0137 — Preservation, Snapshot, Backup and
Recovery**, with the standing open-item postures recorded at
promotion: CAND-0144-NQ1 deferred and unowned, F12-OQ1/OQ4 standing
open (jointly owned CAND-0143/CAND-0144), F12-OQ3 resolved with its
operational dimension executed herein, F12-OQ5 resolved as
discipline-determined, and F12-FC1…FC6 deferred.

## Promotion Eligibility Statement

CAND-0144 is eligible for promotion. The quality record is PASS
(48/50, DR-01 PASS, no anti-patterns), both remediations are
independently re-tested and verified landed with post-remediation
document integrity confirmed (88 fences even, 12 determinations,
canonical order unchanged, provenance untouched), no critical
findings remain, the Major finding F-1's contract-compliance gap is
closed with the routed ADR-0136 Determination 12 obligation set now
fully enumerated and executed, all ratified dependencies are consumed
unchanged, the ADR-0136 never-recomputes constraints bind the
mechanics verbatim, the ADR-0128 obligation executes without semantic
change, and ADR-0137 is the next free corpus identifier (ADR-0136 is
the highest ratified record in docs/adr/).

---

# Determination

```text
CAND-0144
Preservation, Snapshot, Backup and Recovery

READINESS DETERMINATION:  READY

Path Used:    A (quality only)
DECOR Status: No DECOR Assessment Present.
```

## Rationale

The quality review scored the candidate 48/50 (PASS — Strong ADR) with
DR-01 PASS and no anti-patterns; the one Major finding (F-1 — a
routed successor-contract obligation silently unexecuted) and one
Minor finding (F-2 — archive-reference recovery-input seam) were both
remediation-grade, and have been independently re-tested and verified
landed, with the routed-contract enumeration corrected, the onboarding
execution block present and subordinate to ADR-0136, the D-12
execution claim made true, and the archive-reference validity
condition added without touching the recovery ordering, the
never-recomputes list or any other determination. The readiness
review's ten questions each returned PASS or SUITABLE, including the
commission's five directed focus surfaces: recovery mechanics are
seam-closed with all six ADR-0136 constraints binding verbatim and
recovery/rehydration structurally separate; the F12-OQ5 resolution is
complete at its architectural grade with the metric honestly deferred;
the ADR-0128 obligation executes behind the ratified contract with no
semantic change anywhere; and the estate-onboarding obligation is now
explicitly executed with no new grades, states, classes or tiers.
Boundary probes across the critical-consumption ADRs found no drift;
F:12 is consumed by reference and never ratified herein. Nothing is
missing. Nothing must change. The determination is advisory; authority
remains external.
