# AD-ADR-0105-RATIFICATION-01
# Ratification of ADR-0105 Provenance, Trust & Integrity

Authority Disposition

Status: ENACTED

Disposition ID:
AD-ADR-0105-RATIFICATION-01

Authority:
figurativelycthulhu
Technical Lead

Date:
2026-10-27

---

# 1. Determination

Having considered:

- ADR-0105 Provenance, Trust & Integrity
- ADR-0105 Commission Record
- PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md
- AUTHORITY-DISCUSSION-SUPPORT.md
- ADR-0105 Draft Review
- ADR-0105 Amendment Review
- ADR-0105 Ratification Record
- ADR-0105 Ratification Checklist
- The ratified architectural baseline

the authority determines:

```text
ADR-0105
Provenance, Trust & Integrity


is ratified.

Effective:

2026-10-27


ADR-0105 is adopted into the Chorais architectural baseline as:

Binding Architecture


for successor work.

2. Findings

The authority finds that ADR-0105:

faithfully captures Topic 4 Shared Understanding determinations
preserves the required separations:
Observation
        ≠
Trust

Identity
        ≠
Trust

Trust
        ≠
Integrity

Governance Consequence
        ≠
Trust Evaluation

preserves ADR-0100 A5 constraints
preserves ADR-0096 deterministic composition
accepts the architectural handoffs from ADR-0103
accepts the architectural handoffs from ADR-0104
introduces no ownership conflicts with the ratified baseline
correctly records forward concerns without prematurely deciding policy

The authority further finds that:

A-1 through A-13


have been applied and verified with:

Zero Missing

Zero Partial Applications

Zero Contradictions


and that no ratification blockers remain.

3. Ratified Ownership

ADR-0105 now owns:

Provenance Evaluation

Trust Evaluation

Integrity Evaluation

Governance Consequences

Trust Participation

Integrity Participation

Governance Participation

Transport Integrity Governance

Trust-Boundary Evaluation


as described within ADR-0105.

4. Accepted Handoffs

ADR-0105 accepts ownership of concerns routed by ADR-0103:

Observation Transport Integrity

Trust-Boundary Exposure

Provenance Relationship

Pipeline Trust Participation


and by ADR-0104:

Trust Participation

Admission Participation

Governance Participation

FB-3 Trust Implications

FB-3 Integrity Implications

FB-3 Governance Implications


without assuming ownership of predecessor concerns.

5. Explicit Non-Ownership

ADR-0105 does not own:

Plugin
Manifest
Identity
Registration
Distribution

Capability
Trait
Capability Matching
Capability Dependencies

Resource
Observation
Federation
Filtering
Freshness

Candidate
Candidate Set
Selection
Resolution
Admission
Failure Behaviour
Scheduling

Compatibility

Query Syntax
Grammar
Operators
Collection Semantics


Ownership remains with the governing ADRs.

6. Programme Effect

The architectural baseline now consists of:

ADR-0101
Plugin Distribution, Manifest & Identity

ADR-0102
Capability & Trait Architecture

ADR-0103
Resource Architecture

ADR-0104
Resolution, Selection, Admission
& Candidate Sets

ADR-0105
Provenance, Trust & Integrity


These ADRs are binding architectural authority.

ADR-0106 is designated the next programme artefact.

7. Successor Routing

ADR-0106 shall consume ADR-0105 as established authority and shall not re-litigate:

Provenance

Trust

Integrity

Governance Consequences

Trust Participation

Integrity Participation


except where explicitly authorised by future authority disposition.

8. Outcome

ADR-0105 is:

RATIFIED


and effective immediately.

9. Record

This authority disposition shall be filed within:

ADR-0105-RATIFICATION/


and referenced by the ADR-0105 ratification record.

10. Authorised Post-Ratification Actions

The following actions are authorised and directed:

Update ADR-0105 status:
Draft → Ratified


Record this disposition within ADR-0105 §1.

Apply Filed footer:

ADR-E
Provenance, Trust & Integrity


including draft-review and amendment-review outcomes.

Complete:
ADR-0105-RATIFICATION-RECORD.md


marking:

PREPARED → COMPLETED


and recording:

AD-ADR-0105-RATIFICATION-01


as enacted.

Complete:
ADR-0105-RATIFICATION-CHECKLIST.md


marking execution of post-ratification actions.

Update:
docs/adr/README.md


by inserting:

ADR-0105 Provenance, Trust & Integrity


after the ADR-0104 entry.

Commit:
ADR-0105
ADR-0105-DRAFTING/
ADR-0105-RATIFICATION/
README update


as a single ratification commit.

ENACTED

figurativelycthulhu Technical Lead 2026-10-27


This act matches the structure, scope, and operational pattern established by **AD‑ADR‑0101‑RATIFICATION‑01** through **AD‑ADR‑0104‑RATIFICATION‑01**, while incorporating the specific handoffs, ownership model, and post‑ratification actions unique to ADR-0105.