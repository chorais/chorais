# AUTHORITY CONTEXT
## RA-TAX:2 Phase 3A Response

**Purpose:**
Informational architecture context.

Creates no authority.

Creates no scope.

Creates no disposition.

This context is provided to improve interpretation of evidence and
to aid taxonomy analysis.

---

# ACX-T2
## Registry Domain And Registry Family Are Distinct Concepts

The Authority believes a key architectural distinction has emerged
which is not yet fully visible in the programme record.

The original registry-family analyses repeatedly separate:

```text
Ownership Domains

Runtime Boundaries

Registry Categories
```

and caution against conflating them. 【1-f0ef30】【2-697136】【3-00a36e】

The Authority therefore proposes the following working distinction
for evaluation during RA-TAX:2.

---

## Registry Domain

A Registry Domain is:

```text
An ownership, authority,
and meaning boundary.
```

A Registry Domain answers:

```text
Who owns this meaning?

Who governs this meaning?

Who is authoritative for this meaning?
```

Examples may include:

```text
Chorais

Lattice

Synaptic

Future First-Class Systems
```

The concept aligns most closely with the ownership-domain concepts
described throughout the federation and topology analyses. 【1-f0ef30】【2-697136】【3-00a36e】

A Registry Domain is not a Registry Family.

---

## Registry Family

A Registry Family is:

```text
A category registry
holding a particular class
of Registry Objects.
```

A Registry Family answers:

```text
What kind of thing
is held here?
```

Candidate examples include:

```text
Personas

Clusters

Pipes

Filters

Perspectives

Lenses
```

Family ownership remains with a Registry Domain.

A Family does not own meaning independently
of its Domain.

Rather:

```text
Domain

owns meaning.

Family

organises meaning.
```

This distinction is provided as a hypothesis for analysis,
not as a determination.

---

# ACX-T3
## RegistryHub Appears To Realise The Registry Entrypoint Role

The Authority notes that the topology analysis reached the
conclusion that RegistryHub should not appear as a federation
topology node and is best understood as an implementation
realising a registry-entrypoint role. 【2-697136】

Accordingly the Authority's current working interpretation is:

```text
Layer 1

Distributed Registry
```

Discovery and federation surface.

---

```text
Layer 2

Registry Domains
```

Examples:

```text
Chorais

Lattice

Synaptic
```

Ownership and authority boundaries.

---

```text
Layer 3

Registry Entrypoint
```

The realised local registry surface.

Today:

```text
RegistryHub
```

appears to implement this role for Chorais. 【2-697136】

---

```text
Layer 4

Registry Families
```

Examples:

```text
Personas

Clusters

Pipes

Filters
```

or:

```text
Perspectives

Lenses

Collections
```

depending on Domain. 【3-00a36e】

---

```text
Layer 5

Registry Objects
```

Examples:

```text
Analyst@1.0.0

Researcher@1.0.0

Arbiter@1.0.0
```

which participate within a Family.

---

# ACX-T4
## Taxonomy Versus Topology

The Authority believes an important anti-pattern is now visible.

```text
Do not confuse:

Topology

and

Taxonomy.
```

Topology answers:

```text
Where?

Who owns?

How discovered?
```

Taxonomy answers:

```text
What kind of thing is this?
```

The existence of a federated registry surface does not imply
that Registry Domains and Registry Families occupy the same
taxonomic layer.

---

# ACX-T5
## Future Federation Compatibility

The Authority expects the taxonomy produced by RA-TAX:2
to remain valid whether the Registry is:

```text
Local

Distributed

Federated

Multi-Domain
```

The taxonomy should therefore be defined independently of:

```text
Mesh Structure

Node Count

Deployment Shape

Runtime Placement
```

consistent with the ownership-domain and locator-disciplines
recorded in the analysed material. 【4-3b0367】【1-f0ef30】【2-697136】

---

# ACX-T6
## Primary Question For The Tranche

The Authority recommends that RA-TAX:2 explicitly test:

```text
Are Personas, Clusters,
Pipes, Filters, Perspectives
and Lenses

Registry Families

or

Registry Types?
```

and determine the answer from evidence.

The Authority's current expectation is:

```text
Chorais

is a Registry Domain.

Lattice

is a Registry Domain.

Personas

is a Registry Family.

Clusters

is a Registry Family.
```

However this remains an architectural hypothesis,
not an authority determination.

The tranche is expected to validate or reject it.

---

# End-State Question

The desired outcome is not a list of names.

The desired outcome is a coherent semantic model capable of
supporting:

```text
One Logical Registry Surface

Many Registry Domains

Many Registry Families

Many Implementations

Many Nodes
```

without requiring future tranches to revisit
taxonomy fundamentals.

---
END OF AUTHORITY CONTEXT
