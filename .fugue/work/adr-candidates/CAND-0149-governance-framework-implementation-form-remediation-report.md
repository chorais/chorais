# CAND-0149 Remediation Report — Governance Framework Implementation Form

## Remediation Authority

ECOS-F Architecture Authority Remediation Act — CAND-0149 — Governance
Framework Implementation Form — Quality Review Remediation Record
(2026-11-12), operating under the Quality Review's Enhanced Scrutiny Mode.

The act authorised:

```text
Mandatory: MF-1 (Governance Policy Precedence routing)
           MF-2 (Permission Record derivation chain)

Optional:  F-1 (Governance Visibility Models disposition)
           F-2 (Governance Provider exclusion framing)
           F-3 (Operational state clarification)
           F-4 (Alignment-mapping ownership precision)
           F-5 (Recovery-sequence attribution)
           F-6 (Delegation Record wording)
           F-7 (Closure-authority citation chain)
```

and directed production of this Remediation Report with:

```text
Change Summary

Evidence Summary

Boundary Verification

Finding Closure Verification

DR-01 Exception Closure Verification
```

---

## Change Summary

Remediated file:

```text
.fugue/work/adr-candidates/CAND-0149-governance-framework-implementation-form.md
```

All mandatory findings and all seven optional findings were incorporated.
No other text was modified.

### Change 1 — Mandatory MF-1 core: D-9 F7-OQ1 Routing Label Note

Location: Determination 9 (Open-Question And Deferred-Concern
Dispositions, CQ-09), entry F7-OQ1.

The former text asserted "That routing stands unchanged: … conflict
resolution remains routed to CAND-0136." Replaced with the dual-label
treatment:

- ADR-0124 Follow-On F-3 and Determination 10's routing to
  "CAND-0136 (Governance Policy Precedence)" is preserved verbatim as
  historical lineage.
- A Routing Label Note records that the label predates the Register
  Reconciliation Act 2026-01 and has since collided: the register now
  maps CAND-0136 to the Discovery Analytics Model (ratified as
  ADR-0131, which produces no governance outcomes and claims none).
- The routed destination venue is recorded as uncommissioned and
  unassigned, with its assignment owed at the next Register
  Reconciliation Act; the label is never treated as a resolvable venue.
- The disposition is restated as PARTIALLY RESOLVED with conflict
  resolution "routed onward per ADR-0124's preserved routing
  (destination venue unassigned)".

No new successor, candidate number, owner or venue was created; no
precedence mechanics were resolved. The objective was
reconstructability, and it is achieved: a reader can determine what
ADR-0124 routed, why the label cannot presently be resolved
unambiguously, and where the concern remains owned (the GOV-programme
formal-models handoff, with venue assignment owed at reconciliation)
without consulting external oral history.

### Change 2 — Mandatory MF-1: every routed-destination appearance made reconciliation-safe

The remaining appearances of CAND-0136 as a policy-precedence
destination were each updated per the act's "every appearance" rule:

- **OC-5 (Options Considered):** "policy precedence remaining
  CAND-0136's" → "remaining routed onward as ADR-0124 recorded (its
  destination label has since collided — see D-9 F7-OQ1's Routing
  Label Note)".
- **D-11 S-1:** the "standing successor" framing was replaced — the
  routing is preserved verbatim as lineage, the label collision and
  unassigned venue are stated, the venue assignment is owed at
  reconciliation, and the record explicitly "creates no successor and
  pre-empts nothing".
- **Non-Goals:** the precedence-mechanics row now reads "routed onward
  per ADR-0124's preserved routing; destination venue unassigned (see
  D-9 F7-OQ1's Routing Label Note); untouched (S-1)".
- **Consequences (Costs):** "still awaits CAND-0136" → "still awaits
  its commissioned venue — the routed destination label collided and
  the venue remains unassigned (D-9 F7-OQ1 Routing Label Note)".
- **Risks R-3:** "before CAND-0136 ratifies" → "before the routed
  precedence venue is commissioned and ratifies (destination currently
  unassigned — D-9 F7-OQ1 Routing Label Note)"; mitigation unchanged.
- **Follow-On F-1:** full lineage treatment — routing preserved
  verbatim, collision recorded (register maps CAND-0136 to the
  Discovery Analytics Model, ADR-0131), venue uncommissioned and
  unassigned, assignment owed at reconciliation, "no successor is
  created by this record".

Post-remediation, every remaining occurrence of the string CAND-0136 in
the record carries its own collision context (the provenance ADR-0124
entry, the D-9 Routing Label Note and its disposition reference, and
Follow-On F-1). No bare label remains.

### Change 3 — Mandatory MF-1 remainder: provenance ADR-0124 entry

Location: the ADR-0124 line of the Provenance register (document
header).

The phrase "routing CAND-0136 to policy precedence mechanics" now
carries "(that working label has since collided with the register's
numbering — see D-9 F7-OQ1's Routing Label Note)". The quoted routing
itself is unchanged; ADR-0124's Determination 10 content is reproduced
verbatim as before.

### Change 4 — Mandatory MF-2: Permission Record derivation chain corrected

Location: Determination 2 (Governance Artefact Inventory, CQ-02), entry
GF-B (Permission Record) and companion citations.

The former citation ("ADR-0124 D2 (instruments as permissions)")
overstated ADR-0124: its Determination 2 ratifies Delegation as a role
permission — "nothing more" — and ratifies no general permission model.
The revised entry now cites the authorisation chain actually used:

```text
ADR-0124 Determination 10 / Follow-On F-1 (F7-OQ3 handoff)
→ Stage 3 GOV-Programme Venue (this record)
```

with the explicit statement that ADR-0124 "ratifies no permission
model ('nothing more')". The companion ADR-0133 citation was corrected
to state that role and permission mechanics belong to the GOV programme
(F7-OQ3) rather than implying ADR-0133 directly designates this
candidate. No new permissions, no new RBAC semantics, no inventory or
architecture change.

### Change 5 — Optional F-1: Governance Visibility Models disposition

Location: Determination 9, GOV-programme formal-models block (after
F7-OQ8).

A new explicit disposition entry records the ADR-0124 Follow-On F-1
handoff item "Governance Visibility Models" as EXPLICITLY NOT FORMED
HERE — no disposition action taken. The entry reviews the evidence
(visibility classification is governance metadata per ADR-0133; the
contract inventory affirms no standalone governance-visibility record
class; the handoff item rests on unratified F:7 shared understanding),
states that this record authors only policy, permission and execution
structures and creates no visibility record class, and preserves the
owner unchanged with no closure claimed.

### Change 6 — Optional F-2: Governance Provider exclusion framing

Location: Determination 2, exclusions preamble and Governance Providers
exclusion row.

The preamble now attributes named exclusions to "the ratified corpus,
the deferred-concern registers or the unratified shared understanding",
and the Governance Providers row attributes the provider taxonomy to
F7-FC3's origin in deferred concerns and shared understanding rather
than the ratified corpus. Provenance precision only; no exclusion or
inventory change.

### Change 7 — Optional F-3: operational-state clarification in D-4

Location: Determination 4 (Authority Representation, CQ-04), prose
after the AR-rule block, before "Composition with the ratified
authority fabric".

A vanishing-record boundary paragraph makes AR-6's stress test
explicit: if every role, permission and delegation record vanished,
governance semantics would not change (they live in ADR-0124 and the
ratified corpus); what would change is operational authorisation state
— ADR-0136 D4's load-bearing recorded state, "current governance state
is what current records record". Closes with "Records carry state; they
never confer authority." Improves ARQ-05 reconstruction; no authority
change.

### Change 8 — Optional F-4: alignment-mapping ownership precision (VT-6)

Location: Determination 6 (Visibility And Trust Composition, CQ-06),
entry VT-6, final clause.

"alignment's mapping semantics remain with the fabrics' own governance
models" → "alignment's mapping semantics remain routed to the GOV
programme per ADR-0134's recorded posture — a remainder this record's
F7-OQ3 resolution does not address and does not claim". Aligns VT-6
with ADR-0134's recorded routing posture; ownership precision only.

### Change 9 — Optional F-5: recovery-sequence attribution (LC-5)

Location: Determination 7 (Lifecycle And Preservation Composition,
CQ-07), entry LC-5; and the provenance register's ADR-0137 line.

LC-5 now attributes the "governance review in the recovery sequence"
phrasing to ADR-0124 Follow-On F-7 (its origin) and cites ADR-0137's
ratified doctrine for the substance — the governance restoration layer
(D5), governance-authorised rehydration (D7), governance-only disposal
(D10) and "recovery is not a governance act" (D5) — with the form
recording the archive, rehydration and disposal acts preservation
doctrine requires. The provenance ADR-0137 line adds the same
phrasing-origin parenthetical (citation-placement correction, strictly
necessary to eliminate the misattribution at both occurrences). No
preservation semantics authored or altered.

### Change 10 — Optional F-6: Delegation Record wording (D-3 Delegate act)

Location: Determination 3 (Governance Execution Model, CQ-03), Delegate
act entry.

"a Delegation Record authorising a role to act for another within
recorded scope" → "a Delegation Record recording a delegation under
which a role acts for another within recorded scope". Removes the
wording tension with AR-6 and Representation ≠ Authority; the
"role permission, never a new authority source" tail is unchanged.

### Change 11 — Optional F-7: closure-authority citation chain at D-9

Location: Determination 9, after the preamble.

A **Closure authority** paragraph records the chain under which every
disposition herein rests: ADR-0124 Determination 10 and Follow-On F-1
(single destination for the deferred formal models) → the register's
GOV Formal Models future-concern row → the Stage 3 Commission as this
authoring venue — and states that no disposition rests on any
authority beyond that recorded chain. Local reconstruction only; no
authority created or claimed.

---

## Evidence Summary

The remediation preserves the reviewed evidence chain exactly:

- **ADR-0124 (ratified):** Determination 10 and Follow-On F-1 route the
  deferred formal models to a single destination; Follow-On F-3 routes
  policy precedence to "CAND-0136 (Governance Policy Precedence)" —
  quoted verbatim as lineage, never re-authorised. ADR-0124 D2
  ratifies Delegation as a role permission ("nothing more"); no
  general permission model is ratified by ADR-0124, so the Permission
  Record's authorisation rests on the F7-OQ3 handoff executed through
  this venue. Follow-On F-7 supplies the recovery-sequence phrasing.
- **ADR-0131 (ratified, via the register):** the Discovery Analytics
  Model is what CAND-0136 now maps to; it produces no governance
  outcomes and claims none — the factual basis of the collision note.
- **ADR-0133 (ratified):** role definitions, permission matrices and
  delegation policy mechanics are the GOV programme's (F7-OQ3);
  visibility classification is governance metadata, never artefact
  content.
- **ADR-0134 (ratified):** alignment's mapping semantics are routed to
  the GOV programme; this record consumes the representation ADR-0134
  fixes, not the reverse.
- **ADR-0136 (ratified):** D4's load-bearing recorded state ("current
  governance state is what current records record") is the basis of
  the operational-state clarification; D5/D7/D10 doctrine anchors the
  preservation composition.
- **ADR-0137 (ratified):** governance restoration layer, governance-
  authorised rehydration, governance-only disposal and "recovery is not
  a governance act" are its ratified substance, now cited at LC-5.
- **F:7 (shared understanding, unratified, by reference):** the
  Governance Providers taxonomy and the Governance Visibility Models
  handoff item are marked as unratified origin material wherever
  cited; no ratification force is added.

Post-remediation verification performed:

```text
grep -c '^```'             → 64 fences, even count preserved
grep 'CAND-0136'           → 4 remaining occurrences, each carrying
                             collision context (provenance ADR-0124
                             entry; D-9 Routing Label Note and
                             disposition reference; Follow-On F-1);
                             no bare destination label remains
grep -c '^### Determination' → 11 determinations, none added or removed
All edited ranges          → read back; no fuzzy-match corruption
Protected determinations   → read back unchanged (D-1, D-5, D-8, D-10
                             untouched; D-3/D-6/D-7/D-11 touched only
                             by the authorised F-4/F-5/F-6/S-1 items)
```

---

## Boundary Verification

```text
MF-1 resolved (routing reconstructable, venue unassigned)     VERIFIED
MF-2 resolved (derivation chain corrected at source)          VERIFIED
No new successor created                                      VERIFIED
No new candidate number assigned                              VERIFIED
No precedence mechanics resolved                              VERIFIED
No new owner created                                          VERIFIED
Routing preserved verbatim as ADR-0124 lineage                VERIFIED
No new permissions or RBAC semantics                          VERIFIED
Determination 1 unchanged                                     VERIFIED
Determination 2 unchanged
  (except the MF-2 GF-B row and optional F-2 framing,
   both authorised)                                           VERIFIED
Determination 3 unchanged
  (except the optional F-6 wording correction)                VERIFIED
Determination 4 unchanged
  (except the optional F-3 clarification, prose only)          VERIFIED
Determination 5 unchanged                                     VERIFIED
Determination 6 unchanged
  (except the optional F-4 ownership-precision clause)         VERIFIED
Determination 7 unchanged
  (except the optional F-5 citation correction)               VERIFIED
Determination 8 unchanged                                     VERIFIED
Determination 9 dispositions unchanged in outcome
  (MF-1 rewording and optional F-1/F-7 additions only;
   no disposition outcome altered)                            VERIFIED
Determination 10 unchanged                                    VERIFIED
Determination 11 unchanged
  (except the MF-1 S-1 reconciliation-safe treatment)          VERIFIED
No determination added or removed (11 intact)                 VERIFIED
Fence parity (64, even) preserved across all edits            VERIFIED
No implementation technology selection introduced             VERIFIED
```

No governance authority, governance semantics, trust semantics,
visibility semantics, analytics semantics or health semantics were
created. No ownership was reassigned. No contract authority was
created; ADR-0140 remains the sole contract authority and this record
remains a contract consumer. The D-1 governance identity, the
anti-pattern set, the execution model's outcome discipline and the
implementation-neutrality determinations are untouched.

---

## Finding Closure Verification

```text
MF-1  Governance Policy Precedence Routing       CLOSED
      Routing Label Note at D-9 F7-OQ1; every
      routed-destination appearance (OC-5, S-1,
      Non-Goals, Costs, R-3, Follow-On F-1,
      provenance) made reconciliation-safe;
      venue unassigned; assignment owed at
      reconciliation

MF-2  Permission Record Derivation Chain         CLOSED
      GF-B entry re-sourced to the F7-OQ3
      handoff chain; ADR-0124 "nothing more"
      stated; ADR-0133 companion citation
      corrected to GOV-programme attribution

F-1   Governance Visibility Models disposition   INCORPORATED
F-2   Governance Provider exclusion framing      INCORPORATED
F-3   Operational state clarification            INCORPORATED
F-4   Alignment-mapping ownership precision      INCORPORATED
F-5   Recovery-sequence attribution              INCORPORATED
F-6   Delegation Record wording                  INCORPORATED
F-7   Closure-authority citation chain           INCORPORATED
```

---

## Open-Question Preservation

```text
F7-OQ1 remainder (precedence)   routed onward, venue
                                unassigned — NOT closed
F7-FC2 (deployment form)        DEFERRED, unchanged
F7-FC3 (providers)              DEFERRED, unchanged
F7-FC4 / F7-FC1                 untouched, unchanged
F12-OQ1                         REMAINS OPEN, unchanged
F12-OQ4                         REMAINS DEFERRED, unchanged
DA-FC1                          REMAINS DEFERRED, unchanged
CAND-0144-NQ1, F12-OQ2, F11-OQ2,
F12-FC1…FC6, F6-OQ1 detail,
F4-OQ4, F4-FC4, F5-FC8          untouched, unchanged
No new open question created    CONFIRMED
No ownership transferred        CONFIRMED
```

---

## DR-01 Exception Closure Verification

The Quality Review registered two DR-01 exceptions. Both are
eliminated:

1. **CAND-0136 destination unresolvable** — eliminated. Every
   appearance of the label now carries the collision context and the
   dual-label treatment; the routing is reconstructable from
   ADR-0124's text plus the register's recorded CAND-0136 → Discovery
   Analytics Model mapping, with the unresolved venue state explicit
   and the assignment routed to the Register Reconciliation Act.

2. **Permission Record derivation chain** — eliminated. The GF-B
   entry's authorisation chain is now the evidence actually used
   (ADR-0124 D10/F-1 → F7-OQ3 → Stage 3 GOV-Programme Venue), with
   ADR-0124's "nothing more" boundary stated and the ADR-0133
   companion citation corrected to the GOV-programme attribution.

A reviewer can now reconstruct every major determination from the
candidate and its cited evidence without undocumented assumptions.

---

## Remediation Status

```text
CAND-0149 — Governance Framework Implementation Form

REMEDIATION COMPLETE

Mandatory MF-1: COMPLETE
Mandatory MF-2: COMPLETE
Optional  F-1:  COMPLETE
Optional  F-2:  COMPLETE
Optional  F-3:  COMPLETE
Optional  F-4:  COMPLETE
Optional  F-5:  COMPLETE
Optional  F-6:  COMPLETE
Optional  F-7:  COMPLETE

Candidate: ready to return for
Readiness Determination under a separate authority act
```

No readiness determination is authorised by implication. The Authority
Act remains open until this completion is reported and accepted.
