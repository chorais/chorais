---
name: adr-governance
description: Produce governance traceability around an ADR - questions, concerns, determinations, authority acts, dependencies - all consumed by reference. Creates no governance. ADR-GOV is consumed by reference only.
---

# ADR-Governance

**Version: 1.0**

## Purpose

Produce governance traceability around an ADR.

ADR-GOVERNANCE is Layer 7 of the ADR capability suite. It answers one question:

> What governance artefacts relate to this ADR?

Its concern is **traceability, relationships, references, authority history and governance context**. It produces **relationship knowledge only**.

This capability **consumes governance. It does not create governance** (AS-T1-D2 §10). Governance remains subordinate to ADR quality.

## What This Skill Is Not

ADR-GOVERNANCE does **not**:

- Assess readiness (that is ADR-Determine)
- Assess lifecycle state (that is ADR-Lifecycle)
- Determine what should happen next
- Create or modify governance (ADR-GOV remains `OPEN · DORMANT`, consumed by reference only)

**Separation rule:** if the answer begins with "What governance records relate to this ADR?" it belongs here. If it begins with "What should happen next in the ADR journey?" it belongs to `adr-lifecycle`. Behaviour mixing these concerns is implementation drift.

## Inputs

| Input | Required | Source |
|---|---|---|
| Candidate ADR | **Mandatory** | `.fugue/work/adr-candidates/` |
| Context Package | Optional | `adr-discover` output |
| Analysis Package | Optional | `adr-analyse` output |
| Quality Assessment | Optional | `adr-quality` sidecar |
| DECOR Assessment | Optional | `adr-decor` sidecar |
| Governance Records | Optional | Questions, concerns, determinations, authority acts, governance corpus |

## Behaviour

1. **Read the candidate ADR** and identify its stated dependencies, supersession claims, provenance sources and any governance-facing statements (constraints attributed to governance, referenced questions or concerns).
2. **Discover related governance artefacts**:
   - **Questions** — open or resolved governance questions touching the decision.
   - **Concerns** — recorded concerns relevant to the decision.
   - **Determinations** — determinations that shaped, constrain or depend on the decision.
   - **Authority acts** — recorded authority dispositions, ratifications or rulings bearing on the decision.
   - **Related ADRs** — prior decisions this ADR supports, depends upon, conflicts with, or supersedes.
3. **Correlate references**: build the dependency map between the ADR and the discovered artefacts — what depends on what, and what blocks what.
4. **Identify reference gaps**: material governance relationships that *should* exist but are not recorded — e.g. the ADR claims to resolve a concern that cannot be traced, or depends on a decision with no recorded linkage.
5. **Assess traceability**: whether material governance references exist,
whether they are linked, and whether the recorded relationships are sufficient to explain the governance history relevant to the ADR.
6. **Produce the Governance Traceability Package** and write the sidecar.

## Reference Discipline

All references are **consume by reference only**:

- Cite **path + locator** for every governance artefact — never copy governance content into the package.
- Governance records are never restated as new authority, never reinterpreted into outcomes, and never modified.
- Governance context must never appear as justification inside the ADR itself (AP-10 discipline) — traceability records the *links*, not the arguments.

## Output Contract

Produce a **Governance Traceability Package** containing:

| Field | Content |
|---|---|
| ADR References | Prior/related decisions, with relationship type (supports / depends / conflicts / supersedes) |
| Question References | Related questions, with state and locator |
| Concern References | Related concerns, with state and locator |
| Determination References | Related determinations, with locator |
| Authority References | Related authority acts, with locator |
| Dependency Map | What the ADR depends on; what depends on it; what blocks it |
| Reference Gaps | Material relationships that appear to exist based on available evidence but are not formally recorded. |
| Traceability Assessment | Whether material governance references exist and whether they are linked |

## Governance Independence Rule

When no governance artefacts exist, the Traceability Package **remains valid**. The outcome:

> **No Governance References Found**

is a valid, complete result — the skill is complete when it has searched and found nothing. **Governance is context. Never justification.**

## Output Artefact

The package is written as the traceability sidecar, beside the candidate:

```
.fugue/work/adr-candidates/CAND-<NNNN>-<slug>-governance-traceability.md
```

## Constraints

adr-governance may:

- Discover references
- Correlate references
- Identify gaps
- Produce traceability

adr-governance may **not**:

- Create questions
- Create concerns
- Create determinations
- Create authority acts
- Modify governance — ADR-GOV remains `OPEN · DORMANT`; no mutation under any circumstances
- Render governance outcomes

**Authority remains external.** Neither this skill nor any suite skill creates Accepted / Rejected / Deferred / Superseded outcomes — those occur only through external authority acts (AC-06 / T2-R6 / CR-05).

**Write boundary:** the only permitted write is the governance-traceability sidecar in `.fugue/work/adr-candidates/`.

## Failure Modes

- **Broken References**: a cited artefact cannot be located or resolved. Record the broken reference in Reference Gaps — never repair it by inference or invention.
- **Governance Drift**: the ADR references governance that has since changed. Record the divergence with both locators; do not resolve it.
- **Missing Traceability**: material relationships are implied but unrecorded. Record in Reference Gaps with the evidence for the implied relationship.
- **Invented Governance**: no artefact found for a claimed relationship. Report the gap; never create a stand-in record (anti-hallucination: if it is not in the repository, it does not exist for this package).

## Governance Independence of the Output

The traceability package is a Fugue-context record by design — but it must remain honest under the Q-10 lens: its existence strengthens traceability (Q-09) and must never substitute for the ADR's own architectural justification. An ADR with zero governance references can still be excellent; an ADR whose traceability package is its strongest feature is suspect,as strong traceability cannot compensate
for weak architectural reasoning.

## Relationship To The Suite

ADR-Governance is consumed by:

- **External authority** (as traceability evidence for disposition acts)
- **ADR-Lifecycle** (dependency and supersession context)

ADR-Governance consumes:

- **ADR-Draft** output (mandatory)
- All other suite outputs (optional, as available)
