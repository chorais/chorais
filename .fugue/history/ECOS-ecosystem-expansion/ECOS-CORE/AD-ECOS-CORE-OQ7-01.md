# AD-ECOS-CORE-OQ7-01 — ADR-0104 OQ-7 Resolution Policy Authority Decision

Record type: Authority decision (Tech Lead / Programme Authority, ECOS programme)
Tranche: ECOS-CORE · Date: 2026-11-04
Basis: CORE-D1 plan §4 authority-decision queue; ECOS-CORE commission Decision B.
Dispositions: ADR-0104 OQ-7 — **RESOLVED FOR IMPLEMENTATION** under the policy below. CORE-D2 execution authorised (Decision A).

---

## Decision A (verbatim)

> Proceed.
>
> The ECOS-CORE opening outcome, CORE-D1 implementation digest, implementation plan, ADR inventory, surface inventory, dependency model and validation mapping are accepted.
>
> Authorisation is granted to proceed with:
>
> Stratum 0 — Estate Inventory Verification
>
> followed by:
>
> CORE-D2 — Plugin Runtime Implementation
>
> Beginning with ADR-0101 Plugin Substrate
>
> Implementation may proceed in dependency order as defined by the CORE-D1 implementation plan.
>
> No additional authority gate is required before commencement of CORE-D2.

## Decision B (verbatim — adopted resolution policy)

> OQ-7 is resolved sufficiently to permit implementation to continue.
>
> The following policy model is adopted.
>
> ### Resolution Layering
>
> ```
> Governance
>     ↓
> Intent
>     ↓
> Node Defaults
>     ↓
> Fallback
> ```
>
> This ordering describes: Constraint, Selection, Default Selection, Failure Recovery — respectively. It does not imply that every layer performs final candidate selection.
>
> ### Candidate Set Semantics
>
> **Governance** establishes: The Admissible Candidate Set. Governance: Filters, Constrains, Eliminates. It does not normally select a winner. Example: Universe {A,B,C,D,E,F}; Governance: Trusted Providers Only; Result: {A,C,D}.
>
> **Intent** performs: Selection within the governance-approved candidate set. Intent expresses: What is desired — rather than: What is permitted. Example: Candidate Set {A,C,D}; Intent: Lowest Cost; Selection occurs from {A,C,D} only.
>
> **Node Defaults** provide: Default Selection Behaviour, and are deliberately constrained. The adopted rule is: Node Defaults may not override explicit Intent. Node Defaults activate only when: No Intent Exists; Intent Is Silent; Intent Cannot Produce A Deterministic Result. They are not permitted to further narrow or replace an explicit intent policy.
>
> **Fallback** behaviour is activated only when: Execution Cannot Continue; or: No Valid Deterministic Outcome Can Be Reached from the preceding layers. Fallback is recovery behaviour. Fallback is not selection behaviour.
>
> ### Fallback Governance Constraint
>
> Fallback behaviour: MUST NOT / CANNOT / SHALL NOT override, weaken, bypass or supersede governance constraints. Fallback operates only within the: Governance-approved candidate space. Governance remains the ultimate constraint boundary throughout candidate resolution. At no point may fallback behaviour admit a candidate previously excluded by governance.
>
> Permissible Fallback Behaviour. Fallback may: Relax preferences; Relax defaults; Relax intent requirements; Choose alternate candidates — provided the resulting candidate remains: Governance-compliant.
>
> Example: Governance: Trusted Providers Only + Local Preferred; Intent: Lowest Cost; Result: No Local Candidate Matches Intent; Fallback: Select Trusted Non-Local Candidate. Permitted outcome: Governance preserved; Operational preference degraded — because "Local" was a desirable posture, while "Trusted Provider" was a mandatory governance condition.
>
> ### Governance Preservation Rule
>
> The resolution engine shall distinguish between: Mandatory Constraints and Preferred Constraints. Mandatory constraints remain binding through: Selection, Defaulting, Fallback, Execution. Preferred constraints may degrade during resolution if necessary to preserve execution.
>
> ### Terminal Resolution Outcome
>
> A valid terminal outcome of candidate selection is: NO VALID CANDIDATE or EXECUTION STOPPED or SCENA FROZEN — where no governance-compliant candidate can be produced. The resolution engine is not required to produce a candidate. The resolution engine is required to produce a: Correct Outcome. If the only governance-compliant result is: No Execution — then: No Execution is the correct outcome.
>
> ### Validation Requirement
>
> ADR-0104 validation shall include dark-test cases proving:
>
> - **DT-0104-01** — Intent fails. Fallback succeeds. Governance preserved. Expected: Alternative governance-compliant candidate selected.
> - **DT-0104-02** — Intent fails. Fallback succeeds only by violating governance. Expected: Execution stopped. Candidate rejected. Governance preserved.
> - **DT-0104-03** — Candidate set exhausted. Expected: No Candidate. Replayable Reason. Deterministic Audit Record.
>
> ### Authority Clarification
>
> Governance defines what is permitted. Intent defines what is desired. Node Defaults define what happens when no desire has been expressed. Fallback defines what happens when execution cannot continue.
>
> This decision preserves: Determinism, Replayability, Auditability, Caller Intent Integrity — while still allowing node-level operational defaults.
>
> ### Implementation Direction
>
> Record OQ-7 as: Resolved For Implementation — and implement an explicit: Resolution Policy Contract (or equivalent executable artefact) within CORE-D2 so that the adopted resolution behaviour can be: Unit Tested, Integration Tested, Golden Tested, Dark Tested — under the ECOS-CORE validation model.
>
> The authority freeze point remains: ADR-0104 VALIDATED — at which time implementation evidence must demonstrate conformance to this policy.

---

## Recording effects

1. ADR-0104 OQ-7 status: RESOLVED FOR IMPLEMENTATION (policy above is binding implementation direction; the ADR text itself is unchanged — this decision supplies the implementation posture the ADR deferred, consistent with ADR-0104 §8.5 "no precedence order mandated by this ADR … subject to future review").
2. CORE-D1 Implementation Plan §4 OQ-7 row: authority queue cleared; policy contract artefact required in CORE-D2/Stratum 3, with dark tests DT-0104-01…03 added to the ADR-0104 validation mapping.
3. Freeze point: ADR-0104 VALIDATED requires implementation evidence demonstrating conformance to this policy.
4. No protected area modified; no ADR text changed.