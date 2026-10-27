# RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01

**Status:** Shared Understanding Reached  
**Discussion Area:** Topic 3 - Resources & Exposure  
**Participants:** Authority Discussion Session  
**Purpose:** Establish a shared architectural understanding prior to ADR commissioning and codebase-alignment review.

---

# 1. Scope

This artefact captures the shared understanding derived during Topic 3 discussions.

It is:

```text
Pre-ADR

Non-ratified

Authority-discussion output
```

It is intended to become an evidential input to:

```text
Codebase-alignment review

ADR commissioning

Plugin Architecture ADR drafting
```

This artefact intentionally focuses on:

```text
Resource Identity

Resource Discovery

Resource Measurement

Resource Availability

Resource Federation
```

The discussion intentionally defers:

```text
Scheduling

Runtime Selection

Query Operators

Backoff Strategies

Execution Arbitration
```

to Topic 5.

---

# 2. Core Determination

Resources are not:

```text
Capabilities

Traits

Plugins

Exposure Surfaces
```

Resources are a distinct architectural concept.

Current shared understanding:

```text
Resources expose:

Measurement Surfaces

and/or

Availability Surfaces
```

---

# 3. Resource Definition

## 3.1 Resource

A resource is understood as:

```text
A measurable, observable,
or externally reachable thing.
```

Resources answer:

```text
What exists?

What is available?

What is reachable?

What capacity exists?
```

---

## 3.2 Example Resources

Illustrative examples include:

```text
CPU

GPU

Memory

Filesystem

Network

RabbitMQ

Qdrant Endpoint

AWS Account

S3 Bucket

ImageMagick
```

---

## 3.3 Resources Are Not Capabilities

Example:

```text
Capability:
vector-storage
```

answers:

```text
What can this object do?
```

---

Example:

```text
Resource:
Qdrant Endpoint
```

answers:

```text
What infrastructure exists?
```

These concepts must remain separate.

---

# 4. Resource Registry

## 4.1 Registry Object Type

Current shared understanding:

Resources should become a first-class RegistryHub registry category.

Examples:

```text
resource:
gpu

resource:
filesystem

resource:
rabbitmq

resource:
imagemagick
```

---

## 4.2 Registry Benefits

Resource registry objects gain:

```text
Identity

Version

Namespace

Governance

Trust

Provenance
```

through existing RegistryHub mechanisms.

---

## 4.3 Architectural Position

Current leaning:

```text
Capabilities
```

and

```text
Resources
```

should both become RegistryHub categories rather than special-purpose metadata structures.

---

# 5. Resource Ownership

## 5.1 Node Ownership

Current shared understanding:

```text
Resources belong to Nodes.
```

A node can directly determine:

```text
Availability

Reachability

Capacity

Measurements
```

through local observation.

---

## 5.2 Runtime Relationship

The runtime consumes resource information.

The runtime does not inherently own resources.

This distinction becomes particularly important in federated topologies.

---

# 6. Resource Measurement

## 6.1 Measurement Surfaces

Resources may expose measurable data.

Examples:

```text
GPU
  free_vram

CPU
  core_count

Memory
  free_memory

Filesystem
  free_space
```

---

## 6.2 Availability Surfaces

Resources may expose availability information.

Examples:

```text
ImageMagick
  hasCmd(ImageMagick)

RabbitMQ
  reachable == true

Qdrant
  endpoint_reachable == true
```

---

## 6.3 Resource Observations

Measurements represent observations.

They do not represent guarantees.

Current understanding:

```text
Resources are observed.

Resources are not assumed.
```

---

# 7. Resource Federation

## 7.1 Observation-Based Federation

Current shared understanding:

```text
Federate observations.

Do not federate assumptions.
```

Nodes perform local measurement.

Nodes advertise the resulting observations.

---

## 7.2 Example

Illustrative observation:

```json
{
  "gpu": true,
  "free_vram": 18.2,
  "timestamp": "HH:MM:SS.MMM"
}
```

The federated estate distributes the observation.

The federated estate does not distribute predictions.

---

## 7.3 Observation Freshness

Federated resource information represents:

```text
Most Recently Known State
```

rather than:

```text
Guaranteed Current State
```

This distinction is considered fundamental to federated execution.

---

# 8. Local vs Federated Evaluation

## 8.1 Local Evaluation

Current direction:

```text
Always Just-In-Time.
```

When evaluating local resources, the node should obtain current information directly whenever possible.

---

## 8.2 Federated Evaluation

Current direction:

```text
Use latest advertised observations.
```

Federated decisions necessarily operate with some degree of staleness.

This is considered an expected property of a distributed mesh.

---

# 9. Resource Queries

## 9.1 Query Participation

Resources may participate in matching surfaces.

Illustrative examples:

```yaml
gpu_vram >= 8GB
```

```yaml
filesystem.free >= 500GB
```

```yaml
hasCmd(ImageMagick)
```

---

## 9.2 Resource Evaluation

Resources participate in evaluation.

Resources do not themselves perform selection.

Selection mechanisms remain a separate concern.

---

# 10. Resource Versions

## 10.1 Resource Registry Objects

Current leaning:

Resource registry objects may carry:

```text
Version

Namespace

Identity
```

through RegistryHub mechanisms.

---

## 10.2 Measurement Evolution

Versioning may become useful where resource measurement evolves.

Example:

```text
gpu_measure@1.0

gpu_measure@2.0
```

allowing provenance of measurement strategies.

---

## 10.3 Current Position

No specialised resource-versioning mechanism is currently required.

RegistryHub versioning is presently considered sufficient.

---

# 11. Resource Sensitive Objects

## 11.1 Clarification

The discussion distinguishes between:

```text
Plugins
```

and:

```text
Resource-Sensitive Registry Objects
```

A plugin is a deployment artefact.

A provider, endpoint, tool or similar registry object may be resource-sensitive.

---

## 11.2 Runtime State

Current leaning:

Resource-sensitive registry objects may eventually support runtime states such as:

```text
Available

Busy

Paused

Waiting

Backoff

Unavailable
```

No final architecture is adopted.

Runtime state management is deferred.

---

# 11A. Registry Resolution Trust Hooks

## 11A.1 Resolution Participation

Current shared understanding:

Registry resolution must provide a participation surface for:

```text
Trust Evaluation

Governance Evaluation

Admissibility Evaluation
```

before a resolved registry object may be returned for execution.

---

## 11A.2 Resolution Pipeline

Illustrative future shape:

```text
Registry Query

↓

Candidate Set

↓

Trust Evaluation

↓

Governance Evaluation

↓

Resolution Outcome
```

---

## 11A.3 Consequences

Resolution may fail despite a valid registry object existing.

Illustrative examples:

```text
Object Exists

Trust Revoked

↓

Resolution Denied
```

or:

```text
Object Exists

Governance Restriction Active

↓

Resolution Denied
```

This does not invalidate the registry object.

It affects admissibility for future execution.

---

## 11A.4 Architectural Requirement

Current shared understanding:

The resolution architecture must expose suitable extension points for future GOV implementation.

Plugin Architecture should establish the surface.

Future GOV work may extend the evaluation logic.

---

# 12. Exposure Surfaces

## 12.1 Exposure Is Not Resource

Current shared understanding:

The following are not resources:

```text
Web Interface

CLI

REST API

Sutarti

Administrative Dashboards
```

---

## 12.2 Exposure Classification

Current leaning:

These concepts are better understood as:

```text
Administrative Extensions

Integration Extensions

Node Extensions

Management Surfaces
```

rather than resources.

---

## 12.3 Architectural Separation

The Resource Architecture should not be forced to absorb:

```text
Web Exposure

API Exposure

Sutarti Exposure
```

These appear to belong to a different concern domain.

---

# 13. Rejected Positions

## R1

```text
Resources
=
Capabilities
```

Rejected.

---

## R2

```text
Resources
=
Traits
```

Rejected.

---

## R3

```text
Exposure Surfaces
=
Resources
```

Rejected.

---

## R4

```text
Federate Assumptions
```

Rejected.

Current direction favours federating observations.

---

# 14. Deferred Concerns

The following concerns are intentionally deferred to Topic 5.

## DQ-1

Execution Scheduling

---

## DQ-2

Runtime Selection Algorithms

---

## DQ-3

Query Operators

---

## DQ-4

Backoff Strategies

---

## DQ-5

Resource Arbitration

---

## DQ-6

Resource Contention Management

---

## DQ-7

Sleep / Pause / Freeze Semantics

---

## DQ-8

Execution Admission Policies

---

# 15. Open Questions

## OQ-1

Should resource observations themselves become first-class artefacts or remain node-owned transient measurements?

---

## OQ-2

What federation freshness guarantees should exist?

---

## OQ-3

What resource information is safe to expose across trust boundaries?

---

## OQ-4

Relationship between resource queries and future scheduling architecture.

Deferred to Topic 5.


---

# 15A. In-Flight And Frozen Executions

## 15A.1 Distinction

Current discussion distinguishes between:

```text
Historical Executions

In-Flight Executions

Frozen Executions

Future Executions
```

These categories may require different governance treatment.

---

## 15A.2 Historical Executions

Completed executions are historical facts.

Subsequent trust changes must not mutate:

```text
Completed

Failed

Aborted
```

execution records.

---

## 15A.3 Future Executions

Future executions remain subject to:

```text
Current Trust

Current Governance

Current Admissibility
```

evaluation.

This includes replay operations.

---

## 15A.4 Frozen Executions

Current understanding:

Frozen executions occupy a boundary between:

```text
Historical State

Future Execution
```

The interaction between:

```text
Trust Revocation

Governance Changes

Frozen Scena Resumption
```

remains unresolved.

---

## 15A.5 In-Flight Executions

Current understanding:

In-flight executions may be subject to governance policy.

Potential future behaviours could include:

```text
Allow Completion

Pause

Terminate

Escalate

Audit Only
```

No behavioural decision is adopted by this artefact.

---

## 15A.6 Governance Ownership

Current leaning:

Treatment of:

```text
Frozen Executions

Checkpointed Executions

In-Flight Executions
```

following trust or governance changes should be considered a GOV-owned concern.

Plugin Architecture must preserve sufficient provenance and trust surfaces to allow GOV to make future decisions.

---

# 16. Outcome

Shared understanding reached.

Current assessment:

```text
Resource
=
Observable Thing

Resources belong to Nodes

Resources expose:
  Measurement Surfaces
  and/or
  Availability Surfaces

Resources become RegistryHub
Registry Objects

Federation distributes
observations, not assumptions

Local evaluation is JIT

Federated evaluation uses
latest advertised observations

Exposure Surfaces
are not Resources

Scheduling and Runtime Selection
are deferred concerns
```

**Status:** COMPLETE

**Ready for:** Topic 4 – Provenance, Trust & Integrity
