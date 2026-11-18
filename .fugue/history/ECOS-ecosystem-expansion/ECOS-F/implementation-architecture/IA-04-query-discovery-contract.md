# ECOS-F Shared Understanding

# IA-04 - Query & Discovery Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the query and discovery contract used throughout ECOS-F.

This contract establishes:

- Query semantics
- Discovery semantics
- Query document structure
- Output scopes
- Evaluation contexts
- Filter semantics
- Registry discovery behaviour
- Knowledge query behaviour
- Intrinsic fields
- Computed fields
- Shadow fields

This contract does not define:

- Query pipelines
- Query variables
- Query joins
- Query scripting
- Query workflow orchestration
- Registry federation
- Mesh routing
- Candidate selection heuristics

These remain separate concerns.

---

# 1. Foundational Principles

## 1.1 Query Principle

Queries describe:

```text
Search Space
+
Evaluation Rules
+
Output Expectations
```

Queries do not describe execution workflows.

---

## 1.2 Discovery Principle

Discovery is Query.

Discovery and Query share the same document structure.

The distinction is the target provider and result cardinality.

---

## 1.3 Non-Procedural Principle

Queries are declarative.

Queries must not contain:

- Variables
- Assignments
- Pipelines
- Control flow
- Sequential execution blocks

---

## 1.4 No Query Chaining

Queries execute independently.

Query outputs shall not be named and reused within subsequent query sections.

Examples explicitly excluded:

```text
INTO
LET
VAR
WITH
PIPELINE
```

---

# 2. Query Document

## 2.1 Canonical Structure

```yaml
from:
  - perspective://customer/*

using:
  - perspective://finance

where:
  - lifecycle=active

sort:
  - created desc

limit: 100

as: references
```

---

## 2.2 Query Sections

Supported sections:

```text
FROM
USING
WHERE
SORT
LIMIT
AS
```

Additional sections require explicit architecture approval.

---

# 3. FROM

## 3.1 Purpose

FROM defines the query search space.

---

## 3.2 Registry Discovery Examples

```yaml
from:
  - chorais://personas/core/*
```

```yaml
from:
  - plugins://com.somewhere/*
```

---

## 3.3 Knowledge Query Examples

```yaml
from:
  - assertion://**
```

```yaml
from:
  - engram://**
```

---

# 4. USING

## 4.1 Purpose

USING defines evaluation context.

---

## 4.2 Evaluation Context

Some fields are not directly stored properties.

Their values depend upon:

- Perspective
- Lens
- Time
- Viewer
- Context

---

## 4.3 Example

```yaml
using:
  - perspective://finance
```

This context may influence:

```text
Confidence
Trust
Maturity
Importance
Priority
```

and other computed fields.

---

## 4.4 Optionality

Queries that operate only on intrinsic fields do not require a USING context.

---

# 5. WHERE

## 5.1 Purpose

WHERE defines filter criteria.

---

## 5.2 Conjunctive Semantics

All filters are conjunctive.

Each filter further narrows the candidate set.

Conceptually:

```text
Candidate Set

↓

Filter 1

↓

Filter 2

↓

Filter 3

↓

Result
```

---

## 5.3 Boolean Operators

Explicit AND and OR operators are not part of Version 1.

Boolean expression parsing is intentionally excluded.

---

# 6. Filter Operators

## 6.1 Equality

```text
=
!=
```

Examples:

```text
lifecycle=active
```

```text
owner!=finance
```

---

## 6.2 Numeric Comparison

```text
>
>=

<
<=
```

Examples:

```text
confidence>0.7
```

```text
maturity>=0.8
```

---

## 6.3 String Operators

### Contains

```text
~=
```

Example:

```text
name~=finance
```

---

### Starts With

```text
^=
```

Example:

```text
namespace^=customer/
```

---

### Ends With

```text
$=
```

Example:

```text
name$=/finance
```

---

## 6.4 Set Membership

```text
in
```

Example:

```text
id in [id1,id2,id3]
```

---

# 7. Field Types

## 7.1 Purpose

Queries operate against four field classes.

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields
- Query Projections

---

# 8. Intrinsic Fields

## 8.1 Definition

Intrinsic Fields are authoritative properties owned directly by the Record Envelope.

Examples:

```text
id
type
created
modified
version
lifecycle
storageClass
```

---

## 8.2 Characteristics

Intrinsic Fields:

- require no payload hydration
- require no evaluation context
- are directly queryable

---

# 9. Computed Fields

## 9.1 Definition

Computed Fields require evaluation.

Their values are context-sensitive.

---

## 9.2 Examples

Examples include:

```text
confidence
trust
maturity
importance
priority
```

---

## 9.3 Evaluation Context Requirement

Computed Fields may require:

```text
Perspective
Lens
Viewer
Time
```

to evaluate.

---

## 9.4 Query Rule

Queries against Computed Fields must provide an Evaluation Context when required.

Example:

```yaml
using:
  - perspective://finance
```

---

# 10. Canonical Query Fields

## 10.1 Purpose

Canonical Query Fields expose domain-relevant
knowledge concepts in a uniform query surface.

Canonical Query Fields bridge knowledge semantics
and efficient query execution.

---

## 10.2 Characteristics

Canonical Query Fields:

- are provider independent
- are queryable
- are derived from authoritative payloads
- may be projected by implementations
- do not replace payload authority

---

## 10.3 Assertion Examples

Assertion Query Fields may include:

subject
verb
object
source

---

## 10.4 Relationship Examples

Relationship Query Fields may include:

sourceReference
relationshipType
targetReference

---

## 10.5 Perspective Examples

Perspective Query Fields may include:

name
owner
scope

---

## 10.6 Query Behaviour

Canonical Query Fields shall be queryable
without requiring full payload hydration
where practical.

Implementations remain free to determine
how this capability is realised.


# 11. Query Projections

## 11.1 Purpose

Query Projections provide efficient access to
Canonical Query Fields and other query-relevant
data without requiring full payload hydration.

---

## 11.2 Architectural Rule

Query Projections are implementation-specific.

The Query Contract defines what may be queried.

Providers define how querying is realised.

---

## 11.3 Authority Rule

Query Projections are not authoritative.

Payload remains authoritative.

Query Projections must be regenerated whenever
their source data changes.

---

## 11.4 Use Cases

Examples:

```text
author
namespace
category
owner

subject
verb
object
source

sourceReference
targetReference
relationshipType
```

where:

- frequent filtering is expected
- full payload hydration is expensive

---

## 11.5 Architectural Role

Shadow Fields are:

```text
Projection
```

not:

```text
Index
```

---

# Optional Lightweight Projection Representation

### Important

The following representation is advisory.

Providers may instead use:

- Database Columns
- Generated Columns
- Projection Tables
- Secondary Indexes
- Dedicated Projection Stores

where appropriate.

For example, a PostgreSQL implementation
may expose Canonical Query Fields directly
through table structures and therefore
require no serialised projection format.

## 11.6 Purpose

Shadow Fields must remain lightweight.

Implementations must avoid payload duplication.

---

## 11.7 Preferred Representation

Recommended format:

```text
author=Bob Smith;
namespace=customer;
category=finance;
```

---

## 11.8 Characteristics

This representation:

- is language agnostic
- is serialisable
- is compact
- is easy to parse
- avoids full JSON overhead

---

# 12. Shadow Field Escaping

## 12.1 Escape Character

The backslash (`\`) is the canonical escape character.

---

## 12.2 Escaped Characters

Examples:

```text
\;
\=
\\
```

---

## 12.3 Example

Value:

```text
Smith; Jones
```

Stored as:

```text
author=Smith\; Jones;
```

---

Value:

```text
name=value
```

Stored as:

```text
text=name\=value;
```

---

## 12.4 Parsing Rule

Implementations must process escapes prior to key-value extraction.

---

# 13. SORT

## 13.1 Purpose

Defines result ordering.

---

## 13.2 Example

```yaml
sort:
  - created desc
  - confidence asc
```

---

## 13.3 Multi-Level Sorting

Multiple sort statements are applied in sequence.

---

# 14. LIMIT

## 14.1 Purpose

Constrains result size.

---

## 14.2 Example

```yaml
limit: 100
```

---

## 14.3 Implementation Independence

Implementations may use:

- cursor paging
- offset paging
- continuation tokens
- streaming

internally.

---

# 15. Output Scopes

## 15.1 Purpose

AS controls query materialisation.

---

## 15.2 Count

```yaml
as: count
```

Returns:

```text
Integer
```

only.

---

## 15.3 Ids

```yaml
as: ids
```

Returns:

```text
RecordId collection
```

---

## 15.4 References

```yaml
as: references
```

Returns:

```text
Reference collection
```

---

## 15.5 Headers

```yaml
as: headers
```

Returns:

```text
Envelope info
without payload
```

---

## 15.6 Records

```yaml
as: records
```

Returns:

```text
Full record structures
```

---

## 15.7 Payloads

```yaml
as: payloads
```

Returns:

```text
Payload content only
```

---

## 15.8 Hydrated

```yaml
as: hydrated
```

Returns:

```text
Runtime-hydrated object models
```

---

# 16. Registry Discovery

## 16.1 Query Model

Registry queries use the same Query Document model.

---

## 16.2 Registry Filters

Registry providers evaluate:

```text
Key
Namespace
Version
Author
Category
```

and other metadata they expose.

---

## 16.3 Registry Semantics

Registry queries do not evaluate payload semantics.

---

# 17. Knowledge Queries

## 17.1 Query Model

Knowledge queries use the same Query Document structure.

---

## 17.2 Knowledge Semantics

Knowledge queries may evaluate:

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields
- Payload Data

with Query Projections used by providers
where appropriate to avoid unnecessary
payload hydration.

(subject to provider capabilities.)

---

# 18. Query Capability Advertisement

## 18.1 Purpose

Providers expose supported query capabilities.

---

## 18.2 Examples

Registry Provider:

```text
author
version
namespace
```

---

Perspective Provider:

```text
owner
scope
tags
```

---

Assertion Provider:

```text
confidence
evidence
lifecycle
```

---

## 18.3 Validation

Queries using unsupported fields shall fail validation.

---

# 19. Explicit Non-Goals

Version 1 intentionally excludes:

```text
JOIN
UNION
LET
INTO
PIPELINE
SCRIPTING
VARIABLES
SUBQUERIES
WORKFLOWS
QUERY REUSE
```

These are outside the scope of ECOS-F query semantics.

---

# Current Position Summary

```text
Discovery
    =
    Query

Query
    =
    Document

Filters
    =
    Conjunctive

Intrinsic Fields
    =
    Native Record Properties

Computed Fields
    =
    Evaluation Dependent

Canonical Query Fields
    =
    Knowledge Query Surface

Query Projections
    =
    Provider Optimisation Surface

Payload
    =
    Authoritative

Queries
    =
    Declarative

Query Chaining
    =
    Prohibited
```

## IA-04 Findings

### IA-04.1

Discovery and Query share a common document model.

### IA-04.2

Queries are declarative and non-procedural.

### IA-04.3

Queries execute independently and do not support pipeline construction.

### IA-04.4

Queryable fields are categorised as:

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields

### IA-04.5

Computed Fields may require Perspective-based evaluation contexts.

### IA-04.6

Canonical Query Fields expose domain-level knowledge concepts for efficient querying.

### IA-04.7

Query Projections are implementation-specific optimisation surfaces and do not form part of canonical record authority.

### IA-04.8

Providers may realise Query Projections through columns, indexes, generated metadata, lightweight serialisations or projection stores.


### IA-04.9

Registry discovery and knowledge querying use the same Query Document Contract while exposing different field capabilities.

### IA-04.10

Output scopes explicitly control result materialisation and retrieval cost.
