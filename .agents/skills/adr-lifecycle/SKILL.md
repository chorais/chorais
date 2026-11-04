---
name: adr-lifecycle
description: Provide advisory ADR lifecycle guidance - current state, promotion readiness, revision need, supersession relationships - without altering state. Authority remains external.
---

# ADR-Lifecycle

**Version: 1.0**

## Purpose

Provide ADR lifecycle guidance.

ADR-LIFECYCLE is Layer 8 of the ADR capability suite. It answers one question:

> Where is this ADR in its lifecycle?

Its concern is **state, progression, promotion guidance, revision guidance and supersession relationships**. It produces **lifecycle guidance only**.

**ADR-LIFECYCLE advises. It does not change state. It does not promote artefacts. Authority remains external.**

## What This Skill Is Not

ADR-LIFECYCLE does **not**:

- Create state transitions
- Create authority outcomes
- Create governance
- Assess readiness (that is ADR-Determine)
- Trace governance relationships (that is ADR-Governance)

**Separation rule:** if the answer begins with "What governance records relate to this ADR?" it belongs to `adr-governance`. If it begins with "What should happen next in the ADR journey?" it belongs here. Behaviour mixing these concerns is implementation drift.

## Inputs

| Input | Required | Source |
|---|---|---|
| Candidate ADR | **Mandatory** | `.fugue/work/adr-candidates/` |
| Quality Assessment | Optional | `adr-quality` sidecar |
| DECOR Assessment | Optional | `adr-decor` sidecar |
| Readiness Determination | Optional | `adr-determine` sidecar |

## Lifecycle Model (ratified AS-T1-D2 §3 — no redesign)

Canonical progression:

```
IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED
```

Alternative terminal outcomes:

```
REQUIRES REVISION · DEFERRED · REJECTED · SUPERSEDED
```

**No `DORMANT` ADR state exists** (AS-T1-D2 O-2 resolution): programme dormancy and ADR lifecycle state are separate concepts; dormancy remains an FM-M5 programme-level capability. ADR-LIFECYCLE tracks dormant programmes and dormant governance domains via the programme registry where relevant, but never renders an ADR as dormant.

## Behaviour

1. **Identify the current lifecycle position** of the ADR from its artefacts and metadata:
   - **IDEA** — exists as question, proposal or analysis artefact; no repository placement required.
   - **CANDIDATE** — exists in `.fugue/work/adr-candidates/`; owned by the authoring activity.
   - **UNDER REVIEW** — candidate with review sidecars present (quality review, DECOR assessment, readiness determination).
   - **ACCEPTED / DEFERRED / REJECTED / SUPERSEDED** — dispositions recorded **only** by external authority acts (candidate header `Disposition:` field; promotion into `docs/adr/` for ACCEPTED).
2. **Cite the evidence supporting the state** — the specific artefacts and fields that place the ADR where it is. A state assertion without evidence is a failure mode.
3. **Provide guidance** on:
   - **Promotion readiness** (advisory only; never promotion authority) — what stands between the current state and promotion (linking readiness and review outcomes where present) .
   - **Revision need** — whether review outcomes indicate re-drafting is required.
   - **Evidence gaps** — missing sidecars or analysis that block progression.
   - **Supersession relationships** — `Supersedes:` claims in the candidate header; whether the superseded record exists and where.
   - **Review status** — which reviews have run, which have not (DECOR absence noted as Path A, never a blocker — P-01).
   - **Disposition status** — whether an authority disposition exists; dispositions are never predicted or recommended as outcomes.
4. **Suggest next actions** — what *could* happen next in the ADR journey, framed as suggestions for the external authority and authoring activity. Never as acts.

## State Recognition Rules

- The recognised state is **derived from artefacts, not asserted**. If the artefacts are ambiguous, report the ambiguity — do not pick the more convenient state.
- **Promotion** (`CANDIDATE → ACCEPTED` via `.fugue/work/adr-candidates/ → docs/adr/`) is an external authority act (AS-T1-D4 §6 Stages 5–6). This skill recommends; the authority promotes.
- **Disposition** (ACCEPTED / DEFERRED / REJECTED / SUPERSEDED) is recorded only by external authority in the candidate header `Disposition:` field (PWA-6). This skill reads dispositions; it never writes them.
- **Supersession mechanics** (DN-4 / CM-4): the superseding ADR carries `Supersedes:` from draft time; the superseded corpus ADR gains `Superseded-By:` within the single authority promotion act. This skill advises on supersession relationships; it never performs the back-pointer write.

## Output Contract

Produce an **ADR Lifecycle Guidance Record** containing:

| Field | Content |
|---|---|
| Current Lifecycle State | The recognised state (IDEA / CANDIDATE / UNDER REVIEW / ACCEPTED / DEFERRED / REJECTED / SUPERSEDED) |
| Evidence Supporting State | Artefacts and fields that establish the position, with locators |
| Promotion Guidance | What stands between the current state and promotion; whether promotion is advisable |
| Revision Guidance | Whether review outcomes indicate revision; what to address |
| Supersession Relationships | Supersedes claims and their targets; superseded-by expectations |
| Related ADRs | Related decisions relevant to progression |
| Next Suggested Actions | Suggested next steps for authority and authoring activity — advisory. These remain advisory suggestions
rather than recommended dispositions. |

## Output Artefact

The record is written as the lifecycle sidecar, beside the candidate:

```
.fugue/work/adr-candidates/CAND-<NNNN>-<slug>-lifecycle-guidance.md
```

## Constraints

adr-lifecycle may:

- Assess lifecycle position
- Provide guidance
- Identify relationships

adr-lifecycle may **not**:

- Promote ADRs
- Change ADR state
- Accept ADRs
- Reject ADRs
- Supersede ADRs
- Record dispositions

**Authority remains external.** Neither this skill nor any suite skill creates Accepted / Rejected / Deferred / Superseded outcomes — those occur only through external authority acts (AC-06 / T2-R6 / CR-05). This skill does not redesign lifecycle rules; it consumes the ratified model and FM-M5 lifecycle capability where applicable.

**Write boundary:** the only permitted write is the lifecycle-guidance sidecar in `.fugue/work/adr-candidates/`.

## Failure Modes

- **Illegal State Position**: artefacts place the ADR in an impossible state (e.g. ACCEPTED without a promotion act, disposition without an authority reference). Report the inconsistency with locators — do not normalise it.
- **Missing State**: the artefacts do not establish any recognisable position. Report as unrecognised with the missing evidence named; do not guess.
- **Traceability Failure**: supersession or dependency claims cannot be resolved to real records. Record as unresolved in Supersession Relationships — never repair by invention.
- **Guidance as Act**: the record must read as advice. Any phrasing that asserts a transition has occurred or will occur is a defect — transitions belong to authority.

## Governance Independence

Lifecycle guidance must remain meaningful without Fugue: state recognition derives from the ADR artefacts themselves (candidate header fields, sidecar presence, corpus location), not from Fugue programme state. Fugue artefacts may be cited as context, never as the basis of state.

## Relationship To The Suite

ADR-LIFECYCLE is consumed by:

- **External authority** (as advisory input to promotion and disposition acts)
- **ADR-Draft** (re-drafting guidance after revision outcomes)

ADR-LIFECYCLE consumes:

- **ADR-Draft** output (mandatory)
- Review outcomes (quality, DECOR, determination — optional, as available)
- FM-M5 lifecycle capability and programme registry (by reference, where relevant)
