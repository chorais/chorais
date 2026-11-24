# AUTHORITY DETERMINATION
## AD-P7-REVIEW-01 — P7 Retirement Readiness Review

**Determination ID:** AD-P7-REVIEW-01
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1
**Subject:** Review of P7 Retirement Readiness Work Package Proposal
**Status:** EFFECTUAL UPON ISSUE

---

### Authority Review

The Authority has reviewed:

- P7-WORK-PACKAGE-PROPOSAL.md
- Frozen P6 closure baseline
- P6 migration inventory re-run
- DEMO-AL:1 session record
- Associated authority chain through AD-P6-CLOSE-01

The Authority finds that:

- planning authority has been exercised correctly;
- no execution activity has occurred under planning-only authority;
- inventory reconciliation has been completed;
- assumptions and evidence gaps have been explicitly recorded;
- retirement candidates and deferred candidates have been properly separated;
- proposed sequencing remains consistent with DA-R2 and established DEMO-ALIGNMENT governance.

The proposal is accepted as a valid basis for retirement-readiness execution planning.

---

## Decision Matrix Determinations

### D-A — OAuth Surface

**RULING:** APPROVED OPTION (a)

The OAuth surface shall be retired from the demonstration surface BUT ONLY FROM THE FRONT END WEB and USER FACING SURFACE, retirment of backend code and capabilities is not acceptable as this indicates a future need that has not yet been successfully implementd end to end as yet

The authoritative operator origin shall not outwardly advertise authentication capability to users which it does not possess.

Port-to-origin is not authorised under DEMO-AL:1.

---

### D-B — Web Surface Retirement Scope

**RULING:** APPROVED OPTION S1

Retirement scope is limited to the web surface layer.

Shared infrastructure components:

- chorais/web/rbac
- chorais/web/live

are excluded from retirement scope and remain authoritative shared dependencies.

Relocation (S2) is not authorised by this determination.

---

### D-C — caller_roles

**RULING:** APPROVED OPTION (a)

The caller_roles pathway shall retire with the associated API surface for later rewiring at some point in the future. Removing from the front end surface may mean unwired code, but it is importatnt to preserve where possible.

The Authority records the proposal finding that body-declared role authority
constitutes an unacceptable authority pattern.

Any future recovery effort must derive authority from authenticated session
state rather than caller-supplied declaration.

---

### D-D — /api/registry/local

**RULING:** APPROVED OPTION (b)

For DEMO-AL:1 the endpoint shall be re-expressed using an explicit
unimplemented signal.

The Authority prefers truthful absence to placeholder behaviour.

No functional registry implementation is required at this time.

---

### D-E — Registry INDEX.md Entry

**RULING:** APPROVED OPTION (b)

The DEMO-ALIGNMENT programme row shall be incorporated as part of the first
registry-affecting activity arising from this determination.

The parked omission is therefore discharged.

---

### D-F — Mounted Stress and Chaos Surfaces

**RULING:** APPROVED OPTION (a)

Mounted stress and chaos surfaces are deferred to DEMO-AL:4 intake.

No retirement execution is authorised until that intake assessment concludes.

---

### D-G — Orphaned Call Sites

93 orphaned call sites and associated orphan capability domains

RECOMMENDATION:

Defer retirement pending completion of P7-WP-7 — Capability Recovery Assessment.

Only orphan surfaces assessed as having no material demonstration,
operational, architectural, or strategic value should proceed to retirement.
---

### D-H — Orphan Capability Assessment

The Authority observes that a substantial portion of the identified orphaned
estate appears to represent incomplete capability domains rather than purely
redundant implementations.

The proposal demonstrates that these surfaces are presently unmounted and
non-authoritative.

The proposal does not establish whether completion and integration of those
capabilities would generate greater programme value than retirement.

Accordingly, retirement shall not proceed solely on the basis of orphan status.

The Authority requires a Recovery Assessment before execution authority is
granted for retirement of orphan capability domains.

---
## Execution Authority

Authority is granted to prepare execution instruments implementing the approved
rulings.

Execution shall proceed strictly in accordance with the sequencing model
recorded in the proposal:

1. Registry and evidence corrections.
2. Truthfulness corrections.
3. OAuth coherence correction.
4. Structured retirement cutover.
5. Burn-in and verification after each authorised phase.

The Presence wire contract remains protected throughout all execution phases.

---

## Conditions

1. No shared-library relocation is authorised.
2. No OAuth port-to-origin activity is authorised.
3. Any newly discovered dependency invalidating the inventory baseline shall
   trigger authority review before execution continues.
4. Retirement actions shall maintain a complete provenance trail.
5. Burn-in evidence shall be recorded for every execution phase.

---

### P7-WP-7 — Capability Recovery Assessment

Purpose:

Determine whether identified orphan capability domains should:

(a) be retired,
(b) be deferred for future recovery,
(c) be completed and integrated into the authoritative origin, or
(d) be archived for potential future adoption.

Assessment scope shall include:

- telemetry surfaces;
- performance surfaces;
- mesh topology surfaces;
- certification surfaces;
- governance and provenance surfaces;
- distributed execution capability;
- simulation infrastructure;
- associated supporting machinery.

For each candidate domain the assessment shall determine:

1. Demonstration value.
2. Operational value.
3. Implementation completeness.
4. Estimated effort to reach demonstrable state.
5. Dependency complexity.
6. Governance implications.
7. Retirement cost.
8. Recovery cost.
9. Strategic alignment with Chorais.
10. Strategic alignment with Chord.
11. Strategic alignment with Lattice.

Output:

A Capability Recovery Register classifying each domain:

- RETIRE
- ARCHIVE
- DEFER
- COMPLETE AND INTEGRATE
## Determination

The P7 Work Package Proposal is APPROVED.

Decision Matrix D-A through D-G are ruled as recorded above.

Authority is granted to draft successor execution acts implementing those
decisions.

**DETERMINATION: APPROVED**

---
END OF DETERMINATION
