# FM-M4 Tranche Charter
## Governance Methodology Discovery and Formalisation

---

# Filing Provenance (filing metadata — not part of the original charter)

| Field | Value |
|---------|---------|
| Filed By | FM-M4 session executor |
| Filing Date | 2026-10-28 |
| Source | Verbatim transcription from the authority session record |
| Verification Status | **PENDING AUTHORITY VERIFICATION** — transcription filed pending verbatim resupply or diff-confirmation by the tranche authority |
| Filing Authority | REC-02, FM-M4 Evidence Inventory (`.fugue/state/fm-m4/fm-m4-evidence-inventory.md`), approved by tranche authority |

Presentation note: the original charter was presented with "Plain Text" display markers around embedded content blocks; those markers are rendering artefacts of the source display and are reproduced here as fenced blocks. Document content is otherwise unaltered.

---

# FM-M4 Charter

## Governance Methodology Discovery and Formalisation

## Tranche Identifier

```text
FM-M4
```

## Tranche Name

```text
Governance Methodology Discovery and Formalisation
```

## Programme

```text
Fugue Methodology (FM)
```

## Tranche Type

```text
Methodology Tranche
```

## Classification

```text
Constitutional
```

## Status

```text
Proposed
```

# 1. Purpose

FM-M4 exists to analyse, capture, evaluate and formalise the governance methodology that emerged during execution of the ADR-0101 through ADR-0106 Plugin Architecture Programme.

The purpose of the tranche is not to develop architecture.

The purpose of the tranche is not to modify ECOS.

The purpose of the tranche is to determine whether the governance practices used during the programme constitute a repeatable, standardisable Fugue governance methodology and, if so, to define the candidate governance model required for future governance formalisation.

FM-M4 treats the completed ADR programme as governance evidence.

# 2. Scope

FM-M4 shall analyse and model:

governance lifecycle behaviour
governance artefact production
review processes
amendment processes
ratification processes
authority decision processes
open-question management
programme-level governance
governance traceability
governance state transitions
governance role separation
governance delegation patterns

FM-M4 shall identify:

recurring governance patterns
reusable governance primitives
governance standards candidates
governance template candidates
governance lifecycle candidates
governance review types
governance authority concepts
governance skill opportunities

# 3. Explicit Non-Goals

FM-M4 shall not:

modify ECOS scope
modify ECOS architecture
modify Plugin Architecture ADRs
amend ADR-0101 through ADR-0106
create implementation work items
define runtime behaviour
define platform architecture
define compiler architecture
define registry architecture
define plugin architecture

Those concerns remain within ECOS governance.

# 4. Tranche Independence

## 4.1 Separation Principle

FM-M4 and ECOS are independent programmes.

They shall be treated as:

```text
ECOS
≠
FM-M4
```

and not as parent-child programmes.

## 4.2 Governance Boundary

ECOS governs platform architecture.

FM-M4 governs the methodology used to govern architecture.

ECOS decisions may provide evidence to FM-M4.

FM-M4 may define future methodology that is subsequently adopted by ECOS.

However:

```text
FM-M4 shall not directly govern ECOS.

ECOS shall not directly govern FM-M4.
```

## 4.3 Tranche Execution Boundary

No ECOS tranche shall be opened as part of FM-M4.

No FM-M4 tranche shall be recorded as an ECOS tranche.

Governance records shall be maintained independently.

Evidence may be referenced across programmes.

Governance authority shall remain programme-local.

# 5. Problem Statement

The ADR-0101 through ADR-0106 programme repeatedly produced governance behaviour that was not previously formalised.

Examples include:

shared understanding development
evidence-based review
independent challenge
structured amendment cycles
ratification packages
authority acts
open-question governance
programme-level governance oversight

These governance activities became increasingly structured and repeatable.

The extent to which these behaviours constitute an emerging Fugue governance framework has not yet been formally evaluated.

# 6. Objectives

## O1

Extract and document governance patterns observed across the ADR programme.

## O2

Identify reusable governance concepts and primitives.

## O3

Define a candidate architecture governance lifecycle.

## O4

Define a candidate governance artefact taxonomy.

## O5

Define a candidate review taxonomy.

## O6

Define a candidate authority and ratification model.

## O7

Identify reusable governance templates.

## O8

Identify Fugue governance skill opportunities.

## O9

Determine whether governance methodology itself should become governed architecture.

## O10

Produce recommendations for future governance ADR programmes.

# 7. Key Questions

FM-M4 shall answer:

## Q1

What governance lifecycle emerged from ADR-0101 through ADR-0106?

## Q2

Which governance patterns were repeatedly observed?

## Q3

Which patterns should become standards?

## Q4

Which governance artefacts should be mandatory?

## Q5

Which review types should become first-class governance concepts?

## Q6

What authority model emerged?

## Q7

How should ratification be governed?

## Q8

How should open questions be governed?

## Q9

Should governance itself be governed by ADRs?

## Q10

Should a formal Fugue Architecture Governance Lifecycle exist?

# 8. Expected Outputs

## Primary Outputs

```text
architecture-governance-model.md

review-taxonomy.md

authority-model.md

governance-artefact-taxonomy.md

governance-primitives.md

governance-template-catalogue.md

governance-skill-opportunities.md

governance-adr-programme-proposal.md
```

## Secondary Outputs

```text
Governance Pattern Analysis

Governance Risk Analysis

Governance Gap Analysis

Governance Recommendations
```

# 9. Success Criteria

FM-M4 shall be considered successful when:

SC1

A candidate governance lifecycle is documented.

SC2

Governance artefacts are identified and classified.

SC3

Review types are documented and defined.

SC4

Authority concepts are explicitly defined.

SC5

Governance templates are identified.

SC6

Governance skill opportunities are identified.

SC7

A governance ADR roadmap is produced.

SC8

Recommendations are produced regarding institutionalisation.

# 10. Candidate Follow-On Work

Successful completion of FM-M4 may result in:

```text
ADR-GOV-0101
Fugue Architecture Governance Lifecycle

ADR-GOV-0102
Governance Artefact Taxonomy

ADR-GOV-0103
Review and Challenge Process

ADR-GOV-0104
Authority and Ratification Model

ADR-GOV-0105
Open Question Governance

ADR-GOV-0106
Governance Templates and Standard Forms
```

and potentially:

```text
fugue-review

fugue-ratification

fugue-authority

fugue-open-question

fugue-governance enhancements
```

# 11. Authority Basis

FM-M4 is authorised as a methodology discovery and formalisation tranche.

Its purpose is observational, analytical and constitutional.

FM-M4 does not create binding governance.

FM-M4 creates candidate governance models and recommendations.

Binding governance may only arise through subsequent governance review, amendment, ratification and authority decision processes established after completion of FM-M4.

## Constitutional Note

FM-M4 represents the first tranche whose subject is Fugue itself, rather than a system governed by Fugue.

Accordingly, FM-M4 should be regarded as a methodology-governance exercise rather than an architecture-governance exercise.

The tranche analyses the governance process that produced ADR-0101 through ADR-0106 and determines whether that process should itself become part of the formal constitutional and governance foundations of the Fugue system.

---

End of Charter