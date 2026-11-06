# ECOS-E:8B Commission — Memory Scope & Segmentation

DIRECTIVE ID:
ECOS-E:8B

Title:
Memory Scope & Segmentation

Status:
COMMISSIONED

Classification:
Assessment
Topology
Isolation
Memory Architecture Validation

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8C
ECOS-E:8D
ECOS-E:8E
ECOS-E:9
ECOS-E:10

Origin:
ECOS-E:4
ECOS-E:5
ECOS-E:7
ECOS-E:8A
AE-7
F-8A-1

Context

ECOS-E:8A validated that:

SQLite

Redis

Qdrant


successfully realise the accepted Memory Provider Object Model.

The following were validated:

Registration

Admission

Configuration Consumption

Execution

Observation


without architectural modification.

The provider question is therefore considered answered.

The next question is:

What memory are those
providers actually serving?


The accepted Memory Object Model contains concepts including:

Identity

Space

Persistence

Mutation

Retrieval

Composition

Lifecycle


However the platform's memory segmentation and scope model remain undefined.

The programme must now determine:

How memory should
be organised.

Primary Question
What are the accepted
scope, segmentation,
namespace and sharing
boundaries for memory
within Chorais?

Consumed Inputs
Mandatory
Memory Object Model v1

ECOS-E:4 Findings

ECOS-E:5 Findings

ECOS-E:7 Findings

ECOS-E:8A Validation Report

Reference Provider Matrix

Object Model Coverage Report

SQLite Blueprint

Redis Blueprint

Qdrant Blueprint

FC-001

FC-003A

FC-003B

FC-004

FC-004B

AE-7

Hypotheses

The concern shall evaluate, not assume, the following hypotheses.

H-1
Execution memory
should be isolated.

H-2
Memory sharing
should be explicit.

H-3
Shared memory spaces
are a valid memory model
concept.

H-4
Global memory spaces
are a valid memory model
concept.

H-5
Memory namespaces
are required in order
to prevent unintended
cross-execution memory
contamination.

Assessment Area B-1
Execution Scope

Determine whether memory should default to:

Execution-Scoped


Questions:

Can execution A
see execution B?

Should execution A
see execution B?

What happens when the
same scena runs twice?


Specific concern:

Can execution memory
overwrite unrelated
execution memory?

Assessment Area B-2
Scena Scope

Determine whether memory is naturally associated with:

Executions

or

Scenas


Questions:

Should multiple executions
of a scena share memory?

Should they remain isolated?

What ownership model
best preserves determinism?

Assessment Area B-3
Shared Memory

Determine whether shared memory lanes should exist.

Questions:

Can memory be shared?

How is sharing declared?

Who owns a shared lane?

Who can write?

Who can read?


The burden is:

Ownership

Visibility

Safety

Assessment Area B-4
Global Memory

Determine whether a global memory surface is valid.

Questions:

Should globally-visible
memory exist?

What belongs there?

What does not belong there?

How does it differ from
shared memory?

Assessment Area B-5
Namespace Model

Determine whether memory namespaces are required.

Evaluate candidate structure:

Global

↓

Shared

↓

Scena

↓

Execution


and alternative structures discovered during assessment.

Questions:

How are memory spaces named?

How are collisions prevented?

How are spaces discovered?

How are spaces observed?

Investigation
INV-8B-1
Memory Writeback Context

Origin:

F-8A-1


Observation:

memory_writeback()

↓

backend.write(entry, context)

↓

MemoryBackend.write(entry)


A context parameter is supplied but appears unconsumed.

Investigation Questions

Determine:

What is context?

Who creates it?

Who supplies it?

What fields does it carry?

Who consumes it?

Has any backend ever
consumed it?

Segmentation Assessment

Determine whether context represents:

Execution Identity

Scena Identity

Namespace Identity

Memory Space Identity

Lane Identity

Ownership Information


or similar segmentation concerns.

Closure Question

Determine whether:

context


is:

Historical Drift

or

An Unconsumed Segmentation
Surface


The concern shall provide evidence.

Not assumptions.

Reference Provider Usage

The following providers remain validation substrates:

SQLite

Redis

Qdrant


The purpose is not provider validation.

The purpose is evaluating:

Memory Scope

Isolation

Sharing

Namespaces


using already-validated providers.

Explicit Non-Scope

Not authorised:

Memory Composition Models


Consumer:

ECOS-E:8C


Not authorised:

Lifecycle

Retention

Hibernate

Cold/Warm/Hot Storage

Reclamation


Consumer:

ECOS-E:8D


Not authorised:

Operational TTL

Recovery

Operational Fidelity

AE-7 Resolution


Consumer:

ECOS-E:8E


Not authorised:

Provider Revalidation

Configuration Governance Reassessment

FC-003 Reopening

FC-004 Reopening


These concerns are considered closed.

Required Deliverables
Memory Scope Report

Memory Segmentation Report

Memory Namespace Report

Shared Memory Assessment

Global Memory Assessment

INV-8B-1 Investigation Report

Topology Recommendations

Ownership Model Findings

Acceptance Matrix
Scope
ID	RequirementSCP-1	Execution scope assessed
SCP-2	Scena scope assessed
SCP-3	Shared scope assessed
SCP-4	Global scope assessed
SCP-5	Ownership boundaries documented
Namespace
ID	RequirementNS-1	Namespace model documented
NS-2	Collision model assessed
NS-3	Discovery model assessed
NS-4	Observation model assessed
NS-5	Namespace recommendations produced
Sharing
ID	RequirementSHR-1	Shared memory evaluated
SHR-2	Read ownership evaluated
SHR-3	Write ownership evaluated
SHR-4	Visibility boundaries assessed
SHR-5	Sharing recommendations produced
Investigation
ID	RequirementINV-1	memory_writeback context traced
INV-2	Context creator identified
INV-3	Context fields documented
INV-4	Context consumer analysis completed
INV-5	Historical Drift vs Segmentation Surface determined
Deliverables
ID	RequirementDEL-1	Scope report produced
DEL-2	Namespace report produced
DEL-3	Shared-memory report produced
DEL-4	Investigation report produced
DEL-5	Recommendations produced
Success Criteria

ECOS-E:8B is successful when:

Memory ownership
boundaries are understood.


and

Memory segmentation
boundaries are understood.


and

Memory namespace
expectations are understood.


and

Shared-memory behaviour
is understood.


and

Global-memory behaviour
is understood.


and

INV-8B-1 is answered
through evidence.

Closure Question
How should memory be
segmented, isolated,
shared, named and owned
within the accepted
Memory Object Model?

Authority Intent
E:8A established that
memory providers work.

E:8B shall determine
what memory topology
those providers should
serve.


The burden is not provider validation.

The burden is establishing the accepted:

Memory Scope Model

Memory Ownership Model

Memory Namespace Model


that successor stages will build upon.
