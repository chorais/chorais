# ALPHA-DEMO — Programme Completion Model

**Programme:** ALPHA-DEMO · OPEN
**Source of authority:** `programme-charter.md` (Authority Charter Act, 2026-11-22; amended AD-A1, AD-AMD-01)
**Status at open:** all completion conditions UNSATISFIED

---

## Programme Objective

Produce a compelling, truthful, repeatable, demonstrable Alpha-stage representation of the Chorais ecosystem that communicates what Chorais is, why it is different, and why it matters — through executable demonstration rather than description (charter §1, §3).

## Programme Outcomes

At completion the following should exist:

1. A repeatable end-to-end demonstration of the Chorais ecosystem spanning Chord, the Chorais runtime (personas/choruses/governed orchestration), Presence observability, Sutarti runtime capability, and the Lattice knowledge fabric (charter §1).
2. At least three real-world demonstration scenarios (AD-SC-9).
3. A documented runbook permitting repeat execution of the demonstration (AD-SC-10).
4. A cohesive end-to-end Chorais narrative (AD-SC-8).
5. Demonstration assets (examples, scenarios, tutorials, guided demonstrations, operator workflows, presentation material) per charter §9.
6. Controlled, focused implementation artefacts where commissioned under charter §6 — each traceable to a demonstration requirement (AP-6) and explicitly not constituting completion of the owning programme.
7. Developer-experience and end-user-experience demonstration assets per AD-AMD-01 (§9 Developer and User Experience Demonstrations subsection): developer tooling, user journeys, onboarding, explanation and trust surfaces — demonstration-grade, owning-programme completion deferred.

## Programme Acceptance Criteria (evidence requirements)

| ID | Criterion | Evidence form |
|---|---|---|
| AD-SC-1 | Governed Chord execution path demonstrated | Live executable demonstration artefact + recorded run evidence |
| AD-SC-2 | Multi-persona Chorus execution demonstrated | Live executable demonstration artefact + recorded run evidence |
| AD-SC-3 | Live provider-backed cognition demonstrated | Live executable demonstration artefact + recorded run evidence; within the DP-7 claim boundary unless a boundary decision is recorded |
| AD-SC-4 | Presence-based observability demonstrated | Live dashboard demonstration + recorded run evidence |
| AD-SC-5 | Lattice discovery and knowledge-fabric behaviour demonstrated | Live executable demonstration artefact + recorded run evidence |
| AD-SC-6 | Fail-closed governance behaviour demonstrated | Live executable demonstration artefact + recorded run evidence |
| AD-SC-7 | Deterministic replay capability demonstrated | Live replay-identity demonstration (hash comparison) + recorded run evidence |
| AD-SC-8 | Cohesive end-to-end Chorais narrative exists | Narrative artefact connecting all demonstrated capabilities |
| AD-SC-9 | At least three real-world demonstration scenarios | Scenario definitions + executed/rehearsed evidence |
| AD-SC-10 | Documented repeatable runbook | Runbook artefact verified by at least one repetition |
| AD-SC-11 | Developer experience demonstrated | At least one complete developer workflow (authoring → Chord creation/modification → validation/execution → governance interaction → observability → evidence inspection → troubleshooting/iteration); demonstration-grade tooling acceptable (AD-AMD-01) |
| AD-SC-12 | End user experience demonstrated | At least one complete end-user workflow (interaction → request → governed execution → result presentation → explanation/transparency → trust); observer must understand practical value without architectural knowledge (AD-AMD-01) |

**Amendment note (AD-AMD-01, 2026-11-22):** AD-SC-11 and AD-SC-12 appended by Authority amendment; success criteria extended AD-SC-1…10 → AD-SC-1…12. Programme must demonstrate three complementary perspectives — A Developer (Build/Validate/Execute/Observe/Replay/Inspect), B Operator (Runtime/Presence/Governance/Observability/Knowledge Fabric), C End User (Request/Collaborate/Receive Result/Understand/Trust). AD-SC-12 and Perspective C have no existing substrate in the committed baseline (operator-facing surfaces only) and are anticipated to be the dominant §6 controlled-expansion item.

Truthfulness constraint (AP-1) applies to every criterion: no capability represented as implemented unless it is implemented; recorded run evidence must reflect real execution.

## Programme Completion Conditions

Evaluated by Programme Determine at closure. Status at opening: **UNSATISFIED** for all.

| # | Condition |
|---|---|
| CC-1 | Chorais can be demonstrated coherently (Authority determination). |
| CC-2 | Chord can be demonstrated coherently (Authority determination). |
| CC-3 | Lattice can be demonstrated coherently (Authority determination). |
| CC-4 | Demonstration objectives (AD-SC-1…AD-SC-12) satisfied — demonstrated, not described (amended by AD-AMD-01). |
| CC-5 | Remaining work is routed to its owning programme: ECOS reactivation, GOV, DX, RC, or successor — with the debt register reconciled and zero UNKNOWN destinations. |

Upon closure the Authority shall determine the successor landscape: ECOS remains dormant / ECOS reactivated / GOV opened / DX opened / RC preparation begins / successor programme commissioned (charter §10).

## Standing constraints on completion interpretation

- ALPHA-DEMO closure does not complete ECOS-G/H/I, RC certification, provider ecosystem, trust framework, federation, governance expansion, or DX expansion (charter §7).
- AP-6 (AD-A1): all ALPHA-DEMO work is additive against the committed pre-ALPHA-DEMO repository baseline; demonstration-grade implementation does not supersede owning-programme responsibility.
- Standing pauses (incl. ADR-RX-01, thirteen ECOS-F pauses) remain preserved (charter §2); any lift is its own authority act.

*End of completion model.*
