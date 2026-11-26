# AUTHORITY RESPONSE
## RA-TAX:2 PHASE 3 OPENING INTERVIEW

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-TAX:2

**Status:** CONFIRMED

---

# 1. Tranche Identity

Confirmed.

```text
ID

RA-TAX:2
```

```text
Formal Name

Registry Taxonomy
```

```text
Parent Programme

REGISTRY-ARCHITECTURE
```

No amendment.

---

# 2. Authority Grants

## A1 — Standing Pause Lifts

Determination:

```text
None Required
```

The Authority confirms:

```text
B1–B9 remain in force.

No standing pause names
RA-TAX:2 directly.

No pause lift is required.
```

Existing constraints are carried forward unchanged.

---

## A2 — Opening Authorisation

Confirmed.

The Authority adopts verbatim:

```text
RA-TAX-2-COMMISSION-01 §16
```

specifically:

```text
RA-TAX:2

APPROVED TO OPEN
```

and

```text
Directs execution of the
tranche-open transition process.
```

No alternate wording supplied.

---

## A3 — Per-Precondition Decisions

### EP-7

T-8 API-side sequencing

Determination:

```text
CONFIRMED
```

Taxonomy ownership:

```text
RA-TAX:2
```

API ownership:

```text
RA-API:4
```

Relationship ownership:

```text
RA-REL:3
```

Any federation implications:

```text
RA-FED:5
```

The Authority explicitly determines:

```text
RA-TAX:2 may resolve
the taxonomy side of T-8.

RA-TAX:2 shall not attempt to
resolve API behaviour.

That work remains routed
to RA-API:4.
```

EP-7 therefore becomes:

```text
RESOLVED BY DECISION
```

for opening purposes.

---

# 3. Charter Provenance

Confirmed.

```text
TIER-1
```

The Authority accepts:

```text
SUCCESSOR_TRANCHE_CHARTER.md
```

as planning evidence only.

Where any difference exists:

```text
RA-TAX-2-COMMISSION-01

GOVERNS
```

The commission is authoritative.

---

# 4. Mandate, Scope & Non-Goals

Confirmed.

The tranche shall define:

```text
Families

Types

Instances

Allocation Rules

Classification Semantics
```

through:

```text
D-5

registry-taxonomy-v1.md

D-6

registry-family-v1.md

D-7

registry-type-v1.md
```

The tranche contributes directly to:

```text
CC-6

and

CC-2
```

No amendment.

---

# 4A. Family vs Type

Authority Guidance

Current expectation:

```text
Family

is a semantic domain.
```

```text
Type

is a classification
within a Family.
```

The tranche is not required to preserve
this model if evidence contradicts it.

However the Authority currently expects:

```text
Family

>

Type

>

Instance
```

rather than:

```text
Type

>

Instance
```

alone.

---

# 4B. Type vs Instance

Authority Guidance

Current expectation:

```text
An Instance participates
through a Type.

A Type participates
through a Family.
```

Therefore:

```text
Family

contains Types

Types

contain Instances
```

unless analysis disproves this.

---

# 4C. Ownership of Meaning

Authority Position

Meaning belongs to:

```text
Families
```

first.

Types specialise meaning.

Instances realise meaning.

The tranche should test this hypothesis.

Do not assume Type owns meaning.

---

# 4D. Classification Stability

Authority Position

Classification must survive:

```text
Implementation change

Storage change

Runtime change
```

and ideally:

```text
Version progression
```

unless a lineage event requires reclassification.

---

# 4E. Cross-Implementation Consistency

Authority Position

Equivalent Registry Objects should
classify identically regardless of:

```text
Python

Go

RegistryHub

Lattice

Future Implementations
```

This is a core acceptance condition.

---

# 4F. Candidate Family Inventory

The Authority confirms the minimum inventory.

Additionally evaluate:

```text
Governance

Capability

Topology
```

as candidate families.

No approval implied.

Evaluation only.

---

# 5. Governance Rulings

Confirmed.

---

## R-TAX-1

```text
RA-P1 .. RA-P5 bind
all RA-TAX:2 work.
```

APPROVED

---

## R-TAX-2

```text
Commission non-goals bind.
```

APPROVED

---

## R-TAX-3

```text
Registry Core outputs
shall not be re-derived.
```

APPROVED

---

## R-TAX-4

```text
Recover Once

Reuse Many Times
```

APPROVED

---

## R-TAX-5

```text
WF-6 .. WF-8

AF-1 .. AF-4
```

are binding architectural context.

APPROVED

---

# 6. DECOR Anchor

Confirmed.

```text
DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2
```

---

# 7. Routed Items

Confirmed.

In scope:

```text
T-7

T-10

G-7

G-8

G-10

Taxonomy side of T-8
```

Out of scope:

```text
API side of T-8

RA-API:4
```

```text
Relationship semantics

RA-REL:3
```

```text
Federation

RA-FED:5
```

```text
FCQR and Governance Debt
activities
```

Observation is permitted.

Disposition is not.

---

# 8. Record Locations

Confirmed.

Records:

```text
.fugue/history/
REGISTRY-ARCHITECTURE/
RA-TAX-2/
```

Results:

```text
tests/results/
REGISTRY-ARCHITECTURE/
RA-TAX-2/
```

No amendment.

---

# 9. Personnel & Mode

Confirmed.

```text
Tech Lead
Authority
```

```text
Executor
ZED
```

```text
Mode

REGISTRY-ARCHITECTURE

Governance
+
Corpus Reuse
+
Taxonomy Specification
```

---

# 10. Protected-Area Expectations

Confirmed.

Expected position:

```text
No direct writes to:

docs/adr/

docs/design/

docs/architecture/
```

during tranche execution.

Normal B7 protections remain active.

---

# 11. Additional Authority Context

The Authority adds one additional principle.

## ACX-T1

```text
The taxonomy is expected
to organise meaning.

Not implementation.
```

If an observed taxonomy merely reflects:

```text
Code Layout

File Layout

Repository Layout
```

it should be treated as suspect until
an architectural justification exists.

The desired outcome is:

```text
Semantic Classification
```

not:

```text
Structural Classification.
```

---

# Final Determination

The Authority determines:

```text
Phase 3 Interview

COMPLETE
```

```text
EP-7

RESOLVED BY DECISION
```

```text
All Opening Preconditions

SATISFIED
```

Proceed to:

```text
Phase 3A

Authority Context Review

then

Phases 4–8 Activation
```

for:

```text
RA-TAX:2

Registry Taxonomy
```

---

**TRANCHE STATUS:**
APPROVED TO ACTIVATE

**NEXT AUTHORITY EVENT:**
RA-TAX:2 ACTIVE

---
END OF RESPONSE
